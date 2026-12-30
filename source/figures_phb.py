"""Process diagrams for PHA202. Organs and devices are shown by textbook pictures, see src/photos.txt. Loaded by figures.py."""
_m = __import__('math')
RED, GRN, BLU = '#fde3de', '#dff3e6', '#e3effc'
def _c(pts, c, w=5): return '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'

# 1 ten questions
b = T(400, 28, 'Ten questions before you give a medicine', 22, 700)
for i, (h, s) in enumerate([('Who?', 'Name and|date of birth'), ('Why?', 'What is it|for?'), ('Allergy?', 'What|happened?'), ('Medicine', 'Read three|times'), ('Dose', 'For this|body'), ('Way', 'Mouth, vein,|muscle'), ('Time', 'Last dose,|food'), ('What else?', 'The bag, drops,|herbs'), ('Safe now?', 'Pulse, sugar,|pregnant'), ('Watch', 'When do I|look again?')]):
    x, y = 12+i % 5*157, 48+i//5*166; k = i == 1
    b += B(x, y, 148, 152, SUN if k else BLU, 12) + O(x+74, y+30, 20, NAVY) + T(x+74, y+30, str(i+1), 19, 700, '#fff') + T(x+74, y+72, h, 19, 700) + T(x+74, y+112, s, 15.5)
b += T(400, 398, 'Number 2 is the strongest question. It finds errors that a label never shows.', 17, 700)
save('pn01-questions', 1, 'Ten questions before you give a medicine', 'Ten numbered boxes: who, why, allergy, medicine, dose, way, time, what else, safe now, watch. The question why is marked.', b, 420)

# 2 insulins
b = T(400, 26, 'When does each insulin work?', 22, 700)
X = lambda h: 80+h*28.5
def _pk(pk, up, dn, top, end): return [(X(h/4), 340-top*(_m.exp(-((h/4-pk)/up)**2) if h/4 < pk else _m.exp(-((h/4-pk)/dn)**2))) for h in range(0, int(end*4)+1)]
b += L(80, 50, 80, 340, 780, 340, w=3) + ''.join(L(X(h), 340, X(h), 346, w=2) + T(X(h), 360, str(h), 15) for h in range(0, 25, 3)) + T(430, 384, 'Hours after the injection', 15.5)
b += _c(_pk(1.4, .7, 1.5, 270, 6), '#c2410c') + _c(_pk(3, 1.4, 2.5, 205, 10), '#1c5fa8') + _c(_pk(7, 3, 5, 140, 19), '#6b3fa0') + _c([(X(0), 338), (X(1.5), 312), (X(3), 292), (X(20), 292), (X(24), 300)], '#14703c')
b += T(150, 62, 'Rapid', 17, 700, '#c2410c', a='start') + T(222, 146, 'Short, "regular"', 17, 700, '#1c5fa8', a='start') + T(334, 200, 'Intermediate, cloudy (NPH)', 17, 700, '#6b3fa0', a='start') + T(560, 276, 'Long', 17, 700, '#14703c', a='start')
b += T(400, 410, 'Low sugar is most likely where the line is highest.', 17, 700)
save('pn02-insulins', 2, 'Four kinds of insulin over 24 hours', 'Four curves. Rapid insulin is strongest after 1 to 2 hours, short after 2 to 4, intermediate after 4 to 12. Long-acting insulin is almost flat for a day.', b, 428)

