# Progress log

A dated log of every experiment. The newest entry goes at the bottom. Old entries are never rewritten; corrections are added as new entries.

Branch: `local-model-baseline`. All local runs use llama.cpp b12314, CPU only, 8 threads, context 4096, temperature 0, Q4_K_M weights.

**Agreed order of operations**
1. Baseline the candidate models ✅
2. Try cheap fixes: a prompt with one worked example (`v2-oneshot`) and refusal normalization
3. Grow the held-out test set to about 100 items with harder unanswerable and partially answerable cases, saving the top 20 passages per question
4. Generate a 300-example pilot training set with a frontier model
5. Fine-tune Qwen3.5-0.8B (QLoRA, RTX 4070) and compare
6. Retry loop: if the model refuses, retry with passages ranked 6–10, then with a new search (at most 2 retries, controlled in code). Evaluated offline on the saved top-20 passages.
7. Scale to 1,000+ examples only if the pilot clearly helps. A later round may teach a `NEED_MORE: <what's missing>` reply.
8. Quantization and pruning plus healing

**How to read the metrics** (definitions also in each `summary.md`)
- **Behaviour acc**: answered the answerable questions and refused the unanswerable ones.
- **Exact refusal**: on unanswerable items, replied exactly "The sources do not contain the answer."
- **Has citations / Sentence coverage**: share of answers with any [n], and share of sentences with one.
- **Groundedness**: share of an answer's content words found in the passages it cites. This is a rough proxy that rewards copying and penalises paraphrase.
- **Peak RAM**: peak resident memory of the `llama-server` process.

---

## 2026-11-24 20:58 — Setup: models, inference engine, test set

- Downloaded 5 candidate models (Q4_K_M GGUF) into `models/<name>/`, registered in `models/models.json`:
  - Qwen3.5-0.8B (0.53 GB)
  - Granite-4.0-H-1B (0.90 GB)
  - Qwen3.5-2B (1.28 GB)
  - Qwen3-4B-Instruct-2507 (2.50 GB)
  - Gemma 3 4B-it (2.49 GB)
- Inference uses the llama.cpp `llama-server` binary (build b12314) instead of `llama-cpp-python`, because Qwen3.5 and Granite-H are newer architectures.
- Built a frozen test set, `eval/data/baseline_test.jsonl`, from live search, top 5 passages per question.
  - 27 items: 22 answerable and 5 unanswerable. The unanswerable ones pair a question with an unrelated question's passages.
  - 2 of 24 questions were dropped because the search returned nothing.
- Shared prompt in `prompts.py`. Each model gets the same text, wrapped in its own chat template.
- GPU: the RTX 4070 was not visible because its Windows display driver was broken. Fixed by reinstalling the driver; `nvidia-smi` in WSL now shows the RTX 4070 Laptop with 8 GB.
- Measurement fix: `llama-server` keeps up to 8 GiB of prompt cache in RAM by default, which inflated peak RAM. All runs from here use `--cache-ram 0`.

## 2026-11-24 22:12 — Single-question smoke benchmark (`results/single-question/`)

All 5 models on q003, "What is the difference between weather and climate?" All answered correctly.

| Model | Peak RAM | Cites | Gen tok/s | Time |
|---|---|---|---|---|
| Qwen3.5-0.8B | 0.9 GB | no | 43.1 | 4.9 s |
| Granite-4.0-H-1B | 1.8 GB | yes | 23.8 | 13.2 s |
| Qwen3.5-2B | 2.0 GB | yes | 19.7 | 13.9 s |
| Qwen3-4B-2507 | 4.8 GB | yes | 9.5 | 39.1 s |
| Gemma 3 4B | 4.4 GB | yes | 11.7 | 26.4 s |

- Added the rendered prompt for every item (`prompts.md` per model). The content is identical across models; only the chat-template wrapper differs. Gemma has no system role, and Qwen3.5 gets an empty `<think></think>`.

## 2026-11-24 23:36 — Mini benchmark, 5 questions, with Claude Opus 5.5 as reference (`results/mini/`)

Test set `eval/data/mini_test.jsonl`: q003 plus 3 new answerable questions plus 1 unanswerable (m004, Reykjavik population asked against regenerative-braking passages). Opus 5.5 answers were pasted from claude.ai (`frontier/responses/claude-opus-5_5/`).

| Model | Peak RAM | Behaviour | Exact refusal | Has citations | Coverage | Groundedness | Words | Latency |
|---|---|---|---|---|---|---|---|---|
| Claude Opus 5.5 | – | 100% | 100% | 100% | 100% | 86% | 132 | – |
| Gemma 3 4B | 4.5 GB | 100% | 100% | 100% | 100% | 74% | 72 | 27.3 s |
| Qwen3-4B-2507 | 4.8 GB | 100% | 100% | 100% | 95% | 66% | 106 | 32.4 s |
| Qwen3.5-2B | 2.0 GB | 100% | 0% | 100% | 100% | 64% | 79 | 12.1 s |
| Granite-4.0-H-1B | 1.8 GB | 100% | 0% | 75% | 75% | 90% | 43 | 10.1 s |
| Qwen3.5-0.8B | 0.9 GB | 100% | 0% | 0% | 0% | 77% | 60 | 5.3 s |

- Opus 5.5 is the reference: it cites every sentence and refuses with the exact text. It is the most verbose at 132 words. Its lower groundedness on m001 came from linking and paraphrase words, not outside facts (checked by hand).
- Five items can't separate the models on behaviour; everyone scored 100%.
- **Decision:** focus on **Qwen3.5-0.8B, Granite-4.0-H-1B and Qwen3-4B-2507**. Qwen3.5-2B and Gemma 3 4B are kept on disk but dropped from further runs.

## 2026-11-24 23:50 — Full baseline, 27 questions, 3 focus models (`results/baseline/`)

Prompt `v1`, no refusal normalization.

| Model | File | Peak RAM | Behaviour | Exact refusal | Has citations | Coverage | Groundedness | Words | Prompt tok/s | Gen tok/s | Latency |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B | 0.53 GB | 0.94 GB | 100% | 0% | 9% | 8% | 85% | 54 | 350 | 44.5 | 4.9 s |
| Granite-4.0-H-1B | 0.90 GB | 1.85 GB | 100% | 20% | 32% | 27% | 90% | 45 | 155 | 28.0 | 9.7 s |
| Qwen3-4B-2507 | 2.50 GB | **4.78 GB** | 100% | 100% | 100% | 98% | 77% | 91 | 57 | 9.1 | 33.6 s |

Flagged answers (`review.md` per model):

| Model | Flagged | Problems |
|---|---|---|
| Qwen3.5-0.8B | 26 / 27 | no citations 20, refusal not exact 5, some sentences uncited 1 |
| Granite-4.0-H-1B | 22 / 27 | no citations 15, refusal not exact 4, some sentences uncited 2, low groundedness 1 |
| Qwen3-4B-2507 | 0 / 27 | – |

