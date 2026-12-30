### Section B. Short answers (16 marks)

**17.** (i) Name two measures of the centre and two measures of spread. Say when the median is better than the mean. (ii) Find the median and the interquartile range of 2, 3, 3, 4, 5, 6, 9. Show the way. (4 marks)

**18.** (i) Write the formula for P(A given B), and explain in one sentence why P(A given B) and P(B given A) are usually different. (ii) In a clinic, 60 of 300 patients have diabetes, and 15 of these have a foot ulcer. 6 of the 240 patients without diabetes have a foot ulcer. Find P(ulcer given diabetes) and P(diabetes given ulcer). (4 marks)

**19.** (i) Explain sensitivity and positive predictive value, with one sentence each. (ii) A test has a sensitivity of 90% and a specificity of 80%. The prevalence is 10%. Make the two-by-two table for 1,000 people and calculate the PPV. (4 marks)

**20.** (i) Name the three conditions of the Poisson distribution. (ii) An ambulance service receives on average 4 calls an hour. Find P(no call in an hour) and P(exactly 2 calls in an hour). (iii) One evening, 4 calls come in 15 minutes. Is this surprising? Is a Poisson model still good for that evening? Explain. P(4 or more | λ = 1) = 0.019. (4 marks)

### Section C. Case (8 marks)

**21.** This story is invented. (8 marks)

> *A district holds a screening day for diabetes. 400 adults come. The screening test is positive in 52 of them. A full diagnostic test later shows that 30 of the 52 have diabetes, and that 10 of the 348 with a negative screening test also have diabetes.*

(a) Make the two-by-two table of the screening test against the true condition. (1 mark)  
(b) Calculate the sensitivity and the specificity, showing the way. (2 marks)  
(c) Calculate the PPV. Explain what it means to a man whose screening test was positive, in two plain sentences. (2 marks)  
(d) The district plans the same screening in a village where about 2% of adults have diabetes. Will the PPV rise or fall? Calculate it for 1,000 adults, and give one piece of advice to the district. (3 marks)

## Marking guide

{{KEY}}

### Section B

Accept other words with the same meaning. Language errors cost no marks when the meaning is clear. Give the mark for the method when the arithmetic has one small slip.

**17.** (i) Centre: two of mean, median, mode. Spread: two of range, IQR, SD, variance (1). The median is better when the data are skewed or have extreme values (1). (ii) Median 4 (1). Lower half 2, 3, 3: Q1 = 3. Upper half 5, 6, 9: Q3 = 6. IQR = 3 (1). *Accept spreadsheet quartiles 3 and 5.5, IQR 2.5, if the method is named.*

**18.** (i) P(A given B) = P(A and B) ÷ P(B) (1). They look at different groups: the first at those with B, the second at those with A (1). (ii) P(ulcer given diabetes) = 15 ÷ 60 = 0.25 (1). P(diabetes given ulcer) = 15 ÷ (15 + 6) = 15 ÷ 21 = 0.71 (1).

**19.** (i) Sensitivity: of the people with the condition, the share who test positive (1). PPV: of the people who test positive, the share who have the condition (1). (ii) Condition: 100; positive 90, negative 10. No condition: 900; positive 180, negative 720 (1). PPV = 90 ÷ 270 = 0.33 (1).

**20.** (i) One at a time; independent; constant average rate (1 for all three). (ii) P(0) = e^(−4) = 0.018 (1). P(2) = e^(−4) × 4² ÷ 2 = 0.018 × 8 = 0.147 (1). Accept 0.146 or 0.15. (iii) For 15 minutes, λ = 1, and P(4 or more) = 0.019, so it is surprising. The calls may come from one event, such as a road accident, so they are not independent, and the Poisson does not fit that evening (1).

### Section C

**21.** (a) Positive: 30 with diabetes, 22 without (total 52). Negative: 10 with diabetes, 338 without (total 348). Totals: 40 with diabetes, 360 without, 400 in all (1).

(b) Sensitivity = 30 ÷ 40 = 0.75 (1). Specificity = 338 ÷ 360 = 0.94 (1).

(c) PPV = 30 ÷ 52 = 0.58 (1). For example: "Of 100 people with a positive screening test like yours, about 58 have diabetes and 42 do not. We need the full test to be sure." (1)

(d) It falls (1). Of 1,000 adults: 20 with diabetes give 0.75 × 20 = 15 true positives; 980 without give about 0.06 × 980 = 60 false positives; PPV = 15 ÷ 75 = 0.20 (1). Advice, one of: confirm every positive result with the full test before any treatment; screen first the adults at higher risk, such as those who are older, overweight or with a family history; explain to people that a positive screening test is not a diagnosis (1).
