# Review: qwen3-4b-pruned25-healed-q4_k_m (test-v2-0shot)

30 of 114 answers flagged. Full prompts are in `prompts.md`, raw data in `answers.jsonl`.

| Problem | Count |
|---|---|
| some sentences uncited | 18 |
| low groundedness | 14 |
| cut off | 8 |
| too long | 6 |
| wrong answer/refuse decision | 3 |
| off-topic answer | 2 |
| no citations | 2 |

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

## s0039-partial: How does REM sleep change over the course of the night, and what percentage of total sleep is spent in REM?

Answerable: True

Problems:
- only 67% of sentences cited

Answer:

````text
Early sleep contains more deep NRES sleep, while Rey episodes generally become longer toward morning [5]. The amount of Rey sleep also changes across development [5]. The sources do not contain the answer
````

---

## s0047-gen: How does eating a lot of saturated fat affect LDL cholesterol?

Answerable: True

Problems:
- only 67% of sentences cited
- low groundedness 56% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Saturated fat intake may increase the risk for heart disease and type 2 diabetes [5]. It is not directly said that saturated fat directly increases LDL cholesterol levels, but it is said that it is likely to belescribed in terms of factors that increase risk [5]. The sources do not contain the answer.
````

---

## s0047-seed: What is the difference between saturated and unsaturated fats?

Answerable: True

Problems:
- only 75% of sentences cited

Answer:

````text
Saturated fats contain no double bonds between carbon atoms and are strong and solid at room temperature [1]. Unsaturated fats have one or more double bonds that bend or twist the chain, making it liquid at normal temperatures [1][2]. The structural difference ripple outward into how each type affects your blood cholesterol and other diseases [1]. The sources do not contain the answer.
````

---

## s0099-gen: How much do anti-erosion measures cost compared with restoring eroded land?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 42% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Anti-erosion measures have a median cost of $500 per hectane [1]. The sources do not contain the answer.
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
- OFF-TOPIC: answer shares no key words with the question (copied example or wrong passage?)
- only 67% of sentences cited
- cut off at the token limit

Answer:

````text
The water from groundwater seopes down through cracks in the Earth's surface and comes into contact with hot rocks heated by magma [5]. The water becomes superheated and pressurized, eventually finding a pathway to the surface where it eruptes as steam and boiling water [5]. The eruitutututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututututut
````

---

## s0128-gen: How does a snowflake start to form?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 54% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Snowflake starts from a mote of dust in the atmosphere, which quickly alterned its appearance into a delicate snowflake as it falls to the ground [5]. The sources do not contain the answer.
````

---

## s0150-partial: What unit do professional astronomers mostly use instead of the light-year, and how many light-years is that unit equal to?

Answerable: True

Problems:
- only 75% of sentences cited

Answer:

````text
Professional astronomy uses the parsephar (pc,). The light-year is more common in popular science publications [2]. The unit most commonly used in professional astronomy is the parsephar [2]. The light-year is equal to about 9460730472580.8 km [2].
````

---

## s0167-seed: What is quantum entanglement in simple terms?

Answerable: True

Problems:
- no citations
- low groundedness 0% (possible outside knowledge or heavy paraphrase)
- cut off at the token limit

Answer:

````text
Quantententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententententent
````

---

## s0216-partial: How do ultrasonic fingerprint sensors work, and which phone was the first to use one?

Answerable: True

Problems:
- only 67% of sentences cited
- low groundedness 58% (possible outside knowledge or heavy paraphrase)

Answer:

````text
An ultrasonic fingerprint sensors use anoscles to understand the 3D shape of the ridge in your fingerprint [2]. It can work through the phone screen [2]. The sources do not contain the answer
````

---

## s0216-seed: How do fingerprint scanners on phones work?

Answerable: True

Problems:
- only 75% of sentences cited

Answer:

