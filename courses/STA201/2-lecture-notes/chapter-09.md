# Chapter 9. Sampling and the standard error

**Suggested time:** 1 hour (shares week 10 with chapter 10)

## Outcomes

By the end of this chapter you will be able to:

1. describe simple random, systematic, stratified and cluster sampling;
2. explain why random sampling protects against bias;
3. explain what a sampling distribution is;
4. calculate the standard error of a mean and of a proportion;
5. state the central limit theorem, and show it with a simulation.

## Opening case

Two students each want to know the average waiting time at a large clinic. One sits at the door on Monday morning and asks the first 30 patients. The other uses the register of the whole month, picks 30 patients by random numbers, and finds their times. They get different answers. The first student says: "My sample is as good, it is also 30 people."

**Discuss:** Which sample is more likely to show the true average? Why might the first be wrong?

## 1. Ways to take a sample

![Ways of sampling. Four panels of 36 dots, with the chosen people coloured. Simple random: every person has the same chance. Systematic: every k-th person after a random start, a whole column. Stratified: a random sample from each of three groups. Cluster: two whole groups chosen at random, such as villages. Random choice leaves only chance error, and chance can be measured.](../../../img/st09-methods.svg)

| Method | How | Good for | Watch for |
|---|---|---|---|
| **Simple random** | Every person has the same chance; use random numbers | Small, listed populations | Needs a full list (a **sampling frame**) |
| **Systematic** | Take every k-th person from a list, after a random start | Registers, queues | A pattern in the list, for example every 7th day is a Sunday |
| **Stratified** | Divide into groups (strata) such as districts or ages; take a random sample from each | Making sure small groups are included | Needs the group of each person |
| **Cluster** | Choose random groups such as villages, then measure people in them | Large areas without a full list | People in one cluster are alike, so more are needed |
| **Convenience** | Whoever is easy to reach | Pilot tests only | Usually biased |

Large household surveys, such as the Demographic and Health Surveys, use cluster sampling in two stages: first random areas, then random households in each area.

**Why random?** In a random sample, the choice does not depend on anything about the person. So the sample is not pushed towards people who come early, live near the road, or speak the same language as the researcher. **Random sampling does not guarantee a perfect sample, but it makes errors due to chance only, and chance can be measured.**

**Back to the opening case.** Monday morning patients may wait longer (crowds) or shorter (staff are fresh). The first sample has bias that no calculation can remove. The second sample has only chance error.

## 2. The sampling distribution

If we took many random samples of the same size, each would give a slightly different mean. The **sampling distribution** is the distribution of these sample means.

- Its centre is at the true population mean, if the samples are random.
- Its spread is smaller than the spread of individual people, because averages are less extreme than single values.

## 3. The standard error

The **standard error (SE)** is the standard deviation of the sampling distribution. It tells us how much a sample statistic varies from sample to sample.

**Standard error of a mean:** SE = SD ÷ √n

*Example.* Haemoglobin in children has an SD of 15 g/L.

| Sample size n | SE |
|---|---|
| 25 | 15 ÷ 5 = 3.0 |
| 100 | 15 ÷ 10 = 1.5 |
| 400 | 15 ÷ 20 = 0.75 |

To halve the SE, we need **four times** as many people.

**Standard error of a proportion:** SE = √(p × (1 − p) ÷ n)

*Example.* 300 of 400 children are vaccinated, p = 0.75. SE = √(0.75 × 0.25 ÷ 400) = √0.000469 = **0.0217**, about 2 percentage points.

**SD or SE?** The SD describes how much **people** differ. The SE describes how precise an **estimate** is. Report the SD to describe a group, and the SE (or better, a confidence interval) to show how sure we are of the mean.

## 4. The central limit theorem

![Central limit theorem. Three histograms from a simulation. Left, the hospital stays of individual people, strongly skewed, mean 5.0 days, SD 4.0. Middle, the means of 1,000 samples of 5 people, less skewed, SD 1.79. Right, the means of samples of 30, close to a normal bell, SD 0.74. Means centre on the true mean, and their SD equals the SD divided by the square root of n.](../../../img/st09-clt.svg)

**The central limit theorem:** when the sample is large enough, the sampling distribution of the mean is close to **normal**, even if the individual values are not.

**A simulation.** A computer made a population of 100,000 hospital stays, strongly skewed: mean 5.0 days, median 3.8 days, SD 4.0 days. It then took 1,000 random samples and found the mean of each.

| Sample size | Mean of the 1,000 means | SD of the means | SD ÷ √n | Shape |
|---|---|---|---|---|
| 5 | 5.0 | 1.79 | 1.78 | Still skewed |
| 30 | 5.0 | 0.74 | 0.73 | Close to normal |

The means centre on the true mean, their spread matches SD ÷ √n, and with 30 people their distribution is close to a bell. You can repeat this in a spreadsheet: make a column of skewed values, take random samples with =RAND() and compare the histograms.

**Why it matters.** Because sample means are roughly normal, we can use the normal distribution of chapter 8 to say how far a sample mean is likely to be from the true mean. Chapter 10 does this.

A common rule says that 30 or more is often enough, but a strongly skewed population needs more.

## Common errors

- Thinking that a large sample cannot be biased.
- Confusing the SD with the SE.
- Using cluster sampling but calculating the SE as for simple random sampling. It is too small.
- Choosing "random" people by walking around, which is not random.

## Class activity (10 minutes)

In pairs. A district has 40 villages with 12,000 households. A team can visit 600 households.

1. Why is simple random sampling of households difficult here?
2. Describe a cluster sample in two stages.
3. The survey finds 180 of 600 households with a latrine. Calculate p and its SE (as if simple random).
4. Why is the real SE larger?

*Possible answers:* **1.** There is no list of all 12,000 households, and visits spread over 40 villages cost much time. **2.** Choose 20 villages at random; in each, choose 30 households at random from a list made on the day. **3.** p = 0.30; SE = √(0.30 × 0.70 ÷ 600) = √0.00035 = 0.0187. **4.** Households in one village are alike, so 600 households in 20 villages hold less information than 600 chosen across the whole district.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Sampling frame | The list from which a sample is taken | |
| Random sample | A sample chosen by chance | |
| Stratified sample | Random samples from each group | |
| Cluster sample | A sample of whole groups, such as villages | |
| Sampling distribution | The distribution of a statistic over many samples | |
| Standard error | The SD of a statistic over many samples | |
| Central limit theorem | Means of large samples are close to normal | |

## Self-test

1. Name one strength and one weakness of systematic sampling.
2. A sample of 64 adults has a mean blood pressure of 128 mmHg with an SD of 16. Calculate the SE.
3. How many adults would give an SE of 1 mmHg?
4. 45 of 150 nurses report back pain. Calculate p and its SE.
5. Explain the difference between SD and SE in one sentence each.
6. State the central limit theorem in your own words.

### Answers

1. Strength: easy with a register or a queue. Weakness: biased if the list has a pattern that matches the step.
2. 16 ÷ √64 = 16 ÷ 8 = 2 mmHg.
3. 16 ÷ √n = 1, so √n = 16 and n = 256.
4. p = 0.30; SE = √(0.30 × 0.70 ÷ 150) = √0.0014 = 0.037.
5. SD: how much people differ from each other. SE: how much a sample mean would differ from sample to sample.
6. When samples are large, their means have a roughly normal distribution around the true mean, even if the values themselves are not normal.

## Reading

- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, chapters 1 and 5
- The DHS Program, *Sampling and Household Listing Manual*, 2012, free at dhsprogram.com
