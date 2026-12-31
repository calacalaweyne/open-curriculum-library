# Chapter 7. Analysis II: the main findings

**Suggested time:** 1 hour of class and 4 hours of project work, with a meeting with your supervisor

> **You have learned a part of this already.** Tests are in STA201, chapters 11 to 13. Confounding is in RES301, chapters 2 and 4. Here you answer your comparing objective and look behind the result.

## Outcomes

By the end of this chapter you will be able to:

1. compare two groups with a difference and its interval;
2. choose a test that fits, and read its result with care;
3. look for a third factor by making layers;
4. report a result that you did not expect.

## Opening case

The result is there: with a demonstration 64.8% are correct, without one 40.4%. Samuel writes, "We have proved that demonstrations work!" Hawa is quiet. Then she says, "Perhaps women with more schooling come to the demonstration, and they would also mix it better without it."

**Discuss:** How can the group find out if Hawa is right? Is the word "proved" allowed?

## 1. The difference first

| | Correct | Not | Total | % correct |
|---|---|---|---|---|
| **Has seen a demonstration** | 105 | 57 | 162 | 64.8 |
| **Has not** | 46 | 68 | 114 | 40.4 |

The difference is **24.4 points, 95% CI 12.8 to 36.1**. This is the most important number. It says **how much**, and how sure we are.

The test comes second: chi-square 16.2, p < 0.001. In words: *if there were no difference at all, such a large one would be very rare.*

**Which test?**

| You compare | Test |
|---|---|
| Two shares | Chi-square. Fisher's exact test if an expected number is under 5 |
| Two means | t-test |
| The same people before and after, means | Paired t-test |
| Two medians, very uneven values | Mann-Whitney test |
| Two measured values | Correlation |

**What p does not say:** not how large the difference is, not how important, not that it is true, and not why.

## 2. Is a third factor behind it?

Make **layers**: look at people with little school alone, and at people with more school alone. Then schooling can no longer explain the difference inside a layer.

![The same comparison in two layers of schooling. Three pairs of bars with invented data. All: 64.8 percent correct with a demonstration and 40.4 without, difference 24 points. Less than 5 years of school: 54.5 and 32.0, difference 22 points. 5 years or more: 72.7 and 57.6, difference 15 points. The difference becomes smaller, but it stays in both layers.](../../../img/gp07-layers.svg)

| | Demonstration: correct | None: correct | Difference |
|---|---|---|---|
| **Less than 5 years of school** (n = 141) | 36 of 66 (54.5%) | 24 of 75 (32.0%) | 22.5 points |
| **5 years or more** (n = 121) | 64 of 88 (72.7%) | 19 of 33 (57.6%) | 15.2 points |

*Invented data, without the 14 people whose schooling is not known.*

**How to read it**

1. Hawa was **partly right.** People with more schooling have seen a demonstration more often (88 of 121, against 66 of 141), and they are correct more often.
2. The difference is **smaller inside the layers** (22 and 15 points, and not 24). A part of it came from schooling.
3. But it is **still there** in both layers. Schooling alone probably does not explain it.
4. In a layer there are **fewer people, so it is less sure.** The 95% intervals are 7 to 38 points in the first layer and −4 to 34 in the second. The second one contains zero: with these 121 people alone we could not be sure.

**So what may you write?** *"Caregivers who had seen a demonstration were more often correct, also within groups of similar schooling."* Not: *"The demonstration caused it."* Other factors that nobody measured may be behind it, and the study is a photograph.

**If the difference disappears in the layers,** you have found something important too. Write it.

**Small layers mislead.** With 8 people in a cell the percentage jumps. Two or three layers are enough. Choose the factor **before** you look, as in your plan.

## 3. The result that you did not expect

| You find | Honest | Not honest |
|---|---|---|
| No difference | "We found no clear difference (4 points, 95% CI −9 to 17). Our study cannot exclude a middle-sized one" | "Demonstrations do not work" |
| The opposite | Check the coding first. Then report it | Leave it out |
| Something not in the plan | "Additional finding, to be tested in another study" | "Our aim was ..." |
| p = 0.06 | Give the difference and the interval | "Almost significant" |

**First check, then think.** Is 1 really "yes" in this column? Was 9 left in? A result that is much too beautiful is also checked.

*Even after a demonstration, 57 of 162 still make an error.* This sentence was not planned. For the health centre it is perhaps the most useful one.

## 4. Themes

If you have words: go from codes to three or four themes. Each theme gets a **sentence as a name**, two or three quotations with numbers, and one voice that does not fit. Show it to somebody who knows the place, and ask, "Does this sound true to you?"

*From the open question of the group:*

- **"I do not have the things that I need":** "I have no bottle that shows one litre." (P14)
- **"I was shown, but I did not learn":** "She showed it so fast, and I was at the back." (P52)

**The words explain the numbers.** The weakest step was measuring one litre. Now we know why.

## This week

> **Do now:** Answer each remaining objective with one table or chart and one sentence. Make layers for the most important third factor. Prepare the page for the progress review in week 8.

## Common errors

- Trying tests until one is significant.
- "Proved" and "shows that it causes" after a study that only watched.
- Reporting p without the difference.
- Hiding a result because the supervisor may be disappointed.

## Class activity (20 minutes)

In a town, people who carry a lighter have lung cancer more often. In 200 people: with lighter 18 of 100 are ill, without 4 of 100. Now make layers. *Smokers:* with lighter 17 of 85, without 2 of 10. *People who do not smoke:* with lighter 1 of 15, without 2 of 90. **1.** Calculate all percentages. **2.** What happened to the difference among smokers? **3.** Why is the layer of people who do not smoke difficult to read? **4.** Write one honest sentence.

*Possible answers:* **1.** 18% and 4%. Smokers 20% and 20%. The others 6.7% and 2.2%. **2.** It disappeared. **3.** Only 3 people are ill in it; one person more or less changes everything. **4.** "Among smokers, carrying a lighter made no difference. Smoking probably explains the link."

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Difference in points | One percentage minus another | |
| Layer (stratum) | A group of people who are similar in one factor | |
| Confounder | A third factor that is linked with both | |
| Additional finding | A result that was not planned | |
| p value | How rare such data would be if there were no difference | |

## Self-test

1. 40 of 80 against 24 of 80. What is the difference in points?
2. The difference is 20 points in all people and 1 point in each layer of age. What do you think?
3. "p < 0.001, so the effect is very large." Right or wrong?
4. You find no difference with 40 people. May you write "There is no difference"?
5. Which words do you use after a cross-sectional study: "was linked with" or "caused"?

### Answers

1. 50% − 30% = 20 points.
2. Age probably explains almost all of it.
3. Wrong. p says nothing about the size.
4. No. Give the interval, and say that the study was small.
5. "Was linked with".

## Reading

- STA201, chapters 11 to 13
- RES301, chapters 4 and 9
