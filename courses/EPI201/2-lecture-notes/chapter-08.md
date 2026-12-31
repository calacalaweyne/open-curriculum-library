# Chapter 8. Cohort studies

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. describe prospective and historical cohort studies;
2. calculate the risk in each group, the relative risk and the risk difference;
3. calculate the 95% confidence interval of a relative risk;
4. calculate a rate ratio from person-time;
5. calculate and explain the attributable fraction and the population attributable fraction;
6. name the main problems of cohort studies, such as loss to follow-up and the healthy worker effect.

## Opening case

A district has a large stone quarry. Workers cut stone and breathe fine dust. The district team lists 1,200 quarry workers and 1,800 workers from farms and shops in the same villages, all free of tuberculosis. After five years, 36 quarry workers and 12 other workers have developed tuberculosis. A union leader asks: "How much more risk do the quarry workers have, and how many of their cases could be prevented?"

**Discuss:** This study started from the exposure, not from the disease. What can it measure that a case-control study cannot?

## 1. The design

![Cohort design. People free of disease are divided into exposed, 1,200 quarry workers, and not exposed, 1,800 other workers. Both groups are followed for 5 years. 36 of 1,200 exposed workers get tuberculosis, a risk of 3.0 percent; 12 of 1,800 others, a risk of 0.67 percent. The relative risk is 4.5.](../../../img/ep08-design.svg)

A **cohort study** starts from the **exposure**:

1. Choose people who are **free of the outcome**.
2. Measure their **exposure**.
3. **Follow** them over time.
4. Count **new cases** in the exposed and the unexposed, and compare.

The word "cohort" comes from a unit of the Roman army that marched together. A cohort study follows a group forward in time, and so it measures **incidence** (chapter 3).

| Type | When the exposure was measured | Example |
|---|---|---|
| **Prospective cohort** | Now, then people are followed into the future | Framingham Heart Study, from 1948 in a town in the United States |
| **Historical (retrospective) cohort** | In the past, from records; the outcome has already happened | Using old employment records of a factory to compare deaths of workers by job |

Both look **forward** from exposure to outcome. They differ only in when the investigator starts.

**Famous cohorts.** In 1951 Doll and Hill wrote to all doctors in the United Kingdom, and about 40,000 answered questions on smoking. Their deaths were followed for fifty years. Doctors who smoked all their lives died about ten years earlier than lifelong non-smokers (Doll and colleagues, 2004). Snow's comparison of the two water companies (chapter 1) was a **natural experiment**: a cohort in which chance, not choice, decided the exposure.

## 2. Analysing a cohort: risks

The table has **exposure in rows** and **outcome in columns**, as in chapter 6.

**Back to the opening case.**

| | Tuberculosis | No tuberculosis | Total |
|---|---|---|---|
| **Quarry workers** | 36 | 1,164 | 1,200 |
| **Other workers** | 12 | 1,788 | 1,800 |

- Risk in the exposed: R₁ = 36 ÷ 1,200 = **0.030** (30 for each 1,000 in five years)
- Risk in the unexposed: R₀ = 12 ÷ 1,800 = **0.0067** (6.7 for each 1,000 in five years)

**Relative risk (risk ratio, RR)** = R₁ ÷ R₀ = 0.030 ÷ 0.00667 = **4.5**

Quarry workers had **4.5 times the risk** of tuberculosis in five years.

**Risk difference (RD)** = R₁ − R₀ = 0.030 − 0.0067 = **0.0233**: **23.3 extra cases for each 1,000 quarry workers** in five years.

| Measure | Answers | Use |
|---|---|---|
| **Relative risk** | How strong is the link? | Judging cause (chapter 11) |
| **Risk difference** | How many extra cases does the exposure give? | Planning, and explaining to the public |

A large RR for a rare disease can mean few extra cases. A small RR for a common disease can mean many. So report both.

## 3. The confidence interval of the relative risk

