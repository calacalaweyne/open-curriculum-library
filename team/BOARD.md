# Team board

This folder is for the committee only. It must never go to main.

## Current course

ENG101, English for Academic Study I, 3 credits (3-0-0), Nursing semester 1. Shared with other programs. Claimed by Team 1 on 2026-12-25 with the branch `course-ENG101`.

## Task list

| Task | Responsible role | Status | Review round |
|---|---|---|---|
| (a) Check the outline, alignment table and chapter plan | Curriculum designer | Approved | 2 |
| (b) Chapter 1: Learning in a second language (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | Approved | 2 |
| (b) Chapter 2: Reading for the main idea (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | In progress | 0 |
| (b) Chapter 3: Sentences that work (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | Open | 0 |
| (b) Chapter 4: Talking about the past (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | Open | 0 |
| (b) Chapter 5: Medical word parts I (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | Open | 0 |
| (b) Chapter 6: Listening and note taking (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | Open | 0 |
| (b) Chapter 7: The paragraph (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | Open | 0 |
| (b) Chapter 8: Reading charts and instructions (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | Open | 0 |
| (b) Chapter 9: Medical word parts II (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | Open | 0 |
| (b) Chapter 10: Asking questions (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | Open | 0 |
| (b) Chapter 11: Comparing and explaining causes (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | Open | 0 |
| (b) Chapter 12: Editing your own work (notes, figure, key slides, lesson plan, self-test) | Content writer, teaching designer | Open | 0 |
| (c) Assignments with marking guides, quiz samples, entry test sample, talk scripts | Assessment expert | Open | 0 |
| (e) Midterm and final practice packs | Assessment expert | Open | 0 |
| (f) Private question bank (never on GitHub) | Assessment expert | Open | 0 |
| (g) Whole-course check | All reviewers | Open | 0 |

The working plan is `team/ENG101/plan.md`, the sources are in `team/ENG101/sources.md`, the reviews of task (a) are in `team/ENG101/reviews-task-a.md`. Task (d) is not needed: the course has no laboratory credits.

## Decisions waiting for the chair

None of them stops the writing. The outline stays as it is until the chair answers. Full reasons: plan, section 1.3.

| No. | Question | Team's advice |
|---|---|---|
| P1 | Name the sentence types in the lines of chapters 3 and 11? | Yes |
| P2 | Say in the outline that speaking is practised every week? | Yes |
| P3 | Widen outcome 1 to "text, table or label"? | Yes, at the next edition |
| P4 | Keep the words "correct" and "useful" in outcomes 2 and 4, explained in the marking guides? | Yes |
| P5 | Say that the entry test only forms support groups inside one course? | Yes |
| P6 | Keep one course for all programs? | Yes |
| P7 | A second marker for the talks when there are more than 29 students, and required above 53? | Yes |
| P8 | Update the reading list (Open RN 2e, 2024; mark link only or paid)? | Yes |
| P9 | Where to keep real papers, real quizzes, the real entry test and the question bank? | A private place for lecturers only |

### Proposals for shared build files (only the chair can allow them)

| No. | File | Proposal | Why |
|---|---|---|---|
| B1 | `source/deck.py`, function `clock` | For a "Check" row, leave out the sentence "Give them the time on the slide, walk around, then ask two students to share." | In the entry test the result is private, and students must not share |
| B2 | `source/deck.py`, function `clock` | Give the last "Check and close" row of a class that is not the last one its own slide with its minutes, and use the full minutes of the lesson plan for "Your turn" slides (the limit is now 8 minutes) | In class 1 the closing 5 minutes have no slide. In class 2 a 12-minute task shows "7 minutes". The lesson plan and speaker notes explain it for now |
| B3 | `source/deck.py`, note of the key terms slide | Let `course.json` change the words "the language that patients use" | They do not fit grammar terms |

## Items NOT VERIFIED

The full list is in the plan, section 7.2. The main ones:

- Page numbers of the CEFR volume, and the full texts and DOIs of the research papers (only abstracts were read)
- Full words of RR, BMI, ICU and WHO, and the spellings *haem/o, -aemia, -pnoea*
- The verb after *most of* and *half of*
- Cut points of the entry test, class timings and the adjustments for students: not tried, and not read by a specialist
- Two reading links of chapter 1 were seen only as menu titles and could not be opened in run 4: LearnEnglish grammar reference and Purdue "multilingual students". A person should open them
- Chapter 1: British stress of the 20 words was checked only against an American list, except *record* and *patient*

Tested in run 4: a course without a laboratory passes the full build (0 warnings). Chapters not yet written were filled with copies, only in a scratch folder: `bash team/test-build.sh <scratch folder>`. The real `course.json` is still to be made at the end.

## Run log (time in Africa/Mogadishu)

| Run | Started | Last sign of life | Finished | Result |
|---|---|---|---|---|
| 1 | 2026-12-25 15:17 | 2026-12-25 15:38 | stopped early | Task (a): sources, plan and round 1 faculty review saved; findings not yet corrected |
| 2 | 2026-12-25 17:26 | 2026-12-25 17:48 | 2026-12-25 17:48 | Task (a) approved in round 2. Next: chapter 1. About 25 web calls |
| 3 | 2026-12-25 17:49| 2026-12-25 18:14 | stopped early | Chapter 1: written; round 1 faculty review: Return; corrections saved, not yet rechecked |
| 4 | 2026-12-25 21:43 | 2026-12-25 22:06 | 2026-12-25 22:06 | Chapter 1 approved in round 2. Next: chapter 2. About 16 web calls |
| 5 | 2026-12-25 22:08 | 2026-12-25 22:14 | running | Task (b) chapter 2, Reading for the main idea |
