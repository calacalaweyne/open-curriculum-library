# Chapter 6. Spreadsheets II: functions, sorting and filtering

**Suggested time:** 2 hours of theory and 2 hours of laboratory

## Outcomes

By the end of this chapter you will be able to:

1. use AVERAGE, MIN, MAX, COUNT, COUNTA and ROUND;
2. let the computer decide with IF;
3. count and add with a condition, using COUNTIF and SUMIF;
4. sort and filter a list without mixing up the records;
5. find a value in another table with VLOOKUP, and check the input with a list.

## Opening case

Ms Rahman teaches ten students. She wants to know the average, who has passed, and which group needs help. She sorts the list by the total, from high to low. But she marks only the column of the totals. Now the best mark stands beside the name of the weakest student. She sends the list to the office.

The next day two students cry in the corridor, and one is happy without reason.

**Discuss:** What went wrong in the sorting? How could she have seen it before she sent the list?

## 1. The list that we use

Type this list, or open the practice file **Class marks**. The columns are: A name, B group, C midterm (20), D assignments (40), E final (40) and F total (100).

| Row | Name | Group | Midterm | Assignments | Final | Total |
|---|---|---|---|---|---|---|
| 2 | Amina | A | 15 | 32 | 30 | 77 |
| 3 | Ben | B | 9 | 20 | 18 | 47 |
| 4 | Carla | A | 12 | 28 | 25 | 65 |
| 5 | David | B | 17 | 36 | 34 | 87 |
| 6 | Elif | A | 8 | 22 | 15 | 45 |
| 7 | Farid | B | 14 | 30 | 28 | 72 |
| 8 | Grace | A | 19 | 38 | 37 | 94 |
| 9 | Hugo | B | 11 | 25 | 22 | 58 |
| 10 | Ines | A | 13 | 27 | 26 | 66 |
| 11 | Jamal | B | 10 | 24 | 19 | 53 |

The total in F2 is `=SUM(C2:E2)`, copied down.

## 2. Functions for many numbers

A **function** has a name, and brackets with the data inside.

| Function | It gives | With F2:F11 |
|---|---|---|
| `=AVERAGE(F2:F11)` | The mean | 66.4 |
| `=MAX(F2:F11)` | The largest | 94 |
| `=MIN(F2:F11)` | The smallest | 45 |
| `=MEDIAN(F2:F11)` | The value in the middle | 65.5 |
| `=COUNT(F2:F11)` | How many numbers | 10 |
| `=COUNTA(A2:A11)` | How many cells that are not empty | 10 |
| `=ROUND(66.44,1)` | Rounded to one decimal | 66.4 |

**An empty cell is not zero.** AVERAGE leaves out empty cells. If a student was ill, leave the cell empty or write "ill". If you type 0, the average falls. Decide what is right, and write it down.

`COUNT` counts only numbers. If COUNT gives 9 and COUNTA gives 10 in the same column, one of the numbers is text. This is a quick test for bad data.

## 3. IF: the computer decides

`=IF(question, answer if yes, answer if no)`

![How IF decides. The value of F2 goes to the question: is it at least 50? If yes, the answer is Pass. If no, the answer is Repeat.](../../../img/cs06-if.svg)

In G2 write `=IF(F2>=50,"Pass","Repeat")` and copy it down.

| Sign | Meaning |
|---|---|
| `=` | Equal to |
| `<>` | Not equal to |
| `>` | More than |
| `<` | Less than |
| `>=` | At least |
| `<=` | At most |

Text in a formula stands in quotation marks. Numbers do not. `"50"` in quotation marks is text, and then the question fails.

**The edge is the place of most mistakes.** Does a student with exactly 50 pass? With `>=` yes. With `>` no. Always test the number at the edge, the number below it and the number above it.

### Two conditions

Suppose that a student also needs at least 15 of 40 in the final: `=IF(AND(F2>=50,E2>=15),"Pass","Repeat")`. **AND** needs both. **OR** needs only one.

