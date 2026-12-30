# Chapter 2. Describing data

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. make a frequency table with counts and percentages;
2. choose a suitable graph for categorical and for numerical data;
3. calculate the mean, median and mode, and say which one to use;
4. calculate the range, the quartiles and the interquartile range;
5. calculate the standard deviation by hand and with a spreadsheet;
6. describe a set of data in two or three plain sentences.

## Opening case

A midwife measures the haemoglobin of 12 pregnant women at their first visit. She writes the values in g/L:

> 118, 104, 127, 112, 98, 121, 140, 115, 107, 124, 110, 116

The district asks her for "a short summary". She writes: "Haemoglobin was between 98 and 140." Her supervisor says that this tells almost nothing.

**Discuss:** What would a better summary say? Which numbers would you choose?

## 1. Frequency tables

A **frequency table** shows how many observations fall in each group. For a categorical variable, each category is a group.

**Worked example.** The main diagnosis of 200 children seen at a clinic in one month (invented):

| Diagnosis | Number | Percentage |
|---|---|---|
| Pneumonia | 46 | 46 ÷ 200 × 100 = 23.0% |
| Diarrhoea | 38 | 19.0% |
| Malaria | 52 | 26.0% |
| Skin infection | 24 | 12.0% |
| Other | 40 | 20.0% |
| **Total** | **200** | **100.0%** |

**Rules for a good table:**

- Give a **title** that says what, where and when.
- Show the **total**, so that the reader can check the percentages.
- Round the percentages to one decimal place, and check that they add up to about 100%. Rounding can give 99.9% or 100.1%.
- Say what is in the cells: number, percentage, or both.

For a numerical variable, make **groups of equal width**, called classes. For the haemoglobin of the opening case:

| Haemoglobin (g/L) | Number of women |
|---|---|
| 90 to 99 | 1 |
| 100 to 109 | 2 |
| 110 to 119 | 5 |
| 120 to 129 | 3 |
| 130 to 139 | 0 |
| 140 to 149 | 1 |
| **Total** | **12** |

**Two-way tables.** A table can show two variables at once, for example diagnosis by sex. Say whether the percentages are of the **row** or of the **column**, because they answer different questions.

## 2. Graphs

![Bar chart and histogram. Left, a bar chart of the diagnoses of 200 children: pneumonia 46, diarrhoea 38, malaria 52, skin infection 24, other 40, with gaps between the bars. Right, a histogram of the haemoglobin of 12 women, in classes of 10 grams per litre from 90 to 150, with counts 1, 2, 5, 3, 0 and 1; the bars touch. Bars with gaps are for groups; bars that touch are for a number scale.](../../../img/st02-graphs.svg)

| Data | Good graph | Why |
|---|---|---|
| Categorical | **Bar chart** | One bar for each category; gaps between bars |
| Numerical, one group | **Histogram** | Bars touch, because the scale is continuous |
| Numerical, several groups | **Box plot** | Shows median, quartiles and extreme values side by side |
| Two numerical variables | **Scatter plot** | One dot for each person (chapter 13) |
| Change over time | **Line graph** | Time on the horizontal axis |

**Pie charts** show parts of a whole, but the eye judges angles badly. A bar chart is almost always clearer.

**A graph that saved lives.** Florence Nightingale drew "rose" diagrams of the deaths of soldiers in the Crimean War (1858). They showed that far more soldiers died of preventable disease than of wounds, and they helped to change the army's hospitals.

**Rules for a good graph:** a title; labels on both axes, with units; a vertical axis that starts at zero for bars (CRT101, chapter 6); no three-dimensional effects; the source of the data.

## 3. Measures of the centre

| Measure | How to find it | Use it when |
|---|---|---|
| **Mean** | Add all values and divide by how many there are | Data are roughly symmetric, without extreme values |
| **Median** | Put the values in order; take the middle one | Data are skewed or have extreme values |
| **Mode** | The value that is most common | Categorical data, or to describe the most common group |

**Worked example: mean.** The 12 haemoglobin values add up to 1,392.

Mean = 1,392 ÷ 12 = **116 g/L**

**Worked example: median.** Put the values in order:

