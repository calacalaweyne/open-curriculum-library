"""Original diagrams for ICT100. Loaded by figures.py."""
import math as _m
TEAL, GRN, RED, PUR, PALE = '#0e7c86', '#2f8f6d', '#b3300d', '#5b3ea6', '#eef7f8'
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')
def M(x, y, s, z=16, w=600, f=INK, a='start'): return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" font-weight="{w}" fill="{f}" text-anchor="{a}" font-family="DejaVu Sans Mono,Consolas,Menlo,monospace" xml:space="preserve">{esc(s)}</text>'
def scr(x, y, w, h, f='#fff', bar=NAVY, t=''): return B(x, y, w, h, f, 10, INK, 2.5) + P(f'M{x+1} {y+30}V{y+10}q0 -9 9 -9H{x+w-10}q9 0 9 9V{y+30}Z', bar) + ''.join(O(x+18+i*16, y+16, 4.5, c) for i, c in enumerate([HOT, SUN, MINT])) + (T(x+w/2+20, y+16, t, 14, 600, '#fff') if t else '')
def lines(x, y, w, n, g=13, c='#b9c9d9', last=.6): return ''.join(B(x, y+i*g, w*(last if i == n-1 else 1), 6, c, 3) for i in range(n))
def man(x, y, k=1, f=SKY, s=SKIN): return f'<g transform="translate({x} {y}) scale({k})">' + O(0, -26, 17, s) + P('M-28 34q0 -38 28 -38q28 0 28 38z', f) + '</g>'
def tick(x, y, k=1, c=GRN): return f'<path d="M{x-10*k} {y}l{7*k} {8*k}l{14*k} -{17*k}" fill="none" stroke="{c}" stroke-width="{4.5*k}" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y, k=1, c=RED): return L(x-8*k, y-8*k, x+8*k, y+8*k, c=c, w=4.5*k) + L(x-8*k, y+8*k, x+8*k, y-8*k, c=c, w=4.5*k)
def folder(x, y, k=1, f=SUN): return f'<g transform="translate({x} {y}) scale({k})">' + P('M0 6q0 -6 6 -6h20l8 8h26q6 0 6 6v32q0 6 -6 6H6q-6 0 -6 -6z', '#d9a92e') + P('M0 18h66v28q0 6 -6 6H6q-6 0 -6 -6z', f) + '</g>'

# 1 cycle
b = T(400, 30, 'Every computer does four things', 23, 700)
for i, (h, s, f, c) in enumerate([('Input', 'You touch the|camera button', SUN, INK), ('Processing', 'The computer|makes the picture', TEAL, '#fff'), ('Output', 'You see the|photo', HOT, INK)]):
    x = 20+i*268; b += B(x, 70, 224, 130, f, 16) + T(x+112, 104, h, 22, 700, c) + T(x+112, 154, s, 17, 400, c)
    if i < 2: b += L(x+228, 135, x+260, 135, w=5, arr=True)
b += B(288, 258, 224, 116, NAVY, 16) + T(400, 288, 'Storage', 22, 700, '#fff') + T(400, 334, 'The photo is kept|for later', 17, 400, '#fff') + L(376, 204, 376, 250, w=5, arr=True) + L(424, 254, 424, 210, w=5, arr=True)
b += T(140, 316, 'Wrong data in,|wrong result out', 17, 600, RED)
save('cs01-cycle', 1, 'Four things that every computer does', 'Input, processing and output stand in a row, and storage below is connected with processing in both directions. The example is a photo on a phone.', b, 392)

# 1 parts
b = B(20, 20, 470, 370, PALE, 18, INK, 2.5) + T(255, 48, 'Inside the computer', 20, 700)
b += B(48, 78, 414, 288, '#cfe6da', 10, '#7fb59a', 2) + T(255, 348, 'Motherboard: connects all the parts', 16, 600)
b += B(80, 106, 150, 104, '#5a6b7d', 8, INK, 2) + B(100, 122, 110, 72, '#e8eef4', 5) + T(155, 158, 'Processor|the worker', 17, 700)
for i in range(4): b += B(262, 100+i*30, 172, 22, NAVY, 4) + ''.join(B(272+k*26, 104+i*30, 18, 12, '#8fc0f3', 2) for k in range(6))
b += T(348, 240, 'Memory: the desk', 17, 700) + B(80, 246, 160, 72, NAVY, 8) + T(160, 282, 'Storage:|the cupboard', 17, 700, '#fff')
b += T(642, 34, 'Outside', 20, 700)
b += B(530, 58, 226, 132, INK, 10) + B(540, 68, 206, 112, '#cfe6ff', 4) + T(643, 124, 'Screen: output', 17, 700) + B(628, 190, 30, 14, INK, 2) + B(596, 202, 94, 8, INK, 4)
b += B(530, 232, 172, 62, '#dfe7ef', 8, INK, 2) + ''.join(B(540+c*19, 240+r*17, 15, 12, '#fff', 2, '#8fa3b8', 1) for r in range(3) for c in range(8)) + E(738, 264, 19, 29, '#dfe7ef', INK, 2) + L(738, 238, 738, 254, w=2)
b += T(643, 318, 'Keyboard and mouse: input', 16, 700) + T(643, 364, 'Touch screen:|input and output', 16, 600, TEAL)
save('cs01-parts', 1, 'The main parts of a computer', 'Inside: the motherboard with the processor, the memory and the storage. Outside: the screen for output, and the keyboard and mouse for input.', b, 408)

