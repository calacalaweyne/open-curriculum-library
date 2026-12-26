# Chapter 7. Spreadsheets III: charts and honest data

**Suggested time:** 2 hours of theory and 2 hours of laboratory

## Outcomes

By the end of this chapter you will be able to:

1. choose the right chart for a question;
2. make a chart with a title, labels and units;
3. see when a chart or an average misleads;
4. clean a messy list before you calculate;
5. write one clear sentence that says what the data show.

## Opening case

A small library asks the town for money. Two people make a chart from the same numbers: 1,000 visits in 2024, 1,040 in 2025 and 1,060 in 2026. In the first chart the bars have nearly the same height. In the second chart the axis begins at 990, and the last bar is seven times as high as the first. The second person says, "Our library is growing seven times!"

**Discuss:** Both charts use correct numbers. Which one tells the truth? What will happen if the town finds out?

## 1. First the question, then the chart

A **chart** is a picture of numbers. The eye sees a pattern faster than it reads a table. But a chart is not always better. For two numbers, write a sentence. If the reader needs exact values, make a table.

![The question chooses the chart. Four questions and their charts: which is larger, a bar chart; how did it change, a line chart; which share, a pie chart; do they go together, a scatter chart.](../../../img/cs07-charts.svg)

| Your question | Chart | Example |
|---|---|---|
| Which is larger? | **Bar** or column | Visits in five libraries |
| How did it change over time? | **Line** | Visits in each month |
| Which share of the whole? | **Pie**, only with 2 to 5 parts | Kinds of borrowed books |
| Do two measures go together? | **Scatter** | Hours of study and marks |

- In a bar chart, sort the bars by size, if they have no order of their own.
- If the names are long, use horizontal bars.
- A pie must be a whole. The parts together must be 100%.
- **Avoid 3D.** The part in front looks larger than it is.

## 2. Making a chart

| Row | A | B |
|---|---|---|
| **1** | Month | Visits |
| **2** | January | 120 |
| **3** | February | 150 |
| **4** | March | 210 |
| **5** | April | 180 |
| **6** | May | 310 |
| **7** | June | 230 |

1. Mark the data **with** the headers: A1 to B7.
2. Choose Insert, then Chart.
3. Choose the kind. Here it is a line or columns, because the months have an order.
4. Write a **title**. A good title says the message: "Visits were highest in May."
5. Name the axes, with units: "Visits per month".
6. Take away what does not help: a legend with only one item, heavy lines and shadows.
7. Write the source and the date below it.

The total of the six months is 1,200, and the average is 200 visits per month.

If you change a number in the table, the chart changes too. When you copy a chart into a report, check it again before you send the report.

### Charts for everybody

- Dark lines on a light background.
- Do not use red and green alone to show good and bad. Many people cannot tell them apart. Use labels or patterns too.
- Write an alternative text: "Line chart. Visits rise from 120 in January to 310 in May and fall to 230 in June."

## 3. When a chart misleads

![The same numbers, two charts. Visits of 1,000, 1,040 and 1,060. With an axis from zero the bars are nearly equal. With an axis from 990 the last bar is seven times as high as the first.](../../../img/cs07-axis.svg)

In the opening case the visits rose from 1,000 to 1,060. This is (1,060 − 1,000) ÷ 1,000 = **6%**. A bar shows a number with its length. So **the axis of a bar chart begins at zero.** A line chart may begin at another number, but the axis must say so.

| Trick or mistake | Question to ask |
|---|---|
| The axis is cut | Where does it begin? |
| Only some years are shown | What happened before and after? |
| "Cases doubled!" | From what number? From 1 to 2 is also double |
| No number of people is given | 80% of how many? 4 of 5 people? |
| Two lines rise together | Does one cause the other, or is there a third reason? |

**Going together is not the same as causing.** In hot months people buy more ice cream, and more people drown. Ice cream does not cause drowning. The hot weather brings people to both.

## 4. When an average misleads

Five people work in a shop. Their monthly pay is 200, 220, 230, 250 and 1,600.

- Mean: (200 + 220 + 230 + 250 + 1,600) ÷ 5 = 2,500 ÷ 5 = **500**.
- Median: **230**, the value in the middle.

Nobody except the owner earns 500 or more. One very large number pulls the mean. If a list has very high or very low values, give the **median** too. When you hear an average, ask for the smallest and the largest value.

## 5. Clean the data first

Real lists are messy. If you calculate at once, the result is wrong, without any message.

| Problem | How to see it | Repair |
|---|---|---|
| The same thing with different names: "Riverside", "riverside ", "River side" | Filter, and read the list of names | Find and Replace; a list to choose from |
| A record twice | Sort, or colour the duplicates | Compare, and keep one |
| Numbers as text | COUNT is smaller than COUNTA | Enter them again as numbers |
| Impossible values: age 230, date in 2062 | MIN and MAX | Look at the first paper. **Do not guess** |
| Empty cells | COUNTBLANK, or a filter | Ask. Leave it empty if nobody knows |
| Two facts in one cell: "Costa, 34" | Look | Make two columns |

