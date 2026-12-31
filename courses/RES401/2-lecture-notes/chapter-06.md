# Chapter 6. Analysis I: who took part?

**Suggested time:** 1 hour of class and 4 hours of project work, with a meeting with your supervisor

> **You have learned a part of this already.** Mean, median, percentages and graphs are in STA201, chapters 2 and 3. Here we use them for the first pages of your results.

## Outcomes

By the end of this chapter you will be able to:

1. follow your analysis plan step by step;
2. show the way of the participants in a flow diagram;
3. describe the sample in one table;
4. answer the first objective with a number and its interval.

## Opening case

Lina opens the program and clicks on "All tests". It gives 34 pages. "Now we only need to look for the stars," says Samuel. The supervisor asks one question: "Who are the 276 people?" Nobody can answer.

**Discuss:** Why does the supervisor ask this first? What do you need before you look for differences?

## 1. The order

1. Take the analysis plan of your proposal. Put a tick behind each line that is done.
2. **Who took part?** Flow and table 1.
3. **The main result** with its interval.
4. The other objectives.
5. What was not in the plan is called "additional".

Write each step into a small **diary of the analysis**: file, formula or menu, result. In three weeks you will not remember.

**Which program?** A spreadsheet is enough for most student studies. jamovi, R and Epi Info are free. A program calculates everything you ask for, also nonsense.

## 2. The way of the participants

![Flow diagram of the participants. A flow diagram with invented numbers. 900 on the list, 300 chosen and invited. 24 did not take part: 15 had no time, 6 did not want to, 3 had a child who needed care. 276 took part, 92 percent, and all are in the main result. 262 are in the tables with schooling, because it is unknown for 14.](../../../img/gp06-flow.svg)

The reader wants to know who is missing. If those who said no are different, the result can be too good or too bad.

> *"Of 300 invited caregivers, 276 (92%) took part. Fifteen had no time, six did not want to take part, and three had a child who needed care at once."*

## 3. Table 1

**Table 1. Caregivers of children under five at Riverside health centre (n = 276)**

| | Number | % |
|---|---|---|
| Women | 251 | 90.9 |
| Median age in years (range) | 28 (18 to 52) | |
| Less than 5 years of school (n = 262) | 141 | 53.8 |
| Has seen a demonstration of ORS | 162 | 58.7 |

*Invented data. Years of school are missing for 14 people.*

**Rules for table 1**

- The title says who, where and how many. A person who sees only the table understands it.
- Give the **number and the percentage**. Always say of how many.
- One decimal is enough. With fewer than about 30 people, no decimal at all.
- Age: the **median and the range** if a few are much older; otherwise mean and SD.
- Say what is missing.
- No lines from top to bottom, and no colours without a meaning.

*Check it by hand:* 251 ÷ 276 = 0.909, so 90.9%.

## 4. The first objective

> *Objective 1: To measure the share of caregivers who prepare ORS correctly.*

151 ÷ 276 = **54.7%**. The interval, as in STA201, chapter 10:

- SE = √(0.547 × 0.453 ÷ 276) = 0.030
- 1.96 × 0.030 = 0.059
- 95% CI: **48.8 to 60.6%**

**In words:** about half. In all caregivers of the health centre it is probably between 49 and 61 of 100.

> *Objective 2: To find out which steps are often wrong.*

![The six steps of preparing ORS. A bar chart with invented data of 276 caregivers. Washes hands with soap 84 percent, clean water 88, measures one litre 64, whole packet 95, stirs until dissolved 92, use within 24 hours 80. Measuring one litre is the weakest step.](../../../img/gp06-steps.svg)

A chart with bars is quicker to read than a table with 12 numbers. Put the bars **in order**, or keep the order of the steps, and say which. The weakest step is measuring one litre: only 178 of 276 (64%) do it right.

## 5. When you have words

If you made interviews: read everything twice, give codes with two people, and make a table with codes, quotations and first themes (RES301, chapter 9). Describe your participants in one small table without details that show who they are: not "P4, midwife, 58, the only man in the clinic".

## This week

> **Do now:** Draw the flow with your numbers. Make table 1. Calculate your main result **twice**: with the program, and by hand or by another person. Show all three to your supervisor.

## Common errors

- Starting with the tests.
- "60% of the men": there were five men.
- Percentages that are not of the same total, without saying so.
- Copying the whole output of the program into the report.

## Class activity (20 minutes)

Find six errors in this table, and draw it again.

**Table. Results**

| | |
|---|---|
| men | 12.345% |
| women | 87.7% |
| mean age | 31 |
| age | 18 to 90, one is 311 |
| married | 45 |
| school | yes |

*Possible answers:* The title does not say who, where or how many. Different numbers of decimals. Percentages without numbers. Mean without SD, and a value of 311 that was not cleaned. "45" is it a number or a percentage? "School: yes" has no meaning. Also: nobody says how many answers are missing.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Flow diagram | A picture of how many were invited, took part and were analysed | |
| Table 1 | The table that describes the sample | |
| Median | The middle value when all are put in order | |
| Range | Smallest to largest value | |
| Output | What a program writes after a calculation | |

## Self-test

1. What comes before all tests?
2. 45 of 150 nurses work at night. Write it with number and percentage.
3. Ages: 19, 21, 22, 23, 70. Which describes the group better, mean or median?
4. Why do we show who said no?
5. Why calculate the main result twice?

### Answers

1. The description of who took part.
2. 45 of 150 (30%).
3. The median (22). The mean is 31 because of one person.
4. They may be different from the others, and then the result can be wrong.
5. Errors of typing and wrong columns are common. Two ways find them.

## Reading

- STA201, chapters 2, 3 and 10
- jamovi, a free program, jamovi.org
