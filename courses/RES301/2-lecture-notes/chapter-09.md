# Chapter 9. Data management and analysis

**Suggested time:** 3 hours, in two classes

> **You have learned a part of this already.** Tables, confidence intervals and tests are in STA201, chapters 2, 10, 12 and 13. This chapter shows the way from a pile of paper to an answer.

## Outcomes

By the end of this chapter you will be able to:

1. plan the way of the data from paper to report, and keep them safe;
2. write a codebook, enter data twice and clean them;
3. deal honestly with missing and strange values;
4. write an analysis plan before you see the data;
5. present the main result in one table and three sentences;
6. analyse interviews in six phases, from words to themes.

## Opening case

Hawa opens the file with 276 lines. In the column "age" she reads 24, "twenty", 31, 311, and an empty cell. In the column "correct" there are "yes", "Yes", "Y", "1" and "ok". Samuel says, "Delete everybody with an error." Lina says, "Now let us try all tests until something is significant."

**Discuss:** What would you do with 311? What is wrong with Samuel's idea? With Lina's?

## 1. The way of the data

![Six steps from paper to answer. Six steps: collect with a number and no name, check before the person leaves, store locked with a copy, enter with the codebook, clean and keep a log, analyse by the plan on a copy. Check and store happen on the same day. Never work in the original file.](../../../img/rm09-flow.svg)

| Step | Do | On the same day? |
|---|---|---|
| **Collect** | Number on each sheet, no name | |
| **Check** | Look for empty boxes before the person leaves | **Yes** |
| **Store** | Locked place; copy; list of names apart | **Yes** |
| **Enter** | With the codebook | Within a week |
| **Clean** | Compare with the paper | |
| **Analyse** | By the plan, on a **copy** of the file | |
| **Keep or destroy** | As you promised | |

**Never work in the original file.** Save it as "raw data", read only. Give each new version a date: `ors_clean_2027-04-12.xlsx`.

## 2. The codebook

A **codebook** says what each column means. Write it **before** the first sheet.

| Name | Question | Kind | Codes | Missing |
|---|---|---|---|---|
| id | Number of the sheet | Number | 1 to 300 | – |
| age | Age in years | Number | 18 to 80 | 999 |
| school | Years of school | Number | 0 to 20 | 999 |
| demo | Has seen a demonstration | Category | 0 no, 1 yes | 9 |
| s1 to s6 | Steps of the checklist | Category | 0 no, 1 yes | 9 |
| correct | All six steps | Calculated | 0 no, 1 yes | 9 |

**Rules for the sheet:** one line for each person; one column for each variable; one kind of thing in a column; no colours that mean something; no empty lines; no totals under the data.

**Never enter the calculated column by hand.** In a spreadsheet: `=IF(SUM(F2:K2)=6,1,0)`.

*Be careful:* the program does not know that 999 means "missing". If you forget it, the mean age is 40 years too high. Take these values out before you calculate.

## 3. Enter twice, then clean

**Double entry:** two people enter the same sheets in two files. A formula shows where they differ. Look at the **paper**, and not at your feeling. If time is short, enter at least 10% twice and report the share of errors.

![Finding errors in a file. A small table with five lines. Marked are an impossible age of 311, the number 45 twice, a contradiction of no children but a child aged 2, and an empty cell. A mother of 52 is rare but stays in. Look at the paper, do not guess, write it down.](../../../img/rm09-clean.svg)

| Look for | How | Example |
|---|---|---|
| **Impossible** | Smallest and largest value | Age 311 |
| **Contradiction** | Two columns that do not fit | Has no child, but "child is 2 years old" |
| **Double** | The same number twice | id 45 twice |
| **Empty** | Count for each column | 14 without years of school |

**311:** look at the paper. If it says 31, repair it and write it down. If the paper also says 311, it becomes "missing". **Do not guess.**

**A strange value that is possible stays in.** A mother of 52 is rare and not an error. Report the median, or show the result with and without her.

**Missing data.** Say how many are missing, for which question, and why, if you know. Do not fill in what you think. If many skipped one question, this is a finding about the question.

