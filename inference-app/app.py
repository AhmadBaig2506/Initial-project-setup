"""
On-Device AI Research Assistant: Streamlit interface.

    streamlit run app.py

Single mode: pick a model, ask a question, and see the answer with
citations, every URL visited, the ranked chunks and (in agentic mode)
each step of the retry loop.

Compare mode: run the same question on 2-4 models with shared retrieval,
side by side, in parallel or sequentially depending on free memory.
"""

import re

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent / "core"))

from agent import (ModelServer, available_models, can_run_parallel, compare,
                   research)
from prompts import VARIANTS

st.set_page_config(page_title="On-Device Research Assistant", page_icon="🔎",
                   layout="wide")


@st.cache_resource
def get_server():
    return ModelServer()


@st.cache_resource
def get_compare_servers():
    return {}


def link_citations(answer, passages):
    """Turn [n] into links to the n-th passage's URL."""
    def replace(match):
        n = int(match.group(1))
        if 1 <= n <= len(passages):
            return f"[[{passages[n - 1]['source_id']}]]({passages[n - 1]['url']})"
        return match.group(0)
    return re.sub(r"\[(\d+)\]", replace, answer)


def flow_chart(trace):
    """Graphviz DOT of the steps actually taken."""
    lines = ['digraph G { rankdir=LR; node [shape=box, style="rounded,filled", '
             'fontname="Helvetica", fontsize=11, fillcolor="#eef2ff"];',
             'q [label="Question", fillcolor="#e0f2fe"];']
    for i, retrieval in enumerate(trace["retrievals"]):
        lines.append(f'r{i} [label="Search + rank\\n\\"{retrieval.query[:40]}\\"\\n'
                     f'{len(retrieval.sources)} URLs, {len(retrieval.ranked)} chunks"];')
    lines.append("q -> r0;")
    previous = None
    for i, step in enumerate(trace["steps"]):
        colour = "#fee2e2" if step["refused"] else "#dcfce7"
        verdict = "refused" if step["refused"] else "answered"
        lines.append(f's{i} [label="{step["name"]}\\nranks {step["ranks"]}\\n{verdict}", '
                     f'fillcolor="{colour}"];')
        if i == 0:
            lines.append("r0 -> s0;")
        elif i == 1:
            lines.append(f'{previous} -> s1 [label="refused"];')
        else:
            lines.append(f'{previous} -> r1 [label="still refused"]; r1 -> s{i};')
        previous = f"s{i}"
    lines.append(f'final [label="Final answer", fillcolor="#fef9c3"]; {previous} -> final;')
    lines.append("}")
    return "\n".join(lines)


def citation_count(answer):
    return len(re.findall(r"\[\d+\]", answer))


def show_retrievals(retrievals, steps_by_query):
    for i, retrieval in enumerate(retrievals):
        label = "Search" if i == 0 else f"Search {i + 1} (retry)"
        with st.expander(f"🌐 {label}: URLs visited for '{retrieval.query}' "
                         f"({len(retrieval.sources)}, {retrieval.seconds:.1f} s)"):
            for s in retrieval.sources:
                st.markdown(f"**[{s['source_id']}] [{s['title']}]({s['url']})**  \n"
                            f"`{s['status']}` · {s['words']} words  \n{s['snippet']}")

        used = steps_by_query.get(retrieval.query, set())
        with st.expander(f"📑 {label}: ranked chunks (top {len(retrieval.ranked)})"):
            st.dataframe(
                [{"rank": c["rank"], "shown to model": "✓" if c["rank"] in used else "",
                  "BM25": round(c["score"], 3), "source": c["source_id"],
                  "chunk": c["chunk_id"], "title": c["title"][:60],
                  "text": c["text"][:200] + "…"} for c in retrieval.ranked],
                hide_index=True, width="stretch",
            )
            for c in retrieval.ranked[:10]:
                with st.popover(f"Rank {c['rank']} full text"):
                    st.markdown(f"[{c['title']}]({c['url']}) · BM25 {c['score']:.3f}")
                    st.write(c["text"])


