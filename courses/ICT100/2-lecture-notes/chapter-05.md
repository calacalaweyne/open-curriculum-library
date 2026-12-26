# Chapter 5. Spreadsheets I: cells and formulas

**Suggested time:** 2 hours of theory and 2 hours of laboratory

## Outcomes

By the end of this chapter you will be able to:

1. name the parts of a spreadsheet and enter data correctly;
2. write formulas with cell addresses;
3. copy a formula, and decide when an address must stay fixed;
4. use SUM and percentages in a practical table;
5. find and repair common errors.

## Opening case

Kofi sells school things from a small shop. Each evening he adds the sales with a calculator and writes the total in a table. On Tuesday he types a wrong price for the bags. He corrects the price, but he forgets to change the total. At the end of the month 45 units of money are missing. He thinks that his helper took them.

A spreadsheet would have changed the total by itself.

**Discuss:** Who or what made the error? What did the wrong total do to the trust between two people?

## 1. A sheet of cells

A **spreadsheet** is a program for tables that can calculate. LibreOffice Calc, Microsoft Excel and Google Sheets are examples.

![A spreadsheet and its parts. A table with columns A to D and rows 1 to 6. The cell D2 is chosen. It shows 20.00, and the formula bar shows the formula B2 times C2.](../../../img/cs05-sheet.svg)

- **Columns** go down and have letters: A, B, C.
- **Rows** go across and have numbers: 1, 2, 3.
- A **cell** is the place where they meet. Its **address** is the letter and the number: `B3`.
- A **range** is a block of cells: `B2:B5` means B2, B3, B4 and B5.
- The **formula bar** at the top shows what is really in the cell. The cell shows the result.
- One file, the **workbook**, can have several **sheets**.

### Three kinds of content

| Content | Example | Where it stands by itself |
|---|---|---|
| Text | Pens | On the left |
| Number or date | 40, 2026-12-05 | On the right |
| Formula | `=B2*C2` | The cell shows the result |

**If a number stands on the left, the program thinks that it is text.** Then it does not count it. Often a space or a unit was typed with it. Type `40`, and never `40 pens`. Put the unit in the header.

A telephone number is text, because you never add telephone numbers. Format the column as Text first. If not, the zero at the start disappears.

### Comma or point?

In some countries the decimal sign is a point (1.5), and in others it is a comma (1,5). The computer follows its region setting. This also changes the sign between the parts of a function: `=ROUND(A1,2)` in one region is `=ROUND(A1;2)` in another. This book uses the point for decimals and the comma between parts. If you see an error at once, try the semicolon.

## 2. Formulas

**A formula always begins with =**.

| Sign | Work | Example |
|---|---|---|
| `+` | Add | `=B2+B3` |
| `-` | Subtract | `=B2-B3` |
| `*` | Multiply | `=B2*C2` |
| `/` | Divide | `=D2/B2` |
| `^` | Power | `=B2^2` |

The computer first does brackets, then powers, then multiplying and dividing, then adding and subtracting. So `=2+3*4` gives **14**, and `=(2+3)*4` gives **20**.

**Use addresses and not numbers.** Write `=B2*C2` and not `=40*0.5`. When the price in C2 changes, the result changes too. This is the reason for a spreadsheet.

### Kofi's table

| Row | A | B | C | D |
|---|---|---|---|---|
| **1** | Item | Number sold | Price | Sales |
| **2** | Pens | 40 | 0.50 | `=B2*C2` |
| **3** | Notebooks | 25 | 1.20 | `=B3*C3` |
| **4** | Rulers | 10 | 0.80 | `=B4*C4` |
| **5** | Bags | 4 | 15.00 | `=B5*C5` |
| **6** | Total | | | `=SUM(D2:D5)` |

The results in column D are 20, 30, 8 and 60. The total is **118**.

## 3. Copying a formula

You write the formula once, in D2. Then you copy it down with the **fill handle**, the small square at the corner of the cell. The addresses move with it: in row 3 it becomes `=B3*C3`. This is a **relative address**.

![Relative and fixed addresses. Without dollar signs the address G1 becomes G2 and G3 when the formula is copied, and the result is zero. With dollar signs it stays at G1, and all the results are right.](../../../img/cs05-refs.svg)

Sometimes an address must **not** move. Kofi gives a discount of 10%. The rate stands in one cell, G1. In E2 he writes `=D2*G1` and copies it down. In row 3 it becomes `=D3*G2`. G2 is empty, so the discount is zero, and nobody sees an error message.

Put a dollar sign before the letter and the number: `=D2*$G$1`. Now it always looks at G1. This is a **fixed (absolute) address**. The key **F4** adds the signs in most programs.

| Written in row 2 | After copying to row 3 | Use |
|---|---|---|
| `=D2*G1` | `=D3*G2` | Both move |
| `=D2*$G$1` | `=D3*$G$1` | The rate stays |

**Rule:** if all the rows use the same cell, fix it.

## 4. SUM and percentages

`=SUM(D2:D5)` adds a whole range. It is better than `=D2+D3+D4+D5`. If you insert a row in the middle, SUM includes it.

### Percentages

A percentage is a number divided by 100. If you give a cell the format %, the program shows 0.1 as 10%. Type `10%` in the cell, and then multiply by the cell. Do **not** divide by 100 again.

