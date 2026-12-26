"""Practice files for ICT100. Writes src/materials/ICT100/practice (Office and text files), labtail.md (the same data for printing) and lessontail.md (answers for the lecturer). Every answer is calculated here."""
import pathlib, statistics as st, zipfile
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from docx import Document
R = pathlib.Path(__file__).parent; D = R/'src/materials/ICT100'; P = D/'practice'; P.mkdir(parents=True, exist_ok=True)
def done(d, f):
    z = d.settings.element.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}zoom'); z is not None and z.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}percent', '100'); d.save(f)
def tab(h, rows): return ['| '+' | '.join(h)+' |', '|'+'---|'*len(h)] + ['| '+' | '.join(str(c) for c in r)+' |' for r in rows] + ['']
def sheet(ws, h, rows, widths=None):
    ws.append(h); [ws.append(list(r)) for r in rows]
    for i, c in enumerate(ws[1]): c.font = Font(name='Calibri', bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1D5FAE'); c.alignment = Alignment(vertical='center'); ws.column_dimensions[c.column_letter].width = (widths or [16]*9)[i]
    ws.row_dimensions[1].height = 22; ws.freeze_panes = 'A2'
T, A = ['## Practice material', '', 'Use the practice files if you have them. If not, type the material below. All names, places and numbers are invented.', ''], ['## Answers to the practice material', '', 'These answers are for the lecturer. Give them after the session, and not before.', '']

# 2 messy files
F = [('new.txt', 'Notes of the first class, ICT100, 7 September 2026. Hardware is what we can touch. Software is what the hardware follows.'), ('new2.txt', 'Notes of the second class, ICT100, 14 September 2026. A good name says what, whose and when.'),
     ('asdf.txt', 'Letter to the library. 3 October 2026. Dear Ms Lindqvist, may our group use the small room on Friday at 14.00? Kind regards, Tom Berg'), ('final.txt', 'Assignment 1, first part. Tom Berg. 20 October 2026. The bus company has three routes.'),
     ('final2.txt', 'Assignment 1, second part. Tom Berg. 27 October 2026. Route North carries the most people.'), ('final REAL.txt', 'Assignment 1, complete text. Tom Berg. 2 November 2026. This is the file to hand in.'),
     ('untitled.csv', 'Week,Hours of practice\n1,3\n2,4\n3,2\n4,5\n'), ('table old.csv', 'Item,Price\nPen,0.50\nNotebook,1.20\nRuler,0.80\n'),
     ('IMG_0012.svg', '<svg xmlns="http://www.w3.org/2000/svg" width="400" height="260"><rect width="400" height="260" fill="#cfe6ff"/><rect x="90" y="90" width="220" height="130" fill="#1d5fae"/><path d="M70 90L200 30L330 90Z" fill="#ff7043"/><rect x="180" y="150" width="40" height="70" fill="#fff"/></svg>'),
     ('IMG_0013.svg', '<svg xmlns="http://www.w3.org/2000/svg" width="400" height="260"><rect width="400" height="260" fill="#fff3d6"/><circle cx="200" cy="130" r="80" fill="#2f8f6d"/><path d="M165 130l25 28l50 -60" fill="none" stroke="#fff" stroke-width="16"/></svg>'),
     ('shopping.txt', 'Private list, not for the course: rice, onions, tea, soap.'), ('todo.txt', 'Tasks for ICT100, November 2026: test the backup; ask Mei about the stick; read chapter 3.')]
m = P/'Messy files'; m.mkdir(exist_ok=True)
for n, t in F: (m/n).write_text(t+'\n')
T += ['### Messy files (session 2)', ''] + tab(['File', 'What you find in it'], [(n, {'IMG_0012.svg': 'Picture of a building', 'IMG_0013.svg': 'Picture of a green sign', 'untitled.csv': 'Table: hours of practice in four weeks', 'table old.csv': 'Table: prices of three items'}.get(n, t)) for n, t in F])
A += ['### Session 2', '', 'Many solutions are right. Look for one pattern in all names. Example: Notes: `ICT100_Notes_2026-09-07.txt`. The three texts of assignment 1 become v01, v02 and v03, and the first two go to Archive. The private list does not belong in the folder of the course. For the hunt, hide three files in deep folders and let students search by name and by a word in the text.', '']

# 3 messy text
raw = ['OUR LIBRARY: A SHORT GUIDE FOR NEW STUDENTS', '', '', 'Opening  hours', 'The library is open from Monday to Friday,  from 8.00 to 20.00.  On Saturday it closes at 13.00 .', '', '', 'How to borrow  a book', '1. Find the book in the  list or ask at the desk.', '2. Bring the book and  your card to the desk.', '3. Read the date on the  paper. Bring the book back on that day.', '', 'Working in groups', 'The small room has place for eight people. Book it one day  before. Please leave the room as you found it , and close the windows.', '', '', '', 'Computers', 'There are twelve computers. Save your work on your own stick or in the cloud,  because the disks are emptied every night. Do not eat or drink near the keyboards.', '', 'If you need  help', 'Ask at the desk. No question is silly. Teh staff can also show you how to find articles for your report.']
d = Document(); d.styles['Normal'].font.name = 'Calibri'
for x in raw:
    p = d.add_paragraph(); r = p.add_run(x); p.paragraph_format.space_after = 0
    if x in ('Opening  hours', 'How to borrow  a book', 'Working in groups', 'Computers', 'If you need  help') or x.isupper(): r.bold = True
done(d, P/'Messy text.docx')
dbl = sum(x.count('  ') for x in raw); emp = sum(not x for x in raw); assert '   ' not in ''.join(raw)
T += ['### Messy text (session 3)', '', 'Type it with all its mistakes. A dot (·) shows an extra space, and [Enter] shows an empty paragraph.', ''] + ['> ' + (x.replace('  ', ' ·') if x else '[Enter]') + '  ' for x in raw] + ['']
A += ['### Session 3', '', f'The text has **{dbl} double spaces** and **{emp} empty paragraphs**. There are two spaces before a point or comma ("13.00 ." and "found it ,"), one spelling mistake ("Teh"), a title in capital letters, five headings made by hand and a list with typed numbers.', '']
assert raw.count('') == emp and sum(' .' in x or ' ,' in x for x in raw) == 2

# 4 report text and list for certificates
rep = [('Water points in Riverside', None), ('Introduction', 'Riverside is an invented town with four parts. In March 2026 a group of students counted the water points and asked how far people walk. This report shows the results and gives two recommendations.'),
       ('How we worked', 'We walked through each part of the town with a map. We counted every tap, well and pump that gave water on that day. Then we asked 40 families in each part how many minutes they need to reach the nearest point.'),
       ('Results', 'We found 9 working points in the North, 4 in the South, 7 in the East and 5 in the West. The North has 1,800 people, the South 2,400, the East 2,100 and the West 1,500. The usual walk takes 6 minutes in the North, 19 in the South, 9 in the East and 12 in the West.'),
       ('What the results mean', 'The South has the most people and the fewest working points. Its families also walk the longest time. In the West there are not many people, but the points are far from each other.'),
       ('Limits', 'We counted on one day only. Some points give water only in the morning. We did not test if the water is safe to drink.'),
       ('Recommendations', 'First, repair or build points in the South. Second, count again in the dry season, and test the water with the health office.')]
d = Document(); d.styles['Normal'].font.name = 'Calibri'
for h, t in rep:
    d.add_paragraph(h)
    if t: d.add_paragraph(t)
done(d, P/'Report text.docx')
T += ['### Report text (session 4)', ''] + [y for h, t in rep for y in ([f'**{h}**', ''] + ([t, ''] if t else []))]
cert = [('Amina', 'Haddad', 'Spreadsheets', 'gold'), ('Ben', 'Okoro', 'Presentations', 'silver'), ('Carla', 'Mendes', 'Safety online', 'gold')]
wb = Workbook(); ws = wb.active; ws.title = 'List'; sheet(ws, ['Name', 'Family name', 'Course', 'Level'], cert); wb.save(P/'Certificate list.xlsx')
T += ['**List for the three certificates**', ''] + tab(['Name', 'Family name', 'Course', 'Level'], cert)
pts = [('North', 9, 1800, 6), ('South', 4, 2400, 19), ('East', 7, 2100, 9), ('West', 5, 1500, 12)]
A += ['### Session 4', '', 'The table should look like this. The last column is an extra for quick students: people divided by points.', ''] + tab(['Part', 'Working points', 'People', 'Walk (minutes)', 'People for each point'], [(a, b, f'{c:,}', w, f'{c/b:,.0f}') for a, b, c, w in pts] + [('**Total**', f'**{sum(x[1] for x in pts)}**', f'**{sum(x[2] for x in pts):,}**', '', f'**{sum(x[2] for x in pts)/sum(x[1] for x in pts):,.0f}**')])

# 5 broken sales
it = [('Pens', 40, .5), ('Notebooks', 25, 1.2), ('Rulers', 10, .8), ('Bags', 4, 15), ('Erasers', 30, .2)]
wb = Workbook(); ws = wb.active; ws.title = 'Sales'
rows = [['Pens', 40, .5, '=B2*C2', '=D2*G1'], ['Notebooks', "25", 1.2, '=B3*C3', '=D3*G2'], ['Rulers', 10, .8, 'B4*C4', '=D4*$G$1'], ['Bags', 4, 15, '=B5*15', '=D5*$G$1'], ['Erasers', 30, .2, '=B6*C6', '=D6*$G$1'], ['Total', '=SUM(B2:B6)', None, '=SUM(D2:D5)', '=SUM(E2:E6)'], ['Average price', '=D7/C7']]
sheet(ws, ['Item', 'Number sold', 'Price', 'Sales', 'Discount amount', 'Discount rate'], rows, [18, 14, 10, 12, 18, 15]); ws['G1'] = .1; ws['G1'].number_format = '0%'; ws['B3'].number_format = '@'; ws['B3'].alignment = Alignment(horizontal='left')
for r in range(2, 9):
    for c in 'CDE': ws[f'{c}{r}'].number_format = '0.00'
ws['B8'].number_format = '0.00'; ws['F1'].alignment = Alignment(horizontal='right'); wb.save(P/'Broken sales.xlsx')
T += ['### Broken sales (session 5)', '', 'Type each cell exactly as it stands here. The discount rate 10% is in cell G1.', ''] + tab(['Row', 'A', 'B', 'C', 'D', 'E'], [('**1**', 'Item', 'Number sold', 'Price', 'Sales', 'Discount amount')] + [(f'**{i}**', *[(f'`{c}`' if isinstance(c, str) and ('=' in c or '*' in c) else ('25 (typed as text: first type a \')' if c == '25' else '' if c is None else f'{c:.2f}' if isinstance(c, float) else c)) for c in (r+[None]*5)[:5]]) for i, r in enumerate(rows, 2)])
sal = [round(a*b, 2) for _, a, b in it]; tot, num = sum(sal), sum(x[1] for x in it); assert (tot, num) == (124, 109)
A += ['### Session 5', ''] + tab(['Cell', 'Error', 'Repair'], [('B3', '25 is stored as text, so the total in B7 leaves it out', 'Type the number 25 again, with the format Number'), ('E2 and E3', 'The address of the discount rate moves down. E3 looks at the empty cell G2 and gives 0', '`=D2*$G$1`, copied down'), ('D4', 'There is no =, so the cell shows the text and the total leaves it out', '`=B4*C4`'), ('D5', 'The price is typed inside the formula. A new price in C5 changes nothing', '`=B5*C5`'), ('D7', 'The range is too short. Erasers are missing', '`=SUM(D2:D6)`'), ('B8', 'It divides by the empty cell C7', '`=D7/B7`')])
A += [f'After the repair: number sold {num}, sales {tot:.2f}, discount {tot*.1:.2f}, average price {tot/num:.2f}. Two errors can be seen at once: B8, and D4, which also gives `#VALUE!` in E4 and E7. The other four (B3, E2 and E3, D5, D7) give no message. This is the answer to the report question.', '']

# 6 class marks and price list
M = [('Amina', 'A', 15, 32, 30), ('Ben', 'B', 9, 20, 18), ('Carla', 'A', 12, 28, 25), ('David', 'B', 17, 36, 34), ('Elif', 'A', 8, 22, 15), ('Farid', 'B', 14, 30, 28), ('Grace', 'A', 19, 38, 37), ('Hugo', 'B', 11, 25, 22), ('Ines', 'A', 13, 27, 26), ('Jamal', 'B', 10, 24, 19)]
wb = Workbook(); ws = wb.active; ws.title = 'Marks'; sheet(ws, ['Name', 'Group', 'Midterm (20)', 'Assignments (40)', 'Final (40)', 'Total (100)'], M, [14, 10, 14, 18, 13, 13]); wb.save(P/'Class marks.xlsx')
Pr = [('P01', 'Pen', .5), ('P02', 'Notebook', 1.2), ('P03', 'Ruler', .8), ('P04', 'Bag', 15), ('P05', 'Eraser', .2), ('P06', 'Calculator', 9.5)]; Sa = [('P03', 5), ('P01', 20), ('P06', 2), ('P02', 8), ('P09', 1)]
wb = Workbook(); ws = wb.active; ws.title = 'Sales'; sheet(ws, ['Code', 'Number', 'Price', 'Sales'], Sa); w2 = wb.create_sheet('Prices'); sheet(w2, ['Code', 'Name', 'Price'], Pr)
for r in range(2, 8): w2[f'C{r}'].number_format = '0.00'
wb.save(P/'Price list.xlsx')
pd = {a: c for a, _, c in Pr}; val = [(c, n, pd.get(c)) for c, n in Sa]; s6 = sum(n*p for _, n, p in val if p)
T += ['### Class marks (session 6)', '', 'Use the table in section 1 of chapter 6.', '', '### Price list (session 6)', '', 'Sheet **Prices:**', ''] + tab(['Code', 'Name', 'Price'], [(a, b, f'{c:.2f}') for a, b, c in Pr]) + ['Sheet **Sales:** find the price with VLOOKUP, and calculate the sales.', ''] + tab(['Code', 'Number', 'Price', 'Sales'], [(a, b, '', '') for a, b in Sa])
A += ['### Session 6', '', 'The results of the class list stand in chapter 6. In the sheet Sales, C2 is `=VLOOKUP(A2,Prices.$A$2:$C$7,3,0)` in LibreOffice, and `=VLOOKUP(A2,Prices!$A$2:$C$7,3,0)` in Excel and Google Sheets.', ''] + tab(['Code', 'Number', 'Price', 'Sales'], [(c, n, f'{p:.2f}' if p else '`#N/A`', f'{n*p:.2f}' if p else '`#N/A`') for c, n, p in val]) + [f'Code P09 does not exist. The other four rows give {s6:.2f}. Ask: is it good or bad that the program shows an error here?', '']
tt = [sum(x[2:]) for x in M]; assert st.mean(tt) == 66.4 and st.median(tt) == 65.5 and sum(t >= 50 for t in tt) == 8 and [sum(t for t, x in zip(tt, M) if x[1] == g) for g in 'AB'] == [347, 317] and sum(x[4] < 20 for x in M) == 3 and sum(t >= 85 for t in tt) == 2

# 7 messy visitors
V = [(1, 'Riverside', 34), (2, 'Hilltop', 22), (3, 'riverside ', 19), (4, 'Lakeview', 45), (5, 'Riverside', '27 years'), (6, 'River side', 31), (7, 'Hilltop', 171), (8, 'Lakeview', 52), (9, 'Riverside', 16), (10, 'Hill top', 38), (11, 'Lakeview', 29), (11, 'Lakeview', 29), (12, 'Riverside', 24), (13, 'Hilltop', None), (14, 'RIVERSIDE', 41), (15, 'Lakeview', 18), (16, 'Hilltop', '33'), (17, 'Riverside', 60), (18, 'Lakeview', 26), (19, 'Riverside', -5), (20, 'Hilltop', 47), (21, 'Lakview', 35), (22, 'Riverside', 23), (23, 'Hilltop', 21)]
assert len(V) == 24
wb = Workbook(); ws = wb.active; ws.title = 'First list'; sheet(ws, ['Visitor number', 'Town', 'Age'], V, [16, 16, 12]); ws['C17'].number_format = '@'
for r in range(2, 26):
    if isinstance(ws[f'C{r}'].value, str): ws[f'C{r}'].alignment = Alignment(horizontal='left')
wb.save(P/'Messy visitors.xlsx')
nm = lambda t: {'riverside': 'Riverside', 'hilltop': 'Hilltop', 'lakeview': 'Lakeview', 'lakview': 'Lakeview'}[t.replace(' ', '').lower()]
cl = {}
for n, t, a in V: cl[n] = (nm(t), int(str(a).split()[0]) if a is not None and str(a) not in ('171', '-5') else None)
ag = [a for _, a in cl.values() if a is not None]; ct = {k: sum(t == k for t, _ in cl.values()) for k in ('Riverside', 'Hilltop', 'Lakeview')}; cn = sum(isinstance(a, int) for *_, a in V); ca = sum(a is not None for *_, a in V)
T += ['### Messy visitors (session 7)', '', 'Three towns, 24 rows. Type the ages of visitors 5 and 16 as text.', ''] + tab(['Visitor number', 'Town', 'Age'], [(n, t, '' if a is None else a) for n, t, a in V])
A += ['### Session 7', '', f'COUNT gives {cn} and COUNTA gives {ca} for the column Age, so two ages are text: visitor 5 ("27 years") and visitor 16. The ages 171 and -5 are impossible. They are left empty, with the note "ask". The age of visitor 13 is missing. Record 11 is there twice. Riverside is written in four ways (one with a space at the end), Hilltop in two and Lakeview in two.', '', f'After cleaning: {len(cl)} visitors.', ''] + tab(['Town', 'Visitors'], [*sorted(ct.items(), key=lambda x: -x[1]), ('**Total**', f'**{sum(ct.values())}**')]) + [f'{len(ag)} ages are known. Their average is {st.mean(ag):.1f} and their median is {st.median(ag):g}. A student who changed 171 to 17 has guessed. Discuss why this is not honest.', '']
assert ca-cn == 2 and len({t for _, t, _ in V if nm(t) == 'Riverside'}) == 4

# 9 addresses
AD = [('https://library.example.edu/books/new', 'example.edu'), ('https://mail.mybank.example/login', 'mybank.example'), ('https://mybank.example.help-login.test/', 'help-login.test'), ('https://news.town.example/2026/water', 'town.example'), ('https://town.example.win-prize.test/water', 'win-prize.test'), ('https://support.phone-shop.example/repair', 'phone-shop.example'), ('https://phone-shop.example-support.test/repair', 'example-support.test'), ('https://forms.school.example/year1/ict100', 'school.example'), ('https://school-forms.test/school.example/year1', 'school-forms.test'), ('https://cloud.club.example.account-check.test/id', 'account-check.test')]
T += ['### Ten addresses (session 9)', '', 'Write the owner of each address. These addresses are only for practice and do not work.', ''] + tab(['No.', 'Address', 'Entry: the owner'], [(i, f'`{a}`', '') for i, (a, _) in enumerate(AD, 1)])
A += ['### Session 9', ''] + tab(['No.', 'Owner'], [(i, o) for i, (_, o) in enumerate(AD, 1)]) + ['Number 9 has the name school.example only in the path, after the slash. Everyone can write any words there. For the trouble workshop, make three faults, for example: Wi-Fi off on one computer, flight mode on a phone, and the cable of the router taken out.', '']
for a, o in AD: assert a.split('/')[2].endswith(o), a

# 10 claims and AI answer
CLM = [('The Great Wall of China can be seen from the Moon with the naked eye.', 'False. Space agencies such as NASA explain that it is much too narrow to be seen from so far away.'), ('Antibiotics help against influenza.', 'False. Influenza is caused by a virus, and antibiotics act on bacteria (WHO).'), ('Smallpox no longer exists as a disease among people.', 'True. WHO declared in 1980 that it was eradicated. A few laboratories keep the virus.'), ('We use only 10% of our brain.', 'False. Pictures of brain activity show that we use all parts, though not all at the same moment.'), ('In 2026 most people in the world used the internet.', 'True. About 6.3 billion people, or 76% (ITU, Facts and Figures 2026).'), ('Hot lemon water kills the flu virus in one hour.', 'No trusted health source supports it. A warm drink can feel good. The best protection is the vaccine (WHO).')]
AI = 'A **byte** is a small unit of storage. One byte has 10 bits, and it can hold one simple letter. A kilobyte has 1,000 bytes. A megabyte has 1,000 kilobytes, and a gigabyte has 1,000 kilobytes too. A photo from a phone often has 2 to 5 megabytes. More information: Marlow, D. (2022). Bytes for beginners. *Journal of Simple Computing*, 8(3).'
T += ['### Six claims (session 10)', '', 'True, false, partly true, or not possible to say? Check each one with SIFT. Your lecturer can add local claims.', ''] + [f'{i}. {c}' for i, (c, _) in enumerate(CLM, 1)] + ['', '### Printed answer of an AI tool (session 10)', '', '*Question: What is a byte, and how big is a gigabyte?*', '', '> '+AI, '', 'This answer was written for practice. Find what is wrong, and check the reference.', '']
A += ['### Session 10', ''] + [f'{i}. {a}' for i, (_, a) in enumerate(CLM, 1)] + ['', '**Printed answer:** one byte has 8 bits and not 10. A gigabyte has 1,000 megabytes and not 1,000 kilobytes. The reference is invented: neither the title nor the journal can be found. The other sentences are right.', '']

# 12 messages
MS = [('SMS', 'Your parcel is waiting. Pay a fee of 1.50 within 12 hours: parcel-service.example.pay-now.test', 'False', 'Hurry, small fee, owner is pay-now.test'), ('Email from the library, library@school.example', 'The book "Good Reports" is due on Friday. You can bring it to the desk or make the time longer in your library account.', 'Probably real', 'No hurry, no link, no secrets. Open the library site by yourself'), ('SMS with six digits', 'Your code is 481 920. Do not share it with anyone. You did not try to sign in.', 'Warning', 'The message can be real, but somebody else has your password. Give nobody the code, and change the password'), ('Chat, unknown number', 'Hi Mum, my phone is broken. This is my new number. Can you send 200 today? I will explain later.', 'False until checked', 'New number, money, hurry. Call the old number'), ('Email from the "director", director.office@mail-free.test', 'I am in a meeting and cannot speak. Buy five gift cards and send me the numbers.', 'False', 'Gift cards, strange address, no calls allowed'), ('Email from the university, ict@school.example', 'On Saturday from 8.00 to 12.00 the email system will be repaired. You do not need to do anything.', 'Probably real', 'Asks for nothing. Check the notice board'), ('Pop-up window', 'WARNING! 5 viruses found! Click here to clean your computer now!', 'False', 'Fear and hurry. Close the tab'), ('Letter with a QR code on a parking machine', 'Pay here fast and easy.', 'Check by another way', 'A false code can be glued over the right one. Use the machine or the official app'), ('Email from a shop where you bought shoes', 'Thank you for your order. Your invoice is in the attachment: invoice_2026.pdf.exe', 'False', 'The attachment is a program'), ('Call from "the bank"', 'A thief is in your account. Read me the code that you just received, and I will stop him.', 'False', 'No bank asks for the code. End the call, and ring the number on your card')]
T += ['### Ten messages (session 12)', '', 'Real, false, or check by another way? Mark the signs. All addresses are invented.', ''] + tab(['No.', 'How it arrives', 'Message', 'Comment: decision and signs'], [(i, a, b, '') for i, (a, b, *_) in enumerate(MS, 1)])
A += ['### Session 12', ''] + tab(['No.', 'Decision', 'Reason'], [(i, c, d) for i, (_, _, c, d) in enumerate(MS, 1)])
(D/'labtail.md').write_text('\n'.join(T)+'\n'); (D/'lessontail.md').write_text('\n'.join(A)+'\n')
z = D/'practice/ICT100 practice files.zip'
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as q:
    for f in sorted(P.rglob('*')):
        if f.is_file() and f != z: q.write(f, 'ICT100 practice files/'+str(f.relative_to(P)))
print(dbl, emp, cn, ca, ct, len(ag), st.mean(ag), st.median(ag), s6)
