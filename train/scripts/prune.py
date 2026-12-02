"""
Depth pruning: score each decoder layer and remove the least important ones.

    training/.venv/bin/python training/prune.py --name qwen3-4b-pruned25 --drop-frac 0.25
    training/.venv/bin/python training/prune.py --name qwen3-4b-pruned25 --scores-only

Step 1 (scoring, GPU): the model is loaded in 4-bit and run on calibration
examples from data/train.jsonl. Each layer gets a Block Influence score,
1 - mean cosine similarity between the layer's input and output hidden
states (ShortGPT). Low BI = the layer barely changes its input, so it is
the cheapest to remove. The first and last layers are never removed.

Step 2 (pruning, streaming): the original safetensors shards are copied
tensor by tensor, skipping removed layers and renumbering the rest, so the
full model never has to fit in RAM. config.json gets the new layer count.

Output: training/runs/<name>/pruned/ (a normal HF model folder) and
training/runs/<name>/layer_scores.json. Heal it with:
    training/finetune.py --name <name>-healed --model training/runs/<name>/pruned --load-4bit
"""

import argparse
import json
import sys
import re
import shutil
from pathlib import Path

import torch
from huggingface_hub import snapshot_download
from safetensors import safe_open
from safetensors.torch import save_file

_REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_REPO / "inference-app" / "core"))
from paths import *  # noqa: E402,F401,F403
ROOT = REPO
RUNS = RUNS
# Matches decoder layers in plain (model.layers.N) and multimodal
# (model.language_model.layers.N) checkpoints; mtp.* / visual.* are untouched.
LAYER_KEY = re.compile(r"^(model\.(?:language_model\.)?layers\.)(\d+)(\..*)$")


def render(tokenizer, messages):
    try:
        return tokenizer.apply_chat_template(messages, tokenize=False,
                                             enable_thinking=False)
    except TypeError:
        return tokenizer.apply_chat_template(messages, tokenize=False)


def decoder_layers(model):
    """Find the decoder layer list in plain or nested model classes."""
    for path in ("model.layers", "model.language_model.layers", "language_model.model.layers"):
        obj = model
        try:
            for part in path.split("."):
                obj = getattr(obj, part)
            return obj
        except AttributeError:
            continue
    raise AttributeError("could not find decoder layers")


@torch.no_grad()
def score_layers(model_id, n_examples, max_len, block_size=1):
    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

    tokenizer = AutoTokenizer.from_pretrained(model_id)
    model = AutoModelForCausalLM.from_pretrained(
        model_id, device_map={"": 0},
        quantization_config=BitsAndBytesConfig(
            load_in_4bit=True, bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.bfloat16),
    )
    model.eval()
    layers = decoder_layers(model)
    n_units = len(layers) // block_size
    sums = [0.0] * n_units
    counts = [0] * n_units
    block_inputs = {}

    # A unit is one layer (block_size=1) or a block of consecutive layers;
    # its score compares the hidden state entering its first layer with the
    # one leaving its last layer.
    def pre_hook(unit):
        def fn(module, args, kwargs):
            block_inputs[unit] = (args[0] if args else kwargs["hidden_states"]).float()
        return fn

    def post_hook(unit):
        def fn(module, args, kwargs, output):
            hidden_out = output[0] if isinstance(output, tuple) else output
            cos = torch.nn.functional.cosine_similarity(
                block_inputs.pop(unit), hidden_out.float(), dim=-1)
            sums[unit] += cos.sum().item()
            counts[unit] += cos.numel()
        return fn

    handles = []
    for unit in range(n_units):
        first, last = layers[unit * block_size], layers[unit * block_size + block_size - 1]
        handles.append(first.register_forward_pre_hook(pre_hook(unit), with_kwargs=True))
        handles.append(last.register_forward_hook(post_hook(unit), with_kwargs=True))

    records = [json.loads(line) for line in
               open(TRAIN_DATA / "train.jsonl", encoding="utf-8")][:n_examples]
    for record in records:
        ids = tokenizer(render(tokenizer, record["messages"]), return_tensors="pt",
                        truncation=True, max_length=max_len).input_ids.to(0)
        model(ids)

    for handle in handles:
        handle.remove()

    scores = [1 - s / c for s, c in zip(sums, counts)]
    del model
    torch.cuda.empty_cache()
    return scores


