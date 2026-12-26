"""Process diagrams for PAT201 (steps, curves and circles). Organs are shown by photographs, see src/photos.txt. Loaded by figures.py."""
def flow(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK): return B(x, y, w, h, f, 10) + T(x+w/2, y+h/2, s, z, k, c)
def down(x, y1, y2): return L(x, y1, x, y2-5, w=3, arr=True)
def right(x1, x2, y): return L(x1, y, x2-5, y, w=3, arr=True)

# 1 adaptation
b = T(400, 26, 'How cells answer a new load', 21, 700)
def cells(cx, cy, pts, w, h, f='#f6b3ab', n=7): return ''.join(B(cx+a-w/2, cy+d-h/2, w, h, f, 6, '#a92f1d', 2) + O(cx+a, cy+d, n, '#7b2cbf') for a, d in pts)
sq = [(-34, -34), (34, -34), (-34, 34), (34, 34)]
for i, (n, s) in enumerate([('Normal', 'The start'), ('Atrophy', 'Cells are smaller'), ('Hypertrophy', 'Cells are larger'), ('Hyperplasia', 'More cells'), ('Metaplasia', 'Another kind of cell'), ('Dysplasia', 'Disordered: a warning')]):
    x, y = 140+(i % 3)*260, 130+(i//3)*212; b += B(x-122, y-82, 244, 200, '#fff8e8' if i == 5 else SOFT, 12)
    if i == 0: b += cells(x, y, sq, 62, 62)
    if i == 1: b += cells(x, y, [(-22, -22), (22, -22), (-22, 22), (22, 22)], 36, 36, n=6)
    if i == 2: b += cells(x, y, [(-39, -36), (39, -36), (-39, 36), (39, 36)], 76, 70, n=9)
    if i == 3: b += cells(x, y, [(a, d) for a in (-68, -23, 23, 68) for d in (-46, 0, 46)], 43, 43, n=6)
    if i == 4: b += cells(x, y, [(0, d) for d in (-48, -16, 16, 48)], 168, 28, '#bfe6d6', 6)
    if i == 5: b += ''.join(B(x+a-w/2, y+d-h/2, w, h, '#f6b3ab', 6, '#a92f1d', 2) + O(x+a, y+d, r, '#4a1580') for a, d, w, h, r in [(-58, -30, 60, 66, 17), (6, -40, 50, 44, 8), (62, -26, 48, 72, 19), (-52, 42, 72, 52, 9), (20, 28, 50, 72, 18), (68, 44, 38, 46, 12)])
    b += T(x, y+84, n, 17, 700) + T(x, y+105, s, 14.5)
save('pt01-adapt', 1, 'How cells answer a new load', 'Six pictures: normal cells, smaller cells in atrophy, larger cells in hypertrophy, more cells in hyperplasia, another kind of cell in metaplasia, and disordered cells in dysplasia.', b, 462)

# 2 sepsis
b = T(400, 26, 'From one infection to failing organs', 21, 700)
b += flow(40, 52, 210, 62, 'Infection|lung, uterus, wound, urine', SUN) + right(250, 295, 83) + flow(295, 52, 210, 62, 'Cytokines in the|whole blood') + right(505, 550, 83) + flow(550, 52, 210, 62, 'The answer harms|the own body', '#fbd5cf')
for i, (h, s) in enumerate([('Vessels open', 'Low pressure'), ('Vessels leak', 'Swelling, less|blood volume'), ('Small clots', 'No blood behind them,|then bleeding'), ('Cells use oxygen|badly', 'Lactate rises')]):
    x = 22+i*192; b += L(655, 114, 655, 136, x+90, 136, x+90, 153, w=3, arr=True) + B(x, 158, 180, 104, SOFT, 10) + T(x+90, 184, h, 16, 700) + T(x+90, 230, s, 14.5) + down(x+90, 262, 292)
b += flow(22, 294, 756, 40, 'Organs receive too little oxygen', HOT, 18, 700, '#2b0b00')
for i, (h, s) in enumerate([('Brain', 'confused'), ('Lungs', 'fast breathing'), ('Kidneys', 'little urine'), ('Heart', 'fast, then weak'), ('Skin', 'spotted, cold')]): b += down(91+i*154.5, 334, 356) + B(22+i*154.5, 358, 138, 60, '#fff', 10, NAVY) + T(91+i*154.5, 377, h, 16, 700) + T(91+i*154.5, 400, s, 14.5)
save('pt02-sepsis', 2, 'From one infection to failing organs', 'A chain: infection, cytokines in the whole blood, open and leaking vessels, small clots and high lactate, then too little oxygen for brain, lungs, kidneys, heart and skin.', b, 430)

# 3 HIV
b = T(400, 24, 'HIV without treatment', 21, 700) + B(80, 50, 640, 300, '#f7fbff', 0) + L(80, 50, 80, 350, 720, 350, w=3)
b += B(80, 50, 90, 300, '#fff1c9', 0) + B(560, 50, 160, 300, '#fde3de', 0) + T(125, 68, 'Acute', 16, 700) + T(365, 68, 'Quiet: feels healthy, years', 16, 700) + T(640, 68, 'Advanced', 16, 700)
b += L(80, 290, 720, 290, c='#888', w=2, dash='6 6') + T(300, 306, 'CD4 below 200: unusual infections begin', 14.5)
b += curve([(80, 100), (125, 200), (165, 160), (260, 178), (400, 218), (560, 288), (640, 328), (720, 344)], BLU1, 6) + curve([(80, 346), (100, 250), (125, 95), (150, 180), (190, 268), (330, 262), (480, 235), (590, 170), (720, 90)], HOT, 6)
b += T(268, 154, 'CD4 cells', 17, 700, BLU1) + T(280, 242, 'Virus in the blood', 17, 700, '#b53c12')
b += T(125, 372, 'Weeks', 15) + T(365, 372, 'About 8 to 10 years', 15) + T(640, 372, 'Months to years', 15) + T(400, 402, 'With treatment the virus falls until no test can find it, and the CD4 cells rise again.', 16, 600)
save('pt03-hiv', 3, 'HIV without treatment', 'Two curves over years. The virus is very high in the first weeks, low in the quiet years and high at the end. The CD4 cells fall slowly to below 200.', b, 420)

# 4 cancer steps
b = T(400, 26, 'Cancer needs several mistakes, and usually many years', 21, 700)
for i, (h, s, f) in enumerate([('Normal cell', 'Obeys the signals', '#fff'), ('First mutation', 'Divides a little more', SOFT), ('More mutations', 'Many cells, disordered:|can be found by screening', SUN), ('Cancer', 'Grows into its|neighbours', '#f6b3ab'), ('Metastasis', 'Travels in blood|or lymph', HOT)]):
    x = 12+i*157; b += B(x, 70, 146, 150, f, 12, NAVY) + T(x+73, 104, h, 16, 700, '#2b0b00' if i == 4 else INK) + T(x+73, 165, s.replace('Many cells, disordered:|can be found by screening', 'Disordered cells.|Screening can|find them'), 14.5, 400, '#2b0b00' if i == 4 else INK)
    if i < 4: b += L(x+147, 145, x+154, 145, w=3, arr=True)
b += L(12, 252, 482, 252, c='#1f7a4d', w=8) + T(247, 274, 'Prevention and early treatment can still stop it', 16, 700, '#1f6b45') + L(484, 252, 786, 252, c='#b53c12', w=8) + T(635, 274, 'Surgery, medicines, radiation', 16, 700, '#b53c12')
b += T(400, 312, 'Gas pedal stuck (oncogene) + broken brake (suppressor gene) + no mechanic (repair gene)', 16)
save('pt04-steps', 4, 'Cancer needs several mistakes', 'Five steps from a normal cell through the first mutation, disordered cells and cancer to metastasis. Screening finds the third step.', b, 336)

# 5 ECG and potassium
b = T(400, 26, 'Potassium changes the ECG', 21, 700)
def ecg(x, y, p, q, tw, th, wide, u=0):
    pts = [(x, y), (x+16, y), (x+26, y-p), (x+38, y), (x+52, y)]; s = 'M'+' L'.join(f'{a} {c}' for a, c in pts[:2])
    s += f' Q{x+27} {y-2*p} {x+38} {y} L{x+50} {y} L{x+54} {y+6} L{x+60+wide} {y-q} L{x+68+2*wide} {y+18} L{x+74+2*wide} {y}'
    e = x+88+2*wide; s += f' L{e} {y} Q{e+tw/2} {y-2*th} {e+tw} {y}'
    if u: s += f' Q{e+tw+12} {y-2*u} {e+tw+26} {y} L{e+tw+32} {y}'
    else: s += f' L{e+tw+14} {y}'
    return Q(s, 'none', '#b3261e', 4)
for i, (h, v, s, a) in enumerate([('Too low', 'below 3.0', 'Flat T, then a U wave', (9, 62, 34, 5, 0, 9)), ('Normal', '3.5 to 5.0', 'Small P, narrow beat, round T', (9, 70, 40, 18, 0)), ('Too high', 'about 6 to 7', 'High, pointed T', (6, 66, 26, 56, 0)), ('Very high', 'above about 7', 'No P, wide beat: arrest is near', (0, 58, 30, 44, 12))]):
    x, y = 14+(i % 2)*392, 48+(i//2)*188; b += B(x, y, 380, 176, '#fff7f5' if i > 1 else '#f7fbff', 10, NAVY) + T(x+14, y+24, h, 18, 700, a='start') + T(x+366, y+24, v+' mmol/L', 15, a='end') + ecg(x+24, y+118, *a) + ecg(x+192, y+118, *a) + T(x+190, y+160, s, 15.5, 600)
save('pt05-ecg', 5, 'Potassium changes the ECG', 'Four ECG drawings. Low potassium: flat T and U wave. Normal. High potassium: pointed T. Very high potassium: no P wave and a wide beat.', b, 424)

# 6 vicious circle
b = T(400, 26, 'The vicious circle of shock', 21, 700)
pos = [(400, 88, 'Too little blood flow', HOT), (640, 170, 'Cells receive too|little oxygen', SOFT), (640, 292, 'Lactic acid rises', SOFT), (400, 372, 'Vessels open and leak,|blood clots badly', SOFT), (160, 292, 'The heart becomes|weaker', SOFT), (160, 170, 'Pressure falls', SOFT)]
for x, y, s, f in pos: b += flow(x-112, y-32, 224, 64, s, f, 17, 700, '#2b0b00' if f == HOT else INK)
b += L(516, 94, 640, 112, 640, 133, w=4, arr=True) + L(640, 206, 640, 253, w=4, arr=True) + L(640, 328, 640, 372, 519, 372, w=4, arr=True) + L(284, 372, 160, 372, 160, 331, w=4, arr=True) + L(160, 256, 160, 209, w=4, arr=True) + L(160, 134, 160, 112, 281, 94, w=4, arr=True)
b += B(300, 176, 200, 110, '#e4f5ec', 12, '#1f7a4d') + T(400, 231, 'Break the circle early:|stop the loss, oxygen,|volume by type, warmth', 15.5, 700, '#14532d')
save('pt06-circle', 6, 'The vicious circle of shock', 'A circle: too little flow, too little oxygen, lactic acid, open and leaking vessels, a weaker heart, falling pressure, and again too little flow.', b, 422)

# 7 heart failure
b = T(400, 26, 'Where the blood waits', 21, 700)
for x, h, f, a, c in [(14, 'Left side is weak', '#fde3de', ['Left ventricle cannot empty', 'Pressure rises in the lung veins', 'Water goes into the lungs'], ['Breathless when flat', 'Wakes up at night', 'Crackles, pink foam']), (408, 'Right side is weak', '#e3effc', ['Right ventricle cannot empty', 'Pressure rises in the body veins', 'Water goes into the tissue'], ['Full neck veins', 'Swollen legs or sacrum', 'Large liver, ascites'])]:
    b += B(x, 48, 378, 356, f, 14) + T(x+189, 76, h, 19, 700)
    for i, s in enumerate(a): b += flow(x+34, 96+i*58, 310, 40, s, '#fff', 16) + down(x+189, 136+i*58, 153+i*58)
    b += B(x+34, 270, 310, 118, NAVY, 10) + ''.join(T(x+189, 298+i*31, s, 17, 600, '#fff') for i, s in enumerate(c))
b += T(400, 428, 'The most common cause of a weak right side is a weak left side.', 16.5, 700)
save('pt07-failure', 7, 'Where the blood waits', 'Two chains. Weak left side: pressure in the lung veins, water in the lungs, breathless when flat. Weak right side: pressure in the body veins, swollen legs, full neck veins and large liver.', b, 446)

# 9 anaemia
b = T(400, 26, 'Three questions when haemoglobin is low', 21, 700)
for i, (h, s, r, f) in enumerate([('Too little is made', 'Iron, B12 or folate missing|Kidney without EPO|Ill bone marrow', 'Few young red cells', SOFT), ('Blood is lost', 'Periods, birth|Ulcer, bowel cancer|Hookworm', 'Many young red cells|after some days', '#fde3de'), ('Cells are destroyed', 'Malaria|Sickle cell disease|Wrong blood', 'Many young red cells,|yellow eyes, dark urine', '#fff1c9')]):
    x = 14+i*262; b += B(x, 50, 248, 300, f, 14) + O(x+30, 80, 17, NAVY) + T(x+30, 80, str(i+1), 18, 700, '#fff') + T(x+140, 80, h, 17, 700) + T(x+124, 162, s, 16.5, lh=1.7) + L(x+20, 238, x+228, 238, c=NAVY, w=2) + T(x+124, 258, 'Blood test', 14.5) + T(x+124, 302, r, 16.5, 700)
save('pt09-anaemia', 9, 'Three questions when haemoglobin is low', 'Three boxes: too little is made, with few young red cells; blood is lost; and cells are destroyed, with many young red cells and yellow eyes.', b, 366)

# 11 hepatitis B by age
b = T(400, 26, 'Hepatitis B: the younger the child, the greater the danger', 21, 700) + L(90, 330, 740, 330, w=3)
for i, (h, v) in enumerate([('Infected at birth', 95), ('Young child', 40), ('Healthy adult', 5)]):
    x = 150+i*205; hh = v*2.6; b += B(x, 330-hh, 130, hh, HOT if i == 0 else SKY, 4) + T(x+65, 330-hh-18, ['about 95%', 'about 30–50%', 'below 5%'][i], 18, 700) + T(x+65, 352, h, 16.5, 600)
b += T(400, 384, 'Share of infected people who keep the virus for life. The first vaccine belongs in the first 24 hours after birth.', 15)
save('pt11-hepatitis', 11, 'Hepatitis B and age', 'Three columns. About 95 percent of newborns, 30 to 50 percent of young children and less than 5 percent of healthy adults keep the virus for life.', b, 402)

# 11 portal hypertension
b = T(400, 26, 'One scarred liver, many signs', 21, 700) + flow(285, 48, 230, 58, 'Cirrhosis:|scars block the liver', HOT, 17, 700, '#2b0b00')
b += L(285, 77, 200, 77, 200, 121, w=3, arr=True) + L(515, 77, 600, 77, 600, 121, w=3, arr=True)
b += flow(40, 126, 320, 44, 'Blood cannot pass: high portal pressure', SOFT, 16, 700) + flow(440, 126, 320, 44, 'Liver cells do less work', SUN, 16, 700)
for i, (h, s) in enumerate([('Varices', 'burst and bleed'), ('Large spleen', 'few platelets'), ('Ascites', 'large, tense belly')]): b += flow(40, 190+i*66, 320, 54, f'{h}: {s}', '#fff', 16, 600).replace('stroke="none"', f'stroke="{NAVY}"')
for i, (h, s) in enumerate([('No clotting factors', 'bruises'), ('Little albumin', 'swelling, ascites'), ('Ammonia stays', 'confusion, flapping'), ('Bilirubin stays', 'yellow eyes, itching')]): b += flow(440, 184+i*52, 320, 44, f'{h}: {s}', '#fff', 16, 600).replace('stroke="none"', f'stroke="{NAVY}"')
save('pt11-portal', 11, 'One scarred liver, many signs', 'Cirrhosis leads to high pressure in the portal vein with varices, large spleen and ascites, and to less liver work with bruises, swelling, confusion and yellow eyes.', b, 404)

def cap(x, y, w, f='#fbd5cf', dash=''):  # a small vessel seen from the side
    return B(x, y, w, 40, f, 0) + L(x, y, x+w, y, c='#a92f1d', w=5, dash=dash) + L(x, y+40, x+w, y+40, c='#a92f1d', w=5, dash=dash)
# 3 four types
b = T(400, 26, 'Four kinds of defence that is too strong', 21, 700)
for i, (h, n, s, w) in enumerate([('A', 'Allergy (I)', 'IgE on a mast cell:|histamine comes out', 'Minutes'), ('C', 'Cell attack (II)', 'Antibodies stick to|a cell and destroy it', 'Minutes to hours'), ('I', 'Immune (III)', 'Clumps settle in the|wall of a vessel', '1 to 3 weeks'), ('D', 'Delayed (IV)', 'T cells and macrophages,|no antibodies', '1 to 3 days')]):
    x = 12+i*196; c = x+94; b += B(x, 48, 188, 340, SOFT, 12) + O(x+24, 74, 16, NAVY) + T(x+24, 74, h, 17, 700, '#fff') + T(x+112, 74, n.replace(' (', '|('), 15.5, 700)
    if i == 0: b += O(c, 172, 46, '#d9c2f0', '#7b2cbf', 3) + O(c, 172, 16, '#7b2cbf') + ''.join(O(c+30*math.cos(k*.9), 172+30*math.sin(k*.9), 5, HOT) for k in range(7)) + ''.join(L(c+46*math.cos(k), 172+46*math.sin(k), c+60*math.cos(k), 172+60*math.sin(k), c=NAVY, w=4) for k in (0, .8, 1.6, 2.4, 3.2, 4, 4.8, 5.6)) + ''.join(O(c-60+k*20, 246, 5, HOT) for k in range(7))
    if i == 1: b += O(c, 176, 44, '#e2574c', '#a92f1d', 3) + ''.join(L(c+44*math.cos(k), 176+44*math.sin(k), c+58*math.cos(k), 176+58*math.sin(k), c+68*math.cos(k-.12), 176+68*math.sin(k-.12), w=4) + L(c+58*math.cos(k), 176+58*math.sin(k), c+68*math.cos(k+.12), 176+68*math.sin(k+.12), w=4) for k in (0, 1.05, 2.1, 3.15, 4.2, 5.25))
    if i == 2: b += cap(x+14, 158, 160) + ''.join(O(x+34+k*24, 192-(k % 2)*4, 9, NAVY) + O(x+43+k*24, 188-(k % 2)*4, 6, SUN, NAVY, 1) for k in range(6))
    if i == 3: b += ''.join(O(c+a, 172+d, 24, '#bcd8f7', SKY, 3) + O(c+a, 172+d, 14, '#1b57a6') for a, d in [(-44, -28), (18, -36), (48, 18)]) + O(c-18, 206, 32, '#f3d9a4', '#a07010', 3) + O(c-24, 208, 12, '#a07010')
    b += T(c, 292, s, 14.5) + B(x+14, 334, 160, 38, '#fff', 8) + T(c, 353, w, 16, 700)
save('pt03-types', 3, 'Four kinds of defence that is too strong', 'Four drawings. Allergy: a mast cell with IgE releases histamine within minutes. Cell attack: antibodies on a cell. Immune complexes: clumps in the wall of a vessel. Delayed: T cells and a macrophage after one to three days.', b, 400)

# 5 oedema
b = T(400, 26, 'Four ways for water to leave the vessel', 21, 700)
for i, (h, s) in enumerate([('1. Too much pressure', 'Weak heart, clot in a vein'), ('2. Too little albumin', 'Kidney, liver, hunger'), ('3. Leaking wall', 'Allergy, burn, sepsis'), ('4. Blocked lymph', 'Surgery, filariasis')]):
    x, y = 12+(i % 2)*392, 48+(i//2)*186; b += B(x, y, 384, 176, '#eaf6fb', 12) + T(x+16, y+22, h, 17, 700, a='start') + T(x+192, y+158, s, 16)
    b += cap(x+20, y+50, 344, dash='26 16' if i == 2 else '')
    n = 3 if i == 1 else 9; b += ''.join(O(x+48+k*(110 if i == 1 else 36), y+70, 8, SUN, '#8a6500', 2) for k in range(n))
    for k in range(5 if i in (0, 2) else 3): b += L(x+60+k*66, y+94, x+60+k*66, y+(134 if i in (0, 2) else 124), c=SKY, w=6 if i == 0 else 4, arr=True)
    if i == 3: b += B(x+290, y+104, 76, 26, '#cfe8c9', 6, '#2f7d32', 2) + L(x+312, y+106, x+344, y+128, c='#b3261e', w=6) + L(x+344, y+106, x+312, y+128, c='#b3261e', w=6) + T(x+268, y+117, 'lymph', 14.5, 600, a='end')
b += O(300, 432, 8, SUN, '#8a6500', 2) + T(316, 432, 'albumin', 15, a='start') + L(430, 432, 456, 432, c=SKY, w=5, arr=True) + T(472, 432, 'water', 15, a='start')
save('pt05-oedema', 5, 'Four ways for water to leave the vessel', 'Four vessels: high pressure pushes water out, little albumin holds no water, a wall with gaps leaks, and a blocked lymph vessel takes no water away.', b, 448)

# 6 types
b = T(400, 26, 'Shock: which part fails?', 21, 700)
for i, (h, s, v, k, f) in enumerate([('Volume', 'Bleeding, diarrhoea', 'flat', 'cold', '#fde3de'), ('Pump', 'Heart attack', 'full', 'cold, wet', '#fff1c9'), ('Pipes', 'Sepsis, anaphylaxis', 'flat', 'first warm', '#e4f5ec'), ('Block', 'Air in the chest,|clot in the lung', 'full', 'cold', '#ece2fa')]):
    x = 12+i*196; c = x+94; b += B(x, 48, 188, 346, f, 12) + T(c, 74, h, 20, 700)
    hy = 146; b += P(f'M{c} {hy+34}C{c-60} {hy-4} {c-34} {hy-46} {c} {hy-20}C{c+34} {hy-46} {c+60} {hy-4} {c} {hy+34}Z', '#c98b84' if i == 1 else '#c0392b')
    if i == 1: b += L(c-14, hy-14, c+4, hy-2, c-8, hy+8, c+6, hy+20, c='#fff', w=5)
    wd = 44 if i == 2 else 20; b += B(x+20, 226-wd/2, 148, wd, '#fff', 6, '#a92f1d', 4)
    b += B(x+24, 226-wd/2+(wd-(6 if i in (0, 2) else 14))-3, 60 if i == 3 else 140, 6 if i in (0, 2) else 14, '#c0392b', 3)
    if i == 3: b += B(x+88, 210, 16, 32, NAVY, 4)
    b += T(c, 276, s, 15, 600) + T(c, 322, 'Neck veins: '+v, 15.5, 700 if v == 'full' else 400) + T(c, 350, 'Skin: '+k, 15.5)
b += T(400, 416, 'Full neck veins? Think of pump or block, and be careful with fluid.', 17, 700)
save('pt06-types', 6, 'Shock: which part fails?', 'Four boxes. Volume: little blood in the vessel, flat neck veins. Pump: ill heart, full neck veins. Pipes: wide vessel, flat neck veins, warm skin. Block: a stop in the vessel, full neck veins.', b, 434)

# 10 AKI
b = T(400, 26, 'Before, in or after the kidney', 21, 700)
for i, (h, s, q, f) in enumerate([('Before', 'Too little blood arrives:|dehydration, bleeding,|sepsis, weak heart', 'Give volume by order', '#fde3de'), ('In', 'Tissue is injured:|gentamicin, ibuprofen,|malaria, long shock', 'Stop the poison', '#fff1c9'), ('After', 'Urine cannot leave:|prostate, stone, cancer,|blocked catheter', 'Open the way', '#e3effc')]):
    x = 14+i*262; b += B(x, 48, 248, 318, f, 14) + O(x+30, 78, 17, NAVY) + T(x+30, 78, str(i+1), 18, 700, '#fff') + T(x+130, 78, h+' the kidney', 18, 700) + T(x+124, 170, s, 17, lh=1.6) + B(x+18, 262, 212, 80, '#fff', 10) + T(x+124, 284, 'First step', 14.5) + T(x+124, 314, q, 17, 700)
    if i < 2: b += L(x+250, 206, x+260, 206, w=4, arr=True)
b += B(14, 380, 772, 44, NAVY, 10) + T(400, 402, 'No urine at all? First feel the bladder and look at the catheter.', 18, 700, '#fff')
save('pt10-aki', 10, 'Before, in or after the kidney', 'Three boxes in a row with causes and first steps: before the kidney too little blood, in the kidney injured tissue, after the kidney blocked urine.', b, 438)

# 12 emergencies
b = T(400, 26, 'Three emergencies of sugar', 21, 700)
for i, (h, g, w, sk, br, d, f) in enumerate([('Low sugar', 'below 3.9', 'Minutes', 'Wet and cold', 'Normal breathing', 'Sugar now', '#fff1c9'), ('Ketoacidosis', 'usually above 11', 'Hours to 2 days', 'Dry', 'Deep, fast, fruity', 'Fluid, then insulin|by protocol', '#fde3de'), ('Very high sugar', 'above 33', 'Days to weeks', 'Very dry', 'Normal breathing', 'Fluid, slowly|by protocol', '#e3effc')]):
    x = 14+i*262; b += B(x, 48, 248, 330, f, 14) + T(x+124, 76, h, 19, 700) + T(x+124, 104, g+' mmol/L', 17, 600)
    for k, s in enumerate([w, sk, br]): b += B(x+18, 128+k*50, 212, 40, '#fff', 8) + T(x+124, 148+k*50, s, 17, 700 if (i, k) in ((0, 0), (0, 1), (1, 2), (2, 1)) else 400)
    b += B(x+18, 288, 212, 72, NAVY, 10) + T(x+124, 324, d, 17, 700, '#fff')
b += T(400, 400, 'No meter, and you do not know? Treat as low.', 18, 700)
save('pt12-emergencies', 12, 'Three emergencies of sugar', 'Three columns compare low sugar, ketoacidosis and very high sugar by value, speed, skin, breathing and first treatment.', b, 418)

# 13 stroke
b = T(400, 26, 'Two kinds of stroke', 21, 700)
for i, (h, s, f) in enumerate([('Closed artery', 'A clot stops the blood.|The edge can still be saved', '#e3effc'), ('Burst artery', 'Blood runs into the brain|and presses on it', '#fde3de')]):
    x = 14+i*394; b += B(x, 48, 378, 262, f, 14) + T(x+189, 76, h, 19, 700)
    b += B(x+24, 150, 330, 34, '#fff', 0) + L(x+24, 150, x+354, 150, c='#a92f1d', w=6) + L(x+24, 184, x+354, 184, c='#a92f1d', w=6)
    if i == 0: b += B(x+27, 154, 130, 26, '#d9534f', 0) + B(x+157, 153, 46, 28, '#5b1a14', 10) + L(x+215, 167, x+345, 167, c='#999', w=3, dash='6 8') + T(x+278, 124, 'no blood here', 15, 600) + T(x+90, 124, 'blood arrives', 15, 600)
    else: b += B(x+27, 154, 324, 26, '#d9534f', 0) + B(x+170, 178, 44, 12, f, 0) + P(f'M{x+172} 180C{x+100} 200 {x+110} 252 {x+192} 250C{x+276} 252 {x+286} 200 {x+212} 180Z', '#b3261e') + T(x+192, 222, 'blood', 16, 700, '#fff') + T(x+189, 124, 'often high pressure', 15, 600)
    b += T(x+189, 282, s, 16)
b += B(14, 322, 772, 46, SUN, 10) + T(400, 345, 'From outside they look the same. Only a scan can tell.', 18, 700)
save('pt13-stroke', 13, 'Two kinds of stroke', 'Left: a clot closes an artery, and no blood passes. Right: an artery bursts, and blood presses on the brain. Only a scan can tell them apart.', b, 384)
