# Chapter 2. Files, folders and backup

**Suggested time:** 2 hours of theory and 2 hours of laboratory

## Outcomes

By the end of this chapter you will be able to:

1. explain what a file, a folder and a path are;
2. name files so that you and other people can find them;
3. copy, move, rename, delete and bring back files;
4. change between units of storage and judge if files will fit;
5. plan a backup with the 3-2-1 rule.

## Opening case

Daniel has worked on his final project for five months. The only copy is on his laptop. The name of the file is "new new final 2 REAL". Four days before the due date, the laptop is stolen on a bus.

His friend Mei had the same bad luck last year. She lost her laptop too. She borrowed another one, opened her copy in the cloud and lost only one hour of work.

**Discuss:** What did Mei do that Daniel did not? What does each of them need on the day after the theft?

## 1. Files, types and folders

A **file** is one piece of stored information with a name: a letter, a photo, a song or a table. A **folder** holds files and other folders.

The name of a file has two parts: `report.docx`. The part after the last dot is the **extension**. It tells the computer which program opens the file.

| Kind of file | Common extensions |
|---|---|
| Text document | .docx, .odt |
| Spreadsheet | .xlsx, .ods, .csv |
| Presentation | .pptx, .odp |
| Finished document for reading and printing | .pdf |
| Picture | .jpg, .png |
| Sound and video | .mp3, .mp4 |
| Several files packed in one | .zip |
| Program (be careful) | .exe, .msi, .apk |

**Changing the extension does not change the file.** To turn a document into a PDF, use Export or Save As.

**Danger:** criminals hide programs behind names such as `invoice.pdf.exe`. The real type is the last one. Let your computer show extensions. In Windows open File Explorer, then View, then Show, then File name extensions.

## 2. A tree of folders

![A tree of folders. The folder Documents holds University, Family and Work. University holds Year1 and Year2. Year1 holds three courses. ICT100 holds Notes, Assignments, Pictures and Archive.](../../../img/cs02-tree.svg)

Folders make a tree. The way to a file is its **path**, for example `Documents / University / Year1 / ICT100 / Assignments`.

Build the tree before you need it. A good tree is **not too deep and not too wide**. With three or four levels you find most things.

| Way to sort | Good for |
|---|---|
| By course or project | Students and teachers |
| By year, then month | Bills, reports and photos |
| By person or customer | Offices, with care for privacy |

Do not keep everything on the desktop. The desktop is only another folder, and people forget it in a backup.

## 3. Names that people can understand

A good name answers three questions: **what, whose and when?**

| Weak name | Good name |
|---|---|
| final2.docx | ICT100_Report_Costa_2026-12-05.docx |
| IMG_4471.jpg | Library_front_2026-11-20.jpg |
| marks new.xlsx | Marks_GroupB_2026-12.xlsx |

- Write dates as **year-month-day**. Then the computer puts them in the right order.
- Use letters, digits, a hyphen (-) and an underscore (_). Some systems do not accept signs such as / \ : * ? "
- Use the same pattern each time.
- For versions, add v01, v02, v03. **Never write "final" in a name.** There is always one more change.

## 4. Working with files

| Action | Keys | What happens |
|---|---|---|
| Copy | Ctrl + C | The first file stays, and you can make another |
| Cut | Ctrl + X | The file will leave its place |
| Paste | Ctrl + V | It appears in the new place |
| Undo | Ctrl + Z | The last action goes back |
| Select all | Ctrl + A | Everything is marked |
| Find | Ctrl + F | Search box |
| Save | Ctrl + S | The changes go to storage |

On a Mac use the Command key and not Ctrl.

**Copy and move are different.** After copying you have two files. If you change one, the other does not change. After moving you have one file in a new place.

### Save and Save As

**Save** writes over the old file. **Save As** makes a new file with another name, place or type. Use Save As before you change a form or a letter that you need again.

### Deleted, but not yet gone

A deleted file from your own disk goes first to the **Recycle Bin** or **Trash**. Open it, choose the file and choose Restore. Files that you delete from a memory stick or a network folder usually do **not** go to the bin. They are gone at once.

If a file "disappears", do not panic. Look in this order: **Recent files, search by name, the Downloads folder, the bin, the backup.**

## 5. How big is a file?

A computer stores everything as zeros and ones. One zero or one is a **bit**. Eight bits are one **byte (B)**. One byte can hold one simple letter.

![Units of storage. Five steps: byte, kilobyte, megabyte, gigabyte and terabyte. Each one is 1,000 times larger than the one before.](../../../img/cs02-units.svg)

| Unit | Size | Example (about) |
|---|---|---|
| Kilobyte (kB) | 1,000 bytes | Half a page of plain text |
| Megabyte (MB) | 1,000 kB | A phone photo has 2 to 5 MB |
| Gigabyte (GB) | 1,000 MB | A film has 1 to 4 GB |
| Terabyte (TB) | 1,000 GB | A large external disk |

Some systems count with 1,024 and not with 1,000. So a disk sold as 500 GB is shown in Windows as about 465 GB. Nothing is missing.

*Example 1:* How many photos of 4 MB fit on a stick of 16 GB? 16 GB = 16,000 MB. 16,000 ÷ 4 = **4,000 photos**.

*Example 2:* Your report has six photos of 5 MB each. An email system accepts at most 25 MB. Photos: 6 × 5 = **30 MB**. It is too big. Make the photos smaller, or send a link.

### Packing files

A **.zip** file packs many files into one. Texts become much smaller. Photos and videos do not, because they are already packed. Before you change a file from a .zip, choose **Extract all**. If you work inside the .zip, your changes may be lost.

