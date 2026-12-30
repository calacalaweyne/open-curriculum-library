"""Own diagrams for NUR201 Health Assessment. Loaded by figures.py."""
NHG, NHR, NHB, NHY = '#dff3e6', '#fde3de', '#e3effc', '#fff4cc'
NHSK = '#f1d3bb'
def _nt(cx, top, k=1.0, f=NHSK):
    """Outline of a trunk seen from the front or the back."""
    p = lambda x, y: f'{cx+x*k:.1f} {top+y*k:.1f}'
    d = (f'M{p(-30,0)} L{p(-30,30)} Q{p(-40,42)} {p(-128,55)} Q{p(-152,66)} {p(-150,104)} L{p(-132,200)} Q{p(-116,262)} {p(-120,292)} '
         f'Q{p(-142,344)} {p(-136,384)} L{p(136,384)} Q{p(142,344)} {p(120,292)} Q{p(116,262)} {p(132,200)} L{p(150,104)} Q{p(152,66)} {p(128,55)} Q{p(40,42)} {p(30,30)} L{p(30,0)} Z')
    return f'<path d="{d}" fill="{f}" stroke="{INK}" stroke-width="2"/>'
def _np(cx, top, k, x, y): return cx+x*k, top+y*k
def _dot(x, y, n, f=HOT, r=13, z=14): return O(x, y, r, f, '#fff', 2) + T(x, y, str(n), z, 700, '#fff')
def _card(x, y, w, h, head, body, f=NHB, hf=NAVY, z=15):
    return B(x, y, w, h, f, 12) + B(x, y, w, 40, hf, 12) + B(x, y+28, w, 12, hf, 0) + T(x+w/2, y+20, head, 17, 700, '#fff') + T(x+w/2, y+40+(h-40)/2, body, z)

# ---------- 1 ----------
b = T(400, 28, 'Four techniques of examination', 22, 700)
for i, (h, s, ic) in enumerate([('Inspection', 'Look closely|in good light.|Compare left|and right', 'eye'), ('Palpation', 'Feel: fingertips|for detail, back|of hand for|warmth', 'hand'), ('Percussion', 'Tap a finger|on a finger.|Air, fluid|or solid?', 'tap'), ('Auscultation', 'Listen with the|stethoscope:|diaphragm high,|bell low', 'steth')]):
    x = 14+i*196; b += B(x, 50, 184, 250, NHB, 14) + T(x+92, 72, h, 19, 700)
    cx, cy = x+92, 128
    if ic == 'eye': b += f'<path d="M{cx-48} {cy}Q{cx} {cy-38} {cx+48} {cy}Q{cx} {cy+38} {cx-48} {cy}Z" fill="#fff" stroke="{INK}" stroke-width="3"/>' + O(cx, cy, 16, SKY) + O(cx, cy, 7, INK)
    if ic == 'hand': b += B(cx-34, cy-14, 68, 40, NHSK, 14, INK, 2) + ''.join(B(cx-32+j*17, cy-44, 14, 36, NHSK, 7, INK, 2) for j in range(4)) + B(cx+30, cy-4, 28, 14, NHSK, 7, INK, 2)
    if ic == 'tap': b += B(cx-50, cy+20, 100, 14, NHSK, 7, INK, 2) + L(cx+8, cy-24, cx+2, cy+14, c=INK, w=3, arr=True) + B(cx-2, cy-36, 30, 14, NHSK, 7, INK, 2)
    if ic == 'steth': b += L(cx-24, cy-40, cx-24, cy-6, cx, cy+18, cx+24, cy-6, cx+24, cy-40, c=INK, w=4) + L(cx, cy+18, cx, cy+34, c=INK, w=4) + O(cx, cy+40, 13, '#9aa7b8', INK, 3)
    b += T(x+92, 240, s, 15.5)
b += B(14, 314, 772, 66, NHY, 12) + T(400, 334, 'Usual order: look, feel, tap, listen.', 17, 700) + T(400, 362, 'Abdomen: look, LISTEN, tap, feel. Touching first changes the bowel sounds.', 16.5, 700, '#a3261a')
save('nh01-techniques', 1, 'Inspection, palpation, percussion and auscultation', 'Four cards: inspection means looking closely; palpation means feeling with the hand; percussion means tapping a finger on a finger to hear air, fluid or solid; auscultation means listening with the stethoscope. The usual order is look, feel, tap, listen; for the abdomen it is look, listen, tap, feel.', b, 394)

# ---------- 2 ----------
b = T(400, 28, 'The health history in nine parts', 22, 700)
parts = [('Identifying data', 'Who, and who|gives the history'), ('Main problem', 'In the patient’s|own words'), ('Present illness', 'Eight questions|for the symptom'), ('Past health', 'Illness, operations,|births'), ('Medicines, allergies', 'Also herbs, market.|What happened?'), ('Immunisations', 'Check the card'), ('Family history', 'Genogram'), ('Personal and social', 'Home, work, food,|tobacco, money'), ('Review of systems', 'Head to toe,|short questions')]
for i, (h, s) in enumerate(parts):
    r, c = divmod(i, 3); c = c if r != 1 else 2-c; x, y = 30+c*262, 52+r*124
    b += B(x, y, 218, 100, NHY if i in (1, 2) else NHB, 12) + _dot(x+22, y+22, i+1, NAVY) + T(x+124, y+28, h, 16, 700) + T(x+109, y+68, s, 14.5)
    if i < 8:
        if (r != 1 and c < 2) or (r == 1 and c > 0):
            x1, x2 = (x+222, x+258) if r != 1 else (x-4, x-40); b += L(x1, y+50, x2, y+50, w=3, arr=True)
        else: b += L(x+109, y+104, x+109, y+120, w=3, arr=True)
b += T(400, 432, 'Open questions first. Closed questions at the end, to fill gaps.', 16.5, 700)
save('nh01-history', 1, 'The order of the health history', 'Nine numbered boxes in a winding path: identifying data, main problem, present illness, past health, medicines and allergies, immunisations, family history, personal and social history, review of systems. Main problem and present illness are marked.', b, 450)

# ---------- 3 vital sign ranges ----------
b = T(400, 26, 'Vital signs of a resting adult', 22, 700)
rows = [('Temperature °C', 34, 41, [(34, 35, NHR), (35, 36, NHY), (36, 37.5, NHG), (37.5, 38, NHY), (38, 41, NHR)], [35, 36, 37.5, 38]),
        ('Pulse a minute', 30, 160, [(30, 50, NHR), (50, 60, NHY), (60, 100, NHG), (100, 120, NHY), (120, 160, NHR)], [50, 60, 100, 120]),
        ('Breathing a minute', 4, 40, [(4, 10, NHR), (10, 12, NHY), (12, 20, NHG), (20, 25, NHY), (25, 40, NHR)], [10, 12, 20, 25]),
        ('Systolic pressure', 60, 220, [(60, 90, NHR), (90, 100, NHY), (100, 140, NHG), (140, 180, NHY), (180, 220, NHR)], [90, 100, 140, 180]),
        ('SpO2 % in air', 80, 100, [(80, 92, NHR), (92, 95, NHY), (95, 100, NHG)], [92, 95])]
