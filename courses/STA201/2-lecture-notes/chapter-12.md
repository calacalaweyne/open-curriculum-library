# Chapter 12. Comparing groups

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. choose a suitable test from the type of data and the design;
2. carry out and explain a t-test for two independent groups;
3. carry out and explain a paired t-test;
4. explain when analysis of variance is used;
5. carry out and explain a chi-square test for a two-by-two table;
6. check the assumptions of a test, and name a rank test to use when they fail.

## Opening case

A school of nursing tries two ways to teach drug calculations. Eight students learn in a lecture; eight others learn in small groups. In a test out of 15, the lecture group has a mean of **7.0** and the small-group class a mean of **9.75**. The head of the school asks: "Is this a real difference, or could it happen with any two groups of eight?"

**Discuss:** What would make you believe the difference is real? What else would you want to know about the students?

## 1. Choosing a test

![Choosing a test. A decision tree. For a numerical outcome: two groups, the t-test, or Mann-Whitney; the same people twice, the paired t-test, or Wilcoxon; three or more groups, ANOVA, or Kruskal-Wallis. For a categorical outcome with counts: expected counts of 5 or more, the chi-square test; small counts, Fisher exact test. The tests in brackets are rank tests for skewed or ordinal data.](../../../img/st12-choose.svg)

