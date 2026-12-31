# Chapter 4. Measuring death and disability

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. calculate crude and specific death rates;
2. calculate the infant, under-five and maternal mortality measures with the right denominators;
3. calculate and explain the case fatality rate;
4. standardise rates by age with the direct method, and calculate a standardised mortality ratio;
5. explain years of life lost, years lived with disability and disability-adjusted life years;
6. explain why crude rates can mislead when populations differ in age.

## Opening case

Two districts report their deaths for last year. District A, a young town of migrants, has a crude death rate of **5.3** for each 1,000 people. District B, a rural district that young people have left, has **11.3**. The regional office plans to send a team to "the unhealthy district B". A statistician asks to see the deaths by age first.

**Discuss:** Why might B have more deaths without being less healthy? What would you compare?

## 1. Crude and specific rates

STA201, chapter 1, showed how to turn counts into rates. Mortality uses the same idea.

**Crude death rate** = deaths in a year ÷ mid-year population × 1,000

It is "crude" because it mixes everyone: babies, adults and old people.

**Specific rates** look at one group: by age, by sex or by cause.

*Example.* A district had 300 deaths among 10,000 people aged 50 and over: age-specific death rate = 300 ÷ 10,000 × 1,000 = **30 for each 1,000** in that age group.

## 2. Measures for mothers and children

These measures use **live births** as the denominator, because the babies born in the year are the population at risk.

| Measure | Numerator | Denominator | Base |
|---|---|---|---|
| **Neonatal mortality rate** | Deaths in the first 28 days of life | Live births | 1,000 |
| **Infant mortality rate (IMR)** | Deaths before the first birthday | Live births | 1,000 |
| **Under-five mortality rate** | Deaths before the fifth birthday (a probability, from a life table) | Live births | 1,000 |
| **Maternal mortality ratio (MMR)** | Maternal deaths | Live births | 100,000 |

A **maternal death** is the death of a woman while pregnant or within 42 days of the end of pregnancy, from any cause related to or made worse by the pregnancy or its care, but not from accidental causes (WHO, International Classification of Diseases).

**Worked example.** A district has 1,800 live births in a year, 45 deaths of babies before their first birthday, and 6 maternal deaths.

- IMR = 45 ÷ 1,800 × 1,000 = **25 for each 1,000 live births**
- MMR = 6 ÷ 1,800 × 100,000 = **333 for each 100,000 live births**

The MMR is called a **ratio** because live births are not the women at risk. Small numbers jump a lot from year to year: with 1,800 births, one more death raises the MMR by 56. Look at several years together.

The Sustainable Development Goals aim to bring the global MMR below 70 for each 100,000 live births, neonatal mortality to 12 or less and under-five mortality to 25 or less for each 1,000 live births, by 2030 (SDG targets 3.1 and 3.2).

## 3. The case fatality rate

**Case fatality rate (CFR)** = deaths from a disease ÷ people with the disease × 100

*Example.* In an outbreak, 240 people had cholera and 12 died: CFR = 12 ÷ 240 × 100 = **5%**.

The CFR measures how **severe** a disease is, and how good care is. WHO aims to keep the CFR of cholera below 1% with good treatment. A CFR above this points to late care or poor treatment.

**Cautions:**

- Early in an outbreak, many cases have not yet ended, so the CFR can be wrong in either direction.
- If mild cases are not found, the denominator is too small and the CFR looks too high.
- The CFR is a proportion, not a true rate, despite its name.

## 4. Standardisation by age

![Crude and standardised rates. A bar chart of deaths for each 1,000 people in two districts. Crude rates: A 5.3, B 11.3. Age-standardised rates: A 8.1, B 6.7. B has more old people; for the same ages, B has fewer deaths. Invented data from chapter 4.](../../../img/ep04-standard.svg)

**Back to the opening case.** The deaths by age (invented):

| Age | District A: population | Deaths | Rate for 1,000 | District B: population | Deaths | Rate for 1,000 |
|---|---|---|---|---|---|---|
| 0–14 | 40,000 | 80 | 2.0 | 20,000 | 30 | 1.5 |
| 15–49 | 50,000 | 150 | 3.0 | 40,000 | 100 | 2.5 |
| 50+ | 10,000 | 300 | 30.0 | 40,000 | 1,000 | 25.0 |
| **All** | **100,000** | **530** | **5.3** | **100,000** | **1,130** | **11.3** |

In **every age group**, B has the **lower** death rate. B's crude rate is higher only because 40% of its people are 50 or over, against 10% in A. Age is a **confounder** (chapter 10).

**Direct standardisation.** Apply each district's age-specific rates to the **same standard population**. Here the standard has 30,000 children, 50,000 adults aged 15 to 49, and 20,000 people of 50 and over.

| Age | Standard population | Expected deaths with A's rates | Expected deaths with B's rates |
|---|---|---|---|
| 0–14 | 30,000 | 30,000 × 2.0 ÷ 1,000 = 60 | 30,000 × 1.5 ÷ 1,000 = 45 |
| 15–49 | 50,000 | 150 | 125 |
| 50+ | 20,000 | 600 | 500 |
| **Total** | **100,000** | **810** | **670** |

**Age-standardised rates:** A = 810 ÷ 100,000 × 1,000 = **8.1**; B = 670 ÷ 100,000 × 1,000 = **6.7** for each 1,000.

With the same ages, **B is healthier**. The team should not go to B because of its crude rate. A standardised rate is made only for comparing; it is not the real rate of either district. WHO publishes a world standard population for this purpose.

