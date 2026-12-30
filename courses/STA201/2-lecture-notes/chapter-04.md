# Chapter 4. Conditional probability and Bayes' theorem

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. explain what "the probability of A given B" means;
2. calculate a conditional probability from a two-way table and with the formula;
3. show that P(A given B) and P(B given A) are usually different;
4. use the general multiplication rule and the rule of total probability;
5. use Bayes' theorem, with natural frequencies and with the formula;
6. recognise the common mistakes with conditional probability.

## Opening case

A newspaper reports: "70% of people who died of lung cancer last year were smokers." A reader writes on social media: "So 70% of smokers will die of lung cancer!" Another reader answers: "And 30% of non-smokers too!"

**Discuss:** Are these the same statement? What would you need to know to find the chance that a smoker dies of lung cancer?

## 1. "Given that"

A **conditional probability** is the probability of an event when we already know that another event has happened.

**P(A | B)** is read "the probability of A given B". The line | means "given that".

Knowing B makes the world smaller: we look only at the people with B.

**Worked example.** The clinic table of chapter 3:

| | Cough | No cough | Total |
|---|---|---|---|
| **Smoker** | 30 | 20 | 50 |
| **Non-smoker** | 30 | 120 | 150 |
| **Total** | 60 | 140 | 200 |

| Question | Look only at | Answer |
|---|---|---|
| P(cough \| smoker) | the 50 smokers | 30 ÷ 50 = **0.60** |
| P(cough \| non-smoker) | the 150 non-smokers | 30 ÷ 150 = **0.20** |
| P(smoker \| cough) | the 60 with a cough | 30 ÷ 60 = **0.50** |

A smoker in this clinic is three times as likely to have a cough as a non-smoker (0.60 ÷ 0.20 = 3).

**The formula:**

P(A | B) = P(A and B) ÷ P(B)

*Check:* P(cough | smoker) = P(cough and smoker) ÷ P(smoker) = 0.15 ÷ 0.25 = **0.60**. The same as the count.

**Independence again.** A and B are independent when P(A | B) = P(A): knowing B changes nothing. Here P(cough | smoker) = 0.60 but P(cough) = 0.30, so they are not independent.

## 2. Reversing the condition

![Reversing a condition. Left: the probability of cough given smoker looks at the 50 smokers, of whom 30 cough: 30 divided by 50 is 0.60. Right: the probability of smoker given cough looks at the 60 people with a cough, of whom 30 smoke: 30 divided by 60 is 0.50. Always say which group you are looking at.](../../../img/st04-reverse.svg)

**P(A | B) is usually not the same as P(B | A).**

- P(cough | smoker) = 0.60: most smokers in this clinic cough.
- P(smoker | cough) = 0.50: only half of those who cough smoke.

The two numbers answer different questions, because they look at **different groups**: the first at smokers, the second at people with a cough.

**Back to the opening case.** "70% of people who died of lung cancer were smokers" is P(smoker | died of lung cancer). The reader turned it into P(died of lung cancer | smoker). That is a different number. It depends on how many people smoke, and how many die of lung cancer. It is much smaller than 70%, although smoking still raises the risk greatly.

**A mistake in court.** In England in 1999, a mother was convicted of killing her two babies. An expert said that two sudden infant deaths in one family had a chance of "1 in 73 million". He multiplied the probabilities as if the two deaths were independent, though deaths in one family share genes and conditions (chapter 3). The court also confused the chance of the evidence if she was innocent with the chance that she was innocent. The Royal Statistical Society protested in 2001, and the conviction was overturned on appeal in 2003. Reversing a condition can destroy a life.

## 3. The general multiplication rule

When events are not independent:

**P(A and B) = P(A) × P(B | A)**

*Example.* 10% of patients on a surgical ward have diabetes. Of those with diabetes, 20% get a wound infection. P(diabetes and wound infection) = 0.10 × 0.20 = **0.02**: 2 patients in every 100.

This is the rule that tree diagrams use when the second branch depends on the first.

## 4. The rule of total probability

![Total probability and Bayes. A tree with natural frequencies for 1,000 samples. 600 come from ward A, of which 30 are contaminated and 570 clean. 400 come from ward B, of which 40 are contaminated and 360 clean. In all, 70 are contaminated, and 40 of them come from B: 40 divided by 70 is 0.57. The probability of contamination is 0.03 plus 0.04, 0.07; the probability of ward B given contamination is 0.04 divided by 0.07, 0.57.](../../../img/st04-tree.svg)

**Worked example.** A hospital laboratory receives samples from two wards. 60% come from ward A, and 5% of these are contaminated. 40% come from ward B, and 10% of these are contaminated. What is the probability that a sample is contaminated?

Add the paths that end in "contaminated":

P(contaminated) = P(A) × P(cont. | A) + P(B) × P(cont. | B)  
= 0.60 × 0.05 + 0.40 × 0.10  
= 0.03 + 0.04 = **0.07**

So 7% of all samples are contaminated.

## 5. Bayes' theorem

Now reverse the question. A sample **is** contaminated. What is the probability that it came from ward B?

**Bayes' theorem:**

P(B | contaminated) = P(B) × P(cont. | B) ÷ P(contaminated)  
= 0.04 ÷ 0.07 = **0.57**

