# Chapter 13. Relationships

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. draw and describe a scatter plot;
2. calculate and explain the correlation coefficient r;
3. fit and use a simple regression line, and explain R²;
4. calculate a risk ratio and an odds ratio from a two-by-two table;
5. explain confounding, and show it with a table;
6. explain regression to the mean and the limits of prediction.

## Opening case

Two hospitals publish their death rates after admission. Hospital A: **4.8%**. Hospital B: **12.2%**. A newspaper writes: "Hospital B is a dangerous place. Go to A." A doctor at Hospital B says that B is the referral hospital and receives the most severe patients.

**Discuss:** Can the doctor be right? What table would you ask for before choosing a hospital?

## 1. Scatter plots

![Scatter plot with a regression line. A scatter plot of age, 30 to 75 years, against systolic blood pressure, 118 to 147 millimetres of mercury, for 10 adults. The dots rise from left to right close to a red line: blood pressure equals 97.9 plus 0.622 times age; r is 0.95 and R squared 0.90. Use the line only inside the range of the data.](../../../img/st13-scatter.svg)

A **scatter plot** shows two numerical variables: one dot for each person. Put the variable that may explain the other on the horizontal axis (x), and the outcome on the vertical axis (y).

**Worked example.** Age and systolic blood pressure of 10 adults (invented):

| Age (years) | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 |
|---|---|---|---|---|---|---|---|---|---|---|
| BP (mmHg) | 118 | 121 | 119 | 128 | 126 | 135 | 131 | 142 | 138 | 147 |

**Describe a scatter plot with three words:**

- **direction:** up (positive) or down (negative);
- **form:** a straight line or a curve;
- **strength:** the dots close to the line, or widely spread.

Here: positive, roughly straight, strong. Look also for **outliers**.

## 2. The correlation coefficient

The **Pearson correlation coefficient r** measures how close the dots are to a **straight line**.

| r | Meaning |
|---|---|
| +1 | All dots on a rising line |
| about +0.7 | Strong positive |
| about +0.3 | Weak positive |
| 0 | No straight-line relationship |
| −1 | All dots on a falling line |

For the blood pressure data, **r = 0.95**: a very strong positive relationship.

In a spreadsheet: =CORREL(A1:A10;B1:B10).

**Three warnings:**

1. r measures only **straight-line** relationships. A strong curve, such as the risk of death against body weight (high at both ends), can have r near 0.
2. One **outlier** can make r much larger or smaller.
3. **Correlation is not causation.** Two variables can move together because a third causes both (section 5).

## 3. Simple regression

A **regression line** predicts y from x:

**y = a + b × x**

- b is the **slope**: how much y changes on average when x rises by 1.
- a is the **intercept**: the value of y when x = 0.

The line is chosen so that the squared vertical distances of the dots from it are as small as possible: the **least squares** line.

**Worked example.** For the blood pressure data:

- mean age = 52.5; mean BP = 130.5
- b = Σ(x − x̄)(y − ȳ) ÷ Σ(x − x̄)² = 1,282.5 ÷ 2,062.5 = **0.622**
- a = ȳ − b × x̄ = 130.5 − 0.622 × 52.5 = **97.9**

**BP = 97.9 + 0.622 × age**

Each extra year of age goes with about 0.6 mmHg higher blood pressure on average, or about 6 mmHg for 10 years.

*Prediction.* For age 62: 97.9 + 0.622 × 62 = **136.4 mmHg**.

**R²** (r squared) is the share of the variation in y that the line explains. Here R² = 0.95² = **0.90**: age explains about 90% of the variation in these invented data. In real data, it is much lower.

**Do not extrapolate.** For age 20, the line gives 110.3 mmHg. But we have no one below 30, and the relationship may be different in young people. Use the line only within the range of the data.

In a spreadsheet: =SLOPE(), =INTERCEPT() and =RSQ() give b, a and R².

## 4. Risk ratio and odds ratio

For two categorical variables, such as an exposure and a disease, we use a two-by-two table.

| | Disease | No disease | Total |
|---|---|---|---|
| **Exposed** | a = 30 | b = 70 | 100 |
| **Not exposed** | c = 10 | d = 90 | 100 |

*In this invented study of adults, "exposed" means smoking and "disease" means chronic cough.*

**Risk ratio (RR)** = risk in the exposed ÷ risk in the not exposed  
= (30 ÷ 100) ÷ (10 ÷ 100) = 0.30 ÷ 0.10 = **3.0**

Smokers in this study were 3 times as likely to have a chronic cough.

**Odds ratio (OR)** = (a × d) ÷ (b × c) = (30 × 90) ÷ (70 × 10) = 2,700 ÷ 700 = **3.86**

The **odds** are the number with the disease divided by the number without: for smokers 30 ÷ 70 = 0.43; for non-smokers 10 ÷ 90 = 0.11.

| | Risk ratio | Odds ratio |
|---|---|---|
| Used in | Cohort studies and trials | Case-control studies, and logistic regression |
| Easy to explain | Yes: "three times as likely" | Less: it is about odds |
| When the disease is rare | Almost the same as the OR | Almost the same as the RR |
| When the disease is common | Smaller | Larger, so it can exaggerate |

**No effect:** RR = 1 or OR = 1. A 95% CI that **includes 1** means that the data are compatible with no effect. Here the 95% CI for the RR is about **1.6 to 5.8**, and for the OR **1.8 to 8.4**: both exclude 1.

Richard Doll and Austin Bradford Hill used the case-control design in 1950 to show the strong link between smoking and lung cancer.

## 5. Confounding

