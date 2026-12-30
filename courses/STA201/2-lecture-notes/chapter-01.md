# Chapter 1. Data in health

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. explain the difference between a population and a sample, and between a parameter and a statistic;
2. sort variables into categorical (nominal, ordinal) and numerical (discrete, continuous);
3. name the main sources of health data and one strength and one weakness of each;
4. check a small set of data for the main problems of quality;
5. change counts into rates so that places of different size can be compared;
6. describe how to protect the people behind the data.

## Opening case

Two district reports reach the regional health office. District A had **30 deaths** of children under five last year. District B had **45**. A manager says: "District B is worse. Send the extra nurses there." A data officer looks again. District A has 1,200 children under five, and District B has 3,000. Some clinics in District B also sent no report for three months.

**Discuss:** Is District B worse? What else would you want to know before you send the nurses?

## 1. Why statistics matters in health

**Statistics** is the science of collecting, describing and drawing conclusions from data. **Biostatistics** is statistics used in health and biology.

Health workers meet statistics every day:

- a ward counts its falls and infections each month;
- a clinic reports the number of children vaccinated;
- a laboratory sets the usual range of a blood test;
- a study says that a new treatment "lowers the risk by 30%";
- a test result is "positive", but the patient may still be well.

Without statistics, we cannot tell a real change from chance, a fair comparison from an unfair one, or a strong study from a weak one. This course gives you the tools. Chapters 3 to 7 build the ideas of probability, because every conclusion from data rests on them.

## 2. Population and sample

![Population and sample. On the left, a population of all pregnant women, shown as 70 dots, some coloured for anaemia; its true share is the parameter, which is unknown. An arrow marked random leads to a sample of 8 dots, 2 coloured: the statistic is 2 of 8, 25 percent. The statistic estimates the parameter if the sample is representative.](../../../img/st01-sample.svg)

The **population** is the whole group we want to know about: for example, all pregnant women in a district. We can rarely measure everyone, so we measure a **sample**: a smaller group taken from the population.

| Word | Meaning | Example |
|---|---|---|
| **Population** | The whole group of interest | All 8,000 pregnant women in the district this year |
| **Sample** | The part that we measure | 400 women chosen from antenatal clinics |
| **Parameter** | A true value in the population, usually unknown | The true percentage of the 8,000 with anaemia |
| **Statistic** | A value calculated from the sample | 30% of the 400 women had anaemia |

We use the statistic to **estimate** the parameter. A sample tells us about the population only if it is **representative**: like the population in the ways that matter.

**A sample can mislead.** If we test only women who come to the district hospital, we may miss poorer women who live far away and come late or never. Their anaemia may be more common. This is **selection bias**. Chapter 9 shows how random sampling protects against it.

## 3. Variables

![Types of variable. A tree. A variable is either categorical, with groups, or numerical, with numbers. Categorical variables are nominal, with no order, such as blood group, sex or district, or ordinal, with ordered groups, such as pain from mild to severe or the stage of an ulcer. Numerical variables are discrete counts, such as children, visits or pulse, or continuous, with any value in a range, such as weight, height or haemoglobin. The type decides the table, the graph and the test.](../../../img/st01-types.svg)

A **variable** is something that can differ from one person to another: age, sex, blood group, pain score, haemoglobin. The value that one person has is an **observation**.

| Type | Kind | What it is | Examples |
|---|---|---|---|
| **Categorical** | Nominal | Groups with no order | Blood group, sex, district, type of malaria |
| | Ordinal | Groups with an order | Pain: none, mild, moderate, severe; stage of cancer; level of education |
| **Numerical** | Discrete | Counts: whole numbers | Number of children, number of visits, pulse in beats a minute |
| | Continuous | Measures that can take any value in a range | Weight, height, haemoglobin, temperature |

**Why the type matters.** The type decides the table, the graph and the test. You can calculate an average weight, but not an average blood group. For an ordinal variable, the median makes sense, but the gaps between groups may not be equal: "severe" pain is not exactly twice "moderate".

**Numbers that are not numerical.** A ward number, a code for a district or a telephone number are written with digits, but they are categories. Their average has no meaning.