| Question | Formula | Result |
|---|---|---|
| What is 10% of the bag sales? | `=D5*10%` | 6 |
| Which part of all sales are notebooks? | `=D3/D6`, format % | 25.4% |
| Sales after a discount of 10% | `=D6*(1-$G$1)` | 106.20 |
| Sales went from 118 to 141.60. How much is the rise? | `=(141.6-118)/118`, format % | 20% |

For the last one remember: **new minus old, divided by old.**

### Format is not value

The format changes only what you see. A cell with 2.456 and two decimals shows 2.46, but it calculates with 2.456. So a column of rounded numbers can seem to add up wrongly. When money must be exact, round the value itself: `=ROUND(D2,2)`.

## 5. When something goes wrong

| You see | Meaning | What to do |
|---|---|---|
| `#####` | The column is too narrow | Make it wider |
| `#DIV/0!` | You divide by zero or by an empty cell | Check the cell below the line of the fraction |
| `#NAME?` | The program does not know the name | Check the spelling of the function |
| `#VALUE!` | There is text where a number is needed | Look for a space, a unit or a word |
| `#REF!` | A cell of the formula was deleted | Undo, or write it again |
| The formula itself | There is no =, or the cell has the format Text | Set the format to Number, and enter it again |

**The dangerous errors have no message.** The formula gives a number, but the wrong one. So check every table:

1. **Estimate first.** 40 pens at half a unit must give about 20.
2. Check one row with a calculator.
3. Change one number. Does the total change?
4. Look at the last row. Is it inside the range of the SUM?
5. Add in two ways. The total of the rows must be equal to the total of the columns.

## 6. A table that other people can use

- One header row, one kind of thing in each column, and one record in each row.
- No empty rows inside the data.
- Do not join cells inside the data. Sorting will fail.
- Put rates and other numbers that you may change in their own cells, with a name beside them.
- **Freeze** the header row, so that it stays when you scroll (View, then Freeze).
- Protect cells with formulas if many people type in the sheet.

## Laboratory (2 hours)

| Activity | Time |
|---|---|
| Walk through the sheet: addresses, ranges and the formula bar | 15 min |
| Skill 5.1: build a sales table with formulas | 60 min |
| Repair workshop: find six errors in the practice file | 30 min |
| Own table: plan a personal budget on paper, and begin | 15 min |

### Skill 5.1: Build a sales table with formulas

1. Open a new workbook. Save it as Sales_yourname_v01.
2. Type the header row and the four items from section 2, with numbers and prices only.
3. In D2 write `=B2*C2`. Copy it down to D5 with the fill handle.
4. In D6 write `=SUM(D2:D5)`. **Critical:** the result must be 118.
5. In F1 write "Discount". In G1 write `10%`.
6. In E1 write "Discount amount". In E2 write `=D2*$G$1`. Copy it down. Add the total in E6. It must be 11.80.
7. In H1 write "To pay". In H2 write `=D2-E2`. Copy it down, and add the total. It must be 106.20.
8. Change the discount to 5%. The total to pay must become 112.10. Change it back.
9. Give the money columns two decimals. Make the header bold, and freeze it.
10. Insert a new row between Rulers and Bags: Erasers, 30, 0.20. Copy the formulas into it. The total of the sales must become 124.
11. Check one row with a calculator. Save.

### Repair workshop

Open the practice file **Broken sales**. It has six errors: a number typed as text, a range that is too short, an address that should be fixed, a formula without =, a division by an empty cell, and a price that is typed inside a formula. For each error write the cell, the reason and the repair.

## Common errors

- Typing the result and not the formula.
- Typing units in the cell with the number.
- Forgetting the dollar signs when all rows use one rate.
- Dividing by 100 when the cell already has the format %.
- Trusting a number only because the computer wrote it.

## Class activity (15 minutes)

Look at Kofi's table.

1. What does `=B3*C3` give? What does `=SUM(B2:B5)` give?
2. Which formula gives the average price of one thing that was sold? The sales are in D6, and the number of things is in B6.
3. C2 has `=B2*$F$1`. You copy it to C5. What is written there?
4. A total should be about 500. The sheet shows 50,300. Give one possible reason.
5. The price of bags rises from 15 to 18. How many percent is this?

*Answers:* **1.** 30, and 79. **2.** `=D6/B6`, which is 118 ÷ 79 = 1.49. **3.** `=B5*$F$1`. **4.** For example, a price was typed without the decimal point, or a wrong range was used. **5.** (18 − 15) ÷ 15 = 0.2 = 20%.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Spreadsheet | Program for tables that can calculate | |
| Cell | One place in the table | |
| Address | Letter and number of a cell | |
| Range | A block of cells | |
| Formula | Calculation that begins with = | |
| Function | Ready-made calculation with a name, such as SUM | |
| Fill handle | Small square for copying a cell | |
| Relative address | Moves when the formula is copied | |
| Absolute address | Stays the same, with $ signs | |
| Freeze | Keep the header in view | |

## Self-test

1. What is the first sign of every formula?
2. What does the range C2:C6 contain, and how many cells is it?
3. What does `=10-2*3` give?
4. When do you use $ in an address?
5. A cell shows #VALUE!. What do you look for?

### Answers

1. The sign =.
2. The cells C2, C3, C4, C5 and C6. Five cells.
3. 4, because multiplying comes first.
4. When the address must not move while the formula is copied, for example one rate for all rows.
5. Text, a space or a unit in a cell where a number is needed.

## Reading

- LibreOffice, *Calc Guide*, chapters on entering data and using formulas, free at documentation.libreoffice.org
- GCFGlobal, *Excel* and *Google Sheets* lessons, free at edu.gcfglobal.org
