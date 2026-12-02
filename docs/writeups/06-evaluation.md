# 6. Evaluation method

## Test sets
| Set | Items | Use |
|---|---|---|
| `eval/data/baseline_test.jsonl` | 27 (22 answerable, 5 off-topic unanswerable) | first benchmarks |
| `eval/data/mini_test.jsonl` | 5 | quick checks and the frontier-model comparison |
| `eval/data/test_v2.jsonl` (**main**, frozen) | 114: 46 answerable, 9 partial, 24 hard negatives, 8 off-topic negatives, plus the 27 baseline items | every model comparison from now on |

## Metrics (`eval/scripts/metrics.py`)
| Metric | Meaning |
|---|---|
| Behaviour accuracy | answered answerable and partial questions, and refused unanswerable ones |
| Exact refusal | the reply is exactly "The sources do not contain the answer." |
| Has citations / sentence coverage | share of answers with any [n] / share of sentences with one |
| Citation validity | no [n] outside 1–5 |
| Groundedness | share of content words found in the cited passages. A rough proxy: it rewards copying and penalises paraphrase. |
| Off-topic | the answer shares no key words with the question (catches copied examples and citation-only replies) |
| Peak RAM / VRAM | `VmHWM` of `llama-server`; `nvidia-smi` increase over idle |
| Prompt / generation tok/s, latency | from llama.cpp timings |

Refusal detection recognises paraphrases. A cited answer that notes a gap ("The sources do not say X") counts as a **partial answer, not a refusal**.

## Tools
| Tool | Purpose |
|---|---|
| `eval/scripts/run_eval.py` | run models; `--gpu`, `--prompt`, `--normalize-refusal`, `--testset` |
| `eval/scripts/review.py` | `review.md` per model, listing only the flagged answers and why |
| `eval/scripts/rescore.py` | recompute metrics from saved answers after a metric change, without rerunning models |
| `eval/scripts/prompt_cost.py` | uncached prompt length and time per prompt variant |
| `eval/frontier/` | paste-ready prompts for frontier chat models, and an importer that scores their answers |

## Fairness and reproducibility
- Every model gets identical content in its own chat template, at temperature 0 with a fixed seed.
- The passages are frozen, so there is no live search during evaluation.
- The test topics are held out from training (split by topic).
- Metric changes were applied by re-scoring saved answers, never by rerunning selectively.