# 1 desk
b = B(0, 392, 800, 12, '#c9b79c', 0) + B(395, 236, 330, 14, '#8f6a43', 4) + B(690, 250, 14, 142, '#8f6a43', 2)
b += B(610, 92, 16, 116, INK, 4) + P('M596 90h14v120h-14z', '#cfe6ff') + B(600, 208, 14, 28, INK, 2) + B(576, 230, 62, 7, INK, 3)
b += B(446, 226, 96, 9, '#5a6b7d', 3)
b += L(232, 182, 226, 296, c='#3f5873', w=16) + L(226, 306, 330, 306, c='#3f5873', w=16) + L(282, 312, 282, 376, c='#3f5873', w=9) + L(238, 382, 326, 382, c='#3f5873', w=9)
b += L(266, 176, 264, 286, c=SKY, w=52) + L(268, 286, 392, 286, c=NAVY, w=34) + L(392, 286, 392, 374, c=NAVY, w=28) + L(386, 384, 420, 384, c=INK, w=15)
b += O(280, 108, 32, SKIN) + P('M248 106q2 -36 34 -34q22 0 28 18q-28 -4 -36 10l-4 20z', INK) + L(274, 172, 300, 222, c='#1b5fae', w=20) + L(300, 222, 456, 220, c=SKIN, w=15)
b += L(318, 104, 588, 104, c=GRN, w=3, dash='8 6') + T(452, 78, '50 to 100 cm', 19, 700, GRN) + T(720, 100, 'Top of the screen|at eye level|or a little lower', 15.5, 600)
b += T(104, 190, 'Back supported', 16.5, 600) + L(168, 192, 214, 206, w=2) + T(104, 252, 'Elbows close,|wrists straight', 16.5, 600) + T(520, 330, 'Feet flat on the floor', 16.5, 600) + L(430, 340, 418, 372, w=2) + T(596, 372, 'Every 20 minutes|look far for 20 seconds', 14.5, 600, TEAL)
save('cs01-desk', 1, 'A healthy place at the computer', 'A person sits at a desk with the back supported, elbows close, wrists straight and feet flat. The screen is 50 to 100 centimetres away, with its top at eye level.', b, 408)

# 2 tree
b = ''
def node(x, y, s, w=190, f=SUN): return folder(x, y, .62) + T(x+50, y+17, s, 17, 600, a='start')
b += node(30, 180, 'Documents') + L(182, 197, 196, 197, w=2.5) + L(196, 72, 196, 330, w=2.5)
for y, s in [(55, 'University'), (180, 'Family'), (313, 'Work')]: b += L(196, y+17, 212, y+17, w=2.5) + node(218, y, s)
b += L(360, 72, 384, 72, w=2.5) + L(384, 72, 384, 197, w=2.5)
for y, s in [(55, 'Year1'), (180, 'Year2')]: b += L(384, y+17, 400, y+17, w=2.5) + node(406, y, s)
b += L(508, 72, 556, 72, w=2.5) + L(556, 40, 556, 250, w=2.5)
for y, s in [(23, 'ENG101'), (75, 'ICT100'), (127, 'MAT110')]: b += L(556, y+17, 572, y+17, w=2.5) + node(578, y, s)
b = b.replace(L(556, 40, 556, 250, w=2.5), L(556, 40, 556, 144, w=2.5))
b += L(598, 110, 598, 118, w=2) if 0 else ''
b += B(406, 262, 372, 118, PALE, 14) + T(592, 284, 'Inside ICT100', 17, 700) + ''.join(folder(424+i*88, 300, .5) + T(441+i*88, 346, s, 13.5, 600) for i, s in enumerate(['Notes', 'Assignments', 'Pictures', 'Archive']))
b += T(300, 408, 'Path: Documents / University / Year1 / ICT100 / Assignments', 17, 700, TEAL)
save('cs02-tree', 2, 'A tree of folders', 'The folder Documents holds University, Family and Work. University holds Year1 and Year2. Year1 holds three courses. ICT100 holds Notes, Assignments, Pictures and Archive.', b, 430)

# 2 units
b = T(400, 30, 'Each step is 1,000 times larger', 23, 700)
for i, (u, n, e, f, c) in enumerate([('B', 'byte', 'one letter', '#dfe9f3', INK), ('kB', 'kilobyte', 'half a page|of text', '#b9d7f5', INK), ('MB', 'megabyte', 'a photo:|2 to 5 MB', SKY2 if 'SKY2' in globals() else '#8fc0f3', INK), ('GB', 'gigabyte', 'a film:|1 to 4 GB', TEAL, '#fff'), ('TB', 'terabyte', 'a large|disk', NAVY, '#fff')]):
    x, h = 30+i*150, 110+i*46; b += B(x, 380-h, 140, h, f, 8) + T(x+70, 380-h+30, u, 28, 700, c) + T(x+70, 380-h+58, n, 15.5, 600, c) + T(x+70, 356 if '|' in e else 358, e, 15, 400, c)
for i in range(4): x, y = 100+i*150, 270-i*46; b += Q(f'M{x} {y-8}q54 -66 112 -58', 'none', HOT, 4) + P(f'M{x+108} {y-76}l18 12l-19 9z', HOT) + T(x+30, y-72, '× 1,000', 15.5, 700)
b += T(400, 412, 'Going back to a smaller number: divide by 1,000', 17, 600)
save('cs02-units', 2, 'Units of storage', 'Five steps: byte, kilobyte, megabyte, gigabyte and terabyte. Each one is 1,000 times larger than the one before.', b, 432)

# 2 backup
b = ''
for i, (n, h) in enumerate([('3', 'copies'), ('2', 'kinds|of storage'), ('1', 'in another|building')]): b += O(90+i*245, 62, 38, [TEAL, NAVY, HOT][i]) + T(90+i*245, 63, n, 40, 700, '#fff' if i < 2 else INK) + T(140+i*245, 62, h, 18, 700, a='start')
b += P('M40 190L250 120L460 190V372H40Z', '#eef3f8') + Q('M40 190L250 120L460 190V372H40Z', 'none', INK, 3) + T(250, 172, 'At home', 18, 700)
b += B(82, 220, 130, 82, INK, 8) + B(90, 228, 114, 66, '#cfe6ff', 3) + P('M66 306h162l12 14H54z', '#5a6b7d') + T(147, 346, 'Laptop', 17, 600)
b += B(296, 226, 110, 74, NAVY, 10) + O(384, 282, 5, MINT) + L(351, 300, 351, 318, w=5) + T(351, 346, 'Disk, in a drawer', 17, 600)
b += E(645, 214, 92, 42, '#cfe6ff') + O(590, 208, 40, '#cfe6ff') + O(690, 204, 46, '#cfe6ff') + O(638, 182, 46, '#cfe6ff') + T(642, 208, 'Cloud', 21, 700) + B(560, 292, 164, 80, '#fff', 8, INK, 2.5) + T(642, 332, 'Another town or|another building', 16, 600)
b += L(470, 236, 540, 222, w=5, c=TEAL, arr=True) + T(400, 402, 'Fire, theft or a broken disk cannot take all three', 18, 600)
save('cs02-backup', 2, 'The 3-2-1 rule', 'Three copies on two kinds of storage: a laptop and a disk at home, and one copy in the cloud or another building.', b, 424)

