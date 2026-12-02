# Results: test-v2-0shot

Test set: `eval/data/test_v2.jsonl` (114 items). Local models: llama.cpp GPU, 8 threads, context 4096, temperature 0. Frontier models: answers pasted from a chat interface (no speed or RAM figures).

| Model | Params | Prompt | File GB | Device | Peak RAM MB | Peak VRAM MB | Behaviour acc | Answers (answerable) | Refuses (unanswerable) | Exact refusal text | Has citations | Citations valid | Sentence coverage | Groundedness | Off-topic | Words | Prompt tok/s | Gen tok/s | Latency s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-0.8b | 0.8B | v1+norm | 0.53 | gpu | 932 | 767 | 94% | 100% | 81% | 81% | 12% | 100% | 10% | 82% | 1 | 45 | 9635 | 211.5 | 0.3 |
| granite-4.0-h-1b | 1B | v1+norm | 0.90 | gpu | 1230 | 1195 | 86% | 96% | 65% | 65% | 51% | 100% | 47% | 74% | 11 | 40 | 4084 | 136.8 | 0.5 |
| qwen3.5-2b | 2B | v1+norm | 1.28 | gpu | 1646 | 1497 | 96% | 100% | 86% | 81% | 100% | 99% | 97% | 75% | 0 | 72 | 6085 | 120.4 | 0.8 |
| qwen3-4b-instruct-2507 | 4B | v1+norm | 2.50 | gpu | 2770 | 3191 | 99% | 100% | 97% | 97% | 100% | 100% | 93% | 74% | 0 | 79 | 2541 | 69.9 | 1.3 |
| qwen35-08b-ft-v1-q4_k_m | Qwen3.5-0.8B | v1+norm | 0.53 | gpu | 928 | 763 | 99% | 99% | 100% | 100% | 100% | 100% | 97% | 92% | 0 | 59 | 8896 | 194.5 | 0.4 |
| qwen3-4b-pruned25-q4_k_m | qwen3-4b-pruned25 (pruned, not healed) | v1+norm | 1.95 | gpu | 2248 | 5715 | 70% | 100% | 8% | 5% | 6% | 100% | 4% | 44% | 20 | 128 | 3215 | 82.6 | 3.7 |
| qwen3-4b-pruned25-healed-q4_k_m | pruned | v1+norm | 1.95 | gpu | 2248 | 2527 | 97% | 97% | 97% | 97% | 97% | 100% | 88% | 79% | 2 | 60 | 3366 | 86.7 | 0.9 |
| qwen3-4b-pruned33-healed-q4_k_m | pruned | v1+norm | 1.77 | gpu | 2079 | 2305 | 90% | 86% | 100% | 100% | 94% | 100% | 85% | 66% | 5 | 67 | 3687 | 93.1 | 0.7 |
| qwen3-4b-pruned25-healed-full-q4_k_m | pruned | v1+norm | 1.95 | gpu | 2248 | 2526 | 98% | 97% | 100% | 100% | 100% | 100% | 94% | 91% | 0 | 55 | 3294 | 84.9 | 0.8 |
| qwen3-4b-pruned50-healed-full-q4_k_m | pruned | v1+norm | 1.41 | gpu | 1734 | 1865 | 56% | 40% | 89% | 89% | 100% | 100% | 93% | 49% | 0 | 55 | 4918 | 115.4 | 0.3 |
| qwen35-2b-ft-v1-q4_k_m | Qwen3.5-2B | v1+norm | 1.27 | gpu | 1639 | 1523 | 97% | 96% | 100% | 100% | 100% | 100% | 94% | 91% | 0 | 53 | 6285 | 120.5 | 0.6 |
| qwen35-2b-pruned17-ft-q4_k_m | pruned | v1+norm | 1.13 | gpu | 1501 | 1343 | 98% | 97% | 100% | 100% | 100% | 100% | 89% | 89% | 0 | 46 | 7763 | 137.5 | 0.4 |

- **Behaviour acc**: answered answerable questions and refused unanswerable ones.
- **Citations valid**: no citation points to a source number that doesn't exist.
- **Sentence coverage**: share of answer sentences with a citation.
- **Groundedness**: share of an answer's content words found in the passages it cites (a rough proxy for not using outside knowledge).
- **Peak RAM**: peak resident memory of the llama-server process.
- **Exact refusal text**: on unanswerable items, replied exactly "The sources do not contain the answer."
- **Prompt**: prompt variant from `prompts.py` (+norm = paraphrased refusals replaced by the exact text).
