# Review: qwen3-4b-pruned25-healed-q4_k_m (cpu-4b-pruning)

4 of 10 answers flagged. Full prompts are in `prompts.md`, raw data in `answers.jsonl`.

| Problem | Count |
|---|---|
| some sentences uncited | 3 |
| low groundedness | 2 |
| cut off | 2 |
| too long | 1 |

---

## s0004-gen: What warning signs might appear a day or two before a migraine?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 52% (possible outside knowledge or heavy paraphrase)
- cut off at the token limit

Answer:

````text
A possible warning signs that appear a day or two before a migraine are: - Coring, [4][4]. - Mood changes, from depression to elalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalalal
````

---

## s0004-seed: What causes migraines and how are they treated?

Answerable: True

Problems:
- low groundedness 54% (possible outside knowledge or heavy paraphrase)
- too long: 18 sentences (limit 5)
- cut off at the token limit

Answer:

````text
Doctors believe imbalances in certain brain chemicals may play a role [3]. The trigeminal nerve in the head helps feel sensations in the face and is a major pathway for pain [3]. Some migraine symptoms can look like stroke symptoms [2]. Chronic migraine is defined by migraines at least eight per month for about three months [2]. The Mayo Clinic says that the pain is usually on one side of the head [1]. The Mayo Clinic says that the pain is often a throbbing or pulsing [1]. The Mayo Clinic says that the pain is usually on one side of the head [1]. The Mayo Clinic says that the pain is usually a throbbing or pulsing [1]. The Mayo Clinic says that the pain is usually on one side of the head [1]. The Mayo Clinic says that the pain is usually a throbbing or pulscleanup [1]. The Mayo Clinic says that the pain is usually on one side of the head [1]. The Mayo Clinic says that the pain is usually a throbbing or pulsing [1]. The Mayo Clinic says that the pain is usually on one side of the head [1]. The Mayo Clinic says that the pain is usually a throbbing or pulsing [1]. The Mayo Clinic says that the pain is usually on one side of the head [1]. The Mayo Clinic says that the pain is usually a throbbing or pulsing [1]. The Mayo Clinic says that the pain is usually on one side of the head [1]. The Mayo Clinic says that the pain is usually a throbbing or pulsing [1
````

---

## s0039-partial: How does REM sleep change over the course of the night, and what percentage of total sleep is spent in REM?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Early sleep contains more deep NRES sleep, while Merr episodes generally become longer toward morning [5]. The amount of ReM sleep also changes across development [5]. The sources do not contain the answer
````

---

## s0047-gen: How does eating a lot of saturated fat affect LDL cholesterol?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Saturated fat intake may increase the risk for heart disease [5]. It is said that saturated fat in an evolutionary context is not a toxin, but the dose and the food sources are shifted dramatically in a span of time far too short for meaning genetic adaptation [3]. The sources do not contain the answer.
````