# 3 styles
b = B(20, 60, 200, 250, PALE, 16) + T(120, 86, 'The styles', 19, 700)
for i, (s, z, c) in enumerate([('Title', 23, NAVY), ('Heading 1', 20, HOT), ('Heading 2', 17, NAVY), ('Text body', 15, INK)]): b += B(36, 108+i*48, 168, 40, '#fff', 8, HOT if i == 1 else '#c5d3e0', 3 if i == 1 else 1.5) + T(120, 128+i*48, s, z, 700 if i < 3 else 400, RED if i == 1 else c)
for i, (h, c, z) in enumerate([('Before', NAVY, 17), ('After', RED, 21)]):
    x = 290+i*262; b += B(x, 60, 226, 320, '#fff', 6, INK, 2) + T(x+113, 36, h, 19, 700)
    for k in range(3): b += T(x+18, 92+k*98, ['Water', 'Food', 'Health'][k], z, 700, c, a='start') + lines(x+18, 112+k*98, 188, 4)
b += L(222, 176, 278, 176, w=5, c=HOT, arr=True) + L(520, 210, 544, 210, w=5, arr=True) + T(120, 350, 'Change Heading 1|once: all the headings|follow', 16.5, 600)
save('cs03-styles', 3, 'One change of a style changes all headings', 'A list of styles, and the same page before and after. When the style Heading 1 is changed, all three headings change.', b, 400)

# 3 letter
b = B(250, 14, 330, 440, '#fff', 6, INK, 2.5); P_ = [(40, 'Sender', 36, 3, .7), (100, 'Date', 100, 1, 1), (128, 'Receiver', 126, 3, .7), (186, 'Subject', 186, 1, 1), (216, 'Greeting', 216, 1, 1), (246, 'Why you write', 244, 3, .7), (300, 'What the reader|must know', 296, 4, .5), (362, 'What you ask,|and by when', 358, 3, .7), (412, 'Closing, signature|and name', 410, 2, .9)]
for i, (y, t, ly, n, la) in enumerate(P_):
    left = i % 2 == 0; c = HOT if i in (3, 7) else '#8fa3b8'
    w = 130 if i in (0, 2) else 110 if i in (1, 4, 8) else 240 if i == 3 else 286; b += lines(272, ly, w, n, 12, HOT if i in (3, 7) else '#b9c9d9', la)
    if left: b += T(222, y, t, 16, 700 if i in (3, 7) else 600, a='end') + L(230, y, 262, y, w=1.8)
    else: b += T(610, y, t, 16, 700 if i in (3, 7) else 600, RED if i in (3, 7) else INK, a='start') + L(602, y, 272+w+8, y, w=1.8)
b += T(690, 40, 'The two orange|parts decide if|you get an answer', 15, 600, RED)
save('cs03-letter', 3, 'The parts of a formal letter', 'A page with nine labelled parts: sender, date, receiver, subject, greeting, why you write, what the reader must know, what you ask and by when, and closing. Subject and request are marked.', b, 468)

# 4 table
b = T(195, 28, 'Hard to read', 20, 700, RED) + T(600, 28, 'Easy to compare', 20, 700, GRN)
R_ = [('North', '1,250'), ('South', '980'), ('East', '12,400'), ('West', '705')]
for r in range(5):
    y = 50+r*52
    for c in range(2): b += B(20+c*175, y, 175, 52, '#fff' if r else '#fff', 0, INK, 3.5)
    a, n = (['Place', 'Water'] if r == 0 else [R_[r-1][0], R_[r-1][1]+' litres']); b += T(107, y+26, a, 17, 400) + T(282, y+26, n, 17, 400)
b += B(420, 50, 360, 52, TEAL, 8) + T(440, 76, 'Place', 18, 700, '#fff', a='start') + T(760, 76, 'Water (litres)', 18, 700, '#fff', a='end')
for r, (a, n) in enumerate(R_): y = 102+r*52; b += (B(420, y, 360, 52, PALE, 0) if r % 2 else '') + T(440, y+26, a, 18, 600, a='start') + T(760, y+26, n, 18, 400, a='end') + L(420, y+52, 780, y+52, w=1.2, c='#a9bccd')
b += T(195, 346, 'Heavy lines, unit in every cell,|numbers in the centre', 16, 400) + T(600, 346, 'Clear header with the unit,|numbers to the right', 16, 400)
save('cs04-table', 4, 'The same table, two ways', 'Left: a table with heavy lines, centred numbers and the unit in every cell. Right: a clear header with the unit, and numbers aligned to the right.', b, 376)

# 4 contents
b = B(24, 40, 210, 280, '#fff', 6, INK, 2) + T(129, 66, 'Page 2', 14, 400) + T(42, 96, 'Introduction', 18, 700, TEAL, a='start') + lines(42, 116, 172, 5) + T(42, 208, 'How we worked', 18, 700, TEAL, a='start') + lines(42, 228, 172, 5)
b += B(56, 330, 146, 34, TEAL, 8) + T(129, 347, 'Heading styles', 16, 700, '#fff')
b += L(244, 180, 306, 180, w=6, c=HOT, arr=True) + T(276, 148, 'Insert', 16, 700)
b += B(322, 40, 220, 280, '#fff', 6, INK, 2) + T(432, 72, 'Contents', 20, 700)
for i, (h, n) in enumerate([('Introduction', '2'), ('How we worked', '2'), ('Results', '3'), ('Limits', '4')]): y = 114+i*44; b += T(340, y, h, 16, 600, a='start') + T(524, y, n, 16, 600, a='end') + L(340+len(h)*8.8+6, y+5, 506, y+5, w=2, c='#8fa3b8', dash='1 6')
b += L(552, 180, 612, 180, w=6, c=HOT, arr=True) + T(582, 148, 'Update', 16, 700)
b += B(628, 40, 148, 280, SOFT, 12) + T(702, 88, 'You add|two pages', 17, 700) + T(702, 150, 'Results: 5', 17, 600) + T(702, 180, 'Limits: 6', 17, 600) + T(702, 254, 'The program|counts again,|when you ask|for it', 16, 400)
b += T(432, 348, 'Never type page numbers by hand', 17, 700, RED)
save('cs04-contents', 4, 'Headings build the table of contents', 'Headings with styles become a table of contents with page numbers. After two new pages, the command Update changes the numbers.', b, 382)

