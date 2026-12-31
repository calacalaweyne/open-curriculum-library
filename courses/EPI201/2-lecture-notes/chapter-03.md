# Chapter 3. Measuring frequency

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. tell a ratio, a proportion and a rate apart;
2. calculate and explain point prevalence and period prevalence;
3. calculate cumulative incidence (risk) and the incidence rate with person-time;
4. calculate an attack rate and a secondary attack rate;
5. explain how prevalence, incidence and duration are linked;
6. choose the right measure for a question.

## Opening case

Two reports reach a district office. Report A: "8% of adults in the district have high blood pressure." Report B: "Each year, about 2 of every 100 adults without high blood pressure develop it." A manager asks: "Are these two numbers about the same thing? Which one do I need to plan medicines, and which one to judge prevention?"

**Discuss:** What is the difference between the two numbers? Which question does each one answer?

## 1. Ratio, proportion and rate

| Measure | What it is | Example |
|---|---|---|
| **Ratio** | One number divided by another; they can be different things | 105 boys born for each 100 girls; 1 nurse for 25 patients |
| **Proportion** | A part divided by the whole it belongs to; from 0 to 1 | 160 of 2,000 adults have high blood pressure: 0.08, or 8% |
| **Rate** | How fast events happen in a population over **time** | 20 new cases for each 1,000 person-years |

In everyday use, people call many proportions "rates" (for example "the literacy rate"). In epidemiology, a true rate always has **time** in it.

## 2. Prevalence

**Prevalence** is the share of a population that **has** the condition at a time.

**Point prevalence** = people with the condition at one point in time ÷ the population at that time

*Example.* A survey on one day finds 160 of 2,000 adults with high blood pressure. Point prevalence = 160 ÷ 2,000 = **0.08**, or **8%**.

**Period prevalence** = people who had the condition at any time in a period ÷ the average population in the period

*Example.* 300 of 5,000 people had scabies at some time during the year: period prevalence **6%** for the year.

Prevalence counts **old and new** cases together. It tells us the **burden**: how many people need care, beds, medicines.

## 3. Incidence

![The bath of prevalence. A bath. Water flows in from the tap: incidence, the new cases. The water in the bath is the prevalence. Water leaves through the drain: recovery or death. If cases stay longer in the bath, because they live longer without cure, the prevalence rises.](../../../img/ep03-bathtub.svg)

**Incidence** counts **new** cases in a population at risk over a period. It tells us how fast people are **getting** the disease, which is what prevention changes.

**Cumulative incidence (risk)** = new cases in a period ÷ people at risk at the start

*Example.* At the start of the rainy season, 1,000 children are free of malaria. Over the next 6 months, 150 of them get malaria. Cumulative incidence = 150 ÷ 1,000 = **0.15**: a risk of **15% in 6 months**.

**Always give the time:** "15%" alone means nothing. 15% in 6 months is very different from 15% in 10 years.

The **population at risk** must be able to get the disease. People who already have it, or cannot get it (for example men for cervical cancer, or people who are immune), are left out of the denominator.

**Back to the opening case.** Report A is a **prevalence**: it helps to plan medicines and clinics. Report B is an **incidence**: it shows how many new cases arise, and whether prevention is working.

## 4. Incidence rate and person-time

![Person-time. Five health workers on a time line of 5 years. Worker A is followed 5 years; B 3 years, then an injury; C 4 years, then moved away; D joins at year 1 and has an injury after 2 years; E joins at year 4 and is followed 1 year. Together they give 15 person-years. 2 injuries divided by 15 person-years is 13.3 for each 100 person-years.](../../../img/ep03-persontime.svg)

In real studies, people are followed for **different lengths of time**: some join late, some move away, some die. **Person-time** adds up the time that each person was at risk.

**Incidence rate** = new cases ÷ total person-time at risk

**Worked example.** Five health workers are followed for needle-stick injuries.

| Worker | Years followed | Injury? |
|---|---|---|
| A | 5 | No |
| B | 3 | Yes, at the end of year 3 |
| C | 4 | No (moved away) |
| D | 2 | Yes, at the end of year 2 |
| E | 1 | No (joined late) |
| **Total** | **15 person-years** | **2 injuries** |

Incidence rate = 2 ÷ 15 person-years = **0.133 a person-year**, or **13.3 for each 100 person-years**.

A person stops adding time when they have the event (if we count only first events), leave the study, or die.

*Larger example.* 400 factory workers give 1,250 person-years of follow-up, and 25 develop asthma. Rate = 25 ÷ 1,250 = **20 for each 1,000 person-years**.

**Risk or rate?** Use cumulative incidence (risk) when everyone is followed for the same time, for example in an outbreak or a short trial. Use the incidence rate when follow-up differs, as in most cohort studies.

## 5. Attack rates

In an **outbreak**, the cumulative incidence over the outbreak is called the **attack rate** (although it is really a proportion).

*Example.* 120 guests ate at a wedding, and 55 became ill. Attack rate = 55 ÷ 120 = **46%**.

