# Chapter 7. Sampling and data collection tools

**Suggested time:** 3 hours, in two classes

> **You have learned a part of this already.** Kinds of samples and the standard error are in STA201, chapter 9. The formula for a proportion is in STA201, chapter 10. Here we use them for a real plan.

## Outcomes

By the end of this chapter you will be able to:

1. tell apart target population, accessible population, sampling frame and sample;
2. choose a way of sampling and defend it;
3. calculate a sample size for a proportion, with corrections for a small population and for people who do not answer;
4. write questionnaire items that people understand;
5. have a tool translated and tested;
6. explain validity and reliability of a tool, and plan a pilot test.

## Opening case

Lina wants to stand in front of the health centre on Monday morning and ask the first 100 mothers. Samuel wants to ask the women in his street. Hawa has a list with all 900 registered caregivers. They also have a questionnaire. Question 7 is: *"Do you always prepare ORS hygienically and in the right concentration?"* All 10 people in the test say yes.

**Discuss:** Whom does each way miss? What is wrong with question 7? Give two reasons.

## 1. From all to some

![Target population, list and sample. Four shapes, one inside the other. The target: caregivers in the district. The accessible population: registered at Riverside. The list with 900 names. The sample of 300. Who is not on the list? Write it as a limit.](../../../img/rm07-pop.svg)

| Word | Meaning | ORS study |
|---|---|---|
| **Target population** | Everybody whom you want to speak about | Caregivers of children under five in the district |
| **Accessible population** | Those whom you can reach | 900 registered at Riverside |
| **Sampling frame** | The list | The growth card register |
| **Sample** | Those who are chosen | 300 |

**A wrong list gives a wrong result.** Who is **not** in the register? Perhaps the poorest, and those who live far away. Write this as a limit.

## 2. Ways to choose

| | How | Good | Weak |
|---|---|---|---|
| **Simple random** | Numbers from a computer or a box | Fair, easy to explain | Needs a list |
| **Systematic** | Every 3rd name, with a random start | Easy at the bedside | Danger if the list has a rhythm |
| **Stratified** | Random in each group (village, sex) | Small groups are present | Needs more information |
| **Cluster** | Choose some villages by chance, then ask there | Cheap travel | Needs **more people**, because neighbours are alike |
| **Convenience** | Who is there | Quick | **Bias.** Nobody knows for whom it speaks |
| **Purposive** | People who know most | Right for words | Not for percentages |
| **Snowball** | One leads to the next | For hidden groups | Only one network |

![Four ways to choose. Four fields with 24 dots each, of which 6 are chosen. Simple random: by numbers from a box. Systematic: every fourth with a random start. Stratified: by chance in each of two groups. Convenience: who is nearest, all in one corner. Chance protects against choosing the easy ones.](../../../img/rm07-ways.svg)

**Systematic, step by step:** 900 caregivers, 300 needed. 900 ÷ 300 = **3**. Draw a number from 1 to 3, for example 2. Take numbers 2, 5, 8, 11 ... up to 899.

**If only convenience is possible:** say so honestly, take all days and all hours, count those who say no, and never write "all mothers".

## 3. How many?

For **one proportion**:

> **n = 1.96² × p × (1 − p) ÷ d²**

- **p** is the share that you expect, from an earlier study. If you do not know it, take **0.5**: it gives the largest number.
- **d** is the margin of error that you accept, often **0.05**.

**Step 1.** p = 0.5, d = 0.05: 3.8416 × 0.25 ÷ 0.0025 = **384.2, so 385**.

**Step 2. Small population.** With N = 900 you need fewer:

> **n₂ = n ÷ (1 + (n − 1) ÷ N)**

384.2 ÷ (1 + 383.2 ÷ 900) = 384.2 ÷ 1.426 = 269.4, so **270**.

**Step 3. People who do not answer.** If you expect that 10% say no: 270 ÷ 0.90 = **300**.

![Sample size in three steps. Three steps. Formula: 1.96 squared times 0.5 times 0.5 divided by 0.05 squared gives 385. Small population of 900: 384.2 divided by 1 plus 383.2 over 900 gives 270. Some say no: 270 divided by 0.90 gives 300. Always round up and show every step.](../../../img/rm07-size.svg)