# 5 sheet
b = scr(20, 14, 760, 376, '#fff', TEAL, 'Sales') + B(34, 56, 70, 34, '#fff', 5, '#8fa3b8', 1.5) + M(69, 79, 'D2', 18, 700, INK, 'middle') + B(116, 56, 640, 34, '#fff3d6', 5, HOT, 3) + M(130, 79, '=B2*C2', 19, 700)
X_ = [34, 84, 264, 434, 584, 756]; H_ = ['', 'A', 'B', 'C', 'D']; rows = [['1', 'Item', 'Number sold', 'Price', 'Sales'], ['2', 'Pens', '40', '0.50', '20.00'], ['3', 'Notebooks', '25', '1.20', '30.00'], ['4', 'Rulers', '10', '0.80', '8.00'], ['5', 'Bags', '4', '15.00', '60.00'], ['6', 'Total', '', '', '118.00']]
for c in range(5): b += B(X_[c], 104, X_[c+1]-X_[c], 30, '#dfe9f3', 0, '#a9bccd', 1) + T((X_[c]+X_[c+1])/2, 119, H_[c], 17, 700)
for r, q in enumerate(rows):
    y = 134+r*40
    for c in range(5):
        w = X_[c+1]-X_[c]; b += B(X_[c], y, w, 40, '#dfe9f3' if c == 0 else SOFT if r == 0 else '#e8f5ef' if r == 5 else '#fff', 0, '#a9bccd', 1)
        b += T(X_[c]+25, y+20, q[0], 17, 700) if c == 0 else T(X_[c]+12, y+20, q[c], 17, 700 if r in (0, 5) else 400, a='start') if c == 1 or r == 0 else T(X_[c+1]-12, y+20, q[c], 17, 700 if r == 5 else 400, a='end')
b += B(584, 174, 172, 40, 'none', 0, HOT, 5) + B(750, 208, 11, 11, HOT, 1)
b += T(230, 420, 'The cell D2 shows the result', 17, 600) + T(590, 420, 'The formula bar shows the truth', 17, 700, RED)
save('cs05-sheet', 5, 'A spreadsheet and its parts', 'A table with columns A to D and rows 1 to 6. The cell D2 is chosen. It shows 20.00, and the formula bar shows the formula B2 times C2.', b, 442)

# 5 refs
b = ''
for i, (h, f, g, ok) in enumerate([('Relative address', '=D2*G1', ['=D2*G1', '=D3*G2', '=D4*G3'], 0), ('Fixed address', '=D2*$G$1', ['=D2*$G$1', '=D3*$G$1', '=D4*$G$1'], 1)]):
    x = 20+i*395; b += B(x, 14, 366, 372, PALE if ok else '#fdf0ea', 16) + T(x+183, 42, h, 21, 700, GRN if ok else RED)
    for r in range(3):
        y = 76+r*66; b += B(x+18, y, 178, 46, '#fff', 4, '#8fa3b8', 1.5) + M(x+30, y+30, g[r], 17, 600)
        b += B(x+256, y, 88, 46, SUN if r == 0 else '#fff', 4, '#8fa3b8', 1.5) + T(x+300, y+23, '10%' if r == 0 else 'empty', 17 if r == 0 else 15, 700 if r == 0 else 400) + T(x+242, y+23, f'G{r+1}', 14, 700, a='end')
        b += L(x+198, y+23, x+214, y+23, w=3, c=GRN if ok or r == 0 else RED) if 0 else ''
        res = ['2.00', '3.00' if ok else '0', '0.80' if ok else '0'][r]
        b += T(x+107, y+57, f'result {res}', 13.5, 600, GRN if ok or r == 0 else RED)
    b += T(x+183, 300, 'The address moves down|and finds empty cells' if not ok else 'The address stays|at G1', 17, 600) + T(x+183, 354, 'No error message!' if not ok else '$ means: do not move', 18, 700, RED if not ok else GRN)
save('cs05-refs', 5, 'Relative and fixed addresses', 'Without dollar signs the address G1 becomes G2 and G3 when the formula is copied, and the result is zero. With dollar signs it stays at G1, and all the results are right.', b, 400)

# 6 if
b = M(400, 34, '=IF(F2>=50,"Pass","Repeat")', 23, 700, INK, 'middle')
b += B(30, 128, 130, 76, SOFT, 12) + T(95, 166, 'F2 = 77', 21, 700) + L(164, 166, 212, 166, w=5, arr=True)
b += P('M400 70L570 166L400 262L230 166Z', SUN) + T(400, 166, 'Is F2|at least 50?', 21, 700)
b += L(572, 166, 632, 166, w=5, c=GRN, arr=True) + T(600, 142, 'yes', 18, 700, GRN) + B(644, 128, 136, 76, GRN, 12) + T(712, 166, 'Pass', 24, 700, '#fff')
b += L(400, 264, 400, 304, w=5, c=RED, arr=True) + T(428, 284, 'no', 18, 700, RED) + B(332, 316, 136, 66, HOT, 12) + T(400, 349, 'Repeat', 23, 700)
b += T(135, 262, 'Test the edge:', 18, 700) + ''.join(T(135, 292+i*28, s, 18, 600, c) for i, (s, c) in enumerate([('49: Repeat', RED), ('50: Pass', GRN), ('51: Pass', GRN)]))
b += T(640, 318, 'First part: the question|Second part: if yes|Third part: if no', 17, 600)
save('cs06-if', 6, 'How IF decides', 'The value of F2 goes to the question: is it at least 50? If yes, the answer is Pass. If no, the answer is Repeat.', b, 400)

