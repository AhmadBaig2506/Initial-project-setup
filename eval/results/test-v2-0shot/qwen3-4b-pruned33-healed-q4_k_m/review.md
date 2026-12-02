# Review: qwen3-4b-pruned33-healed-q4_k_m (test-v2-0shot)

42 of 114 answers flagged. Full prompts are in `prompts.md`, raw data in `answers.jsonl`.

| Problem | Count |
|---|---|
| low groundedness | 22 |
| some sentences uncited | 16 |
| wrong answer/refuse decision | 11 |
| off-topic answer | 5 |
| cut off | 5 |
| no citations | 4 |
| too long | 2 |

---

## s0004-seed: What causes migraines and how are they treated?

Answerable: True

Problems:
- OFF-TOPIC: answer shares no key words with the question (copied example or wrong passage?)
- no citations
- low groundedness 1% (possible outside knowledge or heavy paraphrase)
- cut off at the token limit

Answer:

````text
The thickening of the neural cortex and the increased tension in the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles of the muscles
````

---

## s0039-partial: How does REM sleep change over the course of the night, and what percentage of total sleep is spent in REM?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Early sleep contains relatively more deep NREN sleep, while REM episodes generally become longer towards morning [5]. The amount and orientation of REM sleep changes across different levels of development [5]. The sources do not contain the answer.
````

---

## s0039-seed: What happens in the brain during REM sleep?

Answerable: True

Problems:
- only 75% of sentences cited

Answer:

````text
The brain activity ramp up, often leading to vivid dreams [1]. Most of your muscles become temporary paralysis [1]. In people, sleep lab with specialized equipment allows researchers to see what happens when you're asleep [1]. The sources do not contain the answer.
````

---

## s0047-gen: How does eating a lot of saturated fat affect LDL cholesterol?

Answerable: True

Problems:
- low groundedness 50% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Diallyeotropic fats can slow the rate that LDL particles are cleared from the bloodstream, especially when it is combined with other factors like increased chronic inflammation and increased cardiovascular risk [4]. It is also important to consider the overall quality of food sources and lifestyle, rather than solely the amount of saturated fats, because it is more than a single piece of your diet [5].
````

---

## s0099-gen: How much do anti-erosion measures cost compared with restoring eroded land?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
An average farmer's income is 7% of the total GDP ( about 1% of total GDP). The cost of erosion prevention is far less than the price of land restoration and restoration of land is about $1,500– $2,000 per hectar [5].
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

## s0099-seed: What is soil erosion and how can farmers prevent it?

Answerable: True

Problems:
- too long: 7 sentences (limit 5)

Answer:

````text
Soil erosion is agriculture's enemy, a major environmental threat to sustainability and productivity [2]. Soil erosion decreases soil fertility and reduces crop yields [2]. Soil erosion is not only an environmental issue; it causes huge losses to the economy [3]. Soil erosion is caused by wind and water erosion [2]. Soil erosion can reduce soil fertility and reduce crop yields [2]. Soil erosion is a global problem [4]. The sources do not contain the answer.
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

## s0128-gen: How does a snowflake start to form?

Answerable: True

Problems:
- only 67% of sentences cited
- low groundedness 56% (possible outside knowledge or heavy paraphrase)

Answer:

````text
A small molecule of dust starts to create a small ice crystals in the atmosphere, slowly altering its appearance into a delicate snowflake [5]. The snowflake begins its growth in the air with a small piece of dust, slowly accumulating water molecules from the atmosphere [5]. The sources do not contain the answer.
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

Raw answer before refusal normalization:

````text
The crystaline structure of ice is six-fold, and the sources do not contain the answer.
````

---

## s0150-seed: How long is a light-year in kilometres?

Answerable: True

Problems:
- no citations
- cut off at the token limit

Answer:

````text
A light-year is 940000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
````

---

## s0167-gen: Who discovered quantum entanglement?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 52% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Albert Einstein, Boris Podovsky and Nathron Schroger were described in their 935 EPE papers that quantum energy is not an infinite space and that it can be used for faster-than-liber communication [2]. The sources do not contain the answer.
````

---

## s0167-seed: What is quantum entanglement in simple terms?

Answerable: True

Problems:
- low groundedness 54% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Quantum entineluctor is a phenomenon where two particles become linked in such a way that the state of one is exactly the same as the same part of the same one [2]. It is one of the hardest to understand in terms of the everyday world [4]. Theories of quantum energy is not a good idea because it is not a real science [4].
````

---

## s0216-gen: Do phones store an actual image of my fingerprint?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 45% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Actually, most phones store encrypted mathematical representations instead of real fingerprint images [1]. The sources do not contain the answer.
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

