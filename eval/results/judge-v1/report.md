# LLM-judge results: judge-v1

Judge: Claude Opus 5.5 agents, blind (answers shuffled under letters per item), rubric in `eval/JUDGE_SPEC.md`. Answers from `results/test-v2-0shot/`. 912 of 912 judgements imported.

| Model | n | Decision correct | Faithfulness | Citation accuracy | Completeness | Richness | Fluency | Mean of 5 |
|---|---|---|---|---|---|---|---|---|
| qwen3.5-0.8b | 114 | 95% | 4.27 | 2.38 | 3.94 | 2.77 | 4.85 | 3.64 |
| qwen35-08b-ft-v1-q4_k_m | 114 | 99% | 4.67 | 4.71 | 4.61 | 3.43 | 4.82 | 4.45 |
| qwen3.5-2b | 114 | 99% | 4.46 | 4.25 | 4.46 | 3.49 | 4.75 | 4.28 |
| qwen35-2b-ft-v1-q4_k_m | 114 | 97% | 4.91 | 4.85 | 4.54 | 3.32 | 4.90 | 4.51 |
| qwen35-2b-pruned17-ft-q4_k_m | 114 | 96% | 4.66 | 4.57 | 4.08 | 2.88 | 4.58 | 4.15 |
| qwen3-4b-instruct-2507 | 114 | 98% | 4.56 | 4.46 | 4.85 | 3.89 | 4.86 | 4.52 |
| qwen3-4b-pruned25-healed-full-q4_k_m | 114 | 98% | 4.68 | 4.66 | 4.40 | 3.11 | 4.54 | 4.28 |
| qwen3-4b-pruned50-healed-full-q4_k_m | 114 | 51% | 3.98 | 3.11 | 2.36 | 1.62 | 3.98 | 3.01 |

## Answerable and partial items only (where richness matters)

| Model | n | Faithfulness | Completeness | Richness |
|---|---|---|---|---|
| qwen3.5-0.8b | 77 | 4.09 | 3.58 | 2.74 |
| qwen35-08b-ft-v1-q4_k_m | 77 | 4.51 | 4.42 | 3.64 |
| qwen3.5-2b | 77 | 4.26 | 4.26 | 3.73 |
| qwen35-2b-ft-v1-q4_k_m | 77 | 4.87 | 4.31 | 3.48 |
| qwen35-2b-pruned17-ft-q4_k_m | 77 | 4.49 | 3.64 | 2.82 |
| qwen3-4b-instruct-2507 | 77 | 4.40 | 4.83 | 4.32 |
| qwen3-4b-pruned25-healed-full-q4_k_m | 77 | 4.53 | 4.12 | 3.16 |
| qwen3-4b-pruned50-healed-full-q4_k_m | 77 | 3.70 | 1.30 | 1.06 |

## Most common judge notes per model

- **qwen3.5-0.8b**: no citations (28); correct but no citations (2); no citations; single sentence (2); no bracket citations (1)
- **qwen35-08b-ft-v1-q4_k_m**: good; could add risk factors (1); invents steady pulse/breathing; irrelevant discovery detail (1); omits LDL raise from [5]; second sentence tangential (1); good; omits extended host dependence (1)
- **qwen3.5-2b**: correct refusal, not exact wording (2); attributes aura's gradual buildup to prodrome; omits yawning (1); presents record-keeping as treatment; missing treatment not flagged (1); correct refusal but not exact required wording (1)
- **qwen35-2b-ft-v1-q4_k_m**: wrong refusal; sources answer the question (2); good, single source (2); does not flag that treatment info is missing (1); minimal; odd hedge that sources say little else (1)
- **qwen35-2b-pruned17-ft-q4_k_m**: CFCs cited to [1] but come from [3] (2); good but thin (2); good; brief (2); cites [3] but facts are in [4]; list incomplete, repetitive (1)
- **qwen3-4b-instruct-2507**: invents triptans, triggers, preventive treatment; no gap flagged (1); first sentence lacks citation (1); good; somewhat repetitive (1); 'improve gene expression' overstates [4] (1)
- **qwen3-4b-pruned25-healed-full-q4_k_m**: wrong refusal on answerable item (2); good, single source (2); misspells prodrome; omits constipation (1); brief; omits serotonin and risk factors (1)
- **qwen3-4b-pruned50-healed-full-q4_k_m**: wrong refusal on answerable item (31); wrong refusal; sources answer the question (5); refusal on answerable item (5); wrong refusal on partial item (2)