for i, (h, a, z, seg, tk) in enumerate(rows):
    y = 58+i*68; X = lambda v: 230+(v-a)/(z-a)*540
    b += T(214, y+18, h, 16, 700, a='end')
    for s, e, f in seg: b += B(X(s), y, X(e)-X(s), 34, f, 0)
    b += B(230, y, 540, 34, 'none', 0, INK, 1.5) + ''.join(L(X(v), y, X(v), y+40, w=1.5) + T(X(v), y+52, str(v), 13.5) for v in tk)
b += B(230, 404, 22, 18, NHG, 3) + T(258, 413, 'usual', 14, a='start') + B(330, 404, 22, 18, NHY, 3) + T(358, 413, 'watch, measure again', 14, a='start') + B(530, 404, 22, 18, NHR, 3) + T(558, 413, 'report at once', 14, a='start')
b += T(400, 444, 'Limits differ between hospitals. A change from the last value matters more than one number.', 15)
save('nh02-vitals', 2, 'Usual ranges of the vital signs', 'Five coloured bars for temperature, pulse, breathing, systolic pressure and oxygen saturation. Green marks the usual range in a resting adult, yellow means watch and measure again, red means report at once. For example the pulse is green from 60 to 100 and red above 120 or below 50.', b, 460)

# ---------- 4 blood pressure ----------
b = T(400, 28, 'Measuring blood pressure correctly', 22, 700)
steps = [('Rest 5 minutes', 'Sitting, back supported,|feet flat, legs uncrossed'), ('Heart level', 'Bare arm, supported|on a table'), ('Right cuff', 'Bag goes round|80% of the arm'), ('Cuff position', '2 to 3 cm above|the bend of the elbow'), ('Feel first', 'Inflate until the|radial pulse goes,|then 20 to 30 more'), ('Deflate slowly', '2 to 3 mmHg|each second'), ('Systolic', 'The first clear|tapping sound'), ('Diastolic', 'Where the sounds|disappear')]
for i, (h, s) in enumerate(steps):
    r, c = divmod(i, 4); x, y = 14+c*196, 52+r*162
    b += B(x, y, 184, 146, NHY if i in (2, 6, 7) else NHB, 12) + _dot(x+24, y+24, i+1, NAVY) + T(x+104, y+26, h, 16.5, 700) + T(x+92, y+92, s, 14.5)
b += T(400, 392, 'Measure twice, 1 to 2 minutes apart, and record the average. Nobody talks.', 16.5, 700)
save('nh02-bp', 2, 'Eight steps for a correct blood pressure', 'Eight numbered boxes: rest five minutes; arm at heart level; the right cuff; cuff 2 to 3 cm above the elbow; feel the pulse first; deflate 2 to 3 millimetres each second; systolic is the first sound; diastolic is where the sounds disappear.', b, 410)

# ---------- 5 pain scale ----------
b = T(400, 28, 'Numeric pain scale', 22, 700)
cols = ['#dff3e6', '#e9f5d0', '#f4f2c0', '#fbe9b2', '#fddca0', '#fdc98f', '#fbb47f', '#f79c70', '#f2826a', '#e86a62', '#d9534f']
for v in range(11): b += B(40+v*66, 60, 60, 60, cols[v], 8) + T(70+v*66, 90, str(v), 22, 700)
for s, e, t in [(0, 0, 'None'), (1, 3, 'Mild'), (4, 6, 'Moderate'), (7, 10, 'Severe')]:
    x1, x2 = 40+s*66, 100+e*66; b += L(x1+4, 136, x2-4, 136, w=3) + T((x1+x2)/2, 158, t, 17, 700)
b += B(40, 190, 720, 60, NHY, 12) + T(400, 210, '"0 is no pain, 10 is the worst pain you can imagine. What number is it now?"', 16) + T(400, 236, 'Ask again 30 to 60 minutes after a medicine, and write both numbers.', 16, 700)
save('nh02-pain', 2, 'The numeric pain scale from 0 to 10', 'A row of eleven boxes numbered 0 to 10, from green to red. 0 is no pain, 1 to 3 mild, 4 to 6 moderate, 7 to 10 severe. Pain is measured again 30 to 60 minutes after a medicine.', b, 266)

# ---------- 6 core ward check ----------
b = T(400, 28, 'The core ward check: about five minutes', 22, 700)
st = [('0', 'First look', 'Awake? Breathing?|Colour? Bleeding?', NHY), ('1', 'Breathing', 'Rate, effort, SpO2,|listen both sides', NHB), ('2', 'Circulation', 'Pulse, pressure, skin,|refill, bleeding, urine', NHB), ('3', 'Abdomen', 'Pain, vomit, stool, gas,|look, feel gently', NHB), ('4', 'Consciousness', 'ACVPU, pupils,|glucose if not alert', NHB), ('5', 'Act', 'Compare, record,|SBAR, call', NHR)]
for i, (n, h, s, f) in enumerate(st):
    r, c = divmod(i, 3); x, y = 20+c*262, 54+r*168
    b += B(x, y, 236, 146, f, 14) + _dot(x+26, y+26, n, NAVY, 16, 16) + T(x+130, y+28, h, 19, 700) + T(x+118, y+94, s, 15.5)
    if c < 2: b += L(x+240, y+73, x+258, y+73, w=3, arr=True)
b += L(758, 200, 778, 200, 778, 212, 140, 212, 140, 218, w=3, arr=True)
b += B(20, 392, 760, 44, NAVY, 10) + T(400, 414, 'A rising pulse with a falling pressure is an early warning, even when both are still "normal".', 15.5, 700, '#fff')
save('nh02-core', 2, 'The core ward check', 'Six steps: first look, breathing, circulation, abdomen, consciousness, and act by comparing, recording and reporting with SBAR. A rising pulse with a falling pressure is an early warning.', b, 450)

# ---------- 7 colour in dark skin ----------
b = T(400, 26, 'Where to look for colour changes, also in dark skin', 21, 700)
places = ['Inside of the|lower eyelid', 'White of|the eye', 'Lips, tongue,|inside of mouth', 'Palms|and soles', 'Nail beds']
chg = [('Pallor', [1, 0, 1, 1, 1], '#f4f1ea'), ('Jaundice', [0, 1, 1, 1, 0], '#f6dd6a'), ('Central cyanosis', [0, 0, 1, 0, 0], '#8aa3c7'), ('Peripheral cyanosis', [0, 0, 0, 0, 1], '#b9c7dd')]
for j, p in enumerate(places): b += B(212+j*116, 46, 108, 64, NHB, 8) + T(266+j*116, 78, p, 14.5, 700)
for i, (h, m, f) in enumerate(chg):
    y = 124+i*66; b += B(14, y, 190, 56, f, 8) + T(109, y+28, h, 16, 700)
    for j, v in enumerate(m): b += B(212+j*116, y, 108, 56, '#fff', 8, '#c9d4e2', 1.5) + (O(266+j*116, y+28, 14, '#14703c') + T(266+j*116, y+28, '✓', 15, 700, '#fff') if v else '')