**Changing the type.** We can turn a numerical variable into a categorical one: haemoglobin below 110 g/L becomes "anaemic". This is useful for decisions, but it loses information: 109 and 70 g/L land in the same group. Keep the measured value in the data, and make the groups later.

The psychologist Stanley Smith Stevens described four levels of measurement in 1946: nominal, ordinal, interval and ratio. In this course, interval and ratio are both called numerical.

## 4. Sources of health data

| Source | What it is | Strength | Weakness |
|---|---|---|---|
| **Routine health information** | Monthly reports from clinics and hospitals, often in a system such as DHIS2 | Covers many places, every month, low cost | Only people who reach a service; reports can be late or missing |
| **Registers of births and deaths** (civil registration) | Records of every birth, death and cause of death | The base of population statistics | Incomplete in many countries, especially for deaths at home |
| **Household surveys** | Trained teams visit a random sample of homes, for example the Demographic and Health Surveys (DHS) | Reaches people who do not use services; comparable between countries | Expensive, done every few years, depends on memory |
| **Disease surveillance** | Reports of notifiable diseases, often weekly | Fast warning of outbreaks | Only the cases that are seen and reported |
| **Research studies** | Data collected to answer one question, for example a trial | Careful methods and checks | Small, costly, may not match everyday care |
| **Census** | A count of the whole population, often every ten years | The denominators for rates | Rare; numbers age quickly |

Each source answers some questions well and others badly. For the opening case, routine data from District B are missing for three months, so its real number of deaths is probably **higher** than 45.

## 5. Quality of data

Bad data lead to bad decisions, however good the statistics. WHO describes four groups of checks for the data of health facilities (WHO, *Data Quality Review*, 2017):

| Check | Question | Example of a problem |
|---|---|---|
| **Completeness and timeliness** | Did every facility report, and on time? | 3 of 12 monthly reports missing |
| **Internal consistency** | Do the numbers agree with each other and with past months? | More children received the third dose of a vaccine than the first |
| **External consistency** | Do they agree with other sources, such as a survey? | Clinic data show 95% coverage; the survey shows 70% |
| **Denominators** | Is the population used for rates correct? | Coverage above 100%, because the population estimate is too small |

**Simple checks you can do on a data sheet:**

1. Look for **impossible values**: an age of 230 years, a temperature of 3.7 °C (the point is in the wrong place: 37 °C), a man who is pregnant.
2. Look for **missing values**. Write them as empty or "missing", never as 0. A missing weight is not a weight of zero.
3. Look for **duplicates**: the same person entered twice.
4. Look for **too many round numbers**: if most ages end in 0 or 5, people may have guessed. This is called **age heaping**.
5. Check the **units**: weight in kg or in pounds, glucose in mmol/L or in mg/dL.

Write down every change that you make to the data, and why. Another person must be able to repeat your work.

## 6. Counts, rates and comparing places

![Counts and rates. District A has 30 deaths among 1,200 children: 30 divided by 1,200 times 1,000 gives 25 for each 1,000. District B has 45 deaths among 3,000 children: 15 for each 1,000. B has more deaths, but A has the higher rate.](../../../img/st01-rates.svg)

A **count** is a number of events. A count alone cannot compare places of different size. We divide by the number of people at risk to make a **rate** or a **proportion**.

**Rate** = number of events ÷ number of people at risk (in the same time) × a base, such as 1,000

**Worked example: the opening case.**

| | Deaths | Children under five | Deaths for each 1,000 children |
|---|---|---|---|
| District A | 30 | 1,200 | 30 ÷ 1,200 × 1,000 = **25** |
| District B | 45 | 3,000 | 45 ÷ 3,000 × 1,000 = **15** |

District B has more deaths, but **District A has the higher rate**. Children in A died more often. Before sending the nurses, the manager should also ask about the three missing months in B, and whether the population numbers are correct.

**Proportion, percentage and ratio.**

| Measure | How it is made | Example |
|---|---|---|
| Proportion | Part ÷ whole; between 0 and 1 | 120 of 400 women anaemic = 0.30 |
| Percentage | Proportion × 100 | 30% |
| Ratio | One number ÷ another, not part of it | 105 boys born for each 100 girls |

