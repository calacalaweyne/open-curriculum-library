# Open Curriculum Library

A free library of university courses for every faculty. **First edition, December 2026.**

It is not the curriculum of one university. Universities use different names for the same course, so every course here lists its other titles. Find yours in [TITLES.md](TITLES.md), or write it in the search box of the website.

Courses that teach the same topic share one chapter. See [SHARED.md](SHARED.md).

A lecturer gives students the lecture notes and teaches with the slides. Lesson plans, assignments and course manuals complete the set.

## Read it online

This folder is a complete website. When it is on GitHub Pages, open the site address in any browser. Nobody has to download anything. Every page has a button for its Word or PowerPoint file.

## Example programs

The programs show how courses can fit together. Take a whole plan, or only the courses you need.

| Faculty | Programs |
|---|---|
| Health Sciences | Nursing. Later: Midwifery, Public Health, Medical Laboratory Science, Nutrition and Dietetics |
| Computing and Information Technology | Computer Science, Information Technology, Software Engineering |
| Business and Economics | Business Administration, Accounting and Finance, Economics |
| Engineering | Civil Engineering, Electrical and Electronic Engineering, Mechanical Engineering |
| Education | Primary Education, English Education, Mathematics and Science Education |
| Agriculture and Environment | Crop Science, Animal Production and Health, Environmental Science |
| Law and Social Sciences | Law, Public Administration, Social Work |

The library has 404 courses with 1,766 titles, and 19 example programs. Complete courses: ENG101, ENG111, BIO101, CHM101, ANA101, NUR101, ENG102, ICT100, MAT103, ANA102, PSY201, NUR102, SOC101, MIC201, BCH201, PHA201, NUR201, NUR202, PAT201, ENG201, CRT101, PHA202, NUR203, NUR204, ENG202, STA201, NUT201, EPI201, EPI304, NUR301, NUR302, NUR306, ETH301, RES301, ENT401, RES401. See [STATUS.md](STATUS.md) for every course.

| Folder | Contents |
|---|---|
| `courses/` | One folder for each course that has an outline or full materials |
| `programs/` | The study plan of each program, and the six nursing documents |
| `source/` | The source text and the build tools |
| `index.html`, `content/`, `img/` | The website |

## The six parts of a complete course

| Part | File |
|---|---|
| 1. Course outline | `1-course-outline.md` and Word |
| 2. Lecture notes | `2-lecture-notes/`, one file for each chapter, and one Word file |
| 3. Slides | `3-slides/`, one PowerPoint file for each chapter, with a class plan and a time for every slide |
| 4. Lesson plans | `4-lesson-plans.md` and Word |
| 5. Assignments | `5-assignments.md` and Word |
| 6. Course specifics | `6-...`, for example a laboratory or skills manual |

## Before teaching

Health content must be checked against current national guidelines before it is used in teaching or care. Programs that lead to a licence, such as nursing, law, engineering and teaching, must follow the rules of the national regulator.

## Use it on a computer without internet

Open a terminal in this folder, run `python3 -m http.server 8000`, then open `http://localhost:8000`.

## Change it or add a course

Read `source/HOW-TO-BUILD.md`.

## Question bank

The question bank with answers is not in this package, so that examinations stay fair.

## Licence

Teaching content: Creative Commons Attribution 4.0 (`LICENSE-CONTENT.md`). Code: MIT (`LICENSE-CODE.txt`).
