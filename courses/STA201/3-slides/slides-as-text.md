# STA201 slides

The slides are for teaching in class. They follow the sections of the lecture notes and say where the notes explain more. Read their text here. The PowerPoint files, one for each chapter, are in the download package, in the folder courses/STA201/3-slides.

## Chapter 1. Data in health

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: two district reports | Say which district you would send the nurses to, and why |
| 10–25 | Why statistics matters in health | Name one decision on a ward that depends on a number |
| 25–45 | Population and sample | Name the population, sample, parameter and statistic in two studies |
| 45–55 | Break | Rest |
| 55–75 | Variables | Sort the variables of the clinic register into the four types |
| 75–85 | Sources of health data | Choose the best source for three questions |
| 85–95 | Quality of data | Find one problem in a short list of ages |
| 95–105 | Counts, rates and comparing places | Calculate the rates for town X and town Y |
| 105–115 | Class activity: the clinic register | Find four problems of quality and say what you would do |
| 115–120 | Check and close | Answer alone, then compare with a partner |

#### Opening case

Two district reports reach the regional health office. District A had 30 deaths of children under five last year. District B had 45. A manager says: "District B is worse. Send the extra nurses there." A data officer looks again. District A has 1,200 children under five, and District B has 3,000. Some clinics in District B also sent no report for three months.

**Discuss:** Is District B worse? What else would you want to know before you send the nurses?

### Section 1. Why statistics matters in health

### Your turn: Why statistics matters in health

Name one decision on a ward that depends on a number.

*5 minutes*

### Section 2. Population and sample

#### More deaths do not mean a higher rate

- **District A:** 30 deaths among 1,200 children
- **District B:** 45 deaths among 3,000 children
- And B sent no report for three months

#### A sample tells us about a population only if it is like it

![Population and sample. On the left, a population of all pregnant women, shown as 70 dots, some coloured for anaemia; its true share is the parameter, which is unknown. An arrow marked random leads to a sample of 8 dots, 2 coloured: the statistic is 2 of 8, 25 percent. The statistic estimates the parameter if the sample is representative.](../../../img/st01-sample.svg)

- **Parameter:** the true value, usually unknown
- **Statistic:** the value from the sample
- **Selection bias:** who is missing from the sample?

#### Population and sample (1 of 2)

| Word | Meaning | Example |
| --- | --- | --- |
| Population | The whole group of interest | All 8,000 pregnant women in the district this year |
| Sample | The part that we measure | 400 women chosen from antenatal clinics |
| Parameter | A true value in the population, usually unknown | The true percentage of the 8,000 with anaemia |
| Statistic | A value calculated from the sample | 30% of the 400 women had anaemia |

#### Population and sample (2 of 2)

We use the statistic to **estimate** the parameter. A sample tells us about the population only if it is **representative**: like the population in the ways that matter.

**A sample can mislead.** If we test only women who come to the district hospital, we may miss poorer women who live far away and come late or never. Their anaemia may be more common. This is **selection bias**.

### Your turn: Population and sample

Name the population, sample, parameter and statistic in two studies.

*7 minutes*

### Section 3. Variables

#### The type of variable decides the table, the graph and the test

![Types of variable. A tree. A variable is either categorical, with groups, or numerical, with numbers. Categorical variables are nominal, with no order, such as blood group, sex or district, or ordinal, with ordered groups, such as pain from mild to severe or the stage of an ulcer. Numerical variables are discrete counts, such as children, visits or pulse, or continuous, with any value in a range, such as weight, height or haemoglobin. The type decides the table, the graph and the test.](../../../img/st01-types.svg)

- **Categorical:** nominal or ordinal
- **Numerical:** discrete or continuous
- A district code has no average

> **Key point:** A ward number, a code for a district or a telephone number are written with digits, but they are categories.

### Your turn: Variables

Sort the variables of the clinic register into the four types.

*7 minutes*

### Section 4. Sources of health data

#### Sources of health data (1 of 2)

| Source | What it is | Strength | Weakness |
| --- | --- | --- | --- |
| Routine health information | Monthly reports from clinics and hospitals, often in a system such as DHIS2 | Covers many places, every month, low cost | Only people who reach a service; reports can be late or missing |
| Registers of births and deaths (civil registration) | Records of every birth, death and cause of death | The base of population statistics | Incomplete in many countries, especially for deaths at home |
| Household surveys | Trained teams visit a random sample of homes, for example the Demographic and Health Surveys (DHS) | Reaches people who do not use services; comparable between countries | Expensive, done every few years, depends on memory |

#### Sources of health data (2 of 2)

| Source | What it is | Strength | Weakness |
| --- | --- | --- | --- |
| Disease surveillance | Reports of notifiable diseases, often weekly | Fast warning of outbreaks | Only the cases that are seen and reported |
| Research studies | Data collected to answer one question, for example a trial | Careful methods and checks | Small, costly, may not match everyday care |
| Census | A count of the whole population, often every ten years | The denominators for rates | Rare; numbers age quickly |

### Your turn: Sources of health data

Choose the best source for three questions.

*3.5 minutes*

### Section 5. Quality of data

#### Check the data before you trust them

- Impossible values
- Missing values written as 0
- Duplicates, round numbers, wrong units

#### Quality of data (1 of 2)

Bad data lead to bad decisions, however good the statistics. WHO describes four groups of checks for the data of health facilities (WHO, Data Quality Review, 2017):

| Check | Question | Example of a problem |
| --- | --- | --- |
| Completeness and timeliness | Did every facility report, and on time? | 3 of 12 monthly reports missing |
| Internal consistency | Do the numbers agree with each other and with past months? | More children received the third dose of a vaccine than the first |
| External consistency | Do they agree with other sources, such as a survey? | Clinic data show 95% coverage; the survey shows 70% |
| Denominators | Is the population used for rates correct? | Coverage above 100%, because the population estimate is too small |

#### Simple checks you can do on a data sheet

1. Look for **impossible values**: an age of 230 years, a temperature of 3.7 °C (the point is in the wrong place: 37 °C), a man who is pregnant.
2. Look for **missing values**. Write them as empty or "missing", never as 0. A missing weight is not a weight of zero.
3. Look for **duplicates**: the same person entered twice.
4. Look for **too many round numbers**: if most ages end in 0 or 5, people may have guessed. This is called **age heaping**.
5. Check the **units**: weight in kg or in pounds, glucose in mmol/L or in mg/dL.

#### Quality of data (2 of 2)

Write down every change that you make to the data, and why. Another person must be able to repeat your work.

### Your turn: Quality of data

Find one problem in a short list of ages.

*3.5 minutes*

### Section 6. Counts, rates and comparing places

#### Divide by the people at risk

![Counts and rates. District A has 30 deaths among 1,200 children: 30 divided by 1,200 times 1,000 gives 25 for each 1,000. District B has 45 deaths among 3,000 children: 15 for each 1,000. B has more deaths, but A has the higher rate.](../../../img/st01-rates.svg)

- **A:** 30 ÷ 1,200 × 1,000 = 25
- **B:** 45 ÷ 3,000 × 1,000 = 15
- A has the higher rate

> **Key point:** We divide by the number of people at risk to make a rate or a proportion.

#### Counts, rates and comparing places (1 of 3)

A **count** is a number of events. A count alone cannot compare places of different size. We divide by the number of people at risk to make a **rate** or a **proportion**.

**Rate** = number of events ÷ number of people at risk (in the same time) × a base, such as 1,000

**Worked example: the opening case.**

#### Counts, rates and comparing places (2 of 3)

|  | Deaths | Children under five | Deaths for each 1,000 children |
| --- | --- | --- | --- |
| District A | 30 | 1,200 | 30 ÷ 1,200 × 1,000 = 25 |
| District B | 45 | 3,000 | 45 ÷ 3,000 × 1,000 = 15 |

#### Counts, rates and comparing places (3 of 3)

| Measure | How it is made | Example |
| --- | --- | --- |
| Proportion | Part ÷ whole; between 0 and 1 | 120 of 400 women anaemic = 0.30 |
| Percentage | Proportion × 100 | 30% |
| Ratio | One number ÷ another, not part of it | 105 boys born for each 100 girls |

### Your turn: Counts, rates and comparing places

Calculate the rates for town X and town Y.

*3.5 minutes*

### Section 7. Protecting the people behind the data

#### Every number is a person

- Consent and confidentiality
- Combine very small groups
- Ask who is missing from the data

#### Protecting the people behind the data

Every number in a health record is a person. Statistics must never harm them.

- **Consent:** people taking part in research agree, after a clear explanation, and may stop at any time.
- **Confidentiality:** names, telephone numbers and exact addresses are removed or replaced by a code before analysis. The list that links codes to names is kept locked and apart.
- **Small numbers:** in a small village, "one woman aged 40 with HIV" may show who she is. Combine small groups, or do not show them.
- **Use for the purpose given:** data collected for care are not given to employers, police or companies.
- **Fairness:** data that leave out some groups (people with disabilities, nomadic families, refugees) make them invisible in planning. Ask who is missing.

### Your turn: Class activity: the clinic register

Find four problems of quality and say what you would do.

*3.5 minutes*

#### Common errors

- Comparing counts between places of different size, instead of rates.
- Writing a missing value as 0.
- Calculating an average of a code, such as a district number.
- Thinking that a large sample is always a good sample. A large sample that is not representative is still biased.
- Grouping a measured value too early and throwing away the measurement.
- Using the population of the census of ten years ago as a denominator without asking whether it has grown.

#### Class activity

**Time:** 15 minutes

Work in groups of three. Here are ten rows from a clinic register (invented).  
1. Write the type of each variable.  
2. Find four possible problems of quality.  
3. Say what you would do about each problem.  

| No. | Age (years) | Sex | Weight (kg) | Visits | Pain |
| --- | --- | --- | --- | --- | --- |
| 1 | 34 | F | 61 | 2 | mild |
| 2 | 230 | M | 70 | 1 | none |
| 3 | 25 | F | 0 | 3 | severe |
| 4 | 40 | F | 58 | 1 | moderate |
| 5 | 40 | F | 58 | 1 | moderate |
| 6 | 50 | M | 154 | 2 | mild |
| 7 | 30 | M | 66 | 4 | none |
| 8 | 45 | F | 72 | 2 | mild |
| 9 | 20 | F | 55 | 1 | severe |
| 10 | 60 | M | 69 | 5 | moderate |

#### Class activity: answers

Possible answers: **1.** Age, weight: numerical continuous (age often recorded as discrete). Sex: categorical nominal. Visits: numerical discrete. Pain: categorical ordinal.

**2.** Age 230 (impossible; perhaps 23 or 30); weight 0 (missing written as zero); rows 4 and 5 identical (possible duplicate); weight 154 kg (possible, but check: perhaps pounds, which is about 70 kg); most ages end in 0 or 5 (heaping).

**3.** Check each one against the original card; write missing values as missing; remove a true duplicate; note every change.

#### Key terms

| Term | Meaning |
|---|---|
| Population | The whole group of interest |
| Sample | The part of the population that is measured |
| Parameter | A true value in the population |
| Statistic | A value calculated from a sample |
| Variable | Something that differs between people |
| Categorical variable | A variable whose values are groups |
| Numerical variable | A variable whose values are numbers that can be counted or measured |
| Selection bias | An error that comes from who is in the sample |
| Rate | Events divided by the people at risk in a time |
| Denominator | The number below the line in a fraction |

#### Read at home

- **Section 1:** Why statistics matters in health: health workers meet statistics every day
- **Section 2:** Population and sample
- **Section 3:** Variables
- **Section 4:** Sources of health data
- **Section 6:** Counts, rates and comparing places
- **Section 7:** Protecting the people behind the data

#### Check yourself

**1.** A study measures the blood pressure of 250 teachers in a city. What is the population, and what is the sample?

*Answer:* Population: the teachers of the city (or the adults of the city, if that is the question). Sample: the 250 teachers measured.

**2.** Give the type of each: number of pregnancies; blood group; temperature; stage of a pressure ulcer (1 to 4).

*Answer:* Discrete numerical; nominal categorical; continuous numerical; ordinal categorical.

**3.** Why is a monthly report from a hospital not enough to know how common a disease is in the district?

*Answer:* It counts only people who come to the hospital. Many sick people never come, especially the poor and those who live far away.

**4.** A clinic records an age of "0" for a woman of unknown age. What is wrong, and what should be written?

*Answer:* A missing value is written as a number. Leave it empty or write "missing".

**5.** Town X had 12 cases of measles among 4,000 children; town Y had 18 among 9,000. Calculate the rate for each 1,000 children. Which town has the higher rate?

*Answer:* X: 12 ÷ 4,000 × 1,000 = 3 for each 1,000. Y: 18 ÷ 9,000 × 1,000 = 2 for each 1,000. Town X.

**6.** Name two ways to protect the people in a data set.

*Answer:* Any two: consent; remove names and use codes; keep the code list locked; do not show very small groups; use the data only for the purpose given.


## Chapter 2. Describing data

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: the midwife's summary | Write one better sentence for the midwife |
| 10–25 | Frequency tables | Make the table of haemoglobin classes from the cards |
| 25–40 | Graphs | Choose a graph for four kinds of data |
| 40–50 | Measures of the centre | Find the mean and the median of seven values |
| 50–60 | Break | Rest |
| 60–80 | Measures of spread | Find the quartiles of the class activity data |
| 80–100 | The standard deviation | Calculate the SD of seven values in pairs |
| 100–105 | Using a spreadsheet | Copy the functions into your notes |
| 105–115 | Class activity: stays after a caesarean section | Find the median, quartiles and mean, and write a summary |
| 115–120 | Check and close | Answer alone, then compare with a partner |

#### Opening case

A midwife measures the haemoglobin of 12 pregnant women at their first visit. She writes the values in g/L:

> 118, 104, 127, 112, 98, 121, 140, 115, 107, 124, 110, 116

The district asks her for "a short summary". She writes: "Haemoglobin was between 98 and 140." Her supervisor says that this tells almost nothing.

**Discuss:** What would a better summary say? Which numbers would you choose?

### Section 1. Frequency tables

#### Frequency tables (1 of 2)

Worked example. The main diagnosis of 200 children seen at a clinic in one month (invented):

| Diagnosis | Number | Percentage |
| --- | --- | --- |
| Pneumonia | 46 | 46 ÷ 200 × 100 = 23.0% |
| Diarrhoea | 38 | 19.0% |
| Malaria | 52 | 26.0% |
| Skin infection | 24 | 12.0% |
| Other | 40 | 20.0% |
| Total | 200 | 100.0% |

#### Rules for a good table

- Give a **title** that says what, where and when.
- Show the **total**, so that the reader can check the percentages.
- Round the percentages to one decimal place, and check that they add up to about 100%. Rounding can give 99.9% or 100.1%.
- Say what is in the cells: number, percentage, or both.

#### Frequency tables (2 of 2)

**Two-way tables.** A table can show two variables at once, for example diagnosis by sex. Say whether the percentages are of the **row** or of the **column**, because they answer different questions.

### Your turn: Frequency tables

Make the table of haemoglobin classes from the cards.

*5 minutes*

### Section 2. Graphs

#### "Between 98 and 140" says almost nothing

- Where is the middle?
- How spread are the values?
- Are there extreme values?

#### Choose the graph for the data

![Bar chart and histogram. Left, a bar chart of the diagnoses of 200 children: pneumonia 46, diarrhoea 38, malaria 52, skin infection 24, other 40, with gaps between the bars. Right, a histogram of the haemoglobin of 12 women, in classes of 10 grams per litre from 90 to 150, with counts 1, 2, 5, 3, 0 and 1; the bars touch. Bars with gaps are for groups; bars that touch are for a number scale.](../../../img/st02-graphs.svg)

- **Categories:** bar chart, with gaps
- **Numbers:** histogram, bars that touch
- **Groups side by side:** box plot

### Your turn: Graphs

Choose a graph for four kinds of data.

*5 minutes*

### Section 3. Measures of the centre

#### Mean 116, median 115.5 g/L

- **Mean:** sum ÷ number = 1,392 ÷ 12
- **Median:** halfway between the 6th and 7th value
- Use the median for skewed data

> **Key point:** If the mean is clearly larger than the median, the data are skewed to the right.

#### A long tail pulls the mean up

![Symmetric and skewed distributions. Left, a symmetric bell in which the mean and the median are at the same place. Right, a distribution skewed to the right with a long tail of large values; the mean lies to the right of the median, pulled up by the tail. For skewed data, such as hospital stays, report the median.](../../../img/st02-skew.svg)

- Hospital stays, incomes, visits
- **Mean clearly above median:** skewed to the right

> **Key point:** The mean length of stay in a hospital is often higher than the median, because a few patients stay for weeks.

#### Measures of the centre (1 of 2)

| Measure | How to find it | Use it when |
| --- | --- | --- |
| Mean | Add all values and divide by how many there are | Data are roughly symmetric, without extreme values |
| Median | Put the values in order; take the middle one | Data are skewed or have extreme values |
| Mode | The value that is most common | Categorical data, or to describe the most common group |

#### Measures of the centre (2 of 2)

With 12 values, the median is halfway between the 6th and the 7th: (115 + 116) ÷ 2 = **115.5 g/L**. With an odd number of values, it is the middle one.