# 3 adrenal sleeps
b = T(400, 28, 'Why steroids may not stop suddenly', 22, 700)
for i, (h, br, ad, r, tab, f, res) in enumerate([('Healthy', 'Brain calls', 'Adrenal|works', 40, '', GRN, 'Enough cortisol'), ('Weeks of tablets', 'Brain is silent', 'Adrenal|sleeps', 27, 'Tablets', BLU, 'Enough, from the tablets'), ('Suddenly stopped', 'Brain calls again', 'Still|asleep', 27, '', RED, 'Nothing: crisis')]):
    x = 12+i*263; b += B(x, 48, 250, 300, f, 14) + T(x+125, 74, h, 20, 700) + B(x+45, 94, 160, 42, NAVY, 20) + T(x+125, 115, br, 16.5, 700, '#fff')
    b += (L(x+125, 140, x+125, 180, w=5, arr=True) if i != 1 else L(x+125, 140, x+125, 180, w=3, dash='5 6', c='#8793a3'))
    b += O(x+125, 232, r+8, '#ffd08a', '#b06a00', 3) + T(x+125, 232, ad, 14.5 if r > 30 else 13, 700)
    if tab: b += B(x+186, 214, 58, 34, '#fff', 17, NAVY, 2) + T(x+215, 231, tab, 13.5, 700)
    b += L(x+125, 284, x+125, 302, w=4, arr=True) + T(x+125, 324, res, 17, 700, '#a3261a' if i == 2 else INK)
b += T(400, 374, 'The gland needs weeks to months to wake up. So the dose goes down in steps.', 17)
save('pn03-sleep', 3, 'The adrenal gland falls asleep', 'Three pictures. Healthy: the brain calls and the adrenal gland works. With tablets: the brain is silent and the gland shrinks. After a sudden stop: the brain calls, but the gland still sleeps, and a crisis follows.', b, 394)

# 4 ORS
b = T(400, 28, 'Why sugar and salt together bring water back', 22, 700)
for i, (h, f, w, res, its) in enumerate([('Water alone', RED, 0, 'Most runs through', [('#3b82c4', 3)]), ('Salt alone', RED, 0, 'The door stays closed', [('#3b82c4', 3), ('#94a3b8', 3)]), ('Sugar + salt + water', GRN, 1, 'Door opens, water follows', [('#3b82c4', 3), ('#94a3b8', 3), ('#f59e0b', 3)])]):
    x = 12+i*263; b += B(x, 48, 250, 292, f, 14) + T(x+125, 74, h, 19, 700) + T(x+125, 100, 'inside the gut', 14)
    for r, (c, n) in enumerate(its):
        for k in range(n): b += O(x+52+k*30+r*6+(r*48 if w else 0) % 90, 124+r*22, 8, c)
    b += B(x+14, 196, 86, 40, '#e79c8c', 8) + B(x+150, 196, 86, 40, '#e79c8c', 8)
    b += (L(x+125, 184, x+125, 262, w=7, arr=True) if w else B(x+100, 196, 50, 40, '#7f1d1d', 4) + T(x+125, 216, 'shut', 14, 700, '#fff'))
    b += T(x+125, 280, 'blood', 14) + T(x+125, 312, res, 16.5, 700)
b += O(150, 366, 8, '#3b82c4') + T(166, 366, 'water', 16, a='start') + O(330, 366, 8, '#94a3b8') + T(346, 366, 'salt', 16, a='start') + O(490, 366, 8, '#f59e0b') + T(506, 366, 'sugar (glucose)', 16, a='start')
save('pn04-ors', 4, 'Sugar and salt open the door for water', 'Three parts. Water alone and salt alone are hardly taken up. Sugar and salt together open a door in the gut wall, and water follows into the blood.', b, 386)

# 5 magnesium
b = T(400, 28, 'Magnesium sulfate: check before each dose', 22, 700)
for i, (h, y, n) in enumerate([('Knee reflex', 'It is there', 'It is gone'), ('Breathing', '16 or more in a minute', 'Below 16'), ('Urine', '30 mL or more each hour', 'Less than 30 mL')]):
    x = 12+i*263; b += B(x, 48, 250, 44, NAVY, 10) + T(x+125, 70, f'{i+1}. {h}', 19, 700, '#fff') + B(x, 98, 250, 46, GRN, 10) + T(x+125, 121, y, 17, 700, '#14532d') + B(x, 150, 250, 46, RED, 10) + T(x+125, 173, n, 17, 700, '#a3261a')
