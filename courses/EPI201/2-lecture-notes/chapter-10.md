# Chapter 10. Chance, bias and confounding

**Suggested time:** 2 hours

## Outcomes

By the end of this chapter you will be able to:

1. name the three explanations to rule out before believing a link: chance, bias and confounding;
2. use a confidence interval and a p-value to judge chance, and explain why sample size matters;
3. describe selection bias and information bias, with examples;
4. explain non-differential misclassification and its effect;
5. explain confounding, and recognise it in a stratified table;
6. calculate a Mantel-Haenszel odds ratio, and tell confounding from effect modification;
7. name the ways to prevent and control confounding.

## Opening case

A case-control study of lung cancer finds that people who drink alcohol have twice the odds of lung cancer (OR 2.16). A newspaper writes: "Alcohol causes lung cancer." A nurse in the class says: "But people who drink also smoke more."

**Discuss:** How could smoking make alcohol look like a cause? How would you check?

## 1. Three questions before a cause

![Three questions before a cause. Three cards in a row. Chance: random error, smaller in large studies; check the confidence interval. Bias: systematic error from selection or information; prevent it by design. Confounding: a third factor linked to both exposure and outcome; stratify, adjust or randomise. Only then judge cause, in chapter 11.](../../../img/ep10-three.svg)

When a study finds a link between an exposure and an outcome, ask three questions before thinking about cause (chapter 11):

| Question | Kind of error | What it does |
|---|---|---|
| **Could it be chance?** | Random error | Small samples give results that jump about around the truth |
| **Could it be bias?** | Systematic error | The way the study chose people or measured things pushed the result one way |
| **Could it be confounding?** | Mixing of effects | A third factor, linked to both, explains the link |

A larger study reduces **random error**, but not **systematic error**: a biased study with a million people is precisely wrong.

## 2. Chance

STA201, chapters 10 and 11, explained confidence intervals and p-values. In short:

- A **95% confidence interval** shows the values that fit the data. If the interval for a ratio does not include 1, the link is unlikely to be due to chance alone.
- A **p-value** is the probability of a result at least this far from "no effect", if there were really no effect. A small p-value (for example below 0.05) makes chance an unlikely explanation. It does **not** measure the size or importance of the effect, or rule out bias.
- **Sample size and power.** A small study may miss a real effect (a **type II error**). Before a study, calculate the sample size needed to find an effect of a size that matters, with a power of 80% or 90%.

*Example.* Two studies find the same OR of 2.0. Study A has 50 cases: 95% CI 0.8 to 5.0. Study B has 500 cases: CI 1.6 to 2.5. Both point to the same effect; only study B rules out chance with confidence. "No significant link" in study A does not mean "no link".

## 3. Selection bias

**Selection bias** happens when the people in a study differ from the population in a way that is linked to both exposure and outcome.

| Kind | Example |
|---|---|
| **Choice of controls** | Hospital controls in a study of smoking include many patients with heart disease, who smoke more. The OR for lung cancer is too low. |
| **Non-response** | In a survey of alcohol, heavy drinkers are less likely to answer. Drinking seems rarer than it is. |
| **Loss to follow-up** | In a cohort, sick quarry workers leave and are not traced (chapter 8). |
| **Healthy worker effect** | Workers are healthier than the general population (chapter 8). |
| **Volunteers** | People who volunteer for screening are often healthier and better educated. |
| **Berkson's bias** | In hospital studies, people with two conditions are more likely to be admitted, so a link appears that is not in the community. Described by Joseph Berkson in 1946. |

Selection bias is hard to fix once data are collected. Prevent it with a good design: choose controls from the same population as cases, aim for a high response, and trace everyone.

## 4. Information bias

**Information bias** (or measurement bias) happens when exposure or outcome is measured wrongly.

| Kind | Example |
|---|---|
| **Recall bias** | Mothers of babies with a birth defect remember medicines in pregnancy better (chapter 7) |
| **Interviewer bias** | An interviewer probes cases more |
| **Social desirability** | People under-report smoking, alcohol or sex, and over-report hand washing |
| **Faulty instruments** | A blood pressure machine that reads 10 mmHg too high |
| **Observer bias** | A doctor who knows the treatment judges the outcome differently (chapter 9) |