| d | n without correction (p = 0.5) |
|---|---|
| 0.03 | 1,068 |
| 0.05 | 385 |
| 0.07 | 196 |
| 0.10 | 97 |

**Always round up.** For **comparing two groups** use free software (OpenEpi, G*Power) or ask a statistician. For **interviews** see chapter 6.

**What if only 100 are possible?** Then say honestly what 100 can do: the margin is about 10 points. *A small and honest study is better than an invented number.*

## 4. Choose the tool

| You want to know | Tool | Example |
|---|---|---|
| What people **know, think, remember** | Questionnaire | "How many times ...?" |
| What people **do** | Observation with a checklist | Six steps of ORS |
| What is in the **body** | Measurement | Weight, blood pressure |
| What was **written down** | Record sheet | Age, days in hospital |

**What people say and what they do are different things** (chapter 3). If you can watch, watch.

**First look for a tool that exists.** A tested tool saves months, and you can compare your result with others. Ask the authors for permission, and do not change the words without saying so.

**The checklist of the ORS study** (for a packet that is made for one litre)

| Step | Yes | No |
|---|---|---|
| 1. Washes the hands with soap | | |
| 2. Uses clean or boiled, cooled water | | |
| 3. Measures one litre | | |
| 4. Puts in the **whole** packet | | |
| 5. Stirs until nothing is left on the ground | | |
| 6. Says that it must be used within 24 hours | | |

**Correct = six times yes.** This is written **before** the first caregiver is seen.

## 5. Good questions

![Four weak questions and their repair. Four pairs. Friendly and quick staff becomes two questions. Do you often forget tablets becomes in the last 7 days, on how many days. As recommended, do you becomes what did you do yesterday. The boxes 0 to 5, 5 to 10, 15 to 20 become 0 to 4, 5 to 9, 10 to 14, 15 or more.](../../../img/rm07-items.svg)

| Rule | Weak | Better |
|---|---|---|
| **One thing only** | "Is the staff friendly and quick?" | Two questions |
| **Simple words** | "Do you practise exclusive breastfeeding?" | "Yesterday, did the baby drink something other than breast milk?" |
| **No leading** | "Do you agree that smoking is stupid?" | "What do you think about smoking?" |
| **A clear time** | "Do you often forget tablets?" | "In the last 7 days, on how many days did you miss a tablet?" |
| **Boxes without gaps or overlap** | 0–5, 5–10, 15–20 | 0–4, 5–9, 10–14, 15–19, 20 or more |
| **No "always", "never"** | "Do you always wash your hands?" | "The last time you fed the child: what did you do before?" |
| **Easy first, private last** | Income as the first question | Income at the end, with "I prefer not to say" |

**Scale of agreement (Likert):** *I feel safe on this ward: strongly disagree 1, disagree 2, not sure 3, agree 4, strongly agree 5.* Put some items in the other direction, and turn their numbers round before you add.

**Length:** not more than 15 to 20 minutes. For each question ask: *Which objective needs it?* If there is none, delete it.

**People who do not read:** the interviewer reads aloud, word by word, the same for everybody. Pictures of faces help with scales.

## 6. Into the local language

![Five steps of translation. Five steps: forward by two people separately, compare to one version, back by a person who has not seen the original, repair to the same meaning and not the same words, try out with 5 to 10 people. Example: do you feel blue came back as is your skin blue.](../../../img/rm07-translate.svg)

1. Two people translate **forward**, separately. Compare.
2. Another person, who has not seen the original, translates it **back**.
3. A small group compares both and repairs the words. *Same meaning, not same words.*
4. **Try it out with 5 to 10 people:** "What does this question mean to you?"
5. Note all changes.

*A story:* "Do you feel blue?" came back as "Is your skin blue?" In some languages there is no word for "depression". Ask about sleep, crying and appetite instead.

## 7. Is the tool good?

![Reliable and valid. Three targets. Not reliable: the shots are spread, each time another result. Reliable but not valid: the shots are close together beside the middle, always the same error. Reliable and valid: the shots are together in the middle, right each time.](../../../img/rm07-target.svg)

