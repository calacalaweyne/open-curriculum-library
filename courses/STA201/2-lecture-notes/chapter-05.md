# Chapter 5. Diagnostic and screening tests

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. build the two-by-two table of a test against the true condition;
2. calculate and explain sensitivity and specificity;
3. calculate and explain the positive and negative predictive values;
4. show how prevalence changes the meaning of a positive result;
5. explain why a cut-off is a trade-off, and what two tests in a row do;
6. name the conditions that make screening worthwhile, and its harms.

## Opening case

A rapid test for malaria is used in two places. In a village in the rainy season, about 1 in 5 children with fever has malaria. In a city clinic in the dry season, about 1 in 100 has malaria. The leaflet says that the test finds 95% of children with malaria and is negative in 95% of children without it. A nurse in the city says: "A positive result means the child almost certainly has malaria."

**Discuss:** Is the nurse right? Does the same positive result mean the same thing in both places?

## 1. The two-by-two table

![Two-by-two table of a test. A table with the true condition across the top and the test result down the side. Cell a, true positive, correctly found. Cell b, false positive, a false alarm. Cell c, false negative, a missed case. Cell d, true negative, correctly reassured. Sensitivity is a divided by a plus c; specificity is d divided by b plus d; the positive predictive value is a divided by a plus b; the negative predictive value is d divided by c plus d.](../../../img/st05-table.svg)

We compare the test result with the **true condition**, found by a better method called the **reference standard** (or "gold standard"), for example microscopy by an expert.

| | Has the condition | Does not have it | Total |
|---|---|---|---|
| **Test positive** | **a** true positives | **b** false positives | a + b |
| **Test negative** | **c** false negatives | **d** true negatives | c + d |
| **Total** | a + c | b + d | N |

- A **false positive** tells a healthy person that they are ill.
- A **false negative** tells an ill person that they are well.

Both errors harm. The harm of each depends on the disease and the treatment.

## 2. Sensitivity and specificity

These two numbers describe the **test**. They look at people whose true condition we know.

| Measure | Question | Formula |
|---|---|---|
| **Sensitivity** | Of those **with** the condition, how many test positive? | a ÷ (a + c) |
| **Specificity** | Of those **without** the condition, how many test negative? | d ÷ (b + d) |

**Two sentences to remember:**

- A test with high sensitivity, when **negative**, helps to rule the condition **out**. (Few false negatives.)
- A test with high specificity, when **positive**, helps to rule the condition **in**. (Few false positives.)

Sensitivity and specificity stay about the same from place to place, if the test is used the same way and the patients are similar.

## 3. Predictive values

These two numbers answer the patient's question. They look at people whose **test result** we know.

| Measure | Question | Formula |
|---|---|---|
| **Positive predictive value (PPV)** | Of those who test **positive**, how many have the condition? | a ÷ (a + b) |
| **Negative predictive value (NPV)** | Of those who test **negative**, how many do not have it? | d ÷ (c + d) |

The PPV is P(condition | positive). Sensitivity is P(positive | condition). These are the two reversed conditions of chapter 4.

## 4. Prevalence changes everything

![Prevalence changes the predictive value. The same test with 95 percent sensitivity and specificity in two places. In a village where 20 percent of children with fever have malaria, about 23 of 100 children test positive and 19 of them have malaria: a positive predictive value of 83 percent. In a city where 1 percent have malaria, about 6 of 100 test positive and only about 1 has malaria: 16 percent. When few are ill, most positive results are false.](../../../img/st05-prevalence.svg)

The **prevalence** is the proportion of people in the group who have the condition. It is the prior of Bayes' theorem (chapter 4).

**Worked example: the village (prevalence 20%).** Imagine 1,000 children with fever.

| | Malaria | No malaria | Total |
|---|---|---|---|
| **Positive** | 200 × 0.95 = **190** | 800 × 0.05 = **40** | 230 |
| **Negative** | 10 | 760 | 770 |
| **Total** | 200 | 800 | 1,000 |

PPV = 190 ÷ 230 = **0.83**. NPV = 760 ÷ 770 = **0.987**.

**Worked example: the city (prevalence 1%).** Imagine 10,000 children with fever.

| | Malaria | No malaria | Total |
|---|---|---|---|
| **Positive** | 100 × 0.95 = **95** | 9,900 × 0.05 = **495** | 590 |
| **Negative** | 5 | 9,405 | 9,410 |
| **Total** | 100 | 9,900 | 10,000 |

PPV = 95 ÷ 590 = **0.16**. NPV = 9,405 ÷ 9,410 = **0.9995**.

**The same test, the same positive result, but very different meaning.** In the village, 83 of 100 positive children have malaria. In the city, only 16 of 100 do. The nurse in the city is wrong: most positive results there are false, because so many children are healthy.

**When prevalence is low:** the PPV falls, and the NPV is very high. A negative result is reassuring; a positive result needs confirming.

**What to do in practice.** WHO advises that every suspected case of malaria is confirmed by a parasite test before treatment (WHO, *Guidelines for Malaria*). A positive rapid test in a low-prevalence place still guides treatment, but the health worker also looks for other causes of fever, such as pneumonia or urinary infection, and follows the national guideline.

## 5. Likelihood ratios

A **likelihood ratio** says how much a result changes the odds of the condition.

- **LR+** = sensitivity ÷ (1 − specificity). For the malaria test: 0.95 ÷ 0.05 = **19**.
- **LR−** = (1 − sensitivity) ÷ specificity: 0.05 ÷ 0.95 = **0.05**.

