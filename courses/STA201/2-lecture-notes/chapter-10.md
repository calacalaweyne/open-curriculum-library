# Chapter 10. Confidence intervals

**Suggested time:** 1 hour (shares week 10 with chapter 9)

## Outcomes

By the end of this chapter you will be able to:

1. explain what a 95% confidence interval means, and what it does not mean;
2. calculate a confidence interval for a mean, with the normal and with the t distribution;
3. calculate a confidence interval for a proportion;
4. explain how the sample size and the level of confidence change the width;
5. calculate the sample size needed for a survey.

## Opening case

A survey of 400 children finds that 75% are fully vaccinated. The district target is 80%. The district officer says: "We missed the target." The survey team says: "The true coverage may still be 80%." A third person says: "We cannot know anything from a sample."

**Discuss:** Who is closest to right? How sure can we be about the true coverage?

## 1. What a confidence interval is

![Many confidence intervals. Twenty horizontal lines, each a 95 percent confidence interval for vaccination coverage from a different random sample of 400 children, with a dashed vertical line at the true value of 0.75. Almost all the intervals cross the true value; one, in red, misses it. About 19 in 20 intervals contain the true value.](../../../img/st10-intervals.svg)

A single number from a sample, such as 75%, is a **point estimate**. It is almost never exactly the true value. A **confidence interval (CI)** gives a range of values that are reasonable for the true value, with the level of confidence.

**A 95% CI:** if we took many random samples and made a 95% CI from each, about 95 of every 100 intervals would contain the true value.

**What it does not mean:** it does not mean that 95% of people have values in the range. That would be a reference range (chapter 8). And for one interval already made, the true value is either in it or not; the 95% describes the method.

## 2. CI for a mean

For a large sample (n about 30 or more):

**95% CI = mean ± 1.96 × SE**, with SE = SD ÷ √n

**Worked example.** 100 children have a mean haemoglobin of 112 g/L, SD 15.

- SE = 15 ÷ √100 = 1.5
- 1.96 × 1.5 = 2.94
- 95% CI = 112 − 2.94 to 112 + 2.94 = **109.1 to 114.9 g/L**

We are 95% confident that the true mean in the population is between 109.1 and 114.9 g/L.

**Small samples: the t distribution.** For a small sample, the SD itself is uncertain, and we use a slightly larger multiplier from the **t distribution**, with n − 1 **degrees of freedom**. William Gosset, who worked for a brewery in Dublin, published it in 1908 under the name "Student".

| Degrees of freedom | 4 | 9 | 19 | 29 | 99 | very large |
|---|---|---|---|---|---|---|
| t for a 95% CI | 2.776 | 2.262 | 2.093 | 2.045 | 1.984 | 1.960 |

*Example.* 10 patients stay a mean of 6.2 days after an operation, SD 2.0.

- SE = 2.0 ÷ √10 = 0.632
- t with 9 degrees of freedom = 2.262
- 2.262 × 0.632 = 1.43
- 95% CI = **4.8 to 7.6 days**

In a spreadsheet: =T.INV.2T(0.05;9) gives 2.262.

## 3. CI for a proportion

**95% CI = p ± 1.96 × √(p × (1 − p) ÷ n)**

**Worked example: the opening case.** p = 0.75, n = 400.

- SE = √(0.75 × 0.25 ÷ 400) = 0.0217
- 1.96 × 0.0217 = 0.0424
- 95% CI = **0.708 to 0.792**, or 70.8% to 79.2%

**Answer to the opening case.** The whole interval is **below 80%**. So the data show, with 95% confidence, that the true coverage is below the target. The survey team is wrong that 80% is still likely. The third person is wrong too: a sample of 400 tells us a lot. If the survey used clusters, the interval is wider (chapter 9), and the team should calculate it with the survey method.

This simple formula works well when n × p and n × (1 − p) are both at least about 10. For small numbers, programs such as jamovi or R use better methods.

## 4. What changes the width