> 98, 104, 107, 110, 112, **115, 116**, 118, 121, 124, 127, 140

With 12 values, the median is halfway between the 6th and the 7th: (115 + 116) ÷ 2 = **115.5 g/L**. With an odd number of values, it is the middle one.

**Skewed data.** When a few values are very large, the mean is pulled towards them. The mean length of stay in a hospital is often higher than the median, because a few patients stay for weeks. If the mean is clearly larger than the median, the data are **skewed to the right**. Report the median.

![Symmetric and skewed distributions. Left, a symmetric bell in which the mean and the median are at the same place. Right, a distribution skewed to the right with a long tail of large values; the mean lies to the right of the median, pulled up by the tail. For skewed data, such as hospital stays, report the median.](../../../img/st02-skew.svg)

## 4. Measures of spread

Two groups can have the same mean but very different spread. Spread tells us how much people differ, and how far a single value is from usual.

**Range** = largest − smallest. For the haemoglobin: 140 − 98 = **42 g/L**. The range is easy but depends only on the two most extreme values.

**Quartiles** divide the ordered values into four parts.

- **Q1** (lower quartile): the median of the lower half.
- **Q2**: the median.
- **Q3** (upper quartile): the median of the upper half.

**Worked example.** Lower half: 98, 104, 107, 110, 112, 115. Its median is (107 + 110) ÷ 2 = **108.5**. Upper half: 116, 118, 121, 124, 127, 140. Its median is (121 + 124) ÷ 2 = **122.5**.

**Interquartile range (IQR)** = Q3 − Q1 = 122.5 − 108.5 = **14 g/L**. The middle half of the women lie within these 14 g/L.

*Note:* spreadsheets use a slightly different method. QUARTILE.INC gives 109.25 and 121.75 for these data. Both methods are accepted. Say which one you used.

**Extreme values.** A common rule calls a value an **outlier** if it lies more than 1.5 × IQR below Q1 or above Q3. Here 1.5 × 14 = 21, so the limits are 108.5 − 21 = 87.5 and 122.5 + 21 = 143.5. The value 140 is high but **not** an outlier. Never delete an outlier only because it is unusual. First check whether it is an error.

![Box plot. A box plot on a scale of haemoglobin from 90 to 150 grams per litre. The whiskers run from the smallest value, 98, to the largest, 140. The box runs from the lower quartile, 108.5, to the upper quartile, 122.5, with the median at 115.5. Below the box, the 12 values are shown as dots. The box holds the middle half; the interquartile range is 14 grams per litre.](../../../img/st02-box.svg)

## 5. The standard deviation

The **standard deviation (SD)** is the most used measure of spread. It is roughly the usual distance of a value from the mean.

**Steps, with the haemoglobin data (mean 116):**

| Value | Distance from mean | Distance squared |
|---|---|---|
| 98 | −18 | 324 |
| 104 | −12 | 144 |
| 107 | −9 | 81 |
| 110 | −6 | 36 |
| 112 | −4 | 16 |
| 115 | −1 | 1 |
| 116 | 0 | 0 |
| 118 | 2 | 4 |
| 121 | 5 | 25 |
| 124 | 8 | 64 |
| 127 | 11 | 121 |
| 140 | 24 | 576 |
| **Sum** | **0** | **1,392** |

1. Find each distance from the mean. They always add up to 0, which is a useful check.
2. Square each distance, so that the signs disappear.
3. Add the squares: 1,392.
4. Divide by **n − 1**: 1,392 ÷ 11 = 126.5. This is the **variance**.
5. Take the square root: √126.5 = **11.2 g/L** (11.25). This is the SD.

We divide by n − 1, not n, for a sample, because a sample is a little less spread than the population it comes from. In a spreadsheet, use **STDEV.S**. STDEV.P divides by n and is for a whole population.

**Writing the summary.** "The 12 women had a mean haemoglobin of 116 g/L (SD 11). The median was 115.5 g/L (IQR 108.5 to 122.5). The lowest value was 98 g/L." In chapter 8 you will see that with the mean and SD of symmetric data, we can say roughly how many people fall in any range.

## 6. Using a spreadsheet