### More than two answers

`=IF(F2>=85,"Excellent",IF(F2>=50,"Pass","Repeat"))`. The computer reads from left to right and stops at the first yes. Begin with the highest limit. If you begin with `>=50`, a student with 94 gets only "Pass".

## 4. Counting and adding with a condition

| Question | Formula | Result |
|---|---|---|
| How many students passed? | `=COUNTIF(F2:F11,">=50")` | 8 |
| How many are in group A? | `=COUNTIF(B2:B11,"A")` | 5 |
| Total marks of group A | `=SUMIF(B2:B11,"A",F2:F11)` | 347 |
| Average of group A | `=AVERAGEIF(B2:B11,"A",F2:F11)` | 69.4 |
| Average of group B | `=AVERAGEIF(B2:B11,"B",F2:F11)` | 63.4 |

In SUMIF, the first range is **where to look**, then **what to look for**, then **what to add**.

*Check:* the marks of group B are 317. 347 + 317 = 664. And `=SUM(F2:F11)` is also 664. The two ways agree.

**"A", "a " and "Group A" are not the same.** A space at the end is invisible, but the computer sees it.

## 5. Sort and filter

![Sort whole records. The first list has Grace with 94. When only the column of totals is sorted, Ben gets 94. When the whole list is sorted, Grace still has 94.](../../../img/cs06-sort.svg)

### Sort

**Sorting** changes the order of the rows. Ms Rahman sorted one column alone. This broke the records.

1. Click in **one cell** of the list. Do not mark one column.
2. Choose Data, then Sort.
3. Check that the whole list is marked, and that the header is not part of the data.
4. Choose the column and the direction.
5. **Compare one record with the paper list.**

If the program asks "Expand the selection?", say **yes**.

Before a large sort, add a column with the numbers 1, 2, 3. Then you can always return to the first order.

### Filter

A **filter** hides the rows that you do not need. It deletes nothing.

1. Click in the list. Choose Data, then AutoFilter (in Excel: Filter).
2. Open the arrow in the header and choose, for example, group B.
3. The row numbers show a jump. This is the sign that some rows are hidden.
4. Take the filter away when you have finished.

**SUM also adds the hidden rows.** For the visible rows only, use `=SUBTOTAL(109,F2:F11)`. With the filter on group B it gives 317.

## 6. Finding a value in another table

A shop has a price list in the sheet Prices: codes in column A, names in B and prices in C. In the sales sheet you type only the code. The computer finds the price:

`=VLOOKUP(A2,Prices.$A$2:$C$50,3,0)`

In Excel and Google Sheets, write `Prices!$A$2:$C$50`, with an exclamation mark.

| Part | Meaning |
|---|---|
| `A2` | What to look for |
| `Prices.$A$2:$C$50` | Where to look. The code must be in the first column |
| `3` | Take the value from the third column |
| `0` | Only an exact match |

**Do not forget the last part.** Without it, the program may take a price that is only near, without any message. If the code does not exist, you see `#N/A`. That is good, because now you know it.

New versions also have XLOOKUP, which is easier. Old versions do not know it.

### Stop bad data at the door

**Data validity** (Excel: Data Validation) controls what people may type.

- A list to choose from: only A or B in the column for the group.
- A limit: only whole numbers from 0 to 20 in the midterm column.

Choose Data, then Validity. Write a friendly error message: "Please type a whole number from 0 to 20."

**Conditional formatting** gives a colour by rule, for example red text for totals below 50. Do not use colour alone. People with colour blindness, and a black and white printer, need a word too.

## Laboratory (2 hours)

| Activity | Time |
|---|---|
| Skill 6.1: calculate and decide with the class list | 55 min |
| Skill 6.2: sort and filter safely | 25 min |
| A price list with VLOOKUP, and a list to choose from | 30 min |
| Compare results with a partner, and explain each difference | 10 min |

