## Answers to the practice material

These answers are for the lecturer. Give them after the session, and not before.

### Session 2

Many solutions are right. Look for one pattern in all names. Example: Notes: `ICT100_Notes_2026-09-07.txt`. The three texts of assignment 1 become v01, v02 and v03, and the first two go to Archive. The private list does not belong in the folder of the course. For the hunt, hide three files in deep folders and let students search by name and by a word in the text.

### Session 3

The text has **10 double spaces** and **9 empty paragraphs**. There are two spaces before a point or comma ("13.00 ." and "found it ,"), one spelling mistake ("Teh"), a title in capital letters, five headings made by hand and a list with typed numbers.

### Session 4

The table should look like this. The last column is an extra for quick students: people divided by points.

| Part | Working points | People | Walk (minutes) | People for each point |
|---|---|---|---|---|
| North | 9 | 1,800 | 6 | 200 |
| South | 4 | 2,400 | 19 | 600 |
| East | 7 | 2,100 | 9 | 300 |
| West | 5 | 1,500 | 12 | 300 |
| **Total** | **25** | **7,800** |  | **312** |

### Session 5

| Cell | Error | Repair |
|---|---|---|
| B3 | 25 is stored as text, so the total in B7 leaves it out | Type the number 25 again, with the format Number |
| E2 and E3 | The address of the discount rate moves down. E3 looks at the empty cell G2 and gives 0 | `=D2*$G$1`, copied down |
| D4 | There is no =, so the cell shows the text and the total leaves it out | `=B4*C4` |
| D5 | The price is typed inside the formula. A new price in C5 changes nothing | `=B5*C5` |
| D7 | The range is too short. Erasers are missing | `=SUM(D2:D6)` |
| B8 | It divides by the empty cell C7 | `=D7/B7` |

After the repair: number sold 109, sales 124.00, discount 12.40, average price 1.14. Two errors can be seen at once: B8, and D4, which also gives `#VALUE!` in E4 and E7. The other four (B3, E2 and E3, D5, D7) give no message. This is the answer to the report question.

### Session 6

The results of the class list stand in chapter 6. In the sheet Sales, C2 is `=VLOOKUP(A2,Prices.$A$2:$C$7,3,0)` in LibreOffice, and `=VLOOKUP(A2,Prices!$A$2:$C$7,3,0)` in Excel and Google Sheets.

| Code | Number | Price | Sales |
|---|---|---|---|
| P03 | 5 | 0.80 | 4.00 |
| P01 | 20 | 0.50 | 10.00 |
| P06 | 2 | 9.50 | 19.00 |
| P02 | 8 | 1.20 | 9.60 |
| P09 | 1 | `#N/A` | `#N/A` |

Code P09 does not exist. The other four rows give 42.60. Ask: is it good or bad that the program shows an error here?

### Session 7

COUNT gives 21 and COUNTA gives 23 for the column Age, so two ages are text: visitor 5 ("27 years") and visitor 16. The ages 171 and -5 are impossible. They are left empty, with the note "ask". The age of visitor 13 is missing. Record 11 is there twice. Riverside is written in four ways (one with a space at the end), Hilltop in two and Lakeview in two.

After cleaning: 23 visitors.

| Town | Visitors |
|---|---|
| Riverside | 10 |
| Hilltop | 7 |
| Lakeview | 6 |
| **Total** | **23** |

20 ages are known. Their average is 32.0 and their median is 30. A student who changed 171 to 17 has guessed. Discuss why this is not honest.

### Session 9

| No. | Owner |
|---|---|
| 1 | example.edu |
| 2 | mybank.example |
| 3 | help-login.test |
| 4 | town.example |
| 5 | win-prize.test |
| 6 | phone-shop.example |
| 7 | example-support.test |
| 8 | school.example |
| 9 | school-forms.test |
| 10 | account-check.test |

Number 9 has the name school.example only in the path, after the slash. Everyone can write any words there. For the trouble workshop, make three faults, for example: Wi-Fi off on one computer, flight mode on a phone, and the cable of the router taken out.

### Session 10

1. False. Space agencies such as NASA explain that it is much too narrow to be seen from so far away.
2. False. Influenza is caused by a virus, and antibiotics act on bacteria (WHO).
3. True. WHO declared in 1980 that it was eradicated. A few laboratories keep the virus.
4. False. Pictures of brain activity show that we use all parts, though not all at the same moment.
5. True. About 6.3 billion people, or 76% (ITU, Facts and Figures 2026).
6. No trusted health source supports it. A warm drink can feel good. The best protection is the vaccine (WHO).

**Printed answer:** one byte has 8 bits and not 10. A gigabyte has 1,000 megabytes and not 1,000 kilobytes. The reference is invented: neither the title nor the journal can be found. The other sentences are right.

### Session 12

| No. | Decision | Reason |
|---|---|---|
| 1 | False | Hurry, small fee, owner is pay-now.test |
| 2 | Probably real | No hurry, no link, no secrets. Open the library site by yourself |
| 3 | Warning | The message can be real, but somebody else has your password. Give nobody the code, and change the password |
| 4 | False until checked | New number, money, hurry. Call the old number |
| 5 | False | Gift cards, strange address, no calls allowed |
| 6 | Probably real | Asks for nothing. Check the notice board |
| 7 | False | Fear and hurry. Close the tab |
| 8 | Check by another way | A false code can be glued over the right one. Use the machine or the official app |
| 9 | False | The attachment is a program |
| 10 | False | No bank asks for the code. End the call, and ring the number on your card |

