# Review: qwen3-4b-pruned50-healed-full-q4_k_m (test-v2-0shot)

74 of 114 answers flagged. Full prompts are in `prompts.md`, raw data in `answers.jsonl`.

| Problem | Count |
|---|---|
| wrong answer/refuse decision | 50 |
| low groundedness | 27 |
| some sentences uncited | 5 |
| cut off | 2 |
| no citations | 1 |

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
- low groundedness 45% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Migraines occur in many people, but it is not necessarily the cause of migraine [2]. The sources do not say how much migranes occur in every person.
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

---

## s0047-seed: What is the difference between saturated and unsaturated fats?

Answerable: True

Problems:
- low groundedness 47% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Saturated fats have no double bonds between the carbon atoms in their fatty acid chains, which allows them to pack tight and stay solid at room temperature [1]. Unastsaradides [1].
````

---

## s0080-gen: How does parasitism differ from predation?

Answerable: True

Problems:
- low groundedness 54% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Paratsis, the parasite is not necessarily killed [2]. Parasitism is also considered a mutualism, which is a mutualism that benefit both organisms [2].
````

---

## s0080-seed: What is symbiosis and what are its main types?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
Symbiosis is a mutualism, which is both organisms benefit, or mutualism, when both organisms benefit [2]. The sources do not say how much benefit each organism can be.
````

---

## s0099-gen: How much do anti-erosion measures cost compared with restoring eroded land?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0099-partial: How do terraces help prevent soil erosion, and how should farmers build them?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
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

## s0109-seed: How do geysers like Old Faithful work?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0128-gen: How does a snowflake start to form?

Answerable: True

Problems:
- only 67% of sentences cited
- low groundedness 47% (possible outside knowledge or heavy paraphrase)

Answer:

````text
A snowflake starts to form when the cold water vapor leaves the atmosphere [2]. The cold water crystals can be formed from the cold air and the cold water water droplets freeze [2]. The sources do not say how the snowflake starts to form.
````

---

## s0128-seed: Why do snowflakes have six sides?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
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
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0150-seed: How long is a light-year in kilometres?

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

## s0167-seed: What is quantum entanglement in simple terms?

Answerable: True

Problems:
- low groundedness 44% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Quant量子entaglement is a phenomenon where two particles mutually interaction and become an entaglement [2]. When a pair or group of particles can only be described by the quantum state for the system, and not by individual quantum states, we say that the particles are entaglinked [2]. The sources do not say how far between particles can be [2].
````

---

## s0193-gen: What is the difference between Avogadro's number and the Avogadro constant?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0193-hard_neg: Who coined the term Avogadro's number, and when?

Answerable: False

Problems:
- WRONG DECISION: answered an unanswerable question
- low groundedness 9% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The term Avogдарo's number was coined by the scientist Charles Hough, which is known as the first ever use of the term [3]. The sources do not say how the term was coined [3].
````

---

## s0193-seed: What is Avogadro's number used for in chemistry?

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
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0216-partial: How do ultrasonic fingerprint sensors work, and which phone was the first to use one?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0216-seed: How do fingerprint scanners on phones work?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0230-gen: What was Alan Turing convicted of in 1952, and what was his sentence?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0230-offtopic-s0099: Who was Alan Turing and what did he contribute to computing?

Answerable: False

Problems:
- WRONG DECISION: answered an unanswerable question
- no citations
- low groundedness 11% (possible outside knowledge or heavy paraphrase)
- cut off at the token limit

Answer:

````text
An American scientist named Alan Turing was a computer computing in the years of 11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
````

---

## s0230-seed: Who was Alan Turing and what did he contribute to computing?

Answerable: True

Problems:
- low groundedness 38% (possible outside knowledge or heavy paraphrase)

Answer:

````text
An American Turing was a physicist and cryptographicanalist, and his recognition of the hard, difficult work of the war was a sorrow that never been fully condemnings [2]. The sources do not say how the war was shortened by the war of the war of the war [2].
````

---

