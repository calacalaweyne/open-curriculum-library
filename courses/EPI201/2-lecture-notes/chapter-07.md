# Chapter 7. Case-control studies

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. describe the steps of a case-control study;
2. choose cases and controls well, and explain why the choice of controls matters;
3. calculate an odds ratio and its 95% confidence interval;
4. explain why an odds ratio estimates the relative risk when a disease is rare;
5. explain matching and the analysis of matched pairs;
6. name the main biases of case-control studies, especially recall bias.

## Opening case

A district hospital sees a rise in a rare liver cancer. A team finds 100 people with the cancer and 100 people of the same ages without it, from the same villages. They ask everyone whether they store maize and groundnuts in damp places, where moulds grow. 60 of the 100 cases did, and 30 of the 100 people without the cancer did. A doctor asks: "We do not know how many people in the district store food this way. Can we still say anything about risk?"

**Discuss:** The team started from people with the disease. What can they compare? What cannot they calculate?

## 1. The design

![Case-control design. Cases, people with the disease, and controls, people without it from the same population, are on the right. Arrows point back in time to the left, to exposure. Of 100 cases, 60 were exposed and 40 not. Of 100 controls, 30 were exposed and 70 not. The study starts from the outcome and measures past exposure the same way in both groups.](../../../img/ep07-design.svg)

A **case-control study** starts from the **outcome**:

1. Find **cases**: people with the disease.
2. Find **controls**: people without the disease, from the same population that the cases came from.
3. Look **back** in time to find who was exposed, in both groups, in the same way.
4. Compare the **odds of exposure** in cases and controls.

If an exposure is a cause, cases will have been exposed **more often** than controls.

**History.** In 1950 Richard Doll and Austin Bradford Hill, in London, compared men with lung cancer with men in hospital for other illnesses. Of 649 men with lung cancer, 647 had smoked; of 649 men in the other group, 622 had smoked (Doll and Hill, 1950). Ernst Wynder and Evarts Graham published a similar study in the United States in the same year.

## 2. Choosing cases and controls

**Cases** need a clear **case definition** (signs, tests, time and place), so that everyone is judged the same way. **New (incident) cases** are better than old ones: old cases may have changed their habits because of the disease, and those who died quickly are missed.

**Controls** should be people who **would have become cases** in the study if they had got the disease: they come from the **same population** as the cases.

| Source of controls | Strengths | Problems |
|---|---|---|
| **The community** (neighbours, random households) | Best match for the population | Harder to find; they may refuse |
| **The hospital** (patients with other illnesses) | Easy to find; similar memory of the past | Their illnesses may be linked to the exposure (smokers are also in hospital for heart disease) |
| **Friends or family of cases** | Similar life and place | May share the exposure too closely |

Several controls for each case (up to about four) increase the power of a study when cases are few.

## 3. The odds ratio

![The odds ratio. Among cases, the odds of exposure are 60 divided by 40, which is 1.5. Among controls, 30 divided by 70, which is 0.43. The odds ratio is 1.5 divided by 0.43, the same as 60 times 70 divided by 30 times 40, which is 3.5. An OR of 1 means no link; more than 1, more exposure in cases; less than 1, less exposure in cases.](../../../img/ep07-odds.svg)

In a case-control study, the investigator chooses how many cases and controls to include. So the **risk** of disease cannot be calculated: the share of cases depends on the investigator's choice. Instead, compare the **odds of exposure**.

The table is set out with **cases and controls in the columns**:

| | Cases | Controls |
|---|---|---|
| **Exposed** | a | b |
| **Not exposed** | c | d |

- Odds of exposure in cases = a ÷ c
- Odds of exposure in controls = b ÷ d
- **Odds ratio (OR)** = (a ÷ c) ÷ (b ÷ d) = **(a × d) ÷ (b × c)**

**Back to the opening case.**

| | Cases | Controls |
|---|---|---|
| **Stored food in damp places** | 60 | 30 |
| **Did not** | 40 | 70 |
| **Total** | 100 | 100 |

OR = (60 × 70) ÷ (30 × 40) = 4,200 ÷ 1,200 = **3.5**

People who stored food in damp places had **3.5 times the odds** of the liver cancer. (Moulds on stored maize and groundnuts can make aflatoxin, a known cause of liver cancer; but this example is invented.)

**Reading the odds ratio:**

| OR | Meaning |
|---|---|
| 1 | No link |
| More than 1 | The exposure is more common in cases: a possible cause |
| Less than 1 | The exposure is less common in cases: possibly protective |

**The rare disease.** When the disease is rare in the population (under about 10%), the odds ratio is close to the relative risk (chapter 8). So for rare diseases we can say: "People who stored food in damp places had about 3.5 times the risk." This is why case-control studies are so useful for rare diseases.

## 4. The confidence interval of the odds ratio

