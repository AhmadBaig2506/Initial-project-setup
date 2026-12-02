# 2. Benchmarking: baseline, prompting and few-shot

## Goal
Measure how well each model follows the grounding rules before any training, and test the cheap fixes: prompt examples and refusal normalization.

## Method
`eval/scripts/run_eval.py` starts `llama-server` for each model and runs every test item at temperature 0 with fixed passages, so there is no live search during evaluation. It scores each answer with `eval/scripts/metrics.py` and writes, per model:
- `answers.jsonl`: every answer, its scores, the exact rendered prompt, token counts and timings
- `prompts.md`: the same prompts and answers in readable form
- `review.md`: only the flagged answers, each with the reason
- `metrics.json`
- `server.log`

It also writes `summary.md` and `summary.csv` for the run. Metric definitions are in [06-evaluation.md](06-evaluation.md).

```bash
python eval/scripts/run_eval.py --run baseline --models qwen3.5-0.8b granite-4.0-h-1b qwen3-4b-instruct-2507
python eval/scripts/run_eval.py --run fewshot-5 --gpu --prompt v5-5shot --normalize-refusal
python eval/scripts/prompt_cost.py --gpu        # token and time cost of each prompt variant
```

## 2.1 Baseline (27 questions, CPU, prompt `v1`)
| Model | Right decision | Exact refusal | Cites sources | Groundedness | Words | Latency | Flagged |
|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B | 100% | 0% | **9%** | 85% | 54 | 4.9 s | 26/27 |
| Granite-4.0-H-1B | 100% | 20% | **32%** | 90% | 45 | 9.7 s | 22/27 |
| Qwen3-4B-2507 | 100% | 100% | 100% | 77% | 91 | 33.6 s | 0/27 |

**Example: Qwen3.5-0.8B answers correctly but without citations.**
> According to the sources, weather refers to short-term changes in the atmosphere, while climate refers to atmospheric changes over longer periods of time, typically defined as 30 years or more.

**Example: Qwen3-4B cites every sentence.**
> Weather refers to short-term changes in the atmosphere, such as temperature, humidity, wind, and precipitation, and occurs over minutes, hours, days, or weeks [2][4]. Climate, on the other hand, is the average of weather conditions over a long period, typically 30 years or more … [1][3][4].

## 2.2 Frontier reference (5 questions, Claude Opus 5.5 pasted from claude.ai)
Opus 5.5 scored 100% on every behaviour metric, with 86% groundedness and 132 words per answer. This set the target style. The training data was later capped at 90 words, because longer answers cost CPU time.

## 2.3 Few-shot prompting (GPU, 27 questions, with refusal normalization)
| Model | Examples | Right decision | Cites sources | Flagged |
|---|---|---|---|---|
| Qwen3.5-0.8B | 0 / 3 / 5 | 100% / 100% / 93% | 9% / **86%** / **95%** | 20 / 10 / 7 |
| Granite-4.0-H-1B | 0 / 3 / 5 | 100% / **74%** / 85% | 41% / 50% / 47% | 16 / 19 / 20 |
| Qwen3-4B-2507 | 0 / 3 / 5 | 100% / 100% / 100% | 100% / 100% / 100% | 1 / 1 / 0 |

**Granite failure examples** (these motivated the off-topic and grounding checks):
- With 3 examples, asked "What year was the Eiffel Tower completed?" with sources about **inflation**, it answered from its own knowledge with a fake citation: *"The Eiffel Tower was completed in 1889. [1]"*
- With 1 example, asked "How do coral reefs form?", it copied the tides example from the prompt: *"[1] Ocean tides are caused mainly by the Moon's gravity …"*

## 2.4 Cost of prompt examples (prompt cache off, i.e. the first question)
| Model | Tokens: 0 → 3 → 5 examples | GPU prefill | CPU prefill | Extra CPU time (3 / 5 examples) |
|---|---|---|---|---|
| Qwen3.5-0.8B | 1,328 → 1,806 → 2,037 | 149 → 145 → 159 ms | 4.1 → 5.4 → 6.3 s | +1.3 s / +2.2 s |
| Granite-4.0-H-1B | 1,306 → 1,765 → 1,982 | 290 → 318 → 347 ms | 8.6 → 11.4 → 13.3 s | +2.8 s / +4.7 s |
| Qwen3-4B-2507 | 1,319 → 1,780 → 2,001 | 340 → 440 → 492 ms | 21.9 → 31.2 → 35.8 s | +9.3 s / +13.9 s |

- **RAM and VRAM did not change.** llama.cpp reserves the KV cache for the full 4,096-token context up front.
- **On the CPU, 5 examples add about 54% to the time before the first word.**

## 2.5 Harder test set, `test_v2` (114 items, GPU)
The original unanswerable questions used passages on an unrelated topic and were easy. `test_v2` adds on-topic "hard negatives": questions whose sources are on the right subject but don't contain the answer.

| Model | Examples | Right decision | Hard negatives refused | Generated questions answered | Cites sources |
|---|---|---|---|---|---|
| Qwen3.5-0.8B | 0 | 94% | **17/24** | 24/24 | 12% |
| Qwen3.5-0.8B | 5 | 76% | 23/24 | **7/24** | 92% |
| Granite-4.0-H-1B | 0 | 86% | **11/24** | 22/24 | 51% |
| Qwen3-4B-2507 | 0 | 99% | 23/24 | 24/24 | 100% |

## Lessons
1. Small models get the *easy* answer-or-refuse decision right but rarely cite, and they fail on hard negatives.
2. Examples in the prompt raise citation rates but cause over-refusal (the 0.8B refused 17 answerable questions) or copying of the examples (Granite). They also cost +30–55% CPU latency.
3. Refusal normalization is a safe, free fix that brings exact refusal wording to 100%.
4. Few-shot prompting is not enough, so fine-tuning is needed ([04](04-fine-tuning.md)).