b += B(12, 208, 381, 62, GRN, 12, '#14703c', 3) + T(202, 239, 'All three green: give it', 20, 700, '#14532d') + B(407, 208, 381, 62, RED, 12, '#a3261a', 3) + T(597, 239, 'One red: do not give it, call', 20, 700, '#a3261a')
b += T(400, 298, 'What happens when it collects in the blood', 17, 700)
for i, (s, c) in enumerate([('Reflex goes', '#ffe3b0'), ('Breathing slows', '#ffbf87'), ('Heart stops', '#f58d76')]): b += B(40+i*250, 314, 220, 48, c, 10) + T(150+i*250, 338, s, 18, 700, '#2b0b00') + (L(263+i*250, 338, 286+i*250, 338, w=4, arr=True) if i < 2 else '')
b += B(12, 376, 776, 42, SUN, 10) + T(400, 397, 'Antidote beside the bed: calcium gluconate 1 g = 10 mL of 10%, slowly into a vein', 17, 700)
save('pn05-magnesium', 5, 'Three checks before magnesium sulfate', 'Knee reflex, at least 16 breaths a minute and at least 30 mL of urine each hour. If one is missing, the dose is not given. When it collects, first the reflex goes, then breathing, then the heart stops. The antidote is calcium gluconate.', b, 432)

# 6 methods
b = T(400, 28, 'Pregnant within one year, of 100 women, in real life', 21, 700)
for i, (h, v, c) in enumerate([('Implant', .1, '#14703c'), ('IUD', .8, '#14703c'), ('Sterilisation', .5, '#14703c'), ('Injection', 4, '#c98a00'), ('Pill, patch, ring', 7, '#c98a00'), ('Condom', 13, '#c2410c'), ('Withdrawal', 20, '#c2410c'), ('No method', 85, '#7f1d1d')]):
    y = 50+i*40; b += T(190, y+15, h, 17, 700, a='end') + B(204, y, max(4, v*6), 30, c, 4) + T(214+max(4, v*6), y+15, 'fewer than 1' if v < 1 else str(v), 17, 700, a='start')
b += O(330, 65, 0) + B(520, 52, 266, 104, GRN, 12) + T(653, 104, 'Nothing to remember.|These work best.', 18, 700, '#14532d') + T(400, 384, 'Only a condom protects against HIV and other infections.', 17, 700)
save('pn06-methods', 6, 'How well do methods work?', 'Bars. Of 100 women, fewer than one becomes pregnant with an implant, IUD or sterilisation, 4 with the injection, 7 with the pill, 13 with condoms, 20 with withdrawal and 85 without a method.', b, 402)

# 7 weeks
b = T(400, 28, 'The first weeks with an antidepressant', 22, 700) + B(80, 50, 200, 290, RED, 0) + B(280, 50, 500, 290, GRN, 0) + L(80, 50, 80, 340, 780, 340, w=3)
b += _c([(80, 330), (110, 170), (150, 150), (210, 200), (280, 270), (400, 305), (600, 318), (780, 322)], '#c2410c') + _c([(80, 326), (180, 322), (260, 300), (360, 220), (470, 140), (600, 96), (780, 80)], '#14703c')
b += ''.join(T(80+w*100, 360, str(w), 16) for w in range(0, 8)) + T(430, 384, 'Weeks', 16) + T(180, 74, 'Weeks 1 and 2:|see each week', 16.5, 700, '#a3261a') + T(236, 160, 'Side effects', 17, 700, '#c2410c', a='start') + T(590, 74, 'Mood', 18, 700, '#14703c')
b += T(400, 410, 'Energy can return before hope. Ask directly about thoughts of suicide.', 17, 700)
save('pn07-weeks', 7, 'Side effects first, help later', 'Two curves over seven weeks. Side effects rise in the first days and then fall. Mood becomes better from about the second to the sixth week. In the first two weeks the patient is seen each week.', b, 430)

# 8 clock
b = T(400, 28, 'A seizure: the clock decides', 22, 700)
S5 = [('0', 'Protect', 'On the side,|airway, oxygen,|measure sugar', GRN), ('5', 'First dose', 'Midazolam or|diazepam', '#fff1cc'), ('10', 'Second dose', 'The same.|Never a third', '#ffdfae'), ('15', 'Next medicine', 'Into a vein:|levetiracetam or|another one', '#ffc7a3'), ('30', 'Anaesthesia', 'Intensive|care', '#f8a493')]
b += L(60, 92, 750, 92, w=6, c='#8793a3')
for i, (m, h, s, f) in enumerate(S5):
    x = 12+i*157; b += O(x+74, 92, 31, NAVY) + T(x+74, 92, m, 24, 700, '#fff') + B(x, 138, 148, 160, f, 12) + T(x+74, 164, h, 18.5, 700) + T(x+74, 228, s, 16)