b += B(14, 394, 772, 44, NHY, 10) + T(400, 416, 'Redness hides in dark skin: feel for warmth, swelling and pain. Ask: is this the usual colour?', 15.5, 700)
save('nh03-colour', 3, 'Places to look for pallor, jaundice and cyanosis', 'A grid. Pallor shows in the lower eyelid, the mouth, the palms and the nail beds. Jaundice shows in the white of the eye, the palate, the palms and soles. Central cyanosis shows in the lips and tongue; peripheral cyanosis in the nail beds. Redness in dark skin is found by feeling for warmth and swelling.', b, 452)

# ---------- 8 lesions ----------
b = T(400, 26, 'Primary skin lesions, seen from the side', 21, 700)
def _sk(x, y): return B(x, y+40, 170, 60, '#f3d1b6', 0) + L(x, y+40, x+170, y+40, w=2.5, c='#8a5a3c')
les = ['Macule|flat, colour only', 'Papule|raised, solid, small', 'Nodule|solid, deeper, larger', 'Plaque|raised, flat top, wide', 'Vesicle|small, clear fluid', 'Bulla|large blister', 'Pustule|small, pus', 'Wheal|swelling, comes and goes']
for i, s in enumerate(les):
    r, c = divmod(i, 4); x, y = 22+c*192, 50+r*184; b += B(x-6, y-6, 182, 170, '#f7f9fc', 10) + _sk(x, y); cx = x+85; g = y+40
    if i == 0: b += B(cx-30, g-2, 60, 6, '#7a4a2c', 2)
    if i == 1: b += P(f'M{cx-18} {g}Q{cx} {g-30} {cx+18} {g}Z', '#c97b57')
    if i == 2: b += P(f'M{cx-28} {g}Q{cx} {g-28} {cx+28} {g}Z', '#c97b57') + O(cx, g+18, 22, '#c97b57')
    if i == 3: b += B(cx-50, g-14, 100, 16, '#c97b57', 4)
    if i == 4: b += P(f'M{cx-16} {g}Q{cx} {g-30} {cx+16} {g}Z', '#d9eef8') + f'<path d="M{cx-16} {g}Q{cx} {g-30} {cx+16} {g}" fill="none" stroke="#8a5a3c" stroke-width="2"/>'
    if i == 5: b += P(f'M{cx-40} {g}Q{cx} {g-50} {cx+40} {g}Z', '#d9eef8') + f'<path d="M{cx-40} {g}Q{cx} {g-50} {cx+40} {g}" fill="none" stroke="#8a5a3c" stroke-width="2"/>'
    if i == 6: b += P(f'M{cx-16} {g}Q{cx} {g-30} {cx+16} {g}Z', '#f2d36b') + f'<path d="M{cx-16} {g}Q{cx} {g-30} {cx+16} {g}" fill="none" stroke="#8a5a3c" stroke-width="2"/>'
    if i == 7: b += P(f'M{cx-55} {g}Q{cx-40} {g-16} {cx} {g-18}Q{cx+40} {g-16} {cx+55} {g}Z', '#f3b8a3')
    b += T(cx, y+130, s, 14.5)
b += T(400, 418, 'Measure in mm. The size and place say more than the name.', 16, 700)
save('nh03-lesions', 3, 'Eight primary skin lesions', 'Eight side views of the skin: macule is flat colour; papule a small solid bump; nodule a deeper, larger bump; plaque a wide, flat-topped raised area; vesicle a small blister of clear fluid; bulla a large blister; pustule a small blister of pus; wheal a soft swelling that comes and goes.', b, 434)

# ---------- 9 clubbing ----------
b = T(400, 26, 'Clubbing of the fingers', 22, 700)
def _fing(x, y, club):
    tip = f'Q{x+150} {y-30} {x+175} {y+10}Q{x+182} {y+38} {x+150} {y+44}' if club else f'Q{x+150} {y-8} {x+168} {y+16}Q{x+170} {y+40} {x+140} {y+42}'
    nail = f'M{x+96} {y-4}Q{x+140} {y-36} {x+172} {y+4}' if club else f'M{x+100} {y-2}L{x+150} {y-2}Q{x+164} {y+4} {x+166} {y+14}'
    return f'<path d="M{x} {y}L{x+100} {y}{tip}L{x} {y+44}Z" fill="{NHSK}" stroke="{INK}" stroke-width="2"/><path d="{nail}" fill="none" stroke="#7a5c48" stroke-width="7" stroke-linecap="round"/>'
b += T(200, 62, 'Normal', 18, 700) + _fing(80, 110, False) + T(200, 196, 'Angle at the nail is kept', 15)
b += T(600, 62, 'Clubbed', 18, 700, '#a3261a') + _fing(480, 110, True) + T(600, 196, 'Angle lost, round tip', 15)
b += T(400, 236, 'Window test: put the backs of the two index fingers together', 16.5, 700)
for x0, club, t in [(150, False, 'A diamond of light: normal'), (550, True, 'No window: clubbing')]:
    b += B(x0-40, 260, 80, 34, NHSK, 10, INK, 2) + B(x0-40, 306, 80, 34, NHSK, 10, INK, 2)
    b += (f'<path d="M{x0-40} 294L{x0-6} 294L{x0} 286M{x0+40} 294L{x0+6} 294L{x0} 286M{x0-40} 306L{x0-6} 306L{x0} 314M{x0+40} 306L{x0+6} 306L{x0} 314" fill="none" stroke="#7a5c48" stroke-width="5" stroke-linejoin="round"/>' + P(f'M{x0} 289L{x0+9} 300L{x0} 311L{x0-9} 300Z', '#ffffff') + f'<path d="M{x0} 289L{x0+9} 300L{x0} 311L{x0-9} 300Z" fill="none" stroke="{HOT}" stroke-width="2"/>' if not club else L(x0-40, 300, x0+40, 300, c='#7a5c48', w=6))
    b += T(x0, 362, t, 15.5, 700)
save('nh03-clubbing', 3, 'Clubbing and the window test', 'A normal finger keeps an angle where the nail meets the skin; a clubbed finger has lost the angle and has a round tip. In the window test, the backs of two index fingers placed together leave a small diamond of light when normal; there is no window in clubbing.', b, 382)

# ---------- 10 lymph nodes ----------
b = T(400, 26, 'Lymph nodes of the head and neck: one order', 21, 700)
b += f'<path d="M150 230Q120 120 210 70Q300 40 350 110Q372 140 368 170L385 200L366 208Q372 228 360 246Q330 262 300 262L292 300L298 360L190 360Q196 300 180 270Q160 252 150 230Z" fill="{NHSK}" stroke="{INK}" stroke-width="2"/>'
b += f'<path d="M232 150Q220 130 236 124Q252 126 250 150Q248 176 236 178Q226 170 232 150Z" fill="#e2b89c" stroke="{INK}" stroke-width="1.5"/>'
b += L(200, 380, 300, 362, 360, 372, w=6, c='#b9a089') + L(250, 262, 268, 356, w=2, dash='5 5', c='#8a5a3c')
pts = [(262, 150), (214, 160), (168, 196), (300, 250), (330, 262), (350, 256), (282, 300), (232, 300), (312, 350)]
nm = ['In front of the ear', 'Behind the ear', 'Base of the skull', 'Angle of the jaw', 'Under the jaw', 'Under the chin', 'Front of the neck muscle', 'Behind the neck muscle', 'Above the collarbone']
for i, ((x, y), s) in enumerate(zip(pts, nm)): b += _dot(x, y, i+1, HOT if i == 8 else NAVY, 12, 13) + _dot(470, 64+i*38, i+1, HOT if i == 8 else NAVY, 12, 13) + T(492, 64+i*38, s, 16, 700 if i == 8 else 400, a='start')
b += T(400, 420, 'Number 9: press deeply. A node here always needs a doctor.', 15, 700, '#a3261a')
save('nh04-nodes', 4, 'Nine groups of lymph nodes in the head and neck', 'Side view of a head and neck with nine numbered points: in front of the ear, behind the ear, base of the skull, angle of the jaw, under the jaw, under the chin, in front of the neck muscle, behind the neck muscle, and above the collarbone. A node above the collarbone always needs a doctor.', b, 440)

