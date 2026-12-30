# Chapter 7. The Poisson distribution

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. describe events that the Poisson distribution fits, and those it does not;
2. calculate Poisson probabilities with the formula and with a spreadsheet;
3. change the mean number for a different length of time or size of area;
4. use the Poisson distribution to plan staff, beds and stock;
5. use the Poisson distribution as a shortcut for a binomial with a large n and a small p;
6. check whether data fit a Poisson distribution, using the mean and the variance.

## Opening case

The emergency room of a district hospital receives on average **3 patients an hour** at night. One nurse can manage up to 5 patients in an hour. The matron asks: "How often will more than 5 patients arrive in one hour? Do we need a second nurse on call?"

**Discuss:** If the average is 3, can 6 or 7 patients still come in one hour? How would you find out how often?

## 1. Counting rare events

The **Poisson distribution** describes the number of times an event happens in a fixed **time** or **space**, when the events:

1. happen **one at a time**;
2. happen **independently** of each other;
3. happen at a **constant average rate** λ (the Greek letter lambda) over the time or space.

| Fits well | Does not fit well |
|---|---|
| Patients arriving at an emergency room at night | Patients at a clinic that opens at 8 o'clock (they come all at once) |
| Needle-stick injuries on a ward in a month | Cases of cholera in an outbreak (each case causes others) |
| Calls to an ambulance service in an hour | Births in a hospital by day of the week, if planned caesareans fall on weekdays |
| Bacteria colonies on a plate | Accidents after a road was made more dangerous (the rate changed) |

Unlike the binomial, there is no fixed number of trials. In theory, the count can be 0, 1, 2, 3 … with no upper limit.

The French mathematician Siméon Denis Poisson described this distribution in 1837.

## 2. The Poisson formula

P(X = k) = e^(−λ) × λᵏ ÷ k!

Here e is a number, about 2.718. Your calculator has an eˣ key.

**Worked example: the opening case** (λ = 3 an hour).

- P(no patient in an hour) = e^(−3) × 3⁰ ÷ 0! = **0.050**
- P(exactly 2) = e^(−3) × 3² ÷ 2! = 0.0498 × 9 ÷ 2 = **0.224**

**The distribution for λ = 3:**

| Patients (k) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| P(X = k) | 0.050 | 0.149 | 0.224 | 0.224 | 0.168 | 0.101 | 0.050 | 0.022 |

![Poisson distribution. A bar chart of the Poisson distribution with a mean of 3 patients an hour. The probabilities of 0 to 9 arrivals are 0.050, 0.149, 0.224, 0.224, 0.168, 0.101, 0.050, 0.022, 0.008 and 0.003. The bars from 6 upwards are coloured: the probability of more than 5 arrivals is 0.084. One nurse can manage 5 an hour; more arrive in about 8 hours of 100.](../../../img/st07-poisson.svg)

**Answer to the matron.** P(X ≤ 5) = 0.050 + 0.149 + 0.224 + 0.224 + 0.168 + 0.101 = **0.916**. So P(more than 5) = 1 − 0.916 = **0.084**.

In about 8 of every 100 night hours, more than 5 patients arrive. Over a 10-hour night, this is likely to happen almost once a night. A second nurse on call is reasonable.

**In a spreadsheet.** =POISSON.DIST(2;3;0) gives P(X = 2) = 0.224. =POISSON.DIST(5;3;1) gives P(X ≤ 5) = 0.916.

**Mean and spread.** For a Poisson distribution, the **mean = λ** and the **variance = λ**. So the SD = √λ. For λ = 3, the SD is √3 = 1.73.

## 3. Changing the time or the area

λ must match the time or area of the question. If the rate is constant, scale it.

| Rate | Question about | New λ |
|---|---|---|
| 3 patients an hour | half an hour | 1.5 |
| 3 patients an hour | a night of 10 hours | 30 |
| 2 tetanus cases a year | 6 months | 1 |
| 4 colonies in 1 mL | 0.25 mL | 1 |

*Example.* With 3 patients an hour, P(no patient in half an hour) = e^(−1.5) = **0.223**. The nurse has a free half hour about a fifth of the time.

## 4. Planning with the Poisson

**Stock.** A clinic sees on average 2 cases of snake bite a month. It keeps 3 courses of antivenom. P(more than 3 bites in a month) = 1 − P(X ≤ 3) = 1 − 0.857 = **0.143**. In about 1 month in 7, the stock will not be enough. The clinic may keep 4 courses, which lowers the risk to P(X ≥ 5) = 0.053, and arrange quick supply from the district.

**Surprise.** A district usually has 2 cases of newborn tetanus a year. This year it has 5. P(5 or more | λ = 2) = **0.053**. This is unusual. It may be chance, but it should start an investigation: has vaccination of pregnant women fallen? Are deliveries at home without clean cord care rising?