b += T(400, 326, 'Minutes', 16) + B(12, 344, 776, 46, SUN, 10) + T(400, 367, 'Count the doses from home and from the ambulance. Bag and mask in your hand.', 17, 700)
save('pn08-clock', 8, 'The clock in a long seizure', 'At minute 0 protect, at 5 the first dose, at 10 the second and last dose, at 15 another medicine into a vein, at 30 anaesthesia.', b, 406)

# 9 depth
b = T(400, 28, 'Sedation has no steps. The patient slides', 22, 700)
b += f'<path d="M20 80 C300 84 500 210 780 300 L780 340 L20 340 Z" fill="{BLU}"/>' + f'<path d="M20 80 C300 84 500 210 780 300" fill="none" stroke="{NAVY}" stroke-width="5"/>'
for i, (h, s, f) in enumerate([('Calm', 'Talks|normally', GRN), ('Sleepy', 'Opens the eyes|when you speak', GRN), ('Deep', 'Only reacts|to pain', '#ffdfae'), ('Too deep', 'No reaction,|no breathing', '#f8a493')]):
    x = 20+i*193; b += B(x, 216+[0, 0, 20, 0][i]*0, 181, 108, f, 12) + T(x+90, 242, h, 20, 700) + T(x+90, 288, s, 16.5)
b += B(406, 52, 380, 92, RED, 12) + T(596, 98, 'He no longer answers?|No more medicine. Open the airway.|Bag and mask. Call.', 17, 700, '#a3261a')
b += T(210, 178, 'Here we want to stay', 17, 700, '#14532d') + T(400, 366, 'Watch the chest. With oxygen the saturation stays good for minutes without a breath.', 16.5)
save('pn09-depth', 9, 'How deep does the patient sleep?', 'A slope from calm to sleepy, deep and too deep. The aim is that the patient still opens the eyes when somebody speaks.', b, 386)

# 10 trolley
b = T(400, 28, 'One trolley, the same order in each ward', 22, 700)
b += B(40, 52, 330, 44, '#94a3b8', 8) + T(205, 74, 'Defibrillator, board, list', 17, 700, '#fff')
for i, (h, f) in enumerate([('1. Airway: bag with mask, tubes', '#cfe4fb'), ('2. Breathing: oxygen masks, suction', '#cfe4fb'), ('3. Vein: cannulas, bone needle', '#fff1cc'), ('4. Medicines, in fixed places', '#fde3de'), ('5. Fluids and lines', '#dff3e6')]):
    b += B(40, 102+i*50, 330, 44, f, 6, NAVY, 2) + T(205, 124+i*50, h, 16.5, 700)
b += O(88, 374, 15, INK) + O(322, 374, 15, INK) + B(358, 176, 26, 26, '#e11d48', 5) + L(386, 189, 424, 189, w=3)
b += B(428, 52, 360, 56, NAVY, 10) + T(608, 80, 'Check it each day and after each use', 17.5, 700, '#fff')
for i, s in enumerate(['Bag has its mask?', 'Oxygen full? Suction works?', 'Defibrillator test good?', 'Seal whole, right number?']): b += B(428, 118+i*44, 360, 36, SOFT, 8) + T(446, 136+i*44, s, 17, a='start') + B(748, 124+i*44, 24, 24, '#fff', 4, NAVY, 2.5)
b += B(428, 304, 360, 76, SUN, 10) + T(608, 342, 'Sign only what you have seen.|Open it fully once a month.', 18, 700)
save('pn10-trolley', 10, 'The emergency trolley', 'A trolley with a defibrillator on top and five drawers for airway, breathing, veins, medicines and fluids. Beside it the daily check: mask, oxygen, suction, defibrillator and seal.', b, 402)

