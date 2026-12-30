# Chapter 8. The normal distribution

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. describe the shape of the normal distribution and its two parameters;
2. use the 68–95–99.7 rule;
3. change a value into a z-score and find a probability from a table or a spreadsheet;
4. find the value that cuts off a given share of people;
5. explain how a reference range is made, and why some healthy people fall outside it;
6. use z-scores of growth, and check whether data are roughly normal.

## Opening case

A laboratory gives a reference range of 130 to 170 g/L for the haemoglobin of adult men. A healthy young man has a result of 128 g/L, and he is told that he is "abnormal". He is worried, eats well and feels fine. His brother asks: "How can a healthy man be outside the normal range?"

**Discuss:** How do you think the range was made? Should every healthy person fall inside it?

## 1. The shape

![The normal distribution. A bell curve of the haemoglobin of healthy men, normal with mean 150 and SD 10 grams per litre, with a scale from 120 to 180. The central band from 140 to 160, within 1 SD, holds 68 percent; within 2 SD, 130 to 170, 95 percent; within 3 SD, 120 to 180, 99.7 percent.](../../../img/st08-normal.svg)

Many measurements in health, such as height, birth weight at term and the haemoglobin of healthy adults, have a **normal distribution** in a large group. Its shape is a **bell**:

- it is **symmetric** around the middle;
- the **mean, median and mode** are the same;
- most values are near the middle, and fewer and fewer are far away;
- in theory it goes on for ever in both directions, but very far values are extremely rare.

A normal distribution is fixed by two numbers: the **mean** μ (the Greek letter mu), which sets the middle, and the **standard deviation** σ (sigma), which sets the width. We write N(μ, σ).

Abraham de Moivre found the curve in 1733, and Carl Friedrich Gauss used it for errors of measurement. It is also called the Gaussian distribution.

## 2. The 68–95–99.7 rule

For any normal distribution:

| Within | Share of values |
|---|---|
| 1 SD of the mean | about **68%** |
| 2 SD of the mean | about **95%** (exactly 1.96 SD) |
| 3 SD of the mean | about **99.7%** |

**Worked example.** In a population of healthy men (invented), haemoglobin is N(150, 10) g/L.

- About 68% of men are between 140 and 160 g/L.
- About 95% are between 130 and 170 g/L.
- About 99.7% are between 120 and 180 g/L.
- Because the curve is symmetric, about 2.5% are below 130 g/L, and 2.5% are above 170.

## 3. z-scores

A **z-score** says how many SDs a value is above or below the mean.

**z = (value − mean) ÷ SD**

*Example.* A man has 135 g/L. z = (135 − 150) ÷ 10 = **−1.5**. He is 1.5 SDs below the mean.

z-scores allow us to compare values on different scales. The **standard normal** distribution is N(0, 1): every normal value becomes a z-score from it.

**Part of the table of the standard normal.** It gives the share of values **below** z.

| z | 0 | 0.5 | 1.0 | 1.28 | 1.5 | 1.645 | 1.96 | 2.0 | 2.5 | 3.0 |
|---|---|---|---|---|---|---|---|---|---|---|
| Share below | 0.500 | 0.691 | 0.841 | 0.900 | 0.933 | 0.950 | 0.975 | 0.977 | 0.994 | 0.999 |

For a negative z, use symmetry: the share below −z = 1 − the share below z.

**Worked examples with N(150, 10):**

| Question | z | Calculation | Answer |
|---|---|---|---|
| Share below 130 | −2.0 | 1 − 0.977 | **0.023** |
| Share below 135 | −1.5 | 1 − 0.933 | **0.067** |
| Share above 165 | 1.5 | 1 − 0.933 | **0.067** |
| Share between 140 and 165 | −1 and 1.5 | 0.933 − (1 − 0.841) | **0.774** |

Always draw a small bell and shade the area you want. It prevents most mistakes.

**In a spreadsheet.** =NORM.DIST(130;150;10;1) gives 0.0228, the share below 130. =NORM.S.DIST(−2;1) gives the same for a z-score.

## 4. From a share to a value

Sometimes we know the share and want the value.

*Example.* Below which haemoglobin are the lowest 10% of these men? The z with 0.10 below it is −1.28. Value = mean + z × SD = 150 + (−1.28 × 10) = **137.2 g/L**.

In a spreadsheet: =NORM.INV(0.1;150;10) gives 137.2.

## 5. Reference ranges

![Reference range. A bell curve of healthy men with the middle 95 percent shaded, from 130 to 170 grams per litre, mean plus or minus 1.96 SD: the reference range. The two tails, below 130 and above 170, each hold 2.5 percent of healthy people. Outside the range is not the same as ill; look at the whole person.](../../../img/st08-reference.svg)

A **reference range** (often called "the normal range") is usually made by measuring many healthy people and taking the middle **95%**: mean ± 1.96 SD.

For N(150, 10): 150 − 1.96 × 10 = **130.4** and 150 + 1.96 × 10 = **169.6**. So the range is about 130 to 170 g/L.