````text
Smartphone fingerprint sensors scan the unique ridge patterns on your finger and compare it with encrypted biometric data stored on the device [1]. Optical fingerprint sensors capture an optical image, and uses algorithms to detect the ridge patterns [5]. Capacitive and ultrasonic sensors are generally the fastest and more reliable [1]. The sources do not contain the answer.
````

---

## s0230-gen: What was Alan Turing convicted of in 1952, and what was his sentence?

Answerable: True

Problems:
- low groundedness 56% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Alan Turing was convicted of "gross indeenide" [4][5]. He was sentenced to 12 months' probation conditional on being undergoo chemical cazzation via organotherapy at the Manchester Royal Infirinary [5].
````

---

## s0230-seed: Who was Alan Turing and what did he contribute to computing?

Answerable: True

Problems:
- low groundedness 47% (possible outside knowledge or heavy paraphrase)
- too long: 9 sentences (limit 5)

Answer:

````text
Alan Turing was a mathematician and computer science pioneer who was born in 1771 [4]. He was born in the 5 years of age [4]. He was born in the 5 years of age [4]. He was born in the 5 years of age [4]. He was born in the 5 years of age [4]. He was born in the 5 years of age [4]. He was born in the 5 years of age [4]. He was born in the 5 years of age [4]. He was born in the 5 years of age [4].
````

---

## s0273-partial: What is a carbon footprint, and how does carbon offsetting work?

Answerable: True

Problems:
- no citations
- cut off at the token limit

Answer:

