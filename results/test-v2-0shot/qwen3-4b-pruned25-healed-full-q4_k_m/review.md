# Review: qwen3-4b-pruned25-healed-full-q4_k_m (test-v2-0shot)

15 of 114 answers flagged. Full prompts are in `prompts.md`, raw data in `answers.jsonl`.

| Problem | Count |
|---|---|
| some sentences uncited | 13 |
| wrong answer/refuse decision | 2 |
| low groundedness | 1 |
| cut off | 1 |

---

## s0004-seed: What causes migraines and how are they treated?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
Doctors say imbalances in certain brain chemicals may play a role, and the trigeminal nerve can release neurotransmitters that cause pain [3]. The sources do not say how migraines are treated.
````

---

## s0039-partial: How does REM sleep change over the course of the night, and what percentage of total sleep is spent in REM?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Early sleep contains relatively more deep NREM sleep, while REM episodes generally become longer toward morning [5]. In infants, REM has distinctive characteristics and is often described as active sleep rather than equated perfectly with adult REM [5]. The sources do not say how much total sleep is spent in REM.
````

---

## s0099-partial: How do terraces help prevent soil erosion, and how should farmers build them?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Terraces prevent erosion and allow more water to flow to crops [1]. Hillside farm fields need full crop cover to keep the soil in place [1]. The sources do not say how farmers build terraces.
````

---

## s0109-gen: Why are Old Faithful's eruptions so predictable?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0128-seed: Why do snowflakes have six sides?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
The shape of the ice crystals that form snowflakes is determined by the temperature and humidity of the air around it [4]. The ice structure is six-fold, and the six arms grow independent of the growth of the other [2][4]. The sources do not say why the snowflake's hexagonal shape is so common in the atmosphere.
````

---

## s0150-partial: What unit do professional astronomers mostly use instead of the light-year, and how many light-years is that unit equal to?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
Professional astronomy mostly uses the parsec, which is more than 100 light-years [2]. The sources do not say how many light-years a parsec is equal to.
````

---

## s0216-partial: How do ultrasonic fingerprint sensors work, and which phone was the first to use one?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
The sensors use ultrasonic to understand the 3D shape of the ridges in your fingerprint [2]. It can work through the phone screen, and ultrasonic scanners are generally considered safer than other sensors [1]. The sources do not say which phone was the first to use an ultrasonic fingerprint sensors.
````

---

## s0230-seed: Who was Alan Turing and what did he contribute to computing?

Answerable: True

Problems:
- only 67% of sentences cited
- low groundedness 21% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Alan Turing was a mathematician and cryptanalyst who was born in 1921 [1]. He was the Hut 8 colleague of Joan Clarke, a fellow mathematician and cryptanalyst, and he was committed to the work of Bletchley Park, which was the British computer system of the war [2]. The sources do not say what he contributed to computing.
````

---

## s0351-partial: What are the 4 P's of marketing, and how should a business decide what price to charge?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
The 4 P's of marketing are Product, Price, Place and Promotion strategy [5]. Price matters because it shapes customers's view of your brand [5]. The sources do not say how a business should decide what price to charge.
````

---

## s0385-gen: Why was Canberra chosen as Australia's capital instead of Sydney or Melbourne?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0462-partial: What is a ground fault, and how can you test for one?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
A ground fault occurs when electricity finds an unintended path to ground [5]. The sources do not say how you can test for a ground fault.
````

---

## q003: What is the difference between weather and climate?

Answerable: True

Problems:
- only 75% of sentences cited
- cut off at the token limit

Answer:

````text
Weather is short-term changes in the atmosphere, usually at a day's level, and it is what you see outside on any particular day [2][3]. Climate is the average of weather over longer periods of time, usually 30 years or more [2][4]. Climate is what you expect, while weather is what actually happens [1][3]. Climate is also influenced by the location of the Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's Earth's
````

---

## q016: What causes inflation in an economy?

Answerable: True

Problems:
- only 75% of sentences cited

Answer:

````text
Inflation is the sustained rise in the general level of the prices of goods and services over time [1]. It is linked to three factors: demand, supply and inflation expectations [1]. Demand-pull inflation occurs when demand grows faster than the economy can produce, and cost-push inflation occurs when the cost of producing goods and services rises or the supply is insufficient [1]. The sources do not say how these factors interact or how they affect the Federal Reserve's interest rates.
````

---

## q000: What causes sleep apnea?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Obstructive sleep apnea is caused by conditions that block airflow through the upper airway during sleep, such as tongue falling backward [1]. Central sleep apnea is caused by problems with the brain controls breathing during sleep [1]. The sources do not say how the brain controls breathing during sleep.
````

---

## q021: How do solar panels generate electricity?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Solar cells absorb sunlight and release electrons to create direct current (DC) electricity [1][2]. An inverter converts DC power into alternating current (AC) electricity used by homes, businesses and electrical devices [1][2]. The sources do not say how the solar cells are made or how the inverter works.
````