## 6. Backup: the second and third copy

Disks fail, phones fall into water, and laptops are stolen. The question is not **if** but **when**. A **backup** is another copy in another place.

![The 3-2-1 rule. Three copies on two kinds of storage: a laptop and a disk at home, and one copy in the cloud or another building.](../../../img/cs02-backup.svg)

The **3-2-1 rule** is advice from many security offices, for example CISA:

- **3** copies of each important file;
- on **2** kinds of storage, for example a disk and the cloud;
- with **1** copy in another building.

Mei's three copies were on her laptop, in the cloud and on a disk at her sister's home.

### Synchronising is not the same as backup

Cloud programs keep two devices the same. If you delete a file on the laptop, it is deleted in the cloud too. Many services keep deleted files for some days, for example 30. Read the rule of your service. A disk that you connect only for the backup is still needed. A virus that locks your files cannot reach a disk that lies in a drawer.

### A plan that you can keep

| Question | Example |
|---|---|
| What? | Folder University and photos of the family |
| Where? | Cloud, and a memory stick at home |
| When? | Cloud every day, stick each Friday |
| Who? | I do it. My calendar reminds me |
| Does it work? | On the first day of each month I open one file from the backup |

**A backup that nobody has tested is only a hope.**

Before you pull out a disk or stick, choose **Eject** or **Safely remove**.

## Laboratory (2 hours)

| Activity | Time |
|---|---|
| Skill 2.1: build a folder tree and put 12 files in order | 45 min |
| Lost and found: three files are hidden on the computer; find them with search | 15 min |
| Skill 2.2: make a backup and test it | 40 min |
| Size check: read the size of five files and answer the questions | 20 min |

### Skill 2.1: Build a folder tree and put files in order

Use the practice folder **Messy files**. If you do not have it, make twelve small text files with the names on the board.

1. Turn on file name extensions.
2. In Documents make the folder ICT100. Inside it make Notes, Assignments, Pictures and Archive.
3. Open each file and see what it is.
4. Give each file a name that says what, whose and when.
5. Move each file into the right folder.
6. Make a copy of one file, and put the copy in Archive. Change the copy. Check that the first file did not change.
7. Delete one file. Bring it back from the bin.
8. Sort the list by date, and then by size.
9. Let your partner find three files that you name. Each one should take less than 15 seconds.

### Skill 2.2: Make a backup and test it

1. Look at the size of the folder ICT100. Right-click it and choose Properties.
2. Look at the free space on the stick or in the cloud. Is it enough?
3. Copy the whole folder. Add the date to the name of the copy, for example ICT100_backup_2026-12-05.
4. Wait until the copy is finished. Compare the number of files on both sides.
5. **Critical:** open two files from the copy, not from the first folder. Do they work?
6. Eject the stick with the menu. Then pull it out.
7. Write in your plan where the third copy will be, and in which building.

### Size check

Read the sizes in Properties. Then answer: Which file is the largest? How many copies of the whole folder fit on your stick? Which file would you make smaller before you send it?

## Common errors

- Names such as "final final 3".
- Saving everything on the desktop or in Downloads.
- Pressing Save when you needed Save As. The old letter is gone.
- Working on a memory stick as the only place. Sticks fail and are easily lost.
- Calling a second folder on the same disk a backup.

## Class activity (15 minutes)

1. Write better names: "doc1.docx" (a letter to the bank of 3 May 2026), and "Photo.jpg" (the class trip of 12 October 2026).
2. A stick has 32 GB. How many videos of 800 MB fit?
3. A folder has 250 photos of 4 MB. How many GB is this? Does it fit into a free cloud space of 5 GB with 4.2 GB already used?
4. A teacher keeps the marks on the office computer, and a copy on the same computer in another folder. Which parts of the 3-2-1 rule are missing?
5. You receive `photo_party.jpg.exe`. What do you do?

*Answers:* **1.** For example, Letter_Bank_2026-05-03.docx and Class_trip_2026-10-12.jpg. **2.** 32,000 ÷ 800 = 40. **3.** 250 × 4 = 1,000 MB = 1 GB. Free space: 5 − 4.2 = 0.8 GB. It does not fit. **4.** She has two copies and not three, one kind of storage and not two, and nothing in another building. **5.** Do not open it. It is a program and not a photo. Delete it, and tell the sender in another way.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| File | Stored information with a name | |
| Folder | A place that holds files | |
| Extension | End of the name that shows the type of file | |
| Path | The way through the folders to a file | |
| Byte | Eight bits; space for one simple letter | |
| Megabyte, gigabyte | About a million bytes; about a thousand million bytes | |
| Recycle bin, trash | Place where deleted files wait | |
| Backup | Another copy in another place | |
| Synchronise | Keep the files on two devices the same | |
| Extract | Take files out of a .zip | |

## Self-test

1. What does the extension of a file tell you?
2. What is the difference between Save and Save As?
3. How many photos of 5 MB fit into 2 GB?
4. Explain the 3-2-1 rule.
5. Why is synchronising not enough as a backup?

### Answers

1. The type of the file, and so the program that opens it.
2. Save writes over the old file. Save As makes a new file with another name, place or type.
3. 2,000 ÷ 5 = 400.
4. Three copies, on two kinds of storage, with one copy in another building.
5. A deleted or damaged file is also deleted or damaged on the other side.

## Reading

- GCFGlobal, *Working with Files*, free at edu.gcfglobal.org
- CISA, *Back Up Business Data*, free at cisa.gov
- LibreOffice, *Getting Started Guide*, chapter on file management, free at documentation.libreoffice.org