Although only 40% of samples come from ward B, 57% of the contaminated ones do. Ward B should look at how it takes samples.

**The same with natural frequencies.** Imagine 1,000 samples.

| | Samples | Contaminated |
|---|---|---|
| Ward A | 600 | 600 × 0.05 = 30 |
| Ward B | 400 | 400 × 0.10 = 40 |
| **Total** | **1,000** | **70** |

Of the 70 contaminated samples, 40 are from ward B: 40 ÷ 70 = **0.57**.

Studies by Gerd Gigerenzer and Ulrich Hoffrage (1995) showed that doctors and students solve such problems much more often with natural frequencies than with the formula. Use them to explain, and use the formula to check.

**The general form.** For an event H (for example "has the disease") and evidence E (for example "test positive"):

P(H | E) = P(H) × P(E | H) ÷ P(E)

- **P(H)** is the **prior**: what we believed before the evidence.
- **P(H | E)** is the **posterior**: what we believe after it.

The minister Thomas Bayes wrote the idea; it was published after his death, in 1763. Chapter 5 uses it for every diagnostic test.

## 6. Common mistakes

| Mistake | What happens | Example |
|---|---|---|
| **Reversing the condition** | P(A \| B) is taken as P(B \| A) | "Most people with lung cancer smoked, so most smokers get lung cancer" |
| **Ignoring the base rate** | The prior is forgotten | "The test is 95% accurate, so a positive result means 95% chance of disease" (chapter 5) |
| **Wrong group** | The question looks at the wrong people | "Most accidents happen near home, so driving far is safer." Most driving is near home |
| **Assuming independence** | Linked events are multiplied | Two deaths in one family, two patients on one ward |

**A good habit:** before you answer, say in words which group you are looking at. "Of the people who …, how many …?"

## Common errors

- Writing P(A | B) when the question asks for P(B | A).
- Dividing by the total of the table instead of by the total of the group given.
- Forgetting a path in the rule of total probability.
- Thinking that a conditional probability shows cause.

## Class activity (15 minutes)

Work in groups of three. In a district (invented), 2% of pregnant women have syphilis. A rapid test is positive in 90% of women who have syphilis. It is also positive in 3% of women who do not.

1. Imagine 10,000 pregnant women. Fill in this table.

| | Test positive | Test negative | Total |
|---|---|---|---|
| Syphilis | | | |
| No syphilis | | | |
| Total | | | 10,000 |

2. A woman's test is positive. What is the probability that she has syphilis?
3. Why is the answer much lower than 90%?
4. What should the clinic do after a positive rapid test?

*Possible answers:* **1.** Syphilis: 200 women; positive 180, negative 20. No syphilis: 9,800; positive 294, negative 9,506. Totals: positive 474, negative 9,526. **2.** 180 ÷ 474 = **0.38**. **3.** Few women have syphilis, so the false positives from the many healthy women (294) are more than the true positives (180). **4.** Follow the national guideline. Many treat at once in pregnancy because the harm of untreated syphilis to the baby is great and the treatment is safe, and they confirm with a second test. The decision weighs harms, not only probabilities (chapter 5).

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Conditional probability | The probability of an event given that another has happened | |
| Given that | Knowing that something is true | |
| Total probability | Adding the paths that lead to an event | |
| Bayes' theorem | A rule to reverse a conditional probability | |
| Prior probability | What we believe before the new evidence | |
| Posterior probability | What we believe after the new evidence | |
| Base rate | How common a condition is in the group | |
| Natural frequencies | Counts out of a round number, such as 1,000 | |

## Self-test

1. In the clinic table, find P(no cough | non-smoker).
2. 30% of a ward's patients are over 70. Of those over 70, 15% fall in a month. What is P(over 70 and falls)?
3. Explain in one sentence why P(pregnant | woman) and P(woman | pregnant) are different.
4. Clinic X does 70% of a district's deliveries and has a bleeding rate of 4%. Clinic Y does 30% and has a rate of 8%. What percentage of all deliveries in the district have bleeding?
5. A woman in question 4 had bleeding. What is the probability that she delivered at clinic Y?
6. Name two common mistakes with conditional probability.

### Answers

1. 120 ÷ 150 = 0.80.
2. 0.30 × 0.15 = 0.045.
3. Few women are pregnant at a given time, but every pregnant person is a woman: P(pregnant | woman) is small, P(woman | pregnant) is 1.
4. 0.70 × 0.04 + 0.30 × 0.08 = 0.028 + 0.024 = 0.052, so 5.2%.
5. 0.024 ÷ 0.052 = 0.46.
6. Any two: reversing the condition; ignoring the base rate; looking at the wrong group; assuming independence.

## Reading

- Gigerenzer G and Hoffrage U, How to improve Bayesian reasoning without instruction: frequency formats, *Psychological Review*, 1995
- Royal Statistical Society, statement on the misuse of statistics in the courts, 2001, free at rss.org.uk
- Diez D, Çetinkaya-Rundel M and Barr C, *OpenIntro Statistics*, 4th edition, 2019, free at openintro.org, chapter 3
- Spiegelhalter D, *The Art of Statistics*, Pelican, 2019, chapter 8
