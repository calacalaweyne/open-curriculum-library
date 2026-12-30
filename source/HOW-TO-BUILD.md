# How to build a course

These steps are the same for every faculty. BIO101 is the best example to copy, because it has every kind of file.

## 1. Run the build once

```
pip install markdown python-docx pillow
npm install -g pptxgenjs react-icons react react-dom sharp
# also needed: pandoc, rsvg-convert (librsvg)
python3 build.py
```

The build writes the website in `site/`, the Word files in `word/`, the slides in `slides/`, and the package for the public in `repo/`. It stops with a message when a total or a link is wrong. Fix the source text, never the output.

## 2. Find the course

`STATUS.md` lists every course. Its title, hours, order and coverage are in `src/programs/<faculty>.txt`:

```
CODE|Title|theory-laboratory-field credits|courses needed before|what it covers
```

One credit is 15 hours of theory, 30 hours of laboratory or practice, or 45 hours of field work.

## 3. Write the outline

Nursing outlines are in `src/courses/y1.txt`, `y2.txt` and `y34.txt`. Courses of another faculty go in a new file such as `src/courses/computing.txt`. The title and credits must be the same as in `src/programs`.

```
@CSC101|Title|1|2-1-0|M|None|PLO1:I
D: Course description, two or three sentences
O: One outcome on each line, at least four, starting with a verb that can be measured
W: Chapter title|What the chapter covers
P: Practical work (only if the course has laboratory credits)
C: Field or placement hours (only if the course has field credits)
A: Assignments and practical assessment
R: Reading, one source on each line, with at least one free source
L: Numbers of chapters that need two weeks (optional). Add their times to course.json: "mins_by": {"5": [120, 120]}, "labmin_by": {"5": 240}
```

Two short chapters can share one week: add the course to `PAIR` in `build.py`, and give each of them a class of 60 minutes with `"mins_by": {"1": [60]}`. In a 60-minute class the slides keep the main ideas and the warnings, and point to the lecture notes for the rest.

There is one `W` line for each chapter. The content decides the number of chapters. The build spreads them over 15 weeks, with a midterm in week 8, presentations in weeks 13 and 14, and a review in week 15.

### A course that belongs to no program

The library serves every university, so a course does not need a program. Put it in `src/courses/library.txt`. The format is the same, with two changes in the first line: the third field is the suggested semester, and the last field, for program outcomes, stays empty.

```
@CODE|Title|suggested semester|theory-laboratory-field|G, B or N|Courses needed first|
```

For an internship write `I:` lines and no `W:` lines: `I: 1–5|Area|Content|hours`. The build checks the weeks and the hours.

### Shared chapters: write once, then reuse

Many courses teach the same topic. Do not write such a chapter again from the beginning.

1. Before you write a chapter, look for it in `SHARED.md` or in the outline of your course, under "Chapters shared with another course".
2. If the other chapter is ready, copy `src/notes/<OTHER>/NN.md` into your course. Change the examples to your field, and add only what the list says is different. Copy its pictures, slides lines and lesson plan rows in the same way.
3. If it is not written yet, write it in the other course first.
4. If you find a new overlap, add one line to `src/shared.txt`: `COURSE|its chapter|COURSE THAT HAS IT|chapter there|what to add or change`. The build stops if a code or a chapter title is wrong.
5. If you correct a mistake in a shared chapter, correct it in every course of the list.

### Other titles and versions

- `src/names.txt` has one line for each course: `CODE|other title; other title`. Every course must have one. Add each real title that a university uses.
- `src/versions.txt` has the guides for courses that universities join, divide or name differently.
- Before you add a course, search `TITLES.md`. If it is the same course with another name, add the name. If the content or level is different, add a new course.

## 4. Write the parts