### Skill 6.1: Calculate and decide with the class list

1. Open **Class marks** and save a copy with your name.
2. In F2 write `=SUM(C2:E2)` and copy it down. Compare with section 1.
3. Under the list, leave one row empty. Then calculate the average, the largest, the smallest and the number of students. **Critical:** the average must be 66.4.
4. In G1 write "Result". In G2 write the IF formula from section 3 and copy it down. You must see "Repeat" two times.
5. Change the final of Ben from 18 to 21. His total is now 50. What is his result? Change it back.
6. Count with COUNTIF how many passed. It must be 8.
7. Calculate the average of each group. It must be 69.4 and 63.4.
8. In H2 write the formula with three answers. How many are "Excellent"? It must be 2.
9. Add a rule: totals below 50 are shown in bold and red.
10. Put a limit on the midterm column: whole numbers from 0 to 20. Try to type 25.

### Skill 6.2: Sort and filter safely

1. Save a new version first.
2. Insert a column with the numbers 1 to 10 at the left.
3. Click in one cell of the list. Sort by the total, from high to low. **Critical:** Grace must have 94, and Elif must have 45.
4. Sort by group, and inside the group by name.
5. Go back to the first order with the column of numbers.
6. Filter group B. Read the row numbers. Calculate the visible total with SUBTOTAL.
7. Take the filter away. Count the rows: there must be ten.

## Common errors

- Sorting one column alone.
- Forgetting the quotation marks around text in IF.
- Starting a chain of IF with the lowest limit.
- Typing 0 for a missing value.
- Leaving a filter on, and thinking that rows were deleted.

## Class activity (15 minutes)

Use the class list.

1. What does `=IF(C3>=10,"yes","no")` give?
2. Write the formula that counts the students with a final of less than 20. What is the result?
3. A teacher writes `=IF(F8>=50,"Pass",IF(F8>=85,"Excellent","Repeat"))`. Grace has 94. What does she get, and why?
4. COUNT(D2:D11) gives 9, but you see ten marks. What is wrong?
5. Mr Silva sends a list with names and salaries. You must sort it. Which two things do you do before and after?

*Answers:* **1.** "no", because Ben has 9. **2.** `=COUNTIF(E2:E11,"<20")`. The result is 3: Ben 18, Elif 15 and Jamal 19. **3.** "Pass". The first question is already true, and the computer stops there. Begin with 85. **4.** One of the marks is stored as text. Look for a number on the left side, or a space. **5.** Before: save a copy, and click in one cell so that the whole list is sorted. After: compare one or two records with the first list. Keep the file private, because salaries are personal.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Mean, average | Sum divided by the number of values | |
| Median | Value in the middle of a sorted list | |
| Condition | A question with the answer yes or no | |
| Record | One row with all the data of one person or thing | |
| Sort | Change the order of the records | |
| Filter | Show only some records | |
| Look up | Find a value in another table | |
| Data validity | Rule for what may be typed | |
| Conditional formatting | Format that follows a rule | |

## Self-test

1. What is the difference between COUNT and COUNTA?
2. Write a formula that shows "Order" if the number in B2 is less than 10, and "OK" if it is not.
3. What do you check before and after sorting?
4. Does a filter delete rows?
5. What does the last part, 0, mean in VLOOKUP?

### Answers

1. COUNT counts the cells with numbers. COUNTA counts all the cells that are not empty.
2. `=IF(B2<10,"Order","OK")`
3. Before: that a copy is saved and that the whole list is included. After: that one record still belongs together.
4. No. It only hides them.
5. Only an exact match is accepted.

## Reading

- LibreOffice, *Calc Guide*, chapters on formulas, functions and data analysis, free at documentation.libreoffice.org
- GCFGlobal, *Excel* and *Google Sheets* lessons, free at edu.gcfglobal.org
- OpenStax, *Introductory Statistics 2e*, chapter 2, on the mean and the median, free at openstax.org