As for the odds ratio, use logarithms:

1. ln(RR) = ln(4.5) = 1.504
2. Standard error = √(1/a − 1/(a + b) + 1/c − 1/(c + d)) = √(1/36 − 1/1,200 + 1/12 − 1/1,800) = √0.1097 = **0.331**
3. Lower limit = e^(1.504 − 1.96 × 0.331) = **2.35**
4. Upper limit = e^(1.504 + 1.96 × 0.331) = **8.61**

**RR 4.5 (95% CI 2.35 to 8.61).** The interval is wide, because only 12 cases came from the unexposed group, but it does not include 1.

## 4. Rates and the rate ratio

When people are followed for different times, use **person-time** (chapter 3).

*Example.* In a cohort of adults, smokers gave 6,000 person-years and had 30 heart attacks; non-smokers gave 8,000 person-years and had 10.

- Rate in smokers = 30 ÷ 6,000 = **5.0 for each 1,000 person-years**
- Rate in non-smokers = 10 ÷ 8,000 = **1.25 for each 1,000 person-years**
- **Rate ratio** = 5.0 ÷ 1.25 = **4.0**

The rate ratio is read like the relative risk.

## 5. Impact: how much could be prevented?

![Impact measures. Bars of cases for each 1,000 in 5 years: 6.7 in the unexposed and 30 in quarry workers. The top part of the quarry bar, 23.3, is the extra risk, the risk difference. The attributable fraction in the exposed is 23.3 divided by 30, 78 percent. If 40 percent of men work in the quarry, the population attributable fraction is 58 percent. Both assume that the link is causal.](../../../img/ep08-impact.svg)

**Attributable fraction in the exposed (AF)** asks: of the cases among the exposed, what share is due to the exposure?

AF = (RR − 1) ÷ RR = (4.5 − 1) ÷ 4.5 = **0.778**, or **77.8%**

So about **78% of the tuberculosis among quarry workers** would not have happened without the dust, if the link is causal and nothing else differs. Good dust control could prevent most of their cases.

**Population attributable fraction (PAF)** asks: of all the cases in the **whole population**, what share is due to the exposure? It depends on how common the exposure is.

PAF = Pe × (RR − 1) ÷ [1 + Pe × (RR − 1)], where **Pe** is the share of the population that is exposed.

*Example.* If 40% of adult men in the district work in the quarry: PAF = 0.4 × 3.5 ÷ (1 + 0.4 × 3.5) = 1.4 ÷ 2.4 = **0.583**, or **58%** of the tuberculosis among these men.

If only 5% worked in the quarry: PAF = 0.05 × 3.5 ÷ (1 + 0.175) = **15%**.

| Measure | Answers |
|---|---|
| Relative risk | How much more likely the exposed are to get the disease |
| Risk difference | How many extra cases among the exposed |
| Attributable fraction | What share of the exposed people's cases is due to the exposure |
| Population attributable fraction | What share of all cases in the population is due to the exposure |

These measures assume that the link is **causal** (chapter 11), and they need careful use when several causes act together: the PAFs of different causes can add up to more than 100%, because one case can have several causes (chapter 2).

## 6. Strengths and weaknesses

| Strengths | Weaknesses |
|---|---|
| Measures **incidence** and risk directly | Slow: may take many years |
| The order of events is clear: exposure before outcome | Expensive, with large numbers |
| Good for **rare exposures** (choose an exposed group) | Not good for rare diseases |
| Can study **many outcomes** of one exposure | **Loss to follow-up** can bias the results |
| Exposure is measured before the outcome, so no recall bias | Exposures and methods may change over time |

**Loss to follow-up.** If people who leave the study differ from those who stay, the results are biased. For example, if sick quarry workers go home to other villages and are not found, the risk in quarry workers is too low. Keep good addresses and phone numbers, visit often, and report how many were lost in each group. Losses above about 20% are a serious concern.

