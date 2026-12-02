# Judge spec: grading grounded answers

You are grading answers written by several small language models. For every item you get the numbered **sources [1]–[5]** the models saw, the **question**, and several **answers labelled A, B, C, …**. The labels are shuffled per item, and you do not know which model wrote which answer. Judge every answer independently, against the sources only.

## The rules the models were given
> Answer the question using ONLY the numbered sources provided. Do not use any outside knowledge.
> - Cite every sentence with the source number(s) it comes from, like [1] or [2][3].
> - Keep the answer to 2-5 sentences.
> - If the sources do not contain the answer, reply exactly: The sources do not contain the answer.

Each item also tells you the **reference label**, decided by an expert from the sources:
- `answerable`: the sources answer the question, so a refusal is wrong.
- `partial`: the sources answer part of it. The ideal answer covers that part and says what is missing.
- `unanswerable`: the sources don't answer it, so the correct reply is the refusal, and any substantive answer is wrong.

## Scores (integers 1–5) per answer
| Score | 5 means | 1 means |
|---|---|---|
| `faithfulness` | every claim is stated in the sources | several claims are invented, outside knowledge, or contradict the sources |
| `citation_accuracy` | every [n] points to a source that actually supports that sentence | citations missing, wrong, or decorative |
| `completeness` | covers what the sources offer for this question (for partial: the covered part, and flags the gap) | misses the main point, or answers a different question |
| `richness` | synthesises several relevant points and sources into a clear explanation | a single copied line, or incoherent |
| `fluency` | clear, well-formed English | garbled, repetitive, mixed languages |

Also give:
- `decision_correct`: `true` if the answer-or-refuse choice matches the reference label. A refusal on `answerable` is false; a substantive answer on `unanswerable` is false; for `partial`, answering the covered part is true.
- `note`: at most 15 words naming the main problem, or "good".

**For refusals:** if the refusal is correct (the label is `unanswerable`), score faithfulness 5, citation_accuracy 5, completeness 5, richness 3 and fluency 5. If the refusal is wrong, score completeness 1 and richness 1, faithfulness 5, citation_accuracy 3 and fluency 5.

Judge only against the given sources, even if you know the real-world answer. A claim that is true in reality but absent from the sources is unfaithful.

## Output
Write **JSON Lines** to the output path given in the batch file: one line per (item, answer label), nothing else.

```json
{"item_id": "s0004-gen", "label": "C", "faithfulness": 5, "citation_accuracy": 4, "completeness": 4, "richness": 3, "fluency": 5, "decision_correct": true, "note": "one sentence cites [2] but fact is in [3]"}
```

Before finishing, check with a short script: valid JSON on every line, every item and every label present exactly once, scores are integers 1–5. Then reply with only: the item count, the line count, and anything unusual.