Free spreadsheets such as LibreOffice Calc, and also Microsoft Excel, have the same functions. Put one value in each cell of column A, from A1 to A12.

| What you want | Type |
|---|---|
| Number of values | =COUNT(A1:A12) |
| Mean | =AVERAGE(A1:A12) |
| Median | =MEDIAN(A1:A12) |
| Smallest and largest | =MIN(A1:A12) and =MAX(A1:A12) |
| Quartiles | =QUARTILE.INC(A1:A12;1) and =QUARTILE.INC(A1:A12;3) |
| Standard deviation | =STDEV.S(A1:A12) |

Some versions use a comma instead of a semicolon between the parts of a function. Always check a result with a rough calculation: is the mean between the smallest and the largest value?

## Common errors

- Finding the median without putting the values in order.
- Using the mean for data with a few very large values.
- Dividing by n instead of n − 1 for the SD of a sample.
- Reporting a mean without any measure of spread.
- Leaving gaps between the bars of a histogram, or drawing a histogram for categories.
- Giving percentages without the total number, so the reader cannot judge them.

## Class activity (15 minutes)

Work in pairs. Here are the lengths of stay in days of 9 patients after a caesarean section (invented):

> 3, 2, 4, 3, 21, 3, 5, 2, 4

1. Put them in order, and find the median and the quartiles.
2. Calculate the mean. Is it larger or smaller than the median? Why?
3. Is 21 an outlier by the 1.5 × IQR rule?
4. Write a summary of two sentences for the ward manager.

*Possible answers:* **1.** 2, 2, 3, 3, **3**, 4, 4, 5, 21. Median 3 days. Lower half 2, 2, 3, 3: Q1 = 2.5. Upper half 4, 4, 5, 21: Q3 = 4.5. **2.** Sum 47, mean 47 ÷ 9 = 5.2 days. Larger, because one patient stayed 21 days. **3.** IQR = 2; 1.5 × 2 = 3; upper limit 4.5 + 3 = 7.5. Yes, 21 is an outlier. Check the record: perhaps an infection. **4.** "The median stay was 3 days (IQR 2.5 to 4.5). One woman stayed 21 days, which raised the mean to 5.2 days."

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Frequency | How many times a value or group occurs | |
| Histogram | A bar graph of numerical data, with bars that touch | |
| Mean | The sum of the values divided by their number | |
| Median | The middle value when the values are in order | |
| Mode | The most common value | |
| Quartile | A value that divides ordered data into quarters | |
| Interquartile range | The distance between the lower and upper quartile | |
| Standard deviation | A measure of the usual distance from the mean | |
| Outlier | A value far from the others | |
| Skewed | Not symmetric; with a long tail on one side | |

## Self-test

1. Which graph would you use for (a) the blood groups of 300 donors; (b) the birth weights of 300 babies?
2. Find the mean and the median of 4, 6, 7, 7, 8, 10, 14.
3. Calculate the SD of the same values. Show the steps.
4. The mean income in a village is much higher than the median. What does this tell you?
5. Ward A and ward B both have a mean waiting time of 30 minutes. The SD in A is 5 minutes and in B 25 minutes. Explain the difference to a patient.
6. A student writes "mean blood group = 2.3". What is wrong?

### Answers

1. (a) A bar chart. (b) A histogram.
2. Mean: 56 ÷ 7 = 8. Median: 7 (the 4th value).
3. Distances: −4, −2, −1, −1, 0, 2, 6. Squares: 16, 4, 1, 1, 0, 4, 36; sum 62. 62 ÷ 6 = 10.33. √10.33 = **3.2**.
4. A few people have very high incomes, and most people earn less than the mean. The data are skewed to the right.
5. In A, almost everyone waits close to 30 minutes. In B, some wait a few minutes and others much longer than an hour.
6. Blood group is a nominal variable. Codes have no mean. Use counts, percentages or the mode.

## Reading

- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, chapter 2
- Kirkwood B and Sterne J, *Essential Medical Statistics*, 2nd edition, Blackwell, 2003, chapters 3 and 4
- The Documentation Foundation, *LibreOffice Calc Guide*, free at documentation.libreoffice.org