The **numerator** is the number on top (the events). The **denominator** is the number below (the people at risk). Many errors in health statistics come from a wrong denominator.

## 7. Protecting the people behind the data

Every number in a health record is a person. Statistics must never harm them.

- **Consent:** people taking part in research agree, after a clear explanation, and may stop at any time.
- **Confidentiality:** names, telephone numbers and exact addresses are removed or replaced by a code before analysis. The list that links codes to names is kept locked and apart.
- **Small numbers:** in a small village, "one woman aged 40 with HIV" may show who she is. Combine small groups, or do not show them.
- **Use for the purpose given:** data collected for care are not given to employers, police or companies.
- **Fairness:** data that leave out some groups (people with disabilities, nomadic families, refugees) make them invisible in planning. Ask who is missing.

Your country may have a law on the protection of personal data. Follow it, and the rules of your university's ethics committee.

## Common errors

- Comparing counts between places of different size, instead of rates.
- Writing a missing value as 0.
- Calculating an average of a code, such as a district number.
- Thinking that a large sample is always a good sample. A large sample that is not representative is still biased.
- Grouping a measured value too early and throwing away the measurement.
- Using the population of the census of ten years ago as a denominator without asking whether it has grown.

## Class activity (15 minutes)

Work in groups of three. Here are ten rows from a clinic register (invented).

| No. | Age (years) | Sex | Weight (kg) | Visits | Pain |
|---|---|---|---|---|---|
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

1. Write the type of each variable.
2. Find four possible problems of quality.
3. Say what you would do about each problem.

*Possible answers:* **1.** Age, weight: numerical continuous (age often recorded as discrete). Sex: categorical nominal. Visits: numerical discrete. Pain: categorical ordinal. **2.** Age 230 (impossible; perhaps 23 or 30); weight 0 (missing written as zero); rows 4 and 5 identical (possible duplicate); weight 154 kg (possible, but check: perhaps pounds, which is about 70 kg); most ages end in 0 or 5 (heaping). **3.** Check each one against the original card; write missing values as missing; remove a true duplicate; note every change.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Population | The whole group of interest | |
| Sample | The part of the population that is measured | |
| Parameter | A true value in the population | |
| Statistic | A value calculated from a sample | |
| Variable | Something that differs between people | |
| Categorical variable | A variable whose values are groups | |
| Numerical variable | A variable whose values are numbers that can be counted or measured | |
| Selection bias | An error that comes from who is in the sample | |
| Rate | Events divided by the people at risk in a time | |
| Denominator | The number below the line in a fraction | |

## Self-test

1. A study measures the blood pressure of 250 teachers in a city. What is the population, and what is the sample?
2. Give the type of each: number of pregnancies; blood group; temperature; stage of a pressure ulcer (1 to 4).
3. Why is a monthly report from a hospital not enough to know how common a disease is in the district?
4. A clinic records an age of "0" for a woman of unknown age. What is wrong, and what should be written?
5. Town X had 12 cases of measles among 4,000 children; town Y had 18 among 9,000. Calculate the rate for each 1,000 children. Which town has the higher rate?
6. Name two ways to protect the people in a data set.

### Answers

1. Population: the teachers of the city (or the adults of the city, if that is the question). Sample: the 250 teachers measured.
2. Discrete numerical; nominal categorical; continuous numerical; ordinal categorical.
3. It counts only people who come to the hospital. Many sick people never come, especially the poor and those who live far away.
4. A missing value is written as a number. Leave it empty or write "missing".
5. X: 12 ÷ 4,000 × 1,000 = 3 for each 1,000. Y: 18 ÷ 9,000 × 1,000 = 2 for each 1,000. Town X.
6. Any two: consent; remove names and use codes; keep the code list locked; do not show very small groups; use the data only for the purpose given.

## Reading

- WHO, *Data Quality Review: A Toolkit for Facility Data Quality Assessment*, 2017, free at who.int
- The DHS Program, *Guide to DHS Statistics*, current edition, free at dhsprogram.com
- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, chapter 1
- Kirkwood B and Sterne J, *Essential Medical Statistics*, 2nd edition, Blackwell, 2003, chapters 1 and 2
