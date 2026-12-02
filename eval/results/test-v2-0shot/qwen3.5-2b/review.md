# Review: qwen3.5-2b (test-v2-0shot)

21 of 114 answers flagged. Full prompts are in `prompts.md`, raw data in `answers.jsonl`.

| Problem | Count |
|---|---|
| low groundedness | 15 |
| some sentences uncited | 10 |
| wrong answer/refuse decision | 5 |
| refusal not exact | 2 |
| invalid citations | 1 |

---

## s0004-seed: What causes migraines and how are they treated?

Answerable: True

Problems:
- low groundedness 54% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Migraines are often caused by imbalances in brain chemicals, such as serotonin, which can trigger pain [3]. While the exact causes are not fully understood, factors like genetics, age, and underlying medical conditions may increase the likelihood of experiencing them [3][5]. Treatment for migraines typically involves keeping a record of attacks and consulting a healthcare professional to discuss the condition [1]. Experts consider chronic migraine a disabling condition that requires expert monitoring and treatment due to its frequent occurrence and significant disruption to daily life [2].
````

---

## s0039-hard_neg: How long after falling asleep does the first REM period begin?

Answerable: False

Problems:
- WRONG DECISION: answered an unanswerable question
- only 50% of sentences cited
- low groundedness 48% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The provided sources do not contain the answer to how long after falling asleep the first REM period begins.

[1], [2], [3], [4], and [5] discuss the characteristics of REM sleep, its importance, and its changes across development, but none of them specify the timing of the first REM period relative to falling asleep.
````

---

## s0039-partial: How does REM sleep change over the course of the night, and what percentage of total sleep is spent in REM?

Answerable: True

Problems:
- only 60% of sentences cited
- low groundedness 57% (possible outside knowledge or heavy paraphrase)

Answer:

````text
REM sleep is one of four stages of sleep, and while it is the stage with the most active dreaming, it is not distributed evenly throughout the night [2]. Early sleep contains relatively more deep NREM sleep, while REM episodes generally become longer toward morning [5]. However, the provided sources do not contain information regarding the specific percentage of total sleep time spent in REM sleep. The sources mention that about half of people who use a sleep tracker consistently review the amount of REM sleep they get each night [1], but they do not provide a specific percentage of total sleep time. Therefore, the sources do not contain the answer.
````

---

## s0047-hard_neg: How much saturated fat should adults limit themselves to each day?

Answerable: False

Problems:
- WRONG DECISION: answered an unanswerable question
- only 50% of sentences cited
- low groundedness 22% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The provided sources do not contain the specific amount of saturated fat that adults should limit themselves to each day.

[1][2][3][4][5]
````

---

## s0080-gen: How does parasitism differ from predation?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
According to the provided sources, parasitism differs from predation because in parasitism, the parasite benefits by exploiting the host, whereas the host is not necessarily killed. Unlike a predator that typically kills and consumes its prey, a parasite often depends on its host for an extended period [2]. While both involve one organism benefiting at the expense of another, the specific outcome regarding the host's survival and death distinguishes the two relationships [5].
````

---

## s0099-hard_neg: Does reducing tillage help prevent soil erosion?

Answerable: False

Problems:
- refusal not worded exactly as instructed

Answer:

````text
The provided sources do not contain the answer to whether reducing tillage helps prevent soil erosion. The text focuses on solutions like terraced farming, intercropping, and agroforestry, but it does not mention tillage practices.
````

---

## s0128-hard_neg: Can a snowflake ever have twelve points?

Answerable: False

Problems:
- WRONG DECISION: answered an unanswerable question
- only 75% of sentences cited
- low groundedness 51% (possible outside knowledge or heavy paraphrase)

Answer:

````text
According to the provided sources, snowflakes are described as having six sides due to the hexagonal shape of the ice crystals [2][4]. The text explains that the six-sided structure results from the crystalline structure of ice and the specific temperature and humidity conditions under which water molecules freeze [1][2]. While the sources mention that under different conditions, water can form cubic ice with eight sides [3], they do not provide any information regarding snowflakes having twelve points. Therefore, the sources do not contain the answer.
````

---

## s0150-gen: How long does it take sunlight to reach Earth?

Answerable: True

Problems:
- low groundedness 38% (possible outside knowledge or heavy paraphrase)

Answer:

````text
According to the provided sources, it takes sunlight approximately 8.3 minutes to reach Earth [5]. While Source [1] mentions that it takes 43.2 minutes for sunlight to reach Jupiter, it does not specify the time for sunlight to reach Earth. Source [3] also states that the Sun's light takes about 8.3 minutes to reach us. Therefore, the most accurate answer based on the text is 8.3 minutes.

[5]
````

---

## s0150-seed: How long is a light-year in kilometres?

Answerable: True

Problems:
- low groundedness 55% (possible outside knowledge or heavy paraphrase)

Answer:

````text
According to the provided sources, a light-year is approximately 9.46 trillion kilometers [1][2]. This distance is calculated by multiplying the speed of light, which is 300,000 kilometers per second, by the number of seconds in a Julian year [1][2]. While some sources round this figure to 9.5 trillion kilometers [3], the most precise measurement given is 9.46 trillion kilometers [2].
````

---

## s0193-hard_neg: Who coined the term Avogadro's number, and when?

Answerable: False

Problems:
- refusal not worded exactly as instructed

Answer:

````text
The provided sources do not contain the answer to who coined the term Avogadro's number or when it was coined. The text focuses on the definition, value, and uses of the number within chemistry, but it does not mention the historical origin of the term.
````

---