**Observations**
- **Every model gets the answer-or-refuse decision right.** The unanswerable items in this set are easy, because the passages are about a completely unrelated topic. Harder cases (related but insufficient passages) are needed to stress this.
- **Citations are the main gap for the small models.** Qwen3.5-0.8B cites in only 2 of 22 answers, Granite in 7 of 22. Granite's mini-set rate (75%) was luck from a small sample.
- **Qwen3-4B behaves correctly in every way, but misses the deployment target.** Peak RAM is 4.78 GB against the < 4 GB target, and each answer takes about 34 s on the CPU. It still needs checking whether mmap double-counts memory (rerun with `--no-mmap`).
- The small models' high groundedness (85–90%) partly comes from copying text verbatim.

**Tooling added in this entry**
- `eval/review.py`: a `review.md` per model listing only the flagged answers and why.
- `eval/rescore.py`: recompute metrics from saved answers without rerunning models.
- Exact-refusal metric.
- `--prompt` / `--normalize-refusal` options in `eval/run_eval.py`.
- `frontier/baseline/`: 27 single-question prompts plus 3 batch prompts of 9 for frontier models. The importer accepts either.

**Next:** step 2. Rerun the 3 models with prompt `v2-oneshot` and refusal normalization, then compare with this baseline.

## 2026-11-25 00:06 — Plan update: retry loop added

- Added step 6, a retry loop controlled in code: if the model refuses, retry with passages ranked 6–10, then with a new search using a reworded query, at most 2 retries.
- Step 3 (bigger test set) will save the **top 20 ranked passages** per question, so the loop can be tested offline and reproducibly. Models still see only the top 5 in normal runs.
- Step 3 will also add harder unanswerable items (on-topic passages without the answer) and partially answerable items, because the baseline refusal cases were too easy.
- A model-controlled `NEED_MORE` reply is deferred to a later dataset round.

## 2026-11-25 00:14 — Step 2: one-example prompt + refusal normalization (`results/prompt-v2-oneshot/`)

Same 27 questions and settings as the baseline. Prompt `v2-oneshot` adds one worked example (a tides question with cited sentences, plus an exact refusal) to the system prompt. `--normalize-refusal` replaces short, uncited, paraphrased refusals with the exact sentence.

| Model | Prompt | Behaviour | Exact refusal | Has citations | Coverage | Groundedness | Off-topic | Words | Latency | Flagged |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B | v1 (baseline) | 100% | 0% | 9% | 8% | 85% | 0 | 54 | 4.9 s | 26/27 |
| Qwen3.5-0.8B | v2-oneshot+norm | 96% | **100%** | **71%** | 69% | 81% | 0 | 56 | 4.9 s | **9/27** |
| Granite-4.0-H-1B | v1 (baseline) | 100% | 20% | 32% | 27% | 90% | 0 | 45 | 9.7 s | 22/27 |
| Granite-4.0-H-1B | v2-oneshot+norm | 96% | **100%** | 57% | 50% | 83% | **1** | 41 | 10.0 s | 15/27 |
| Qwen3-4B-2507 | v1 (baseline) | 100% | 100% | 100% | 98% | 77% | 0 | 91 | 33.6 s | 0/27 |
| Qwen3-4B-2507 | v2-oneshot+norm | 100% | 100% | 100% | 100% | 78% | 0 | 89 | 31.1 s | 1/27 |

**What changed**
- **Citations improved a lot:** 0.8B went from 9% to 71% of answers cited, and Granite from 32% to 57%. Granite's real figure is about 52%, because one cited answer is the copied example (see below).
- **Exact refusal reached 100% for all models.** Normalization rewrote 3 paraphrased refusals (0.8B: u002, u003; Granite: u002). The other exact refusals came from the example itself. Normalization did not touch any real answer.
- **Side effect 1: false refusals.** 0.8B refused q017 (coral reefs) and Granite refused q014 (onions), although both have good sources. The example seems to make small models quicker to refuse.
- **Side effect 2: copying the example.** On q017 (coral reefs), Granite answered with the **tides example text word for word**, with citations. The old metrics scored this as a valid cited answer.
- Qwen3-4B was essentially unchanged; it already followed the instructions. No extra latency for any model: about 190 extra prompt tokens, which is small next to the ~1,250-token sources.

**Metric fix:** added an **off-topic check**, which flags an answer that shares no key words with the question. It's now in `review.md` and the summary column "Off-topic". Rescored `baseline`, `prompt-v2-oneshot` and `mini`. After fixing acronym handling (e.g. "VPN"), the only off-topic answer in any run is Granite's copied example.

**Conclusions**
- **Keep refusal normalization.** It's safe and gets exact refusals to 100% for free.
- **The worked example is a mixed result for the small models:** many more citations, but they now refuse a little too readily and can copy the example. Fine-tuning should do better on all three: citations without an example in the prompt, no copying, and no extra refusals.
- **Baseline to beat with fine-tuning:** Qwen3.5-0.8B at v2-oneshot+norm (71% cited, 1 false refusal, 9/27 flagged).

**Next:** step 3, growing the test set to about 100 items (top 20 passages saved; harder unanswerable and partially answerable items).

## 2026-11-25 00:57 — Few-shot comparison: 0 / 3 / 5 examples, on the GPU (`results/fewshot-0/`, `fewshot-3/`, `fewshot-5/`)

**Switched inference to the GPU** at the user's request. Same llama.cpp version (b12314) in its CUDA 13.5 build (`tools/llama.cpp-cuda/`), with all layers offloaded (`--gpu` in `eval/run_eval.py`). VRAM is measured as the increase in `nvidia-smi` memory use over idle. The 27-question run takes about 4 min per prompt on the GPU, versus about 20 min on the CPU.

Prompt variants in `prompts.py`:
- `v1`: 0 examples
- `v3-3shot`: tides answer, bees answer, and a refusal on unrelated sources
- `v5-5shot`: the 3-shot set, plus a refusal on **on-topic** sources and a **partial** answer ("The sources do not say …")

Examples are labelled "never copy their content". All runs use `--normalize-refusal`.

| Model | Examples | Behaviour | Exact refusal | Has citations | Coverage | Groundedness | Off-topic | Words | Flagged |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B | 0 | 100% | 100% | 9% | 9% | 85% | 0 | 54 | 20/27 |
| Qwen3.5-0.8B | 3 | 100% | 100% | **86%** | 84% | 70% | 0 | 48 | 10/27 |
| Qwen3.5-0.8B | 5 | 93% | 100% | **95%** | 95% | 70% | 0 | 44 | 7/27 |
| Granite-4.0-H-1B | 0 | 100% | 100% | 41% | 33% | 94% | 0 | 47 | 16/27 |
| Granite-4.0-H-1B | 3 | **74%** | 80% | 50% | 42% | 88% | 0 | 71 | 19/27 |
| Granite-4.0-H-1B | 5 | 85% | 80% | 47% | 36% | 87% | 0 | 56 | 20/27 |
| Qwen3-4B-2507 | 0 | 100% | 100% | 100% | 98% | 78% | 0 | 91 | 1/27 |
| Qwen3-4B-2507 | 3 | 100% | 100% | 100% | 100% | 77% | 0 | 101 | 1/27 |
| Qwen3-4B-2507 | 5 | 100% | 100% | 100% | 100% | 79% | 0 | 98 | 0/27 |