The 95% confidence interval uses the logarithm of the OR (Woolf's method):

1. ln(OR) = ln(3.5) = 1.253
2. Standard error = √(1/a + 1/b + 1/c + 1/d) = √(1/60 + 1/30 + 1/40 + 1/70) = √0.0893 = **0.299**
3. Lower limit = e^(1.253 − 1.96 × 0.299) = e^0.667 = **1.95**
4. Upper limit = e^(1.253 + 1.96 × 0.299) = e^1.839 = **6.29**

**OR 3.5 (95% CI 1.95 to 6.29).** The interval does not include 1, so the link is unlikely to be due to chance alone (STA201, chapter 11). It is still wide: the true OR could be as low as about 2 or as high as about 6.

## 5. Matching

**Matching** chooses controls who are like the cases in factors that could confuse the result, such as age, sex or village. For example, each case gets a control of the same sex and within five years of age.

**Matched pairs need a matched analysis.** Count only the **discordant pairs**, in which the case and the control differ in exposure:

| | Control exposed | Control not exposed |
|---|---|---|
| **Case exposed** | Both exposed | **Case only: 25 pairs** |
| **Case not exposed** | **Control only: 10 pairs** | Neither |

**Matched OR** = pairs where only the case was exposed ÷ pairs where only the control was exposed = 25 ÷ 10 = **2.5**

**Cautions.** A matched factor cannot be studied any more: if cases and controls have the same ages, you cannot study age. Too much matching ("overmatching") can hide a real link.

## 6. Strengths and weaknesses

| Strengths | Weaknesses |
|---|---|
| Good for **rare** diseases | Cannot calculate risk or incidence directly |
| Good for diseases with a **long** induction period | **Recall bias**: cases may remember past exposures better |
| Quick and fairly cheap | **Selection bias**: controls may not come from the same population |
| Can study **many exposures** for one disease | Not good for rare exposures |
| Useful in outbreaks (chapter 13) | Order of events can be unclear |

**Recall bias.** A mother of a baby born with a birth defect thinks hard about every medicine and illness in her pregnancy. A mother of a healthy baby may forget them. Exposure then seems more common in cases, even when it is not. Ways to reduce it: use records made before the disease (antenatal cards, prescriptions); ask everyone the same questions in the same way; choose controls with another illness, who also think about the past; and do not tell interviewers who is a case.

**Interviewer bias.** An interviewer who knows who is a case may ask cases more carefully. Interviewers should not know the hypothesis or the group, where possible.

**A useful variant.** A **nested case-control study** takes its cases and controls from inside a cohort (chapter 8), for example from stored blood samples. The exposure was measured before the disease, so recall bias is avoided.

## Common errors

- Calculating the risk or incidence from a case-control table.
- Choosing controls who could never have been cases (for example, men as controls for a disease of the womb).
- Using hospital controls whose illness is linked to the exposure.
- Analysing matched pairs as if they were not matched.
- Saying "the risk is 3.5 times higher" for a disease that is not rare.

## Class activity (15 minutes)

Work in groups of three. A study of 80 children with burns and 160 children without burns from the same villages asks whether the family cooks on an open fire on the floor. 20 of the cases and 20 of the controls come from such families.

1. Draw the table and calculate the odds ratio.
2. Calculate the 95% confidence interval.
3. Name one bias that could change this result, and how to reduce it.

*Possible answers:* **1.** Cases: 20 exposed, 60 not. Controls: 20 exposed, 140 not. OR = (20 × 140) ÷ (20 × 60) = 2,800 ÷ 1,200 = 2.33. **2.** SE = √(1/20 + 1/20 + 1/60 + 1/140) = √0.124 = 0.352. ln(2.33) = 0.847. Limits: e^(0.847 − 0.690) = 1.17 and e^(0.847 + 0.690) = 4.65. **3.** For example, recall bias (families of burned children may report open fires more), reduced by observing the kitchen; or selection bias, reduced by choosing controls from the same villages at random.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Case-control study | A study that starts from people with and without a disease and looks back at exposure | |
| Case | A person with the disease, by a clear definition | |
| Control | A person without the disease from the same population | |
| Odds | The number with a feature divided by the number without it | |
| Odds ratio | The odds of exposure in cases divided by the odds in controls | |
| Matching | Choosing controls like the cases in chosen factors | |
| Discordant pair | A matched pair in which case and control differ in exposure | |
| Recall bias | Cases and controls remembering exposure differently | |
| Incident case | A new case | |
| Nested case-control study | A case-control study inside a cohort | |

## Self-test

1. In a case-control study, where does the investigator start, from the exposure or from the outcome?
2. Why can a case-control study not measure the risk of disease?
3. 50 cases and 100 controls: 30 cases and 20 controls were exposed. Calculate the odds ratio.
4. An OR is 0.4 (95% CI 0.2 to 0.8). Explain it.
5. In a matched study, there are 18 pairs where only the case was exposed and 6 where only the control was exposed. Calculate the matched OR.
6. Explain recall bias with one example, and one way to reduce it.

### Answers

1. From the outcome: people with and without the disease.
2. The investigator chooses the number of cases and controls, so the share with the disease is not that of the population.
3. Cases: 30 exposed, 20 not. Controls: 20 exposed, 80 not. OR = (30 × 80) ÷ (20 × 20) = 2,400 ÷ 400 = 6.0.
4. The exposure is less common in cases: the odds of disease are about 60% lower in the exposed. The interval does not include 1, so chance alone is an unlikely explanation. It may be protective, if bias and confounding are ruled out.
5. 18 ÷ 6 = 3.0.
6. Cases remember past exposure better or differently, for example mothers of babies with a birth defect recalling medicines. Use records made before the outcome.

## Reading

- Bonita R, Beaglehole R and Kjellström T, *Basic Epidemiology*, 2nd edition, WHO, 2006, free at who.int, chapter 3
- CDC, *Principles of Epidemiology in Public Health Practice*, 3rd edition, free at cdc.gov, lesson 1
- Doll R and Hill A B, Smoking and carcinoma of the lung, *British Medical Journal*, 1950
- Schulz K F and Grimes D A, Case-control studies: research in reverse, *The Lancet*, 2002