## s0241-gen: What can still be seen about your browsing when a website uses HTTPS?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0241-seed: How does HTTPS keep websites secure?

Answerable: True

Problems:
- low groundedness 45% (possible outside knowledge or heavy paraphrase)

Answer:

````text
HTTPS ensures that your browser or app is connected to the web server, and the server sends the HTTPS certificate to the server, which checks the certificate and verifies the identity of the server [3]. The server checks the certificate and matches the certificate with the server's public cryptographic key, and the server must be trusted to verify the identity of the server [3]. The sources do not say how HTTPS can be secure and the sources do not say how HTTPS can be secure [3].
````

---

## s0273-hard_neg: When was the term carbon footprint first used?

Answerable: False

Problems:
- WRONG DECISION: answered an unanswerable question
- low groundedness 19% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The term carbon footprint first used was in the International Group of Government, the International Group of Ocean and Ocean, and the International Group of Ocean and Ocean [4].
````

---

## s0273-partial: What is a carbon footprint, and how does carbon offsetting work?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0273-seed: What is a carbon footprint?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0295-seed: How does cruise control work in a car?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0301-gen: Does the keystone support all the weight of an arch bridge?

Answerable: True

Problems:
- low groundedness 44% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The keystone has a very strong back and a stretch of a thread that can force the hand to be a force of the hand [4]. The keystone has a very strong back and a stretch of a thread that can force the hand to be a force of the hand [4].
````

---

## s0301-seed: How do arch bridges support heavy loads?

Answerable: True

Problems:
- low groundedness 32% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Arch bridges are designed to carry high loads and spans through the ring of various architectural buildings [2]. The arch shape makes the arch a strong, balanced, balanced, and balanced [2]. The arch acts as a balanced, balanced, balanced, and balanced, and the arch acts as a balanced, balanced, balanced, and balanced [2].
````

---

## s0334-gen: Do sunk costs count in opportunity cost?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0334-seed: What is opportunity cost in economics?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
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

## s0351-hard_neg: How does the American Marketing Association define marketing?

Answerable: False

Problems:
- WRONG DECISION: answered an unanswerable question
- low groundedness 21% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The American Marketing Association defines marketing as the overall plan for connecting with customers and creating brand awareness [2]. It includes marketing products, products and products, and marketing products and products [2].
````

---

## s0351-partial: What are the 4 P's of marketing, and how should a business decide what price to charge?

Answerable: True

Problems:
- low groundedness 29% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The 4 PPs of marketing, terms for marketing and advertising, are: price, price pricing, price pricing, price pricing [4]. The 4 PPs of marketing and advertising are: price, price pricing, price pricing, price pricing [4].
````

---

## s0351-seed: What is the difference between marketing and advertising?

Answerable: True

Problems:
- low groundedness 24% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Marketing is the overall plan for connecting with customers, while advertising is a single profit-driven method [2]. Marketing includes branding, content, public relations, and sales [2].
````

---

## s0370-gen: How did the printing press help spread the Protestant Reformation?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0370-seed: How did the printing press change Europe?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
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

## s0385-seed: What is the capital of Australia?

Answerable: True

Problems:
- low groundedness 48% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The central location of Canberra is the central area of Australia, where the central region of Australia is located [5]. It is located in the southeast area of Australia, in its own special area called the Australian Central Region [5]. It is also bordering the National Centre of Australia [5].
````

---

## s0415-seed: How did ancient Greek theatre work?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0425-gen: What were the Cotswold Olimpick Games?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0425-seed: When were the first modern Olympic Games held?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0448-gen: Why did Zimbardo end the Stanford Prison Experiment early?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0462-gen: How does a circuit breaker cut off a circuit when it trips?

Answerable: True

Problems:
- low groundedness 48% (possible outside knowledge or heavy paraphrase)

Answer:

````text
A circuit breaker cut off a circuit when it tries to break the connection [2]. When the capacity is not enough, the circuit breaker can break the connection by force [2]. The sources do not say how a circuit breaker cut off a circuit when it try to break the connection [2].
````

---

## s0462-partial: What is a ground fault, and how can you test for one?