**Indirect standardisation and the SMR.** When age-specific rates of a small population are not reliable, use the rates of a large reference population instead. Apply them to the small population's ages to get the **expected** deaths, and compare with the **observed** deaths.

**Standardised mortality ratio (SMR)** = observed deaths ÷ expected deaths

*Example.* With national rates of 1.5, 3.0 and 20.0 for each 1,000 in the three age groups, District B would expect 20,000 × 0.0015 + 40,000 × 0.003 + 40,000 × 0.020 = 30 + 120 + 800 = **950** deaths. It had 1,130. SMR = 1,130 ÷ 950 = **1.19**: 19% more deaths than expected for its ages. An SMR of 1 means "as expected".

## 5. Measuring disability and healthy life

Deaths alone miss the burden of diseases that disable but rarely kill, such as depression, back pain or blindness.

| Measure | Meaning |
|---|---|
| **Years of life lost (YLL)** | The years lost by people who die early: number of deaths × years of life left at that age |
| **Years lived with disability (YLD)** | People living with a condition × its disability weight (from 0, full health, to 1, as bad as death) × the time |
| **Disability-adjusted life years (DALYs)** | YLL + YLD: one DALY is one lost year of healthy life |
| **Healthy life expectancy (HALE)** | The years a person can expect to live in good health |

**A simple example.** In a district in one year, 10 people die of a condition at age 40, and the standard years of life left at 40 are taken as 30: YLL = 10 × 30 = **300**. Also, 200 people live with the condition for the 2 years of the study at a disability weight of 0.2: YLD = 200 × 0.2 × 2 = **80**. DALYs = 300 + 80 = **380**.

The Global Burden of Disease studies, started for the World Bank in the early 1990s, use DALYs to compare diseases and countries. Real calculations use standard life tables and published disability weights, and much more data than this example. DALYs show, for example, how large the burden of mental disorders and injuries is, though they cause fewer deaths than some infections.

## Common errors

- Comparing crude death rates between populations of different ages.
- Using all women, not live births, as the denominator of the MMR.
- Calling a CFR a rate of incidence.
- Reporting a standardised rate as the real rate of a place.
- Judging the MMR of a small district from one year.

## Class activity (15 minutes)

Work in groups of three. Two hospitals report deaths after admission (invented).

| Age | Hospital X: admissions | Deaths | Hospital Y: admissions | Deaths |
|---|---|---|---|---|
| Under 60 | 800 | 16 | 200 | 2 |
| 60 and over | 200 | 30 | 800 | 96 |
| **All** | **1,000** | **46** | **1,000** | **98** |

1. Calculate the crude death rate (per 100 admissions) of each hospital.
2. Calculate the age-specific rates.
3. Standardise to a population of 500 under 60 and 500 aged 60 and over.
4. What do you tell a newspaper that writes "Hospital Y is twice as deadly"?

*Possible answers:* **1.** X: 4.6 for each 100. Y: 9.8. **2.** X: 2.0 and 15.0. Y: 1.0 and 12.0. **3.** X: 500 × 0.02 + 500 × 0.15 = 10 + 75 = 85, so 8.5 for each 100. Y: 5 + 60 = 65, so 6.5. **4.** Y admits many more older patients. For patients of the same age, Y has fewer deaths than X.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Crude death rate | All deaths in a year for each 1,000 people | |
| Specific rate | A rate for one group, such as one age group | |
| Infant mortality rate | Deaths before age one for each 1,000 live births | |
| Maternal mortality ratio | Maternal deaths for each 100,000 live births | |
| Case fatality rate | The share of people with a disease who die of it | |
| Standardisation | Adjusting rates so that populations of different ages can be compared | |
| Standard population | The population used to standardise rates | |
| Standardised mortality ratio | Observed deaths divided by expected deaths | |
| Disability weight | A number from 0 to 1 for how much a condition reduces health | |
| DALY | One lost year of healthy life | |

## Self-test

1. A town of 25,000 people had 150 deaths in a year. Calculate the crude death rate.
2. A region had 12,000 live births, 360 neonatal deaths and 30 maternal deaths. Calculate the neonatal mortality rate and the MMR.
3. In a measles outbreak, 400 children fell ill and 8 died. Calculate the CFR.
4. Why can a crude death rate be higher in a healthier population?
5. A factory's workers had 45 deaths, and 30 were expected from national rates for their ages. Calculate and explain the SMR.
6. Why are DALYs useful, beyond counting deaths?

### Answers

1. 150 ÷ 25,000 × 1,000 = 6 for each 1,000.
2. Neonatal: 360 ÷ 12,000 × 1,000 = 30 for each 1,000 live births. MMR: 30 ÷ 12,000 × 100,000 = 250 for each 100,000 live births.
3. 8 ÷ 400 × 100 = 2%.
4. It may have many more old people, who die more often at any level of health.
5. 45 ÷ 30 = 1.5: 50% more deaths than expected for workers of those ages.
6. They add the burden of illness and disability to the burden of early death, so conditions that disable but rarely kill are counted.

## Reading

- Bonita R, Beaglehole R and Kjellström T, *Basic Epidemiology*, 2nd edition, WHO, 2006, free at who.int, chapter 2
- WHO, *Trends in Maternal Mortality*, latest edition, free at who.int
- Ahmad O and colleagues, *Age Standardization of Rates: A New WHO Standard*, WHO, 2001, free at who.int
- Institute for Health Metrics and Evaluation, *Global Burden of Disease* results, free at healthdata.org
