# Review: qwen35-2b-ft-v1-q4_k_m (test-v2-0shot)

13 of 114 answers flagged. Full prompts are in `prompts.md`, raw data in `answers.jsonl`.

| Problem | Count |
|---|---|
| some sentences uncited | 10 |
| wrong answer/refuse decision | 3 |
| low groundedness | 1 |

---

## s0039-partial: How does REM sleep change over the course of the night, and what percentage of total sleep is spent in REM?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
REM episodes generally become longer toward morning, while early sleep contains relatively more deep NREM sleep [5]. The sources do not say what percentage of total sleep is spent in REM.
````

---

## s0039-seed: What happens in the brain during REM sleep?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
During REM sleep, your brain activity ramps up, often leading to vivid dreams [1]. Most of your muscles become temporarily paralyzed [1]. The sources do not say what happens in the brain during REM sleep other than these points.
````

---

## s0150-gen: How long does it take sunlight to reach Earth?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0150-partial: What unit do professional astronomers mostly use instead of the light-year, and how many light-years is that unit equal to?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
The unit most commonly used in professional astronomy is the parsec [2]. The sources do not say how many light-years the parsec is equal to.
````

---

## s0167-gen: Who discovered quantum entanglement?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0216-gen: Do phones store an actual image of my fingerprint?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
Usually no, most phones store encrypted mathematical representations instead of real fingerprint images [1]. The sources do not say whether phones store an actual image of the fingerprint.
````

---

## s0216-partial: How do ultrasonic fingerprint sensors work, and which phone was the first to use one?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Ultrasonic sensors use the same principle as bats, whales and dolphins, which use ultrasonic sound to understand the shape of their surroundings [2]. They measure the reflected pulse to understand the 3D shape of the ridges in your fingerprint [2]. The sources do not say which phone was the first to use an ultrasonic fingerprint sensor.
````

---

## s0230-seed: Who was Alan Turing and what did he contribute to computing?

Answerable: True

Problems:
- only 67% of sentences cited
- low groundedness 57% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Alan Turing was a British mathematician and cryptanalyst who worked at Bletchley Park [2]. He is remembered for his outstanding contribution to the war effort [1]. The sources do not say what specific computing work Turing contributed to.
````

---

## s0273-partial: What is a carbon footprint, and how does carbon offsetting work?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
A carbon footprint is the total amount of greenhouse gases emitted into the atmosphere, such as carbon dioxide, methane, nitrous oxide and hydrofluorocarbons, expressed in equivalent tons of CO2 [1]. The sources do not say how carbon offsetting works.
````

---

## s0351-gen: What are some common types of advertising?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0351-partial: What are the 4 P's of marketing, and how should a business decide what price to charge?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
The 4 P's of marketing are product, price, place and promotion strategy [5]. The product is the thing you offer for money, the price is how much you charge, and place is where your target audience finds information [5]. The sources do not say how a business should decide what price to charge.
````

---

## s0462-partial: What is a ground fault, and how can you test for one?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
A ground fault occurs when electricity finds an unintended path to ground [5]. The sources do not say how to test for a ground fault.
````

---

## q000: What causes sleep apnea?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Obstructive sleep apnea is caused by conditions that block airflow through the upper airway, such as the tongue falling backward or nasal polyps [1][5]. Central sleep apnea is caused by problems with the brain's control of breathing while you sleep [1]. The sources do not say what causes central sleep apnea.
````
