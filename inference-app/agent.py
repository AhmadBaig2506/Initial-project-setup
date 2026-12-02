"""
Research agent: retrieval + local model + optional retry loop, with a full
trace of every step for the interface.

Plain mode:   search -> extract -> BM25 rank -> model answers from top 5.
Agentic mode: if the model refuses, retry with ranks 6-10 (no new search);
              if it still refuses, run a new search with a keyword query and
              answer from that search's top 5. At most 2 retries. The loop is
              controlled in code, not by the model.

    python agent.py "How do submarines dive?" --model qwen3.5-0.8b --agentic
"""

import argparse
import atexit
import contextlib
import io
import json
import re
import subprocess
import time
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace

import threading

import requests

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "core"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "eval" / "scripts"))

from extract import chunk_text, extract_webpage  # noqa: E402
from prompts import REFUSAL, build_messages, normalize_refusal
from rank import rank_chunks
from search import search_web

from paths import APP_LOGS, GGUF, REGISTRY  # noqa: E402

MODELS_DIR = GGUF
PORT = 8091  # separate from eval/run_eval.py (8090)

STOPWORDS = set("""what why how when where who which is are was were do does did the a an of to in on
for and or with by from as at be can could should would will it its this that these those
there their they about into than then so if""".split())


def available_models():
    """Registered models whose GGUF file exists on disk."""
    registry = json.loads(REGISTRY.read_text())
    return {name: entry for name, entry in registry.items()
            if (MODELS_DIR / name / entry["file"]).exists()}


class ModelServer:
    """
    Keeps one llama-server running for the selected model and device;
    restarts it when the selection changes.
    """

    def __init__(self, port=PORT):
        self.port = port
        self.process = None
        self.key = None
        atexit.register(self.stop)

    def stop(self):
        if self.process and self.process.poll() is None:
            self.process.terminate()
            try:
                self.process.wait(timeout=20)
            except subprocess.TimeoutExpired:
                self.process.kill()
        self.process, self.key = None, None

    def ensure(self, model, gpu=False, ctx=4096, threads=8):
        key = (model, gpu, ctx, threads)
        if self.key == key and self.process and self.process.poll() is None:
            return
        self.stop()

        from run_eval import find_server, start_server
        import run_eval

        entry = available_models()[model]
        args = SimpleNamespace(ctx=ctx, threads=threads, gpu=gpu)
        APP_LOGS.mkdir(exist_ok=True)
        log = open(APP_LOGS / f"app-server-{self.port}.log", "w")
        with _PORT_LOCK:  # start_server reads run_eval.PORT
            original_port = run_eval.PORT
            run_eval.PORT = self.port
            try:
                self.process = start_server(find_server(gpu),
                                            MODELS_DIR / model / entry["file"], log, args)
            finally:
                run_eval.PORT = original_port
        self.key = key

    def peak_ram_mb(self):
        """Peak resident memory of this model's server process (MB)."""
        if not self.process:
            return None
        from run_eval import peak_rss_mb
        return peak_rss_mb(self.process.pid)

    def chat(self, messages, max_tokens=320):
        start = time.perf_counter()
        response = requests.post(
            f"http://127.0.0.1:{self.port}/v1/chat/completions",
            json={"messages": messages, "temperature": 0, "seed": 0,
                  "max_tokens": max_tokens,
                  "chat_template_kwargs": {"enable_thinking": False}},
            timeout=600,
        )
        response.raise_for_status()
        data = response.json()
        timings = data.get("timings", {})
        text = data["choices"][0]["message"].get("content") or ""
        text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
        return text, {
            "latency_s": time.perf_counter() - start,
            "prompt_tokens": timings.get("prompt_n"),
            "gen_tokens": timings.get("predicted_n"),
            "gen_tok_per_s": timings.get("predicted_per_second"),
        }


_PORT_LOCK = threading.Lock()


@dataclass
class Retrieval:
    query: str
    sources: list = field(default_factory=list)   # every URL visited
    ranked: list = field(default_factory=list)    # top-20 chunks, with rank and score
    seconds: float = 0.0


def _extract(result):
    with contextlib.redirect_stdout(io.StringIO()):
        text = extract_webpage(result["url"])
    return text