**Skewed data.** When a few values are very large, the mean is pulled towards them. The mean length of stay in a hospital is often higher than the median, because a few patients stay for weeks.

If the mean is clearly larger than the median, the data are **skewed to the right**. Report the median.

### Your turn: Measures of the centre

Find the mean and the median of seven values.

*3.5 minutes*

### Section 4. Measures of spread

#### The box holds the middle half

![Box plot. A box plot on a scale of haemoglobin from 90 to 150 grams per litre. The whiskers run from the smallest value, 98, to the largest, 140. The box runs from the lower quartile, 108.5, to the upper quartile, 122.5, with the median at 115.5. Below the box, the 12 values are shown as dots. The box holds the middle half; the interquartile range is 14 grams per litre.](../../../img/st02-box.svg)

- Q1 108.5, Q3 122.5, IQR 14
- **Outlier rule:** 1.5 × IQR beyond the box
- Check an outlier before you delete it

#### Measures of spread (1 of 2)

Two groups can have the same mean but very different spread. Spread tells us how much people differ, and how far a single value is from usual.

**Range** = largest − smallest. For the haemoglobin: 140 − 98 = **42 g/L**. The range is easy but depends only on the two most extreme values.

**Quartiles** divide the ordered values into four parts.

#### Measures of spread (2 of 2)

**Extreme values.** A common rule calls a value an **outlier** if it lies more than 1.5 × IQR below Q1 or above Q3. Here 1.5 × 14 = 21, so the limits are 108.5 − 21 = 87.5 and 122.5 + 21 = 143.5.

The value 140 is high but **not** an outlier. Never delete an outlier only because it is unusual. First check whether it is an error.

### Your turn: Measures of spread

Find the quartiles of the class activity data.

*7 minutes*

### Section 5. The standard deviation

#### The SD is the usual distance from the mean

- Distances add up to 0
- Square, add, divide by n − 1, take the root
- √(1,392 ÷ 11) = 11.2 g/L

#### The standard deviation

1. Find each distance from the mean. They always add up to 0, which is a useful check.
2. Square each distance, so that the signs disappear.
3. Add the squares: 1,392.
4. Divide by **n − 1**: 1,392 ÷ 11 = 126.5. This is the **variance**.
5. Take the square root: √126.5 = **11.2 g/L** (11.25). This is the SD.

### Your turn: The standard deviation

Calculate the SD of seven values in pairs.

*7 minutes*

### Section 6. Using a spreadsheet

#### Using a spreadsheet

Free spreadsheets such as LibreOffice Calc, and also Microsoft Excel, have the same functions. Put one value in each cell of column A, from A1 to A12.

| What you want | Type |
| --- | --- |
| Number of values | =COUNT(A1:A12) |
| Mean | =AVERAGE(A1:A12) |
| Median | =MEDIAN(A1:A12) |
| Smallest and largest | =MIN(A1:A12) and =MAX(A1:A12) |
| Quartiles | =QUARTILE.INC(A1:A12;1) and =QUARTILE.INC(A1:A12;3) |
| Standard deviation | =STDEV.S(A1:A12) |

### Your turn: Using a spreadsheet

Copy the functions into your notes.

*3 minutes*

### Your turn: Class activity: stays after a caesarean section

Find the median, quartiles and mean, and write a summary.

*3.5 minutes*

#### Common errors

- Finding the median without putting the values in order.
- Using the mean for data with a few very large values.
- Dividing by n instead of n − 1 for the SD of a sample.
- Reporting a mean without any measure of spread.
- Leaving gaps between the bars of a histogram, or drawing a histogram for categories.
- Giving percentages without the total number, so the reader cannot judge them.

#### Class activity

**Time:** 15 minutes

Work in pairs. Here are the lengths of stay in days of 9 patients after a caesarean section (invented):  
> 3, 2, 4, 3, 21, 3, 5, 2, 4  
1. Put them in order, and find the median and the quartiles.  
2. Calculate the mean. Is it larger or smaller than the median? Why?  
3. Is 21 an outlier by the 1.5 × IQR rule?  
4. Write a summary of two sentences for the ward manager.  

#### Class activity: answers

Possible answers: **1.** 2, 2, 3, 3, **3**, 4, 4, 5, 21. Median 3 days. Lower half 2, 2, 3, 3: Q1 = 2.5. Upper half 4, 4, 5, 21: Q3 = 4.5. **2.** Sum 47, mean 47 ÷ 9 = 5.2 days. Larger, because one patient stayed 21 days.

**3.** IQR = 2; 1.5 × 2 = 3; upper limit 4.5 + 3 = 7.5. Yes, 21 is an outlier. Check the record: perhaps an infection. **4.** "The median stay was 3 days (IQR 2.5 to 4.5).

One woman stayed 21 days, which raised the mean to 5.2 days."

#### Key terms

| Term | Meaning |
|---|---|
| Frequency | How many times a value or group occurs |
| Histogram | A bar graph of numerical data, with bars that touch |
| Mean | The sum of the values divided by their number |
| Median | The middle value when the values are in order |
| Mode | The most common value |
| Quartile | A value that divides ordered data into quarters |
| Interquartile range | The distance between the lower and upper quartile |
| Standard deviation | A measure of the usual distance from the mean |
| Outlier | A value far from the others |
| Skewed | Not symmetric; with a long tail on one side |

#### Read at home

- **Section 1:** Frequency tables
- **Section 2:** Graphs
- **Section 3:** Measures of the centre
- **Section 4:** Measures of spread
- **Section 5:** The standard deviation: steps, with the haemoglobin data (mean 116)
- **Section 6:** Using a spreadsheet

#### Check yourself

**1.** Which graph would you use for (a) the blood groups of 300 donors; (b) the birth weights of 300 babies?

*Answer:* (a) A bar chart. (b) A histogram.

**2.** Find the mean and the median of 4, 6, 7, 7, 8, 10, 14.

*Answer:* Mean: 56 ÷ 7 = 8. Median: 7 (the 4th value).

**3.** Calculate the SD of the same values. Show the steps.

*Answer:* Distances: −4, −2, −1, −1, 0, 2, 6. Squares: 16, 4, 1, 1, 0, 4, 36; sum 62. 62 ÷ 6 = 10.33. √10.33 = 3.2.

**4.** The mean income in a village is much higher than the median. What does this tell you?

*Answer:* A few people have very high incomes, and most people earn less than the mean. The data are skewed to the right.

**5.** Ward A and ward B both have a mean waiting time of 30 minutes. The SD in A is 5 minutes and in B 25 minutes. Explain the difference to a patient.

*Answer:* In A, almost everyone waits close to 30 minutes. In B, some wait a few minutes and others much longer than an hour.

**6.** A student writes "mean blood group = 2.3". What is wrong?

*Answer:* Blood group is a nominal variable. Codes have no mean. Use counts, percentages or the mode.


## Chapter 3. Rules of probability

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: after two girls | Vote, then explain your vote to a partner |
| 10–25 | What probability is | Toss a coin 20 times and give the relative frequency |
| 25–35 | Events and the "not" rule | Find the complement of three probabilities |
| 35–50 | The addition rule | Find P(A or O) and one "or" with an overlap |
| 50–60 | Break | Rest |
| 60–75 | Two-way tables | Check P(smoker or cough) by counting |
| 75–90 | Independent events and the multiplication rule | Say whether two pairs of events are independent |
| 90–105 | Tree diagrams | Draw the tree for three births and find P(at least one boy) |
| 105–115 | Class activity: anaemia and worms | Do the four tasks in groups |
| 115–120 | Check and close | Answer alone, then compare with a partner |

#### Opening case

A mother of two girls is pregnant again. Her neighbour says: "After two girls, the next one must be a boy." A second neighbour says: "No, she is a girl-family; it will be a girl again." The mother asks the nurse what the chance of a boy really is.

**Discuss:** Do the first two babies change the chance for the third? What would you tell the mother?

### Section 1. What probability is

#### After two girls, the chance of a boy is still about 0.51

- About 105 boys are born for each 100 girls
- Earlier births do not change the next
- The gambler's fallacy

#### Probability is between 0 and 1

- Equally likely outcomes
- Relative frequency from many trials
- P(not A) = 1 − P(A)

> **Key point:** The more observations, the closer the relative frequency comes to the true probability.

#### What probability is (1 of 2)

We write P(A) for "the probability of event A". It can be written as a fraction, a decimal or a percentage: 1/4 = 0.25 = 25%.

#### Three ways to find a probability

| Way | How | Example |
| --- | --- | --- |
| Equally likely outcomes | Number of ways it can happen ÷ number of possible outcomes | A fair die shows 6: P = 1/6 |
| Relative frequency | How often it happened in many trials | 88 of 1,000 patients had a fall: P ≈ 0.088 |
| Judgement | An informed guess | "I think there is a 70% chance that the road is open" |

#### What probability is (2 of 2)

In health, we mostly use relative frequency. The more observations, the closer the relative frequency comes to the true probability. This is the **law of large numbers**.

**Back to the opening case.** About 105 boys are born for each 100 girls in most populations, so the probability of a boy is about 105 ÷ 205 = 0.51. The sex of earlier children does not change this.

Believing that a boy is "due" is called the **gambler's fallacy**.

### Your turn: What probability is

Toss a coin 20 times and give the relative frequency.

*5 minutes*

### Section 2. Events and the "not" rule

#### Events and the "not" rule

An **event** is one outcome or a group of outcomes. Its **complement**, "not A", is everything else.

**P(not A) = 1 − P(A)**

Example. If the probability that a child is fully vaccinated is 0.85, the probability that the child is **not** fully vaccinated is 1 − 0.85 = **0.15**.

This rule is very useful for "at least one". The probability of **at least one** event is 1 − the probability of **none**. You will use it in chapters 6 and 7.

### Your turn: Events and the "not" rule

Find the complement of three probabilities.

*3.5 minutes*

### Section 3. The addition rule: "or"

#### Subtract the overlap for "or"

![The addition rule. Left, two separate circles for blood group A, 0.30, and blood group O, 0.45, which cannot happen together: the probability of A or O is 0.30 plus 0.45, 0.75. Right, two overlapping circles for smoker, 0.25, and cough, 0.30, with an overlap of 0.15: the probability of smoker or cough is 0.25 plus 0.30 minus 0.15, 0.40. Subtract the overlap, or people in both groups are counted twice.](../../../img/st03-venn.svg)

- **Cannot happen together:** P(A) + P(B)
- **Can happen together:** P(A) + P(B) − P(A and B)

> **Key point:** We subtract the overlap, because otherwise the people in both groups are counted twice.

#### The addition rule: "or"

Two events are **mutually exclusive** if they cannot both happen to the same person at the same time, for example blood group A and blood group O.

**For mutually exclusive events:** P(A or B) = P(A) + P(B)

Example. In a group of donors, P(group A) = 0.30 and P(group O) = 0.45. P(A or O) = 0.30 + 0.45 = **0.75**.

**For events that can happen together:** P(A or B) = P(A) + P(B) − P(A and B)

### Your turn: The addition rule

Find P(A or O) and one "or" with an overlap.

*5 minutes*

### Section 4. Two-way tables

#### Two-way tables (1 of 4)

A **two-way table** shows two variables together. It is the easiest way to see probabilities in health data.

#### Two-way tables (2 of 4)

Worked example. 200 adults at a clinic (invented):

|  | Cough | No cough | Total |
| --- | --- | --- | --- |
| Smoker | 30 | 20 | 50 |
| Non-smoker | 30 | 120 | 150 |
| Total | 60 | 140 | 200 |

#### Two-way tables (3 of 4)

Choose one adult at random.

| Question | Calculation | Answer |
| --- | --- | --- |
| P(smoker) | 50 ÷ 200 | 0.25 |
| P(cough) | 60 ÷ 200 | 0.30 |
| P(smoker and cough) | 30 ÷ 200 | 0.15 |
| P(smoker or cough) | 0.25 + 0.30 − 0.15 | 0.40 |

#### Two-way tables (4 of 4)

Check the last line by counting: smokers 50, plus non-smokers with a cough 30, gives 80 people. 80 ÷ 200 = **0.40**. The same.

### Your turn: Two-way tables

Check P(smoker or cough) by counting.

*5 minutes*

### Section 5. Independent events and the multiplication rule: "and"

#### Multiply for "and" only if events are independent

- **Generator and battery:** 0.05 × 0.10 = 0.005
- **Smoker and cough:** 0.15, not 0.075
- People in one house or ward are rarely independent

> **Key point:** If you multiply probabilities of events that are linked, the answer is wrong.

#### Independent events and the multiplication rule: "and" (1 of 2)

Two events are **independent** if one does not change the probability of the other. The sex of a first baby and the sex of a second baby are independent. So are the results of two fair dice.

**For independent events:** P(A and B) = P(A) × P(B)

Example. The probability that a baby is a girl is about 0.49. For two babies of different mothers, P(both girls) = 0.49 × 0.49 = **0.24**.

Example. A clinic generator fails on 1 day in 20 (0.05). The backup battery fails on 1 day in 10 (0.10). If they fail independently, P(both fail on the same day) = 0.05 × 0.10 = **0.005**, about 1 day in 200.

#### Independent events and the multiplication rule: "and" (2 of 2)

**Test for independence in the table.** If smoking and cough were independent, P(smoker and cough) would be 0.25 × 0.30 = 0.075. The real value is 0.15, twice as large.

So smoking and cough are **not** independent: they go together.

**Warning.** Many events in health are not independent. Members of a family share genes, food and water. Patients on one ward share nurses and air. If you multiply probabilities of events that are linked, the answer is wrong.

### Your turn: Independent events and the multiplication rule

Say whether two pairs of events are independent.

*5 minutes*

### Section 6. Tree diagrams

#### Multiply along a path, add the paths

![Tree diagram. A tree for two births. From the start, two branches of 0.5 lead to boy and girl. From each, two more branches of 0.5 lead to boy and girl. The four paths are boy boy, boy girl, girl boy and girl girl, each 0.5 times 0.5, 0.25. Multiply along a path; add the paths that answer the question.](../../../img/st03-tree.svg)

- **Two births:** four paths of 0.25
- P(at least one boy) = 1 − 0.25 = 0.75

#### Tree diagrams (1 of 3)

A **tree diagram** shows events that happen one after another. Each branch has a probability, and the branches from one point add up to 1.

**Worked example.** A woman gives birth twice. Use P(boy) = 0.5 to keep the numbers simple, and assume the births are independent.

#### Tree diagrams (2 of 3)

| Outcome | Path | Probability |
| --- | --- | --- |
| Boy, boy | 0.5 × 0.5 | 0.25 |
| Boy, girl | 0.5 × 0.5 | 0.25 |
| Girl, boy | 0.5 × 0.5 | 0.25 |
| Girl, girl | 0.5 × 0.5 | 0.25 |
| Total |  | 1.00 |

#### Tree diagrams (3 of 3)

**Multiply along** a path to get the probability of that path.

**Add down** the paths that answer your question.

P(one boy and one girl) = 0.25 + 0.25 = **0.50**. P(at least one boy) = 1 − P(girl, girl) = 1 − 0.25 = **0.75**.

### Your turn: Tree diagrams

Draw the tree for three births and find P(at least one boy).

*5 minutes*

### Your turn: Class activity: anaemia and worms

Do the four tasks in groups.

*3.5 minutes*

### Section 7. Probability and risk in words

#### Common errors