# 6 sort
b = ''
O_ = [('Ben', 47), ('Grace', 94), ('Elif', 45), ('David', 87)]
def tb(x, t, c, rows, sel, ok):
    s = T(x+115, 30, t, 18, 700, c)
    for r, q in enumerate([('Name', 'Total')]+rows):
        for k in range(2): s += B(x+k*130, 56+r*44, 130 if k == 0 else 100, 44, SOFT if r == 0 else '#fff', 0, '#a9bccd', 1.2) + (T(x+14, 78+r*44, str(q[0]), 17, 700 if r == 0 else 400, a='start') if k == 0 else T(x+216, 78+r*44, str(q[1]), 17, 700 if r == 0 else 400, a='end'))
    return s
b += tb(20, 'First list', INK, O_, 0, 1) + tb(285, 'Only one column sorted', RED, [(n, v) for (n, _), v in zip(O_, sorted((v for _, v in O_), reverse=True))], 0, 0) + tb(550, 'The whole list sorted', GRN, sorted(O_, key=lambda z: -z[1]), 0, 1)
b += B(415, 100, 100, 176, 'none', 4, RED, 5) + B(550, 100, 230, 176, 'none', 4, GRN, 5)
b += T(400, 316, 'Ben has 94?|The records are broken', 17, 700, RED) + T(665, 316, 'Grace has 94,|as before', 17, 700, GRN) + T(135, 316, 'Look at one|record: Grace, 94', 17, 600)
save('cs06-sort', 6, 'Sort whole records', 'The first list has Grace with 94. When only the column of totals is sorted, Ben gets 94. When the whole list is sorted, Grace still has 94.', b, 350)

# 7 charts
b = ''
for i, (q, k, e) in enumerate([('Which is larger?', 'Bar chart', 'Visits in|five libraries'), ('How did it change?', 'Line chart', 'Visits in|each month'), ('Which share?', 'Pie chart', 'Four kinds|of books'), ('Do they go together?', 'Scatter chart', 'Study hours|and marks')]):
    x = 12+i*197; b += B(x, 10, 185, 380, PALE, 14) + T(x+92, 38, q, 16.5, 700) + B(x+14, 62, 157, 176, '#fff', 8) + T(x+92, 268, k, 20, 700, TEAL) + T(x+92, 330, e, 16, 400)
    if i == 0: b += ''.join(B(x+24, 78+j*30, w, 20, HOT if j == 0 else SKY, 3) for j, w in enumerate([136, 112, 90, 62, 40])) + L(x+24, 70, x+24, 230, w=2.5)
    if i == 1: b += L(x+28, 74, x+28, 222, x+162, 222, w=2.5) + L(*[v for j, z in enumerate([120, 150, 210, 180, 310, 230]) for v in (x+38+j*23, 222-z*.42)], c=HOT, w=4) + ''.join(O(x+38+j*23, 222-z*.42, 5, NAVY) for j, z in enumerate([120, 150, 210, 180, 310, 230]))
    if i == 2:
        a0 = -90
        for p, f in [(45, TEAL), (25, SUN), (20, HOT), (10, NAVY)]:
            a1 = a0+p*3.6; p0, p1 = [(x+92+66*_m.cos(_m.radians(z)), 150+66*_m.sin(_m.radians(z))) for z in (a0, a1)]; b += P(f'M{x+92} 150L{p0[0]:.1f} {p0[1]:.1f}A66 66 0 0 1 {p1[0]:.1f} {p1[1]:.1f}Z', f); a0 = a1
    if i == 3: b += L(x+28, 74, x+28, 222, x+162, 222, w=2.5) + ''.join(O(x+42+u*12, 212-v*1.5, 5.5, PUR) for u, v in [(0, 12), (1, 20), (2, 16), (3, 34), (4, 30), (5, 48), (6, 44), (7, 66), (8, 60), (9, 80)])
save('cs07-charts', 7, 'The question chooses the chart', 'Four questions and their charts: which is larger, a bar chart; how did it change, a line chart; which share, a pie chart; do they go together, a scatter chart.', b, 402)

# 7 axis
b = ''
V_ = [(2024, 1000), (2025, 1040), (2026, 1060)]
for i, (h, lo, k, c, tk) in enumerate([('The axis begins at 0', 0, .22, GRN, [0, 500, 1000]), ('The axis begins at 990', 990, 3.3, RED, [990, 1010, 1030, 1050])]):
    x = 20+i*395; b += B(x, 14, 366, 372, PALE if i == 0 else '#fdf0ea', 16) + T(x+183, 42, h, 20, 700, c) + L(x+78, 70, x+78, 316, x+350, 316, w=2.5)
    for t in tk: y = 316-(t-lo)*k; b += T(x+70, y, f'{t:,}', 14.5, 600, a='end') + L(x+78, y, x+350, y, w=1, c='#b9c9d9')
    for j, (yr, v) in enumerate(V_): h_ = (v-lo)*k; b += B(x+98+j*84, 316-h_, 62, h_, TEAL if i == 0 else HOT, 0) + T(x+129+j*84, 336, str(yr), 15.5, 600) + T(x+129+j*84, 316-h_-12, f'{v:,}', 15, 700)
    b += T(x+183, 366, 'True: a rise of 6%' if i == 0 else '“Seven times as many!”', 18, 700, c)
save('cs07-axis', 7, 'The same numbers, two charts', 'Visits of 1,000, 1,040 and 1,060. With an axis from zero the bars are nearly equal. With an axis from 990 the last bar is seven times as high as the first.', b, 400)