def show_steps(trace):
    st.graphviz_chart(flow_chart(trace))
    for step in trace["steps"]:
        with st.expander(f"{step['name']}: {'refused' if step['refused'] else 'answered'}"):
            st.markdown(f"**Ranks shown to the model:** {step['ranks']}")
            st.markdown(link_citations(step["answer"], step["passages"])
                        if not step["refused"] else step["answer"])
            if step.get("raw_answer") and step["raw_answer"] != step["answer"]:
                st.caption(f"Raw model output: {step['raw_answer']}")


def live_progress(slot):
    """
    Callback that shows URLs as soon as the search returns, updates their
    status as pages are fetched, and shows the ranked chunks as soon as
    BM25 finishes, all before the model has answered.
    """

    state = {}

    def render():
        with slot.container():
            if "sources" in state:
                st.markdown(f"**🌐 URLs found** for *{state['query']}* "
                            f"(search {state['search_s']:.1f} s)")
                for s in state["sources"]:
                    icon = "⏳" if s["status"] == "fetching..." else (
                        "✅" if "chunks" in s["status"] else "⚠️")
                    st.markdown(f"{icon} [{s['title']}]({s['url']}) · `{s['status']}`")
            if "ranked" in state:
                st.markdown(f"**📑 Ranked chunks**: top {len(state['ranked'])} of "
                            f"{state['chunks_total']} ({state['rank_s']:.1f} s since search "
                            "started). The model is answering…")
                st.dataframe([{"rank": c["rank"], "BM25": round(c["score"], 3),
                               "source": c["source_id"], "title": c["title"][:60],
                               "text": c["text"][:160] + "…"} for c in state["ranked"]],
                             hide_index=True, width="stretch", height=280)

    def on_progress(stage, data):
        if stage == "search":
            state.update(query=data["query"], sources=data["sources"],
                         search_s=data["seconds"])
        elif stage == "extract":
            state["sources"] = data["sources"]
        elif stage == "rank":
            state.update(ranked=data["ranked"], chunks_total=data["chunks_total"],
                         rank_s=data["seconds"])
        render()

    return on_progress


# ---------------------------------------------------------------- sidebar
models = available_models()
with st.sidebar:
    st.header("Settings")
    mode = st.radio("Mode", ["Single model", "Compare models"], horizontal=True)

    if mode == "Single model":
        model = st.selectbox("Model", list(models),
                             help="Models in models/models.json whose GGUF is on disk")
        st.caption(models[model].get("notes", ""))
        chosen = [model]
    else:
        chosen = st.multiselect("Models (2–4)", list(models),
                                default=list(models)[:2], max_selections=4)

    use_gpu = st.toggle("Use GPU", value=False,
                        help="Off = CPU (the on-device target). On = NVIDIA GPU via "
                             "the CUDA llama.cpp build (fast experiments).")
    device = "GPU" if use_gpu else "CPU"
    st.caption(f"Running on: **{device}**")

    if mode == "Compare models":
        run_mode = st.radio("Run models", ["Auto", "Parallel", "Sequential"],
                            horizontal=True,
                            help="Auto runs in parallel only if all models fit in free "
                                 "memory. Parallel timings include contention.")
        if len(chosen) >= 2:
            fits, need, budget = can_run_parallel(chosen, use_gpu)
            st.caption(f"Estimated need {need / 1024:.1f} GB · free {device} memory "
                       f"{budget / 1024:.1f} GB → Auto runs "
                       f"**{'in parallel' if fits else 'sequentially'}**")

    agentic = st.toggle("Agentic retry loop", value=False,
                        help="If the model refuses: retry with ranks 6-10, then a new search")
    variant = st.selectbox("Prompt", list(VARIANTS), index=0,
                           help="v1 = no examples; v2/v3/v5 = 1/3/5 worked examples")

# ---------------------------------------------------------------- main
st.title("🔎 On-Device Research Assistant")
st.caption("Searches the web, ranks passages with BM25, and answers ONLY from the "
           "sources with a local model, citing every sentence.")

with st.form("ask"):
    question = st.text_input("Question", placeholder="How do submarines dive and surface?")
    submitted = st.form_submit_button("Research", type="primary")

if submitted and not question.strip():
    st.warning("Please enter a question.")

