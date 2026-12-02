# 7. Interface and retry loop

## The app (`app.py`, Streamlit)
```bash
streamlit run inference-app/app.py
```
| Area | Content |
|---|---|
| Sidebar | **Model** dropdown (every model in `models/models.json` whose GGUF is on disk, including fine-tuned and pruned ones), **Use GPU** toggle (off = CPU, the deployment target; on = CUDA build), **Agentic retry loop** toggle, **Prompt** variant (v1 / 1 / 3 / 5 examples) |
| Main | question box, **answer with clickable [n] citations**, timing metrics (total time, model time, tokens/s, steps) |
| 🌐 URLs visited | every search result: title, link, snippet, extraction status (chunk count or "blocked"), word count |
| 📑 Ranked chunks | top 20 BM25 chunks: rank, score, source, chunk, **whether it was shown to the model**, a text preview, and full text in pop-overs |
| Agent workflow (agentic mode) | a flow chart of the steps actually taken (answered steps green, refused red), plus each step's passages and answer |

**Compare mode** (sidebar → Mode → Compare models): pick 2–4 models. The web is searched **once** (`agent.RetrievalCache`), so every model answers from exactly the same passages. Models then run:
- **Auto**: in parallel if the estimated need (GGUF size × 1.3 + 0.7 GB per model) is below 85% of free RAM, or free VRAM when the GPU is on; otherwise sequentially.
- **Parallel**: one `llama-server` per model on its own port, with CPU threads split between them. Timings then include contention between models.
- **Sequential**: one model at a time, each stopped afterwards to free memory.

Results appear in columns (answer, model time, generation speed, peak RAM, load time), followed by a side-by-side metrics table (answered or refused, citations, words, steps, tokens, tok/s, RAM, threads) and the shared URLs and chunks.

Test, CPU, auto mode chose parallel (need 3.2 GB, 4.8 GB free), with *"How do submarines dive and surface?"*:

| Model | Model time | Load | Peak RAM |
|---|---|---|---|
| Qwen3.5-0.8B | 10.6 s | 43.3 s | 0.91 GB |
| Granite-4.0-H-1B | 26.0 s | 15.1 s | 1.80 GB |

Pressing **Enter** submits the question (the input is a form).

The model runs in a background `llama-server` (port 8091) managed by `agent.ModelServer`. It is restarted only when the model or device selection changes.

## The retry loop (`agent.py`)
The loop is controlled in **code, not by the model**: small models are poor at planning and query writing.
```
Question ─► search + extract + BM25 (top 20 kept)
         ─► model answers from ranks 1–5 ── answered? ─► done
                         │ refused
                         ▼
            Retry 1: ranks 6–10 of the same search (no new network calls)
                         │ refused
                         ▼
            Retry 2: new search with a keyword query (stop words removed), ranks 1–5
                         │
                         ▼
                   final answer (or the exact refusal)
```

**Tests:**
- Real model, CPU, Qwen3.5-0.8B. *"How long does the first REM period last?"*: searched 6 URLs, ranked 84 chunks, answered from ranks 1–5 in **14 s** on the CPU.
- Stub model that refuses twice. The loop went ranks 1–5 (refused) → ranks 6–10 (refused) → new search *"submarines dive surface"* (answered). Both searches are shown in the trace.

**Offline evaluation plan:** every hard negative in `test_v2` (24 of 24) has its answer in ranks 6–20, so the loop can be scored reproducibly on the frozen passages. The comparison will be plain answering vs the loop vs the fine-tuned model with the loop, reporting the extra latency and any increase in hallucination from the looser passages.

## Command line
```bash
python inference-app/agent.py "Who first discovered REM sleep?" --model qwen3.5-0.8b --agentic [--gpu]
```