An LR+ above 10 or an LR− below 0.1 changes the probability a lot. An LR near 1 changes almost nothing. Likelihood ratios do not depend on prevalence, so clinicians can carry them from place to place.

## 6. Cut-offs and two tests

![Cut-off of a test. Two overlapping bell curves of a test value, one for healthy people and one for ill people, with a dashed cut-off line between them. Moving the cut-off lower finds more ill people but gives more false alarms; moving it higher gives fewer false alarms but misses more cases. No cut-off is free: weigh the harm of a missed case against a false alarm.](../../../img/st05-cutoff.svg)

Many tests give a number, such as blood glucose. We choose a **cut-off** above which we call the result positive.

- A **lower** cut-off finds more true cases: sensitivity rises, but specificity falls.
- A **higher** cut-off gives fewer false alarms: specificity rises, but sensitivity falls.

There is no cut-off without a cost. It is chosen by weighing the harm of missing a case against the harm of a false alarm.

**Two tests in a row (serial testing).** Call a person positive only if two independent tests are both positive. With two tests of 95% sensitivity and 95% specificity:

- sensitivity falls to 0.95 × 0.95 = **0.90**;
- specificity rises to 1 − 0.05 × 0.05 = **0.9975**;
- in the city, the PPV rises from 0.16 to about **0.78**.

This is why WHO's strategy for HIV testing uses more than one test in a row before a person is told that they are HIV-positive (WHO, *Consolidated Guidelines on HIV Testing Services*, 2019). A false positive HIV diagnosis does great harm.

**Two tests side by side (parallel testing).** Call a person positive if **either** test is positive. Sensitivity rises and specificity falls. This suits a dangerous disease that must not be missed.

*These calculations assume that the two tests make their errors independently. Tests of the same kind often make the same errors, so the real gain is smaller.*

## 7. Screening

**Screening** means testing people who feel well, to find a disease early. Diagnosis means testing people who already have signs.

Wilson and Jungner set out principles for screening for WHO in 1968. In short:

1. The disease is an important health problem.
2. There is an accepted treatment, and treating early helps.
3. There is a stage without signs in which the disease can be found.
4. The test is acceptable to people and accurate enough.
5. Services exist to diagnose and treat the people found.
6. The costs are reasonable compared with the benefit.

**Harms of screening:** false positives cause fear, more tests and sometimes needless treatment; false negatives give false comfort; some cases found would never have caused harm (**overdiagnosis**). A good screening program explains both benefits and harms to people before they choose.

## Common errors

- Confusing sensitivity with the PPV.
- Thinking that a test that is "95% accurate" means a 95% chance of disease after a positive result.
- Using a PPV from one place in a place with a different prevalence.
- Forgetting to add up the columns and rows to check the table.
- Thinking that two tests in a row always improve everything. Sensitivity falls.

## Class activity (15 minutes)

Work in groups of three. A screening test for a condition has a sensitivity of 80% and a specificity of 90%. The prevalence in the group screened is 10%.

1. Make the two-by-two table for 1,000 people.
2. Calculate the PPV and the NPV.
3. A woman tests positive. What would you tell her in two plain sentences?
4. The program now screens a group where the prevalence is 1%. Will the PPV rise or fall? Why?

*Possible answers:* **1.** Condition: 100; positive 80, negative 20. No condition: 900; positive 90, negative 810. Totals: positive 170, negative 830. **2.** PPV 80 ÷ 170 = 0.47. NPV 810 ÷ 830 = 0.976. **3.** "Of 100 women with a result like yours, about 47 have the condition and 53 do not. We need a second test to be sure." **4.** It falls, because there are fewer true cases and still many false positives from the healthy people.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Reference standard | The best available method to find the true condition | |
| True positive | A person with the condition whose test is positive | |
| False positive | A person without the condition whose test is positive | |
| False negative | A person with the condition whose test is negative | |
| Sensitivity | The share of people with the condition who test positive | |
| Specificity | The share of people without the condition who test negative | |
| Positive predictive value | The share of positive results that are true | |
| Negative predictive value | The share of negative results that are true | |
| Prevalence | The share of a group who have the condition at one time | |
| Cut-off | The value that divides positive from negative results | |
| Screening | Testing people without signs to find a disease early | |
| Overdiagnosis | Finding a disease that would never have caused harm | |

## Self-test

1. A test is positive in 72 of 80 people with a disease. What is its sensitivity?
2. A test is negative in 285 of 300 people without the disease. What is its specificity?
3. For the city in the opening case, why is the NPV almost 100%?
4. Explain the difference between sensitivity and PPV in one sentence each.
5. What happens to sensitivity and specificity when the cut-off for diabetes is lowered?
6. Name three principles of Wilson and Jungner.

### Answers

1. 72 ÷ 80 = 0.90, or 90%.
2. 285 ÷ 300 = 0.95, or 95%.
3. Very few children have malaria, and the test misses few of them, so almost every negative child is truly free of malaria.
4. Sensitivity: of the people with the disease, the share who test positive. PPV: of the people who test positive, the share who have the disease.
5. Sensitivity rises and specificity falls.
6. Any three: an important problem; an accepted treatment that works better early; a stage without signs; an acceptable and accurate test; services to treat; reasonable cost.

## Reading

- WHO, *Guidelines for Malaria*, current edition, free at who.int
- WHO, *Consolidated Guidelines on HIV Testing Services*, 2019, free at who.int
- Wilson J and Jungner G, *Principles and Practice of Screening for Disease*, WHO Public Health Papers 34, 1968, free at who.int
- Altman D and Bland J, Diagnostic tests 1: sensitivity and specificity, *BMJ*, 1994, free online