# ------------------------------------------------------------ single model
elif submitted and mode == "Single model":
    server = get_server()
    answer_slot = st.container()
    live_slot = st.empty()
    with st.spinner(f"Loading {chosen[0]} on {device}..."):
        server.ensure(chosen[0], gpu=use_gpu)
    with st.spinner("Searching, ranking and answering..."):
        trace = research(question, server, agentic=agentic, prompt_variant=variant,
                         on_progress=live_progress(live_slot))
    live_slot.empty()

    final = trace["final"]
    answer_slot.subheader("Answer")
    if final["refused"]:
        answer_slot.warning(final["answer"])
    else:
        answer_slot.markdown(link_citations(final["answer"], final["passages"]))

    stats = final.get("stats", {})
    c1, c2, c3, c4, c5 = answer_slot.columns(5)
    c1.metric("Total time", f"{trace['total_s']:.1f} s")
    c2.metric("Model time", f"{trace['model_s']:.1f} s")
    c3.metric("Generation speed", f"{stats.get('gen_tok_per_s') or 0:.0f} tok/s")
    c4.metric("Peak RAM", f"{(server.peak_ram_mb() or 0) / 1024:.2f} GB")
    c5.metric("Steps", len(trace["steps"]))

    if agentic:
        st.subheader("Agent workflow")
        show_steps(trace)

    used = {}
    for step in trace["steps"]:
        used.setdefault(step["query"], set()).update(step["ranks"])
    show_retrievals(trace["retrievals"], used)

# ------------------------------------------------------------ compare
elif submitted:
    if not 2 <= len(chosen) <= 4:
        st.warning("Pick 2 to 4 models to compare.")
        st.stop()

    get_server().stop()  # free the single-mode model's memory
    servers = get_compare_servers()
    status_slot = st.empty()
    live_slot = st.empty()
    with st.spinner(f"Searching once, then running {len(chosen)} models on {device}..."):
        results, info = compare(question, chosen, gpu=use_gpu, agentic=agentic,
                                prompt_variant=variant, mode=run_mode.lower(),
                                servers=servers, on_progress=live_progress(live_slot))
    live_slot.empty()
    status_slot.empty()

    st.caption(f"Ran **{'in parallel' if info['parallel'] else 'sequentially'}** on "
               f"{device}. Every model answered from the same retrieved passages."
               + (" Parallel timings include contention between models."
                  if info["parallel"] else ""))

    columns = st.columns(len(chosen))
    for column, name in zip(columns, chosen):
        trace = results[name]
        final = trace["final"]
        stats = final.get("stats", {})
        with column:
            st.markdown(f"#### {name}")
            if final["refused"]:
                st.warning(final["answer"])
            else:
                st.markdown(link_citations(final["answer"], final["passages"]))
            m1, m2 = st.columns(2)
            m1.metric("Model time", f"{trace['model_s']:.1f} s")
            m2.metric("Gen speed", f"{stats.get('gen_tok_per_s') or 0:.0f} tok/s")
            m3, m4 = st.columns(2)
            m3.metric("Peak RAM", f"{(trace['peak_ram_mb'] or 0) / 1024:.2f} GB")
            m4.metric("Load time", f"{trace['load_s']:.1f} s")
            if agentic and len(trace["steps"]) > 1:
                with st.expander(f"Agent workflow ({len(trace['steps'])} steps)"):
                    show_steps(trace)

    st.subheader("Side-by-side metrics")
    st.dataframe([{
        "model": name,
        "result": "refused" if results[name]["final"]["refused"] else "answered",
        "citations": citation_count(results[name]["final"]["answer"]),
        "words": len(results[name]["final"]["answer"].split()),
        "steps": len(results[name]["steps"]),
        "model time (s)": round(results[name]["model_s"], 2),
        "prompt tokens": results[name]["final"].get("stats", {}).get("prompt_tokens"),
        "output tokens": results[name]["final"].get("stats", {}).get("gen_tokens"),
        "gen tok/s": round(results[name]["final"].get("stats", {}).get("gen_tok_per_s") or 0, 1),
        "peak RAM (GB)": round((results[name]["peak_ram_mb"] or 0) / 1024, 2),
        "load (s)": round(results[name]["load_s"], 1),
        "threads": results[name]["threads"],
    } for name in chosen], hide_index=True, width="stretch")

    used = {}
    for trace in results.values():
        for step in trace["steps"]:
            used.setdefault(step["query"], set()).update(step["ranks"])
    show_retrievals(info["retrievals"], used)