**The log of changes:** date, id, column, old value, new value, reason, initials.

## 4. The analysis plan

**Write the plan before you see the data.** Otherwise you will find what you want. The plan is a table: each objective has its line.

![A dummy table. An empty table with the title correct preparation with and without demonstration. Columns: correct, not, total, percent correct. Lines: has seen it, has not, all. Name one main outcome before. With 20 tests by luck, about one is significant.](../../../img/rm09-plan.svg)

| Objective | Variables | What we show | Test |
|---|---|---|---|
| Who took part? | age, school, demo | Median and range; number and % | – |
| 1. Share of correct preparation | correct | % with 95% CI | – |
| 2. Which steps are wrong? | s1 to s6 | Bar chart | – |
| 3. Difference with and without demonstration | correct by demo | Two %, difference with CI | Chi-square |
| Confounder | correct by demo, for school under 5 and 5 or more years | Two tables | – |

**Which test?** The table in STA201, chapter 12, section 1, helps you to choose.

**Fishing.** If you try 20 tests although nothing is there, about one will show p < 0.05 by luck. So: **one main outcome**, named before. Everything else is called "additional" in the report.

**Dummy tables.** Draw your result tables **now**, with empty cells. If you cannot draw the table, you do not know yet what you want to find out.

## 5. From table to sentence

*Invented data of the ORS study.* 300 were chosen, 276 took part (92%).

| | Correct | Not correct | Total | % correct |
|---|---|---|---|---|
| **Has seen a demonstration** | 105 | 57 | 162 | 64.8% |
| **Has not** | 46 | 68 | 114 | 40.4% |
| **Total** | 151 | 125 | 276 | 54.7% |

- Total: 54.7%, 95% CI **48.8 to 60.6%**.
- Difference: 64.8 − 40.4 = **24.4 points**, 95% CI **12.8 to 36.1**.
- Chi-square 16.2, p < 0.001.

![The main result as a chart. A bar chart with invented data. Of caregivers who have seen a demonstration, 64.8 percent, 105 of 162, prepared ORS correctly. Of those who have not, 40.4 percent, 46 of 114. The difference is 24.4 points with a 95 percent confidence interval from 12.8 to 36.1.](../../../img/rm09-result.svg)

**Three sentences**

> *"Of 276 caregivers, 151 (54.7%; 95% CI 48.8 to 60.6) prepared ORS correctly. Correct preparation was more common among those who had seen a demonstration (64.8%) than among those who had not (40.4%), a difference of 24.4 percentage points (95% CI 12.8 to 36.1; p < 0.001). Because this is a cross-sectional study, we cannot say that the demonstration is the cause."*

**And in simple words for the health centre:** *"About half prepare it correctly. After a demonstration it is about 6 of 10, without one it is 4 of 10. Even after a demonstration, 4 of 10 still make an error."* The last sentence is perhaps the most useful one.

**Results and discussion are two rooms.** In the results stands what you found. What it means comes later.

## 6. Analysing words

The open question was: *"What is hard about it?"* You read, mark and order. Braun and Clarke (2006) describe **thematic analysis** in six phases:

![From quotation to code to theme. Four quotations lead to four codes and two themes. No bottle shows one litre, code cannot measure, and water comes only on Tuesday, code no clean water, lead to the theme I do not have the things that I need. She showed it so fast, code could not see, and I nodded because the others nodded, code ashamed to ask, lead to the theme I was shown, but I did not learn.](../../../img/rm09-themes.svg)

| Phase | What you do |
|---|---|
| **1. Get to know the data** | Read everything twice. Write first ideas in the margin |
| **2. Make codes** | Give each important piece a short name |
| **3. Look for themes** | Put codes together that belong together |
| **4. Check the themes** | Does it fit the pieces? Does it fit the whole? |
| **5. Name them** | One sentence: what is this theme about? |
| **6. Write** | Tell the story with quotations |

**From words to a theme**

