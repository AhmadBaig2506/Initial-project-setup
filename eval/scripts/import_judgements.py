"""
Un-blind judge scores and summarise them per model.

    python eval/import_judgements.py --name judge-v1

Reads results/<name>/key.json and results/<name>/labels/*.jsonl.
Writes results/<name>/scores.jsonl (one line per item x model) and
results/<name>/report.md (means per model, overall and by item type).
"""

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

_REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_REPO / "inference-app" / "core"))
sys.path.insert(0, str(_REPO / "eval" / "scripts"))
from paths import *  # noqa: E402,F401,F403
ROOT = REPO
RESULTS = RESULTS
TESTSET = EVAL_DATA / "test_v2.jsonl"
SCORES = ["faithfulness", "citation_accuracy", "completeness", "richness", "fluency"]


def mean(values):
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", default="judge-v1")
    args = parser.parse_args()

    out = RESULTS / args.name
    key = json.loads((out / "key.json").read_text())
    items = {json.loads(l)["id"]: json.loads(l) for l in open(TESTSET, encoding="utf-8")}

    rows, problems = [], []
    for path in sorted((out / "labels").glob("*.jsonl")):
        for n, line in enumerate(open(path, encoding="utf-8"), start=1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
                model = key["key"][row["item_id"]][row["label"]]
            except (json.JSONDecodeError, KeyError) as error:
                problems.append(f"{path.name}:{n} {error}")
                continue
            row["model"] = model
            row["type"] = items[row["item_id"]]["type"]
            rows.append(row)

    with open(out / "scores.jsonl", "w", encoding="utf-8") as file:
        for row in rows:
            file.write(json.dumps(row, ensure_ascii=False) + "\n")

    by_model = defaultdict(list)
    for row in rows:
        by_model[row["model"]].append(row)

    expected = sum(len(v) for v in key["key"].values())
    lines = [f"# LLM-judge results: {args.name}", "",
             f"Judge: Claude Opus 5.5 agents, blind (answers shuffled under letters per item), "
             f"rubric in `eval/judge/JUDGE_SPEC.md`. Answers from `results/{key['run']}/`. "
             f"{len(rows)} of {expected} judgements imported.", "",
             "| Model | n | Decision correct | Faithfulness | Citation accuracy | "
             "Completeness | Richness | Fluency | Mean of 5 |",
             "|---|---|---|---|---|---|---|---|---|"]
    order = sorted(by_model, key=lambda m: key["models"].index(m))
    for model in order:
        r = by_model[model]
        means = [mean([x.get(s) for x in r]) for s in SCORES]
        lines.append(
            f"| {model} | {len(r)} | {mean([x.get('decision_correct') for x in r]):.0%} | "
            + " | ".join(f"{m:.2f}" for m in means)
            + f" | {mean(means):.2f} |")

    lines += ["", "## Answerable and partial items only (where richness matters)", "",
              "| Model | n | Faithfulness | Completeness | Richness |", "|---|---|---|---|---|"]
    for model in order:
        r = [x for x in by_model[model] if items[x["item_id"]]["label"] != "unanswerable"]
        lines.append(f"| {model} | {len(r)} | "
                     + " | ".join(f"{mean([x.get(s) for x in r]):.2f}"
                                  for s in ["faithfulness", "completeness", "richness"]) + " |")

    lines += ["", "## Most common judge notes per model", ""]
    for model in order:
        notes = defaultdict(int)
        for x in by_model[model]:
            if x.get("note") and x["note"].lower() != "good":
                notes[x["note"]] += 1
        top = sorted(notes.items(), key=lambda kv: -kv[1])[:4]
        lines.append(f"- **{model}**: " + ("; ".join(f"{n} ({c})" for n, c in top) or "no problems noted"))

    if problems:
        lines += ["", f"Import problems ({len(problems)}): " + "; ".join(problems[:10])]
    (out / "report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