# 11 signs
def _eye(x, y, r): return f'<path d="M{x-54} {y} Q{x} {y-44} {x+54} {y} Q{x} {y+44} {x-54} {y}Z" fill="#fff" stroke="{INK}" stroke-width="3"/>' + O(x, y, 24, '#8a5a2b') + O(x, y, r, '#0b0b0b')
b = T(400, 28, 'Look at the pupils, then touch the skin', 22, 700)
for i, (r, sk, ex, g, f, d) in enumerate([(4, 'Dry', 'Breathes very slowly', 'Opioid', BLU, 'Naloxone'), (4, 'Wet: sweat, saliva', 'Lungs full of fluid', 'Pesticide', GRN, 'Atropine'), (20, 'Hot, red, dry', 'Sees things', 'Atropine-like', '#ffe3b0', 'Call, cool'), (18, 'Hot, wet', 'Fast heart', 'Stimulant', RED, 'Calm, cool')]):
    x = 12+i*196; b += B(x, 48, 188, 300, f, 14) + _eye(x+94, 98, r) + T(x+94, 156, 'Pin pupils' if r < 9 else 'Wide pupils', 18, 700) + T(x+94, 188, sk, 16.5) + T(x+94, 216, ex, 16.5) + L(x+94, 236, x+94, 256, w=4, arr=True) + T(x+94, 278, g, 20, 700) + B(x+14, 300, 160, 36, '#fff', 8) + T(x+94, 318, d, 17, 700)
b += T(400, 374, 'First the airway, always. The antidote comes second.', 17.5, 700)
save('pn11-signs', 11, 'Four pictures of poisoning', 'Pin pupils and dry skin: opioid. Pin pupils and wet: pesticide. Wide pupils, hot and dry: atropine-like. Wide pupils, hot and wet: stimulant.', b, 394)

# 12 eye drop
b = T(400, 28, 'An eye drop, step by step', 22, 700)
def _face(x, st):
    y = 150; s = B(x, 48, 250, 230, '#fbe6d6', 14)
    if st < 2:
        s += f'<path d="M{x+45} {y} Q{x+125} {y-62} {x+205} {y} Q{x+125} {y+(82 if st == 0 else 60)} {x+45} {y}Z" fill="#fff" stroke="#7a4a2b" stroke-width="4"/>' + O(x+125, y-16, 28, '#7b5230') + O(x+125, y-20, 11, '#0b0b0b')
        s += f'<path d="M{x+62} {y+14} Q{x+125} {y+66} {x+188} {y+14} Q{x+125} {y+36} {x+62} {y+14}Z" fill="#f0a3a0"/>'
    else: s += f'<path d="M{x+45} {y} Q{x+125} {y+52} {x+205} {y}" fill="none" stroke="#7a4a2b" stroke-width="5"/>' + ''.join(L(x+75+k*25, y+[18, 25, 26, 20, 12][k], x+72+k*27, y+[32, 40, 41, 35, 26][k], w=3, c='#7a4a2b') for k in range(5))
    return s
b += _face(12, 0) + B(120, 194, 34, 84, SKIN, 17, '#b0764e', 2) + L(170, 212, 170, 246, w=4, arr=True) + T(137, 304, '1. Look up. Pull the lid down', 17, 700)
b += _face(275, 1) + f'<path d="M400 128 q-13 22 0 30 q13 -8 0 -30Z" fill="#2f7fd1"/>' + B(382, 60, 36, 40, '#fff', 6, NAVY, 3) + P('M390 100 L410 100 L402 118 L398 118 Z', NAVY) + T(400, 304, '2. One drop, do not touch', 17, 700)
b += _face(538, 2) + B(556, 146, 36, 130, SKIN, 20, '#b0764e', 2) + T(663, 304, '3. Close. Press the corner', 17, 700) + T(400, 340, 'Press for 1 to 2 minutes. Wait 5 minutes before another kind of drop. Ointment comes last.', 16.5)
save('pn12-drop', 12, 'How to give an eye drop', 'Three pictures. Pull the lower lid down to make a pocket. Let one drop fall without touching. Close the eye and press the inner corner near the nose.', b, 362)