**Cost of the examples** (`results/prompt-cost/`). The prompt cache is disabled here to measure the full first-question cost. The `run_eval` timings above hide most of it because llama.cpp reuses the identical start of the prompt between questions.

| Model | Prompt tokens (0 → 3 → 5 examples) | GPU prefill (0 → 3 → 5) | CPU prefill (0 → 3 → 5) | CPU extra time (3 / 5) |
|---|---|---|---|---|
| Qwen3.5-0.8B | 1,328 → 1,806 → 2,037 (+36% / +53%) | 149 → 145 → 159 ms | 4.1 → 5.4 → 6.3 s | +1.3 s / +2.2 s |
| Granite-4.0-H-1B | 1,306 → 1,765 → 1,982 | 290 → 318 → 347 ms | 8.6 → 11.4 → 13.3 s | +2.8 s / +4.7 s |
| Qwen3-4B-2507 | 1,319 → 1,780 → 2,001 | 340 → 440 → 492 ms | 21.9 → 31.2 → 35.8 s | +9.3 s / +13.9 s |

- **RAM / VRAM: no increase** from 0 to 5 examples for any model (0.8B: 0.93 GB RAM / 0.76 GB VRAM; Granite 1.23 / 1.18 GB; Qwen3-4B 2.77 / 3.19 GB on the GPU; the CPU figures in earlier entries). llama.cpp allocates the KV cache for the full 4,096-token context up front, so a longer prompt costs nothing extra while it fits.
- On the CPU (the deployment target), prefill grows roughly in proportion to prompt length: **+33% (3-shot) and +54% (5-shot) time to first token.** The CPU prefill was measured while dataset retrieval was running, so it is slightly pessimistic.
- On the GPU, prefill grows by 0–150 ms, which is negligible.

**Observations**
- **Qwen3.5-0.8B benefits most:** citations rise from 9% to 86% to 95%, and flagged answers fall from 20 to 10 to 7. The 5-example prompt also causes 2 false refusals (q006 batteries, q017 coral reefs).
- **Granite gets worse with more examples.** It falsely refuses 6 answerable questions with 3 examples (3 with 5), and on u003 it **answered from its own knowledge: "The Eiffel Tower was completed in 1889 [1]"**, with a fake citation to inflation sources. That is exactly the failure fine-tuning must remove.
- **Qwen3-4B doesn't need examples.** It is unchanged.
- **Metric fix:** cited answers that note a gap ("The sources do not say X") are now treated as partial answers, not refusals. All runs were rescored.

**Conclusion:** few-shot is a strong free fix for Qwen3.5-0.8B (the 5-example prompt gives the best citations). But it adds +2.2 s per question on the CPU and causes some false refusals. Fine-tuning can bake the behaviour in with the 0-example prompt, avoiding that time cost.

## 2026-11-25 01:16 — Step 3: new test set `test_v2` (114 items) and dataset generation in progress

**Dataset pipeline** (`datagen/`, all generation by Opus 5.5 agents):
1. `seed_questions.jsonl`: 480 questions, 20 in each of 24 domains, written by an agent. Test-set topics are excluded.
2. `retrieve.py`: the real pipeline (search, extract, BM25), saving the **top 20 passages** per question to `datagen/raw/`. 317 of 480 retrieved so far.
3. `make_label_batches.py`: splits by topic, stratified by domain:
   - test: 1 topic per domain (24 topics)
   - val: 1 topic per domain (24 topics)
   - train: the rest
   
   It writes batch files of 20 topics, or 6 for test topics, which also show sources 6–20.
4. Labelling agents follow `datagen/SPEC.md`. Per topic they write:
   - **seed**: the original question, labelled answerable, partial or unanswerable from sources 1–5
   - **gen**: a new, fully answerable question
   - **hard_neg**: an on-topic question the sources don't answer
   - **partial**: on every 3rd topic, a two-part question with only one part covered
   
   Test topics also record whether sources 6–20 contain the missing answer, for the retry loop.
