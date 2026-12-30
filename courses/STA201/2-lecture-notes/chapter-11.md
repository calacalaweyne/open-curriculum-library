# Chapter 11. Testing a hypothesis

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. write a null hypothesis and an alternative hypothesis for a health question;
2. explain what a p-value is, and what it is not;
3. carry out a test for one proportion with the normal distribution;
4. describe the two types of error, and the power of a study;
5. explain the link between a test and a confidence interval;
6. tell a result that is statistically significant from one that is important.

## Opening case

A clinic tries a new way to dress leg ulcers. With the old way, about **50%** of ulcers healed in four weeks. Of the first **100** patients with the new way, **62** healed. The nurse in charge says: "62% is better than 50%. The new way works." A colleague says: "Maybe we were just lucky with these 100 patients."

**Discuss:** How could you decide between "it works" and "luck"? What would convince you?

## 1. The logic of a test

A test of a hypothesis works like a trial in a court: we assume innocence until the evidence is strong.

1. **Null hypothesis (H₀):** nothing has changed. *The new dressing heals 50%, like the old one.*
2. **Alternative hypothesis (H₁):** something has changed. *The new dressing heals a different share than 50%.*
3. **Collect data,** and calculate how far the result is from what H₀ expects.
4. **p-value:** if H₀ were true, how likely is a result at least as far from the expected value as ours?
5. **Decide:** a small p-value means the data would be surprising if H₀ were true, so we have evidence against H₀.

We usually test **two-sided**: H₁ allows a change in either direction. A new treatment could also be worse.

## 2. A test for one proportion

![The p-value. A bell curve of the z-score if the null hypothesis is true; z is usually near 0. The result, 62 of 100 healed against an expected 50 percent, gives z = 2.4. The two tails beyond minus 2.4 and plus 2.4 are shaded, each about 0.008, so the p-value is 0.016.](../../../img/st11-pvalue.svg)

**Worked example: the opening case.** H₀: p = 0.50. n = 100. Observed 62 of 100 = 0.62.

1. If H₀ is true, the SE of the proportion is √(0.50 × 0.50 ÷ 100) = **0.05**.
2. The test statistic is z = (0.62 − 0.50) ÷ 0.05 = **2.4**.
3. The share of the normal curve beyond ±2.4 is 2 × (1 − 0.9918) = **0.016**.

**p = 0.016.** If the new dressing were no better than the old, a result as far as 62 (or 38) of 100 would happen only about 16 times in 1,000 groups of 100. This is good evidence against H₀.

An exact binomial calculation (chapter 6) gives p = 0.021. The normal method is a shortcut for large samples.

**If only 56 had healed:** z = (0.56 − 0.50) ÷ 0.05 = 1.2, and p = **0.23**. A result like this happens often by chance. It is **not** evidence that the dressing works. It is also not proof that it does not work: the study may be too small.

## 3. What the p-value means

**The p-value is:** the probability of data as extreme as ours, **if H₀ were true**.

**The p-value is not:**

- the probability that H₀ is true;
- the probability that the result happened "by chance";
- a measure of how large or important the effect is.

These mistakes are so common that the American Statistical Association published a statement in 2016 (Wasserstein and Lazar). Its main points: a p-value alone does not measure the size of an effect or the truth of a hypothesis; decisions should not rest only on whether p passes 0.05; report the full results honestly.

**The 5% level.** Many studies call a result **statistically significant** when p < 0.05. This level, called α (alpha), is a convention, not a law of nature. p = 0.049 and p = 0.051 are almost the same evidence. Report the exact p-value.

## 4. Two kinds of error

| | H₀ is really true | H₀ is really false |
|---|---|---|
| **We reject H₀** | **Type I error** (false alarm). Probability α | Correct |
| **We do not reject H₀** | Correct | **Type II error** (missed effect). Probability β |

- A **type I error** says a treatment works when it does not. Patients may get a useless treatment.
- A **type II error** misses a treatment that works. Patients may lose a good one.

**Power** = 1 − β: the probability that a study finds a real effect. It depends on the size of the effect, the spread, α and above all the **sample size**.

*Example.* Suppose the new dressing really heals 62%. With α = 0.05, the power to find this difference from 50% is about:

| Patients | 50 | 100 | 200 | 400 |
|---|---|---|---|---|
| Power | 0.39 | 0.67 | 0.93 | almost 1.00 |

A study of 50 patients would miss this real benefit more often than it found it. Good studies plan their size **before** they start, usually for a power of 80% or 90%.

**Many tests, many false alarms.** If you do 20 tests where H₀ is true, each at α = 0.05, the probability of at least one "significant" result is 1 − 0.95²⁰ = **0.64**. Be wary of a study that tested many things and reports only the one that worked.

## 5. Tests and confidence intervals

A 95% confidence interval and a test at the 5% level agree. If the 95% CI does **not** contain the value of H₀, then p < 0.05.

