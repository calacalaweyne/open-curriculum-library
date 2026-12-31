# Chapter 5. Data entry

**Suggested time:** 1 hour of class and 4 hours of project work, with a meeting with your supervisor

> **You have learned a part of this already.** The codebook, double entry and the search for errors are in RES301, chapter 9. This week you do it with your own sheets. Bring that chapter.

## Outcomes

By the end of this chapter you will be able to:

1. finish the codebook and prepare a file that prevents errors;
2. enter all sheets twice and compare the two files;
3. clean the data with a log;
4. freeze the clean file.

## Opening case

Samuel enters 276 sheets alone in one night, with music. In the morning he is proud. Hawa takes ten sheets and compares. In three of them something is different. "Only three small errors," says Samuel. Hawa calculates: "Three of ten sheets. How many are there in 276?"

**Discuss:** What is Hawa's answer? What would you do with the file now?

## 1. A file that helps you

Write the codebook before the first sheet. Then make the file stricter than your tired hand:

| Help | In a spreadsheet | Example |
|---|---|---|
| **Limits** | Data validation: whole number from 18 to 80 | 311 is refused |
| **Choice** | Data validation: list 0, 1, 9 | "Yes" and "Y" are impossible |
| **First line stays** | Freeze the top row | You always see the column |
| **Comment** | One column at the end | "Two boxes marked" |

Enter **codes**, not words. Do not calculate anything by hand. Enter in blocks of 25 sheets, then stand up. Mark each sheet that is done with a small tick in the corner.

## 2. Enter twice

![Double entry. The 276 sheets are entered twice: file A by Samuel and file B by Hawa. The files are compared, and 53 cells differ, which is 1.2 percent of 4,416. The paper decides, the change is written in the log, and then the file is frozen.](../../../img/gp05-enter.svg)

Two people enter the same sheets in two files and do not look at each other's file. Then a third sheet compares:

`=IF(A!C2=B!C2,0,1)`

Every 1 is a difference. Take the **paper** and see who is right.

*In the group:* 276 sheets with 16 columns are 4,416 cells. In 53 cells the two files were different. 53 ÷ 4,416 = **1.2%**. After the look at the paper, all 53 were repaired.

**If time is short,** enter at least every tenth sheet twice. If more than about 1 of 100 cells is wrong, enter everything twice.

*Answer to the case:* 3 of 10 sheets is 30%, so perhaps 80 of 276 sheets have an error. The second entry is not a luxury.

**Interviews:** write down the recording word by word, with P for the participant and I for you. One hour of talk needs four to six hours of writing. Leave out names and places. Listen again and compare. A program that writes speech needs the same protection as the recording: do not send it to a public service.

## 3. Clean

Work in this order, on a **copy**:

1. **Count.** Are there 276 lines? Is every number there once?
2. **Each column alone.** Smallest, largest, number of each code, number of empty cells.
3. **Two columns together.** Does the age of the child fit the age of the mother?
4. **Paper, decision, log.**

| Date | id | Column | Old | New | Reason | Who |
|---|---|---|---|---|---|---|
| 4 April | 101 | age | 311 | 31 | Paper says 31 | SK |
| 4 April | 164 | school | 45 | missing | Paper also says 45; not possible | HA |
| 5 April | 45, second time | id | 45 | 54 | Consent form 54 had no sheet | SK |

**Not possible** is repaired or becomes missing. **Rare** stays. The mother of 52 stays in.

**Do not look at the result while you clean.** Whoever knows that "one error more" would make the difference significant does not see well.

## 4. Freeze

When everything is clean:

1. Save the file as **clean, read only,** with the date.
2. Write one line in the record: "Clean file, 276 lines, 16 columns, date, two signatures."
3. Analyse only in a **copy**.
4. If you find an error later, repair it in the clean file, write it in the log, and calculate **everything** again.

*The group found:* years of school are missing for **14** people. They stay in the study. They are only left out where school is needed.

## This week

> **Do now:** Finish the codebook. Enter twice. Clean with the log. Freeze the file and let your supervisor sign. Copy it to a second safe place.

## Common errors

- Sorting only one column. Then all lines are mixed. *Always mark the whole table.*
- 999 stays in the mean.
- The codebook lives only in Samuel's head.
- Repairing without the log.

## Class activity (20 minutes)

Pairs. Each pair has ten small sheets with five answers. **1.** One person dictates, the other enters. Change, and enter a second time. **2.** Compare the two files. Calculate the share of different cells. **3.** Write one line of the log for each difference. **4.** How long did it take? Calculate the time for your own study.

*Possible answers:* Ten sheets with five answers are 50 cells. One difference is 2%. If ten sheets take 5 minutes, 276 take 138 minutes, and with 16 answers about three times as long. Twice: about 15 hours for the group.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Data validation | Limits in a file that refuse impossible values | |
| Error rate | The share of cells that are wrong | |
| Log | A list of all changes with reason and name | |
| Clean file | The checked file that is no longer changed | |
| Transcript | A recording written down word by word | |

## Self-test

1. 200 sheets with 10 columns. In 30 cells the two files differ. What is the share?
2. The two files say 24 and 42. What do you do?
3. What does "freeze the file" mean?
4. Someone is 97 years old in your data. Do you delete the value?
5. Why do you not look at the result during cleaning?

### Answers

1. 30 ÷ 2,000 = 1.5%.
2. Look at the paper, and write it in the log.
3. Save it as read only, with date and signature, and analyse only a copy.
4. No. Look at the paper. If it is right there and possible, it stays.
5. It could change what you decide about doubtful values.

## Reading

- RES301, chapter 9; ICT100, chapters on spreadsheets