def retrieve(query, top_k=20, max_results=6, on_progress=None):
    """
    Search, extract and rank, recording what happened to each URL.

    on_progress(stage, data) is called as each stage completes, from the
    calling thread:
        "search"  -> list of sources (status "fetching...")
        "extract" -> list of sources with the updated status
        "rank"    -> the ranked chunks
    """

    from concurrent.futures import ThreadPoolExecutor, as_completed

    def notify(stage, data):
        if on_progress:
            on_progress(stage, data)

    start = time.perf_counter()
    with contextlib.redirect_stdout(io.StringIO()):
        results = search_web(query, max_results=max_results)

    sources = [{"source_id": i, "title": r["title"], "url": r["url"],
                "snippet": r["snippet"], "status": "fetching...", "words": 0}
               for i, r in enumerate(results, start=1)]
    search_s = time.perf_counter() - start
    notify("search", {"query": query, "sources": sources, "seconds": search_s})

    texts = {}
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = {pool.submit(_extract, r): i for i, r in enumerate(results, start=1)}
        for future in as_completed(futures):
            source_id = futures[future]
            try:
                text = future.result()
            except Exception:  # network or parser failure
                text = None
            texts[source_id] = text
            chunks = chunk_text(text) if text else []
            source = sources[source_id - 1]
            source["status"] = (f"{len(chunks)} chunks" if chunks
                                else "no readable text / blocked")
            source["words"] = len(text.split()) if text else 0
            notify("extract", {"query": query, "sources": sources})

    documents = []
    for source_id, result in enumerate(results, start=1):
        text = texts.get(source_id)
        for chunk_id, chunk in enumerate(chunk_text(text) if text else []):
            documents.append({"source_id": source_id, "chunk_id": chunk_id,
                              "title": result["title"], "url": result["url"],
                              "text": chunk})

    ranked = rank_chunks(query, documents, top_k=top_k) if documents else []
    for rank, chunk in enumerate(ranked, start=1):
        chunk["rank"] = rank
    seconds = time.perf_counter() - start
    notify("rank", {"query": query, "ranked": ranked, "chunks_total": len(documents),
                    "seconds": seconds})

    return Retrieval(query=query, sources=sources, ranked=ranked, seconds=seconds)


def keyword_query(question):
    words = re.findall(r"[A-Za-z0-9']+", question)
    keywords = [w for w in words if w.lower() not in STOPWORDS]
    return " ".join(keywords) or question


def is_refusal(answer):
    return answer.strip() == REFUSAL


def answer_step(server, name, question, retrieval, ranks, prompt_variant):
    chunks = [c for c in retrieval.ranked if c["rank"] in ranks]
    if not chunks:
        return {"name": name, "query": retrieval.query, "ranks": list(ranks),
                "passages": [], "answer": REFUSAL, "refused": True,
                "skipped": "no passages available", "stats": {}}
    messages = build_messages(question, chunks, variant=prompt_variant)
    raw, stats = server.chat(messages)
    answer = normalize_refusal(raw)
    return {"name": name, "query": retrieval.query, "ranks": [c["rank"] for c in chunks],
            "passages": chunks, "answer": answer, "raw_answer": raw,
            "refused": is_refusal(answer), "stats": stats}


class RetrievalCache:
    """
    Shares searches between models in comparison mode, so every model
    answers from exactly the same passages (and the web is searched once).
    """

    def __init__(self, on_progress=None):
        self._data = {}
        self._lock = threading.Lock()
        self.on_progress = on_progress
        self._owner = threading.current_thread()

    def get(self, query):
        with self._lock:
            if query not in self._data:
                # Progress callbacks only from the thread that created the
                # cache (Streamlit can't draw from worker threads).
                callback = (self.on_progress
                            if threading.current_thread() is self._owner else None)
                self._data[query] = retrieve(query, on_progress=callback)
            return self._data[query]