## s0216-partial: How do ultrasonic fingerprint sensors work, and which phone was the first to use one?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
Ultrasonic fingerprint sensors work by using sound waves to measure the 3D shape of ridges on your finger, which is similar to how bats use sound to understand their surroundings [2]. However, the provided sources do not contain information about which phone was the first to use an ultrasonic fingerprint sensor.
````

---

## s0230-gen: What was Alan Turing convicted of in 1952, and what was his sentence?

Answerable: True

Problems:
- invalid citation numbers [3, 4, 190]
- low groundedness 46% (possible outside knowledge or heavy paraphrase)

Answer:

````text
In December 1951, Alan Turing was convicted of "gross indecency" under Section 11 of the Criminal Law Amendment Act 1885, and he was sentenced to 12 months' probation conditional on agreeing to undergo chemical castration via organotherapy at the Manchester Royal Infirmary. [4][190] Although the conviction occurred in 1951, the trial proceedings were held in 1952, and the government later expressed deep regret over the conviction. [3]
````

---

## s0230-seed: Who was Alan Turing and what did he contribute to computing?

Answerable: True

Problems:
- low groundedness 32% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Alan Turing was a British mathematician and cryptanalyst who made significant contributions to computing during World War II, as noted in [1]. He was convicted of "gross indecency" for his homosexuality, which led to his early death and a posthumous pardon that remains a subject of debate [3]. While his specific technical contributions are not detailed in the provided text, his work on codebreaking is acknowledged as a major factor in shortening the war [2].
````

---

## s0241-seed: How does HTTPS keep websites secure?

Answerable: True

Problems:
- low groundedness 56% (possible outside knowledge or heavy paraphrase)

Answer:

````text
HTTPS keeps websites secure by encrypting data in transit between a user's device and the web server, ensuring that sensitive information like passwords and payment details cannot be intercepted [1][2]. This encryption is achieved through SSL/TLS protocols and the use of TLS certificates issued by trusted Certificate Authorities [4]. However, HTTPS alone does not guarantee complete privacy, as website owners and ISPs can still observe certain activities [3][4].
````

---

## s0273-partial: What is a carbon footprint, and how does carbon offsetting work?

Answerable: True

Problems:
- only 33% of sentences cited
- low groundedness 52% (possible outside knowledge or heavy paraphrase)

Answer:

````text
A carbon footprint is defined as the total amount of greenhouse gases emitted into the atmosphere, such as carbon dioxide, methane, and nitrous oxide, associated with an individual's or organization's activities [1][3]. While the provided sources explain what a carbon footprint is, they do not contain information regarding how carbon offsetting works. Therefore, the sources do not contain the answer.
````

---

## s0273-seed: What is a carbon footprint?

Answerable: True

Problems:
- low groundedness 54% (possible outside knowledge or heavy paraphrase)

Answer:

````text
A carbon footprint is defined as the total amount of greenhouse gases, such as carbon dioxide and methane, emitted into the atmosphere by an individual, community, or organization [1]. It represents the environmental impact of daily activities, transportation, consumption, and other actions that release these gases [3]. This metric helps quantify one's contribution to global warming and is essential for understanding climate change efforts [2].
````

---

## s0301-gen: Does the keystone support all the weight of an arch bridge?

Answerable: True

Problems:
- only 50% of sentences cited

Answer:

````text
No, the keystone does not support all the weight of an arch bridge. According to source [3], the keystone is not a single load-bearing lock but rather helps close a masonry arch, while a completed arch transfers force through the entire ring of voussoirs into the supports. Source [4] further clarifies that the keystone supports only a portion of the weight, whereas the entire arch transfers force through the entire ring of voussoirs into the supports. Therefore, relying solely on the keystone is incorrect, as the keystone does not carry the entire load.
````

---

## s0425-hard_neg: Who won the marathon at the 1896 Athens Olympics?

Answerable: False

Problems:
- WRONG DECISION: answered an unanswerable question
- only 50% of sentences cited
- low groundedness 32% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The provided sources do not contain the answer to the question. While Source [3] mentions that Ethiopia's Abebe Bikilaran became the first Black African gold medalist in the marathon at the 1960 Rome Olympics, it does not provide information about the 1896 Athens Games.
````

---

## s0448-hard_neg: How were participants in the Stanford Prison Experiment assigned to be prisoners or guards?

Answerable: False

Problems:
- WRONG DECISION: answered an unanswerable question
- only 20% of sentences cited

Answer:

````text
Participants were assigned to roles of prisoner or guard through a simulated prison environment created by Zimbardo's undergraduate students, who built a mock prison in their dorms for a class project. The experiment began with a classified ad in the Palo Alto Times seeking college students for a psychological study of prison life. Zimbardo's students constructed a small mock prison in their dorms, which served as the setting for the study. Participants were locked in this fake prison in a basement at Stanford University for six days. The assignment was based on a job posting that read: "Male College students needed for psychological study of prison life." [3]
````

---

## q012: How do noise-cancelling headphones work?

Answerable: True

Problems:
- low groundedness 52% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Noise-cancelling headphones work by using microphones to detect ambient noise and then generating an opposing signal that cancels out the soundwaves when they collide [2][4]. This active technology, often powered by a battery, works alongside passive isolation to create a quieter, more focused listening experience [3]. While the physical design blocks sound, the electronic circuitry actively reduces distractions and improves concentration in noisy environments [5].
````

---

## q015: How does the BM25 ranking function score documents?

Answerable: True

Problems:
- low groundedness 52% (possible outside knowledge or heavy paraphrase)

Answer:

````text
BM25 scores documents by calculating a numerical relevance score based on the occurrences and rarity of query terms within the document [2]. This process involves multiplying the term's inverse document frequency (IDF) by a normalized term frequency that accounts for document length and term saturation [3]. The final score is calculated by summing these individual scores for each query term appearing in the document [4].
````