Answerable: True

Problems:
- low groundedness 30% (possible outside knowledge or heavy paraphrase)

Answer:

````text
A grounding faults occurs when the sources of electricity are not intended to have a direct connection to the ground, and the sources of electricity are not intended to have a direct connection to the ground [3]. This causes a surge of electricity to be suddenly rapid and a sudden fire or a fire in the house [3].
````

---

## s0462-seed: Why do circuit breakers trip?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## q003: What is the difference between weather and climate?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## q016: What causes inflation in an economy?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## q012: How do noise-cancelling headphones work?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## q019: How does caffeine affect the brain?

Answerable: True

Problems:
- low groundedness 0% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Caffeinate produces a certain enzyme that can inhibit the dopamine receptors on neurons [2]. It also affects the neurotransments that neurons use to communicate [2].
````

---

## q005: What are the main symptoms of type 2 diabetes?

Answerable: True

Problems:
- low groundedness 12% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The most commonly found symptoms of diabetes are increased thirst and hunger, increased urination and increased urination [2]. The most commonly found symptoms of diabetes are increased thirst and hunger [2].
````

---

## q000: What causes sleep apnea?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 50% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Sleep apnea occurs when the brain fails to signal the muscles that control breathing, often as a result of medical conditions that affect the brain and heart [2]. The sources do not say how specific factors can affect sleep psania.
````

---

## q009: What causes the seasons on Earth?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## q023: How does a refrigerator keep food cold?

Answerable: True

Problems:
- low groundedness 44% (possible outside knowledge or heavy paraphrase)

Answer:

````text
A refrigerator keeps food cold by continuously transferring heat from its internal interior to the surrounding room [2]. The sources do not say how a refrigerator can keep food cold, but sources do say that refrigerators can be used to maintain lower temperature levels [2].
````

---

## q021: How do solar panels generate electricity?

Answerable: True

Problems:
- low groundedness 59% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Solar panels are made up of solar cells, which absorb sunlight and produce electricity [2]. They use sunlight to create direct current (DC) electricity which can be used in household appliances [2]. The sources do not say how sources do to make solar electricity, but sources do say that sources do not say how sources do to make solar electricity [2].
````

---

## q004: How does a heat pump work?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## q002: Why is the sky blue?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## q006: How do lithium-ion batteries degrade over time?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## q013: What are the health benefits of regular walking?

Answerable: True

Problems:
- low groundedness 32% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Regular walking is a significant benefit of walking in older adults, including the cardiovascular benefits of walking [2]. It helps reduce blood pressure and increases blood blood blood blood [2]. The sources do not say how much walking needed to gain benefits [2].
````

---

## q022: What causes earthquakes?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## q011: What is quantization in machine learning models?

Answerable: True

Problems:
- low groundedness 51% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Quantization is a technique for reducing the precision of a machine learning models's weights and activations from floating-point [2]. It reduces the numerical precision of the coefficients and the coefficients of the matrices [2]. The sources do not say how quantization reduces the size of the machine learning models [2].
````

---

## q017: How do coral reefs form?

Answerable: True

Problems:
- low groundedness 23% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Coral reefs are formed by hard, stons or stons or stons [3]. Soft coral forms reefs, but is often found on reefs, adding essential structure [3]. Coral reefs start when free-sw-moving coral larvae attach to submerged rocks or other hard surfaces along the edges of islands or continents [3]. As the coral grows, reef layers can extend around a volcanic island, and the coral still grows upward [3].
````

---

## q018: What is the purpose of a VPN?

Answerable: True

Problems:
- only 67% of sentences cited
- low groundedness 54% (possible outside knowledge or heavy paraphrase)
- cut off at the token limit

Answer:

````text
A VPN is a security tool that encrypts your internet connection and hides your IP address [2]. It makes it harder to track your internet activity, and it can also access remote servers or network data [2]. It also has no no-no, no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no no
````

---

## q001: How do vaccines train the immune system?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## q015: How does the BM25 ranking function score documents?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## q014: Why do onions make people cry?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````