![Misclassification. Three panels with bar heights for an odds ratio. The true OR is 3.0. With the same errors in both groups, non-differential misclassification, it is pushed toward 1, here 1.8. When errors differ between groups, differential misclassification, it can be pushed either way, here 1.2 or 4.5. A dashed line marks an OR of 1. Values are invented.](../../../img/ep10-misclass.svg)

**Misclassification** puts people in the wrong group.

- **Non-differential misclassification**: errors are the **same** in both groups being compared. For a yes-or-no exposure, this usually pushes the result **toward no effect** (toward an OR or RR of 1). A real link may be missed.
- **Differential misclassification**: errors **differ** between the groups (for example recall bias). The result can be pushed **either way**, toward or away from 1.

**Prevention:** clear definitions; the same questions, in the same way, for everyone; checked and calibrated instruments; records made before the outcome; blinded interviewers and assessors; testing the questionnaire first.

## 5. Confounding

![A confounder. Three boxes. Smoking, the confounder, is at the top. A line joins it to drinking alcohol, the exposure, because drinkers smoke more. An arrow joins it to lung cancer, the outcome, because smoking causes it. A dashed arrow from alcohol to lung cancer shows the crude OR of 2.16. Within smokers and within non-smokers, the OR is 1.0.](../../../img/ep10-confounder.svg)

A **confounder** is a third factor that:

1. is linked to the **exposure**;
2. is a cause (or a marker of a cause) of the **outcome**, also in people without the exposure;
3. is **not** a step between exposure and outcome.

**Back to the opening case.** Smoking is linked to drinking (drinkers smoke more), smoking causes lung cancer, and smoking is not a step by which alcohol causes cancer. So smoking can **confound** the link between alcohol and lung cancer.

**Checking by stratification.** Split the data by the confounder, and calculate the OR inside each layer (stratum).

| | Smokers: cases | Smokers: controls | Non-smokers: cases | Non-smokers: controls |
|---|---|---|---|---|
| **Drink alcohol** | 80 | 40 | 10 | 15 |
| **Do not** | 20 | 10 | 90 | 135 |
| **OR in the stratum** | (80 × 10) ÷ (40 × 20) = **1.0** | | (10 × 135) ÷ (15 × 90) = **1.0** | |

All together: drinkers 90 cases and 55 controls; non-drinkers 110 cases and 145 controls. Crude OR = (90 × 145) ÷ (55 × 110) = **2.16**.

Inside each stratum the OR is **1.0**: among smokers, and among non-smokers, alcohol shows **no link** with lung cancer. The crude OR of 2.16 came from smoking. (The data are invented. Real studies have found that once smoking is properly controlled, alcohol has little or no link with lung cancer, though it causes cancers of the mouth, throat, liver and breast.)

**The Mantel-Haenszel odds ratio** combines the strata into one adjusted OR:

OR(MH) = Σ (a × d ÷ n) ÷ Σ (b × c ÷ n)

where, in each stratum, a = exposed cases, b = exposed controls, c = unexposed cases, d = unexposed controls, and n = the total of the stratum.

- Smokers (n = 150): a × d ÷ n = 80 × 10 ÷ 150 = 5.33; b × c ÷ n = 40 × 20 ÷ 150 = 5.33
- Non-smokers (n = 250): 10 × 135 ÷ 250 = 5.40; 15 × 90 ÷ 250 = 5.40
- OR(MH) = (5.33 + 5.40) ÷ (5.33 + 5.40) = **1.0**

**Rule of thumb.** If the adjusted result differs from the crude result by more than about 10%, confounding is important, and the adjusted result should be reported.