| Question | Data | Design | Test |
|---|---|---|---|
| Are two means different? | Numerical, roughly normal | Two separate groups | **t-test for two independent groups** |
| Has a mean changed? | Numerical, differences roughly normal | The same people measured twice | **Paired t-test** |
| Are three or more means different? | Numerical, roughly normal | Three or more groups | **Analysis of variance (ANOVA)** |
| Are two or more proportions different? | Categorical | Groups in a table | **Chi-square test** (or Fisher's exact test for small numbers) |
| Same questions, data skewed or ordinal | Numerical or ordinal | Two groups / paired | **Mann–Whitney** / **Wilcoxon signed-rank** |

Every test answers the same kind of question as chapter 11: how surprising would this difference be if there were really no difference?

## 2. The t-test for two independent groups

**Worked example: the opening case.**

| | n | Scores | Mean | SD |
|---|---|---|---|---|
| Lecture | 8 | 6, 8, 5, 7, 9, 6, 7, 8 | 7.00 | 1.31 |
| Small groups | 8 | 9, 10, 8, 11, 9, 12, 10, 9 | 9.75 | 1.28 |

H₀: the two methods give the same mean score.

1. Difference in means: 9.75 − 7.00 = **2.75**.
2. **Pooled SD**, because the SDs are similar: √((7 × 1.714 + 7 × 1.643) ÷ 14) = √1.679 = **1.30**.
3. SE of the difference: 1.30 × √(1/8 + 1/8) = 1.30 × 0.5 = **0.65**.
4. t = 2.75 ÷ 0.648 = **4.24**, with 8 + 8 − 2 = 14 degrees of freedom.
5. p = **0.0008**.
6. 95% CI for the difference: 2.75 ± 2.145 × 0.648 = **1.36 to 4.14** points.

**Conclusion.** The small-group students scored on average 2.75 points higher (95% CI 1.4 to 4.1; p < 0.001). If the methods were equal, a difference this large would be very rare. But the groups were small, and we must ask whether the students were chosen at random. If the stronger students chose the small groups, the test cannot separate the method from the students.

**In a spreadsheet.** =T.TEST(A1:A8;B1:B8;2;2) gives the p-value: 2 for two-sided, the last 2 for two independent groups with equal spread. Use 3 if the spreads are very different (Welch's test).

**Assumptions:** the two groups are independent; each is roughly normal (or large); for the pooled version, the SDs are similar.

## 3. The paired t-test

When the **same people** are measured twice, we analyse the **differences**. Each person is compared with themselves, which removes much of the variation between people.

**Worked example.** Ten adults with high blood pressure join an exercise and salt program (invented). Systolic blood pressure in mmHg:

| Person | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Before | 150 | 142 | 160 | 155 | 148 | 165 | 152 | 158 | 147 | 161 |
| After | 140 | 138 | 150 | 149 | 145 | 152 | 147 | 150 | 140 | 155 |
| Fall | 10 | 4 | 10 | 6 | 3 | 13 | 5 | 8 | 7 | 6 |

1. Mean fall = 72 ÷ 10 = **7.2 mmHg**; SD of the falls = **3.08**.
2. SE = 3.08 ÷ √10 = **0.975**.
3. t = 7.2 ÷ 0.975 = **7.38**, with 9 degrees of freedom. p < 0.0001.
4. 95% CI: 7.2 ± 2.262 × 0.975 = **5.0 to 9.4 mmHg**.

**But:** without a comparison group, the fall may be due to other things: the patients were chosen when their pressure was high and it would fall a little anyway (**regression to the mean**, chapter 13), they felt calmer on the second visit, or the season changed. A paired test tells us that the numbers changed, not why.

In a spreadsheet: =T.TEST(A1:A10;B1:B10;2;1). The 1 means paired.

## 4. Three or more groups: analysis of variance

Doing many t-tests between pairs of groups raises the chance of a false alarm (chapter 11). **One-way analysis of variance (ANOVA)** tests all groups at once.

ANOVA compares the spread **between** the group means with the spread **within** the groups. If the group means differ more than the variation inside groups would explain, the **F statistic** is large and p is small.

*Example.* Length of stay in days after the same operation on three wards (invented), 5 patients each:

| Ward | Stays | Mean |
|---|---|---|
| A | 4, 5, 6, 5, 4 | 4.8 |
| B | 6, 7, 6, 8, 7 | 6.8 |
| C | 5, 6, 5, 7, 6 | 5.8 |

A program such as jamovi gives F = 7.14, p = 0.009. At least one ward differs from the others. Further tests, planned to control false alarms, show which.

## 5. The chi-square test

The **chi-square test** (χ², "kai-square") compares proportions in a table of counts. It compares the **observed** counts O with the counts **expected** E if there were no difference.

**Worked example.** 200 patients after surgery are given a new or an old dressing at random (invented).

| Observed | Infected | Not infected | Total |
|---|---|---|---|
| New dressing | 10 | 90 | 100 |
| Old dressing | 22 | 78 | 100 |
| **Total** | **32** | **168** | **200** |

1. **Expected counts:** row total × column total ÷ grand total. For "new, infected": 100 × 32 ÷ 200 = **16**. The others: 84, 16 and 84.
2. For each cell, (O − E)² ÷ E:
   - new, infected: (10 − 16)² ÷ 16 = 2.25
   - new, not infected: (90 − 84)² ÷ 84 = 0.43
   - old, infected: (22 − 16)² ÷ 16 = 2.25
   - old, not infected: (78 − 84)² ÷ 84 = 0.43
3. χ² = 2.25 + 0.43 + 2.25 + 0.43 = **5.36**.
4. Degrees of freedom = (rows − 1) × (columns − 1) = 1. The value for p = 0.05 is 3.84. Our χ² is larger, so p < 0.05. Exactly, **p = 0.021**.

**Conclusion.** Infection was 10% with the new dressing and 22% with the old (p = 0.02). Because patients were allocated at random, the dressing is the likely reason.

**Small numbers.** The chi-square test needs expected counts of about 5 or more in each cell. If they are smaller, use **Fisher's exact test**. Many programs also give a version with Yates' correction for 2 × 2 tables, which is a little more cautious: here it gives p = 0.034.

In a spreadsheet: =CHISQ.TEST(observed range; expected range) gives p = 0.021.

## 6. When the assumptions fail: rank tests

When data are clearly skewed, ordinal (such as pain scores), or the groups are very small, use a test based on **ranks**: put all values in order and use their places instead of their values.

| Instead of | Use |
|---|---|
| t-test for two independent groups | **Mann–Whitney U test** (also called the Wilcoxon rank-sum test) |
| Paired t-test | **Wilcoxon signed-rank test** |
| One-way ANOVA | **Kruskal–Wallis test** |

For the teaching methods, the Mann–Whitney test gives p = 0.003; for the blood pressure, the Wilcoxon signed-rank test gives p = 0.002. Both agree with the t-tests. Rank tests are free in programs such as jamovi and R.

## Common errors

- Using a t-test for two independent groups on paired data, or the reverse.
- Doing many t-tests instead of one ANOVA.
- Using a chi-square test on percentages instead of counts.
- Using a chi-square test when expected counts are very small.
- Forgetting that a significant difference in a study that was not randomised may be due to differences between the groups.

## Class activity (15 minutes)

Work in groups of three. For each study, name the type of data, the design and the test. Then answer question 6.

1. The weight of babies at 6 months in two villages, one with a nutrition program.
2. The pain score (0 to 10) of 15 patients before and after a new way of positioning.
3. Whether mothers in three districts breastfed only during the first 6 months: yes or no.
4. The haemoglobin of 20 women before and after 3 months of iron tablets.
5. The length of stay (very skewed) of patients in two hospitals.
6. In study 3, district X has 40 of 100 mothers, Y 55 of 100 and Z 25 of 50. Calculate the expected count of "yes" in district X.

*Possible answers:* **1.** Numerical; two independent groups; t-test (Mann–Whitney if skewed). **2.** Ordinal; paired; Wilcoxon signed-rank. **3.** Categorical; three groups; chi-square (2 × 3 table). **4.** Numerical; paired; paired t-test. **5.** Numerical, skewed; two groups; Mann–Whitney. **6.** Total yes = 120 of 250. Expected in X = 100 × 120 ÷ 250 = 48.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Independent groups | Groups made of different people | |
| Paired data | Two measurements on the same person or matched pairs | |
| t-test | A test to compare means | |
| Analysis of variance | A test to compare three or more means | |
| Chi-square test | A test to compare proportions in a table of counts | |
| Expected count | The count expected in a cell if there were no difference | |
| Assumption | A condition that a test needs to give correct answers | |
| Rank test | A test that uses the order of values, not the values | |
| Regression to the mean | Very high or low values tend to be closer to the average when measured again | |

## Self-test

1. Which test would you use to compare the mean birth weight of babies of smokers and non-smokers?
2. In the paired example, why is the paired t-test better than a t-test for two groups?
3. In a 2 × 2 table, the row totals are 60 and 40 and the column totals are 30 and 70. Find the expected count in the top-left cell.
4. A chi-square test gives χ² = 2.1 with 1 degree of freedom. Is p above or below 0.05?
5. Why should we not do three t-tests to compare three wards?
6. Name the rank test that replaces the paired t-test.

### Answers

1. A t-test for two independent groups (Mann–Whitney if the weights are clearly skewed).
2. Each person is compared with themselves, so the large differences between people do not hide the change.
3. 60 × 30 ÷ 100 = 18.
4. Above 0.05, because 2.1 is less than 3.84.
5. Each test has a chance of a false alarm, so three tests together raise that chance. ANOVA tests all three together.
6. The Wilcoxon signed-rank test.

## Reading

- Kirkwood B and Sterne J, *Essential Medical Statistics*, 2nd edition, Blackwell, 2003, chapters 7, 9 and 17
- The jamovi project, *jamovi*, free software and user guide at jamovi.org
- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, chapters 6 and 7