![Simpson's paradox. Bars of death rates in two hospitals. For severe patients, hospital A 20 percent and B 15 percent. For mild patients, both 1 percent. For all patients together, A 4.8 percent and B 12.2 percent. B is better for severe patients but looks worse overall, because 80 percent of its patients are severe. Compare like with like.](../../../img/st13-confounding.svg)

A **confounder** is a third variable that is linked with both the exposure and the outcome, and makes a link look stronger, weaker, or even reversed.

**The opening case with the full table (invented):**

| | Severe: deaths | Mild: deaths | All: deaths |
|---|---|---|---|
| Hospital A | 40 of 200 = **20%** | 8 of 800 = **1%** | 48 of 1,000 = **4.8%** |
| Hospital B | 120 of 800 = **15%** | 2 of 200 = **1%** | 122 of 1,000 = **12.2%** |

- For **severe** patients, B is **better** (15% against 20%).
- For **mild** patients, they are the same (1%).
- **Overall**, B looks worse, because 80% of its patients are severe, and only 20% of A's.

Severity is the confounder. Reversing a comparison when groups are combined is called **Simpson's paradox**. Before you compare hospitals, schools or districts, compare like with like: by age, severity or other factors. This is called **stratifying** or **adjusting**.

**Ways to deal with confounding:**

| When | How |
|---|---|
| Design | Randomisation (the best), matching, restriction to one group |
| Analysis | Stratified tables, adjusted rates, multiple regression |

Only randomisation also balances confounders that nobody measured.

**From association to cause.** Bradford Hill (1965) suggested points to consider before calling a link causal, such as the strength of the link, its consistency in different studies, the right order in time (cause before effect), a dose-response (more exposure, more disease) and a plausible mechanism. They are a guide, not a checklist.

## 6. Regression to the mean

When people are chosen **because** a measurement was very high or very low, their next measurement is usually closer to the average, even with no treatment. Part of a single measurement is chance, and chance is not repeated.

*Example.* Patients with the highest blood pressure at one clinic visit will on average have lower blood pressure at the next visit, without any treatment. A study without a comparison group can mistake this for the effect of a treatment.

Francis Galton described it in 1886, comparing the heights of parents and children.

## Common errors

- Saying that a strong correlation proves cause.
- Using r for a curved relationship.
- Predicting outside the range of the data.
- Reading an odds ratio as a risk ratio when the disease is common.
- Comparing crude rates between groups that differ in age or severity.
- Calling a fall after a high first reading the effect of a treatment.

## Class activity (15 minutes)

Work in groups of three. In a study (invented), 200 children under five were followed through the rainy season. 100 slept under a treated bed net and 100 did not.

| | Malaria | No malaria | Total |
|---|---|---|---|
| Net | 12 | 88 | 100 |
| No net | 30 | 70 | 100 |

1. Calculate the risk in each group and the risk ratio.
2. Calculate the odds ratio. Why is it further from 1 than the RR?
3. Families who use nets may also live in better houses. Explain why this could confound the result.
4. What study design would remove this problem?

*Possible answers:* **1.** 12 ÷ 100 = 0.12; 30 ÷ 100 = 0.30; RR = 0.12 ÷ 0.30 = 0.40: children with nets had 60% less risk. **2.** OR = (12 × 70) ÷ (88 × 30) = 840 ÷ 2,640 = 0.32. Malaria is common here, so the OR exaggerates the effect compared with the RR. **3.** Better houses, with screens and less standing water, lower malaria and go with net use, so part of the effect may be the houses. **4.** A randomised trial: chance decides which families get nets. Large trials of this kind have been done, and reviews show that treated nets save the lives of children (Pryce and colleagues, Cochrane review, 2018).

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Scatter plot | A graph with one dot for each person, for two numerical variables | |
| Correlation coefficient | A number from −1 to +1 for the strength of a straight-line relationship | |
| Regression line | The line that predicts one variable from another | |
| Slope | The change in y for each rise of 1 in x | |
| Risk ratio | The risk in the exposed divided by the risk in the not exposed | |
| Odds ratio | The odds in one group divided by the odds in another | |
| Confounder | A third variable linked with both exposure and outcome | |
| Simpson's paradox | A comparison that reverses when groups are combined | |
| Extrapolation | Predicting outside the range of the data | |
| Regression to the mean | Extreme values tend to be less extreme when measured again | |

## Self-test

1. A study finds r = −0.6 between hours of exercise a week and body mass index. Describe the relationship.
2. Using BP = 97.9 + 0.622 × age, predict the BP at age 48.
3. Why should we not use the line to predict the BP of a child of 10?
4. In a cohort, 20 of 200 workers exposed to dust and 5 of 200 not exposed developed asthma. Calculate the RR.
5. In question 4, calculate the OR. Why are the RR and OR close?
6. Countries with more doctors have more deaths from cancer. Give one confounder.

### Answers

1. A moderately strong negative relationship: people who exercise more tend to have a lower BMI. It does not prove that the exercise causes it.
2. 97.9 + 0.622 × 48 = 97.9 + 29.9 = 127.8 mmHg.
3. The data cover ages 30 to 75 only. Children's blood pressure follows other rules.
4. (20 ÷ 200) ÷ (5 ÷ 200) = 0.10 ÷ 0.025 = 4.0.
5. (20 × 195) ÷ (180 × 5) = 3,900 ÷ 900 = 4.33. Asthma is fairly rare in both groups, so the OR is close to the RR.
6. Age: richer countries have more doctors and older people, and older people have more cancer. (Also better diagnosis and registration of deaths.)

## Reading

- Bland J and Altman D, Statistics notes: the odds ratio, *BMJ*, 2000, free online
- Hill A B, The environment and disease: association or causation?, *Proceedings of the Royal Society of Medicine*, 1965, free online
- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, chapter 8
- Spiegelhalter D, *The Art of Statistics*, Pelican, 2019, chapters 4 and 5
