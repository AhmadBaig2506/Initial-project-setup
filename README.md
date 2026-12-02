# On-Device AI Search

A research assistant that runs on a normal computer. It searches the web, ranks passages with BM25, and has a **small local language model answer only from the retrieved sources**. Every sentence is cited, and the model gives an exact refusal when the sources don't contain the answer. Target: CPU, under 4 GB of RAM.

The project also contains the full pipeline used to get there: frontier-model data generation, fine-tuning, pruning and healing, and evaluation (automatic metrics plus a blind LLM judge).

## Folders

| Folder | What's inside |
|---|---|
| [`inference-app/`](inference-app/) | The Streamlit app (`app.py`) and research agent with a retry loop (`agent.py`); `core/` holds retrieval, the shared prompt and `paths.py`; `tests/` |
| [`models/`](models/) | `models.json` registry, `download_models.py`, `gguf/<model>/` weights, `llama.cpp/{cpu,cuda,src}` runtime |
| [`train/`](train/) | `data-generation/` (questions, retrieval, labelling spec, labels), `data/` (train/val), `scripts/` (fine-tune, prune, export, watchdog), `runs/` |
| [`eval/`](eval/) | `scripts/` (runner, metrics, review, judge tools), `data/` (frozen test sets), `judge/` (rubric), `frontier/` (chat-model prompts), `results/` |
| [`docs/`](docs/) | [`writeups/`](docs/writeups/) per stage, [`project_flow.html`](docs/project_flow.html) visual map, [`PROGRESS.md`](docs/PROGRESS.md) dated log |
| `.venv/`, `.venv-train/` | Python environments: app and evaluation / training (PyTorch + CUDA) |

All project paths are defined once in [`inference-app/core/paths.py`](inference-app/core/paths.py).

## Setup

Requires Python 3.12. The GPU is optional, but needed for training.

```bash
# app + evaluation environment
python -m venv .venv && .venv/bin/pip install -r inference-app/requirements.txt

# models and llama.cpp runtime (~8 GB)
.venv/bin/python models/download_models.py

# training environment (only for train/)
python -m venv .venv-train
.venv-train/bin/pip install --index-url https://download.pytorch.org/whl/cu128 torch
.venv-train/bin/pip install -r train/requirements.txt flash-linear-attention
```

## Use

```bash
# the app: single model or side-by-side comparison of 2-4 models, CPU/GPU toggle, retry loop
.venv/bin/streamlit run inference-app/app.py

# command line agent
.venv/bin/python inference-app/agent.py "How do submarines dive?" --model qwen35-2b-ft-v1-q4_k_m --agentic

# tests
.venv/bin/python -m pytest -q inference-app/tests

# evaluate models on the frozen test set
.venv/bin/python eval/scripts/run_eval.py --run my-run --gpu --normalize-refusal \
    --testset eval/data/test_v2.jsonl --models qwen35-2b-ft-v1-q4_k_m

# fine-tune, prune, export (see docs/writeups/04-05)
.venv-train/bin/python train/scripts/finetune.py --name my-ft --model Qwen/Qwen3.5-2B --epochs 1 --grad-checkpointing
.venv-train/bin/python train/scripts/prune.py --name my-prune --drop-frac 0.25
.venv-train/bin/python train/scripts/export.py --run my-ft
```

## Results (test_v2: 114 items; CPU = deployment target)

| Model | CPU RAM | CPU latency | Judge score (1–5) | Faithfulness | Right decision |
|---|---|---|---|---|---|
| Qwen3.5-0.8B base | 0.94 GB | 4.9 s | 3.64 | 4.27 | 95% |
| Qwen3.5-0.8B fine-tuned | 0.96 GB | 4.3 s | 4.45 | 4.67 | 99% |
| **Qwen3.5-2B fine-tuned** | **2.04 GB** | **9.1 s** | **4.51** | **4.91** | 97% |
| Qwen3-4B base | 4.67 GB | 21.8 s | 4.52 | 4.56 | 98% |
| Qwen3-4B pruned 25% + healed | 3.61 GB | 15.3 s | 4.28 | 4.68 | 98% |

The fine-tuned Qwen3.5-2B matches Qwen3-4B's overall quality at 44% of its RAM and 42% of its latency, and is the most faithful model tested. The full method and results are in [`docs/writeups/`](docs/writeups/README.md).
