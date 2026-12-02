# 1. Model setup and inference engine

## Goal
Choose small open models that can run on a CPU in under 4 GB of RAM, and set up a reproducible way to run them.

## Candidate selection
We surveyed small instruction-tuned models from 2025–2026. The criteria were:
- an instruction-tuned release
- under 4 GB at 4-bit quantization
- a licence that allows fine-tuning
- strong instruction following (IFEval) rather than knowledge scores (MMLU), since the model must **not** answer from its own knowledge

| Model | Params | Q4_K_M file | Why chosen |
|---|---|---|---|
| Qwen3.5-0.8B | 0.8B | 0.53 GB | smallest; new hybrid Gated-DeltaNet architecture |
| Granite-4.0-H-1B | 1B | 0.90 GB | strong IFEval for its size (78.5); hybrid Mamba/attention |
| Qwen3.5-2B | 2B | 1.28 GB | mid-size Qwen3.5 |
| Qwen3-4B-Instruct-2507 | 4B | 2.50 GB | best-supported 4B; IFEval 83.4 |
| Gemma 3 4B-it | 4B | 2.49 GB | highest reported IFEval (90.2) |

After the first benchmarks, the project focused on **Qwen3.5-0.8B, Granite-4.0-H-1B and Qwen3-4B-Instruct-2507** (small, medium and large; three different architectures).

## Inference engine
- **llama.cpp, pinned to build `b12314`**, using its `llama-server` with an OpenAI-compatible API.
- We chose it over the `llama-cpp-python` bindings because those lag behind llama.cpp, and Qwen3.5 and Granite-H need recent architecture support.
- There are two builds of the same version: CPU (`models/llama.cpp/cpu/`, the deployment target) and CUDA 13.5 (`models/llama.cpp/cuda/`, for fast experiments).
- Each model runs with its own chat template (`--jinja`). Qwen's "thinking" mode is switched off through `chat_template_kwargs`.

## Files
| File | Purpose |
|---|---|
| `models/models.json` | model registry: Hugging Face repo, GGUF file, notes. Fine-tuned and pruned models are added here automatically. |
| `models/gguf/<name>/*.gguf` | weights (git-ignored) |
| `models/download_models.py` | downloads the GGUFs and the llama.cpp binaries |
| `prompts.py` | the single prompt used everywhere (app, data generation, training, evaluation) |

```bash
python models/download_models.py        # ~7.7 GB of models + llama.cpp
```

## Issues found and fixed
- **GPU not visible in WSL.** The Windows NVIDIA display driver was broken: the device was in an error state on the "Microsoft Basic Display Adapter". Reinstalling the driver fixed it, and `nvidia-smi` in WSL now shows the RTX 4070 (8 GB, CUDA 13.5).
- **Peak RAM was overstated.** `llama-server` keeps up to 8 GiB of prompt cache in RAM by default. Every measurement now uses `--cache-ram 0`, which matches a single-user on-device app.
- **Prompt formats differ by model.** The content is byte-identical for every model; only the chat-template wrapper differs. Gemma has no system role, so the system text is merged into the user turn, and Qwen3.5 gets an empty `<think></think>`. This is the correct, fair setup: forcing one shared format would put the other models out of distribution.

## Resource use (CPU, 8 threads, 4,096-token context, Q4_K_M)
| Model | File | Peak RAM | Prompt tok/s | Generation tok/s |
|---|---|---|---|---|
| Qwen3.5-0.8B | 0.53 GB | 0.94 GB | 350 | 44.5 |
| Granite-4.0-H-1B | 0.90 GB | 1.85 GB | 155 | 28.0 |
| Qwen3-4B-2507 | 2.50 GB | **4.78 GB** | 57 | 9.1 |

Qwen3-4B is over the 4 GB RAM target, which is why it is the pruning candidate (see [05-pruning.md](05-pruning.md)).

## Vision-language weights
Qwen3.5 models are vision-language models on Hugging Face (153 of 488 tensors in Qwen3.5-0.8B are the vision encoder). Qwen3-4B-Instruct-2507 is text-only. The GGUF files we run hold only the language model: llama.cpp stores the vision encoder in a separate `mmproj` file, which this project never downloads. The fine-tuned model is also merged text-only. So every model in this project already runs without vision weights, and nothing needed stripping.
