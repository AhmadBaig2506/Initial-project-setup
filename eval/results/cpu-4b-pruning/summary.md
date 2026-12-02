# Results: cpu-4b-pruning

Test set: `eval/data/test_v2.jsonl` (10 items). Local models: llama.cpp CPU, 8 threads, context 4096, temperature 0. Frontier models: answers pasted from a chat interface (no speed or RAM figures).

| Model | Params | Prompt | File GB | Device | Peak RAM MB | Peak VRAM MB | Behaviour acc | Answers (answerable) | Refuses (unanswerable) | Exact refusal text | Has citations | Citations valid | Sentence coverage | Groundedness | Off-topic | Words | Prompt tok/s | Gen tok/s | Latency s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-2b | 2B | v1+norm | 1.28 | cpu | 1997 | - | 90% | 100% | 75% | 50% | 100% | 100% | 93% | 76% | 0 | 70 | 139 | 19.4 | 11.6 |
| qwen3-4b-instruct-2507 | 4B | v1+norm | 2.50 | cpu | 4781 | - | 100% | 100% | 100% | 100% | 100% | 100% | 94% | 73% | 0 | 64 | 44 | 9.0 | 21.8 |
| qwen35-08b-ft-v1-q4_k_m | Qwen3.5-0.8B | v1+norm | 0.53 | cpu | 982 | - | 100% | 100% | 100% | 100% | 100% | 100% | 89% | 92% | 0 | 46 | 334 | 41.4 | 4.3 |
| qwen3-4b-pruned25-healed-q4_k_m | pruned | v1+norm | 1.95 | cpu | 3701 | - | 100% | 100% | 100% | 100% | 100% | 100% | 80% | 68% | 0 | 79 | 59 | 11.7 | 19.8 |
| qwen3-4b-pruned33-healed-q4_k_m | pruned | v1+norm | 1.77 | cpu | 3336 | - | 100% | 100% | 100% | 100% | 83% | 100% | 74% | 51% | 1 | 75 | 68 | 13.1 | 15.3 |
| qwen3-4b-pruned25-healed-full-q4_k_m | pruned | v1+norm | 1.95 | cpu | 3700 | - | 100% | 100% | 100% | 100% | 100% | 100% | 86% | 84% | 0 | 44 | 59 | 11.5 | 15.3 |
| qwen3-4b-pruned50-healed-full-q4_k_m | pruned | v1+norm | 1.41 | cpu | 2614 | - | 50% | 17% | 100% | 100% | 100% | 100% | 50% | 50% | 0 | 27 | 89 | 17.0 | 8.7 |
| qwen35-2b-ft-v1-q4_k_m | Qwen3.5-2B | v1+norm | 1.27 | cpu | 2089 | - | 100% | 100% | 100% | 100% | 100% | 100% | 86% | 90% | 0 | 46 | 153 | 21.4 | 9.1 |
| qwen35-2b-pruned17-ft-q4_k_m | pruned | v1+norm | 1.13 | cpu | 1840 | - | 100% | 100% | 100% | 100% | 100% | 100% | 89% | 79% | 0 | 44 | 189 | 25.1 | 7.3 |

- **Behaviour acc**: answered answerable questions and refused unanswerable ones.
- **Citations valid**: no citation points to a source number that doesn't exist.
- **Sentence coverage**: share of answer sentences with a citation.
- **Groundedness**: share of an answer's content words found in the passages it cites (a rough proxy for not using outside knowledge).
- **Peak RAM**: peak resident memory of the llama-server process.
- **Exact refusal text**: on unanswerable items, replied exactly "The sources do not contain the answer."
- **Prompt**: prompt variant from `prompts.py` (+norm = paraphrased refusals replaced by the exact text).