## 5. A shortcut for the binomial

When n is large and p is small, the binomial is close to a Poisson with λ = n × p. A common rule: n at least 20 and p at most 0.05.

*Example.* A vaccine causes a serious reaction in 2 of every 1,000 children. In a campaign of 1,000 children, what is P(exactly 3 reactions)?

- Binomial(1,000; 0.002): **0.1806**
- Poisson(λ = 1,000 × 0.002 = 2): **0.1804**

The answers almost match, and the Poisson is easier to calculate.

## 6. Does it fit? A famous example

In 1898 the statistician Ladislaus von Bortkiewicz published counts of soldiers killed by horse kicks in the Prussian army. The classic data cover 10 army corps over 20 years: 200 corps-years in all. There were 122 deaths, so λ = 122 ÷ 200 = **0.61** a corps-year.

| Deaths in a corps-year | 0 | 1 | 2 | 3 | 4 or more |
|---|---|---|---|---|---|
| Observed corps-years | 109 | 65 | 22 | 3 | 1 |
| Expected by Poisson (200 × P) | 108.7 | 66.3 | 20.2 | 4.1 | 0.7 |

The fit is very close. Rare, independent events behave in this way.

**A quick check of fit.** For a Poisson, the variance is about equal to the mean. If the variance is **much larger** than the mean, the events cluster: an outbreak, a dangerous place, or a rate that changes. This is called **overdispersion**. Then the Poisson underestimates how often large counts happen.

![Random and clustered events. Two maps with 30 events each. Left, events spread at random, which fits a Poisson distribution, with variance about equal to the mean. Right, most events gather in two clusters, so the variance is much larger than the mean. A cluster suggests an outbreak, a dangerous place or a changing rate.](../../../img/st07-cluster.svg)

## Common errors

- Using a λ for one hour when the question is about one day.
- Using the Poisson for events that spread from person to person.
- Forgetting that 0 is a possible count.
- Using POISSON.DIST with 0 when a cumulative probability is wanted.
- Thinking that a count above the mean is always a sign of a problem. Check how likely it is.

## Class activity (15 minutes)

Work in groups of three. A maternity unit has on average **2 emergency caesarean sections a night** (invented). One theatre team can do 3 in a night.

1. Check the three conditions of the Poisson for this case.
2. Find P(no emergency caesarean tonight).
3. Find P(more than 3 tonight). How many nights a month (30 nights) is this?
4. What would you recommend to the unit manager?

*Possible answers:* **1.** One at a time: mostly yes. Independent: mostly, unless the unit takes transfers from a full unit nearby. Constant rate: roughly, through the night. **2.** e^(−2) = 0.135. **3.** 1 − P(X ≤ 3) = 1 − 0.857 = 0.143. About 0.143 × 30 = 4 nights a month. **4.** A second team on call, or a plan with a nearby hospital; record the real counts to check the rate.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Poisson distribution | The distribution of the number of rare, independent events in a fixed time or space | |
| Rate (λ) | The average number of events in the time or space | |
| Constant rate | A rate that does not change over the time | |
| Overdispersion | More spread in the counts than the Poisson predicts | |
| Cluster | A group of events close together in time or place | |
| Approximation | A simpler calculation that gives nearly the same answer | |

## Self-test

1. Name the three conditions for a Poisson distribution.
2. A ward has on average 0.5 falls a week. Find P(no fall next week) and P(at least one).
3. In question 2, what is λ for a 4-week month? What is P(no fall in the month)?
4. A pharmacy sells on average 4 bottles of a rare medicine a week and keeps 7. Find P(it runs out in a week), given P(X ≥ 8) = 0.051.
5. A drug has a serious side effect in 1 of 2,000 patients. 4,000 patients take it. Which λ would you use, and what is P(no case)?
6. Monthly counts of a disease have a mean of 3 and a variance of 12. Does a Poisson fit? Why?

### Answers

1. Events happen one at a time, independently, and at a constant average rate.
2. P(0) = e^(−0.5) = 0.607. P(at least one) = 1 − 0.607 = 0.393.
3. λ = 4 × 0.5 = 2. P(0) = e^(−2) = 0.135.
4. It runs out if more than 7 are wanted: about 0.05, so in about 1 week in 20.
5. λ = 4,000 ÷ 2,000 = 2. P(0) = e^(−2) = 0.135.
6. No. The variance is much larger than the mean, so the cases cluster, perhaps in outbreaks.

## Reading

- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, section 4.5
- Kirkwood B and Sterne J, *Essential Medical Statistics*, 2nd edition, Blackwell, 2003, chapter 19
- Spiegelhalter D, *The Art of Statistics*, Pelican, 2019, chapter 9