**Back to the opening case.** By its design, **5% of healthy people fall outside a reference range**: 2.5% below and 2.5% above. A result of 128 g/L in a healthy, well man may be one of these. It is a reason to look at the whole person, perhaps to repeat the test, not a diagnosis on its own.

**More tests, more "abnormal" results.** If a healthy person has 20 independent tests, P(all inside the range) = 0.95²⁰ = 0.36. So about two healthy people in three will have at least one result outside a range.

**Ranges differ.** A range depends on the people measured (age, sex, pregnancy, altitude) and on the laboratory's method. Use the range of your own laboratory. For some decisions, the limit is a **clinical cut-off** set by outcomes, not the middle 95% of healthy people. WHO's limit for anaemia in pregnancy is such a cut-off.

## 6. Growth z-scores

The WHO Child Growth Standards (2006) describe how healthy children grow, from children in six countries who were breastfed and well cared for. A child's measurement is given as a z-score compared with children of the same sex and age, or the same length.

| Measure | Below −2 | Below −3 |
|---|---|---|
| Weight-for-height | Wasting | Severe wasting |
| Height-for-age | Stunting | Severe stunting |
| Weight-for-age | Underweight | Severe underweight |

*Example.* A child's weight-for-height z-score is −2.4. The child is below −2 but not below −3: **moderate wasting**. WHO uses tables and software for these z-scores, because growth data are not exactly normal; do not calculate them by hand from a mean and an SD.

Below −2 SD lies about 2.3% of a healthy population. When many more children than this are below −2 in a district, the district has a problem of nutrition.

## 7. Is it normal?

Many health data are **not** normal: lengths of stay, incomes, the number of visits, the viral load. Before using methods that assume normality, check:

1. **Histogram:** is it roughly a symmetric bell?
2. **Mean and median:** are they close? A mean much higher than the median shows a skew to the right.
3. **Mean and SD:** for a value that cannot be below 0, if the mean is less than about 2 SDs, the data cannot be normal. A mean stay of 5 days with an SD of 6 days is skewed.
4. **A normal plot** (Q–Q plot): the points lie close to a straight line if the data are normal. Free programs such as jamovi draw it.

**Skewed data** can often be made more normal by taking the logarithm of each value. Or we use methods that do not assume normality (chapter 12).

## Common errors

- Forgetting to change a value into a z-score before using the table.
- Using the share below when the question asks for the share above.
- Calling every result outside the reference range a disease.
- Using a range from another laboratory or another group of people.
- Assuming normality for skewed data such as lengths of stay.

## Class activity (15 minutes)

Work in groups of three. In a large hospital, the birth weight of babies born at term is roughly N(3,200, 500) g (invented).

1. What share of term babies weigh less than 2,500 g? (z = −1.4; share below 1.4 is 0.919.)
2. Between which weights do the middle 95% of babies lie?
3. A baby weighs 4,500 g. What is the z-score? Is the baby unusual?
4. Why is the cut-off of 2,500 g for "low birth weight" not the same as "below the reference range"?

*Possible answers:* **1.** 1 − 0.919 = 0.081, about 8%. **2.** 3,200 ± 1.96 × 500 = 2,220 to 4,180 g. **3.** z = (4,500 − 3,200) ÷ 500 = 2.6. Yes: above the range, very few babies (less than 1%) are this heavy. Check the mother for diabetes. **4.** 2,500 g is a clinical cut-off, chosen because babies below it have more illness and death. It is the same for every place. A reference range is the middle 95% of one population.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Normal distribution | A symmetric bell-shaped distribution set by its mean and SD | |
| z-score | The number of SDs a value is above or below the mean | |
| Standard normal | The normal distribution with mean 0 and SD 1 | |
| Reference range | The range of the middle 95% of healthy people | |
| Clinical cut-off | A limit set by the risk of harm, not by the spread of healthy values | |
| Wasting | Low weight for height (below −2 z-scores) | |
| Stunting | Low height for age (below −2 z-scores) | |
| Skew | A long tail on one side | |

## Self-test

1. Adult height in a group is N(165, 7) cm. What share is taller than 179 cm?
2. In question 1, between which heights do about 68% of adults lie?
3. Find the z-score of a height of 154 cm, and the share below it (share below 1.6 is 0.945).
4. A healthy woman has 12 independent blood tests. What is the probability that at least one is outside its 95% range?
5. A child's height-for-age z-score is −3.2. What does this mean?
6. The mean hospital stay is 4 days with an SD of 5 days. Can stays be normal? Why?

### Answers

1. 179 is 2 SDs above the mean, so about 2.5% (more exactly 2.3%).
2. 158 to 172 cm.
3. z = (154 − 165) ÷ 7 = −1.57, about −1.6. Share below about 1 − 0.945 = 0.055, about 5.5%.
4. 1 − 0.95¹² = 1 − 0.54 = 0.46.
5. Severe stunting: the child is much shorter than healthy children of the same age and sex.
6. No. Stays cannot be below 0, and the mean is less than one SD above 0, so the data are skewed to the right.

## Reading

- WHO, *WHO Child Growth Standards: Methods and Development*, 2006, free at who.int
- Altman D and Bland J, The normal distribution, *BMJ*, 1995, free online
- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, section 4.1