**The healthy worker effect.** People in work are healthier than the general population, which includes people too ill to work. So workers compared with the general population often seem to have lower death rates, even in a harmful job. Compare workers with other workers, as in the opening case.

## Common errors

- Calling an odds ratio from a case-control study a "relative risk" when the disease is common.
- Including people who already have the outcome at the start.
- Forgetting to give the time over which a risk was measured.
- Giving only the relative risk, and not the risk difference.
- Ignoring loss to follow-up.

## Class activity (15 minutes)

Work in groups of three. A cohort of 2,000 pregnant women is followed to delivery. 400 women did heavy farm work in late pregnancy; 40 of them had a baby with low birth weight. Of the 1,600 other women, 80 had a baby with low birth weight.

1. Draw the table, and calculate the risk in each group, the RR and the RD.
2. Calculate the attributable fraction in the exposed.
3. Calculate the population attributable fraction, with Pe = 400 ÷ 2,000.
4. Name one confounder that the team should measure.

*Possible answers:* **1.** Heavy work: 40 of 400 = 0.10. Other: 80 of 1,600 = 0.05. RR = 2.0. RD = 0.05: 50 extra low birth weight babies for each 1,000 women doing heavy work. **2.** (2 − 1) ÷ 2 = 50%. **3.** Pe = 0.2; PAF = 0.2 × 1 ÷ (1 + 0.2) = 0.167, about 17%. **4.** For example poverty, the mother's nutrition, age, malaria or anaemia.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Cohort study | A study that follows exposed and unexposed people forward to the outcome | |
| Prospective cohort | A cohort followed from now into the future | |
| Historical cohort | A cohort built from past records | |
| Relative risk | The risk in the exposed divided by the risk in the unexposed | |
| Risk difference | The risk in the exposed minus the risk in the unexposed | |
| Rate ratio | The incidence rate in the exposed divided by the rate in the unexposed | |
| Attributable fraction | The share of the exposed people's cases due to the exposure | |
| Population attributable fraction | The share of all cases in a population due to the exposure | |
| Loss to follow-up | People who leave a study before the end | |
| Healthy worker effect | Lower death rates in workers because people in work are healthier | |

## Self-test

1. Where does a cohort study start: from the exposure or from the outcome?
2. 500 children who sleep under nets and 500 who do not are followed for a year. 20 and 60 get malaria. Calculate the RR and the RD.
3. Explain the RR of question 2 in one sentence.
4. RR = 3.0. Calculate the attributable fraction in the exposed.
5. RR = 3.0 and 10% of the population is exposed. Calculate the PAF.
6. Explain the healthy worker effect, and how to avoid it.

### Answers

1. From the exposure.
2. Nets: 20 ÷ 500 = 0.04. No nets: 60 ÷ 500 = 0.12. RR = 0.04 ÷ 0.12 = 0.33. RD = −0.08: 80 fewer cases for each 1,000 children with nets in a year.
3. Children who slept under nets had one third of the risk of malaria in a year.
4. (3 − 1) ÷ 3 = 0.67, or 67%.
5. 0.1 × 2 ÷ (1 + 0.1 × 2) = 0.2 ÷ 1.2 = 0.167, or about 17%.
6. Workers are healthier than the general population, because the very ill do not work, so they seem to have lower death rates. Compare workers with other workers.

## Reading

- Bonita R, Beaglehole R and Kjellström T, *Basic Epidemiology*, 2nd edition, WHO, 2006, free at who.int, chapter 3
- CDC, *Principles of Epidemiology in Public Health Practice*, 3rd edition, free at cdc.gov, lesson 3
- Doll R, Peto R, Boreham J and Sutherland I, Mortality in relation to smoking: 50 years' observations on male British doctors, *British Medical Journal*, 2004
- Grimes D A and Schulz K F, Cohort studies: marching towards outcomes, *The Lancet*, 2002