| Quotation | Code | Theme |
|---|---|---|
| "I have no bottle that shows one litre." (P14) | Cannot measure | **"I do not have the things that I need"** |
| "The water comes only on Tuesday." (P31) | No clean water | |
| "She showed it so fast, and I was at the back." (P52) | Could not see | **"I was shown, but I did not learn"** |
| "I nodded, because the others nodded." (P8) | Ashamed to ask | |

**A theme is not a topic.** "Water" is a topic. "I do not have the things that I need" is a theme: it says something.

**Good work with words**

- Two people code the first three texts separately, compare and talk about it.
- Look for the voice that does not fit.
- Choose quotations that show, not only those that sound nice. Give a number, never a name. Remove details that show who it is.
- Paper, scissors and coloured pens are enough. Programs help with the order, and they do not think.

**Do not put interviews into a public AI tool.** They contain the lives of people who trusted you.

**Both together:** the numbers say that 4 of 10 make errors after a demonstration. The words say why: they stood at the back and were ashamed to ask. *Now the health centre knows what to do.*

## Your proposal, step 9

> **Do now:** Write the codebook for your tool, the analysis plan with one line for each objective, and one empty table for your main result.

## Common errors

- First collecting, then asking the statistician.
- Names in the data file.
- Deleting people who do not fit.
- "p = 0.000" (write p < 0.001).
- Percentages of 8 people with two decimals.
- Themes that are only the questions of the guide.

## Class activity (25 minutes)

**Part 1. Clean.** Find the errors in this file and say what you do with each one.

| id | age | school | demo | s1 | s2 | s3 | s4 | s5 | s6 | correct |
|---|---|---|---|---|---|---|---|---|---|---|
| 101 | 27 | 8 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 102 | 3 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 |
| 103 | 45 | 6 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 103 | 33 | 999 | 2 | 1 | 1 | 0 | 1 | 1 | 1 | 0 |

**Part 2. Code.** Give a code to each answer, and find one theme: (a) "My mother-in-law says salt water makes him weaker." (b) "In our family the old women decide about the children." (c) "I made it at night, when nobody saw it."

*Possible answers:* **Part 1.** 102: age 3 is impossible for a caregiver; look at the paper (perhaps 30 or 33). 103 is there twice: which sheet has the wrong number? First 103: step 4 is 0, so "correct" must be 0; the column was entered by hand. Second 103: 999 means missing and is fine, but must not go into the mean; demo 2 does not exist; look at the paper. **Part 2.** Codes: advice against ORS; older women decide; gives it secretly. Theme: "I am not the one who decides". *For the health centre:* invite grandmothers too.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Codebook | A list that explains each column and each code | |
| Raw data | Data as they were collected | |
| Double entry | Two people enter the same data and compare | |
| Data cleaning | Finding and repairing errors, with a record | |
| Missing data | Answers that are not there | |
| Analysis plan | What will be calculated, written before the data | |
| Dummy table | A result table with empty cells | |
| Coding (of words) | Giving a short name to a piece of text | |
| Thematic analysis | Finding and describing themes in texts | |
| Theme | An idea that joins many pieces and says something | |

## Self-test

1. Why do you never work in the original file?
2. In the column "school" 999 stands for missing. What happens if you calculate the mean at once?
3. When do you write the analysis plan?
4. You try 40 tests. About how many can be "significant" by luck alone?
5. Change into a theme: "Transport".
6. Of 50 nurses, 20 have seen a new guideline. Write the result in one sentence with a percentage.

### Answers

1. You can always go back to it, and others can check your work.
2. The mean is much too high.
3. Before you see the data, in the proposal.
4. About 2 (5% of 40).
5. For example: "The road decides when I get help."
6. For example: "Of 50 nurses, 20 (40%) had seen the new guideline."

## Reading

- STA201, chapters 2, 10, 12 and 13; ICT100, chapters on spreadsheets and safe files
- Braun V, Clarke V. Using thematic analysis in psychology. *Qualitative Research in Psychology*, 2006
- Epi Info, free program of the CDC for entry and analysis, cdc.gov/epiinfo