# 8 slides
b = T(200, 26, 'A slide that people cannot read', 18, 700, RED) + T(600, 26, 'A slide that helps', 18, 700, GRN)
b += B(16, 48, 372, 232, '#fff', 6, INK, 2.5) + T(202, 68, 'Water', 14, 700) + ''.join(B(30, 84+j*11.5, 344 if j % 5 != 4 else 200, 5, '#8fa3b8', 2) for j in range(16))
b += B(412, 48, 372, 232, NAVY, 6) + T(598, 88, 'One well for 300 families', 25, 700, '#fff') + Q('M470 262v-58h70v58', 'none', '#fff', 5) + P('M456 206l49 -42l49 42z', HOT) + B(462, 238, 86, 28, '#8fc0f3', 4)
b += ''.join(man(602+(j % 5)*36, 192+(j//5)*52, .6, [SUN, MINT, HOT, SKY, '#cfe6ff'][j % 5], [SKIN, '#e0b08a', '#7a4a2c'][j % 3]) for j in range(10))
for i, (s, c) in enumerate([('A title without a point', 0), ('90 small words', 0), ('Everyone reads, nobody listens', 0)]): b += cross(34, 312+i*32, .8) + T(58, 312+i*32, s, 17, 400, a='start')
for i, s in enumerate(['The title says the point', 'One picture, few words', 'The speaker tells the rest']): b += tick(430, 312+i*32, .8) + T(454, 312+i*32, s, 17, 400, a='start')
save('cs08-slides', 8, 'Two slides about the same subject', 'Left: a slide with the title Water and many lines of small text. Right: a slide with the words One well for 300 families and a simple picture.', b, 398)

# 9 journey
b = T(400, 26, 'You ask for a page', 21, 700)
N_ = [(70, 'Your phone', 'client'), (235, 'Router', 'at home'), (400, 'Provider', 'connects you'), (715, 'Server', 'has the page')]
b += B(44, 86, 52, 92, INK, 9) + B(50, 96, 40, 66, '#cfe6ff', 2) + O(70, 170, 4, '#fff')
b += B(198, 128, 74, 34, NAVY, 7) + ''.join(O(212+i*14, 146, 4, MINT) for i in range(3)) + L(212, 128, 206, 98, w=4) + L(258, 128, 264, 98, w=4)
b += P('M372 176L396 84h8L428 176z', '#5a6b7d') + L(382, 142, 418, 142, c='#fff', w=3) + L(388, 116, 412, 116, c='#fff', w=3) + Q('M376 84q24 -26 48 0', 'none', HOT, 4) + Q('M364 74q36 -40 72 0', 'none', HOT, 4)
b += ''.join(B(676, 80+i*33, 78, 28, NAVY, 5) + O(690, 94+i*33, 4, MINT) + B(704, 91+i*33, 38, 6, '#8fc0f3', 3) for i in range(3))
for x, h, s in N_: b += T(x, 206, h, 18, 700) + T(x, 230, s, 15.5, 400)
b += L(104, 122, 186, 122, w=4, c=TEAL, arr=True) + L(280, 122, 358, 122, w=4, c=TEAL, arr=True) + L(440, 110, 500, 82, 600, 82, 664, 110, w=4, c=TEAL, arr=True)
b += L(664, 146, 600, 168, 500, 168, 444, 146, w=4, c=HOT, arr=True) + L(358, 150, 282, 150, w=4, c=HOT, arr=True) + L(186, 150, 106, 150, w=4, c=HOT, arr=True)
b += T(552, 62, 'question', 16, 700, TEAL) + T(566, 194, 'answer in small packets', 16, 700, RED) + ''.join(B(500+i*30, 118, 20, 16, SUN, 3, INK, 1.5) for i in range(4))
b += B(270, 266, 260, 92, SOFT, 14) + T(400, 290, 'DNS: the telephone book', 18, 700) + M(400, 322, 'library.example.edu', 15, 600, INK, 'middle') + M(400, 346, '= 192.0.2.17', 15, 700, TEAL, 'middle') + L(400, 240, 400, 260, w=4, arr=True)
save('cs09-journey', 9, 'The journey of a web page', 'A question goes from the phone to the router, the provider and the server. The answer comes back in small packets. DNS changes the name into a number.', b, 374)

# 9 address
b = ''
def adr(y, parts, note, c):
    s, x = '', 40
    for t, f, col in parts: w = len(t)*13.3; s += (B(x-2, y-28, w+4, 42, f, 6) if f else '') + M(x, y, t, 22, 700, col); x += w
    return s + T(40, y+36, note, 17, 700, c, a='start')
b += T(400, 28, 'The owner stands just before the first single slash /', 20, 700)
b += adr(96, [('https://', None, '#47607c'), ('mail.', None, '#47607c'), ('mybank.example', GRN, '#fff'), ('/login', None, '#47607c')], 'Owner: mybank.example', GRN)
b += adr(216, [('https://', None, '#47607c'), ('mybank.example.', None, '#47607c'), ('help-login.test', RED, '#fff'), ('/', None, '#47607c')], 'Owner: help-login.test. The name of the bank is only decoration', RED)
b += Q('M560 296H250', 'none', INK, 4) + P('M254 286l-20 10l20 10z', INK) + T(400, 324, 'Start at the slash and read to the left', 17, 600)
save('cs09-address', 9, 'Find the owner in the address', 'In the first address the owner is mybank.example. In the second one the owner is help-login.test, although the name of the bank stands in front.', b, 346)

# 9 trouble
b = T(400, 28, 'Search from near to far', 22, 700)
for i, (h, s, f, c) in enumerate([('1. The page', 'Do other|pages|open?', '#dfe9f3', INK), ('2. The device', 'Do other|phones|work?', '#b9d7f5', INK), ('3. The router', 'Are the|lights on?|Restart it', '#5ea2ea', INK), ('4. The account', 'Is the data|paid? Is the|date right?', TEAL, '#fff'), ('5. The provider', 'Call, and say|what you|have tested', NAVY, '#fff')]):
    x = 14+i*156; b += P(f'M{x} 66h126l24 74l-24 74h-126l{24 if i else 0} -74z', f) + T(x+70, 94, h, 15, 700, c) + T(x+82, 150, s, 15, 400, c)
b += T(400, 252, 'Change one thing at a time, and write down what you did', 18, 600, RED)
save('cs09-trouble', 9, 'Five steps when the internet does not work', 'Five arrows from near to far: the page, the device, the router, the account and the provider, each with a question.', b, 280)

# 10 search
b = ''
for i, (h, s, f, c) in enumerate([('1. Your question', 'Why do young people in towns sleep too little?', SOFT, INK), ('2. Important words', 'young people · towns · sleep · little', '#b9d7f5', INK), ('3. Similar words', 'adolescents, teenagers · urban · sleep duration, insomnia', TEAL, '#fff'), ('4. Search with better words', '"sleep duration" adolescents urban site:who.int', NAVY, '#fff')]):
    y = 14+i*92; b += B(70+i*22, y, 660-i*44, 72, f, 14) + T(400, y+23, h, 18, 700, c) + (T(400, y+50, s, 16.5, 400, c) if i < 3 else M(400, y+56, s, 15.5, 600, SUN, 'middle')) + (L(400, y+75, 400, y+86, w=5, c=HOT, arr=True) if i < 3 else '')
b += Q('M738 330Q790 200 752 60', 'none', HOT, 4) + P('M742 70l6 -20l16 14z', HOT) + T(764, 372, 'Repeat', 15, 700, RED)
save('cs10-search', 10, 'From a question to good search words', 'Four steps: the question, the important words, similar words, and a new search with better words. Then repeat.', b, 388)

# 10 sift
b = ''
for i, (l, h, s) in enumerate([('S', 'Stop', 'Strong feeling?|Wait before|you share'), ('I', 'Investigate', 'Who is|behind it?'), ('F', 'Find', 'What do other|trusted sources|say?'), ('T', 'Trace', 'Go back to the|first photo, number|or quotation')]):
    x = 14+i*196; f = [HOT, SUN, MINT, SKY2 if 'SKY2' in globals() else '#8fc0f3'][i]; b += B(x, 14, 184, 270, PALE, 16) + O(x+92, 74, 44, f) + T(x+92, 75, l, 46, 700) + T(x+92, 146, h, 22, 700) + T(x+92, 214, s, 17, 400)
b += T(400, 312, 'Leave the page, and see what others say about it', 19, 700, TEAL)
save('cs10-sift', 10, 'The four moves of SIFT', 'Stop, investigate the source, find better coverage, and trace the claim to its first place.', b, 336)

# 11 email
b = scr(150, 12, 470, 416, '#fff', NAVY, 'New message'); 
for y, a, t in [(64, 'To', 'okafor@university.example'), (98, 'Subject', 'ICT100, Group B: absent on 3 December')]: b += T(166, y, a, 15, 700, '#47607c', a='start') + T(236, y, t, 16, 600, a='start') + L(162, y+17, 608, y+17, w=1.2, c='#b9c9d9')
for y, t in [(142, 'Dear Dr Okafor,'), (178, 'I am Ana Costa from ICT100, Group B. I was ill on'), (200, '3 December and missed the class about charts.'), (238, 'I have read chapter 7 and done the self-test.'), (276, 'May I do the laboratory session with Group A on'), (298, 'Thursday at 10? Please let me know by Wednesday.'), (338, 'Kind regards,'), (360, 'Ana Costa, Group B')]: b += T(168, y, t, 16, 400, a='start')
b += B(160, 262, 450, 50, 'none', 6, HOT, 3) + B(160, 392, 200, 26, SOFT, 6) + T(170, 405, 'notes_chapter7.pdf', 14, 600, a='start')
for y, t, yy in [(98, 'Course, purpose', 98), (178, 'Who and why', 186), (287, 'One request|with a date', 287), (405, 'Attach first', 405)]: b += T(134, yy, t, 15, 700, RED if y == 287 else INK, a='end') + L(138, yy, 156, yy, w=2)
b += T(634, 64, 'Type the|address last', 15, 700, a='start') + T(634, 345, 'Full name|and group', 15, 700, a='start') + T(634, 188, 'Short|paragraphs', 15, 600, a='start')
save('cs11-email', 11, 'An email that gets an answer', 'An email with a clear subject, a greeting, who writes and why, one request with a date, a closing with the full name, and an attachment. The request is marked.', b, 442)

# 11 share
b = T(400, 26, 'How much may they do, and who are they?', 21, 700)
for i, (h, s, f, c) in enumerate([('Viewer', 'reads', '#dfe9f3', INK), ('Commenter', 'reads and comments', '#8fc0f3', INK), ('Editor', 'changes and deletes', NAVY, '#fff')]): b += B(24+i*254, 54, 242, 82, f, 12) + T(145+i*254, 82, h, 20, 700, c) + T(145+i*254, 112, s, 16.5, 400, c)
for i, (h, r, f) in enumerate([('Named people', 58, MINT), ('Everyone in|the organisation', 78, SUN), ('Anyone with|the link', 98, HOT)]):
    x = [130, 370, 645][i]; b += O(x, 262, r, f)
    n = [2, 5, 9][i]
    for k in range(n): b += man(x+((k-(n-1)/2)*26 if n < 9 else (k % 3-1)*48), 262+(0 if n < 9 else (k//3-1)*46+8), .62 if n < 9 else .56, [NAVY, SKY, PUR, TEAL, '#47607c'][k % 5], [SKIN, '#e0b08a', '#7a4a2c'][k % 3])
    b += T(x, 382, h, 17, 700)
b += T(400, 432, 'Give the smallest permission that is enough, for the shortest time', 18, 700, TEAL)
save('cs11-share', 11, 'Permission and people', 'Three permissions: viewer, commenter and editor. Three circles that grow: named people, everyone in the organisation, and anyone with the link.', b, 454)

# 11 channel
b = L(110, 340, 780, 340, w=3, arr=True) + L(110, 340, 110, 24, w=3, arr=True) + T(445, 366, 'More details, or it must be kept', 17, 700) + T(52, 180, 'More|urgent|or more|personal', 16, 700)
for x, y, w, h, t, s, f, c in [(130, 40, 230, 82, 'Call or go there', 'danger, bad news', HOT, INK), (420, 78, 250, 82, 'Meeting and a note', 'decision of several people', SUN, INK), (150, 226, 200, 82, 'Chat', 'short question', MINT, INK), (400, 206, 170, 82, 'Email', 'request, proof', '#8fc0f3', INK), (596, 232, 180, 82, 'Shared file', 'many writers', NAVY, '#fff')]: b += B(x, y, w, h, f, 14) + T(x+w/2, y+28, t, 19, 700, c) + T(x+w/2, y+57, s, 16, 400, c)
save('cs11-channel', 11, 'Choose the right channel', 'A map with two directions: how urgent or personal, and how many details. Call for danger, meet for decisions, chat for short questions, email for requests, a shared file for many writers.', b, 388)

# 12 password
b = T(400, 28, 'How many passwords must a computer try?', 21, 700)
for i, (a, n, w, f) in enumerate([('8 small letters', 'about 200 thousand million', 210, HOT), ('5 random words from a list of 7,776', 'about 28 million million million', 470, '#8fc0f3'), ('15 random small letters', 'about 1,700 million million million', 560, GRN)]):
    y = 58+i*78; b += T(40, y+12, a, 18, 700, a='start') + B(40, y+26, w, 34, f, 6) + T(52 if i else 262, y+43, n, 16.5, 700 if i else 600, '#fff' if i == 2 else INK, a='start')
b += T(400, 316, 'Each letter more makes the work 26 times longer', 18, 600, TEAL)
b += B(110, 342, 580, 66, SOFT, 14) + T(400, 375, 'Long. Random. A different one for each account.|A password manager remembers them.', 17, 700)
save('cs12-password', 12, 'Length makes a password strong', 'Eight small letters give about 200 thousand million choices. Five random words and fifteen random letters give many million times more. The bars are not to scale.', b.replace('</g>', '</g>') + T(690, 254, 'not to scale', 13.5, 400), 422)
assert 26**8 == 208827064576 and round(7776**5/1e18) == 28 and round(26**15/1e18) == 1677

# 12 factor
b = ''
for i, (h, s) in enumerate([('Know', 'password, PIN'), ('Have', 'phone, key, card'), ('Are', 'fingerprint, face')]):
    x = 14+i*180; b += B(x, 14, 168, 208, [SOFT, '#fff3d6', '#e3f4ec'][i], 14) + T(x+84, 160, h, 23, 700) + T(x+84, 194, s, 16, 400)
b += B(58, 62, 80, 34, '#fff', 6, INK, 2.5) + ''.join(O(74+i*16, 79, 4.5, INK) for i in range(4))
b += B(256, 36, 44, 84, INK, 8) + B(261, 46, 34, 58, '#cfe6ff', 2) + M(278, 80, '481', 13, 700, INK, 'middle') + O(328, 66, 13, 'none', HOT, 6) + L(328, 80, 328, 116, w=6, c=HOT) + L(328, 106, 340, 106, w=5, c=HOT)
b += ''.join(Q(f'M{458-r} {112}q0 {-r*1.9:.0f} {r} {-r*1.9:.0f}q{r} 0 {r} {r*1.9:.0f}', 'none', TEAL, 4) for r in (10, 19, 28, 37))
b += B(560, 14, 226, 208, PALE, 14, TEAL, 3) + T(673, 44, 'Two different kinds', 18, 700) + tick(596, 88, .9) + T(620, 88, 'password + code', 17, 600, a='start') + tick(596, 124, .9) + T(620, 124, 'PIN + card', 17, 600, a='start') + cross(596, 162, .8) + T(620, 162, 'password +|second password', 16, 600, RED, a='start')
b += B(14, 244, 772, 92, NAVY, 14) + T(400, 272, 'A thief with only your password stays outside', 20, 700, '#fff') + T(400, 308, 'Turn it on first for your email. Never tell anyone the code.', 18, 600, SUN)
save('cs12-factor', 12, 'Two different kinds of proof', 'Something you know, something you have, and something you are. Two different kinds together are strong. Two passwords are not two kinds.', b, 350)

# 12 phish
b = B(236, 10, 300, 400, INK, 30) + B(250, 42, 272, 334, '#f3f6fa', 6) + T(386, 27, 'Messages', 14, 600, '#fff') + B(264, 62, 244, 250, '#fff', 12, '#b9c9d9', 1.5)
for i, t in enumerate(['Your parcel could not', 'be delivered. Pay a fee', 'of 1.50 within 12 hours:']): b += T(278, 88+i*25, t, 17, 400, a='start')
b += M(278, 176, 'parcel-service.', 15, 600, '#1d5fae') + M(278, 198, 'example.pay-now.test', 15, 600, '#1d5fae') + T(278, 238, 'Enter your card number', 17, 400, a='start') + T(278, 263, 'and the code.', 17, 400, a='start')
for x, y, t, tx, ty, a in [(222, 138, 'Hurry', 540, 0, ''), (222, 113, '', 0, 0, '')][:0]: pass
b += T(120, 96, 'You did not|expect it, or it|comes at the|right moment', 16, 600) + L(196, 96, 262, 92, w=2.5, c=HOT, arr=True) + T(660, 122, 'Hurry,|small amount', 18, 700, RED) + L(596, 124, 512, 134, w=2.5, c=HOT, arr=True)
b += T(660, 202, 'Owner:|pay-now.test', 18, 700, RED) + L(592, 200, 510, 192, w=2.5, c=HOT, arr=True) + T(120, 254, 'Asks for|secrets', 18, 700, RED) + L(172, 252, 262, 248, w=2.5, c=HOT, arr=True)
b += T(660, 300, 'Good language|proves nothing', 16, 600)
for i, s in enumerate(['Stop', 'Check', 'Report', 'Delete']): x = 40+i*184; b += B(x, 428, 164, 44, [HOT, SUN, MINT, '#8fc0f3'][i], 10) + T(x+82, 450, f'{i+1}. {s}', 19, 700)
save('cs12-phish', 12, 'The signs of a false message', 'A message about a parcel with its signs: hurry and a small amount, the owner of the address is pay-now.test, and it asks for card number and code. Four steps: stop, check, report, delete.', b, 486)

# 12 hour
b = T(400, 28, 'The first hour after an attack', 22, 700) + L(70, 118, 740, 118, w=8, c=SKY, arr=True)
for i, (m_, h, s, f, c) in enumerate([('First minutes', 'Stop the loss', 'Call the bank.|Take the device|off the network', HOT, INK), ('Next', 'Close the door', 'New password,|sign out devices,|second factor', SUN, INK), ('Then', 'Warn people', 'Friends,|supervisor,|family', MINT, INK), ('Within the hour', 'Keep the proof', 'Screenshots, time,|report to service|and police', NAVY, '#fff')]):
    x = 14+i*196; b += O(x+92, 118, 16, f, INK, 3) + T(x+92, 78, m_, 16, 600) + B(x, 152, 184, 176, f, 14) + T(x+92, 180, h, 19, 700, c) + T(x+92, 254, s, 16.5, 400, c)
b += T(400, 358, 'Do not be ashamed. An early report saves others.', 19, 700, TEAL)
save('cs12-hour', 12, 'The first hour after an attack', 'Four steps on a time line: stop the loss, close the door, warn people, and keep the proof.', b, 382)