For the opening case: 95% CI for the healing rate = 0.62 ± 1.96 × √(0.62 × 0.38 ÷ 100) = 0.62 ± 0.095 = **0.525 to 0.715**. The interval does not contain 0.50, which matches p = 0.016. It also shows the size: the new dressing may heal between about 53% and 72%.

**Report the interval, not only the p-value.** The interval shows both the evidence and the size of the effect.

## 6. Significant is not the same as important

![Significance and importance. Four 95 percent confidence intervals for a fall in blood pressure, with a line at no effect, 0, and a dashed line at the smallest change that matters, 5 millimetres of mercury. A huge study shows a fall from 0.6 to 1.4: real but tiny. A small study shows 3 to 13: may be important, but not sure. A third shows 6 to 12: clear and important. A fourth shows minus 1 to 2: probably no effect that matters.](../../../img/st11-importance.svg)

**Statistical significance** says that an effect is probably not zero. **Clinical importance** says that it is large enough to matter to patients.

- A trial with 20,000 people in each group finds that a tablet lowers blood pressure by **1 mmHg**. With an SD of 15 mmHg, p is far below 0.001. The effect is real but too small to matter for most patients.
- A trial with 20 people finds that an exercise program lowers blood pressure by 10 mmHg, with p = 0.08. The effect may be important, but the study is too small to be sure. It needs a larger study, not dismissal.

**Ask always:** how large is the effect, what is its confidence interval, and does that size matter to the patient?

## Common errors

- Saying that p = 0.03 means "a 3% chance that the treatment does not work".
- Saying that p > 0.05 proves that there is no effect.
- Calling a tiny effect important because p is small.
- Choosing a one-sided test after seeing the data, to make p smaller.
- Doing many tests and reporting only the significant ones.

## Class activity (15 minutes)

Work in groups of three. In a region, 60% of women give birth in a health facility (invented). After a program of free transport, a survey of 100 recent mothers finds that **70** gave birth in a facility.

1. Write H₀ and H₁.
2. Calculate the SE under H₀, the z-score and the p-value. (The share beyond ±2.04 is 0.041.)
3. Calculate the 95% CI for the new proportion.
4. Write a conclusion of two sentences for the program manager, with the size of the change.
5. Give one reason why the program might not be the cause of the rise.

*Possible answers:* **1.** H₀: p = 0.60. H₁: p ≠ 0.60. **2.** SE = √(0.60 × 0.40 ÷ 100) = 0.049; z = (0.70 − 0.60) ÷ 0.049 = 2.04; p = 0.041. **3.** 0.70 ± 1.96 × √(0.70 × 0.30 ÷ 100) = 0.70 ± 0.090 = 0.61 to 0.79. **4.** "The share of facility births in the survey was 70%, compared with 60% before (p = 0.04). The true share is probably between 61% and 79%." **5.** Other changes at the same time, for example a new clinic or a change in the survey method; no comparison area without the program.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Null hypothesis | The claim that there is no change or no difference | |
| Alternative hypothesis | The claim that there is a change or difference | |
| p-value | The probability of data as extreme as ours if the null hypothesis were true | |
| Statistically significant | With a p-value below the chosen level, usually 0.05 | |
| Type I error | Rejecting a null hypothesis that is true | |
| Type II error | Not rejecting a null hypothesis that is false | |
| Power | The probability of finding an effect that is real | |
| Two-sided test | A test that looks for a change in either direction | |
| Clinical importance | Whether an effect is large enough to matter to patients | |

## Self-test

1. Write H₀ and H₁ for: "Does a new vaccine change the rate of fever after vaccination from 10%?"
2. A study finds p = 0.20. A student writes: "The treatment does not work." Correct the student.
3. In a sample of 400 adults, 45% use a bed net. A program claims 50%. Calculate z and say whether the data agree with the claim (the share beyond ±2.0 is 0.046).
4. Explain a type I and a type II error with a test for a new drug.
5. Why does a larger study have more power?
6. A 95% CI for a difference in blood pressure is 0.2 to 1.1 mmHg. Is it significant? Is it important?

### Answers

1. H₀: the rate of fever is 10%. H₁: the rate is not 10%.
2. "The study did not find clear evidence of an effect. It may be too small. Look at the confidence interval."
3. SE = √(0.5 × 0.5 ÷ 400) = 0.025; z = (0.45 − 0.50) ÷ 0.025 = −2.0; p = 0.046. The data are some evidence against the claim of 50%.
4. Type I: we conclude the drug works when it does not. Type II: we conclude there is no clear effect when the drug really works.
5. The SE is smaller, so a real difference stands out more clearly from chance.
6. Significant, because the interval does not include 0. Probably not important: even the largest value, 1.1 mmHg, is a very small change.

## Reading

- Wasserstein R and Lazar N, The ASA statement on p-values: context, process, and purpose, *The American Statistician*, 2016, free online
- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, section 5.3
- Altman D and Bland J, Absence of evidence is not evidence of absence, *BMJ*, 1995, free online
