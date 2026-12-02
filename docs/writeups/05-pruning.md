# 5. Pruning and healing Qwen3-4B

## Goal
Qwen3-4B-Instruct-2507 has the best behaviour (99% right decisions on test_v2, 100% citations) but needs **4.78 GB of RAM and about 34 s per answer on the CPU**. Pruning layers makes it smaller and faster; "healing" (a short fine-tune afterwards) recovers the quality lost.

## Method
1. **Score layers** (`train/scripts/prune.py`). Load the model in 4-bit on the GPU and run 64 training examples through it. For each of the 36 decoder layers, compute its **Block Influence**: BI = 1 − mean cosine similarity between the layer's input and output hidden states (ShortGPT). A low BI means the layer barely changes its input, so it is cheap to remove.
2. **Remove layers.** Drop the lowest-BI 25% (9 layers), never the first or last. This is done by streaming the safetensors shards and renumbering the layers, so the 8 GB bf16 model never has to fit in WSL's 7 GB of RAM.
3. **Heal.** QLoRA fine-tune (4-bit base, LoRA r=16) on the same training data, then a streaming merge of the LoRA weights into the bf16 shards.
4. **Export** to GGUF Q4_K_M and evaluate: RAM, latency, test_v2 quality.
5. **Adjust.** Choose the next pruning amount based on the results at 25%.

```bash
.venv-train/bin/python train/scripts/prune.py --name qwen3-4b-pruned25 --drop-frac 0.25
.venv-train/bin/python train/scripts/finetune.py --name qwen3-4b-pruned25-healed \
    --model train/runs/qwen3-4b-pruned25/pruned --load-4bit --grad-checkpointing --epochs 2
.venv-train/bin/python train/scripts/export.py --run qwen3-4b-pruned25-healed
```

## Variants compared
| Variant | Layers | Expected file (Q4_K_M) |
|---|---|---|
| Original | 36 | 2.50 GB |
| Pruned 25%, not healed | 27 | about 1.9 GB |
| Pruned 25% + healed | 27 | about 1.9 GB |

## Results
### Layer scores (Block Influence, 64 calibration examples)
- Layer 0 (0.878) and layer 35 (0.200) are essential; layers 1–24 score 0.05–0.10.
- **Layers 25–33 score lowest (0.030–0.041)**, a contiguous block of deep layers that barely change the hidden state. These 9 were removed: 36 → 27 layers.

### Size
bf16 8.0 → 6.2 GB; **GGUF Q4_K_M 2.50 → 1.95 GB (−22%)**.

### Before healing (test_v2, GPU)
| Model | Behaviour | Refuses unanswerable | Cites | Groundedness | Off-topic | Words | Latency |
|---|---|---|---|---|---|---|---|
| Original | 99% | 97% | 100% | 74% | 0 | 79 | 1.26 s |
| Pruned 25%, not healed | 70% | 8% | 7% | 44% | 20 | 128 | 3.73 s |

**Sample outputs from the unhealed model:**
> 预警迹象出现在当天或两天前，包括便秘,,,,,,,,,,,,,,,,…
> monary, balancing in)limbmentalcyn eryc,ner)ner eryc,ryc,)))))))…

Removing a quarter of the layers without retraining breaks generation completely, so healing is required.

### After healing (QLoRA, 600 examples, 1 epoch: 22 min, 5.1 GB VRAM)
| Model | File | Right decision | Cites | Groundedness | Hard negatives | GPU latency | VRAM | Flagged |
|---|---|---|---|---|---|---|---|---|
| Original | 2.50 GB | 99% | 100% | 74% | 23/24 | 1.26 s | 3.19 GB | 20 |
| Pruned 25%, not healed | 1.95 GB | 70% | 6% | 44% | 3/24 | 3.73 s | 5.72 GB | 112 |
| **Pruned 25% + healed** | **1.95 GB** | **97%** | **97%** | **79%** | **23/24** | **0.93 s** | **2.53 GB** | 30 |

### CPU (deployment target, 10 questions, 8 threads)
| Model | Peak RAM | Prompt tok/s | Gen tok/s | Latency |
|---|---|---|---|---|
| Original | 4.67 GB ❌ | 44 | 9.0 | 21.8 s |
| **Pruned 25% + healed** | **3.61 GB ✅** | 59 (+34%) | 11.7 (+30%) | 19.8 s |

**Result:** 25% pruning plus healing brings Qwen3-4B under the 4 GB target, with about 30% faster token throughput, for a 2-point drop in behaviour accuracy. The remaining failures are mostly repetition loops (8 of 114) and uncited sentences.

