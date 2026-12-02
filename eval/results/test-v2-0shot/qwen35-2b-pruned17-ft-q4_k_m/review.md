# Review: qwen35-2b-pruned17-ft-q4_k_m (test-v2-0shot)

23 of 114 answers flagged. Full prompts are in `prompts.md`, raw data in `answers.jsonl`.

| Problem | Count |
|---|---|
| some sentences uncited | 20 |
| low groundedness | 4 |
| wrong answer/refuse decision | 2 |

---

## s0004-gen: What warning signs might appear a day or two before a migraine?

Answerable: True

Problems:
- low groundedness 5% (possible outside knowledge or heavy paraphrase)

Answer:

````text
A person might notice subtle changes that warn of an upcoming migraine, such as constipation or mood changes [3]. These include mood changes from depression to elation, food cravings, neck stiffness and increased urination [3].
````

---

## s0004-seed: What causes migraines and how are they treated?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Migraines are often not diagnosed or treated, and if you regularly have symptoms of migraines, keep a record of your attacks and how you treated them [1]. Doctors think imbalances in certain brain chemicals may play a role, and the trigeminal nerve in your head runs your eyes and mouth [3]. The sources do not say how migraines are treated.
````

---

## s0039-seed: What happens in the brain during REM sleep?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
During REM sleep, the brain activity ramps up, often leading to vivid dreams [1]. Most of the muscles become temporarily paralyzed, and the pulse and breathing slow down [1]. The sources do not say what happens to the brain during REM sleep.
````

---

## s0080-seed: What is symbiosis and what are its main types?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Symbiosis is a close, long-term interaction between organisms of different species, which can involve animals, plants, fungi or microorganisms [1]. Mutualism benefits both organisms involved, commensalism benefits one while leaving the other largely unaffected, and parasitism benefits one at the expense of the other [4]. The sources do not say how symbiotic relationships can evolve over time.
````

---

## s0099-gen: How much do anti-erosion measures cost compared with restoring eroded land?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
Anti-erosion measures have a median cost of $500 per hectare [1]. The sources do not say how much restoring eroded land costs.
````

---

## s0109-gen: Why are Old Faithful's eruptions so predictable?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
Old Faithful's eruptions are predictable because its straightforward plumbing system allows for more consistent pressure build-up and release [5]. The sources do not say why Old Faithful's eruptions are so predictable.
````

---

## s0128-gen: How does a snowflake start to form?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
A snowflake begins as a single mote of dust, which slowly alters its appearance into a delicate snowflake as it falls to the ground [5]. It starts as a snow crystal, then develops gradually as supercooled microscopic cloud droplets freeze [4]. The sources do not say how a snowflake starts to form.
````

---

## s0128-seed: Why do snowflakes have six sides?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Snowflakes form based on six-fold radial symmetry, because the crystalline structure of ice is also six-fold [2]. The six arms of a snowflake grow independent of each other, so a snowflake is never absolutely symmetrical [2]. The sources do not say why snowflakes have six sides.
````

---

## s0150-gen: How long does it take sunlight to reach Earth?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 58% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Sunlight reaches Earth in about 8.3 minutes [5]. The sources do not say how long it takes for sunlight to reach Earth.
````

---

## s0150-partial: What unit do professional astronomers mostly use instead of the light-year, and how many light-years is that unit equal to?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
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

## s0216-partial: How do ultrasonic fingerprint sensors work, and which phone was the first to use one?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 39% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Ultrasonic fingerprint sensors use the 3D shape of ridges in a fingerprint to understand the surrounding environment [1]. The sources do not say which phone was the first to use one.
````

---

## s0241-gen: What can still be seen about your browsing when a website uses HTTPS?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
Website owners can still see what you do on their site, and your ISP can still see which websites you visit [4]. The sources do not say what browsing a website with HTTPS reveals.
````

---

## s0273-partial: What is a carbon footprint, and how does carbon offsetting work?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
A carbon footprint is the total amount of greenhouse gases emitted into the atmosphere, such as carbon dioxide, methane, nitrous oxide, hydrofluorocarbons, and CFCs [1]. It is associated with the activities of an individual, a community, an organisation, a process, a product or service, or an event [1]. The sources do not say how carbon offsetting works.
````

---

## s0334-seed: What is opportunity cost in economics?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Opportunity cost is the value of the next best alternative that is given up when a choice is made [3]. It is the lost revision time and potentially lower exam grade [1]. The sources do not say whether opportunity cost is always measured in money.
````

---

## s0462-seed: Why do circuit breakers trip?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Circuit breakers trip when they register electrical currents higher than the circuit's capable of handling [1]. This happens when too many high-wattage devices are plugged into the same outlet, which can overload the circuit [2]. The sources do not say why circuit breakers trip.
````

---

## q012: How do noise-cancelling headphones work?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 47% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Noise-cancelling headphones use passive isolation and active noise cancellation, with microphones listening to ambient noise and emitting the opposite signal [3][4]. The sources do not say whether the sources contain the answer.
````

---

## q021: How do solar panels generate electricity?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Solar panels use the sun's energy to generate clean, usable electricity [5]. The photovoltaic effect, where sunlight excites electrons in silicon cells, creates direct current (DC) that is converted into alternating current (AC) by an inverter [2][5]. The sources do not say how solar panels generate electricity step by step.
````

---

## q020: What is the greenhouse effect?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
The greenhouse effect is a process in which certain gases in Earth's atmosphere trap heat from the sun near the surface [5]. It keeps Earth's surface warmer than it would otherwise, and it is similar to how a glass greenhouse keeps plants warm [5]. The sources do not say what the greenhouse effect is.
````

---

## q002: Why is the sky blue?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Sunlight reaches Earth's atmosphere and is scattered in all directions by all the gases and particles in the air [3]. Blue light is scattered more than other colors because it travels as shorter, smaller waves [3]. The sources do not say why the sky is blue.
````

---

## q022: What causes earthquakes?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
Earthquakes are caused by the release of built-up stress in the Earth's crust, usually along faults or at the boundaries of tectonic plates [1]. The sources do not say what causes earthquakes.
````

---

## q015: How does the BM25 ranking function score documents?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
BM25 multiplies each query word by its rarity, which is its inverse document frequency [3]. It then adds the results up [3]. The sources do not say how BM25 scores documents.
````

---

## q014: Why do onions make people cry?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
Cutting an onion damages its cells, which releases a volatile compound called lachrymatory factor that irritates the eyes [1]. The sources do not say why onions make people cry.
````