- Adding probabilities of events that can happen together, without subtracting the overlap.
- Multiplying probabilities of events that are not independent.
- Believing that past results change the chance of an independent event (the gambler's fallacy).
- Giving a probability greater than 1 or less than 0. Check every answer.
- Forgetting that the branches from one point of a tree must add up to 1.

#### Class activity

**Time:** 15 minutes

Work in groups of three. In a district survey (invented), 400 children were checked for anaemia and for worms.  
1. Find P(anaemia), P(worms) and P(anaemia and worms).  
2. Find P(anaemia or worms) in two ways.  
3. Are anaemia and worms independent? Show why.  
4. What could explain the link? Is it proof that worms cause anaemia?  

|  | Worms | No worms | Total |
| --- | --- | --- | --- |
| Anaemia | 60 | 40 | 100 |
| No anaemia | 60 | 240 | 300 |
| Total | 120 | 280 | 400 |

#### Class activity: answers

Possible answers: **1.** 100 ÷ 400 = 0.25; 120 ÷ 400 = 0.30; 60 ÷ 400 = 0.15. **2.** 0.25 + 0.30 − 0.15 = 0.40; or (60 + 40 + 60) ÷ 400 = 160 ÷ 400 = 0.40. **3.** If independent, 0.25 × 0.30 = 0.075.

The real value is 0.15, so they are not independent. **4.** Worms such as hookworm can cause blood loss. Poverty, poor food and no clean water can also cause both. A link is not proof of cause (chapter 13).

#### Key terms

| Term | Meaning |
|---|---|
| Probability | A number from 0 to 1 that says how likely an event is |
| Event | An outcome, or a group of outcomes |
| Complement | Everything that is not the event |
| Mutually exclusive | Cannot happen at the same time |
| Independent | One event does not change the probability of the other |
| Two-way table | A table of two variables together |
| Tree diagram | A drawing of events one after another, with a probability on each branch |
| Relative frequency | How often something happened, divided by the number of trials |
| Natural frequency | A probability given as "so many out of 100 or 1,000" |
| Gambler's fallacy | The false belief that past results change the chance of an independent event |

#### Read at home

- **Section 1:** What probability is
- **Section 3:** The addition rule: "or"
- **Section 5:** Independent events and the multiplication rule: "and"
- **Section 6:** Tree diagrams
- **Section 7:** Probability and risk in words

#### Check yourself

**1.** P(rain tomorrow) = 0.35. What is P(no rain)?

*Answer:* 1 − 0.35 = 0.65.

**2.** In a clinic, P(diabetes) = 0.12, P(high blood pressure) = 0.20 and P(both) = 0.06. Find P(diabetes or high blood pressure).

*Answer:* 0.12 + 0.20 − 0.06 = 0.26.

**3.** Are diabetes and high blood pressure independent in question 2? Show why.

*Answer:* If independent, 0.12 × 0.20 = 0.024. The real value is 0.06, so they are not independent.

**4.** A test kit is faulty with probability 0.02. A nurse uses two kits from different boxes. Find P(both faulty) and P(at least one faulty), if they are independent.

*Answer:* Both: 0.02 × 0.02 = 0.0004. At least one: 1 − 0.98 × 0.98 = 1 − 0.9604 = 0.0396.

**5.** A family has three children. Using P(boy) = 0.5, find P(all three girls) and P(at least one boy).

*Answer:* All girls: 0.5 × 0.5 × 0.5 = 0.125. At least one boy: 1 − 0.125 = 0.875.

**6.** Why should we not multiply the probability of measles in two children of the same house?

*Answer:* Measles spreads in the house, so if one child has it, the other is much more likely to get it. The events are not independent.


## Chapter 4. Conditional probability and Bayes' theorem

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: smokers and lung cancer | Say in words which group each claim looks at |
| 10–30 | "Given that" | Find three conditional probabilities from the table |
| 30–45 | Reversing the condition | Write P(A given B) and P(B given A) for one example in words |
| 45–55 | Break | Rest |
| 55–65 | The general multiplication rule | Find P(over 70 and falls) |
| 65–80 | The rule of total probability | Find P(contaminated) with the tree |
| 80–100 | Bayes' theorem | Solve the ward problem with natural frequencies |
| 100–110 | Class activity: the syphilis test | Fill the table for 10,000 women and answer the questions |
| 110–120 | Check and close | Answer alone, then compare with a partner |

#### Opening case

A newspaper reports: "70% of people who died of lung cancer last year were smokers." A reader writes on social media: "So 70% of smokers will die of lung cancer!" Another reader answers: "And 30% of non-smokers too!"

**Discuss:** Are these the same statement? What would you need to know to find the chance that a smoker dies of lung cancer?

### Section 1. "Given that"

#### "Given that" (1 of 3)

A **conditional probability** is the probability of an event when we already know that another event has happened.

**P(A | B)** is read "the probability of A given B". The line | means "given that".

#### "Given that" (2 of 3)

Worked example. The clinic table of chapter 3:

|  | Cough | No cough | Total |
| --- | --- | --- | --- |
| Smoker | 30 | 20 | 50 |
| Non-smoker | 30 | 120 | 150 |
| Total | 60 | 140 | 200 |

#### "Given that" (3 of 3)

A smoker in this clinic is three times as likely to have a cough as a non-smoker (0.60 ÷ 0.20 = 3).

**The formula:**

P(A | B) = P(A and B) ÷ P(B)

Check: P(cough | smoker) = P(cough and smoker) ÷ P(smoker) = 0.15 ÷ 0.25 = **0.60**. The same as the count.

**Independence again.** A and B are independent when P(A | B) = P(A): knowing B changes nothing. Here P(cough | smoker) = 0.60 but P(cough) = 0.30, so they are not independent.

### Your turn: "Given that"

Find three conditional probabilities from the table.

*7 minutes*

### Section 2. Reversing the condition

#### "70% of the dead smoked" is not "70% of smokers die"

- P(smoker given lung cancer death)
- P(lung cancer death given smoker)
- Different groups, different numbers

> **Key point:** The reader turned it into P(died of lung cancer | smoker).

#### "Given that" makes the world smaller

- P(cough given smoker) = 30 ÷ 50 = 0.60
- P(cough given non-smoker) = 30 ÷ 150 = 0.20
- P(A given B) = P(A and B) ÷ P(B)

#### Reversing the condition changes the group

![Reversing a condition. Left: the probability of cough given smoker looks at the 50 smokers, of whom 30 cough: 30 divided by 50 is 0.60. Right: the probability of smoker given cough looks at the 60 people with a cough, of whom 30 smoke: 30 divided by 60 is 0.50. Always say which group you are looking at.](../../../img/st04-reverse.svg)

- P(cough given smoker) = 0.60
- P(smoker given cough) = 0.50
- A mistake like this once sent a mother to prison

#### Reversing the condition (1 of 2)

P(A | B) is usually not the same as P(B | A).

P(cough | smoker) = 0.60: most smokers in this clinic cough.

P(smoker | cough) = 0.50: only half of those who cough smoke.

The two numbers answer different questions, because they look at **different groups**: the first at smokers, the second at people with a cough.

#### Reversing the condition (2 of 2)

**Back to the opening case.** "70% of people who died of lung cancer were smokers" is P(smoker | died of lung cancer). The reader turned it into P(died of lung cancer | smoker). That is a different number.

It depends on how many people smoke, and how many die of lung cancer. It is much smaller than 70%, although smoking still raises the risk greatly.

**A mistake in court.** In England in 1999, a mother was convicted of killing her two babies. An expert said that two sudden infant deaths in one family had a chance of "1 in 73 million".

Reversing a condition can destroy a life.

### Your turn: Reversing the condition

Write P(A given B) and P(B given A) for one example in words.

*5 minutes*

### Section 3. The general multiplication rule

#### The general multiplication rule

When events are not independent:

**P(A and B) = P(A) × P(B | A)**

Example. 10% of patients on a surgical ward have diabetes. Of those with diabetes, 20% get a wound infection. P(diabetes and wound infection) = 0.10 × 0.20 = **0.02**: 2 patients in every 100.

### Your turn: The general multiplication rule

Find P(over 70 and falls).

*3.5 minutes*

### Section 4. The rule of total probability

#### Total probability adds the paths

![Total probability and Bayes. A tree with natural frequencies for 1,000 samples. 600 come from ward A, of which 30 are contaminated and 570 clean. 400 come from ward B, of which 40 are contaminated and 360 clean. In all, 70 are contaminated, and 40 of them come from B: 40 divided by 70 is 0.57. The probability of contamination is 0.03 plus 0.04, 0.07; the probability of ward B given contamination is 0.04 divided by 0.07, 0.57.](../../../img/st04-tree.svg)

- **Ward A:** 0.60 × 0.05 = 0.03
- **Ward B:** 0.40 × 0.10 = 0.04
- **Total:** 0.07

#### The rule of total probability

**Worked example.** A hospital laboratory receives samples from two wards. 60% come from ward A, and 5% of these are contaminated. 40% come from ward B, and 10% of these are contaminated.

P(contaminated) = P(A) × P(cont. | A) + P(B) × P(cont. | B) = 0.60 × 0.05 + 0.40 × 0.10 = 0.03 + 0.04 = **0.07**

So 7% of all samples are contaminated.

### Your turn: The rule of total probability

Find P(contaminated) with the tree.

*5 minutes*

### Section 5. Bayes' theorem

#### Bayes reverses the question

- P(B given contaminated) = 0.04 ÷ 0.07 = 0.57
- **With 1,000 samples:** 40 of 70
- Prior, evidence, posterior

> **Key point:** Although only 40% of samples come from ward B, 57% of the contaminated ones do.

#### Bayes' theorem (1 of 4)

Now reverse the question. A sample **is** contaminated. What is the probability that it came from ward B?

**Bayes' theorem:**

P(B | contaminated) = P(B) × P(cont. | B) ÷ P(contaminated) = 0.04 ÷ 0.07 = **0.57**

Although only 40% of samples come from ward B, 57% of the contaminated ones do. Ward B should look at how it takes samples.

**The same with natural frequencies.** Imagine 1,000 samples.

#### Bayes' theorem (2 of 4)

|  | Samples | Contaminated |
| --- | --- | --- |
| Ward A | 600 | 600 × 0.05 = 30 |
| Ward B | 400 | 400 × 0.10 = 40 |
| Total | 1,000 | 70 |

#### Bayes' theorem (3 of 4)

Of the 70 contaminated samples, 40 are from ward B: 40 ÷ 70 = **0.57**.

**The general form.** For an event H (for example "has the disease") and evidence E (for example "test positive"):

P(H | E) = P(H) × P(E | H) ÷ P(E)

#### Bayes' theorem (4 of 4)

**P(H)** is the **prior**: what we believed before the evidence.

**P(H | E)** is the **posterior**: what we believe after it.

The minister Thomas Bayes wrote the idea; it was published after his death, in 1763. Chapter 5 uses it for every diagnostic test.

### Your turn: Bayes' theorem

Solve the ward problem with natural frequencies.

*7 minutes*

### Your turn: Class activity: the syphilis test

Fill the table for 10,000 women and answer the questions.

*3.5 minutes*

### Section 6. Common mistakes

#### Common mistakes

**A good habit:** before you answer, say in words which group you are looking at. "Of the people who …, how many …?"

#### Common errors

- Writing P(A | B) when the question asks for P(B | A).
- Dividing by the total of the table instead of by the total of the group given.
- Forgetting a path in the rule of total probability.
- Thinking that a conditional probability shows cause.

#### Class activity

**Time:** 15 minutes

Work in groups of three. In a district (invented), 2% of pregnant women have syphilis. A rapid test is positive in 90% of women who have syphilis. It is also positive in 3% of women who do not.  
1. Imagine 10,000 pregnant women. Fill in this table.  
2. A woman's test is positive. What is the probability that she has syphilis?  
3. Why is the answer much lower than 90%?  
4. What should the clinic do after a positive rapid test?  

|  | Test positive | Test negative | Total |
| --- | --- | --- | --- |
| Syphilis |  |  |  |
| No syphilis |  |  |  |
| Total |  |  | 10,000 |

#### Class activity: answers

Possible answers: **1.** Syphilis: 200 women; positive 180, negative 20. No syphilis: 9,800; positive 294, negative 9,506. Totals: positive 474, negative 9,526. **2.** 180 ÷ 474 = **0.38**.

**3.** Few women have syphilis, so the false positives from the many healthy women (294) are more than the true positives (180). **4.** Follow the national guideline.

Many treat at once in pregnancy because the harm of untreated syphilis to the baby is great and the treatment is safe, and they confirm with a second test. The decision weighs harms, not only probabilities (chapter 5).

#### Key terms

| Term | Meaning |
|---|---|
| Conditional probability | The probability of an event given that another has happened |
| Given that | Knowing that something is true |
| Total probability | Adding the paths that lead to an event |
| Bayes' theorem | A rule to reverse a conditional probability |
| Prior probability | What we believe before the new evidence |
| Posterior probability | What we believe after the new evidence |
| Base rate | How common a condition is in the group |
| Natural frequencies | Counts out of a round number, such as 1,000 |

#### Read at home

- **Section 1:** "Given that"
- **Section 2:** Reversing the condition
- **Section 3:** The general multiplication rule
- **Section 4:** The rule of total probability
- **Section 5:** Bayes' theorem

#### Check yourself

**1.** In the clinic table, find P(no cough | non-smoker).

*Answer:* 120 ÷ 150 = 0.80.

**2.** 30% of a ward's patients are over 70. Of those over 70, 15% fall in a month. What is P(over 70 and falls)?

*Answer:* 0.30 × 0.15 = 0.045.

**3.** Explain in one sentence why P(pregnant | woman) and P(woman | pregnant) are different.

*Answer:* Few women are pregnant at a given time, but every pregnant person is a woman: P(pregnant | woman) is small, P(woman | pregnant) is 1.

**4.** Clinic X does 70% of a district's deliveries and has a bleeding rate of 4%. Clinic Y does 30% and has a rate of 8%. What percentage of all deliveries in the district have bleeding?

*Answer:* 0.70 × 0.04 + 0.30 × 0.08 = 0.028 + 0.024 = 0.052, so 5.2%.

**5.** A woman in question 4 had bleeding. What is the probability that she delivered at clinic Y?

*Answer:* 0.024 ÷ 0.052 = 0.46.

**6.** Name two common mistakes with conditional probability.

*Answer:* Any two: reversing the condition; ignoring the base rate; looking at the wrong group; assuming independence.


## Chapter 5. Diagnostic and screening tests

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: the malaria test in two places | Give your first answer, then keep it for later |
| 10–25 | The two-by-two table | Name the harm of a false positive and a false negative |
| 25–40 | Sensitivity and specificity | Calculate sensitivity and specificity from one table |
| 40–50 | Predictive values | Calculate the PPV and NPV from the same table |
| 50–60 | Break | Rest |
| 60–80 | Prevalence changes everything | Fill the city table with the discs, then calculate the PPV |
| 80–90 | Likelihood ratios | Say whether an LR of 1.5 changes much |
| 90–100 | Cut-offs and two tests | Say what happens to sensitivity when two tests must both be positive |
| 100–105 | Screening | Name one harm of screening |
| 105–120 | Class activity: the screening test | Make the table for 1,000 people and answer the questions |

#### Opening case

A rapid test for malaria is used in two places. In a village in the rainy season, about 1 in 5 children with fever has malaria. In a city clinic in the dry season, about 1 in 100 has malaria. The leaflet says that the test finds 95% of children with malaria and is negative in 95% of children without it. A nurse in the city says: "A positive result means the child almost certainly has malaria."

**Discuss:** Is the nurse right? Does the same positive result mean the same thing in both places?

### Section 1. The two-by-two table

#### The same positive test means different things in different places

- **Village:** 1 in 5 children with fever has malaria
- **City:** 1 in 100
- Sensitivity and specificity 95%

#### Four cells, two kinds of error

![Two-by-two table of a test. A table with the true condition across the top and the test result down the side. Cell a, true positive, correctly found. Cell b, false positive, a false alarm. Cell c, false negative, a missed case. Cell d, true negative, correctly reassured. Sensitivity is a divided by a plus c; specificity is d divided by b plus d; the positive predictive value is a divided by a plus b; the negative predictive value is d divided by c plus d.](../../../img/st05-table.svg)

- **False positive:** a healthy person told they are ill
- **False negative:** an ill person told they are well

#### The two-by-two table

A **false positive** tells a healthy person that they are ill.

A **false negative** tells an ill person that they are well.

Both errors harm. The harm of each depends on the disease and the treatment.

### Your turn: The two-by-two table

Name the harm of a false positive and a false negative.

*5 minutes*

### Section 2. Sensitivity and specificity

#### Sensitivity rules out; specificity rules in

- Sensitivity = a ÷ (a + c)
- Specificity = d ÷ (b + d)
- They describe the test

> **Key point:** Sensitivity and specificity stay about the same from place to place, if the test is used the same way and the patients are similar.

#### Sensitivity and specificity

These two numbers describe the test. They look at people whose true condition we know.

| Measure | Question | Formula |
| --- | --- | --- |
| Sensitivity | Of those with the condition, how many test positive? | a ÷ (a + c) |
| Specificity | Of those without the condition, how many test negative? | d ÷ (b + d) |

### Your turn: Sensitivity and specificity

Calculate sensitivity and specificity from one table.

*5 minutes*

### Section 3. Predictive values

#### Predictive values answer the patient's question

- PPV = a ÷ (a + b)
- NPV = d ÷ (c + d)
- PPV reverses the condition of sensitivity

#### Predictive values

These two numbers answer the patient's question. They look at people whose test result we know.

| Measure | Question | Formula |
| --- | --- | --- |
| Positive predictive value (PPV) | Of those who test positive, how many have the condition? | a ÷ (a + b) |
| Negative predictive value (NPV) | Of those who test negative, how many do not have it? | d ÷ (c + d) |

### Your turn: Predictive values

Calculate the PPV and NPV from the same table.

*3.5 minutes*

### Section 4. Prevalence changes everything

#### When few are ill, most positives are false

![Prevalence changes the predictive value. The same test with 95 percent sensitivity and specificity in two places. In a village where 20 percent of children with fever have malaria, about 23 of 100 children test positive and 19 of them have malaria: a positive predictive value of 83 percent. In a city where 1 percent have malaria, about 6 of 100 test positive and only about 1 has malaria: 16 percent. When few are ill, most positive results are false.](../../../img/st05-prevalence.svg)

- **Village:** PPV 190 ÷ 230 = 0.83
- **City:** PPV 95 ÷ 590 = 0.16
- NPV is high in both

#### Prevalence changes everything (1 of 3)

The **prevalence** is the proportion of people in the group who have the condition. It is the prior of Bayes' theorem (chapter 4).

**Worked example: the village (prevalence 20%).** Imagine 1,000 children with fever.

#### Prevalence changes everything (2 of 3)

|  | Malaria | No malaria | Total |
| --- | --- | --- | --- |
| Positive | 200 × 0.95 = 190 | 800 × 0.05 = 40 | 230 |
| Negative | 10 | 760 | 770 |
| Total | 200 | 800 | 1,000 |

#### Prevalence changes everything (3 of 3)

|  | Malaria | No malaria | Total |
| --- | --- | --- | --- |
| Positive | 100 × 0.95 = 95 | 9,900 × 0.05 = 495 | 590 |
| Negative | 5 | 9,405 | 9,410 |
| Total | 100 | 9,900 | 10,000 |

### Your turn: Prevalence changes everything

Fill the city table with the discs, then calculate the PPV.

*7 minutes*

### Section 5. Likelihood ratios

#### Likelihood ratios

A likelihood ratio says how much a result changes the odds of the condition.

**LR+** = sensitivity ÷ (1 − specificity). For the malaria test: 0.95 ÷ 0.05 = **19**.

**LR−** = (1 − sensitivity) ÷ specificity: 0.05 ÷ 0.95 = **0.05**.

An LR+ above 10 or an LR− below 0.1 changes the probability a lot. An LR near 1 changes almost nothing. Likelihood ratios do not depend on prevalence, so clinicians can carry them from place to place.

### Your turn: Likelihood ratios

Say whether an LR of 1.5 changes much.

*3.5 minutes*

### Section 6. Cut-offs and two tests

#### No cut-off is free

![Cut-off of a test. Two overlapping bell curves of a test value, one for healthy people and one for ill people, with a dashed cut-off line between them. Moving the cut-off lower finds more ill people but gives more false alarms; moving it higher gives fewer false alarms but misses more cases. No cut-off is free: weigh the harm of a missed case against a false alarm.](../../../img/st05-cutoff.svg)

- **Lower cut-off:** more found, more false alarms
- **Two tests in a row:** specificity up, sensitivity down
- WHO uses more than one HIV test in a row

#### Cut-offs and two tests (1 of 2)

Many tests give a number, such as blood glucose. We choose a cut-off above which we call the result positive.

A **lower** cut-off finds more true cases: sensitivity rises, but specificity falls.

A **higher** cut-off gives fewer false alarms: specificity rises, but sensitivity falls.

There is no cut-off without a cost. It is chosen by weighing the harm of missing a case against the harm of a false alarm.

#### Cut-offs and two tests (2 of 2)

A false positive HIV diagnosis does great harm.

**Two tests side by side (parallel testing).** Call a person positive if **either** test is positive. Sensitivity rises and specificity falls. This suits a dangerous disease that must not be missed.

### Your turn: Cut-offs and two tests

Say what happens to sensitivity when two tests must both be positive.

*3.5 minutes*

### Section 7. Screening

#### Screening (1 of 2)

Wilson and Jungner set out principles for screening for WHO in 1968. In short:

1. The disease is an important health problem.
2. There is an accepted treatment, and treating early helps.
3. There is a stage without signs in which the disease can be found.
4. The test is acceptable to people and accurate enough.
5. Services exist to diagnose and treat the people found.
6. The costs are reasonable compared with the benefit.

#### Screening (2 of 2)

**Harms of screening:** false positives cause fear, more tests and sometimes needless treatment; false negatives give false comfort; some cases found would never have caused harm (**overdiagnosis**).

### Your turn: Screening

Name one harm of screening.

*3 minutes*

### Your turn: Class activity: the screening test

Make the table for 1,000 people and answer the questions.

*5 minutes*

#### Common errors

- Confusing sensitivity with the PPV.
- Thinking that a test that is "95% accurate" means a 95% chance of disease after a positive result.
- Using a PPV from one place in a place with a different prevalence.
- Forgetting to add up the columns and rows to check the table.
- Thinking that two tests in a row always improve everything. Sensitivity falls.

#### Class activity

**Time:** 15 minutes

Work in groups of three. A screening test for a condition has a sensitivity of 80% and a specificity of 90%. The prevalence in the group screened is 10%.  
1. Make the two-by-two table for 1,000 people.  
2. Calculate the PPV and the NPV.  
3. A woman tests positive. What would you tell her in two plain sentences?  
4. The program now screens a group where the prevalence is 1%. Will the PPV rise or fall? Why?  

#### Class activity: answers

Possible answers: **1.** Condition: 100; positive 80, negative 20. No condition: 900; positive 90, negative 810. Totals: positive 170, negative 830. **2.** PPV 80 ÷ 170 = 0.47. NPV 810 ÷ 830 = 0.976.

**3.** "Of 100 women with a result like yours, about 47 have the condition and 53 do not.

We need a second test to be sure." **4.** It falls, because there are fewer true cases and still many false positives from the healthy people.

#### Key terms

| Term | Meaning |
|---|---|
| Reference standard | The best available method to find the true condition |
| True positive | A person with the condition whose test is positive |
| False positive | A person without the condition whose test is positive |
| False negative | A person with the condition whose test is negative |
| Sensitivity | The share of people with the condition who test positive |
| Specificity | The share of people without the condition who test negative |
| Positive predictive value | The share of positive results that are true |
| Negative predictive value | The share of negative results that are true |
| Prevalence | The share of a group who have the condition at one time |
| Cut-off | The value that divides positive from negative results |

#### Read at home

- **Section 1:** The two-by-two table
- **Section 2:** Sensitivity and specificity: two sentences to remember
- **Section 3:** Predictive values
- **Section 4:** Prevalence changes everything
- **Section 6:** Cut-offs and two tests
- **Section 7:** Screening

#### Check yourself

**1.** A test is positive in 72 of 80 people with a disease. What is its sensitivity?

*Answer:* 72 ÷ 80 = 0.90, or 90%.

**2.** A test is negative in 285 of 300 people without the disease. What is its specificity?

*Answer:* 285 ÷ 300 = 0.95, or 95%.

**3.** For the city in the opening case, why is the NPV almost 100%?

*Answer:* Very few children have malaria, and the test misses few of them, so almost every negative child is truly free of malaria.

**4.** Explain the difference between sensitivity and PPV in one sentence each.

*Answer:* Sensitivity: of the people with the disease, the share who test positive. PPV: of the people who test positive, the share who have the disease.

**5.** What happens to sensitivity and specificity when the cut-off for diabetes is lowered?

*Answer:* Sensitivity rises and specificity falls.

**6.** Name three principles of Wilson and Jungner.

*Answer:* Any three: an important problem; an accepted treatment that works better early; a stage without signs; an acceptable and accurate test; services to treat; reasonable cost.


## Chapter 6. Counting and the binomial distribution

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: 5 of 10 cured | Write your guess as a number from 0 to 1 |
| 10–25 | Counting | Calculate C(5, 2) in two ways |
| 25–35 | The binomial situation | Say whether three situations are binomial |
| 35–55 | The binomial formula | Calculate P(X = 5) and P(at least 4) |
| 55–65 | Break | Rest |
| 65–75 | Expected number and spread | Find the expected number and SD for 20 children |
| 75–90 | Is a result unusual? | Find P(all 10 vaccinated) and P(8 or fewer) |
| 90–95 | When the binomial does not fit | Name one situation where it does not fit |
| 95–115 | Class activity: blood pressure at the market | Do the five tasks in groups |
| 115–120 | Check and close | Answer alone, then compare with a partner |

#### Opening case

A new treatment for a skin infection cures about 80% of patients. A health centre treats 10 patients with it. Only 5 are cured. The manager says: "The treatment does not work here. Stop using it." A nurse wonders whether 5 out of 10 could happen just by chance.

**Discuss:** If the cure rate is really 80%, how many of 10 patients would you expect to be cured? Is 5 surprising, or only bad luck?

### Section 1. Counting

#### 5 of 10 cured, when 8 are expected

- Bad treatment, or bad luck?
- How surprising is it?

#### Count ways with factorials and combinations

![Pascal's triangle. Pascal's triangle for n from 0 to 6. Row 5, coloured, reads 1, 5, 10, 10, 5, 1: the numbers of ways to choose 0 to 5 things from 5. Each number is the sum of the two above it; the number of ways to choose 2 from 5 is 10.](../../../img/st06-pascal.svg)

- 5! = 120
- C(5, 2) = 10
- Pascal's triangle

#### Counting (1 of 2)

Factorial. n! (read "n factorial") is n × (n − 1) × … × 2 × 1. It counts the ways to put n different things in order.

- 3! = 3 × 2 × 1 = 6
- 5! = 5 × 4 × 3 × 2 × 1 = 120
- 0! = 1 by definition

#### Counting (2 of 2)

Example. Five patients wait for one doctor. They can be seen in 5! = **120** different orders.

**Combinations.** The number of ways to **choose** k things from n, when the order does not matter, is:

C(n, k) = n! ÷ (k! × (n − k)!)

### Your turn: Counting

Calculate C(5, 2) in two ways.

*5 minutes*

### Section 2. The binomial situation

#### The binomial needs four conditions

- Fixed number of trials
- Two outcomes
- The same probability
- Independent trials

#### The binomial situation

| Condition | Meaning | In the opening case |
| --- | --- | --- |
| Fixed number of trials n | We know how many in advance | 10 patients |
| Two outcomes | Success or failure | Cured or not cured |
| Same probability p | p is the same for every trial | 0.8 for each patient |
| Independent | One result does not change another | One patient's cure does not affect another's |

### Your turn: The binomial situation

Say whether three situations are binomial.

*3.5 minutes*

### Section 3. The binomial formula

#### P(X = k) = C(n, k) × pᵏ × (1 − p)ⁿ⁻ᵏ

![Binomial distribution. A bar chart of the binomial distribution for 5 patients with a cure rate of 80 percent. The probabilities of 0 to 5 patients cured are 0.000, 0.006, 0.051, 0.205, 0.410 and 0.328. The bars for 4 and 5 are coloured: the probability of at least 4 cured is 0.737. The expected number is 5 times 0.8, 4.](../../../img/st06-binomial.svg)

- **5 patients, p = 0.8:** P(4) = 0.41
- P(at least 4) = 0.74
- The probabilities add up to 1

#### The binomial formula (1 of 4)

P(X = k) = C(n, k) × pᵏ × (1 − p)ⁿ⁻ᵏ

**Worked example.** A treatment cures 80% of patients. Five patients are treated. What is the probability that exactly 4 are cured?

P(X = 4) = C(5, 4) × 0.8⁴ × 0.2¹ = 5 × 0.4096 × 0.2 = **0.4096**

#### The binomial formula (2 of 4)

The full distribution for n = 5, p = 0.8:

| Cured (k) | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| P(X = k) | 0.0003 | 0.0064 | 0.0512 | 0.2048 | 0.4096 | 0.3277 |

#### The binomial formula (3 of 4)

**"At least" and "at most".** Add the probabilities of the values you want.

P(at least 4 cured) = P(4) + P(5) = 0.4096 + 0.3277 = **0.737**

P(at most 3 cured) = 1 − 0.737 = **0.263**

**"At least one".** Use the complement (chapter 3): P(at least one) = 1 − P(none) = 1 − (1 − p)ⁿ.

Example. Two parents each carry one gene for sickle cell disease. Each child has a probability of 1/4 of having the disease. They have 4 children. P(at least one child affected) = 1 − 0.75⁴ = 1 − 0.316 = **0.684**.

#### The binomial formula (4 of 4)

P(exactly one) = C(4, 1) × 0.25 × 0.75³ = 4 × 0.25 × 0.4219 = **0.422**. Information like this is given with care, by a trained counsellor, and the choices belong to the family.

**In a spreadsheet.** =BINOM.DIST(4;5;0.8;0) gives P(X = 4) = 0.4096. With the last part 1 instead of 0, it gives P(X ≤ 4), the **cumulative** probability.

### Your turn: The binomial formula

Calculate P(X = 5) and P(at least 4).

*7 minutes*

### Section 4. Expected number and spread

#### For X ~ Binomial(n, p)

- **Mean** (expected number) = n × p
- **Standard deviation** = √(n × p × (1 − p))

#### Expected number and spread

Example. For 5 patients and p = 0.8: mean = 5 × 0.8 = **4**; SD = √(5 × 0.8 × 0.2) = √0.8 = **0.89**.

### Your turn: Expected number and spread

Find the expected number and SD for 20 children.

*3.5 minutes*

### Section 5. Is a result unusual?

#### 5 or fewer of 10 happens about 3 times in 100

- **Expected:** 10 × 0.8 = 8
- BINOM.DIST(5;10;0.8;1) = 0.033
- Check the patients, the storage and resistance

> **Key point:** If the treatment really cures 80%, a result as bad as 5 of 10 happens only about 3 times in 100 groups of 10 patients.

#### Is a result unusual? (1 of 5)

Back to the opening case. n = 10, p = 0.8.

- Expected number cured: 10 × 0.8 = **8**.
- SD: √(10 × 0.8 × 0.2) = √1.6 = **1.26**.
- P(5 or fewer cured) = BINOM.DIST(5;10;0.8;1) = **0.033**.

#### Is a result unusual? (2 of 5)

If the treatment really cures 80%, a result as bad as 5 of 10 happens only about 3 times in 100 groups of 10 patients. This is unusual, but not impossible. Before stopping the treatment, the manager should ask:

#### Is a result unusual? (3 of 5)

**Vaccination example.** In a district, 90% of children are fully vaccinated. A nurse visits 10 children at random.

#### Is a result unusual? (4 of 5)

| Question | Answer |
| --- | --- |
| Expected number vaccinated | 10 × 0.9 = 9 |
| P(all 10 vaccinated) | 0.9¹⁰ = 0.349 |
| P(at least 9) | 0.736 |
| P(8 or fewer) | 1 − 0.736 = 0.264 |

#### Is a result unusual? (5 of 5)

Even when coverage is 90%, finding 2 or more unvaccinated children in 10 happens in about a quarter of visits. One small check cannot judge a district.

### Your turn: Is a result unusual?

Find P(all 10 vaccinated) and P(8 or fewer).

*5 minutes*

### Section 6. When the binomial does not fit

### Your turn: When the binomial does not fit

Name one situation where it does not fit.

*3 minutes*

### Your turn: Class activity: blood pressure at the market

Do the five tasks in groups.

*7 minutes*

#### Common errors

- Forgetting the C(n, k) part of the formula.
- Using the binomial when the events are not independent.
- Adding the wrong values for "at least" or "at most".
- Using BINOM.DIST with 0 when the question asks for a cumulative probability.
- Thinking that the expected number must happen in every group.

#### Class activity

**Time:** 15 minutes

Work in groups of three. In a region, 10% of adults have high blood pressure that has not been found (invented). A community health worker checks 20 adults at a market.  
1. Show that the binomial fits, or say why it may not.  
2. What is the expected number with high blood pressure, and the SD?  
3. Find P(none) with the formula.  
4. With a spreadsheet or the table given by the lecturer, find P(4 or more).  
5. The worker finds 6. Is this surprising? What might explain it?  

#### Class activity: answers

Possible answers: **1.** n = 20 fixed; two outcomes; p = 0.1 if the adults are like the region; independent if they are not from one family. People who come to a check may be different.

**2.** 20 × 0.1 = 2; √(20 × 0.1 × 0.9) = √1.8 = 1.34. **3.** 0.9²⁰ = 0.122. **4.** 0.133. **5.** P(6 or more) is small (about 0.011), so it is surprising.

Older people or people who already feel ill may have come; the region's figure may be too low; the machine may read high.

#### Key terms

| Term | Meaning |
|---|---|
| Factorial | The product of all whole numbers from 1 to n |
| Combination | A way to choose items when the order does not matter |
| Trial | One time that an outcome is observed |
| Binomial distribution | The distribution of the number of successes in n independent trials |
| Expected number | The mean number over many repeats |
| Cumulative probability | The probability of a value or anything below it |
| Independent trials | Trials whose results do not affect each other |

#### Read at home

- **Section 1:** Counting
- **Section 2:** The binomial situation
- **Section 3:** The binomial formula
- **Section 4:** Expected number and spread
- **Section 5:** Is a result unusual?
- **Section 6:** When the binomial does not fit

#### Check yourself

**1.** Calculate 4! and C(6, 2).

*Answer:* 4! = 24. C(6, 2) = 720 ÷ (2 × 24) = 15.

**2.** A drug causes a rash in 5% of patients. Ten patients take it. Write the four conditions of the binomial for this case.

*Answer:* n = 10 fixed; rash or no rash; p = 0.05 for each; independent patients.

**3.** In question 2, find P(no rash) and P(at least one rash).

*Answer:* P(none) = 0.95¹⁰ = 0.599. P(at least one) = 1 − 0.599 = 0.401.

**4.** A vaccine protects 90% of children. In a class of 30 vaccinated children, how many would you expect to be unprotected? Give the SD.

*Answer:* 30 × 0.1 = 3; SD = √(30 × 0.1 × 0.9) = √2.7 = 1.64.

**5.** Seven of 10 patients have side effects with a drug whose usual rate is 20%. Is this surprising? (P(7 or more) = 0.0009.)

*Answer:* Very surprising: less than 1 in 1,000 if the rate is 20%. Check the patients, the dose and the batch, and report it.

**6.** Why does the binomial not fit the number of measles cases in one school?

*Answer:* Measles spreads from child to child, so the cases are not independent.


## Chapter 7. The Poisson distribution

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–20 | Check: probability test | Do the test alone |
| 20–30 | Opening case: the night emergency room | Give your guess of how often more than 5 arrive |
| 30–45 | Counting rare events | Give one example of each from your own ward |
| 45–65 | The Poisson formula | Calculate P(1) and P(3) with a calculator |
| 65–75 | Break | Rest |
| 75–85 | Changing the time or the area | Find λ for half an hour and for a night of 10 hours |
| 85–95 | Planning with the Poisson | Say how many courses you would keep, and why |
| 95–105 | A shortcut for the binomial | Say when the shortcut works |
| 105–115 | Class activity: emergency caesarean sections | Do the four tasks in groups |
| 115–120 | Check and close | Answer alone, then compare with a partner |

#### Opening case

The emergency room of a district hospital receives on average 3 patients an hour at night. One nurse can manage up to 5 patients in an hour. The matron asks: "How often will more than 5 patients arrive in one hour? Do we need a second nurse on call?"

**Discuss:** If the average is 3, can 6 or 7 patients still come in one hour? How would you find out how often?

### Section 1. Counting rare events

#### With a mean of 3 an hour, 6 can still come

- One nurse manages 5 an hour
- How often do more arrive?

#### Poisson counts rare, independent events

- One at a time
- Independently
- At a constant rate λ

#### Counting rare events (1 of 2)

The Poisson distribution describes the number of times an event happens in a fixed time or space, when the events:

1. Happen **one at a time**
2. Happen **independently** of each other
3. Happen at a **constant average rate** λ (the Greek letter lambda) over the time or space.

#### Counting rare events (2 of 2)

| Fits well | Does not fit well |
| --- | --- |
| Patients arriving at an emergency room at night | Patients at a clinic that opens at 8 o'clock (they come all at once) |
| Needle-stick injuries on a ward in a month | Cases of cholera in an outbreak (each case causes others) |
| Calls to an ambulance service in an hour | Births in a hospital by day of the week, if planned caesareans fall on weekdays |
| Bacteria colonies on a plate | Accidents after a road was made more dangerous (the rate changed) |

### Your turn: Check: probability test

Do the test alone.

*7 minutes*

### Your turn: Counting rare events

Give one example of each from your own ward.

*5 minutes*

### Section 2. The Poisson formula

#### P(X = k) = e^(−λ) λᵏ ÷ k!

![Poisson distribution. A bar chart of the Poisson distribution with a mean of 3 patients an hour. The probabilities of 0 to 9 arrivals are 0.050, 0.149, 0.224, 0.224, 0.168, 0.101, 0.050, 0.022, 0.008 and 0.003. The bars from 6 upwards are coloured: the probability of more than 5 arrivals is 0.084. One nurse can manage 5 an hour; more arrive in about 8 hours of 100.](../../../img/st07-poisson.svg)

- P(0) = 0.050, P(2) = 0.224
- P(more than 5) = 0.084
- Mean = variance = λ

#### The Poisson formula (1 of 2)

P(X = k) = e^(−λ) × λᵏ ÷ k!

**Worked example: the opening case** (λ = 3 an hour).

P(no patient in an hour) = e^(−3) × 3⁰ ÷ 0! = **0.050**

P(exactly 2) = e^(−3) × 3² ÷ 2! = 0.0498 × 9 ÷ 2 = **0.224**

#### The Poisson formula (2 of 2)

**Answer to the matron.** P(X ≤ 5) = 0.050 + 0.149 + 0.224 + 0.224 + 0.168 + 0.101 = **0.916**. So P(more than 5) = 1 − 0.916 = **0.084**.

**In a spreadsheet.** =POISSON.DIST(2;3;0) gives P(X = 2) = 0.224. =POISSON.DIST(5;3;1) gives P(X ≤ 5) = 0.916.

**Mean and spread.** For a Poisson distribution, the **mean = λ** and the **variance = λ**. So the SD = √λ. For λ = 3, the SD is √3 = 1.73.

### Your turn: The Poisson formula

Calculate P(1) and P(3) with a calculator.

*7 minutes*

### Section 3. Changing the time or the area

#### Scale λ to the time of the question

- **Half an hour:** 1.5
- **Night of 10 hours:** 30

> **Key point:** The nurse has a free half hour about a fifth of the time.

#### Changing the time or the area (1 of 2)

λ must match the time or area of the question. If the rate is constant, scale it.

| Rate | Question about | New λ |
| --- | --- | --- |
| 3 patients an hour | half an hour | 1.5 |
| 3 patients an hour | a night of 10 hours | 30 |
| 2 tetanus cases a year | 6 months | 1 |
| 4 colonies in 1 mL | 0.25 mL | 1 |

#### Changing the time or the area (2 of 2)

Example. With 3 patients an hour, P(no patient in half an hour) = e^(−1.5) = **0.223**. The nurse has a free half hour about a fifth of the time.

### Your turn: Changing the time or the area

Find λ for half an hour and for a night of 10 hours.

*3.5 minutes*

### Section 4. Planning with the Poisson

#### Plan stock and spot surprises

- **Antivenom:** 3 courses run out in 1 month in 7
- **Tetanus:** 5 cases when 2 are usual, P = 0.053

> **Key point:** A district usually has 2 cases of newborn tetanus a year.

#### Planning with the Poisson

**Stock.** A clinic sees on average 2 cases of snake bite a month. It keeps 3 courses of antivenom. P(more than 3 bites in a month) = 1 − P(X ≤ 3) = 1 − 0.857 = **0.143**. In about 1 month in 7, the stock will not be enough.

The clinic may keep 4 courses, which lowers the risk to P(X ≥ 5) = 0.053, and arrange quick supply from the district.

**Surprise.** A district usually has 2 cases of newborn tetanus a year. This year it has 5. P(5 or more | λ = 2) = **0.053**. This is unusual.

### Your turn: Planning with the Poisson

Say how many courses you would keep, and why.

*3.5 minutes*

### Section 5. A shortcut for the binomial

#### A shortcut for the binomial

When n is large and p is small, the binomial is close to a Poisson with λ = n × p. A common rule: n at least 20 and p at most 0.05.

Binomial(1,000; 0.002): **0.1806**

Poisson(λ = 1,000 × 0.002 = 2): **0.1804**

### Your turn: A shortcut for the binomial

Say when the shortcut works.

*3.5 minutes*

### Section 6. Does it fit? A famous example

#### Clusters break the Poisson

![Random and clustered events. Two maps with 30 events each. Left, events spread at random, which fits a Poisson distribution, with variance about equal to the mean. Right, most events gather in two clusters, so the variance is much larger than the mean. A cluster suggests an outbreak, a dangerous place or a changing rate.](../../../img/st07-cluster.svg)

- Variance much larger than the mean
- Outbreak, dangerous place, changing rate

#### Does it fit? A famous example (1 of 3)

In 1898 the statistician Ladislaus von Bortkiewicz published counts of soldiers killed by horse kicks in the Prussian army. The classic data cover 10 army corps over 20 years: 200 corps-years in all.

There were 122 deaths, so λ = 122 ÷ 200 = **0.61** a corps-year.

#### Does it fit? A famous example (2 of 3)

| Deaths in a corps-year | 0 | 1 | 2 | 3 | 4 or more |
| --- | --- | --- | --- | --- | --- |
| Observed corps-years | 109 | 65 | 22 | 3 | 1 |
| Expected by Poisson (200 × P) | 108.7 | 66.3 | 20.2 | 4.1 | 0.7 |

#### Does it fit? A famous example (3 of 3)

**A quick check of fit.** For a Poisson, the variance is about equal to the mean. If the variance is **much larger** than the mean, the events cluster: an outbreak, a dangerous place, or a rate that changes.

This is called **overdispersion**. Then the Poisson underestimates how often large counts happen.

### Your turn: Class activity: emergency caesarean sections

Do the four tasks in groups.

*3.5 minutes*

#### Common errors

- Using a λ for one hour when the question is about one day.
- Using the Poisson for events that spread from person to person.
- Forgetting that 0 is a possible count.
- Using POISSON.DIST with 0 when a cumulative probability is wanted.
- Thinking that a count above the mean is always a sign of a problem. Check how likely it is.

#### Class activity

**Time:** 15 minutes

Work in groups of three. A maternity unit has on average 2 emergency caesarean sections a night (invented). One theatre team can do 3 in a night.  
1. Check the three conditions of the Poisson for this case.  
2. Find P(no emergency caesarean tonight).  
3. Find P(more than 3 tonight). How many nights a month (30 nights) is this?  
4. What would you recommend to the unit manager?  

#### Class activity: answers

Possible answers: **1.** One at a time: mostly yes. Independent: mostly, unless the unit takes transfers from a full unit nearby. Constant rate: roughly, through the night. **2.** e^(−2) = 0.135.

**3.** 1 − P(X ≤ 3) = 1 − 0.857 = 0.143. About 0.143 × 30 = 4 nights a month. **4.** A second team on call, or a plan with a nearby hospital; record the real counts to check the rate.

#### Key terms

| Term | Meaning |
|---|---|
| Poisson distribution | The distribution of the number of rare, independent events in a fixed time or space |
| Rate (λ) | The average number of events in the time or space |
| Constant rate | A rate that does not change over the time |
| Overdispersion | More spread in the counts than the Poisson predicts |
| Cluster | A group of events close together in time or place |
| Approximation | A simpler calculation that gives nearly the same answer |

#### Read at home

- **Section 1:** Counting rare events
- **Section 2:** The Poisson formula
- **Section 4:** Planning with the Poisson
- **Section 5:** A shortcut for the binomial
- **Section 6:** Does it fit? A famous example

#### Check yourself

**1.** Name the three conditions for a Poisson distribution.

*Answer:* Events happen one at a time, independently, and at a constant average rate.

**2.** A ward has on average 0.5 falls a week. Find P(no fall next week) and P(at least one).

*Answer:* P(0) = e^(−0.5) = 0.607. P(at least one) = 1 − 0.607 = 0.393.

**3.** In question 2, what is λ for a 4-week month? What is P(no fall in the month)?

*Answer:* λ = 4 × 0.5 = 2. P(0) = e^(−2) = 0.135.

**4.** A pharmacy sells on average 4 bottles of a rare medicine a week and keeps 7. Find P(it runs out in a week), given P(X ≥ 8) = 0.051.

*Answer:* It runs out if more than 7 are wanted: about 0.05, so in about 1 week in 20.

**5.** A drug has a serious side effect in 1 of 2,000 patients. 4,000 patients take it. Which λ would you use, and what is P(no case)?

*Answer:* λ = 4,000 ÷ 2,000 = 2. P(0) = e^(−2) = 0.135.

**6.** Monthly counts of a disease have a mean of 3 and a variance of 12. Does a Poisson fit? Why?

*Answer:* No. The variance is much larger than the mean, so the cases cluster, perhaps in outbreaks.


## Chapter 8. The normal distribution

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: a healthy man outside the range | Say what you would tell the young man |
| 10–25 | The shape | Draw two bells with the same mean and different SDs |
| 25–40 | The 68–95–99.7 rule | Give the ranges for N(150, 10) |
| 40–60 | z-scores | Find the share below 135 and above 165 |
| 60–70 | Break | Rest |
| 70–80 | From a share to a value | Find the value below which 2.5% of men lie |
| 80–95 | Reference ranges | Explain the result of the young man in two sentences |
| 95–105 | Growth z-scores | Name the problem for three z-scores |
| 105–110 | Is it normal? | Say whether stays of mean 4 and SD 5 can be normal |
| 110–120 | Class activity: birth weights | Do the four tasks in groups |

#### Opening case

A laboratory gives a reference range of 130 to 170 g/L for the haemoglobin of adult men. A healthy young man has a result of 128 g/L, and he is told that he is "abnormal". He is worried, eats well and feels fine. His brother asks: "How can a healthy man be outside the normal range?"

**Discuss:** How do you think the range was made? Should every healthy person fall inside it?

### Section 1. The shape

#### A healthy man outside the range is not ill

- **Range:** 130 to 170 g/L
- **His result:** 128 g/L

#### The bell is set by its mean and SD

![The normal distribution. A bell curve of the haemoglobin of healthy men, normal with mean 150 and SD 10 grams per litre, with a scale from 120 to 180. The central band from 140 to 160, within 1 SD, holds 68 percent; within 2 SD, 130 to 170, 95 percent; within 3 SD, 120 to 180, 99.7 percent.](../../../img/st08-normal.svg)

- 68% within 1 SD
- 95% within 2 SD
- 99.7% within 3 SD

### Your turn: The shape

Draw two bells with the same mean and different SDs.

*5 minutes*

### Section 2. The 68–95–99.7 rule

#### For any normal distribution

| Within | Share of values |
| --- | --- |
| 1 SD of the mean | about 68% |
| 2 SD of the mean | about 95% (exactly 1.96 SD) |
| 3 SD of the mean | about 99.7% |

#### The 68–95–99.7 rule

Worked example. In a population of healthy men (invented), haemoglobin is N(150, 10) g/L.

- About 68% of men are between 140 and 160 g/L.
- About 95% are between 130 and 170 g/L.
- About 99.7% are between 120 and 180 g/L.
- Because the curve is symmetric, about 2.5% are below 130 g/L, and 2.5% are above 170.

### Your turn: The 68–95–99.7 rule

Give the ranges for N(150, 10).

*5 minutes*

### Section 3. z-scores

#### z = (value − mean) ÷ SD

- **135 g/L:** z = −1.5
- **Share below 130:** 0.023
- **Share between 140 and 165:** 0.774

#### z-scores (1 of 3)

A **z-score** says how many SDs a value is above or below the mean.

**z = (value − mean) ÷ SD**

Example. A man has 135 g/L. z = (135 − 150) ÷ 10 = **−1.5**. He is 1.5 SDs below the mean.

z-scores allow us to compare values on different scales. The **standard normal** distribution is N(0, 1): every normal value becomes a z-score from it.

**Part of the table of the standard normal.** It gives the share of values **below** z.

#### z-scores (2 of 3)

For a negative z, use symmetry: the share below −z = 1 − the share below z.

#### Worked examples with N(150, 10)

| Question | z | Calculation | Answer |
| --- | --- | --- | --- |
| Share below 130 | −2.0 | 1 − 0.977 | 0.023 |
| Share below 135 | −1.5 | 1 − 0.933 | 0.067 |
| Share above 165 | 1.5 | 1 − 0.933 | 0.067 |
| Share between 140 and 165 | −1 and 1.5 | 0.933 − (1 − 0.841) | 0.774 |

#### z-scores (3 of 3)

**In a spreadsheet.** =NORM.DIST(130;150;10;1) gives 0.0228, the share below 130. =NORM.S.DIST(−2;1) gives the same for a z-score.

### Your turn: z-scores

Find the share below 135 and above 165.

*7 minutes*

### Section 4. From a share to a value

#### From a share to a value

Sometimes we know the share and want the value.

Example. Below which haemoglobin are the lowest 10% of these men? The z with 0.10 below it is −1.28. Value = mean + z × SD = 150 + (−1.28 × 10) = **137.2 g/L**.

In a spreadsheet: =NORM.INV(0.1;150;10) gives 137.2.

### Your turn: From a share to a value

Find the value below which 2.5% of men lie.

*3.5 minutes*

### Section 5. Reference ranges

#### 5% of healthy people fall outside a reference range

![Reference range. A bell curve of healthy men with the middle 95 percent shaded, from 130 to 170 grams per litre, mean plus or minus 1.96 SD: the reference range. The two tails, below 130 and above 170, each hold 2.5 percent of healthy people. Outside the range is not the same as ill; look at the whole person.](../../../img/st08-reference.svg)

- Mean ± 1.96 SD
- **20 tests:** only 36% of healthy people have all inside
- Use your own laboratory's range

#### Reference ranges

A **reference range** (often called "the normal range") is usually made by measuring many healthy people and taking the middle **95%**: mean ± 1.96 SD.

For N(150, 10): 150 − 1.96 × 10 = **130.4** and 150 + 1.96 × 10 = **169.6**. So the range is about 130 to 170 g/L.

**Back to the opening case.** By its design, **5% of healthy people fall outside a reference range**: 2.5% below and 2.5% above. A result of 128 g/L in a healthy, well man may be one of these.

### Your turn: Reference ranges

Explain the result of the young man in two sentences.

*5 minutes*

### Section 6. Growth z-scores

#### Growth z-scores find wasting and stunting

- **Below −2:** wasting or stunting
- **Below −3:** severe
- Use WHO tables or software

#### Growth z-scores (1 of 3)

The WHO Child Growth Standards (2006) describe how healthy children grow, from children in six countries who were breastfed and well cared for.

#### Growth z-scores (2 of 3)

| Measure | Below −2 | Below −3 |
| --- | --- | --- |
| Weight-for-height | Wasting | Severe wasting |
| Height-for-age | Stunting | Severe stunting |
| Weight-for-age | Underweight | Severe underweight |

#### Growth z-scores (3 of 3)

Example. A child's weight-for-height z-score is −2.4. The child is below −2 but not below −3: **moderate wasting**.

WHO uses tables and software for these z-scores, because growth data are not exactly normal; do not calculate them by hand from a mean and an SD.

Below −2 SD lies about 2.3% of a healthy population. When many more children than this are below −2 in a district, the district has a problem of nutrition.

### Your turn: Growth z-scores

Name the problem for three z-scores.

*3.5 minutes*

### Section 7. Is it normal?

#### Is it normal? (1 of 2)

Many health data are not normal: lengths of stay, incomes, the number of visits, the viral load. Before using methods that assume normality, check:

1. **Histogram:** is it roughly a symmetric bell?
2. **Mean and median:** are they close? A mean much higher than the median shows a skew to the right.
3. **Mean and SD:** for a value that cannot be below 0, if the mean is less than about 2 SDs, the data cannot be normal. A mean stay of 5 days with an SD of 6 days is skewed.
4. **A normal plot** (Q–Q plot): the points lie close to a straight line if the data are normal. Free programs such as jamovi draw it.

#### Is it normal? (2 of 2)

**Skewed data** can often be made more normal by taking the logarithm of each value. Or we use methods that do not assume normality (chapter 12).

### Your turn: Is it normal?

Say whether stays of mean 4 and SD 5 can be normal.

*3 minutes*

### Your turn: Class activity: birth weights

Do the four tasks in groups.

*3.5 minutes*

#### Common errors

- Forgetting to change a value into a z-score before using the table.
- Using the share below when the question asks for the share above.
- Calling every result outside the reference range a disease.
- Using a range from another laboratory or another group of people.
- Assuming normality for skewed data such as lengths of stay.

#### Class activity

**Time:** 15 minutes

Work in groups of three. In a large hospital, the birth weight of babies born at term is roughly N(3,200, 500) g (invented).  
1. What share of term babies weigh less than 2,500 g? (z = −1.4; share below 1.4 is 0.919.)  
2. Between which weights do the middle 95% of babies lie?  
3. A baby weighs 4,500 g. What is the z-score? Is the baby unusual?  
4. Why is the cut-off of 2,500 g for "low birth weight" not the same as "below the reference range"?  

#### Class activity: answers

Possible answers: **1.** 1 − 0.919 = 0.081, about 8%. **2.** 3,200 ± 1.96 × 500 = 2,220 to 4,180 g. **3.** z = (4,500 − 3,200) ÷ 500 = 2.6. Yes: above the range, very few babies (less than 1%) are this heavy.

Check the mother for diabetes. **4.** 2,500 g is a clinical cut-off, chosen because babies below it have more illness and death. It is the same for every place. A reference range is the middle 95% of one population.

#### Key terms

| Term | Meaning |
|---|---|
| Normal distribution | A symmetric bell-shaped distribution set by its mean and SD |
| z-score | The number of SDs a value is above or below the mean |
| Standard normal | The normal distribution with mean 0 and SD 1 |
| Reference range | The range of the middle 95% of healthy people |
| Clinical cut-off | A limit set by the risk of harm, not by the spread of healthy values |
| Wasting | Low weight for height (below −2 z-scores) |
| Stunting | Low height for age (below −2 z-scores) |
| Skew | A long tail on one side |

#### Read at home

- **Section 1:** The shape
- **Section 3:** z-scores
- **Section 5:** Reference ranges
- **Section 6:** Growth z-scores

#### Check yourself

**1.** Adult height in a group is N(165, 7) cm. What share is taller than 179 cm?

*Answer:* 179 is 2 SDs above the mean, so about 2.5% (more exactly 2.3%).

**2.** In question 1, between which heights do about 68% of adults lie?

*Answer:* 158 to 172 cm.

**3.** Find the z-score of a height of 154 cm, and the share below it (share below 1.6 is 0.945).

*Answer:* z = (154 − 165) ÷ 7 = −1.57, about −1.6. Share below about 1 − 0.945 = 0.055, about 5.5%.

**4.** A healthy woman has 12 independent blood tests. What is the probability that at least one is outside its 95% range?

*Answer:* 1 − 0.95¹² = 1 − 0.54 = 0.46.

**5.** A child's height-for-age z-score is −3.2. What does this mean?

*Answer:* Severe stunting: the child is much shorter than healthy children of the same age and sex.

**6.** The mean hospital stay is 4 days with an SD of 5 days. Can stays be normal? Why?

*Answer:* No. Stays cannot be below 0, and the mean is less than one SD above 0, so the data are skewed to the right.


## Chapter 9. Sampling and the standard error

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: two samples of 30 | Say what could make the first sample wrong |
| 10–25 | Ways to take a sample | Take a systematic sample of 10 from the list |
| 25–40 | The sampling distribution and the standard error | Calculate the SE for 64 adults |
| 40–50 | The central limit theorem | Say in your own words what the theorem says |
| 50–60 | Class activity: latrines in 40 villages | Do the four tasks in pairs |

#### Opening case

Two students each want to know the average waiting time at a large clinic. One sits at the door on Monday morning and asks the first 30 patients. The other uses the register of the whole month, picks 30 patients by random numbers, and finds their times. They get different answers. The first student says: "My sample is as good, it is also 30 people."

**Discuss:** Which sample is more likely to show the true average? Why might the first be wrong?

### Section 1. Ways to take a sample

#### 30 people at the door is not a random sample

- Monday morning may differ
- Random choice leaves only chance error

> **Key point:** Random sampling does not guarantee a perfect sample, but it makes errors due to chance only, and chance can be measured.

#### Four ways to sample at random

![Ways of sampling. Four panels of 36 dots, with the chosen people coloured. Simple random: every person has the same chance. Systematic: every k-th person after a random start, a whole column. Stratified: a random sample from each of three groups. Cluster: two whole groups chosen at random, such as villages. Random choice leaves only chance error, and chance can be measured.](../../../img/st09-methods.svg)

- Simple random, systematic
- Stratified, cluster
- Convenience samples are usually biased

> **Key point:** In a random sample, the choice does not depend on anything about the person.

#### Ways to take a sample

| Method | How | Good for | Watch for |
| --- | --- | --- | --- |
| Simple random | Every person has the same chance; use random numbers | Small, listed populations | Needs a full list (a sampling frame) |
| Systematic | Take every k-th person from a list, after a random start | Registers, queues | A pattern in the list, for example every 7th day is a Sunday |
| Stratified | Divide into groups (strata) such as districts or ages; take a random sample from each | Making sure small groups are included | Needs the group of each person |
| Cluster | Choose random groups such as villages, then measure people in them | Large areas without a full list | People in one cluster are alike, so more are needed |
| Convenience | Whoever is easy to reach | Pilot tests only | Usually biased |

### Your turn: Ways to take a sample

Take a systematic sample of 10 from the list.

*5 minutes*

### Section 2. The sampling distribution

### Section 3. The standard error

#### SE = SD ÷ √n

- **SD 15:** n 25 gives 3.0; n 100 gives 1.5
- Four times the sample halves the SE
- SD describes people; SE describes an estimate

#### The standard error (1 of 3)

The **standard error (SE)** is the standard deviation of the sampling distribution. It tells us how much a sample statistic varies from sample to sample.

**Standard error of a mean:** SE = SD ÷ √n

#### The standard error (2 of 3)

| Sample size n | SE |
| --- | --- |
| 25 | 15 ÷ 5 = 3.0 |
| 100 | 15 ÷ 10 = 1.5 |
| 400 | 15 ÷ 20 = 0.75 |

#### The standard error (3 of 3)

To halve the SE, we need **four times** as many people.

**Standard error of a proportion:** SE = √(p × (1 − p) ÷ n)

Example. 300 of 400 children are vaccinated, p = 0.75. SE = √(0.75 × 0.25 ÷ 400) = √0.000469 = **0.0217**, about 2 percentage points.

**SD or SE?** The SD describes how much **people** differ. The SE describes how precise an **estimate** is. Report the SD to describe a group, and the SE (or better, a confidence interval) to show how sure we are of the mean.

### Your turn: The sampling distribution and the standard error

Calculate the SE for 64 adults.

*5 minutes*

### Section 4. The central limit theorem

#### Sample means are close to normal

![Central limit theorem. Three histograms from a simulation. Left, the hospital stays of individual people, strongly skewed, mean 5.0 days, SD 4.0. Middle, the means of 1,000 samples of 5 people, less skewed, SD 1.79. Right, the means of samples of 30, close to a normal bell, SD 0.74. Means centre on the true mean, and their SD equals the SD divided by the square root of n.](../../../img/st09-clt.svg)

- Even when people are skewed
- Spread of means = SD ÷ √n

> **Key point:** The means centre on the true mean, their spread matches SD ÷ √n, and with 30 people their distribution is close to a bell.

### Your turn: The central limit theorem

Say in your own words what the theorem says.

*3.5 minutes*

### Your turn: Class activity: latrines in 40 villages

Do the four tasks in pairs.

*3.5 minutes*

#### Common errors

- Thinking that a large sample cannot be biased.
- Confusing the SD with the SE.
- Using cluster sampling but calculating the SE as for simple random sampling. It is too small.
- Choosing "random" people by walking around, which is not random.

#### Key terms

| Term | Meaning |
|---|---|
| Sampling frame | The list from which a sample is taken |
| Random sample | A sample chosen by chance |
| Stratified sample | Random samples from each group |
| Cluster sample | A sample of whole groups, such as villages |
| Sampling distribution | The distribution of a statistic over many samples |
| Standard error | The SD of a statistic over many samples |
| Central limit theorem | Means of large samples are close to normal |

#### Read at home

- **Section 1:** Ways to take a sample
- **Section 2:** The sampling distribution
- **Section 3:** The standard error
- **Section 4:** The central limit theorem
- **Class activity:** solve it at home and compare with the answers in the notes

#### Check yourself

**1.** Name one strength and one weakness of systematic sampling.

*Answer:* Strength: easy with a register or a queue. Weakness: biased if the list has a pattern that matches the step.

**2.** A sample of 64 adults has a mean blood pressure of 128 mmHg with an SD of 16. Calculate the SE.

*Answer:* 16 ÷ √64 = 16 ÷ 8 = 2 mmHg.

**3.** How many adults would give an SE of 1 mmHg?

*Answer:* 16 ÷ √n = 1, so √n = 16 and n = 256.

**4.** 45 of 150 nurses report back pain. Calculate p and its SE.

*Answer:* p = 0.30; SE = √(0.30 × 0.70 ÷ 150) = √0.0014 = 0.037.

**5.** Explain the difference between SD and SE in one sentence each.

*Answer:* SD: how much people differ from each other. SE: how much a sample mean would differ from sample to sample.

**6.** State the central limit theorem in your own words.

*Answer:* When samples are large, their means have a roughly normal distribution around the true mean, even if the values themselves are not normal.


## Chapter 10. Confidence intervals

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: 75% against a target of 80% | Choose one opinion and keep it for later |
| 10–20 | What a confidence interval is | Say what a 95% CI means and does not mean |
| 20–35 | CI for a mean and for a proportion | Calculate the interval for 64 adults |
| 35–40 | What changes the width | Say what happens when the sample is four times larger |
| 40–50 | How large a sample? | Find n for a margin of 4 points |
| 50–60 | Class activity: hand washing | Do the three tasks in pairs |

#### Opening case

A survey of 400 children finds that 75% are fully vaccinated. The district target is 80%. The district officer says: "We missed the target." The survey team says: "The true coverage may still be 80%." A third person says: "We cannot know anything from a sample."

**Discuss:** Who is closest to right? How sure can we be about the true coverage?

### Section 1. What a confidence interval is

#### 75% with 400 children: is the target of 80% still possible?

- **Point estimate:** 75%
- How sure are we?

> **Key point:** A single number from a sample, such as 75%, is a point estimate.

#### About 19 in 20 intervals contain the true value

![Many confidence intervals. Twenty horizontal lines, each a 95 percent confidence interval for vaccination coverage from a different random sample of 400 children, with a dashed vertical line at the true value of 0.75. Almost all the intervals cross the true value; one, in red, misses it. About 19 in 20 intervals contain the true value.](../../../img/st10-intervals.svg)

- The 95% describes the method
- It is not where 95% of people are

> **Key point:** A confidence interval (CI) gives a range of values that are reasonable for the true value, with the level of confidence.

#### What a confidence interval is

A single number from a sample, such as 75%, is a **point estimate**. It is almost never exactly the true value.

A **confidence interval (CI)** gives a range of values that are reasonable for the true value, with the level of confidence.

**A 95% CI:** if we took many random samples and made a 95% CI from each, about 95 of every 100 intervals would contain the true value.

**What it does not mean:** it does not mean that 95% of people have values in the range. That would be a reference range (chapter 8).

And for one interval already made, the true value is either in it or not; the 95% describes the method.

### Your turn: What a confidence interval is

Say what a 95% CI means and does not mean.

*3.5 minutes*

### Section 2. CI for a mean

#### CI for a mean

| Degrees of freedom | 4 | 9 | 19 | 29 | 99 | very large |
| --- | --- | --- | --- | --- | --- | --- |
| t for a 95% CI | 2.776 | 2.262 | 2.093 | 2.045 | 1.984 | 1.960 |

### Section 3. CI for a proportion

#### CI = estimate ± 1.96 × SE

- **Haemoglobin:** 112 ± 2.9 = 109.1 to 114.9
- **Coverage:** 0.75 ± 0.042 = 0.71 to 0.79
- **Small samples:** use t

### Your turn: CI for a mean and for a proportion

Calculate the interval for 64 adults.

*5 minutes*

### Section 4. What changes the width

#### What changes the width

| Change | Effect on the width |
| --- | --- |
| Larger sample | Narrower: width shrinks with √n, so 4 times the sample halves the width |
| More spread (larger SD) | Wider |
| Higher confidence (99% instead of 95%) | Wider: the multiplier is 2.58 instead of 1.96 |
| Cluster sampling | Wider than the simple formula shows |

### Your turn: What changes the width

Say what happens when the sample is four times larger.

*3 minutes*

### Section 5. How large a sample?

#### Plan the sample size before you start

- **p 0.5, margin 5 points:** 385
- **Margin 3 points:** 1,068
- Always round up

### Your turn: How large a sample?

Find n for a margin of 4 points.

*3.5 minutes*

### Your turn: Class activity: hand washing

Do the three tasks in pairs.

*3.5 minutes*

#### Common errors

- Saying "95% of people are in the confidence interval".
- Using the SD instead of the SE in the formula.
- Using 1.96 for a very small sample instead of t.
- Rounding a sample size down.
- Thinking that a narrow interval proves that the study was well done.

#### Key terms

| Term | Meaning |
|---|---|
| Point estimate | One value from a sample that estimates the true value |
| Confidence interval | A range of reasonable values for the true value |
| Margin of error | Half the width of a confidence interval |
| t distribution | A distribution like the normal, but wider, used for small samples |
| Degrees of freedom | A number linked with the sample size, here n − 1 |
| Precision | How narrow an estimate's interval is |
| Sample size | The number of people needed in a study |

#### Read at home

- **Section 2:** CI for a mean
- **Section 3:** CI for a proportion
- **Section 4:** What changes the width
- **Section 5:** How large a sample?
- **Class activity:** solve it at home and compare with the answers in the notes

#### Check yourself

**1.** A sample of 64 adults has a mean cholesterol of 5.2 mmol/L, SD 0.8. Find the 95% CI.

*Answer:* SE = 0.8 ÷ 8 = 0.1. 1.96 × 0.1 = 0.196. CI = 5.00 to 5.40 mmol/L.

**2.** A sample of 5 nurses has a mean sleep of 6.0 hours, SD 1.0. Find the 95% CI with t.

*Answer:* SE = 1.0 ÷ √5 = 0.447. t (4 degrees of freedom) = 2.776. 2.776 × 0.447 = 1.24. CI = 4.8 to 7.2 hours.

**3.** 120 of 300 patients are satisfied. Find the 95% CI for the proportion.

*Answer:* p = 0.40; SE = √(0.40 × 0.60 ÷ 300) = 0.0283; 1.96 × 0.0283 = 0.055; CI = 0.345 to 0.455.

**4.** A report says: "Mean age 34 years (95% CI 31 to 37)." A reader says that 95% of the people were between 31 and 37. Correct the reader.

*Answer:* The interval is for the mean age of the population, not for the ages of people. People's ages are much more spread.

**5.** How many households are needed to estimate a proportion within 5 points, with no idea of p?

*Answer:* 385.

**6.** Name two things that make a confidence interval narrower.

*Answer:* Any two: a larger sample; less spread; a lower level of confidence.


## Chapter 11. Testing a hypothesis

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: the new dressing | Say "it works" or "luck", and why |
| 10–25 | The logic of a test | Write H₀ and H₁ for two questions |
| 25–45 | A test for one proportion | Calculate z and p for 56 of 100 |
| 45–55 | What the p-value means | Correct three wrong sentences about p-values |
| 55–65 | Break | Rest |
| 65–80 | Two kinds of error | Give one example of each error for a new drug |
| 80–90 | Tests and confidence intervals | Say whether a CI of 0.48 to 0.70 gives p below 0.05 |
| 90–100 | Significant is not the same as important | Say which study you would trust and why |
| 100–115 | Class activity: free transport for births | Do the five tasks in groups |
| 115–120 | Check and close | Answer alone, then compare with a partner |

#### Opening case

A clinic tries a new way to dress leg ulcers. With the old way, about 50% of ulcers healed in four weeks. Of the first 100 patients with the new way, 62 healed. The nurse in charge says: "62% is better than 50%. The new way works." A colleague says: "Maybe we were just lucky with these 100 patients."

**Discuss:** How could you decide between "it works" and "luck"? What would convince you?

### Section 1. The logic of a test

#### 62 of 100 healed: real, or luck?

- **Old way:** 50%
- **New way:** 62%

#### A test assumes "no change" until the evidence is strong

- **H₀:** the dressing heals 50%
- **H₁:** it heals a different share
- **p-value:** how surprising the data are if H₀ is true

#### The logic of a test (1 of 2)

A test of a hypothesis works like a trial in a court: we assume innocence until the evidence is strong.

1. **Null hypothesis (H₀):** nothing has changed. The new dressing heals 50%, like the old one.
2. **Alternative hypothesis (H₁):** something has changed. The new dressing heals a different share than 50%.
3. **Collect data,** and calculate how far the result is from what H₀ expects.
4. **P-value:** if H₀ were true, how likely is a result at least as far from the expected value as ours?
5. **Decide:** a small p-value means the data would be surprising if H₀ were true, so we have evidence against H₀.

#### The logic of a test (2 of 2)

We usually test **two-sided**: H₁ allows a change in either direction. A new treatment could also be worse.

### Your turn: The logic of a test

Write H₀ and H₁ for two questions.

*5 minutes*

### Section 2. A test for one proportion

#### z = 2.4 gives p = 0.016

![The p-value. A bell curve of the z-score if the null hypothesis is true; z is usually near 0. The result, 62 of 100 healed against an expected 50 percent, gives z = 2.4. The two tails beyond minus 2.4 and plus 2.4 are shaded, each about 0.008, so the p-value is 0.016.](../../../img/st11-pvalue.svg)

- **SE under H₀:** √(0.25 ÷ 100) = 0.05
- **56 of 100:** z = 1.2, p = 0.23

#### A test for one proportion (1 of 2)

Worked example: the opening case. H₀: p = 0.50. n = 100. Observed 62 of 100 = 0.62.

1. If H₀ is true, the SE of the proportion is √(0.50 × 0.50 ÷ 100) = **0.05**.
2. The test statistic is z = (0.62 − 0.50) ÷ 0.05 = **2.4**.
3. The share of the normal curve beyond ±2.4 is 2 × (1 − 0.9918) = **0.016**.

#### A test for one proportion (2 of 2)

**p = 0.016.** If the new dressing were no better than the old, a result as far as 62 (or 38) of 100 would happen only about 16 times in 1,000 groups of 100. This is good evidence against H₀.

An exact binomial calculation (chapter 6) gives p = 0.021. The normal method is a shortcut for large samples.

**If only 56 had healed:** z = (0.56 − 0.50) ÷ 0.05 = 1.2, and p = **0.23**. A result like this happens often by chance. It is **not** evidence that the dressing works.

### Your turn: A test for one proportion

Calculate z and p for 56 of 100.

*7 minutes*

### Section 3. What the p-value means

#### What the p-value means (1 of 2)

**The p-value is:** the probability of data as extreme as ours, **if H₀ were true**.

#### The p-value is not

- The probability that H₀ is true
- The probability that the result happened "by chance"
- A measure of how large or important the effect is.

#### What the p-value means (2 of 2)

Its main points: a p-value alone does not measure the size of an effect or the truth of a hypothesis; decisions should not rest only on whether p passes 0.05; report the full results honestly.

**The 5% level.** Many studies call a result **statistically significant** when p < 0.05. This level, called α (alpha), is a convention, not a law of nature. p = 0.049 and p = 0.051 are almost the same evidence.

Report the exact p-value.

### Your turn: What the p-value means

Correct three wrong sentences about p-values.

*3.5 minutes*

### Section 4. Two kinds of error

#### Two kinds of error

- **Type I:** a false alarm
- **Type II:** a missed effect
- Power grows with the sample size

> **Key point:** Good studies plan their size before they start, usually for a power of 80% or 90%.

#### Two kinds of error (1 of 4)

|  | H₀ is really true | H₀ is really false |
| --- | --- | --- |
| We reject H₀ | Type I error (false alarm). Probability α | Correct |
| We do not reject H₀ | Correct | Type II error (missed effect). Probability β |

#### Two kinds of error (2 of 4)

A **type I error** says a treatment works when it does not. Patients may get a useless treatment.

A **type II error** misses a treatment that works. Patients may lose a good one.

**Power** = 1 − β: the probability that a study finds a real effect. It depends on the size of the effect, the spread, α and above all the **sample size**.

#### Two kinds of error (3 of 4)

Example. Suppose the new dressing really heals 62%. With α = 0.05, the power to find this difference from 50% is about:

| Patients | 50 | 100 | 200 | 400 |
| --- | --- | --- | --- | --- |
| Power | 0.39 | 0.67 | 0.93 | almost 1.00 |

#### Two kinds of error (4 of 4)

A study of 50 patients would miss this real benefit more often than it found it. Good studies plan their size **before** they start, usually for a power of 80% or 90%.

**Many tests, many false alarms.** If you do 20 tests where H₀ is true, each at α = 0.05, the probability of at least one "significant" result is 1 − 0.95²⁰ = **0.64**.

### Your turn: Two kinds of error

Give one example of each error for a new drug.

*5 minutes*

### Section 5. Tests and confidence intervals

#### Tests and confidence intervals

A 95% confidence interval and a test at the 5% level agree. If the 95% CI does **not** contain the value of H₀, then p < 0.05.

For the opening case: 95% CI for the healing rate = 0.62 ± 1.96 × √(0.62 × 0.38 ÷ 100) = 0.62 ± 0.095 = **0.525 to 0.715**. The interval does not contain 0.50, which matches p = 0.016.

It also shows the size: the new dressing may heal between about 53% and 72%.

**Report the interval, not only the p-value.** The interval shows both the evidence and the size of the effect.

### Your turn: Tests and confidence intervals

Say whether a CI of 0.48 to 0.70 gives p below 0.05.

*3.5 minutes*

### Section 6. Significant is not the same as important

#### Significant is not the same as important

![Significance and importance. Four 95 percent confidence intervals for a fall in blood pressure, with a line at no effect, 0, and a dashed line at the smallest change that matters, 5 millimetres of mercury. A huge study shows a fall from 0.6 to 1.4: real but tiny. A small study shows 3 to 13: may be important, but not sure. A third shows 6 to 12: clear and important. A fourth shows minus 1 to 2: probably no effect that matters.](../../../img/st11-importance.svg)

- Report the size and its interval
- Ask whether the size matters to patients

> **Key point:** Clinical importance says that it is large enough to matter to patients.

#### Significant is not the same as important (1 of 2)

Statistical significance says that an effect is probably not zero. Clinical importance says that it is large enough to matter to patients.

A trial with 20,000 people in each group finds that a tablet lowers blood pressure by **1 mmHg**. With an SD of 15 mmHg, p is far below 0.001. The effect is real but too small to matter for most patients.

#### Significant is not the same as important (2 of 2)

A trial with 20 people finds that an exercise program lowers blood pressure by 10 mmHg, with p = 0.08. The effect may be important, but the study is too small to be sure. It needs a larger study, not dismissal.

**Ask always:** how large is the effect, what is its confidence interval, and does that size matter to the patient?

### Your turn: Significant is not the same as important

Say which study you would trust and why.

*3.5 minutes*

### Your turn: Class activity: free transport for births

Do the five tasks in groups.

*5 minutes*

#### Common errors

- Saying that p = 0.03 means "a 3% chance that the treatment does not work".
- Saying that p > 0.05 proves that there is no effect.
- Calling a tiny effect important because p is small.
- Choosing a one-sided test after seeing the data, to make p smaller.
- Doing many tests and reporting only the significant ones.

#### Class activity

**Time:** 15 minutes

Work in groups of three. In a region, 60% of women give birth in a health facility (invented). After a program of free transport, a survey of 100 recent mothers finds that 70 gave birth in a facility.  
1. Write H₀ and H₁.  
2. Calculate the SE under H₀, the z-score and the p-value. (The share beyond ±2.04 is 0.041.)  
3. Calculate the 95% CI for the new proportion.  
4. Write a conclusion of two sentences for the program manager, with the size of the change.  
5. Give one reason why the program might not be the cause of the rise.  

#### Class activity: answers

Possible answers: **1.** H₀: p = 0.60. H₁: p ≠ 0.60. **2.** SE = √(0.60 × 0.40 ÷ 100) = 0.049; z = (0.70 − 0.60) ÷ 0.049 = 2.04; p = 0.041. **3.** 0.70 ± 1.96 × √(0.70 × 0.30 ÷ 100) = 0.70 ± 0.090 = 0.61 to 0.79.

**4.** "The share of facility births in the survey was 70%, compared with 60% before (p = 0.04).

The true share is probably between 61% and 79%." **5.** Other changes at the same time, for example a new clinic or a change in the survey method; no comparison area without the program.

#### Key terms

| Term | Meaning |
|---|---|
| Null hypothesis | The claim that there is no change or no difference |
| Alternative hypothesis | The claim that there is a change or difference |
| p-value | The probability of data as extreme as ours if the null hypothesis were true |
| Statistically significant | With a p-value below the chosen level, usually 0.05 |
| Type I error | Rejecting a null hypothesis that is true |
| Type II error | Not rejecting a null hypothesis that is false |
| Power | The probability of finding an effect that is real |
| Two-sided test | A test that looks for a change in either direction |
| Clinical importance | Whether an effect is large enough to matter to patients |

#### Read at home

- **Section 2:** A test for one proportion
- **Section 3:** What the p-value means
- **Section 4:** Two kinds of error

#### Check yourself

**1.** Write H₀ and H₁ for: "Does a new vaccine change the rate of fever after vaccination from 10%?"

*Answer:* H₀: the rate of fever is 10%. H₁: the rate is not 10%.

**2.** A study finds p = 0.20. A student writes: "The treatment does not work." Correct the student.

*Answer:* "The study did not find clear evidence of an effect. It may be too small. Look at the confidence interval."

**3.** In a sample of 400 adults, 45% use a bed net. A program claims 50%. Calculate z and say whether the data agree with the claim (the share beyond ±2.0 is 0.046).

*Answer:* SE = √(0.5 × 0.5 ÷ 400) = 0.025; z = (0.45 − 0.50) ÷ 0.025 = −2.0; p = 0.046. The data are some evidence against the claim of 50%.

**4.** Explain a type I and a type II error with a test for a new drug.

*Answer:* Type I: we conclude the drug works when it does not. Type II: we conclude there is no clear effect when the drug really works.

**5.** Why does a larger study have more power?

*Answer:* The SE is smaller, so a real difference stands out more clearly from chance.

**6.** A 95% CI for a difference in blood pressure is 0.2 to 1.1 mmHg. Is it significant? Is it important?

*Answer:* Significant, because the interval does not include 0. Probably not important: even the largest value, 1.1 mmHg, is a very small change.


## Chapter 12. Comparing groups

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: two ways to teach | Name one reason the groups might differ apart from the method |
| 10–20 | Choosing a test | Choose a test for three studies |
| 20–40 | The t-test for two independent groups | Check the difference and the SE with a calculator |
| 40–55 | The paired t-test | Calculate the mean fall and its SE |
| 55–65 | Break | Rest |
| 65–75 | Three or more groups | Say why three t-tests are a poor idea |
| 75–95 | The chi-square test | Calculate one expected count and one (O − E)² ÷ E |
| 95–100 | When the assumptions fail | Name the rank test for paired data |
| 100–115 | Class activity: which test? | Name the data, design and test for five studies |
| 115–120 | Check and close | Answer alone, then compare with a partner |

#### Opening case

A school of nursing tries two ways to teach drug calculations. Eight students learn in a lecture; eight others learn in small groups. In a test out of 15, the lecture group has a mean of 7.0 and the small-group class a mean of 9.75. The head of the school asks: "Is this a real difference, or could it happen with any two groups of eight?"

**Discuss:** What would make you believe the difference is real? What else would you want to know about the students?

### Section 1. Choosing a test

#### 9.75 against 7.0: a real difference?

- 8 students in each group
- Were the groups chosen at random?

#### Choose the test from the data and the design

![Choosing a test. A decision tree. For a numerical outcome: two groups, the t-test, or Mann-Whitney; the same people twice, the paired t-test, or Wilcoxon; three or more groups, ANOVA, or Kruskal-Wallis. For a categorical outcome with counts: expected counts of 5 or more, the chi-square test; small counts, Fisher exact test. The tests in brackets are rank tests for skewed or ordinal data.](../../../img/st12-choose.svg)

- **Numerical:** t-tests, ANOVA
- **Counts:** chi-square, Fisher
- **Skewed or ordinal:** rank tests

#### Choosing a test

| Question | Data | Design | Test |
| --- | --- | --- | --- |
| Are two means different? | Numerical, roughly normal | Two separate groups | t-test for two independent groups |
| Has a mean changed? | Numerical, differences roughly normal | The same people measured twice | Paired t-test |
| Are three or more means different? | Numerical, roughly normal | Three or more groups | Analysis of variance (ANOVA) |
| Are two or more proportions different? | Categorical | Groups in a table | Chi-square test (or Fisher's exact test for small numbers) |
| Same questions, data skewed or ordinal | Numerical or ordinal | Two groups / paired | Mann–Whitney / Wilcoxon signed-rank |

### Your turn: Choosing a test

Choose a test for three studies.

*3.5 minutes*

### Section 2. The t-test for two independent groups

#### Two groups: t = 2.75 ÷ 0.648 = 4.24

- p = 0.0008
- Difference 2.75, 95% CI 1.4 to 4.1
- T.TEST(range;range;2;2)

> **Key point:** If the stronger students chose the small groups, the test cannot separate the method from the students.

#### The t-test for two independent groups (1 of 4)

Worked example: the opening case.

|  | n | Scores | Mean | SD |
| --- | --- | --- | --- | --- |
| Lecture | 8 | 6, 8, 5, 7, 9, 6, 7, 8 | 7.00 | 1.31 |
| Small groups | 8 | 9, 10, 8, 11, 9, 12, 10, 9 | 9.75 | 1.28 |

#### The t-test for two independent groups (2 of 4)

H₀: the two methods give the same mean score.

1. Difference in means: 9.75 − 7.00 = **2.75**.
2. **Pooled SD**, because the SDs are similar: √((7 × 1.714 + 7 × 1.643) ÷ 14) = √1.679 = **1.30**.
3. SE of the difference: 1.30 × √(1/8 + 1/8) = 1.30 × 0.5 = **0.65**.
4. T = 2.75 ÷ 0.648 = **4.24**, with 8 + 8 − 2 = 14 degrees of freedom.
5. P = **0.0008**.
6. 95% CI for the difference: 2.75 ± 2.145 × 0.648 = **1.36 to 4.14** points.

#### The t-test for two independent groups (3 of 4)

**Conclusion.** The small-group students scored on average 2.75 points higher (95% CI 1.4 to 4.1; p < 0.001). If the methods were equal, a difference this large would be very rare.

But the groups were small, and we must ask whether the students were chosen at random. If the stronger students chose the small groups, the test cannot separate the method from the students.

#### The t-test for two independent groups (4 of 4)

**In a spreadsheet.** =T.TEST(A1:A8;B1:B8;2;2) gives the p-value: 2 for two-sided, the last 2 for two independent groups with equal spread. Use 3 if the spreads are very different (Welch's test).

**Assumptions:** the two groups are independent; each is roughly normal (or large); for the pooled version, the SDs are similar.

### Your turn: The t-test for two independent groups

Check the difference and the SE with a calculator.

*7 minutes*

### Section 3. The paired t-test

#### Paired data: analyse the differences

- Mean fall 7.2 mmHg, SE 0.975
- t = 7.38, 95% CI 5.0 to 9.4
- No comparison group: beware regression to the mean

#### The paired t-test (1 of 2)

1. Mean fall = 72 ÷ 10 = **7.2 mmHg**; SD of the falls = **3.08**.
2. SE = 3.08 ÷ √10 = **0.975**.
3. T = 7.2 ÷ 0.975 = **7.38**, with 9 degrees of freedom. p < 0.0001.
4. 95% CI: 7.2 ± 2.262 × 0.975 = **5.0 to 9.4 mmHg**.

#### The paired t-test (2 of 2)

**But:** without a comparison group, the fall may be due to other things: the patients were chosen when their pressure was high and it would fall a little anyway (**regression to the mean**, chapter 13), they felt calmer on the second visit, or the season changed.

In a spreadsheet: =T.TEST(A1:A10;B1:B10;2;1). The 1 means paired.

### Your turn: The paired t-test

Calculate the mean fall and its SE.

*5 minutes*

### Section 4. Three or more groups: analysis of variance

#### Three or more groups: analysis of variance (1 of 2)

Doing many t-tests between pairs of groups raises the chance of a false alarm (chapter 11). **One-way analysis of variance (ANOVA)** tests all groups at once.

ANOVA compares the spread **between** the group means with the spread **within** the groups. If the group means differ more than the variation inside groups would explain, the **F statistic** is large and p is small.

#### Three or more groups: analysis of variance (2 of 2)

A program such as jamovi gives F = 7.14, p = 0.009. At least one ward differs from the others. Further tests, planned to control false alarms, show which.

### Your turn: Three or more groups

Say why three t-tests are a poor idea.

*3.5 minutes*

### Section 5. The chi-square test

#### Chi-square compares observed and expected counts

- Expected = row total × column total ÷ total
- χ² = 5.36, p = 0.021
- **Small expected counts:** Fisher's exact test

#### The chi-square test (1 of 2)

1. **Expected counts:** row total × column total ÷ grand total. For "new, infected": 100 × 32 ÷ 200 = **16**. The others: 84, 16 and 84.
2. For each cell, (O − E)² ÷ E: new, infected: (10 − 16)² ÷ 16 = 2.25 new, not infected: (90 − 84)² ÷ 84 = 0.43 old, infected: (22 − 16)² ÷ 16 = 2.25 old, not infected: (78 − 84)² ÷ 84 = 0.43
3. Χ² = 2.25 + 0.43 + 2.25 + 0.43 = **5.36**.
4. Degrees of freedom = (rows − 1) × (columns − 1) = 1. The value for p = 0.05 is 3.84. Our χ² is larger, so p < 0.05. Exactly, **p = 0.021**.

#### The chi-square test (2 of 2)

**Conclusion.** Infection was 10% with the new dressing and 22% with the old (p = 0.02). Because patients were allocated at random, the dressing is the likely reason.

**Small numbers.** The chi-square test needs expected counts of about 5 or more in each cell. If they are smaller, use **Fisher's exact test**.

Many programs also give a version with Yates' correction for 2 × 2 tables, which is a little more cautious: here it gives p = 0.034.

In a spreadsheet: =CHISQ.TEST(observed range; expected range) gives p = 0.021.

### Your turn: The chi-square test

Calculate one expected count and one (O − E)² ÷ E.

*7 minutes*

### Section 6. When the assumptions fail: rank tests

#### When the assumptions fail: rank tests (1 of 2)

| Instead of | Use |
| --- | --- |
| t-test for two independent groups | Mann–Whitney U test (also called the Wilcoxon rank-sum test) |
| Paired t-test | Wilcoxon signed-rank test |
| One-way ANOVA | Kruskal–Wallis test |

#### When the assumptions fail: rank tests (2 of 2)

For the teaching methods, the Mann–Whitney test gives p = 0.003; for the blood pressure, the Wilcoxon signed-rank test gives p = 0.002. Both agree with the t-tests. Rank tests are free in programs such as jamovi and R.

### Your turn: When the assumptions fail

Name the rank test for paired data.

*3 minutes*

### Your turn: Class activity: which test?

Name the data, design and test for five studies.

*5 minutes*

#### Common errors

- Using a t-test for two independent groups on paired data, or the reverse.
- Doing many t-tests instead of one ANOVA.
- Using a chi-square test on percentages instead of counts.
- Using a chi-square test when expected counts are very small.
- Forgetting that a significant difference in a study that was not randomised may be due to differences between the groups.

#### Class activity

**Time:** 15 minutes

Work in groups of three. For each study, name the type of data, the design and the test. Then answer question 6.  
1. The weight of babies at 6 months in two villages, one with a nutrition program.  
2. The pain score (0 to 10) of 15 patients before and after a new way of positioning.  
3. Whether mothers in three districts breastfed only during the first 6 months: yes or no.  
4. The haemoglobin of 20 women before and after 3 months of iron tablets.  
5. The length of stay (very skewed) of patients in two hospitals.  
6. In study 3, district X has 40 of 100 mothers, Y 55 of 100 and Z 25 of 50. Calculate the expected count of "yes" in district X.  

#### Class activity: answers

Possible answers: **1.** Numerical; two independent groups; t-test (Mann–Whitney if skewed). **2.** Ordinal; paired; Wilcoxon signed-rank. **3.** Categorical; three groups; chi-square (2 × 3 table).

**4.** Numerical; paired; paired t-test. **5.** Numerical, skewed; two groups; Mann–Whitney. **6.** Total yes = 120 of 250. Expected in X = 100 × 120 ÷ 250 = 48.

#### Key terms

| Term | Meaning |
|---|---|
| Independent groups | Groups made of different people |
| Paired data | Two measurements on the same person or matched pairs |
| t-test | A test to compare means |
| Analysis of variance | A test to compare three or more means |
| Chi-square test | A test to compare proportions in a table of counts |
| Expected count | The count expected in a cell if there were no difference |
| Assumption | A condition that a test needs to give correct answers |
| Rank test | A test that uses the order of values, not the values |
| Regression to the mean | Very high or low values tend to be closer to the average when measured again |

#### Read at home

- **Section 1:** Choosing a test
- **Section 3:** The paired t-test
- **Section 4:** Three or more groups: analysis of variance
- **Section 5:** The chi-square test
- **Section 6:** When the assumptions fail: rank tests

#### Check yourself

**1.** Which test would you use to compare the mean birth weight of babies of smokers and non-smokers?

*Answer:* A t-test for two independent groups (Mann–Whitney if the weights are clearly skewed).

**2.** In the paired example, why is the paired t-test better than a t-test for two groups?

*Answer:* Each person is compared with themselves, so the large differences between people do not hide the change.

**3.** In a 2 × 2 table, the row totals are 60 and 40 and the column totals are 30 and 70. Find the expected count in the top-left cell.

*Answer:* 60 × 30 ÷ 100 = 18.

**4.** A chi-square test gives χ² = 2.1 with 1 degree of freedom. Is p above or below 0.05?

*Answer:* Above 0.05, because 2.1 is less than 3.84.

**5.** Why should we not do three t-tests to compare three wards?

*Answer:* Each test has a chance of a false alarm, so three tests together raise that chance. ANOVA tests all three together.

**6.** Name the rank test that replaces the paired t-test.

*Answer:* The Wilcoxon signed-rank test.


## Chapter 13. Relationships

#### Plan for this class

| Minutes | Part | What you do |
|---|---|---|
| 0–10 | Opening case: two hospitals | Choose a hospital, then say what you need to know |
| 10–25 | Scatter plots | Describe the plot with three words |
| 25–40 | The correlation coefficient | Say whether r = 0.95 proves that age causes high blood pressure |
| 40–60 | Simple regression | Predict the BP at 48, and say why not at 20 |
| 60–70 | Break | Rest |
| 70–85 | Risk ratio and odds ratio | Say when the OR is close to the RR |
| 85–100 | Confounding | Explain the paradox to a newspaper reader in two sentences |
| 100–105 | Regression to the mean | Give one example from your own ward |
| 105–115 | Class activity: bed nets | Do the four tasks in groups |
| 115–120 | Check and close | Answer alone, then compare with a partner |

#### Opening case

Two hospitals publish their death rates after admission. Hospital A: 4.8%. Hospital B: 12.2%. A newspaper writes: "Hospital B is a dangerous place. Go to A." A doctor at Hospital B says that B is the referral hospital and receives the most severe patients.

**Discuss:** Can the doctor be right? What table would you ask for before choosing a hospital?

### Section 1. Scatter plots

#### 4.8% against 12.2%: which hospital is safer?

- B receives the most severe patients
- Ask for the table by severity

#### Describe a scatter plot with three words

![Scatter plot with a regression line. A scatter plot of age, 30 to 75 years, against systolic blood pressure, 118 to 147 millimetres of mercury, for 10 adults. The dots rise from left to right close to a red line: blood pressure equals 97.9 plus 0.622 times age; r is 0.95 and R squared 0.90. Use the line only inside the range of the data.](../../../img/st13-scatter.svg)

- Direction, form, strength
- r = 0.95
- BP = 97.9 + 0.622 × age

### Your turn: Scatter plots

Describe the plot with three words.

*5 minutes*

### Section 2. The correlation coefficient

#### Correlation is not causation

- r only measures straight lines
- One outlier can change r
- A third variable can cause both

> **Key point:** The Pearson correlation coefficient r measures how close the dots are to a straight line.

#### The correlation coefficient (1 of 2)

The Pearson correlation coefficient r measures how close the dots are to a straight line.

| r | Meaning |
| --- | --- |
| +1 | All dots on a rising line |
| about +0.7 | Strong positive |
| about +0.3 | Weak positive |
| 0 | No straight-line relationship |
| −1 | All dots on a falling line |

#### The correlation coefficient (2 of 2)

For the blood pressure data, **r = 0.95**: a very strong positive relationship.

In a spreadsheet: =CORREL(A1:A10;B1:B10).

#### Three warnings

1. R measures only **straight-line** relationships. A strong curve, such as the risk of death against body weight (high at both ends), can have r near 0.
2. One **outlier** can make r much larger or smaller.
3. **Correlation is not causation.** Two variables can move together because a third causes both (section 5).

### Your turn: The correlation coefficient

Say whether r = 0.95 proves that age causes high blood pressure.

*5 minutes*

### Section 3. Simple regression

#### Simple regression (1 of 4)

A **regression line** predicts y from x:

**y = a + b × x**

B is the **slope**: how much y changes on average when x rises by 1.

A is the **intercept**: the value of y when x = 0.

The line is chosen so that the squared vertical distances of the dots from it are as small as possible: the **least squares** line.

#### Simple regression (2 of 4)

Worked example. For the blood pressure data:

- Mean age = 52.5; mean BP = 130.5
- B = Σ(x − x̄)(y − ȳ) ÷ Σ(x − x̄)² = 1,282.5 ÷ 2,062.5 = **0.622**
- A = ȳ − b × x̄ = 130.5 − 0.622 × 52.5 = **97.9**

#### Simple regression (3 of 4)

**BP = 97.9 + 0.622 × age**

Each extra year of age goes with about 0.6 mmHg higher blood pressure on average, or about 6 mmHg for 10 years.

Prediction. For age 62: 97.9 + 0.622 × 62 = **136.4 mmHg**.

**R²** (r squared) is the share of the variation in y that the line explains. Here R² = 0.95² = **0.90**: age explains about 90% of the variation in these invented data. In real data, it is much lower.

#### Simple regression (4 of 4)

**Do not extrapolate.** For age 20, the line gives 110.3 mmHg. But we have no one below 30, and the relationship may be different in young people. Use the line only within the range of the data.

In a spreadsheet: =SLOPE(), =INTERCEPT() and =RSQ() give b, a and R².

### Your turn: Simple regression

Predict the BP at 48, and say why not at 20.

*7 minutes*

### Section 4. Risk ratio and odds ratio

#### Risk ratio 3.0; odds ratio 3.86

- RR = 0.30 ÷ 0.10
- OR = (30 × 90) ÷ (70 × 10)
- When the disease is common, the OR exaggerates

#### Risk ratio and odds ratio (1 of 4)

For two categorical variables, such as an exposure and a disease, we use a two-by-two table.

|  | Disease | No disease | Total |
| --- | --- | --- | --- |
| Exposed | a = 30 | b = 70 | 100 |
| Not exposed | c = 10 | d = 90 | 100 |

#### Risk ratio and odds ratio (2 of 4)

**Risk ratio (RR)** = risk in the exposed ÷ risk in the not exposed = (30 ÷ 100) ÷ (10 ÷ 100) = 0.30 ÷ 0.10 = **3.0**

**Odds ratio (OR)** = (a × d) ÷ (b × c) = (30 × 90) ÷ (70 × 10) = 2,700 ÷ 700 = **3.86**

The **odds** are the number with the disease divided by the number without: for smokers 30 ÷ 70 = 0.43; for non-smokers 10 ÷ 90 = 0.11.

#### Risk ratio and odds ratio (3 of 4)

|  | Risk ratio | Odds ratio |
| --- | --- | --- |
| Used in | Cohort studies and trials | Case-control studies, and logistic regression |
| Easy to explain | Yes: "three times as likely" | Less: it is about odds |
| When the disease is rare | Almost the same as the OR | Almost the same as the RR |
| When the disease is common | Smaller | Larger, so it can exaggerate |

#### Risk ratio and odds ratio (4 of 4)

**No effect:** RR = 1 or OR = 1. A 95% CI that **includes 1** means that the data are compatible with no effect. Here the 95% CI for the RR is about **1.6 to 5.8**, and for the OR **1.8 to 8.4**: both exclude 1.

### Your turn: Risk ratio and odds ratio

Say when the OR is close to the RR.

*5 minutes*

### Section 5. Confounding

#### Compare like with like

![Simpson's paradox. Bars of death rates in two hospitals. For severe patients, hospital A 20 percent and B 15 percent. For mild patients, both 1 percent. For all patients together, A 4.8 percent and B 12.2 percent. B is better for severe patients but looks worse overall, because 80 percent of its patients are severe. Compare like with like.](../../../img/st13-confounding.svg)

- **Severe:** B better, 15% against 20%
- **All:** B worse, because most of its patients are severe
- Simpson's paradox

> **Key point:** Reversing a comparison when groups are combined is called Simpson's paradox.

#### The opening case with the full table (invented)

|  | Severe: deaths | Mild: deaths | All: deaths |
| --- | --- | --- | --- |
| Hospital A | 40 of 200 = 20% | 8 of 800 = 1% | 48 of 1,000 = 4.8% |
| Hospital B | 120 of 800 = 15% | 2 of 200 = 1% | 122 of 1,000 = 12.2% |

#### Confounding

- For **severe** patients, B is **better** (15% against 20%).
- For **mild** patients, they are the same (1%).
- **Overall**, B looks worse, because 80% of its patients are severe, and only 20% of A's.

#### Ways to deal with confounding

| When | How |
| --- | --- |
| Design | Randomisation (the best), matching, restriction to one group |
| Analysis | Stratified tables, adjusted rates, multiple regression |

### Your turn: Confounding

Explain the paradox to a newspaper reader in two sentences.

*5 minutes*

### Section 6. Regression to the mean

### Your turn: Regression to the mean

Give one example from your own ward.

*3 minutes*

### Your turn: Class activity: bed nets

Do the four tasks in groups.

*3.5 minutes*

#### Common errors

- Saying that a strong correlation proves cause.
- Using r for a curved relationship.
- Predicting outside the range of the data.
- Reading an odds ratio as a risk ratio when the disease is common.
- Comparing crude rates between groups that differ in age or severity.
- Calling a fall after a high first reading the effect of a treatment.

#### Class activity

**Time:** 15 minutes

Work in groups of three. In a study (invented), 200 children under five were followed through the rainy season. 100 slept under a treated bed net and 100 did not.  
1. Calculate the risk in each group and the risk ratio.  
2. Calculate the odds ratio. Why is it further from 1 than the RR?  
3. Families who use nets may also live in better houses. Explain why this could confound the result.  
4. What study design would remove this problem?  

|  | Malaria | No malaria | Total |
| --- | --- | --- | --- |
| Net | 12 | 88 | 100 |
| No net | 30 | 70 | 100 |

#### Class activity: answers

Possible answers: **1.** 12 ÷ 100 = 0.12; 30 ÷ 100 = 0.30; RR = 0.12 ÷ 0.30 = 0.40: children with nets had 60% less risk. **2.** OR = (12 × 70) ÷ (88 × 30) = 840 ÷ 2,640 = 0.32.

Malaria is common here, so the OR exaggerates the effect compared with the RR. **3.** Better houses, with screens and less standing water, lower malaria and go with net use, so part of the effect may be the houses.

**4.** A randomised trial: chance decides which families get nets. Large trials of this kind have been done, and reviews show that treated nets save the lives of children (Pryce and colleagues, Cochrane review, 2018).

#### Key terms

| Term | Meaning |
|---|---|
| Scatter plot | A graph with one dot for each person, for two numerical variables |
| Correlation coefficient | A number from −1 to +1 for the strength of a straight-line relationship |
| Regression line | The line that predicts one variable from another |
| Slope | The change in y for each rise of 1 in x |
| Risk ratio | The risk in the exposed divided by the risk in the not exposed |
| Odds ratio | The odds in one group divided by the odds in another |
| Confounder | A third variable linked with both exposure and outcome |
| Simpson's paradox | A comparison that reverses when groups are combined |
| Extrapolation | Predicting outside the range of the data |
| Regression to the mean | Extreme values tend to be less extreme when measured again |

#### Read at home

- **Section 1:** Scatter plots
- **Section 4:** Risk ratio and odds ratio
- **Section 5:** Confounding
- **Section 6:** Regression to the mean

#### Check yourself

**1.** A study finds r = −0.6 between hours of exercise a week and body mass index. Describe the relationship.

*Answer:* A moderately strong negative relationship: people who exercise more tend to have a lower BMI. It does not prove that the exercise causes it.

**2.** Using BP = 97.9 + 0.622 × age, predict the BP at age 48.

*Answer:* 97.9 + 0.622 × 48 = 97.9 + 29.9 = 127.8 mmHg.

**3.** Why should we not use the line to predict the BP of a child of 10?

*Answer:* The data cover ages 30 to 75 only. Children's blood pressure follows other rules.

**4.** In a cohort, 20 of 200 workers exposed to dust and 5 of 200 not exposed developed asthma. Calculate the RR.

*Answer:* (20 ÷ 200) ÷ (5 ÷ 200) = 0.10 ÷ 0.025 = 4.0.

**5.** In question 4, calculate the OR. Why are the RR and OR close?

*Answer:* (20 × 195) ÷ (180 × 5) = 3,900 ÷ 900 = 4.33. Asthma is fairly rare in both groups, so the OR is close to the RR.

**6.** Countries with more doctors have more deaths from cancer. Give one confounder.

*Answer:* Age: richer countries have more doctors and older people, and older people have more cancer. (Also better diagnosis and registration of deaths.)

