# Chapter 6. Cross-sectional and ecological studies

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. name the main study designs and tell observational studies from experiments;
2. describe a cross-sectional study, with its strengths and weaknesses;
3. calculate a prevalence ratio and a prevalence odds ratio from a two-by-two table;
4. describe an ecological study and explain the ecological fallacy;
5. explain why a cross-sectional study often cannot show which came first;
6. choose a design for a simple question.

## Opening case

A health team visits 400 adults in a town on one day. They ask each person whether they smoke and whether they have had a cough for more than three weeks. Of 100 smokers, 30 have a cough. Of 300 non-smokers, 30 have a cough. The team leader says: "Smoking triples the risk of cough."

**Discuss:** What does "triples" compare? Can a one-day survey show what came first, the smoking or the cough?

## 1. The family of study designs

![Study designs. A tree of study designs. Observational studies, where people choose their own exposure, are descriptive studies such as case series and surveys, ecological studies of groups, cross-sectional studies at one time, case-control studies going back from the outcome, and cohort studies going forward from the exposure. Experimental studies, where the investigator decides, are randomised trials in which chance decides who gets the intervention. From left to right, the evidence for cause is generally stronger.](../../../img/ep06-designs.svg)

| Group | Design | The investigator … | Chapter |
|---|---|---|---|
| **Descriptive** | Case report, case series, descriptive survey | describes who, where, when | 5 |
| **Observational, analytical** | Ecological | compares groups of people (places, years) | 6 |
| | Cross-sectional | measures exposure and outcome at the same time | 6 |
| | Case-control | starts from cases and controls, and looks back at exposure | 7 |
| | Cohort | starts from exposure, and follows people to the outcome | 8 |
| **Experimental** | Randomised controlled trial | gives the exposure by chance, and follows people | 9 |

In **observational** studies, the investigator only watches: people choose their own exposures. In **experiments**, the investigator decides who gets the exposure. Experiments give stronger evidence of cause, but they cannot be used for harmful exposures such as smoking.

**Systematic reviews and meta-analyses** collect all good studies of a question and combine them. They are often placed at the top of the "pyramid of evidence", but they are only as good as the studies inside them.

## 2. The cross-sectional study

A **cross-sectional study** (or prevalence survey) measures exposure and outcome in a sample of a population at **one point in time**, like a photograph.

**Steps:**

1. Define the population and the question.
2. Choose a sample, ideally a random one (STA201, chapter 9).
3. Measure exposures and outcomes the same way for everyone.
4. Calculate prevalence, and compare it between exposed and unexposed groups.

**Examples:** the Demographic and Health Surveys (DHS) in many countries; WHO's STEPS surveys of risk factors for noncommunicable diseases; a survey of anaemia in pregnant women at antenatal clinics.

## 3. Analysing a cross-sectional study

![The two-by-two table. A two-by-two table of smoking and cough. Smokers: 30 with cough, a, and 70 without, b; total 100. Non-smokers: 30 with cough, c, and 270 without, d; total 300. Prevalence is 30 percent in smokers and 10 percent in non-smokers. The prevalence ratio is 3.0. The prevalence odds ratio is a times d divided by b times c, 8,100 divided by 2,100, which is 3.86.](../../../img/ep06-table.svg)

**The two-by-two table.** Epidemiology puts data in the same layout each time:

| | Outcome: yes | Outcome: no | Total |
|---|---|---|---|
| **Exposed** | a | b | a + b |
| **Not exposed** | c | d | c + d |

**Back to the opening case.**

| | Cough | No cough | Total |
|---|---|---|---|
| **Smokers** | 30 | 70 | 100 |
| **Non-smokers** | 30 | 270 | 300 |

- Prevalence of cough in smokers = 30 ÷ 100 = **30%**
- Prevalence in non-smokers = 30 ÷ 300 = **10%**
- **Prevalence ratio (PR)** = 30% ÷ 10% = **3.0**
- **Prevalence odds ratio (POR)** = (a × d) ÷ (b × c) = (30 × 270) ÷ (70 × 30) = **3.86**

So smokers have **three times the prevalence** of cough. This is not quite a "risk": a survey counts people who **have** the cough, not people who **got** it in a period.

The POR is larger than the PR here because the outcome is common (30% in smokers). When an outcome is rare (under about 10%), the two are close. Many computer programs give the POR; report the PR when you can, as it is easier to explain.

## 4. Strengths and weaknesses

| Strengths | Weaknesses |
|---|---|
| Quick and fairly cheap | Exposure and outcome are measured at the same time, so we often cannot tell which came first |
| Measures prevalence, the burden for planning | Finds long-lasting cases more easily than short ones |
| Can study many exposures and outcomes at once | Not good for rare diseases |
| Can describe a whole population if the sample is random | People who are very ill or have died are missed |
| Can be repeated to show trends | Answers may be biased (chapter 10) |

**Which came first?** In the opening case, people with a long cough may have **stopped** smoking because of it. Then the survey would show less cough in smokers than there really is. This problem is called **reverse causation**. For things that do not change, such as blood group or sex, the order is clear.

**Long cases are found more.** A survey on one day finds more people with long illnesses, because they are ill on more days. So people who die quickly or recover quickly are under-counted (remember the bath in chapter 3).

## 5. The ecological study