The **secondary attack rate** measures spread from a first case to contacts:

Secondary attack rate = new cases among contacts ÷ contacts at risk

*Example.* In households where one person has measles, 30 of 40 unvaccinated children under ten fall ill: secondary attack rate **75%**. In vaccinated children of the same households, 2 of 50: **4%**. Chapter 13 uses attack rates to find the source of an outbreak.

## 6. Prevalence, incidence and duration

Prevalence depends on how many new cases come (**incidence**) and how long each case lasts (**duration**). Picture a bath: water flows in from the tap (incidence) and out through the drain (cure or death). The water in the bath is the prevalence.

When a condition is fairly rare and things are stable:

**Prevalence ≈ incidence rate × average duration**

*Example.* 20 new cases for each 1,000 person-years, lasting on average 5 years: prevalence ≈ 0.020 × 5 = 0.10. (A more exact formula gives about 9%.)

**This explains surprises:**

- A **new treatment that keeps people alive** but does not cure them (such as antiretroviral therapy for HIV) makes prevalence **rise**, because duration rises, even when incidence falls.
- A disease that **kills quickly** can have a high incidence but a low prevalence.
- A **cure** lowers prevalence without changing incidence.

So a rise in prevalence is not always bad news, and a fall is not always good news. Look at incidence and duration too.

## 7. Choosing the measure

| Question | Measure |
|---|---|
| How many people need care now? | Point prevalence |
| How many people had it this year? | Period prevalence |
| What is the chance of getting it in a given time? | Cumulative incidence (risk) |
| How fast do new cases arise when follow-up differs? | Incidence rate |
| How many people fell ill in an outbreak? | Attack rate |
| How easily does it spread to contacts? | Secondary attack rate |

## Common errors

- Giving an incidence without the time period.
- Including people who already have the disease in the population at risk.
- Using prevalence to judge whether prevention is working.
- Counting person-time after a person has had the event or left the study.
- Thinking that a rising prevalence always means more new cases.

## Class activity (15 minutes)

Work in groups of three. A district has 20,000 women aged 15 to 49 (invented). On 1 January, 400 of them have diabetes. During the year, 60 more women are diagnosed for the first time. No one leaves the district.

1. Calculate the point prevalence on 1 January.
2. Calculate the cumulative incidence for the year. Which denominator do you use?
3. Calculate the period prevalence for the year.
4. A new program keeps women with diabetes alive much longer. What happens to prevalence and to incidence?

*Possible answers:* **1.** 400 ÷ 20,000 = 0.02, or 2%. **2.** 60 ÷ (20,000 − 400) = 60 ÷ 19,600 = 0.0031, about 3 for each 1,000 women in the year. The 400 who already have diabetes are not at risk. **3.** (400 + 60) ÷ 20,000 = 0.023, or 2.3%. **4.** Prevalence rises, because the cases last longer. Incidence does not change unless the program also prevents new cases.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Ratio | One number divided by another | |
| Proportion | A part divided by its whole | |
| Prevalence | The share of a population that has a condition at a time | |
| Incidence | New cases in a population at risk over a time | |
| Cumulative incidence | The share of people at risk who get the disease in a period; the risk | |
| Person-time | The total time that people were followed while at risk | |
| Incidence rate | New cases divided by person-time | |
| Attack rate | The share of people at risk who fall ill in an outbreak | |
| Secondary attack rate | The share of contacts who catch the disease from a first case | |
| Duration | How long a case lasts | |

## Self-test

1. Is "1 doctor for 10,000 people" a ratio, a proportion or a rate?
2. A school has 500 pupils. On one day, 35 have head lice. Calculate the point prevalence.
3. 2,000 people who are free of tuberculosis are followed. 6 develop it in 2 years. Calculate the cumulative incidence, with its time.
4. A study follows people for 3,600 person-years, and 18 have a stroke. Calculate the incidence rate for each 1,000 person-years.
5. Explain, with the bath picture, why better treatment of HIV raised the prevalence of HIV.
6. Which measure would you use to plan the number of dialysis machines, and why?

### Answers

1. A ratio.
2. 35 ÷ 500 = 0.07, or 7%.
3. 6 ÷ 2,000 = 0.003: 3 for each 1,000 people in 2 years.
4. 18 ÷ 3,600 × 1,000 = 5 for each 1,000 person-years.
5. Treatment closes the drain (fewer deaths), so the water in the bath (prevalence) rises, even if the tap (new infections) runs more slowly.
6. Prevalence, because machines are needed for everyone who has kidney failure now, old and new cases together.

## Reading

- Bonita R, Beaglehole R and Kjellström T, *Basic Epidemiology*, 2nd edition, WHO, 2006, free at who.int, chapter 2
- CDC, *Principles of Epidemiology in Public Health Practice*, 3rd edition, free at cdc.gov, lesson 3
- Rothman K, *Epidemiology: An Introduction*, 2nd edition, Oxford University Press, 2012, chapter 4