def research(question, server, agentic=False, prompt_variant="v1", cache=None,
             on_progress=None):
    """
    Returns a trace: retrievals, answer steps and the final answer.
    """

    cache = cache or RetrievalCache(on_progress=on_progress)
    trace = {"question": question, "agentic": agentic, "retrievals": [], "steps": []}
    start = time.perf_counter()

    first = cache.get(question)
    trace["retrievals"].append(first)
    step = answer_step(server, "Answer from ranks 1-5", question, first,
                       range(1, 6), prompt_variant)
    trace["steps"].append(step)

    if agentic and step["refused"]:
        step = answer_step(server, "Retry 1: ranks 6-10 (same search)", question, first,
                           range(6, 11), prompt_variant)
        trace["steps"].append(step)

    if agentic and step["refused"]:
        query = keyword_query(question)
        second = cache.get(query)
        trace["retrievals"].append(second)
        step = answer_step(server, f"Retry 2: new search '{query}'", question, second,
                           range(1, 6), prompt_variant)
        trace["steps"].append(step)

    trace["final"] = step
    trace["total_s"] = time.perf_counter() - start
    trace["model_s"] = sum(s["stats"].get("latency_s", 0) for s in trace["steps"])
    return trace


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--model", default="qwen3.5-0.8b")
    parser.add_argument("--gpu", action="store_true")
    parser.add_argument("--agentic", action="store_true")
    args = parser.parse_args()

    server = ModelServer()
    server.ensure(args.model, gpu=args.gpu)
    trace = research(args.question, server, agentic=args.agentic)
    for retrieval in trace["retrievals"]:
        print(f"\nSearch '{retrieval.query}' ({retrieval.seconds:.1f}s)")
        for s in retrieval.sources:
            print(f"  [{s['source_id']}] {s['status']:28} {s['url']}")
    for step in trace["steps"]:
        print(f"\n== {step['name']} (ranks {step['ranks']})\n{step['answer']}")
    print(f"\nTotal {trace['total_s']:.1f}s")
    server.stop()


if __name__ == "__main__":
    main()


def memory_budget(gpu):
    """Free memory (MB) on the chosen device."""
    if gpu:
        try:
            out = subprocess.run(["nvidia-smi", "--query-gpu=memory.free",
                                  "--format=csv,noheader,nounits"],
                                 capture_output=True, text=True, timeout=10).stdout
            return float(out.split()[0])
        except (OSError, ValueError, IndexError):
            return 0
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) / 1024
    return 0


def estimated_need_mb(model):
    """Rough memory per model: weights + 4k-context KV cache + buffers."""
    entry = available_models()[model]
    size_mb = (MODELS_DIR / model / entry["file"]).stat().st_size / 1e6
    return size_mb * 1.3 + 700


def can_run_parallel(models, gpu):
    need = sum(estimated_need_mb(m) for m in models)
    budget = memory_budget(gpu)
    return need < 0.85 * budget, need, budget


def compare(question, models, gpu=False, agentic=False, prompt_variant="v1",
            mode="auto", servers=None, on_progress=None):
    """
    Run the same question on several models with shared retrieval.
    mode: "auto" | "parallel" | "sequential". Returns (results, info).
    """

    fits, need, budget = can_run_parallel(models, gpu)
    parallel = mode == "parallel" or (mode == "auto" and fits)
    servers = servers if servers is not None else {}
    cache = RetrievalCache(on_progress=on_progress)
    cache.get(question)  # search once, before any model starts
    results = {}

    def run_one(index, model):
        port = PORT + 1 + (index if parallel else 0)
        server = servers.setdefault(port, ModelServer(port=port))
        threads = max(2, 8 // len(models)) if parallel else 8
        load_start = time.perf_counter()
        server.ensure(model, gpu=gpu, threads=threads)
        load_s = time.perf_counter() - load_start
        trace = research(question, server, agentic=agentic,
                         prompt_variant=prompt_variant, cache=cache)
        trace["load_s"] = load_s
        trace["peak_ram_mb"] = server.peak_ram_mb()
        trace["threads"] = threads
        results[model] = trace
        if not parallel:
            server.stop()  # free memory for the next model

    if parallel:
        workers = [threading.Thread(target=run_one, args=(i, m))
                   for i, m in enumerate(models)]
        for w in workers:
            w.start()
        for w in workers:
            w.join()
    else:
        for i, model in enumerate(models):
            run_one(i, model)

    return results, {"parallel": parallel, "need_mb": need, "budget_mb": budget,
                     "retrievals": list(cache._data.values())}
