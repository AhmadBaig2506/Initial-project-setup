"""
Build blind judging batches: for each test item, the sources, the question
and every model's answer under shuffled labels (A, B, C, ...).

    python eval/make_judge_batches.py --run test-v2-0shot --models m1 m2 ... --name judge-v1

Writes:
    results/<name>/batches/judge_NN.md    input for judge agents (eval/JUDGE_SPEC.md)
    results/<name>/key.json               label -> model mapping per item (hidden from judges)
Judges write results/<name>/labels/judge_NN.jsonl; then run eval/import_judgements.py.
"""

import argparse
import json
import random
import sys
from pathlib import Path

_REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_REPO / "inference-app" / "core"))
sys.path.insert(0, str(_REPO / "eval" / "scripts"))
from paths import *  # noqa: E402,F401,F403
ROOT = REPO

from prompts import format_passages  # noqa: E402

RESULTS = RESULTS
TESTSET = EVAL_DATA / "test_v2.jsonl"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", default="test-v2-0shot")
    parser.add_argument("--models", nargs="+", required=True)
    parser.add_argument("--name", default="judge-v1")
    parser.add_argument("--batch-size", type=int, default=12)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    items = [json.loads(line) for line in open(TESTSET, encoding="utf-8")]
    answers = {}
    for model in args.models:
        path = RESULTS / args.run / model / "answers.jsonl"
        answers[model] = {json.loads(l)["id"]: json.loads(l)["answer"]
                          for l in open(path, encoding="utf-8")}

    out = RESULTS / args.name
    (out / "batches").mkdir(parents=True, exist_ok=True)
    (out / "labels").mkdir(parents=True, exist_ok=True)

    rng = random.Random(args.seed)
    key = {}
    blocks = []
    for item in items:
        models = [m for m in args.models if item["id"] in answers[m]]
        rng.shuffle(models)
        labels = [chr(ord("A") + i) for i in range(len(models))]
        key[item["id"]] = dict(zip(labels, models))
        answer_text = "\n\n".join(
            f"**Answer {label}:**\n{answers[model][item['id']] or '(empty)'}"
            for label, model in zip(labels, models))
        blocks.append((item["id"],
            f"## ITEM {item['id']}\n"
            f"Reference label: {item['label']}\n\n"
            f"Sources:\n\n{format_passages(item['passages'])}\n\n"
            f"Question: {item['question']}\n\n{answer_text}"))

    batches = [blocks[i:i + args.batch_size] for i in range(0, len(blocks), args.batch_size)]
    for number, batch in enumerate(batches, start=1):
        name = f"judge_{number:02d}"
        header = (f"# Judging {name}\n\nFollow `eval/judge/JUDGE_SPEC.md` exactly.\n\n"
                  f"Write your output to: {out / 'labels' / (name + '.jsonl')}\n\n"
                  f"Items: {len(batch)} ({', '.join(i for i, _ in batch)}). "
                  f"Answers per item: up to {len(args.models)}.\n")
        (out / "batches" / f"{name}.md").write_text(
            header + "\n\n" + "\n\n---\n\n".join(b for _, b in batch) + "\n",
            encoding="utf-8")

    (out / "key.json").write_text(json.dumps(
        {"run": args.run, "models": args.models, "key": key}, indent=1))
    print(f"{len(items)} items x {len(args.models)} models -> {len(batches)} batches "
          f"in {(out / 'batches').relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