## s0230-gen: What was Alan Turing convicted of in 1952, and what was his sentence?

Answerable: True

Problems:
- OFF-TOPIC: answer shares no key words with the question (copied example or wrong passage?)
- only 67% of sentences cited
- low groundedness 38% (possible outside knowledge or heavy paraphrase)

Answer:

````text
An accused of “gross indeciveness, with another man, and was forced to undergo so-called "ogeno-therapy”— chemical casing [3]. The process was not reliable and was illegal in Britain [5]. The sources do not contain the answer.
````

---

## s0230-seed: Who was Alan Turing and what did he contribute to computing?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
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

## s0273-partial: What is a carbon footprint, and how does carbon offsetting work?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0295-gen: How does adaptive cruise control work?

Answerable: True

Problems:
- only 75% of sentences cited
- low groundedness 56% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The driver sets a maximum speed like one would do with normal cruise control, and a radar sensor located in the front end of the car locate traffic ahead of it and lock on to the car ahead [2]. This sensor then control the speed of your car so that it always stay at the preset speed [2]. A radio signal signal is used to allow the vehicle to keep pace with the car it is forward and slow when crossing into the vehicle in front [4]. The sources do not contain the answer.
````

---

## s0295-seed: How does cruise control work in a car?

Answerable: True

Problems:
- no citations
- low groundedness 0% (possible outside knowledge or heavy paraphrase)
- cut off at the token limit

Answer:

````text
Car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car car
````

---

## s0351-gen: What are some common types of advertising?

Answerable: True

Problems:
- low groundedness 53% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Common examples of advertising includes advertising on websites, internet media, advertising on mobile platforms, and advertising on websites and websites with a large traffic sources [2]. It is also used on websites with a large traffic sources and on the top of Google searches [5].
````

---

## s0351-partial: What are the 4 P's of marketing, and how should a business decide what price to charge?

Answerable: True

Problems:
- only 75% of sentences cited

Answer:

````text
The four Ps of marketing is the product, price, price price, and price price [5]. Price matters in marketing because it shape how customers see your brand [5]. The price may be based on the product's value and the overall price price [5]. The sources do not contain the answer.
````

---

## s0370-gen: How did the printing press help spread the Protestant Reformation?

Answerable: True

Problems:
- no citations
- low groundedness 4% (possible outside knowledge or heavy paraphrase)
- cut off at the token limit

Answer:

````text
The printing press was not initially used to create a Reformed Church, but it had created a Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Renie of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the Rency of the R
````

---

## s0370-seed: How did the printing press change Europe?

Answerable: True

Problems:
- low groundedness 47% (possible outside knowledge or heavy paraphrase)
- too long: 9 sentences (limit 5)
- cut off at the token limit

Answer:

````text
The printing press was initially used for the first ever mass production of books, allowing the German slave of the German empire to become a powerful and influential society, and the Protestant Revance was created by the power of the printing and printing of the German empire, which was not before the ancient Chinese and Korean materials and the German language, and the Protestant Revance was created by the power of the printing and printing of the German empire [3]. The printing process was not entirely invented by German and German language, but by German and German language, and the power of the printing was not before the ancient Chinese, Korean and German materials and the German language [4]. The printing process was not entirely invented by German, but by German and German language [4]. The printing process was not entirely invented by German and German language and the power of the printing was not before the ancient Chinese, Korean and German materials and the German language [4]. The printing process was not entirely invented by German, but by German and German language [4]. The printing process was not entirely invented by German and German language and the power of the printing was not before the ancient Chinese, Korean and German materials and the German language [4]. The printing process was not entirely invented by German and German language and the power of the printing was not before the ancient Chinese, Korean and German materials and the German language [4]. The printing process was not entirely invented by German and German language and the power of the printing was not before the ancient Chinese, Korean and German materials and the German language [4]. The printing process was not entirely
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

## s0415-gen: What role did the chorus play in Greek theatre?

Answerable: True

Problems:
- low groundedness 51% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The chorus acted as a collective character, providing commentary, context and reflection on the events of the plot [4]. It also helps to create a situation where the audience can respond together, reinforcing shared perspectives [4].
````

---

## s0415-seed: How did ancient Greek theatre work?

Answerable: True

Problems:
- low groundedness 57% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Greek theatre is a system that combines architecture, performance and audience to create a controlled and shared experience [1]. The structure of the theatre control visibility and a acovents, and the players and the audience are arranged in a semi-circular arrangement that ensures clear visibility and a shared experience [1]. The audience is not engaged private,而是 in a collective and structured way [1]. The theater is not dominated by the play itself, but by how space and performance work together to deliver sound, movement and meaning to a large audience with clarity [1].
````

