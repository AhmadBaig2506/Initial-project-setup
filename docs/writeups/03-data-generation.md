# 3. Data collection and generation

## Goal
Build training data and a held-out test set where every answer is grounded in real search results, the same kind of input the deployed model sees, and where unanswerable cases are hard as well as easy.

## Pipeline
```
seed_questions.jsonl ──► retrieve.py ──► raw/<topic>.json ──► make_label_batches.py ──► batches/batch_NN.md
 (480 Qs, 24 domains)    (search, extract,   (top-20 ranked         (split by topic,            (topics + sources,
                          BM25 top 20)        passages)              stratified by domain)       for labellers)
                                                                                                     │
                     train/data/train.jsonl ◄── build_dataset.py ◄── labels/batch_NN.jsonl ◄── Opus 5.5 labelling agents
                     train/data/val.jsonl        (validate, add          (seed / gen / hard_neg /       (follow SPEC.md)
                     eval/data/test_v2      off-topic negatives)    partial items)
```

| Step | File | What it does |
|---|---|---|
| 1 | `train/data-generation/seed_questions.jsonl` | 480 questions (20 in each of 24 domains), written by an Opus 5.5 agent. Test-set topics are excluded. |
| 2 | `train/data-generation/retrieve.py` | Runs the **app's own pipeline** (DuckDuckGo/Bing search, trafilatura extraction, BM25) and saves the top **20** passages per question. Resumable. 3 parallel workers. |
| 3 | `train/data-generation/make_label_batches.py` | Splits topics into test (1 per domain), val (1 per domain) and train. Writes batches of 20 topics (6 for test, which also show sources 6–20). |
| 4 | `train/data-generation/SPEC.md` | Labelling rules, identical to the model's rules, plus the item types and output format. |
| 5 | Opus 5.5 agents | One agent per batch writes JSONL labels and runs a self-check. 27 batches. |
| 6 | `train/data-generation/build_dataset.py` | Validates every item, adds scripted off-topic negatives, and writes the splits. |

## Item types (per topic)
| Type | Question | Label |
|---|---|---|
| `seed` | the original question | answerable, partial or unanswerable, judged from sources 1–5 only |
| `gen` | a new question that sources 1–5 fully answer | answerable |
| `hard_neg` | a natural on-topic follow-up that sources 1–5 don't answer | unanswerable (exact refusal) |
| `partial` | (every 3rd topic) a two-part question with one part covered | partial: cited answer, then "The sources do not say …" |
| `offtopic_neg` | (scripted, ~10%) a question paired with another domain's passages | unanswerable |

## Validation rules (`build_dataset.py`)
- Citations only within 1–5.
- Every sentence cited (except the partial gap sentence).
- At most 90 words and 5 sentences.
- Exact refusal wording.
- Groundedness of at least 40%: the share of the answer's content words found in the cited passages.
- Shares key words with the question.
- No duplicates or reserved test questions.

## Results
| Split | Items | Answerable | Partial | Unanswerable |
|---|---|---|---|---|
| train | 1,579 | 849 | 151 | 579 |
| val | 87 | 48 | 7 | 32 |
| test (`test_v2`, frozen, md5 `4b536948…`) | 87 new + 27 baseline = 114 | 68 | 9 | 37 |

- **Rejected: 6 of about 1,760** (4 shared no key words with the question, 1 uncited sentence, 1 duplicate).
- Answers average **56 words** (max 90).
- **All 24 test hard negatives have their answer somewhere in sources 6–20.** This lets the retry loop be tested offline ([07](07-interface.md)).

**Example of a training item** (`gen`, topic s0022):
> **Q:** What did Charles Darwin suggest about the human appendix?
> **A:** Charles Darwin suggested the appendix was a vestigial organ that had lost its original function through … [n]

## Resource use and timing
| Stage | Time | Notes |
|---|---|---|
| Question writing | 3 min | 1 agent, about 54k tokens |
| Retrieval of 480 topics | about 60 min | about 8 topics per minute with 3 workers; search rate limits needed retries (30 + 11 + 1 topics) |
| Labelling 27 batches | about 2–4 min per batch | about 95k tokens per agent; up to 9 in parallel; one usage-limit pause, then resumed |
| Validation and build | under 10 s | |

## Lessons
- A pilot batch, checked by hand, caught spec ambiguities early: thin coverage, mere mentions, abbreviations.
- Labellers avoided "near-miss" hard negatives (questions a source half-answers), which keeps the refusal labels clean.
- Real retrieval sometimes fails (e.g. Apollo 11 sources with no landing date). Those seeds were labelled unanswerable, which is realistic training signal.
