# Chapter 3. Rules of probability

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. explain probability as a number between 0 and 1, and find it from counts;
2. use the rule for "not" (the complement);
3. use the addition rule for "or", for events that can and cannot happen together;
4. use the multiplication rule for "and" when events are independent;
5. read probabilities from a two-way table;
6. draw and use a tree diagram.

## Opening case

A mother of two girls is pregnant again. Her neighbour says: "After two girls, the next one must be a boy." A second neighbour says: "No, she is a girl-family; it will be a girl again." The mother asks the nurse what the chance of a boy really is.

**Discuss:** Do the first two babies change the chance for the third? What would you tell the mother?

## 1. What probability is

A **probability** is a number that says how likely an event is.

- **0** means it cannot happen.
- **1** means it is certain.
- **0.5** means it is as likely to happen as not.

We write P(A) for "the probability of event A". It can be written as a fraction, a decimal or a percentage: 1/4 = 0.25 = 25%.

**Three ways to find a probability:**

| Way | How | Example |
|---|---|---|
| **Equally likely outcomes** | Number of ways it can happen ÷ number of possible outcomes | A fair die shows 6: P = 1/6 |
| **Relative frequency** | How often it happened in many trials | 88 of 1,000 patients had a fall: P ≈ 0.088 |
| **Judgement** | An informed guess | "I think there is a 70% chance that the road is open" |

In health, we mostly use relative frequency. The more observations, the closer the relative frequency comes to the true probability. This is the **law of large numbers**.

**Back to the opening case.** About 105 boys are born for each 100 girls in most populations, so the probability of a boy is about 105 ÷ 205 = 0.51. The sex of earlier children does not change this. Believing that a boy is "due" is called the **gambler's fallacy**.

## 2. Events and the "not" rule

An **event** is one outcome or a group of outcomes. Its **complement**, "not A", is everything else.

**P(not A) = 1 − P(A)**

*Example.* If the probability that a child is fully vaccinated is 0.85, the probability that the child is **not** fully vaccinated is 1 − 0.85 = **0.15**.

This rule is very useful for "at least one". The probability of **at least one** event is 1 − the probability of **none**. You will use it in chapters 6 and 7.

## 3. The addition rule: "or"

![The addition rule. Left, two separate circles for blood group A, 0.30, and blood group O, 0.45, which cannot happen together: the probability of A or O is 0.30 plus 0.45, 0.75. Right, two overlapping circles for smoker, 0.25, and cough, 0.30, with an overlap of 0.15: the probability of smoker or cough is 0.25 plus 0.30 minus 0.15, 0.40. Subtract the overlap, or people in both groups are counted twice.](../../../img/st03-venn.svg)

Two events are **mutually exclusive** if they cannot both happen to the same person at the same time, for example blood group A and blood group O.

**For mutually exclusive events:** P(A or B) = P(A) + P(B)

*Example.* In a group of donors, P(group A) = 0.30 and P(group O) = 0.45. P(A or O) = 0.30 + 0.45 = **0.75**.

**For events that can happen together:** P(A or B) = P(A) + P(B) − P(A and B)

We subtract the overlap, because otherwise the people in both groups are counted twice.

## 4. Two-way tables

A **two-way table** shows two variables together. It is the easiest way to see probabilities in health data.

**Worked example.** 200 adults at a clinic (invented):

| | Cough | No cough | Total |
|---|---|---|---|
| **Smoker** | 30 | 20 | 50 |
| **Non-smoker** | 30 | 120 | 150 |
| **Total** | 60 | 140 | 200 |

Choose one adult at random.

| Question | Calculation | Answer |
|---|---|---|
| P(smoker) | 50 ÷ 200 | 0.25 |
| P(cough) | 60 ÷ 200 | 0.30 |
| P(smoker **and** cough) | 30 ÷ 200 | 0.15 |
| P(smoker **or** cough) | 0.25 + 0.30 − 0.15 | 0.40 |

*Check the last line by counting:* smokers 50, plus non-smokers with a cough 30, gives 80 people. 80 ÷ 200 = **0.40**. The same.

## 5. Independent events and the multiplication rule: "and"

Two events are **independent** if one does not change the probability of the other. The sex of a first baby and the sex of a second baby are independent. So are the results of two fair dice.

**For independent events:** P(A and B) = P(A) × P(B)

*Example.* The probability that a baby is a girl is about 0.49. For two babies of different mothers, P(both girls) = 0.49 × 0.49 = **0.24**.

*Example.* A clinic generator fails on 1 day in 20 (0.05). The backup battery fails on 1 day in 10 (0.10). If they fail independently, P(both fail on the same day) = 0.05 × 0.10 = **0.005**, about 1 day in 200.

**Test for independence in the table.** If smoking and cough were independent, P(smoker and cough) would be 0.25 × 0.30 = 0.075. The real value is 0.15, twice as large. So smoking and cough are **not** independent: they go together.

**Warning.** Many events in health are not independent. Members of a family share genes, food and water. Patients on one ward share nurses and air. If you multiply probabilities of events that are linked, the answer is wrong. Two generators in the same flooded room are not independent.

## 6. Tree diagrams