````text
A carbon footprint is defined as the total amount of greenhouse gases emitted into the atmosphere, such as carbon dioxide (CO2, methane (CH4, nitrous oxide (N2O, and hydrofluococococococococococococococococococococococococococococococococococococococococcoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoccoc
````

---

## s0301-seed: How do arch bridges support heavy loads?

Answerable: True

Problems:
- only 67% of sentences cited
- low groundedness 55% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Arch bridges dofferedload through the curved path of the arch to the sources at each end [5]. The keystone helps close a masonry arch, but a completed arch transfers force through the entire ring of voussooirs into the sources [4]. The sources do not contain the answer.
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

## s0425-hard_neg: Who won the marathon at the 1896 Athens Olympics?

Answerable: False

Problems:
- WRONG DECISION: answered an unanswerable question
- only 50% of sentences cited
- low groundedness 36% (possible outside knowledge or heavy paraphrase)

Answer:

````text
The only mention of the marathon in the sources is in the Rome 1960 Olympics, where Ethiopia's Abebe Bikilararach was first born in the marathon, running it barefoot [3]. The sources do not contain the answer.
````

---

## s0462-gen: How does a circuit breaker cut off a circuit when it trips?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 21% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Circcrieres do not cut off circuits by means of a spring mechanism, as described in the sources [3][4]. The sources do not contain the answer.
````

---

## s0462-partial: What is a ground fault, and how can you test for one?

Answerable: True

Problems:
- only 50% of sentences cited
- low groundedness 38% (possible outside knowledge or heavy paraphrase)

Answer:

````text
A ground fault occurs when electricity finds an unintended path to ground [5]. The sources do not say how to test for one
````

---

## q019: How does caffeine affect the brain?

Answerable: True

Problems:
- OFF-TOPIC: answer shares no key words with the question (copied example or wrong passage?)

Answer:

````text
Ccaffeation is a common used by people to make people feel more awake and attentive, and it can reduce the perception of fatigue [3]. It does not eliminate the need for sleep or remove the underlying effects of prolonged wakefulness [4]. It does not always improve memory and learning, and it not a universal memory enhenger [1].
````

---

## q005: What are the main symptoms of type 2 diabetes?

Answerable: True

Problems:
- only 50% of sentences cited
- cut off at the token limit

Answer:

````text
The most common symptoms of diabetes include increasing thirst, feeling tired, and increasing urination [3]. Other symptoms are blurry vision and lightledeleldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeldeld
````

---

## q000: What causes sleep apnea?

Answerable: True

Problems:
- only 67% of sentences cited
- low groundedness 51% (possible outside knowledge or heavy paraphrase)

Answer:

````text
Open sleep apance is caused by conditions that block airflow through the upper airway during sleep [1]. Central sleep apance occurs when the brain sends not the right signals to control breathing [2]. The sources do not contain the answer.
````

---

## q009: What causes the seasons on Earth?

Answerable: True

Problems:
- too long: 6 sentences (limit 5)

Answer:

````text
Earth's axial tilt, not its distance from the Sun, is what drives the seasons [3]. When the North Pole tilted toward the Sun, the Northern Hemisphere gets summer and the Southern Hemisphere gets winter [3]. The Earth's tilt is about 23.5 degrees [2]. The seasons are caused by the Earth being tilted on its axis by an average of 23.5 degrees [2]. The Earth is at its closest point in January and the furthest in July [2]. The Earth's tilt is all important in changing the seasons [2].
````

---

## q004: How does a heat pump work?

Answerable: True

Problems:
- too long: 19 sentences (limit 5)
- cut off at the token limit

Answer:

````text
Heat pumps move heat from one place to another using electricity and refrigerant [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor halfway to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home [2]. In winter, it takes heat from the outdoor air to warm the home
````

---

## q006: How do lithium-ion batteries degrade over time?

Answerable: True

Problems:
- too long: 17 sentences (limit 5)
- cut off at the token limit

Answer:

````text
In the case of lithium-ion batteries, the movement of lithium ions between electrodes is the workhorse principle of cell operation [3][4]. The cathode is typically a layered lithium-rich material, and the anode is typically graphite [4]. The electrolyte is a liquid with special ions that wet the components and facilitates transport of lithium ions between electrodes [3]. The primary accelerants of lithium-ion battery degradation are high voltage, high temperature and high charge/discharge rates [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage (charging to 100%, [5]. The primary accelerants are high voltage
````

---

## q022: What causes earthquakes?

Answerable: True

Problems:
- too long: 6 sentences (limit 5)

Answer:

````text
Earthquakes are caused by the release of building-up stress in the Earth's crust, usually at the boundaries of tectonic plates or along a fault [1]. The Earth's lithosphere is divided into large sections called tectonic plates, which float around the Earth and move slowly relative to others [2]. The movement of these plates causes deformation at the plate boundaries, resulting in earthquakes [2]. Earthquakes can also occur away from plate boundaries, called intrinplate earthquakes [1]. Earthquakes are also caused by pieces of the Earth's crust bumping into or sliding over one other [3]. Earthquakes are also caused by the passage of seismic waves through the Earth, causing the earth to shift, buckle, or wave [3].
````

---

## q017: How do coral reefs form?

Answerable: True

Problems:
- too long: 6 sentences (limit 5)

Answer:

````text
Ccoral reefs begin to form when free-swimming coral larvae attach to submerged rocks or other hard surfaces [5]. As the coral grows and expand, reefs take on one of three major characteristic structures [5]. Fringing reefs, which are the most common, projecting seaward from shore, forming borders around shoreline and islands [5]. Barrier reefs border shorelines but at greater distance, and are separated by a large open water lake [5]. If a fringing reefs formed around a volcanic island that sinks into sea level while coral grows upward, an atoll formed [5]. Atoll is usually circular or oval with a central lake [5].
````

---

## q018: What is the purpose of a VPN?

Answerable: True

Problems:
- only 67% of sentences cited
- low groundedness 47% (possible outside knowledge or heavy paraphrase)

Answer:

````text
A VPN is a piece of software that encrypting the data transmitted over your computer’s network connection [3]. It sends all traffic through an encrypted tunnel to a VPN server, which helps protect your internet traffic and prevent the ISP to know the websites and apps you used [3]. The sources do not contain the answer.
````

---

## q001: How do vaccines train the immune system?

Answerable: True

Problems:
- only 50% of sentences cited
- cut off at the token limit

Answer:

````text
V vaccines train the immune system to respond when they encounter the pathogen [2]. They do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do do
````