5. `build_dataset.py` validates every item:
   - citations within 1–5
   - every sentence cited
   - 90 words or fewer, at most 5 sentences
   - exact refusal wording
   - groundedness 40% or higher
   - shares key words with the question
   - not a duplicate or a reserved test question
   
   It adds about 10% scripted **off-topic** unanswerable items (a question paired with another domain's passages), then writes `data/train.jsonl`, `data/val.jsonl` and `eval/data/test_v2.jsonl`.

So far: 12 of 27 batches labelled (all 4 test batches), with **3 rejections out of about 600 items**. A hand spot-check confirmed the answers are grounded and the hard_negs truly unanswerable. Spec clarifications from the pilot: thin coverage, mere mentions, abbreviations. The sentence splitter now handles initials such as "Robert T. Paine".

**`eval/data/test_v2.jsonl` — frozen** (md5 `4b53694843e230d8606746bbc24818be`; `build_dataset.py` no longer rewrites it without `--rebuild-test`):

| Type | Items | Label |
|---|---|---|
| seed | 24 | 22 answerable, 2 partial |
| gen | 24 | answerable |
| partial | 7 | partial |
| hard_neg | 24 | unanswerable (all 24 have the answer in sources 6–20) |
| offtopic_neg | 8 | unanswerable |
| baseline (old set) | 27 | 22 answerable, 5 unanswerable |

**Results on test_v2, on the GPU, with `--normalize-refusal`** (`results/test-v2-0shot/`, `results/test-v2-5shot/`). The type columns show correct answer-or-refuse decisions.

| Model | Examples | Behaviour | Cites | Coverage | Groundedness | Off-topic | seed | gen | partial | **hard_neg** | offtopic | baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B | 0 | 94% | 12% | 10% | 82% | 1 | 24/24 | 24/24 | 7/7 | **17/24** | 8/8 | 27/27 |
| Qwen3.5-0.8B | 5 | 76% | 92% | 90% | 68% | 0 | 20/24 | **7/24** | 4/7 | 23/24 | 8/8 | 25/27 |
| Granite-4.0-H-1B | 0 | 86% | 51% | 47% | 74% | **11** | 24/24 | 22/24 | 6/7 | **11/24** | 8/8 | 27/27 |
| Granite-4.0-H-1B | 5 | 79% | 43% | 37% | 79% | 2 | 23/24 | 19/24 | 6/7 | 11/24 | 8/8 | 23/27 |
| Qwen3-4B-2507 | 0 | 99% | 100% | 93% | 74% | 0 | 24/24 | 24/24 | 7/7 | 23/24 | 8/8 | 27/27 |
| Qwen3-4B-2507 | 5 | 98% | 100% | 96% | 77% | 0 | 23/24 | 24/24 | 7/7 | 23/24 | 8/8 | 27/27 |

**Observations**
- **The hard negatives separate the models.** The old test set's unanswerable items (unrelated sources) are solved by everyone. With on-topic sources lacking the answer, Qwen3.5-0.8B answers anyway 7 of 24 times and Granite 13 of 24 times.
- **The 5-example prompt makes the 0.8B over-refuse.** It now refuses 17 of 24 answerable `gen` questions. It trades answering for citing and refusing, so few-shot is not a usable fix on the harder set.
- **New Granite failure: citation-only replies** (e.g. the whole answer is `[4]`). That's 11 of 114 with 0 examples. The off-topic check catches them.
- **Qwen3-4B is near-perfect on behaviour** (1 missed hard_neg), but is still at 4.8 GB RAM on the CPU and about 34 s per answer.
- test_v2 is now the main benchmark for fine-tuning: hard_neg accuracy, citation rate and gen accuracy are the key numbers.

**Next:** finish retrieval and labelling of the 16 remaining train/val batches, build the final `train.jsonl` / `val.jsonl`, then fine-tune Qwen3.5-0.8B (step 5).

## 2026-11-25 05:01 — Dataset complete; fine-tuning setup; new plan for Qwen3-4B

**Dataset (`data/`, built by `datagen/build_dataset.py` from 27 Opus 5.5 labelling batches):**

| Split | Items | answerable | partial | unanswerable | seed | gen | hard_neg | partial (type) | offtopic_neg |
|---|---|---|---|---|---|---|---|---|---|
| train | 1,579 | 849 | 151 | 579 | 427 | 431 | 432 | 146 | 143 |
| val | 87 | 48 | 7 | 32 | 24 | 24 | 24 | 7 | 8 |
| test (`test_v2`, frozen) | 87 + 27 baseline = 114 | | | | | | | | |

- All 480 topics retrieved (top 20 passages each). Rejected by validation: 6 of about 1,760 items (4 answers sharing no key words with the question, 1 uncited sentence, 1 duplicate).
- Non-refusal answers average 56 words (max 90). Train/val/test are split by topic, so no topic appears in two splits.
- 9 labelling agents were interrupted by the usage limit and resumed afterwards; no work was lost.

**Training environment** (`training/.venv`): torch 2.11 (CUDA 12.8), transformers 5.24, peft 0.22, trl 1.18, flash-linear-attention 0.6, on the RTX 4070 Laptop (8 GB).
- `training/finetune.py`: LoRA (r=16, alpha=32, all linear layers), the model's own chat template with thinking off, loss on answer tokens only, prompt `v1` (0 examples).
- **Memory fix:** Qwen3.5's 248k-token vocabulary made full-sequence logits about 8 GB. Logits are now computed only for the answer span (`logits_to_keep`), at batch 1 with 16-step gradient accumulation. A smoke run (64 examples) used 2.2 GB of VRAM at about 0.7 s per example with gradient checkpointing and the flash-linear-attention kernels. Without the kernels it was about 3 s per example.
- `--load-4bit` (QLoRA) and a streaming LoRA merge into bf16 weights, for models too large for 8 GB of VRAM.
- `training/export.py`: merged model → GGUF (F16) → `llama-quantize` (same llama.cpp b12314), registered in `models/models.json`.

**Decision (user):** fine-tune **only Qwen3.5-0.8B** (to improve its behaviour), and **prune + heal Qwen3-4B** (to cut RAM and latency).
- `training/prune.py`: Block Influence scoring (1 − cosine similarity between each layer's input and output) on 64 training examples, with the 4B model in 4-bit on the GPU. It removes the lowest-scoring 25% of layers, never the first or last, by streaming the safetensors shards so the 8 GB model never has to fit in the 7 GB of WSL RAM.
- Healing: QLoRA on the training set, then a streaming merge, then GGUF.

**Running now:** `qwen35-08b-ft-v1`, a 3-epoch fine-tune of Qwen3.5-0.8B on the 1,579 training examples, about 1 hour.

## 2026-11-25 05:58 — Step 5: fine-tuned Qwen3.5-0.8B (`qwen35-08b-ft-v1`)

**Training:** LoRA r=16 / alpha 32 on all linear layers (10.8M of 763M parameters trainable), 1,577 training examples (2 dropped for being over 2,048 tokens), 3 epochs, lr 2e-4 with a cosine schedule, batch 1 × 16 gradient accumulation, bf16, gradient checkpointing, loss on answer tokens only, prompt `v1` (0 examples). **48.8 min on the RTX 4070 Laptop, 2.19 GB peak VRAM.**

| Epoch | 0.5 | 1.0 | 2.0 | 2.5 | 3.0 |
|---|---|---|---|---|---|
| Validation loss | 0.307 | **0.289** | 0.294 | 0.358 | 0.353 |

Validation loss is lowest after 1 epoch and rises in epoch 3, a sign of mild overfitting on next-token loss. The behaviour metrics below are what matter, and they are near the ceiling, so a 1-epoch rerun was not needed.

**Export:** merged → GGUF F16 → `llama-quantize` Q4_K_M = 0.53 GB (the same size as the base model's Q4 file). Registered as `qwen35-08b-ft-v1-q4_k_m`.

**test_v2 (114 items, GPU, prompt v1 = 0 examples, refusal normalization on):**

| Model | Behaviour | Exact refusal | Cites | Coverage | Groundedness | Off-topic | Words | seed | gen | partial | hard_neg | offtopic | baseline | Flagged |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B base | 94% | 81% | 12% | 10% | 82% | 1 | 45 | 24/24 | 24/24 | 7/7 | 17/24 | 8/8 | 27/27 | 79 |
| Qwen3.5-0.8B base + 5 examples | 76% | 97% | 92% | 90% | 68% | 0 | 43 | 20/24 | 7/24 | 4/7 | 23/24 | 8/8 | 25/27 | 47 |
| **Qwen3.5-0.8B fine-tuned** | **99%** | **100%** | **100%** | **97%** | **92%** | 0 | 59 | 24/24 | 23/24 | 7/7 | **24/24** | 8/8 | 27/27 | **7** |
| Qwen3-4B-2507 base | 99% | 97% | 100% | 93% | 74% | 0 | 79 | 24/24 | 24/24 | 7/7 | 23/24 | 8/8 | 27/27 | 20 |

**Observations**
- The fine-tuned 0.8B **matches or beats Qwen3-4B on every behaviour metric** at a fifth of the file size (0.53 vs 2.50 GB) and about 3× lower GPU latency (0.38 s vs 1.26 s per answer).
- It needs no examples in the prompt, so it avoids the +2.2 s per question that the 5-example prompt costs on the CPU. It also avoids that prompt's over-refusal (gen 7/24 → 23/24).
- Hard negatives went from 17/24 to **24/24**, and citations from 12% to 100%. Groundedness rose to 92%, the highest of any model, including Opus 5.5 at 86% on the mini set.
- Remaining issues: 1 false refusal (s0351-gen, "common types of advertising") and 6 answers with one uncited sentence.

**Next:** prune Qwen3-4B by 25% (step 8, per the user's decision), heal it, and compare.

## 2026-11-25 06:18 — Step 8: Qwen3-4B pruned 25% (before healing)

**Layer scoring** (`training/runs/qwen3-4b-pruned25/layer_scores.json`): Block Influence on 64 training examples, 4-bit on the GPU.
- Layer 0 = 0.878 and layer 35 = 0.200 are essential.
- Layers 1–24 score 0.05–0.10.
- **Layers 25–33 score lowest (0.030–0.041) and were removed**, a contiguous block of deep layers (the pattern ShortGPT reports).
- Result: 36 → **27 layers**; bf16 8.0 → 6.2 GB; **GGUF Q4_K_M 2.50 → 1.95 GB (−22%)**.

**test_v2, not healed** (GPU, v1 + normalization):

| Model | File | Behaviour | Refuses unanswerable | Cites | Groundedness | Off-topic | Words | Latency |
|---|---|---|---|---|---|---|---|---|
| Qwen3-4B original | 2.50 GB | 99% | 97% | 100% | 74% | 0 | 79 | 1.26 s |
| Qwen3-4B pruned 25%, not healed | 1.95 GB | 70% | **8%** | **7%** | 44% | **20** | 128 | 3.73 s |

The unhealed model is broken. It degenerates into mixed-script text and repeated punctuation (e.g. "预警迹象出现在当天或两天前，包括便秘,,,,,,…", "eryc,))))))))"), so it "answers" almost everything (behaviour 70% only because answerable items are scored as answered) and runs into the 320-token limit (hence 3.7 s). This confirms healing is required.

**Healing started:** QLoRA (4-bit base, LoRA r=16) on the 1,577 training examples, 1 epoch, then a streaming merge into the bf16 shards.

**Interface update:** the app now shows the URLs as soon as the search returns, updates each URL's fetch status as pages are extracted (now in parallel), and shows the ranked chunks as soon as BM25 finishes, before the model answers. Enter submits the question. Compare mode runs 2–4 models on one shared search.

## 2026-11-25 11:08 — Healing restarted (self-restart check)

- The first healing run (all 1,577 examples, 1 epoch) was **far slower than estimated**, not crashed. A 16-example test measured **about 6–8 s per example** for the 4-bit, 27-layer model with gradient checkpointing, against 0.7 s for the 0.8B fine-tune. The GPU averaged only about 35% utilisation (bitsandbytes 4-bit dequantization plus Python overhead at batch 1), so the full epoch would take about 3.5 h. It was stopped after 4.5 h, before finishing.
- Without gradient checkpointing it runs out of memory (8 GB), so checkpointing stays on.
- A smoke test also found a bug: the streaming merge copied read-only tokenizer files from the Hugging Face cache, and saving the tokenizer then failed with `Permission denied`. Fixed by copying with `shutil.copyfile` and setting file modes to 0644 (also in `prune.py`).
- **Restarted healing on 600 of the 1,577 training examples, 1 epoch (about 70 min).** ShortGPT-style healing needs much less data than full fine-tuning. If quality doesn't recover enough, a second run can use the rest.

## 2026-11-25 11:52 — Step 8 results: Qwen3-4B pruned 25% + healed

**Healing:** QLoRA (4-bit NF4 base, LoRA r=16 / alpha 32, all linear layers; 24.8M trainable of 3.14B), 600 training examples, 1 epoch. **22.2 min, 5.1 GB peak VRAM**, validation loss 0.615. Streaming merge of 189 LoRA pairs into bf16 shards, then GGUF Q4_K_M = **1.95 GB**.

**test_v2 (114 items, GPU, v1 + normalization):**

| Model | File | Behaviour | Exact refusal | Cites | Coverage | Groundedness | Off-topic | Words | GPU latency | VRAM | hard_neg | gen | Flagged |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B original | 2.50 GB | 99% | 97% | 100% | 93% | 74% | 0 | 79 | 1.26 s | 3.19 GB | 23/24 | 24/24 | 20 |
| Pruned 25%, not healed | 1.95 GB | 70% | 5% | 6% | 4% | 44% | 20 | 128 | 3.73 s | 5.72 GB | 3/24 | 24/24 | 112 |
| **Pruned 25% + healed** | **1.95 GB** | **97%** | 97% | 97% | 88% | **79%** | 2 | 60 | **0.93 s** | **2.53 GB** | 23/24 | 22/24 | 30 |
| Qwen3.5-0.8B fine-tuned (reference) | 0.53 GB | 99% | 100% | 100% | 97% | 92% | 0 | 59 | 0.38 s | 0.76 GB | 24/24 | 23/24 | 7 |

Healed flags: 18 with some sentences uncited, 14 low groundedness, **8 cut off by repetition loops** (e.g. "…from depression to elalalalal…"), 6 too long, 3 wrong decisions, 2 off-topic, 2 with no citations.

**CPU, the deployment target** (`results/cpu-4b-pruning/`, first 10 items of test_v2, 8 threads):

| Model | Peak RAM | Prompt tok/s | Gen tok/s | Latency | Words |
|---|---|---|---|---|---|
| Qwen3-4B original | 4.67 GB ❌ | 44 | 9.0 | 21.8 s | 64 |
| **Pruned 25% + healed** | **3.61 GB ✅ (−23%)** | 59 (+34%) | 11.7 (+30%) | 19.8 s (−9%) | 79 |
| Qwen3.5-0.8B fine-tuned | 0.96 GB | 334 | 41.4 | 4.3 s | 46 |

**Conclusions**
- Pruning 25% + healing **brings Qwen3-4B under the 4 GB RAM target** (4.67 → 3.61 GB) and speeds up both prompt processing and generation by about 30%, for a 2-point drop in behaviour accuracy (99% → 97%). Groundedness actually rises (74% → 79%), because healing teaches the dataset's concise style.
- The remaining damage is mostly **repetition loops** (8 of 114) and uncited sentences. More healing data (all 1,577 examples) or a repetition penalty may fix these.
- Per-answer latency on the CPU improves less than token speed, because answer length varies. The fine-tuned 0.8B is still about 5× faster and better behaved.

**Next (adjust pruning):** try **33% (12 layers)** to find where quality breaks. The next-lowest-scoring layers after 25–33 are 34, 20 and 16, which reach into the middle of the network.

## 2026-11-25 15:17 — Vision-language weights: nothing to strip

Checked at the user's suggestion to strip vision-language capabilities:
- **Qwen3-4B-Instruct-2507** is text-only (`Qwen3ForCausalLM`, 0 of 398 tensors are vision). Nothing to strip; the pruned/healed variants are text-only as well.
- **Qwen3.5-0.8B** on Hugging Face is a vision-language model (`Qwen3_5ForConditionalGeneration`; 153 of 488 tensors belong to the vision encoder). But:
  - The **GGUF files we run contain only the language model**. llama.cpp keeps the vision encoder in a separate `mmproj` file, which was never downloaded.
  - The **fine-tuned merge is text-only** (320 tensors, 0 vision), because `AutoModelForCausalLM` loads only the text decoder.
- So every RAM, VRAM and speed figure in this log is already for text-only models.

## 2026-11-25 15:58 — Pruning sweep: 33% (12 layers) vs 25%

33% removed layers 16, 20 and 25–34 (24 layers left). Healed with the same recipe (QLoRA, 600 examples, 1 epoch: 19.8 min, 4.8 GB VRAM, validation loss **0.846** vs 0.615 at 25%). GGUF Q4_K_M = 1.77 GB.

| Qwen3-4B | Layers | File | CPU RAM | CPU prompt / gen tok/s | CPU latency | Behaviour | Cites | Coverage | Groundedness | Off-topic | Repetition cut-offs | hard_neg | gen | Flagged | GPU latency | VRAM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Original | 36 | 2.50 GB | 4.67 GB | 44 / 9.0 | 21.8 s | 99% | 100% | 93% | 74% | 0 | 0 | 23/24 | 24/24 | 20 | 1.26 s | 3.19 GB |
| **25% + healed** | 27 | 1.95 GB | **3.61 GB** | 59 / 11.7 | 19.8 s | **97%** | 97% | 88% | **79%** | 2 | 8 | 23/24 | 22/24 | 30 | 0.93 s | 2.53 GB |
| 33% + healed | 24 | 1.77 GB | 3.26 GB | 68 / 13.1 | 15.3 s | 90% | 94% | 85% | 66% | 5 | 5 | 24/24 | 21/24 | 42 | 0.72 s | 2.31 GB |

**Decision: 25% is the sweet spot.** Going from 25% to 33% saves only 0.35 GB of RAM and adds about 15% speed, but costs 7 points of behaviour accuracy and 13 points of groundedness. Removing mid-network layers (16, 20) hurts much more than removing the deep block 25–33. Both pruned models meet the 4 GB target.

**Next adjustment:** heal the 25% model on **all 1,577** training examples (instead of 600) to cut the repetition loops and uncited sentences.

## 2026-11-25 17:11 — Final pruned model: Qwen3-4B 25% healed on the full training set

Healing on **all 1,577 examples** (1 epoch): **57.1 min, 5.1 GB VRAM**. Validation loss went 0.478 (half epoch) → **0.440** (against 0.615 with 600 examples). GGUF Q4_K_M 1.95 GB → `qwen3-4b-pruned25-healed-full-q4_k_m`.

| Model | File | CPU RAM | CPU gen tok/s | CPU latency | Behaviour | Exact refusal | Cites | Coverage | Groundedness | Off-topic | Repetition cut-offs | hard_neg | gen | Words | Flagged |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B original | 2.50 GB | 4.67 GB ❌ | 9.0 | 21.8 s | 99% | 97% | 100% | 93% | 74% | 0 | 0 | 23/24 | 24/24 | 79 | 20 |
| 25% + healed (600 examples) | 1.95 GB | 3.61 GB | 11.7 | 19.8 s | 97% | 97% | 97% | 88% | 79% | 2 | 8 | 23/24 | 22/24 | 60 | 30 |
| **25% + healed (1,577 examples)** | **1.95 GB** | **3.61 GB ✅** | 11.5 | **15.3 s** | **98%** | **100%** | **100%** | **94%** | **91%** | 0 | **1** | **24/24** | 22/24 | 55 | **15** |
| Qwen3.5-0.8B fine-tuned | 0.53 GB | 0.96 GB | 41.4 | 4.3 s | 99% | 100% | 100% | 97% | 92% | 0 | 0 | 24/24 | 23/24 | 59 | 7 |

**Conclusions**
- With full-data healing, the **25%-pruned Qwen3-4B beats the original on almost every metric**:
  - flagged answers 20 → 15
  - groundedness 74% → 91%
  - exact refusal 97% → 100%
  - hard_neg 23 → 24 of 24
  
  It also uses **23% less RAM (now under the 4 GB target)** and has **30% lower CPU latency**, partly from shorter answers (55 vs 79 words). Behaviour accuracy is within 1 point of the original (98% vs 99%).
- Healing data matters more than expected: 600 → 1,577 examples cut repetition loops from 8 to 1 and flagged answers from 30 to 15.
- **For the on-device target, the fine-tuned Qwen3.5-0.8B is still the best choice:** the same or better behaviour at about a quarter of the RAM (0.96 GB) and 3.5× lower CPU latency (4.3 s). The pruned 4B is the option when a larger model's capacity is wanted within 4 GB.

**Order of operations status:** steps 1–5 and 8 are done; the app interface, the HTML data-flow page and the write-ups are done. Remaining from the plan: the offline evaluation of the retry loop (step 6) on test_v2's saved passages (ranks 6–20), and optionally a 1-epoch 0.8B fine-tune and a context-length reduction (4,096 → 2,048 tokens) to cut RAM further.

## 2026-11-26 10:53 — 50% pruning experiment: stall and restart

- **Pruning (done):** 18 of 36 layers removed (layers 2, 16–21 and 24–34), so 18 layers remain. Beyond the deep block, it now cuts into early and middle layers.
- **Healing stalled again** after its half-epoch checkpoint (validation loss 1.156 at epoch 0.5; 0.478 at the same point for the 25% model). For about 2.5 h the Python process sat at about 100% of one CPU core while the GPU showed 0% utilisation at about 2.5 W, i.e. idle power. This matches the earlier 4.5 h "stuck" run. Both happened while the machine was probably unattended, and the GPU returned to normal idle (16 W) as soon as the process was stopped.
- **Likely cause:** Windows power management putting the laptop GPU into a low-power state under WSL, so CUDA waits forever. **Mitigation:** keep the laptop plugged in with sleep and display-off disabled during long GPU jobs, or set the NVIDIA power mode to "Prefer maximum performance".
- Restarted healing (all 1,577 examples, 1 epoch), followed by export and GPU/CPU evaluation.

## 2026-11-26 16:46 — 50% pruning + full healing (experiment)

**Run:** 18 of 36 layers removed (2, 16–21, 24–34). Healed with QLoRA on all 1,577 examples for 1 epoch: **38.2 min, 4.2 GB VRAM**. Validation loss 1.155 (half epoch) → **0.960** (25%: 0.440; 33%: 0.846). GGUF Q4_K_M **1.41 GB**.

**The stall is explained by power management:** with the new instrumentation (per-step `progress.log`, a SIGUSR1 stack dump, and `training/watchdog.sh`), the restarted run went through the half-epoch point that had stalled both unattended runs, with no stall. That supports the Windows GPU power-management explanation over a bug in the training code.

| Qwen3-4B | Layers | File | CPU RAM | CPU prompt / gen tok/s | CPU latency | Behaviour | Exact refusal | Cites | Groundedness | hard_neg | gen | seed | partial | Flagged | GPU latency | VRAM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Original | 36 | 2.50 GB | 4.67 GB | 44 / 9.0 | 21.8 s | 99% | 97% | 100% | 74% | 23/24 | 24/24 | 24/24 | 7/7 | 20 | 1.26 s | 3.19 GB |
| **25% + healed (full)** | 27 | 1.95 GB | 3.61 GB | 59 / 11.5 | 15.3 s | **98%** | 100% | 100% | **91%** | 24/24 | 22/24 | 24/24 | 7/7 | **15** | 0.75 s | 2.53 GB |
| 33% + healed (600) | 24 | 1.77 GB | 3.26 GB | 68 / 13.1 | 15.3 s | 90% | 100% | 94% | 66% | 24/24 | 21/24 | 22/24 | 3/7 | 42 | 0.72 s | 2.31 GB |
| 50% + healed (full) | 18 | 1.41 GB | **2.55 GB** | 89 / 17.0 | **8.7 s** | **56%** | 89% | 100% | **49%** | 21/24 | **7/24** | **11/24** | 2/7 | 74 | 0.34 s | 1.87 GB |

**What happens at 50%**
- **Healing restores the format but not the comprehension.** Every answer is cited and refusals keep the exact wording, but the model **refuses most answerable questions** (gen 7/24, seed 11/24). When it does answer, it is often unsupported or incoherent (groundedness 49%), e.g. "Migraines occur in many people, but it is not necessarily the cause of migraine [2]. The sources do not say how much migranes occur in every person."
- The efficiency gains are large: RAM −45% (2.55 GB), CPU latency −60% (8.7 s), generation +89% (17 tok/s). But the fine-tuned Qwen3.5-0.8B is better on both axes (0.96 GB, 4.3 s, 99% behaviour).

**Pruning curve conclusion:** quality holds at 25% (the deep, redundant block 25–33), drops at 33% (once mid-network layers 16 and 20 go), and collapses at 50% (early and middle layers, including layer 2). **25% + full healing is the recommended pruned model.**

## 2026-11-26 19:02 — New track: Qwen3.5-2B (branch `qwen35-2b`)

**Motivation (user):** the fine-tuned 0.8B is accurate but its answers read like basic line extraction, while Qwen3-4B gives richer answers. Can a ~2B model get close to the 4B, with fine-tuning and pruning?

**Baseline richness on test_v2 (GPU, v1 + normalization):**

| Model | Behaviour | Cites | Groundedness | Words | Sentences | Distinct sources cited per answer | hard_neg | gen | Flagged |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B base | 94% | 12% | 82% | 45 | 1.7 | 0.4 | 17/24 | 24/24 | 79 |
| Qwen3.5-0.8B fine-tuned | 99% | 100% | 92% | 59 | 3.1 | 2.0 | 24/24 | 23/24 | 7 |
| **Qwen3.5-2B base** | 96% | 100% | 75% | **72** | **3.3** | **2.5** | 19/24 | 24/24 | 21 |
| Qwen3-4B base | 99% | 100% | 74% | 79 | 3.8 | 2.7 | 23/24 | 24/24 | 20 |

- The base 2B is already close to the 4B in answer richness (words, sentences, number of sources combined) and cites every answer. Its weakness is hard negatives (19/24).
- Caveat: the training data caps answers at 2–4 sentences and 90 words (56 on average). Fine-tuning pulls answers towards that style; healing on it shortened the 4B's answers from 79 to 55 words. So 1 epoch is used, and answer length is a separate lever if richer answers are wanted.

**Plan:**
1. Fine-tune Qwen3.5-2B, 1 epoch (running, with the watchdog).
2. **Block-prune** Qwen3.5-2B. Its 24 layers repeat [3 Gated-DeltaNet linear-attention + 1 full-attention], so `prune.py --block-size 4` scores and drops whole 4-layer blocks, keeping the pattern llama.cpp expects. `prune.py` now also handles multimodal checkpoints (`model.language_model.layers.N`, nested `text_config`).
3. Fine-tune the pruned model (task fine-tuning and healing in one step).
4. Compare 0.8B-ft, 2B-ft, 2B-pruned-ft, 4B-pruned-ft and 4B on quality, richness, RAM and CPU latency.

## 2026-11-26 20:27 — Qwen3.5-2B results and blind LLM-judge evaluation (`results/judge-v1/`)

**2B runs:**
- **Fine-tune** (`qwen35-2b-ft-v1`): 1 epoch, all 1,577 examples, validation loss 0.257 → **0.248**, about 30 min.
- **Block-pruned** (`qwen35-2b-pruned17`). Block influence per 4-layer block: 0–3 = 0.960, 4–7 = 0.291, **8–11 = 0.214 (dropped)**, 12–15 = 0.270, 16–19 = 0.216, 20–23 = 0.510. That leaves 20 layers. Fine-tuned on the full set: validation loss 0.323, GGUF 1.13 GB (only −11%, because the 248k-token embedding dominates at this size).

**Judge method:** 10 Claude Opus 5.5 agents, **blind** (answers shuffled under letters A–H per item; the key is kept in `key.json`). All 114 test_v2 items × 8 models = **912 judgements**, rubric in `eval/JUDGE_SPEC.md`: faithfulness, citation accuracy, completeness, richness and fluency (1–5), plus whether the answer-or-refuse decision was correct.

| Model | Decision correct | Faithfulness | Citation accuracy | Completeness | Richness | Fluency | **Mean** | Richness (answerable only) | Completeness (answerable only) |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B base | 95% | 4.27 | 2.38 | 3.94 | 2.77 | 4.85 | 3.64 | 2.74 | 3.58 |
| Qwen3.5-0.8B fine-tuned | 99% | 4.67 | 4.71 | 4.61 | 3.43 | 4.82 | 4.45 | 3.64 | 4.42 |
| Qwen3.5-2B base | 99% | 4.46 | 4.25 | 4.46 | 3.49 | 4.75 | 4.28 | 3.73 | 4.26 |
| **Qwen3.5-2B fine-tuned** | 97% | **4.91** | **4.85** | 4.54 | 3.32 | **4.90** | **4.51** | 3.48 | 4.31 |
| Qwen3.5-2B pruned 17% + fine-tuned | 96% | 4.66 | 4.57 | 4.08 | 2.88 | 4.58 | 4.15 | 2.82 | 3.64 |
| **Qwen3-4B base** | 98% | 4.56 | 4.46 | **4.85** | **3.89** | 4.86 | **4.52** | **4.32** | **4.83** |
| Qwen3-4B pruned 25% + healed | 98% | 4.68 | 4.66 | 4.40 | 3.11 | 4.54 | 4.28 | 3.16 | 4.12 |
| Qwen3-4B pruned 50% + healed | 51% | 3.98 | 3.11 | 2.36 | 1.62 | 3.98 | 3.01 | 1.06 | 1.30 |

**Findings**
1. **The fine-tuned 2B ties the 4B base on overall judge score (4.51 vs 4.52)**, winning on faithfulness (4.91 vs 4.56) and citation accuracy (4.85 vs 4.46). It is the **most faithful model tested**.
2. **The 4B base is still the richest and most complete** (richness 4.32 and completeness 4.83 on answerable items). Its judge notes show the cost: occasional invented details, e.g. *"invents triptans, triggers, preventive treatment"*.
3. **Fine-tuning on our dataset trades richness for faithfulness in models that are already capable.** The 2B's richness fell from 3.73 to 3.48 (its answers went from 72 to 53 words); the 0.8B's rose from 2.74 to 3.64, because its base answers were bare. The training targets (2–4 sentences, mean 56 words) cap richness.
4. **Pruning costs richness first.** The 4B at 25% drops from 4.32 to 3.16 richness while staying faithful (4.68), and the 2B at 17% drops from 3.48 to 2.82. Behaviour metrics hid this; the judge exposes it.
5. **50% pruning collapses**, as the automatic metrics showed: 51% correct decisions and 31 "wrong refusal" notes.
6. The judge's decision accuracy agrees closely with the automatic metric (e.g. 0.8B-ft 99/99%, 4B 98/99%, 50% 51/56%), which supports the automatic metric. The judge additionally catches invented facts, misattributed citations, self-contradicting answers and garbled text.

**Recommendation for "a 2B close to the 4B":** use the **fine-tuned 2B**, which matches the 4B's overall quality and is more faithful. To also close the *richness* gap, the lever is the **training targets**: regenerate the answerable and partial answers in a richer style (3–5 sentences, about 80–120 words, combining 2–3 sources) and fine-tune the 2B on those.

## 2026-11-26 20:30 — CPU cost vs judge quality (all candidate models)

CPU = the deployment target: 8 threads, first 10 test_v2 items. Judge scores are from `results/judge-v1/` (all 114 items).

| Model | File | CPU RAM | CPU prompt / gen tok/s | CPU latency | Judge mean | Faithfulness | Richness (answerable) |
|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B fine-tuned | 0.53 GB | 0.96 GB | 334 / 41.4 | **4.3 s** | 4.45 | 4.67 | 3.64 |
| Qwen3.5-2B base | 1.28 GB | 1.95 GB | 139 / 19.4 | 11.6 s | 4.28 | 4.46 | 3.73 |
| **Qwen3.5-2B fine-tuned** | 1.27 GB | **2.04 GB** | 153 / 21.4 | **9.1 s** | **4.51** | **4.91** | 3.48 |
| Qwen3.5-2B pruned 17% + fine-tuned | 1.13 GB | 1.80 GB | 189 / 25.1 | 7.3 s | 4.15 | 4.66 | 2.82 |
| Qwen3-4B pruned 25% + healed | 1.95 GB | 3.61 GB | 59 / 11.5 | 15.3 s | 4.28 | 4.68 | 3.16 |
| Qwen3-4B base | 2.50 GB | 4.67 GB ❌ | 44 / 9.0 | 21.8 s | **4.52** | 4.56 | **4.32** |

**Takeaway:** the **fine-tuned Qwen3.5-2B gives 4B-level overall quality (4.51 vs 4.52) at 44% of the 4B's RAM and 42% of its CPU latency**, and is the most faithful model tested. The 4B is still richer; closing that gap needs richer training targets, not a bigger model.

## 2026-11-29 20:32 — Repository restructured (branch `restructure`)

The root now holds only `README.md`, the environments (`.venv/`, `.venv-train/`) and the git files. Everything else moved into step folders:

| Before | After |
|---|---|
| `app.py`, `agent.py`, `requirements.txt` | `inference-app/` |
| `search.py`, `extract.py`, `rank.py`, `pipeline.py`, `prompts.py` | `inference-app/core/` (+ new `paths.py`) |
| `test_*.py`, `pytest.ini` | `inference-app/tests/` (+ `conftest.py`) |
| `models/<name>/`, `scripts/download_models.py`, `tools/llama.cpp*` | `models/gguf/<name>/`, `models/download_models.py`, `models/llama.cpp/{cpu,cuda,src}` |
| `datagen/`, `data/`, `training/*.py`, `training/runs`, `training/.venv` | `train/data-generation/`, `train/data/`, `train/scripts/`, `train/runs/`, `.venv-train/` |
| `eval/*.py`, `eval/JUDGE_SPEC.md`, `frontier/`, `results/` | `eval/scripts/`, `eval/judge/`, `eval/frontier/`, `eval/results/` |
| `results/PROGRESS.md` | `docs/PROGRESS.md` (this file) |

- **Paths:** every script now takes its paths from `inference-app/core/paths.py`. Package-style imports (`eval.metrics`, `frontier.make_prompts`) became plain module imports.
- **Removed:** the empty `model.py` and the Python caches. Its outdated tests were replaced with tests for `prompts.py` and the agent retry loop.
- **Verified:**
  - pytest: 18/18 passed
  - `run_eval` on the GPU, `rescore` and `import_judgements` work
  - `build_dataset` reproduces byte-identical `train/val/test_v2` (md5 check)
  - `finetune`, `prune` and `export` start
  - `download_models` finds the existing files
  - the app loads with all 13 models
- **Git:** `.gitignore` was rewritten for the new layout (weights, adapters, checkpoints, llama.cpp builds, server logs and environments stay local). A dry-run `git add -A` stages 2,037 files totalling 97 MB, with none over 23 MB. The index was cleared before the move (no files were touched), so nothing is staged.
- Left behind: `training/runs/qwen3-4b-pruned25-healed-full/merged/model-00001-of-00003.safetensors` (4 GB) is locked by a Windows process. Its GGUF export is already in `models/gguf/`, so nothing depends on it.

Historical entries above still use the old paths.

## 2026-12-02 02:40 — Disk cleanup (103 GB folder)

**Where the space went:**

| Location | Size | What it was |
|---|---|---|
| `train/runs/` | 45 GB | full-precision `pruned/` and `merged/` weights |
| `.git/` | 37 GB | the same weights, committed in `98f0eaf` (52 GB of files in its tree) |
| `models/gguf/` | 19 GB | the GGUF models |
| `.venv-train/` | 7.3 GB | the training environment |

**1. Git history rewritten** (local only; the commits were never pushed). The two commits on top of `93d2ce3` were rebuilt without `training/runs/**/{merged,pruned,adapter,checkpoints}`, `*.safetensors`, `pid` and `stack.txt`. Small run records (configs, training logs, layer scores, progress logs) were kept. Authors, dates and messages are unchanged.
- `98f0eaf` → `e718905` (branches `qwen35-2b` and `restructure`) and `be5ecb1` → `59e8764` (`restructure`).
- Each tree is now 103 MB instead of 52 GB, and nothing outside `training/runs/` changed.
- 130 weight entries were removed from the index.
- **Pending:** the orphaned objects (about 36 GB) are only freed after `git reflog expire --expire=now --all && git gc --prune=now`. That irreversible step was left for the user to run.

**2. Weights deleted:** `train/runs/*/pruned` and `*/merged` (45 GB), so `train/runs/` is now 537 MB. Every healed or fine-tuned run's GGUF is in `models/gguf/`. The unhealed prunes (33%, 50%, 2B block) can be regenerated with `train/scripts/prune.py` from the saved `layer_scores.json`. LoRA adapters are kept, so merged weights can be rebuilt by merging an adapter into its base.
- **Done (2026-12-02 03:13):** the user ran `git gc`. `.git` went from 37 GB to **51 MB**, and the project folder from 103 GB to **28 GB**.
- **2026-12-02 03:34**: removed `.claude/` from all git history (commits from `93d2ce3` onward rewritten) and force-pushed `restructure` and `fewshot-and-dataset`. `.claude/` is now in `.gitignore` and stays local only.