| Change | Effect on the width |
|---|---|
| Larger sample | Narrower: width shrinks with √n, so 4 times the sample halves the width |
| More spread (larger SD) | Wider |
| Higher confidence (99% instead of 95%) | Wider: the multiplier is 2.58 instead of 1.96 |
| Cluster sampling | Wider than the simple formula shows |

A narrow interval shows a **precise** estimate. It does not show that the estimate is **unbiased**. A biased sample gives a precise wrong answer.

## 5. How large a sample?

To estimate a **proportion** within a margin d (half the width) with 95% confidence:

**n = 1.96² × p × (1 − p) ÷ d²**

If p is unknown, use p = 0.5, which gives the largest n.

| Expected p | Margin d | n |
|---|---|---|
| 0.5 | 0.05 (5 points) | 3.8416 × 0.25 ÷ 0.0025 = 384.2, so **385** |
| 0.5 | 0.03 | 1,067.1, so **1,068** |
| 0.3 | 0.05 | 322.7, so **323** |

Always round **up**. Then add more for people who refuse or cannot be found, and multiply for cluster sampling as the survey design says.

To estimate a **mean** within d: n = (1.96 × SD ÷ d)². *Example:* SD 15 g/L, d = 3 g/L: (1.96 × 15 ÷ 3)² = 96.04, so **97** children.

## Common errors

- Saying "95% of people are in the confidence interval".
- Using the SD instead of the SE in the formula.
- Using 1.96 for a very small sample instead of t.
- Rounding a sample size down.
- Thinking that a narrow interval proves that the study was well done.

## Class activity (10 minutes)

In pairs. In a survey of 250 mothers, 90 say they washed hands with soap after the last toilet visit (invented).

1. Calculate p and the 95% CI.
2. Explain the interval to the health committee in one sentence.
3. How many mothers would be needed for a margin of 4 points, if p is about 0.36?

*Possible answers:* **1.** p = 0.36. SE = √(0.36 × 0.64 ÷ 250) = 0.0304. 1.96 × 0.0304 = 0.0595. CI = 0.30 to 0.42. **2.** "Between about 30% and 42% of mothers in the area wash hands with soap; the true value is very likely in this range." **3.** 3.8416 × 0.36 × 0.64 ÷ 0.0016 = 553.2, so 554 mothers.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Point estimate | One value from a sample that estimates the true value | |
| Confidence interval | A range of reasonable values for the true value | |
| Margin of error | Half the width of a confidence interval | |
| t distribution | A distribution like the normal, but wider, used for small samples | |
| Degrees of freedom | A number linked with the sample size, here n − 1 | |
| Precision | How narrow an estimate's interval is | |
| Sample size | The number of people needed in a study | |

## Self-test

1. A sample of 64 adults has a mean cholesterol of 5.2 mmol/L, SD 0.8. Find the 95% CI.
2. A sample of 5 nurses has a mean sleep of 6.0 hours, SD 1.0. Find the 95% CI with t.
3. 120 of 300 patients are satisfied. Find the 95% CI for the proportion.
4. A report says: "Mean age 34 years (95% CI 31 to 37)." A reader says that 95% of the people were between 31 and 37. Correct the reader.
5. How many households are needed to estimate a proportion within 5 points, with no idea of p?
6. Name two things that make a confidence interval narrower.

### Answers

1. SE = 0.8 ÷ 8 = 0.1. 1.96 × 0.1 = 0.196. CI = 5.00 to 5.40 mmol/L.
2. SE = 1.0 ÷ √5 = 0.447. t (4 degrees of freedom) = 2.776. 2.776 × 0.447 = 1.24. CI = 4.8 to 7.2 hours.
3. p = 0.40; SE = √(0.40 × 0.60 ÷ 300) = 0.0283; 1.96 × 0.0283 = 0.055; CI = 0.345 to 0.455.
4. The interval is for the mean age of the population, not for the ages of people. People's ages are much more spread.
5. 385.
6. Any two: a larger sample; less spread; a lower level of confidence.

## Reading

- Altman D, Machin D, Bryant T and Gardner M, *Statistics with Confidence*, 2nd edition, BMJ Books, 2000
- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, sections 5.2 and 7.1