Confounding can make a link **appear**, **disappear**, grow, shrink or even **reverse** (Simpson's paradox, STA201, chapter 13). Age, sex and wealth are common confounders. In chapter 4, age confounded the comparison of two districts.

## 6. Effect modification

Sometimes the OR **differs** between strata, and the difference is real, not a result of mixing. This is **effect modification** (or interaction): the effect of the exposure **depends on** a third factor.

*Example.* Asbestos raises the risk of lung cancer a little in non-smokers, but a great deal in smokers: the two together are far worse than either alone.

| | Confounding | Effect modification |
|---|---|---|
| Stratum results | About the same as each other, but different from the crude | Different from each other |
| What to report | One adjusted result | A result for each stratum |
| Meaning | A bias to remove | A real finding to describe |

## 7. Controlling confounding

| Stage | Method | How it works | Limit |
|---|---|---|---|
| **Design** | Randomisation | Spreads all confounders evenly, known or not | Only in trials |
| | Restriction | Study only one group, for example only non-smokers | Results apply only to that group |
| | Matching | Choose controls like the cases (chapter 7) | Matched factors cannot be studied |
| **Analysis** | Stratification | Results inside each layer, then combined (Mantel-Haenszel) | Few factors at a time |
| | Standardisation | Apply rates to one standard population (chapter 4) | Mainly for age |
| | Multivariable models | Regression adjusts for many factors together | Needs large numbers and skill |

No method controls a confounder that was **not measured**, except randomisation. Observational studies always carry the risk of **residual confounding**.

## Common errors

- Thinking that a significant p-value rules out bias and confounding.
- Thinking that a large study cannot be biased.
- Thinking that misclassification always makes an effect look bigger.
- Adjusting for a factor that is a step on the causal path (for example adjusting for blood pressure when studying salt and stroke).
- Calling every difference between strata confounding.

## Class activity (15 minutes)

Work in groups of three. A cohort finds that coffee drinkers have more heart attacks (crude RR 1.8). The data, split by smoking (invented), give an RR of 1.1 among smokers and 1.0 among non-smokers.

1. Is smoking a confounder here? Check the three conditions.
2. What would you report as the effect of coffee?
3. Give one way to control smoking at the design stage, and one at the analysis stage.
4. The study asked people how much coffee they drank by a questionnaire, with errors that were the same for people with and without heart attacks. What does this do to the result?

*Possible answers:* **1.** Yes: smoking is linked to coffee drinking, causes heart attacks, and is not a step between coffee and heart attack. The crude RR (1.8) differs from the stratum RRs (1.0 and 1.1). **2.** An adjusted RR of about 1.0 to 1.1: little or no effect of coffee. **3.** Design: restriction to non-smokers, or matching. Analysis: stratification with a Mantel-Haenszel RR, or regression. **4.** It is non-differential misclassification: it usually pushes the result toward 1, so a small real effect might be hidden.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Random error | Error due to chance, smaller in larger studies | |
| Systematic error (bias) | Error that pushes the result one way | |
| Selection bias | Bias from the way people enter or stay in a study | |
| Information bias | Bias from measuring exposure or outcome wrongly | |
| Misclassification | Putting a person in the wrong group | |
| Confounder | A third factor, linked to exposure and outcome, that mixes their link | |
| Stratification | Analysing the data separately in layers of a factor | |
| Mantel-Haenszel odds ratio | An odds ratio adjusted over strata | |
| Effect modification | When the effect of an exposure depends on a third factor | |
| Residual confounding | Confounding left after adjustment | |

## Self-test

1. Name the three explanations to rule out before a link is judged causal.
2. Does a larger sample size reduce bias? Explain.
3. Give one example of selection bias and one of information bias.
4. In a study, the errors in measuring exposure are the same for cases and controls. What usually happens to the OR?
5. Which three conditions make a factor a confounder?
6. A crude OR is 3.0. The ORs in two strata of age are 3.1 and 2.9. Is age a confounder?
7. Name two ways to control confounding in the analysis.

### Answers

1. Chance, bias and confounding.
2. No. It reduces random error only. A biased design stays biased however many people are included.
3. For example: selection bias, hospital controls who smoke more; information bias, recall bias in mothers of babies with birth defects.
4. It is pushed toward 1 (non-differential misclassification).
5. It is linked to the exposure; it is a cause of the outcome, also among the unexposed; it is not on the causal path between exposure and outcome.
6. No, not important: the stratum ORs are almost the same as the crude OR.
7. Any two: stratification with a Mantel-Haenszel estimate, standardisation, multivariable regression.

## Reading

- Bonita R, Beaglehole R and Kjellström T, *Basic Epidemiology*, 2nd edition, WHO, 2006, free at who.int, chapter 3
- CDC, *Principles of Epidemiology in Public Health Practice*, 3rd edition, free at cdc.gov, lesson 1
- Grimes D A and Schulz K F, Bias and causal associations in observational research, *The Lancet*, 2002
- Mantel N and Haenszel W, Statistical aspects of the analysis of data from retrospective studies of disease, *Journal of the National Cancer Institute*, 1959