# ---------- 11 vision chart ----------
b = T(400, 26, 'Distance vision with a chart at 6 metres', 21, 700)
lines = [('6/60', 'E', 60), ('6/36', 'F P', 40), ('6/24', 'T O Z', 30), ('6/18', 'L P E D', 24), ('6/12', 'P E C F D', 19), ('6/9', 'E D F C Z P', 15.5), ('6/6', 'F E L O P Z D', 12.5)]
b += B(60, 48, 260, 370, '#fff', 6, INK, 2); y = 66
for lab, s, z in lines: y += z+16; b += T(190, y-z/2, s, z, 700) + T(330, y-z/2, lab, 14, 400, a='start')
b += L(400, 380, 720, 380, w=3, arr=True) + L(400, 380, 400, 380, w=3) + T(560, 362, '6 metres (20 feet)', 16, 700)
b += O(740, 318, 16, NHSK, INK, 2) + B(726, 336, 28, 44, SKY, 8)
b += B(420, 60, 360, 220, NHB, 12) + T(600, 92, 'Each eye alone, the other covered|with a card, glasses on', 15, 700) + T(600, 150, '6/6: normal', 16) + T(600, 180, '6/18: reads at 6 m what a', 15) + T(600, 202, 'normal eye reads at 18 m', 15) + T(600, 244, 'Worse than 6/12: use the pinhole,|then refer', 15, 700, '#a3261a')
save('nh04-chart', 4, 'Vision chart', 'A chart with seven lines of letters getting smaller, labelled 6/60 to 6/6, and a person standing 6 metres away. Each eye is tested alone. 6/6 is normal. Worse than 6/12 needs the pinhole test and referral.', b, 434)

# ---------- 12 chest landmarks ----------
b = T(400, 26, 'Landmarks of the chest', 22, 700)
k = .9; F, Bk = 210, 600; top = 52
b += _nt(F, top, k) + _nt(Bk, top, k) + T(F, top+372, 'Front', 18, 700) + T(Bk, top+372, 'Back', 18, 700)
for s in (-1, 1):
    x, _ = _np(F, top, k, s*72, 0); b += L(x, top+52, x, top+300, c=SKY, w=2, dash='6 5')
    for r in range(1, 7):
        y = top+(56+r*32)*k; b += f'<path d="M{F+s*14} {y}Q{F+s*60} {y+12} {F+s*118} {y+30}" fill="none" stroke="#b9a089" stroke-width="2"/>'
    for r in range(1, 10):
        y = top+(60+r*30)*k; b += f'<path d="M{Bk+s*16} {y}Q{Bk+s*70} {y-8} {Bk+s*120} {y+8}" fill="none" stroke="#e2c4ab" stroke-width="1.5"/>'
    b += f'<path d="M{Bk+s*30} {top+70}L{Bk+s*96} {top+66}L{Bk+s*70} {top+170}Z" fill="#e8c9ae" stroke="#8a5a3c" stroke-width="2"/>'
b += L(F, top+40, F, top+230, w=8, c='#d8bfa6') + O(F, top+(56+32*2)*k-12, 7, HOT) + T(F-14, top+92, 'Sternal angle: 2nd rib', 14, 700, a='end')
b += T(F+70, top+318, 'Midclavicular lines', 14, 700, SKY)
b += L(Bk, top+20, Bk, top+340, w=3, c='#b9a089', dash='3 5') + O(Bk, top+26, 7, HOT) + T(Bk+12, top+22, 'C7', 15, 700, a='start')
b += O(Bk+70*k*1.0+6, top+170, 7, HOT) + T(Bk+40, top+196, 'Tip of shoulder|blade: rib 7', 13.5, 700)
b += L(Bk-120, top+(60+10*30)*k-10, Bk+120, top+(60+10*30)*k-10, c=HOT, w=2.5, dash='6 4') + T(Bk, top+(60+10*30)*k+8, 'Lung base at rest: about T10', 13.5, 700, '#a3261a')
b += L(F-118, top+(56+6*32)*k+20, F+118, top+(56+6*32)*k+20, c=HOT, w=2.5, dash='6 4') + T(F, top+(56+6*32)*k+38, 'Lung base in front: about rib 6', 13.5, 700, '#a3261a')
save('nh05-landmarks', 5, 'Landmarks of the chest, front and back', 'Front and back of the trunk. In front: the sternal angle where the 2nd rib joins, the ribs, the midclavicular lines, and the lower edge of the lung near the 6th rib. At the back: the bump of C7, the tip of the shoulder blade at about the 7th rib, and the lung base at about the 10th vertebra.', b, 440)

# ---------- 13 ladder ----------
b = T(400, 26, 'Percuss and listen in a ladder: compare left and right', 20, 700)
b += _nt(260, 52, .95)
for s in (-1, 1): b += f'<path d="M{260+s*40} 120L{260+s*96} 114L{260+s*76} 210Z" fill="#e8c9ae" stroke="#8a5a3c" stroke-width="2" opacity=".7"/>'
pts = [(-30, 110), (30, 110), (-34, 170), (34, 170), (-60, 230), (60, 230), (-70, 280), (70, 280), (-78, 330), (78, 330), (-122, 250), (122, 250)]
for i, (dx, y) in enumerate(pts):
    x = 260+dx
    if i and i < 10: px, py = 260+pts[i-1][0], pts[i-1][1]; b += L(px, py, x, y, c=SKY, w=2, dash='4 4')
    b += _dot(x, y, i+1, NAVY if i < 10 else HOT, 13, 13)
b += B(470, 70, 316, 300, NHB, 12) + T(628, 100, 'At each level', 18, 700) + T(628, 170, '1. Left, then right|2. One full breath at each|3. Avoid the shoulder blades|and the spine|4. Arms folded across|the chest', 15.5) + T(628, 300, 'Sides: 11 and 12|Then the front', 15.5, 700, '#a3261a')
b += T(400, 446, 'Most of the lower lobes are heard only from the back.', 16, 700)
save('nh05-ladder', 5, 'The ladder pattern for percussion and auscultation', 'The back of the trunk with ten numbered points in pairs from the top to the base, left then right at each level, avoiding the shoulder blades and the spine, and two more points at the sides. The front is examined next.', b, 462)