Useful functions: `=TRIM(A2)` takes away extra spaces, and `=COUNTBLANK(B2:B50)` counts the empty cells.

### Three rules for honest cleaning

1. **Keep the first file untouched.** Work on a copy.
2. Write down what you changed and why.
3. Never delete a value only because you do not like it.

## 6. Say what the data show

A chart needs a sentence. Use this pattern: **what, how much, compared with what, and one limit.**

*Example:* "The library had 1,200 visits from January to June. May was the best month, with 310 visits, about 55% above the average of 200. We counted only the main door, so the real number may be higher."

Check: (310 − 200) ÷ 200 = 0.55 = 55%.

Do not say more than the data can carry. "Visits rose after the new opening hours" is a fact. "The new hours caused the rise" needs more evidence.

### Personal data

Lists with names, telephone numbers, marks, pay or health are **personal data**. Collect only what you need. Remove the names before you share a list. Keep the file with a password. For a chart of a small group, take care: "one person of age 80 in our village" is easy to recognise.

## Laboratory (2 hours)

| Activity | Time |
|---|---|
| Skill 7.1: make an honest chart and say what it shows | 45 min |
| Trick gallery: make the same chart mislead, and let a partner find the trick | 20 min |
| Skill 7.2: clean a messy list | 45 min |
| Save, export the chart into a report, and write the sentence below it | 10 min |

### Skill 7.1: Make an honest chart and say what it shows

1. Type the table of visits from section 2.
2. Calculate the total and the average. **Critical:** they must be 1,200 and 200.
3. Make a column chart. Check that the axis begins at zero.
4. Write a title with the message, and name the axis.
5. Delete the legend if it shows only one item.
6. Change the chart to a line. Which one is clearer for the question "How did it change?"
7. Change May to 130. Watch the chart. Change it back.
8. Write the source below the chart, and the alternative text.
9. Write a sentence with what, how much, compared with what, and one limit.

### Skill 7.2: Clean a messy list

Use the practice file **Messy visitors**. It has 24 rows.

1. Save a copy. Do not touch the first file.
2. Compare COUNT and COUNTA for the column Age. What does the difference tell you?
3. Look at MIN and MAX of the ages. Which values are impossible?
4. Filter the column Town. How many ways of writing the same town do you find? Make them the same.
5. Find the record that is there twice. Delete one.
6. Change the numbers that are stored as text.
7. For the impossible values: mark them, and write "ask". **Critical:** do not invent a value.
8. Make a new sheet with the name Changes. Write each change and its reason.
9. Count the visitors from each town. Make a bar chart, sorted by size.

## Common errors

- A pie with twelve parts.
- A title such as "Chart 1".
- An axis that begins at a number that makes the difference look large.
- Repairing the only copy of the data.
- Writing "because" when the data show only "together".

## Class activity (15 minutes)

1. Choose a chart: (a) temperature for each day of a month; (b) number of students in six departments; (c) share of the budget in four parts; (d) height and weight of 40 people.
2. A shop writes: "Complaints fell by 50%." Last year there were four. How many are there now? Is it a strong result?
3. Marks: 40, 42, 45, 48 and 95. Calculate the mean and the median. Which one describes the group better?
4. In a list, one age is 17 and another is 171. A helper changes 171 to 71 without asking. What do you say?
5. Write one honest sentence for the numbers of the opening case.

*Answers:* **1.** (a) line; (b) bar, sorted; (c) pie or bar; (d) scatter. **2.** Two. The numbers are very small, so chance alone can explain it. **3.** Mean 270 ÷ 5 = 54. Median 45. The median, because one high mark pulls the mean. **4.** It could also be 17 or 11. Look at the first paper or ask. If nobody knows, leave it empty and write it down. **5.** For example: "Visits rose from 1,000 in 2024 to 1,060 in 2026, a rise of 6%."

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Chart | Picture of numbers | |
| Axis | Line with the scale of a chart | |
| Legend | Explains colours or lines | |
| Trend | General direction over time | |
| Outlier | Value far away from the others | |
| Duplicate | The same record a second time | |
| Clean data | Find and repair errors before calculating | |
| Correlation | Two measures change together | |
| Personal data | Information about a person who can be recognised | |

## Self-test

1. Which chart shows a change over time?
2. Why must the axis of a bar chart begin at zero?
3. When is the median better than the mean?
4. What is the first step before you clean a list?
5. Two numbers rise together. What may you not say yet?

### Answers

1. A line chart.
2. The length of the bar shows the number. If the axis is cut, the lengths lie.
3. When a few values are very high or very low.
4. Save a copy, and keep the first file untouched.
5. That one causes the other.

## Reading

- LibreOffice, *Calc Guide*, chapter on charts, free at documentation.libreoffice.org
- OpenStax, *Introductory Statistics 2e*, chapters 1 and 2, free at openstax.org
- Our World in Data, free charts with sources, at ourworldindata.org