![An ecological study. A scatter plot with one point for each of twelve countries: average salt in the diet in grams a day against stroke deaths for each 100,000. Countries with more salt have more stroke deaths, along a rising dashed line. A note says that a link between countries may not hold for the people inside them. The data are invented for teaching.](../../../img/ep06-ecological.svg)

An **ecological study** compares **groups**, not individuals: countries, districts, schools or years. Each group gives one point: an average exposure and a rate of disease.

*Examples:*

- Countries with more salt in the diet have more stroke.
- Districts with more bed nets given out have less malaria.
- Over the years, deaths on the roads fall after a law on seat belts.

**Strengths:** the data often already exist (sales, censuses, registers), so the study is fast and cheap. Some exposures really work at the group level: laws, prices, air pollution, the water supply of a whole town.

**The ecological fallacy.** A link between groups may **not** hold for individuals. It is a mistake to say: "Countries with more televisions have more heart disease, so each person who owns a television has a higher risk." Richer countries have more televisions **and** more of many other things. Inside one country, the people who get heart disease may not be the people who own televisions.

*An example from history.* In 1897, the sociologist Émile Durkheim compared suicide rates in provinces of Prussia and found higher rates where more people were Protestant. Later writers showed that this does not prove that Protestants themselves had higher rates: the link could come from other things that differed between the provinces. Only individual data can answer that question.

**Other weaknesses:** the groups may differ in many other ways (confounding, chapter 10); the data may be counted differently in each place (artefacts, chapter 5).

## 6. Choosing a design

| Question | A good first design |
|---|---|
| How common is anaemia in pregnant women in the district? | Cross-sectional survey |
| Do districts with more health workers have fewer maternal deaths? | Ecological study |
| Does a rare cancer follow an exposure at work? | Case-control study (chapter 7) |
| Does heavy work in pregnancy lead to low birth weight? | Cohort study (chapter 8) |
| Does a new dressing heal ulcers faster? | Randomised controlled trial (chapter 9) |

Choose the design that answers the question with the time, money and ethics that you have.

## Common errors

- Calling a prevalence ratio from a survey a "risk".
- Concluding which came first from a cross-sectional study.
- Using an ecological result to explain what happens to individuals.
- Forgetting that a survey misses people who have died or recovered.
- Reporting an odds ratio as if it were a prevalence ratio when the outcome is common.

## Class activity (15 minutes)

Work in groups of three. A survey of 500 schoolchildren finds that 60 of 200 children who drink water from an open well have worm eggs in their stool, against 30 of 300 who drink from a tap.

1. Draw the two-by-two table.
2. Calculate the prevalence in each group and the prevalence ratio.
3. Calculate the prevalence odds ratio.
4. Give one reason why this survey alone cannot prove that the well water causes worm infection.

*Possible answers:* **1.** Well: 60 with eggs, 140 without, total 200. Tap: 30 with eggs, 270 without, total 300. **2.** Well: 30%; tap: 10%; PR = 3.0. **3.** (60 × 270) ÷ (140 × 30) = 16,200 ÷ 4,200 = 3.86. **4.** For example: families with an open well may also be poorer, have no toilet, or walk barefoot (confounding); or the survey cannot show when the infection began.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Observational study | A study in which people choose their own exposure | |
| Experiment | A study in which the investigator gives the exposure | |
| Cross-sectional study | A study that measures exposure and outcome at one time | |
| Two-by-two table | A table of exposure (rows) by outcome (columns) | |
| Prevalence ratio | Prevalence in the exposed divided by prevalence in the unexposed | |
| Odds ratio | (a × d) ÷ (b × c) from a two-by-two table | |
| Reverse causation | When the outcome changes the exposure | |
| Ecological study | A study that compares groups, not individuals | |
| Ecological fallacy | Wrongly applying a group link to individuals | |
| Systematic review | A review that collects and judges all good studies of a question | |

## Self-test

1. What is the main difference between an observational study and an experiment?
2. In a survey, 40 of 200 women who cook over an open fire have a chronic cough, against 20 of 400 who cook with gas. Calculate the prevalence ratio.
3. Calculate the prevalence odds ratio for question 2.
4. Why might a cross-sectional study show less high blood pressure among people who eat a lot of salt than there really is?
5. A study finds that countries with more doctors have more cancer. Does this mean that doctors cause cancer? Explain.
6. Which design would you use to measure how many children under five are stunted in a district?

### Answers

1. In an experiment, the investigator decides who gets the exposure; in an observational study, people choose it themselves.
2. 40 ÷ 200 = 20%; 20 ÷ 400 = 5%; PR = 4.0.
3. (40 × 380) ÷ (160 × 20) = 15,200 ÷ 3,200 = 4.75.
4. People who learned that they have high blood pressure may have cut down on salt (reverse causation).
5. No. It is an ecological link. Richer countries have more doctors and also older people and better diagnosis, which raise the counted cancer. This is the ecological fallacy, with confounding.
6. A cross-sectional survey with a random sample.

## Reading

- Bonita R, Beaglehole R and Kjellström T, *Basic Epidemiology*, 2nd edition, WHO, 2006, free at who.int, chapter 3
- CDC, *Principles of Epidemiology in Public Health Practice*, 3rd edition, free at cdc.gov, lesson 1
- Morgenstern H, Ecologic studies in epidemiology, *Annual Review of Public Health*, 1995
