# 4. Fine-tuning Qwen3.5-0.8B

## Goal
Teach the smallest model to cite every sentence, refuse hard negatives, answer partial questions correctly and stay brief, **without examples in the prompt**. That saves the +2.2 s of CPU time per question that the 5-example prompt costs.

## Setup
| Item | Value |
|---|---|
| Base model | `Qwen/Qwen3.5-0.8B` (Hugging Face, bf16) |
| Method | LoRA, r=16, alpha=32, dropout 0.05, all linear layers (10.8M trainable of 763M, 1.4%) |
| Data | `train/data/train.jsonl` (1,579) / `train/data/val.jsonl` (87), prompt `v1` (0 examples) |
| Template | the model's own chat template, thinking off; **loss on answer tokens only** |
| Optimiser | lr 2e-4, cosine schedule, 5% warmup, 3 epochs, batch 1 × 16 gradient accumulation, bf16 |
| Hardware | RTX 4070 Laptop (8 GB), WSL2 |
| Software | torch 2.11 + CUDA 12.8, transformers 5.24, peft 0.22, flash-linear-attention 0.6 |

```bash
.venv-train/bin/python train/scripts/finetune.py --name qwen35-08b-ft-v1 --epochs 3 --grad-checkpointing
.venv-train/bin/python train/scripts/export.py --run qwen35-08b-ft-v1 --quants Q4_K_M Q8_0
python eval/scripts/run_eval.py --run test-v2-ft --gpu --testset eval/data/test_v2.jsonl --normalize-refusal \
    --models qwen35-08b-ft-v1-q4_k_m
```

## Engineering problems solved
| Problem | Cause | Fix |
|---|---|---|
| `TypeError: warmup_ratio` | transformers 5 API change | warmup given as a number of steps |
| CUDA out of memory (tried to allocate 6.1 GB) | the 248k-token vocabulary × ~1,400 tokens × batch 4 needs about 8 GB of logits | compute logits **only for the answer span** (`logits_to_keep`), batch 1 with gradient accumulation |
| about 3 s per example | Qwen3.5's Gated-DeltaNet layers used the slow PyTorch fallback | installed `flash-linear-attention` kernels: **0.7 s per example** |
| 7.8 GB VRAM without checkpointing (spilling) | activations | gradient checkpointing on: **2.2 GB** |

## Smoke test (64 examples, 1 epoch)
Validation loss fell from 0.65 to 0.47 within one partial epoch. It took 1.2 minutes with 2.2 GB peak VRAM.

## Full run
**48.8 min on the RTX 4070 Laptop, 2.19 GB peak VRAM**, 1,577 examples × 3 epochs.

| Epoch | 0.5 | 1.0 | 2.0 | 2.5 | 3.0 |
|---|---|---|---|---|---|
| Validation loss | 0.307 | **0.289** | 0.294 | 0.358 | 0.353 |

Validation loss is lowest after 1 epoch (mild overfitting afterwards), but the behaviour metrics are near the ceiling, so the 3-epoch model was kept. The exported GGUF Q4_K_M is **0.53 GB**, the same size as the base model's.

## Results on test_v2 (114 items, GPU, 0 examples in the prompt)
| Model | Right decision | Cites | Groundedness | Hard negatives refused | Generated Qs answered | Flagged |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B base | 94% | 12% | 82% | 17/24 | 24/24 | 79/114 |
| Qwen3.5-0.8B base + 5 examples | 76% | 92% | 68% | 23/24 | 7/24 | 47/114 |
| **Qwen3.5-0.8B fine-tuned** | **99%** | **100%** | **92%** | **24/24** | 23/24 | **7/114** |
| Qwen3-4B base (reference) | 99% | 100% | 74% | 23/24 | 24/24 | 20/114 |

The fine-tuned 0.8B matches Qwen3-4B's behaviour at a fifth of the size and about a third of the latency, with no prompt examples. That removes the +2.2 s per question that the 5-example prompt costs on the CPU.

Remaining flags: 1 false refusal ("What are some common types of advertising?") and 6 answers with one uncited sentence.