| | Question | How to test |
|---|---|---|
| **Valid** | Does it measure the right thing? | 3 to 5 experts judge each item (content); compare with a better measure (criterion) |
| **Reliable** | Does it give the same result again? | Ask the same people after two weeks; two observers see the same person; items of a scale fit together (**Cronbach's alpha**, often 0.70 or more) |

**A tool can be reliable and still wrong:** scales that always show 2 kg too much.

**Two observers.** Lina and Samuel both watch the same 20 caregivers. They agree on 18: **90%**. A part of this is luck, so programs also give **kappa**, which takes the luck away. Practise together until you agree, and write down the rule for doubtful cases.

**The pilot test:** 5 to 10% of the sample, with people who are **like** the participants but not in the study. *30 caregivers from the next health centre.* Look at: time, words, refused questions, boxes where everybody marks the same. Then repair, and tell the ethics committee if you change something important.

*The pilot of question 7:* all ten said yes. An item to which everybody gives the same answer measures nothing. It asks two things, uses hard words, and sounds like an examination. It is replaced by the checklist.

## Your proposal, step 7

> **Do now:** Write: population, list, way of sampling, sample size with all steps, criteria for taking in and leaving out. Then write the first version of your tool: at most 20 items, each with the number of its objective.

## Common errors

- "We use 100, because it is a nice number."
- A formula for random samples, and then a convenience sample without a word about it.
- Forgetting those who say no.
- Your own new scale, although a tested one exists.
- A pilot test only with friends from the class.

## Class activity (25 minutes)

**Part 1.** A hospital has 240 nurses. You want to know the share who had a needle injury in the last year. An earlier study found 30%. d = 0.05. Calculate n, the correction for N = 240, and add 10% for those who do not answer.

**Part 2.** Repair these three items in pairs:
(a) "How old are you? 18–25, 25–35, 35–45" (b) "Have you had many injuries lately?" (c) "Do you report injuries, as every responsible nurse does?"

*Answers:* **Part 1.** 3.8416 × 0.3 × 0.7 ÷ 0.0025 = 322.7, so 323. Correction: 322.7 ÷ (1 + 321.7 ÷ 240) = 322.7 ÷ 2.340 = 137.9, so 138. With 10%: 138 ÷ 0.90 = 153.3, so **154**. With 240 nurses you could also ask **all** of them. **Part 2.** (a) 18–24, 25–34, 35–44, 45 or older; or ask for the age in years. (b) "In the last 12 months, how many times were you injured by a needle that was already used?" (c) "The last time that you were injured: did you report it?" Yes, no, I had no injury.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Target population | Everybody whom you want to speak about | |
| Sampling frame | The list from which you choose | |
| Probability sampling | Everybody has a known chance to be chosen | |
| Convenience sample | Those who are easy to reach | |
| Purposive sample | People chosen because they know about the question | |
| Margin of error | How far the result may be from the truth by chance | |
| Response rate | Share of the chosen people who take part | |
| Validity of a tool | It measures the right thing | |
| Reliability | It gives the same result again | |
| Back-translation | Translating back to check the meaning | |
| Pilot test | A small trial run before the real study | |

## Self-test

1. 1,200 patients, 200 needed. How do you take a systematic sample?
2. Calculate n for p = 0.5 and d = 0.10.
3. You need 180 complete answers and expect 20% to say no. How many do you invite?
4. Why does a cluster sample need more people?
5. Scales always show 1 kg too little. Are they reliable? Valid?
6. What is wrong with "Do you eat healthily and do sport?"

### Answers

1. 1,200 ÷ 200 = 6. Random start from 1 to 6, then every 6th.
2. 3.8416 × 0.25 ÷ 0.01 = 96.04, so 97.
3. 180 ÷ 0.80 = 225.
4. People in one place are alike, so each one adds less new information.
5. Reliable, but not valid.
6. Two questions in one, vague words, and it sounds like an examination.

## Reading

- STA201, chapters 9 and 10, for samples and intervals
- OpenEpi, free calculator for sample size, openepi.com
- WHO, *Oral Rehydration Salts: Production of the new ORS*, 2006, free at who.int, for the solution of one litre
- NUR204, chapter 3, for collecting data in a community
