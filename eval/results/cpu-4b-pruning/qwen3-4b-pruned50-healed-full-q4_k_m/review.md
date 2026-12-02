# Review: qwen3-4b-pruned50-healed-full-q4_k_m (cpu-4b-pruning)

6 of 10 answers flagged. Full prompts are in `prompts.md`, raw data in `answers.jsonl`.

| Problem | Count |
|---|---|
| wrong answer/refuse decision | 5 |
| some sentences uncited | 1 |
| low groundedness | 1 |

---

## s0004-gen: What warning signs might appear a day or two before a migraine?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0004-seed: What causes migraines and how are they treated?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 50% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Migraines occur in many people, but it is not necessarily the cause of migraine [2]. The sources do not say how much migranes occur in many people.
````

---

## s0039-gen: When was REM sleep first discovered and how did it get its name?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0039-partial: How does REM sleep change over the course of the night, and what percentage of total sleep is spent in REM?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0039-seed: What happens in the brain during REM sleep?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0047-gen: How does eating a lot of saturated fat affect LDL cholesterol?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````
