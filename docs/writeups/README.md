# Project write-ups

One short write-up per stage of the project, written as the work happened. They cover what was done and why, the commands used, the results, resource use, and sample outputs. Together they form the basis of the final report. The detailed, dated log is in [`docs/PROGRESS.md`](../PROGRESS.md), and a visual map of the data and file flow is in [`docs/project_flow.html`](../project_flow.html).

| # | Stage | Status |
|---|---|---|
| 1 | [Model setup and inference engine](01-model-setup.md) | done |
| 2 | [Benchmarking: baseline, prompting and few-shot](02-benchmarking.md) | done |
| 3 | [Data collection and generation](03-data-generation.md) | done |
| 4 | [Fine-tuning Qwen3.5-0.8B](04-fine-tuning.md) | done |
| 5 | [Pruning and healing Qwen3-4B](05-pruning.md) | done |
| 6 | [Evaluation method](06-evaluation.md) | done (updated as new models arrive) |
| 7 | [Interface and retry loop](07-interface.md) | interface done; offline retry-loop evaluation pending |

**Project goal:** an on-device research assistant that searches the web, ranks passages with BM25, and has a small local language model answer **only from the retrieved sources**, with a citation on every sentence and an exact refusal when the sources don't contain the answer. The target is a CPU with less than 4 GB of RAM.

**Hardware used:** Windows 11 + WSL2 (Ubuntu), 16 CPU threads, about 7 GB of RAM visible to WSL, and an NVIDIA RTX 4070 Laptop GPU (8 GB) for training and fast evaluation.

## Headline results (test_v2, 114 items; CPU = deployment target)
| Model | File | CPU RAM | CPU latency | Right decision | Cites | Groundedness | Hard negatives | Flagged |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B base | 0.53 GB | 0.94 GB | 4.9 s | 94% | 12% | 82% | 17/24 | 79 |
| **Qwen3.5-0.8B fine-tuned** | 0.53 GB | **0.96 GB** | **4.3 s** | **99%** | **100%** | **92%** | **24/24** | **7** |
| Qwen3-4B original | 2.50 GB | 4.67 GB | 21.8 s | 99% | 100% | 74% | 23/24 | 20 |
| **Qwen3-4B pruned 25% + healed** | 1.95 GB | **3.61 GB** | **15.3 s** | 98% | 100% | 91% | 24/24 | 15 |

## Blind LLM-judge results (Opus 5.5, 912 judgements) vs CPU cost
| Model | CPU RAM | CPU latency | Judge mean (1–5) | Faithfulness | Richness (answerable) |
|---|---|---|---|---|---|
| Qwen3.5-0.8B base | 0.94 GB | 4.9 s | 3.64 | 4.27 | 2.74 |
| Qwen3.5-0.8B fine-tuned | 0.96 GB | 4.3 s | 4.45 | 4.67 | 3.64 |
| Qwen3.5-2B base | 1.95 GB | 11.6 s | 4.28 | 4.46 | 3.73 |
| **Qwen3.5-2B fine-tuned** | **2.04 GB** | **9.1 s** | **4.51** | **4.91** | 3.48 |
| Qwen3.5-2B pruned 17% + fine-tuned | 1.80 GB | 7.3 s | 4.15 | 4.66 | 2.82 |
| Qwen3-4B base | 4.67 GB | 21.8 s | 4.52 | 4.56 | **4.32** |
| Qwen3-4B pruned 25% + healed | 3.61 GB | 15.3 s | 4.28 | 4.68 | 3.16 |
| Qwen3-4B pruned 50% + healed | 2.55 GB | 8.7 s | 3.01 | 3.98 | 1.06 |

Method and per-model notes: [`eval/results/judge-v1/report.md`](../../eval/results/judge-v1/report.md); rubric: [`eval/judge/JUDGE_SPEC.md`](../../eval/judge/JUDGE_SPEC.md).