def prune_shards(model_id, drop, out_dir):
    src = Path(snapshot_download(model_id, allow_patterns=[
        "*.safetensors", "*.json", "*.txt", "*.model", "*.jinja", "merges.txt"]))
    out_dir.mkdir(parents=True, exist_ok=True)

    config = json.loads((src / "config.json").read_text())
    text_cfg = config.get("text_config", config)  # nested in multimodal configs
    n_layers = text_cfg["num_hidden_layers"]
    keep = [i for i in range(n_layers) if i not in drop]
    remap = {old: new for new, old in enumerate(keep)}

    weight_map = {}
    for shard in sorted(src.glob("*.safetensors")):
        tensors = {}
        with safe_open(shard, framework="pt") as f:
            for key in f.keys():
                match = LAYER_KEY.match(key)
                if match:
                    old = int(match.group(2))
                    if old in drop:
                        continue
                    key_out = f"{match.group(1)}{remap[old]}{match.group(3)}"
                else:
                    key_out = key
                tensors[key_out] = f.get_tensor(key)
        save_file(tensors, out_dir / shard.name, metadata={"format": "pt"})
        weight_map.update({k: shard.name for k in tensors})
        print(f"  {shard.name}: kept {len(tensors)} tensors")
        del tensors

    text_cfg["num_hidden_layers"] = len(keep)
    if isinstance(text_cfg.get("layer_types"), list):
        text_cfg["layer_types"] = [text_cfg["layer_types"][i] for i in keep]
    (out_dir / "config.json").write_text(json.dumps(config, indent=2))

    (out_dir / "model.safetensors.index.json").write_text(json.dumps(
        {"metadata": {}, "weight_map": weight_map}, indent=2))

    for extra in src.iterdir():
        if extra.suffix != ".safetensors" and extra.name not in (
                "config.json", "model.safetensors.index.json"):
            shutil.copyfile(extra, out_dir / extra.name)
            (out_dir / extra.name).chmod(0o644)

    return n_layers, keep


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True)
    parser.add_argument("--model", default="Qwen/Qwen3-4B-Instruct-2507")
    parser.add_argument("--drop-frac", type=float, default=0.25)
    parser.add_argument("--calib", type=int, default=64)
    parser.add_argument("--max-len", type=int, default=2048)
    parser.add_argument("--scores-only", action="store_true")
    parser.add_argument("--block-size", type=int, default=1,
                        help="prune whole blocks of N layers (4 for Qwen3.5: 3 linear + 1 full attention)")
    args = parser.parse_args()

    run_dir = RUNS / args.name
    run_dir.mkdir(parents=True, exist_ok=True)
    scores_path = run_dir / "layer_scores.json"

    if scores_path.exists():
        scores = json.loads(scores_path.read_text())["block_influence"]
        print(f"Using saved scores from {scores_path.relative_to(ROOT)}")
    else:
        scores = score_layers(args.model, args.calib, args.max_len, args.block_size)

    n_units = len(scores)
    n_drop_units = max(1, round(n_units * args.drop_frac))
    candidates = sorted(range(1, n_units - 1), key=lambda i: scores[i])
    drop_units = sorted(candidates[:n_drop_units])
    drop = sorted(u * args.block_size + j for u in drop_units for j in range(args.block_size))

    scores_path.write_text(json.dumps({
        "model": args.model, "calibration_examples": args.calib,
        "block_influence": scores, "block_size": args.block_size,
        "drop_frac": args.drop_frac, "dropped": drop,
    }, indent=2))

    unit = "block" if args.block_size > 1 else "layer"
    print(f"Block influence per {unit} (lower = less important):")
    for i, s in enumerate(scores):
        span = (f"layers {i * args.block_size}-{i * args.block_size + args.block_size - 1}"
                if args.block_size > 1 else f"layer {i:2d}")
        print(f"  {span}: {s:.4f}{'  <- drop' if i in drop_units else ''}")

    if args.scores_only:
        return

    total, keep = prune_shards(args.model, set(drop), run_dir / "pruned")
    print(f"Pruned {len(drop)}/{total} layers -> {len(keep)} layers. "
          f"Saved to {(run_dir / 'pruned').relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
