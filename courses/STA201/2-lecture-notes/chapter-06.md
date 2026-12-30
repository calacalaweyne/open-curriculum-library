# Chapter 6. Counting and the binomial distribution

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. calculate factorials and the number of combinations;
2. name the four conditions of a binomial situation;
3. calculate binomial probabilities with the formula and with a spreadsheet;
4. find the probability of "at least" and "at most" a number of events;
5. calculate the expected number and the standard deviation of a binomial count;
6. judge whether a result is unusual for the expected rate.

## Opening case

A new treatment for a skin infection cures about 80% of patients. A health centre treats 10 patients with it. Only 5 are cured. The manager says: "The treatment does not work here. Stop using it." A nurse wonders whether 5 out of 10 could happen just by chance.

**Discuss:** If the cure rate is really 80%, how many of 10 patients would you expect to be cured? Is 5 surprising, or only bad luck?

## 1. Counting

**Factorial.** n! (read "n factorial") is n × (n − 1) × … × 2 × 1. It counts the ways to put n different things in order.

- 3! = 3 × 2 × 1 = 6
- 5! = 5 × 4 × 3 × 2 × 1 = 120
- 0! = 1 by definition

*Example.* Five patients wait for one doctor. They can be seen in 5! = **120** different orders.

**Combinations.** The number of ways to **choose** k things from n, when the order does not matter, is:

C(n, k) = n! ÷ (k! × (n − k)!)

It is also written ⁿCₖ or "n choose k".

*Example.* A nurse chooses 2 of 5 patients for a check. C(5, 2) = 120 ÷ (2 × 6) = **10** ways.

*Example.* A team of 3 is chosen from 10 students. C(10, 3) = 3,628,800 ÷ (6 × 5,040) = **120**. A faster way: (10 × 9 × 8) ÷ (3 × 2 × 1) = 720 ÷ 6 = 120.

![Pascal's triangle. Pascal's triangle for n from 0 to 6. Row 5, coloured, reads 1, 5, 10, 10, 5, 1: the numbers of ways to choose 0 to 5 things from 5. Each number is the sum of the two above it; the number of ways to choose 2 from 5 is 10.](../../../img/st06-pascal.svg)

**Pascal's triangle** gives the combinations without a calculator. Each number is the sum of the two above it. Row 5 is 1, 5, 10, 10, 5, 1: the numbers of ways to choose 0, 1, 2, 3, 4 or 5 things from 5.

In a spreadsheet: =FACT(5) gives 120, and =COMBIN(10;3) gives 120.

## 2. The binomial situation

Many health questions count **successes in a number of trials**: patients cured, children vaccinated, babies born with a condition. The **binomial distribution** fits when four conditions hold:

| Condition | Meaning | In the opening case |
|---|---|---|
| **Fixed number of trials** n | We know how many in advance | 10 patients |
| **Two outcomes** | Success or failure | Cured or not cured |
| **Same probability** p | p is the same for every trial | 0.8 for each patient |
| **Independent** | One result does not change another | One patient's cure does not affect another's |

We write X ~ Binomial(n, p). X is the number of successes. It can be 0, 1, 2, …, n.

## 3. The binomial formula

P(X = k) = C(n, k) × pᵏ × (1 − p)ⁿ⁻ᵏ

The three parts are: the number of ways to get k successes; the probability of k successes; the probability of n − k failures.

**Worked example.** A treatment cures 80% of patients. Five patients are treated. What is the probability that exactly 4 are cured?

P(X = 4) = C(5, 4) × 0.8⁴ × 0.2¹ = 5 × 0.4096 × 0.2 = **0.4096**

**The full distribution for n = 5, p = 0.8:**

| Cured (k) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| P(X = k) | 0.0003 | 0.0064 | 0.0512 | 0.2048 | 0.4096 | 0.3277 |

The probabilities add up to 1. Check this every time.

![Binomial distribution. A bar chart of the binomial distribution for 5 patients with a cure rate of 80 percent. The probabilities of 0 to 5 patients cured are 0.000, 0.006, 0.051, 0.205, 0.410 and 0.328. The bars for 4 and 5 are coloured: the probability of at least 4 cured is 0.737. The expected number is 5 times 0.8, 4.](../../../img/st06-binomial.svg)

**"At least" and "at most".** Add the probabilities of the values you want.

- P(at least 4 cured) = P(4) + P(5) = 0.4096 + 0.3277 = **0.737**
- P(at most 3 cured) = 1 − 0.737 = **0.263**

**"At least one".** Use the complement (chapter 3): P(at least one) = 1 − P(none) = 1 − (1 − p)ⁿ.

*Example.* Two parents each carry one gene for sickle cell disease. Each child has a probability of 1/4 of having the disease. They have 4 children. P(at least one child affected) = 1 − 0.75⁴ = 1 − 0.316 = **0.684**. P(exactly one) = C(4, 1) × 0.25 × 0.75³ = 4 × 0.25 × 0.4219 = **0.422**. Information like this is given with care, by a trained counsellor, and the choices belong to the family.

**In a spreadsheet.** =BINOM.DIST(4;5;0.8;0) gives P(X = 4) = 0.4096. With the last part 1 instead of 0, it gives P(X ≤ 4), the **cumulative** probability.