---

## s0425-gen: What were the Cotswold Olimpick Games?

Answerable: True

Problems:
- OFF-TOPIC: answer shares no key words with the question (copied example or wrong passage?)

Answer:

````text
The Copsusworeches is a annual meeting near Cossiing and Cossiing, England, with various sports and some later celebrations to the present day [1].
````

---

## s0448-gen: Why did Zimbardo end the Stanford Prison Experiment early?

Answerable: True

Problems:
- OFF-TOPIC: answer shares no key words with the question (copied example or wrong passage?)
- only 67% of sentences cited
- low groundedness 41% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Zimmeran was intensely focused and overlooked the escalating abuse and distress among participants [4]. It was after an external observer, Christina Malashe, raised concerns about the participants's wellbeing that Zimmeran took steps to terminate the study [4]. The sources do not contain the answer.
````

---

## s0448-seed: What was the Stanford prison experiment?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 40% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The Stanford Prison Experiment is a psychological study of the psychological effects of incarceration on both prisoners and guards, and it was originally planned two weeks in the period of 1971 [3]. The sources do not contain the answer.
````

---

## s0462-partial: What is a ground fault, and how can you test for one?

Answerable: True

Problems:
- WRONG DECISION: refused an answerable question

Answer:

````text
The sources do not contain the answer.
````

---

## s0462-seed: Why do circuit breakers trip?

Answerable: True

Problems:
- only 67% of sentences cited
- low groundedness 43% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Circuit breaker trips when the demand of electricity exceeds the circuit's capacity [2]. It is also when the energy flow is not safe or safe to be short or reverse in the circuit [2]. The sources do not contain the answer.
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

## q000: What causes sleep apnea?

Answerable: True

Problems:
- OFF-TOPIC: answer shares no key words with the question (copied example or wrong passage?)
- only 50% of sentences cited
- low groundedness 0% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Overairedaffects the airairaths and others such as an nasal polpis and nasal pads [1]. The sources do not contain the answer.
````

---

## q023: How does a refrigerator keep food cold?

Answerable: True

Problems:
- low groundedness 59% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The refrigerator does not create cold,而是 removes heat from its internal space to the warmer kitchen [2]. A refrigerator uses electric energy and a refrigerintherauctin, which vaporized in the evaporated coils and absorbed heat from the interior of the refrigerator [5]. The heat absorbed is then released into the surrounding room through a connected series of coils and an compressor [1].
````

---

## q006: How do lithium-ion batteries degrade over time?

Answerable: True

Problems:
- low groundedness 51% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Lithin-ion batteries degrade due anesthetic processes, such as the growth of silicon and lithium ions, and the degradation occurs even when there is no battery usage [1]. It is possible to reduce the effect of battery degradation by maintaining a battery between 20% and 80% charge and less than 30°C [5].
````

---

## q022: What causes earthquakes?

Answerable: True

Problems:
- only 75% of sentences cited
- low groundedness 47% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Earth earthquakes are caused by the release of stored stress in the Earth's crust, usually along faults or at the boundaries of tteotinople [1]. The Earth's lithosphere is divided into large sections called tteotinople, which flows towards the surface and the upper part of the mantle [2]. The atacenospherside is like a fluid over long time stages [2]. The atacenosphersite is not a direct answer, but the sources do not contain the answer.
````

---

## q017: How do coral reefs form?

Answerable: True

Problems:
- low groundedness 30% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Coral reefs starts from a tiny polp [4]. The coral larities attaches to submerged rocks or other hard surfaces at the edges of islands or continents [4]. The coral grows and expand, and the reef becomes a part of the reef ecosystem [4]. A atrais formed when a flraing reef formed around a volcanic island that sink completely below sea level and the coral continues to grow upward [4].
````

---

## q018: What is the purpose of a VPN?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
A VPN is a service that creates a secure, encrypted connection for your internet traffic, keeping your online activity hidden and protecting your privacy [2]. It sends all traffic through a encrypted tunnel to a VPN server [1]. The sources do not contain the answer.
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

Raw answer before refusal normalization:

````text
The BB25 algorithm is a breadth-based response to the question of how the data sources do not contain the answer.
````

---

## q014: Why do onions make people cry?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
When you cut an onions, you damage its cells, which creates a volatile compound called lairchymotharise [1]. It travels through the air and irritates your eyes, which respond by producing tears [1]. The sources do not contain the answer.
````