# ---------- 14 heart areas ----------
b = T(400, 26, 'Five listening areas of the heart', 22, 700)
cx, top, k = 230, 52, .95; b += _nt(cx, top, k)
for r in range(1, 7):
    y = top+(56+r*32)*k
    for s in (-1, 1): b += f'<path d="M{cx+s*14} {y}Q{cx+s*60} {y+12} {cx+s*118} {y+30}" fill="none" stroke="#c9ad93" stroke-width="2"/>'
b += L(cx, top+40, cx, top+230, w=8, c='#d8bfa6')
b += f'<path d="M{cx-26} {top+110}Q{cx-60} {top+150} {cx-20} {top+200}Q{cx+30} {top+250} {cx+80} {top+220}Q{cx+70} {top+150} {cx+20} {top+108}Z" fill="#f2b6a6" opacity=".55"/>'
pts = [('A', -22, 118, 'Aortic', '2nd space, right of the breastbone'), ('P', 22, 118, 'Pulmonic', '2nd space, left of the breastbone'), ('E', 24, 148, 'Erb’s point', '3rd space, left of the breastbone'), ('T', 22, 196, 'Tricuspid', '4th or 5th space, left border'), ('M', 66, 214, 'Mitral (apex)', '5th space, midclavicular line')]
for i, (l, dx, y, h, s) in enumerate(pts):
    b += O(cx+dx, top+y, 13, HOT if l == 'M' else NAVY, '#fff', 2) + T(cx+dx, top+y, l, 13, 700, '#fff')
    b += O(468, 84+i*66, 15, HOT if l == 'M' else NAVY) + T(468, 84+i*66, l, 14, 700, '#fff') + T(494, 76+i*66, h, 17, 700, a='start') + T(494, 98+i*66, s, 14.5, a='start')
b += T(400, 428, 'The areas show where each sound is heard best, not where the valve lies.', 15.5, 700)
save('nh06-areas', 6, 'The five listening areas of the heart', 'A chest with the heart shaded and five points: aortic at the 2nd space right of the breastbone, pulmonic at the 2nd space left, Erb point at the 3rd space left, tricuspid at the 4th or 5th space at the left border, and mitral at the apex in the 5th space in the midclavicular line.', b, 444)

# ---------- 15 pulses ----------
b = T(400, 26, 'Where to feel the pulses', 22, 700)
b += body(230, 44, 1.0, '#cfe0f3', '#9fb7d3')
pp = [('Carotid', -12, 64), ('Brachial', -60, 150), ('Radial', -70, 214), ('Femoral', -16, 206), ('Popliteal (behind the knee)', -24, 292), ('Posterior tibial', -16, 374), ('Dorsalis pedis', -34, 392)]
for i, (h, dx, dy) in enumerate(pp):
    b += _dot(230+dx, 44+dy, i+1, HOT, 11, 12) + _dot(430, 70+i*48, i+1, HOT, 13, 13) + T(454, 70+i*48, h, 17, 700 if i == 0 else 400, a='start')
b += B(420, 400, 366, 40, NHR, 10) + T(603, 420, 'Carotid: one side at a time, gently', 16, 700, '#a3261a')
save('nh06-pulses', 6, 'Seven pulses of the body', 'A standing figure with seven numbered points on one side: carotid in the neck, brachial at the inner elbow, radial at the wrist, femoral in the groin, popliteal behind the knee, posterior tibial behind the inner ankle and dorsalis pedis on the top of the foot. The carotid is felt on one side at a time.', b, 456)

# ---------- 16 abdomen regions ----------
b = T(400, 26, 'Four quarters of the abdomen', 22, 700)
cx, cy = 230, 236
b += f'<path d="M{cx-150} 70Q{cx} 40 {cx+150} 70L{cx+160} 330Q{cx+120} 400 {cx} 404Q{cx-120} 400 {cx-160} 330Z" fill="{NHSK}" stroke="{INK}" stroke-width="2"/>'
b += f'<path d="M{cx-150} 96Q{cx-60} 140 {cx} 104Q{cx+60} 140 {cx+150} 96" fill="none" stroke="#a88a72" stroke-width="3"/>' + f'<path d="M{cx-150} 350Q{cx} 300 {cx+150} 350" fill="none" stroke="#a88a72" stroke-width="3"/>'
b += L(cx, 60, cx, 400, w=2.5, dash='7 5') + L(cx-160, cy, cx+160, cy, w=2.5, dash='7 5') + O(cx, cy, 7, '#a88a72')
for x, y, t in [(cx-80, 160, 'Right|upper'), (cx+80, 160, 'Left|upper'), (cx-80, 300, 'Right|lower'), (cx+80, 300, 'Left|lower')]: b += T(x, y, t, 17, 700, NAVY)
b += T(cx, 425, 'The patient’s right is on your left', 14.5)
org = [('Right upper', 'Liver, gallbladder, duodenum,|head of pancreas, right kidney'), ('Left upper', 'Stomach, spleen, pancreas,|left kidney'), ('Right lower', 'Caecum, appendix,|right ovary and tube'), ('Left lower', 'Sigmoid colon,|left ovary and tube'), ('Middle, low', 'Bladder, uterus')]
for i, (h, s) in enumerate(org): b += B(430, 50+i*76, 356, 66, NHB if i < 4 else NHY, 10) + T(446, 68+i*76, h, 16, 700, a='start') + T(446, 96+i*76, s, 14, a='start')
save('nh07-regions', 7, 'Quarters of the abdomen and the organs under them', 'The abdomen divided by lines through the navel into right upper, left upper, right lower and left lower quarters, with a list of the organs under each, and the bladder and uterus in the middle below.', b, 442)

# ---------- 17 abdominal emergency ----------
b = T(400, 26, 'Abdominal signs that mean: call now', 22, 700)
cs = [('Rigid', 'Hard like a board,|even at rest'), ('Guarding and|cough pain', 'Muscles tighten;|pain on coughing'), ('Blocked bowel', 'Swollen, vomiting,|no gas, no stool'), ('Bleeding', 'Vomits blood, black|stool, shoulder tip pain|with shock'), ('Pain and|possible pregnancy', 'Ectopic pregnancy|until excluded'), ('After injury|or surgery', 'Severe pain, hot,|swollen abdomen')]
for i, (h, s) in enumerate(cs):
    r, c = divmod(i, 3); x, y = 20+c*262, 50+r*150
    b += B(x, y, 236, 136, NHR, 12) + T(x+118, y+34, h, 17, 700, '#a3261a') + T(x+118, y+96, s, 14.5)
b += B(20, 354, 760, 56, NAVY, 10) + T(400, 382, 'Nothing by mouth · vital signs every 15 minutes · urine · SBAR', 17, 700, '#fff')
save('nh07-emergency', 7, 'Signs of an abdominal emergency', 'Six red cards: rigid abdomen; guarding and pain on coughing; blocked bowel; bleeding; pain with possible pregnancy; severe pain after injury or surgery. Below: nothing by mouth, vital signs every 15 minutes, urine, and SBAR.', b, 424)