### Engineering notes
- 4-bit QLoRA at batch 1 is slow on this GPU: it averaged about 35% utilisation, because of bitsandbytes dequantization and Python overhead. Without gradient checkpointing it runs out of memory at 8 GB.
- The streaming merge copied read-only tokenizer files from the Hugging Face cache, so saving failed with `Permission denied`. Fixed with `copyfile` and mode 0644.

### Pruning sweep: 25% vs 33%
| Qwen3-4B | Layers | File | CPU RAM | CPU gen tok/s | CPU latency | Right decision | Cites | Groundedness | Flagged |
|---|---|---|---|---|---|---|---|---|---|
| Original | 36 | 2.50 GB | 4.67 GB | 9.0 | 21.8 s | 99% | 100% | 74% | 20 |
| **25% + healed** | 27 | 1.95 GB | **3.61 GB** | 11.7 | 19.8 s | **97%** | 97% | **79%** | 30 |
| 33% + healed | 24 | 1.77 GB | 3.26 GB | 13.1 | 15.3 s | 90% | 94% | 66% | 42 |

At 33% the extra layers removed (16 and 20) come from the middle of the network. Validation loss after healing rises from 0.615 to 0.846, and behaviour drops 7 points for only 0.35 GB less RAM. **25% is the sweet spot**: under the 4 GB target with a 2-point quality cost.

### Final: 25% healed on the full training set (1,577 examples, 57 min, 5.1 GB VRAM, validation loss 0.440)
| Qwen3-4B | CPU RAM | CPU latency | Right decision | Cites | Groundedness | Repetition loops | Hard negatives | Flagged |
|---|---|---|---|---|---|---|---|---|
| Original | 4.67 GB ❌ | 21.8 s | 99% | 100% | 74% | 0 | 23/24 | 20 |
| 25% + healed (600) | 3.61 GB | 19.8 s | 97% | 97% | 79% | 8 | 23/24 | 30 |
| **25% + healed (1,577)** | **3.61 GB ✅** | **15.3 s** | **98%** | **100%** | **91%** | **1** | **24/24** | **15** |

**Outcome:** the final pruned model fits under 4 GB, is 30% faster per answer on the CPU, and has fewer flagged answers than the original. Healing data size mattered: 600 → 1,577 examples cut the repetition loops from 8 to 1. For the device target, the fine-tuned Qwen3.5-0.8B is still preferable: the same behaviour at 0.96 GB of RAM and 4.3 s per answer.

### Experiment: 50% (18 layers) + full healing
| Qwen3-4B | Layers | File | CPU RAM | CPU latency | Right decision | Answerable answered (gen / seed) | Groundedness | Flagged |
|---|---|---|---|---|---|---|---|---|
| Original | 36 | 2.50 GB | 4.67 GB | 21.8 s | 99% | 24/24, 24/24 | 74% | 20 |
| 25% + healed (full) | 27 | 1.95 GB | 3.61 GB | 15.3 s | 98% | 22/24, 24/24 | 91% | 15 |
| 33% + healed (600) | 24 | 1.77 GB | 3.26 GB | 15.3 s | 90% | 21/24, 22/24 | 66% | 42 |
| 50% + healed (full) | 18 | 1.41 GB | 2.55 GB | 8.7 s | **56%** | **7/24, 11/24** | **49%** | 74 |

Healing (38 min, validation loss 0.960) brings back the output *format*: 100% cited, exact refusals. It does not bring back *comprehension*: the model refuses most answerable questions and its answers are often incoherent, e.g. *"Migraines occur in many people, but it is not necessarily the cause of migraine [2]."*

**The pruning curve:** quality holds at 25% (removing the redundant deep block), degrades at 33% (once mid-network layers go), and collapses at 50% (early layers such as layer 2 go too). Healing data cannot replace removed capacity.

### Engineering note: GPU stalls
Two long healing runs stalled while the machine was unattended. Python sat at 100% of one CPU core while the GPU was at 0% and idle power, which looks like the Windows/WSL GPU power state. The 50% run finished normally once restarted with the user present. Training now writes a per-step `progress.log`, dumps its Python stack on `SIGUSR1`, and is monitored by `train/scripts/watchdog.sh` (it dumps the stack and exits if there is no progress for 10 min). For long jobs: keep the laptop plugged in, disable sleep, and set the NVIDIA power mode to "Prefer maximum performance".