## 4. Expected number and spread

For X ~ Binomial(n, p):

- **mean** (expected number) = n × p
- **standard deviation** = √(n × p × (1 − p))

*Example.* For 5 patients and p = 0.8: mean = 5 × 0.8 = **4**; SD = √(5 × 0.8 × 0.2) = √0.8 = **0.89**.

The expected number is an average over many groups of 5. In any one group, we may see 3 or 5.

## 5. Is a result unusual?

**Back to the opening case.** n = 10, p = 0.8.

- Expected number cured: 10 × 0.8 = **8**.
- SD: √(10 × 0.8 × 0.2) = √1.6 = **1.26**.
- P(5 or fewer cured) = BINOM.DIST(5;10;0.8;1) = **0.033**.

If the treatment really cures 80%, a result as bad as 5 of 10 happens only about 3 times in 100 groups of 10 patients. This is unusual, but not impossible. Before stopping the treatment, the manager should ask:

- Were the patients different, for example with more severe infections?
- Was the treatment stored and given correctly?
- Is there resistance in this area?
- What happens with the next 20 patients?

This way of thinking, "how surprising would this be if the usual rate were true?", is the base of hypothesis testing in chapter 11.

**Vaccination example.** In a district, 90% of children are fully vaccinated. A nurse visits 10 children at random.

| Question | Answer |
|---|---|
| Expected number vaccinated | 10 × 0.9 = 9 |
| P(all 10 vaccinated) | 0.9¹⁰ = 0.349 |
| P(at least 9) | 0.736 |
| P(8 or fewer) | 1 − 0.736 = 0.264 |

Even when coverage is 90%, finding 2 or more unvaccinated children in 10 happens in about a quarter of visits. One small check cannot judge a district.

## 6. When the binomial does not fit

- **Not independent:** children in one family or one school share exposure. Counts of a contagious disease are usually more spread than the binomial predicts.
- **p not the same:** the cure rate is lower in severe cases; vaccination differs between villages.
- **n not fixed:** the number of cases in a month is not a number of trials. Chapter 7 uses the Poisson distribution for this.

Jacob Bernoulli described repeated trials of this kind in his book *Ars Conjectandi*, published in 1713. Trials with two outcomes are still called Bernoulli trials.

## Common errors

- Forgetting the C(n, k) part of the formula.
- Using the binomial when the events are not independent.
- Adding the wrong values for "at least" or "at most".
- Using BINOM.DIST with 0 when the question asks for a cumulative probability.
- Thinking that the expected number must happen in every group.

## Class activity (15 minutes)

Work in groups of three. In a region, 10% of adults have high blood pressure that has not been found (invented). A community health worker checks 20 adults at a market.

1. Show that the binomial fits, or say why it may not.
2. What is the expected number with high blood pressure, and the SD?
3. Find P(none) with the formula.
4. With a spreadsheet or the table given by the lecturer, find P(4 or more).
5. The worker finds 6. Is this surprising? What might explain it?

*Possible answers:* **1.** n = 20 fixed; two outcomes; p = 0.1 if the adults are like the region; independent if they are not from one family. People who come to a check may be different. **2.** 20 × 0.1 = 2; √(20 × 0.1 × 0.9) = √1.8 = 1.34. **3.** 0.9²⁰ = 0.122. **4.** 0.133. **5.** P(6 or more) is small (about 0.011), so it is surprising. Older people or people who already feel ill may have come; the region's figure may be too low; the machine may read high.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Factorial | The product of all whole numbers from 1 to n | |
| Combination | A way to choose items when the order does not matter | |
| Trial | One time that an outcome is observed | |
| Binomial distribution | The distribution of the number of successes in n independent trials | |
| Expected number | The mean number over many repeats | |
| Cumulative probability | The probability of a value or anything below it | |
| Independent trials | Trials whose results do not affect each other | |

## Self-test

1. Calculate 4! and C(6, 2).
2. A drug causes a rash in 5% of patients. Ten patients take it. Write the four conditions of the binomial for this case.
3. In question 2, find P(no rash) and P(at least one rash).
4. A vaccine protects 90% of children. In a class of 30 vaccinated children, how many would you expect to be unprotected? Give the SD.
5. Seven of 10 patients have side effects with a drug whose usual rate is 20%. Is this surprising? (P(7 or more) = 0.0009.)
6. Why does the binomial not fit the number of measles cases in one school?

### Answers

1. 4! = 24. C(6, 2) = 720 ÷ (2 × 24) = 15.
2. n = 10 fixed; rash or no rash; p = 0.05 for each; independent patients.
3. P(none) = 0.95¹⁰ = 0.599. P(at least one) = 1 − 0.599 = 0.401.
4. 30 × 0.1 = 3; SD = √(30 × 0.1 × 0.9) = √2.7 = 1.64.
5. Very surprising: less than 1 in 1,000 if the rate is 20%. Check the patients, the dose and the batch, and report it.
6. Measles spreads from child to child, so the cases are not independent.

## Reading

- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, chapter 4
- Kirkwood B and Sterne J, *Essential Medical Statistics*, 2nd edition, Blackwell, 2003, chapter 15