# ---------- 18 GCS ----------
b = T(400, 26, 'Glasgow Coma Scale: three parts, 3 to 15', 21, 700)
gc = [('Eye opening (E)', ['Spontaneous', 'To sound', 'To pressure', 'None']), ('Verbal (V)', ['Oriented', 'Confused', 'Words', 'Sounds', 'None']), ('Motor (M)', ['Obeys commands', 'Localising', 'Normal flexion', 'Abnormal flexion', 'Extension', 'None'])]
for i, (h, ls) in enumerate(gc):
    x = 16+i*262; b += B(x, 48, 244, 40, NAVY, 10) + T(x+122, 68, h, 17, 700, '#fff')
    for j, s in enumerate(ls):
        y = 96+j*44; v = len(ls)-j; f = ['#dff3e6', '#eef5d6', '#fbeec0', '#fddca0', '#f8b996', '#f2958a'][j*6//len(ls)]
        b += B(x, y, 244, 38, f, 8) + O(x+22, y+19, 14, '#fff', INK, 1.5) + T(x+22, y+19, str(v), 14, 700) + T(x+46, y+19, s, 15, a='start')
b += B(16, 374, 372, 56, NHR, 10) + T(202, 402, '8 or less: airway at risk, call now', 16, 700, '#a3261a') + B(412, 374, 372, 56, NHY, 10) + T(598, 394, 'Write E, V and M: E3 V4 M6 = 13.', 15, 700) + T(598, 414, 'A fall of 2 points: report at once', 15, 700)
save('nh08-gcs', 8, 'The Glasgow Coma Scale', 'Three columns. Eye opening scores 4 to 1: spontaneous, to sound, to pressure, none. Verbal scores 5 to 1: oriented, confused, words, sounds, none. Motor scores 6 to 1: obeys, localising, normal flexion, abnormal flexion, extension, none. A total of 8 or less means the airway is at risk. Write the three parts separately.', b, 444)

# ---------- 19 reflexes ----------
b = T(400, 26, 'Four tendon reflexes', 22, 700)
rf = [('Biceps', 'Strike your thumb|on the tendon in the|bend of the elbow', 'Elbow bends'), ('Triceps', 'Tendon just|above the elbow,|arm hanging', 'Elbow straightens'), ('Knee', 'Tendon below|the kneecap,|legs hanging', 'Knee straightens'), ('Ankle', 'Achilles tendon,|foot held|up a little', 'Foot moves down')]
for i, (h, s, r) in enumerate(rf):
    x = 14+i*196; b += B(x, 48, 184, 250, NHB, 12) + T(x+92, 72, h, 19, 700); cx = x+92
    if i in (0, 1): b += L(cx-50, 110, cx, 160, cx+52, 112, c=NHSK, w=18) + O(cx-4 if i == 0 else cx+6, 150 if i == 0 else 168, 8, HOT)
    if i == 2: b += L(cx-60, 112, cx+10, 128, cx+14, 200, c=NHSK, w=20) + O(cx+16, 146, 8, HOT)
    if i == 3: b += L(cx-6, 100, cx+2, 176, cx+50, 186, c=NHSK, w=18) + O(cx-10, 168, 8, HOT)
    b += T(x+92, 232, s, 13.5) + T(x+92, 278, r, 15, 700, '#14703c')
g = [('0', 'Absent', NHR), ('1+', 'Weak', NHY), ('2+', 'Normal', NHG), ('3+', 'Brisk', NHY), ('4+', 'Clonus', NHR)]
for i, (v, s, f) in enumerate(g): b += B(14+i*156, 318, 148, 64, f, 10) + T(88+i*156, 338, v, 19, 700) + T(88+i*156, 364, s, 15)
save('nh08-reflexes', 8, 'Biceps, triceps, knee and ankle reflexes', 'Four panels show where to strike: the biceps tendon at the bend of the elbow, the triceps tendon above the elbow, the tendon below the kneecap, and the Achilles tendon. Below, the grades: 0 absent, 1+ weak, 2+ normal, 3+ brisk, 4+ clonus.', b, 396)

# ---------- 20 BE FAST ----------
b = T(400, 26, 'Stroke: BE FAST', 22, 700)
bf = [('B', 'Balance', 'Sudden loss|of balance'), ('E', 'Eyes', 'Sudden loss|of vision'), ('F', 'Face', 'One side|droops'), ('A', 'Arm', 'One arm|drifts down'), ('S', 'Speech', 'Slurred or|wrong words'), ('T', 'Time', 'Note the time.|Call now')]
for i, (l, h, s) in enumerate(bf):
    x = 14+i*130; f = NHR if l == 'T' else NHB
    b += B(x, 50, 120, 196, f, 12) + O(x+60, 92, 30, HOT if l == 'T' else NAVY) + T(x+60, 92, l, 28, 700, '#fff') + T(x+60, 148, h, 17, 700) + T(x+60, 200, s, 14.5)
b += B(14, 262, 772, 46, NHY, 10) + T(400, 285, 'Always measure blood glucose: low sugar can look like a stroke. Nothing by mouth.', 15.5, 700)
save('nh08-befast', 8, 'BE FAST signs of stroke', 'Six cards: B balance, E eyes, F face droops, A arm drifts, S speech, T time: note the time and call now. Blood glucose is always measured because low sugar can look like a stroke.', b, 322)

# ---------- 21 look feel move ----------
b = T(400, 26, 'Examine every joint: look, feel, move', 22, 700)
lf = [('Look', 'Swelling, redness,|bruise, deformity,|wasting, scars,|position'), ('Feel', 'Warmth with the back|of the hand, exact|tenderness, fluid,|pulses below'), ('Move', 'Active first,|then passive,|then against resistance.|Stop at pain')]
for i, (h, s) in enumerate(lf):
    x = 20+i*262; b += _card(x, 50, 236, 200, h, s, NHB, NAVY, 15.5)
    if i < 2: b += L(x+240, 150, x+258, 150, w=3, arr=True)
b += B(20, 270, 760, 46, NHY, 10) + T(400, 293, 'Compare with the other side, and examine the joint above and below.', 16, 700)
save('nh09-lfm', 9, 'Look, feel and move', 'Three cards in order: look for swelling, redness, deformity and wasting; feel for warmth, tenderness, fluid and pulses; move actively, then passively, then against resistance, stopping at pain. Always compare with the other side.', b, 330)

# ---------- 22 range of movement ----------
b = T(400, 26, 'Words for movement', 22, 700)
def _arc(cx, cy, r, a1, a2, c=SKY):
    import math
    x1, y1, x2, y2 = cx+r*math.cos(math.radians(a1)), cy-r*math.sin(math.radians(a1)), cx+r*math.cos(math.radians(a2)), cy-r*math.sin(math.radians(a2))
    return f'<path d="M{x1:.1f} {y1:.1f}A{r} {r} 0 0 {1 if a2 < a1 else 0} {x2:.1f} {y2:.1f}" fill="none" stroke="{c}" stroke-width="3" marker-end="url(#a)"/>'
pn = [('Flexion and extension', 'Elbow'), ('Abduction and adduction', 'Shoulder'), ('Dorsiflexion and|plantar flexion', 'Ankle'), ('Pronation and supination', 'Forearm')]
for i, (h, j) in enumerate(pn):
    x = 14+i*196; cx = x+92; b += B(x, 48, 184, 300, NHB, 12) + T(cx, 76, h, 14.5, 700)
    if i == 0: b += L(cx-60, 230, cx, 230, c=NHSK, w=16) + L(cx, 230, cx+24, 160, c=NHSK, w=14) + L(cx, 230, cx+60, 230, c=NHSK, w=14, dash='4 6') + _arc(cx, 230, 50, 10, 65)
    if i == 1: b += B(cx+4, 104, 44, 130, NHSK, 12) + L(cx, 116, cx-6, 236, c=NHSK, w=14) + L(cx, 116, cx-80, 150, c=NHSK, w=14, dash='4 6') + _arc(cx, 116, 76, 262, 205) + T(cx-62, 196, 'out', 13) + T(cx+26, 256, 'in', 13)
    if i == 2: b += L(cx-20, 120, cx-20, 220, c=NHSK, w=16) + L(cx-20, 220, cx+40, 224, c=NHSK, w=14) + _arc(cx-20, 220, 56, 30, -20) + T(cx+40, 196, 'up', 13) + T(cx+44, 262, 'down', 13)
    if i == 3: b += B(cx-50, 196, 100, 26, NHSK, 13) + T(cx, 158, 'palm down', 14) + T(cx, 262, 'palm up', 14) + _arc(cx, 209, 40, 160, 20)
    b += T(cx, 320, j, 16, 700)
b += T(400, 372, 'Also: internal and external rotation (turning in and out), and the two sides compared.', 15)
save('nh09-rom', 9, 'Words for joint movement', 'Four panels: flexion and extension at the elbow; abduction and adduction at the shoulder; dorsiflexion and plantar flexion at the ankle; pronation and supination of the forearm.', b, 388)

# ---------- 23 Ottawa ----------
b = T(400, 26, 'Ottawa ankle rules: when is an X-ray needed?', 21, 700)
def _foot(x, flip=False):
    s = -1 if flip else 1; p = lambda a, c: f'{x+s*a} {c}'
    return f'<path d="M{p(-20,70)} L{p(-20,250)} Q{p(-30,300)} {p(-10,320)} L{p(170,326)} Q{p(200,322)} {p(196,300)} Q{p(150,282)} {p(60,270)} Q{p(30,250)} {p(36,70)} Z" fill="{NHSK}" stroke="{INK}" stroke-width="2"/>'
b += T(190, 60, 'Outer side', 17, 700) + _foot(120) + O(124, 262, 18, '#e2b89c', INK, 1.5) + L(104, 190, 104, 250, c=HOT, w=6) + _dot(84, 222, 'A', HOT, 12, 13) + _dot(220, 308, 'C', HOT, 12, 13)
b += T(600, 60, 'Inner side', 17, 700) + _foot(680, True) + O(676, 258, 18, '#e2b89c', INK, 1.5) + L(696, 190, 696, 248, c=HOT, w=6) + _dot(716, 222, 'B', HOT, 12, 13) + _dot(600, 290, 'D', HOT, 12, 13)
rl = [('A', 'Back edge or tip of the outer ankle bone (lower 6 cm)'), ('B', 'Back edge or tip of the inner ankle bone (lower 6 cm)'), ('C', 'Base of the 5th metatarsal: foot X-ray'), ('D', 'Navicular bone: foot X-ray')]
for i, (l, s) in enumerate(rl): b += _dot(60+(i%2)*370, 356+(i//2)*36, l, HOT, 12, 13) + T(80+(i%2)*370, 356+(i//2)*36, s.replace(' (lower 6 cm)', ''), 14, a='start')
b += B(30, 432, 740, 60, NHY, 10) + T(400, 452, 'Or: cannot take four steps, both right after the injury and now.', 16, 700) + T(400, 476, 'Tenderness at one of the points (lower 6 cm of the bone), or no four steps: X-ray (Stiell and colleagues, 1992)', 13.5)
save('nh09-ottawa', 9, 'The Ottawa ankle rules', 'Outer and inner side of the foot with four points: A the back edge or tip of the outer ankle bone, B the same on the inner ankle bone, C the base of the 5th metatarsal, D the navicular bone. Tenderness at a point, or inability to take four steps, means an X-ray is needed.', b, 506)

# ---------- 24 breast ----------
b = T(400, 26, 'Breast palpation: vertical strips, three pressures', 21, 700)
b += f'<path d="M60 120Q140 70 250 90Q330 110 340 200Q345 300 250 340Q150 370 90 320Q40 270 60 120Z" fill="{NHSK}" stroke="{INK}" stroke-width="2"/>' + f'<path d="M250 90Q300 60 340 70L350 110Q330 100 320 120Z" fill="{NHSK}" stroke="{INK}" stroke-width="1.5"/>' + O(200, 220, 14, '#b9846a')
pts = []
for i, x in enumerate(range(80, 341, 26)):
    y1, y2 = (100, 340) if 100 < x < 320 else (130, 310)
    pts += [x, y1, x, y2] if i % 2 == 0 else [x, y2, x, y1]
b += '<clipPath id="nhbc"><path d="M60 120Q140 70 250 90Q330 110 340 200Q345 300 250 340Q150 370 90 320Q40 270 60 120Z"/></clipPath><g clip-path="url(#nhbc)">' + L(*pts, c=SKY, w=2.5) + '</g>' + T(345, 64, 'tail', 14, a='start') + T(210, 382, 'From the collarbone to below the breast,|from the middle of the chest to the armpit', 14)
for i, (h, r) in enumerate([('Light', 14), ('Medium', 24), ('Deep', 34)]): b += O(470+i*110, 140, r, SKY, INK, 1.5) + T(470+i*110, 196, h, 16, 700)
b += B(410, 230, 376, 150, NHR, 12) + T(598, 254, 'Refer soon', 17, 700, '#a3261a') + T(598, 320, 'Hard or fixed lump · new lump over 30|dimpling · orange-peel skin|new pulled-in nipple · bloody discharge|lump in the armpit · any lump in a man', 14)
save('nh10-breast', 10, 'Pattern for breast palpation', 'A breast with a line going up and down in vertical strips that cover the whole area, including the tail toward the armpit. Three circles show light, medium and deep pressure. A list shows findings that need referral.', b, 400)

# ---------- 25 fundal height ----------
b = T(400, 26, 'Height of the uterus in pregnancy', 22, 700)
b += f'<path d="M150 50L150 80Q120 90 110 140L104 230Q90 300 120 380L380 380Q410 300 396 230L390 140Q380 90 350 80L350 50Z" fill="{NHSK}" stroke="{INK}" stroke-width="2"/>'
b += f'<path d="M168 370Q160 250 196 170Q250 120 304 170Q340 250 332 370Z" fill="#f4c5b5" stroke="#b9846a" stroke-width="2"/>' + O(250, 268, 5, '#a88a72') + L(225, 120, 250, 104, 275, 120, c='#a88a72', w=3) + L(200, 372, 300, 372, c='#a88a72', w=5)
for y, w, t in [(352, 'At 12 weeks', 'just above the pubic bone'), (268, 'At 20 to 22 weeks', 'at the navel'), (128, 'At 36 weeks', 'just below the breastbone'), (148, 'At 38 to 40 weeks', 'a little lower again')]:
    b += L(120, y, 380, y, c=NAVY if w != 'At 38 to 40 weeks' else HOT, w=2, dash='6 5') + L(384, y, 440, y if y != 148 else 196, w=1.5) + T(450, (y if y != 148 else 196)-10, w, 16, 700, a='start') + T(450, (y if y != 148 else 196)+12, t, 14.5, a='start')
b += B(30, 396, 740, 46, NHY, 10) + T(400, 419, 'From 24 weeks: tape height in cm ≈ weeks of pregnancy, within about 2 cm', 16, 700)
save('nh10-fundus', 10, 'Fundal height by weeks of pregnancy', 'Outline of a pregnant abdomen with lines: at 12 weeks the top of the uterus is just above the pubic bone, at 20 to 22 weeks at the navel, at 36 weeks just below the breastbone, and a little lower at 38 to 40 weeks. From 24 weeks the height in centimetres is close to the weeks.', b, 456)

# ---------- 26 child danger signs ----------
b = T(400, 26, 'A sick child: look for these first', 22, 700)
ds = ['Not able to drink|or breastfeed', 'Vomits|everything', 'Convulsions in|this illness', 'Convulsing|now', 'Lethargic or|unconscious']
for i, s in enumerate(ds): b += B(14+i*156, 50, 148, 100, NHR, 12) + T(88+i*156, 100, s, 15.5, 700, '#a3261a')
b += T(400, 172, 'Any one: urgent care, usually referral (WHO IMCI, 2014)', 16, 700)
b += T(400, 210, 'Fast breathing, counted for one full minute', 18, 700)
for i, (a, v) in enumerate([('Under 2 months', '60 or more'), ('2 to 12 months', '50 or more'), ('12 months to 5 years', '40 or more')]):
    x = 14+i*262; b += B(x, 232, 248, 104, NHB, 12) + T(x+124, 258, a, 16, 700) + T(x+124, 302, v, 24, 700, NAVY)
b += B(14, 352, 772, 50, NHY, 10) + T(400, 377, 'Also look for lower chest indrawing, stridor in a calm child, and SpO2 below 90%.', 15.5, 700)
save('nh11-danger', 11, 'General danger signs and fast breathing in children', 'Five red cards: not able to drink or breastfeed, vomits everything, convulsions in this illness, convulsing now, lethargic or unconscious. Below, fast breathing limits: 60 or more under 2 months, 50 or more from 2 to 12 months, 40 or more from 12 months to 5 years.', b, 416)

# ---------- 27 older people ----------
b = T(400, 26, 'Four checks for an older person', 22, 700)
oc = [('Frailty', 'Clinical Frailty Scale|1 very fit to 9|terminally ill.|Judge from two weeks|before the illness', NHB), ('Memory', 'Mini-Cog: three words,|a clock, the words again.|0 to 2 of 5:|full assessment', NHB), ('New confusion', 'Delirium until|proven otherwise.|4AT; vital signs;|glucose. Today', NHR), ('Falls', 'Fallen this year?|Unsteady? Afraid?|Timed Up and Go:|12 s or more', NHB)]
for i, (h, s, f) in enumerate(oc): b += _card(14+i*196, 50, 184, 260, h, s, f, HOT if h == 'New confusion' else NAVY, 15)
b += B(14, 326, 772, 50, NHY, 10) + T(400, 351, 'A sudden change is never "only age". Also: hearing, vision, medicines, nutrition.', 15.5, 700)
save('nh11-older', 11, 'Frailty, memory, new confusion and falls', 'Four cards for older people: frailty by the Clinical Frailty Scale; memory by the Mini-Cog; new confusion treated as delirium with the 4AT, vital signs and glucose the same day; falls with three questions and the Timed Up and Go test.', b, 390)

# ---------- 28 head-to-toe order ----------
b = T(400, 26, 'Head to toe in six positions', 22, 700)
ps = [('Sitting, front', 'Survey, vital signs,|hands, head, eyes,|ears, mouth, neck'), ('Sitting, behind', 'Thyroid, skin of back,|spine, back of chest'), ('Sitting, front', 'Front of chest,|arms, pulses,|reflexes, nerves'), ('Lying, 30 to 45°', 'Neck veins,|apex beat,|heart sounds'), ('Lying flat', 'Abdomen, then legs,|feet, pulses,|reflexes'), ('Standing', 'Walking, balance,|hernia, postural|pressure if needed')]
for i, (h, s) in enumerate(ps):
    r, c = divmod(i, 3); x, y = 20+c*262, 50+r*176
    b += _card(x, y, 236, 156, f'{i+1}. {h}', s, NHB, NAVY, 15)
    if c < 2: b += L(x+240, y+90, x+258, y+90, w=3, arr=True)
b += L(758, 210, 778, 210, 778, 220, 138, 220, 138, 224, w=3, arr=True)
b += B(20, 410, 760, 40, NHY, 10) + T(400, 430, 'Covered, informed, and stop at any danger sign. About 30 minutes with practice.', 15.5, 700)
save('nh12-order', 12, 'Order of the head-to-toe examination', 'Six numbered cards: sitting facing the patient, sitting behind, sitting in front again, lying at 30 to 45 degrees, lying flat, and standing, with the parts examined in each position.', b, 464)

# ---------- 29 reasoning ----------
b = T(400, 26, 'Clinical reasoning in five steps', 22, 700)
import math as _m
cx, cy, R = 280, 252, 140
st = [('Collect', 'All cues'), ('Group', 'Which belong|together?'), ('Think', 'Two or three causes,|always the worst'), ('Check', 'One more question,|one more look'), ('Decide and act', 'How urgent? Who?|When again?')]
for i, (h, s) in enumerate(st):
    a = _m.radians(90-i*72); x, y = cx+R*_m.cos(a), cy-R*_m.sin(a)
    a2 = _m.radians(90-(i+1)*72+20); a1 = _m.radians(90-i*72-20)
    b += f'<path d="M{cx+R*_m.cos(a1):.1f} {cy-R*_m.sin(a1):.1f}A{R} {R} 0 0 1 {cx+R*_m.cos(a2):.1f} {cy-R*_m.sin(a2):.1f}" fill="none" stroke="{SKY}" stroke-width="4" marker-end="url(#a)"/>'
    b += O(x, y, 62, NHR if i == 4 else NHB, INK, 1.5) + T(x, y-18, h, 15.5, 700) + T(x, y+16, s, 12.5)
b += T(cx, cy, 'Look|again', 17, 700, NAVY)
b += B(520, 80, 266, 300, NHY, 12) + T(653, 108, 'Protect your thinking', 17, 700) + T(653, 240, 'What else could it be?||What is the worst?||Is this usual for|this person?||One number, or|the whole patient?', 15)
save('nh12-reasoning', 12, 'Five steps of clinical reasoning', 'A circle of five steps with arrows: collect cues, group them, think of possible causes including the worst, check with one more question or look, and decide and act. Beside it, four questions that protect thinking.', b, 444)