| File | What it holds |
|---|---|
| `src/notes/<CODE>/01.md`, `02.md` ... | One chapter in each file |
| `src/notes/<CODE>/07-midterm.md`, `14-final.md` | The examination packs. The number is the last chapter before the examination |
| `src/exams/<CODE>-midterm.json` and `.txt`, `-final.json` and `.txt` | The blueprint and the multiple-choice questions |
| `src/exams/<CODE>-midterm-written.md`, `-final-written.md` | The written questions with marks |
| `src/slides/<CODE>.txt` | The key slides of each chapter. All other slides are made from the notes |
| `src/materials/<CODE>/course.json` | Class length, names and rules of the course |
| `src/materials/<CODE>/lessons.txt` | The lesson plan of each chapter |
| `src/materials/<CODE>/assignments.md` | Assignments and marking guides |
| `src/materials/<CODE>/lab.txt` | Laboratory, workshop, studio or field sessions. Leave it out if the course has none |
| `figures_<course>.py` | The drawings of the course. The build loads every file with this name |

Name the parts of a chapter exactly like this: Outcomes, Opening case, numbered sections, Laboratory (if any), Common errors, Class activity, Key terms, Self-test with Answers, Reading.

`course.json` needs `mins` (the minutes of each class in one chapter, for example `[120]` or `[90, 90]`) and `lesson` (one sentence that opens the lesson plans). A course with practical sessions also needs `sess`, `labname`, `labmin` and `labhead`.

`lessons.txt`:

```
#1|What to bring
10|Opening case: name|What the lecturer does|What students do
20|Topic, with the same words as the section title|Lecturer|Students
5|Break||
10|Check and close|Lecturer|Students
```

The minutes must add up to the class length. Put `--` on its own line between two classes. If a part is joined to the wrong section, write the section title as a fifth item.

`src/slides/<CODE>.txt`:

```
#1
= Slide title that says the main point @figure-id
- Point, or Word :: explanation
N: What the lecturer says or asks
```

## 5. How the slides are made

Students have the lecture notes. The lecturer teaches with the slides. A slide holds only what helps the lecturer in front of the class. Long explanation, background and extra examples stay in the notes.

- There is no limit on the number of slides. The content decides.
- Key points, pictures, main tables, skills, danger signs and calculations are on the slides, in the order of the notes.
- When a part stays in the notes, the slide shows a hint, for example "More in your notes: section 3". The full text is in the speaker notes for the lecturer.
- Write a formula or a web address between backticks, for example `=B2*C2`. It then stays whole on slides, in Word and on the website.
- Textbook pictures (`tb-`) and photographs (`ph-`) are in `src/photos/`, and `src/photos.txt` holds one line for each: id, course-chapter, title, what you see, file name in Wikimedia Commons, author, licence. Use only CC0, public domain, CC BY or CC BY-SA. Write `{{fig:tb-id}}` in the notes. The credit is added to the notes, slides and the page *Picture credits*. Show no face and no name of a patient.
- `ICONS` in `slides.js` gives a course outside health its own icons.
- The build chooses what stays. Check its choice, and correct it in `src/slides/<CODE>-edits.txt`: `9|+|Start of a paragraph` keeps it on the slide, `9|-|Start of a paragraph` leaves it in the notes, and `9|T|Title` keeps every slide with that title. `9|H|Part` keeps every table whose first column has the heading Part. The first number is the chapter.
- A deck opens with the class plan. Every slide has its minutes in the speaker notes, and the minutes add up to the class time.
- Each part of the lesson plan becomes a "Your turn" slide after its section. The last slides say what to read at home.
- A very full chapter gets a demonstration class at the start of the practical session. In `lessons.txt`, put `++` on its own line after the plan, then one row: `30|Demonstration: name|Lecturer|Students|Title of a slide;Title of another slide`. These slides move to the end of the deck. A `+` before a title shows the slide again and also leaves it in class. The demonstration uses laboratory time, so the credits stay the same.
- If the build says that a class has more slides than the time allows, move a skill to a demonstration class, or divide the chapter.

## 6. Check before you share

1. The build runs without an error, with 0 text fit warnings.
2. Open the slides, the Word files and the pages, also on a phone.
3. Every fact, number, law and formula has a source with a year. Every calculation was run.
4. The question bank is not in the public package.

## Practice files

A course can have files for the laboratory. Put them in `src/materials/<CODE>/practice`. They go to `courses/<CODE>/practice-files`. `labtail.md` is added at the end of the laboratory manual, and `lessontail.md` (the answers) at the end of the lesson plans. ICT100 is an example. Its files are made by `ict_files.py`.