![Tree diagram. A tree for two births. From the start, two branches of 0.5 lead to boy and girl. From each, two more branches of 0.5 lead to boy and girl. The four paths are boy boy, boy girl, girl boy and girl girl, each 0.5 times 0.5, 0.25. Multiply along a path; add the paths that answer the question.](../../../img/st03-tree.svg)

A **tree diagram** shows events that happen one after another. Each branch has a probability, and the branches from one point add up to 1.

**Worked example.** A woman gives birth twice. Use P(boy) = 0.5 to keep the numbers simple, and assume the births are independent.

| Outcome | Path | Probability |
|---|---|---|
| Boy, boy | 0.5 × 0.5 | 0.25 |
| Boy, girl | 0.5 × 0.5 | 0.25 |
| Girl, boy | 0.5 × 0.5 | 0.25 |
| Girl, girl | 0.5 × 0.5 | 0.25 |
| **Total** | | **1.00** |

- **Multiply along** a path to get the probability of that path.
- **Add down** the paths that answer your question.

P(one boy and one girl) = 0.25 + 0.25 = **0.50**. P(at least one boy) = 1 − P(girl, girl) = 1 − 0.25 = **0.75**.

Tree diagrams also work when the second branch depends on the first. Chapter 4 uses them for this.

## 7. Probability and risk in words

People understand numbers better as **natural frequencies**: "15 of every 100" is clearer than "a probability of 0.15". When you explain a risk to a patient:

- give the number out of 100 or out of 1,000;
- use the same denominator for each option;
- say the time: "in the next five years";
- avoid words such as "rare" or "likely" alone, because people read them very differently.

## Common errors

- Adding probabilities of events that can happen together, without subtracting the overlap.
- Multiplying probabilities of events that are not independent.
- Believing that past results change the chance of an independent event (the gambler's fallacy).
- Giving a probability greater than 1 or less than 0. Check every answer.
- Forgetting that the branches from one point of a tree must add up to 1.

## Class activity (15 minutes)

Work in groups of three. In a district survey (invented), 400 children were checked for anaemia and for worms.

| | Worms | No worms | Total |
|---|---|---|---|
| **Anaemia** | 60 | 40 | 100 |
| **No anaemia** | 60 | 240 | 300 |
| **Total** | 120 | 280 | 400 |

1. Find P(anaemia), P(worms) and P(anaemia and worms).
2. Find P(anaemia or worms) in two ways.
3. Are anaemia and worms independent? Show why.
4. What could explain the link? Is it proof that worms cause anaemia?

*Possible answers:* **1.** 100 ÷ 400 = 0.25; 120 ÷ 400 = 0.30; 60 ÷ 400 = 0.15. **2.** 0.25 + 0.30 − 0.15 = 0.40; or (60 + 40 + 60) ÷ 400 = 160 ÷ 400 = 0.40. **3.** If independent, 0.25 × 0.30 = 0.075. The real value is 0.15, so they are not independent. **4.** Worms such as hookworm can cause blood loss. Poverty, poor food and no clean water can also cause both. A link is not proof of cause (chapter 13).

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Probability | A number from 0 to 1 that says how likely an event is | |
| Event | An outcome, or a group of outcomes | |
| Complement | Everything that is not the event | |
| Mutually exclusive | Cannot happen at the same time | |
| Independent | One event does not change the probability of the other | |
| Two-way table | A table of two variables together | |
| Tree diagram | A drawing of events one after another, with a probability on each branch | |
| Relative frequency | How often something happened, divided by the number of trials | |
| Natural frequency | A probability given as "so many out of 100 or 1,000" | |
| Gambler's fallacy | The false belief that past results change the chance of an independent event | |

## Self-test

1. P(rain tomorrow) = 0.35. What is P(no rain)?
2. In a clinic, P(diabetes) = 0.12, P(high blood pressure) = 0.20 and P(both) = 0.06. Find P(diabetes or high blood pressure).
3. Are diabetes and high blood pressure independent in question 2? Show why.
4. A test kit is faulty with probability 0.02. A nurse uses two kits from different boxes. Find P(both faulty) and P(at least one faulty), if they are independent.
5. A family has three children. Using P(boy) = 0.5, find P(all three girls) and P(at least one boy).
6. Why should we not multiply the probability of measles in two children of the same house?

### Answers

1. 1 − 0.35 = 0.65.
2. 0.12 + 0.20 − 0.06 = 0.26.
3. If independent, 0.12 × 0.20 = 0.024. The real value is 0.06, so they are not independent.
4. Both: 0.02 × 0.02 = 0.0004. At least one: 1 − 0.98 × 0.98 = 1 − 0.9604 = 0.0396.
5. All girls: 0.5 × 0.5 × 0.5 = 0.125. At least one boy: 1 − 0.125 = 0.875.
6. Measles spreads in the house, so if one child has it, the other is much more likely to get it. The events are not independent.

## Reading

- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, chapter 3
- Spiegelhalter D, *The Art of Statistics: Learning from Data*, Pelican, 2019, chapter 8
- Gigerenzer G, *Reckoning with Risk: Learning to Live with Uncertainty*, Penguin, 2003
