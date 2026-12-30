"""Process diagrams for PHA201. Organs and devices are shown by textbook pictures, see src/photos.txt. Loaded by figures.py."""
# 1 level in the blood
b = T(400, 26, 'The level in the blood after each dose', 21, 700) + B(80, 50, 690, 84, '#fde3de', 0) + B(80, 134, 690, 141, '#dff3e6', 0) + B(80, 275, 690, 75, '#eef2f7', 0) + L(80, 50, 80, 350, 770, 350, w=3)
pts = []; lev = 0
for i in range(8):
    lev += 92; x0 = 92+i*84
    pts += [(x0, 350-(lev-92))]
    pts += [(x0+10+j*7.4, 350-lev*2**(-j/10)) for j in range(0, 11)]; lev *= .5
b += '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{SKY}" stroke-width="5" stroke-linejoin="round"/>'
b += T(425, 72, 'Too much: poisoning', 17, 700, '#a3261a') + T(200, 158, 'Safe range: it works', 17, 700, '#14532d') + T(425, 314, 'Too little: no effect', 17, 700)
b += ''.join(L(92+i*84, 374, 92+i*84, 356, w=3, arr=True) for i in range(8)) + T(425, 392, 'Each arrow is one dose, one half-life apart. After about five half-lives the level is steady.', 16)
save('pm01-window', 1, 'The level in the blood after each dose', 'A curve goes up after each dose and down between doses. After about five half-lives it stays in the green safe range. Above it is poisoning, below it there is no effect.', b, 410)

# 2 first pass
b = T(400, 26, 'How much arrives? Two ways of the same medicine', 21, 700)
for y, h, f, st in [(50, 'Swallowed', '#fff8e8', [('Mouth and|stomach', '100 mg'), ('Gut wall|takes a part', '80 mg'), ('Portal vein|to the liver', '80 mg'), ('Liver destroys|a large part', '30 mg'), ('Whole body', '30 mg')]), (222, 'Into the vein', '#e3effc', [('Vein', '100 mg'), ('Heart', '100 mg'), ('Whole body', '100 mg')])]:
    b += B(14, y, 772, 158, f, 12) + T(30, y+22, h, 18, 700, a='start'); n = len(st); w = 132
    xs = [28+i*151 for i in range(5)] if n == 5 else [28, 330, 632]
    for i, (s, m) in enumerate(st):
        last = i == n-1; b += B(xs[i], y+38, w, 58, HOT if last else '#fff', 10, NAVY) + T(xs[i]+w/2, y+67, s, 15.5, 700, '#2b0b00' if last else INK) + T(xs[i]+w/2, y+126, m, 22, 700)
        if i < n-1: b += L(xs[i]+w+2, y+67, xs[i+1]-5, y+67, w=4, arr=True)
b += T(400, 400, 'An example medicine: only 30 of 100 mg arrive. So the dose by mouth is larger than the dose into a vein.', 15.5)
save('pm02-firstpass', 2, 'The first-pass effect', 'Two rows. Swallowed: of 100 mg the gut wall and the liver take 70, and 30 mg arrive. Into the vein: all 100 mg arrive.', b, 420)

# 4 dilution
b = T(400, 26, 'More water, the same amount of medicine', 21, 700)
for x, h, s, k, m, st in [(60, 70, '1 mL', '#1c5fa8', '10 mg', '10 mg in 1 mL'), (460, 250, '10 mL', '#a9cdf0', '10 mg', '1 mg in 1 mL')]:
    b += B(x, 60, 130, 260, '#fff', 8, NAVY, 4) + B(x+5, 60+260-h+(-4), 120, h, k, 4) + B(x+45, 320, 40, 26, '#d5dde6', 3) + L(x+65, 346, x+65, 378, w=3)
    b += T(x+230, 120, 'Volume', 15) + T(x+230, 146, s, 24, 700) + T(x+230, 192, 'Medicine', 15) + T(x+230, 218, m, 24, 700, '#b53c12') + T(x+230, 264, 'Strength', 15) + T(x+230, 290, st, 20, 700)
    _q = __import__('random').Random(3); b += ''.join(O(x+22+_q.random()*86, 60+252-_q.random()*(h-18), 5, '#ffd967', '#7a5200', 1.5) for _ in range(10))
b += L(398, 200, 445, 200, w=6, arr=True) + T(400, 404, 'Ten yellow dots before, ten yellow dots after. Only the space between them has grown.', 16)
save('pm04-dilution', 4, 'Dilution', 'Two syringes with the same ten dots of medicine. Left 1 mL with 10 mg in 1 mL. Right 10 mL with 1 mg in 1 mL.', b, 424)

# 5 the way of a medicine
b = T(400, 26, 'The way of a medicine, and where it can go wrong', 21, 700)
for i, (h, e, c) in enumerate([('Prescribe', 'No weight,|no allergy', 'Complete|order'), ('Read', '5.0 becomes 50', 'Ask, do not|guess'), ('Prepare', 'Similar boxes', 'Read three|times'), ('Give', 'Wrong patient', 'Name and|date of birth'), ('Watch', 'Nobody looks', 'A time for|the next look')]):
    x = 12+i*157; b += B(x, 56, 148, 54, NAVY, 10) + T(x+74, 83, f'{i+1}. {h}', 18, 700, '#fff') + B(x, 124, 148, 76, '#fde3de', 10) + T(x+74, 162, e, 16) + B(x, 214, 148, 76, '#dff3e6', 10) + T(x+74, 252, c, 16, 700, '#14532d')
    if i < 4: b += L(x+149, 83, x+154, 83, w=3)
b += B(12, 304, 776, 52, SUN, 10) + T(400, 330, 'The nurse is the last wall before the patient. If something does not fit: stop and ask.', 17.5, 700)
b += T(400, 378, 'Red: what goes wrong. Green: what closes the gap.', 15)
save('pm05-way', 5, 'The way of a medicine', 'Five steps: prescribe, read, prepare, give and watch. Under each step stands a typical error in red and the protection in green.', b, 396)

# 6 pain ladder
b = T(400, 26, 'The pain ladder: three steps, and two ways', 21, 700)
for i, (h, s, y, f) in enumerate([('Step 1: mild pain', 'Paracetamol, NSAID', 262, '#dff3e6'), ('Step 2: moderate pain', 'Codeine or tramadol,|or a small dose of morphine|+ step 1', 178, SUN), ('Step 3: severe pain', 'Morphine and other|strong opioids|+ step 1', 94, '#f9b8a4')]):
    x = 30+i*248; b += B(x, y, 244, 352-y, f, 8, NAVY) + T(x+122, y+24, h, 18, 700) + T(x+122, y+(58 if i == 0 else 76), s, 16)
b += L(62, 240, 262, 158, 505, 72, c='#1f6b45', w=5, arr=True) + T(160, 108, 'Slowly growing pain:|step by step up', 16, 700, '#1f6b45')
b += B(526, 268, 244, 76, '#fff', 8, '#b3261e', 3) + T(648, 306, 'Severe pain after an operation|or accident: BEGIN HERE,|then go down', 15, 700, '#b3261e')
b += T(400, 380, 'At every step: by mouth if possible, by the clock, a laxative with opioids, and medicines for nerve pain if needed.', 14.5, 600)
save('pm06-ladder', 6, 'The pain ladder', 'Three stairs: mild pain with paracetamol or an NSAID, moderate pain, severe pain with morphine. Severe sharp pain begins at the third step and goes down.', b, 398)

# 7 bacterium
b = T(400, 26, 'Where antibiotics attack a bacterium', 21, 700) + B(215, 110, 370, 190, '#f6c86b', 95, '#8a5a00', 12) + B(231, 126, 338, 158, '#fff3d6', 79, '#c98a1b', 3)
b += Q('M330 190 q18 -34 40 0 t40 0 t40 0 q-6 34 -34 22 t-46 6 t-40 -28', 'none', '#7b2cbf', 5) + ''.join(O(x, y, 7, SKY) for x, y in [(285, 170), (300, 235), (520, 175), (505, 240), (360, 255), (440, 258), (400, 152)])
for x, y, w, h, s, _t, p in [(14, 42, 212, 74, 'Wall', 'penicillins, cephalosporins,|vancomycin', (190, 116, 238, 146)), (574, 42, 212, 74, 'DNA', 'ciprofloxacin,|metronidazole', (574, 110, 458, 184)), (14, 304, 224, 76, 'Protein factory', 'gentamicin, doxycycline,|macrolides, clindamycin', (190, 302, 290, 243)), (574, 304, 212, 72, 'RNA', 'rifampicin', (600, 302, 442, 206)), (294, 326, 212, 60, 'Folic acid', 'co-trimoxazole', (400, 324, 400, 226))]:
    b += B(x, y, w, h, '#fff', 10, NAVY) + T(x+w/2, y+16, s, 17, 700, '#b53c12') + L(*p, w=3, arr=True)
for x, y, s in [(120, 89, 'penicillins, cephalosporins,|vancomycin'), (680, 89, 'ciprofloxacin,|metronidazole'), (126, 352, 'gentamicin, doxycycline,|macrolides, clindamycin'), (680, 344, 'rifampicin'), (400, 364, 'co-trimoxazole')]: b += T(x, y, s, 14.5)
b += T(400, 412, 'Our cells have no such wall, and other protein factories. A virus has none of these parts.', 16, 600)
save('pm07-targets', 7, 'Where antibiotics attack a bacterium', 'A bacterium with five targets: the wall for penicillins, the DNA for ciprofloxacin, the protein factory for gentamicin, RNA for rifampicin and folic acid for co-trimoxazole.', b, 430)

# 8 TB treatment
b = T(400, 26, 'Usual tuberculosis treatment: six months, every day', 21, 700)
for i, (n, c, m, d) in enumerate([('Rifampicin', '#ff9d5c', 6, 'Orange urine (harmless), liver'), ('Isoniazid', '#8fc1ee', 6, 'Burning feet, liver'), ('Pyrazinamide', '#bfe6d6', 2, 'Joints, liver'), ('Ethambutol', '#ffd967', 2, 'Eye: red and green')]):
    y = 66+i*56; b += T(20, y+20, n, 17, 700, a='start') + B(150, y, m*66, 40, c, 6, NAVY) + T(150+m*33, y+20, f'{m} months', 16, 700) + T(792, y+20, d, 14.5, a='end')
b += ''.join(L(150+k*66, 292, 150+k*66, 300, w=2) + T(150+k*66, 314, str(k), 15) for k in range(7)) + L(150, 296, 546, 296, w=3) + T(348, 336, 'Months', 15)
b += B(14, 352, 772, 50, '#fde3de', 10) + T(400, 377, 'Yellow eyes, dark urine, vomiting, no appetite: STOP all, and see a doctor today', 17.5, 700, '#7a1710')
save('pm08-tb', 8, 'Tuberculosis treatment', 'Bars over six months. Rifampicin and isoniazid for six months, pyrazinamide and ethambutol for the first two months, each with its most important danger.', b, 416)

# 10 blood pressure
b = T(400, 26, 'Three ways to lower the pressure', 21, 700)
for i, (h, s, m, f) in enumerate([('Quieter heart', 'Fewer and softer|beats', 'Beta blockers|(-olol)', '#fde3de'), ('Wider vessels', 'Less resistance', 'Calcium channel blockers|(-dipine)||ACE inhibitors (-pril)|Angiotensin blockers|(-sartan)', '#e3effc'), ('Less water', 'Less to pump', 'Thiazides|Furosemide|Spironolactone', '#dff3e6')]):
    x = 14+i*262; b += B(x, 50, 248, 300, f, 14)
    cx, cy = x+124, 112
    b += (P(f'M{cx} {cy+34} C{cx-62} {cy-4} {cx-34} {cy-48} {cx} {cy-18} C{cx+34} {cy-48} {cx+62} {cy-4} {cx} {cy+34}Z', '#c6372c') if i == 0 else (O(cx-44, cy, 15, '#c6372c', '#7a1710', 7) + L(cx-14, cy, cx+4, cy, w=4, arr=True) + O(cx+46, cy, 28, '#c6372c', '#7a1710', 5)) if i == 1 else P(f'M{cx} {cy-40} C{cx+14} {cy-12} {cx+30} {cy+2} {cx+30} {cy+14} A30 30 0 0 1 {cx-30} {cy+14} C{cx-30} {cy+2} {cx-14} {cy-12} {cx} {cy-40}Z', SKY))
    b += T(cx, 172, h, 19, 700) + T(cx, 206, s, 15.5) + B(x+12, 228, 224, 112, '#fff', 10) + T(cx, 284, m.replace('||', '|'), 14.5 if i == 1 else 17, 700)
b += T(400, 376, 'Two medicines from two boxes, both in a low dose, work better than one in a high dose.', 16.5, 600)
save('pm10-map', 10, 'Three ways to lower the pressure', 'Three boxes: a quieter heart with beta blockers, wider vessels with calcium channel blockers and ACE inhibitors, and less water with diuretics.', b, 394)

# 11 clot
b = T(400, 26, 'A clot in three steps, and who stops each one', 21, 700)
for i, (h, s, m, a, f) in enumerate([('Platelets stick', 'within seconds', 'Aspirin|Clopidogrel', 'stop the sticking', '#fff1c9'), ('Fibrin net', 'clotting factors, minutes', 'Heparin, enoxaparin|Warfarin, DOAC', 'stop the net from growing', '#fde3de'), ('The clot is there', 'the body dissolves it slowly', 'Alteplase|Tenecteplase', 'dissolve it quickly', '#e3effc')]):
    x = 14+i*262; b += B(x, 48, 248, 292, f, 14) + T(x+124, 74, f'{i+1}. {h}', 18, 700) + T(x+124, 98, s, 15) + B(x+16, 116, 216, 74, '#fff', 8, '#a92f1d', 3)
    b += ''.join(O(x+c, d, 9, '#f0d9a0', '#8a5a00', 2) for c, d in ([(90, 172), (108, 160), (124, 174), (142, 162), (158, 174), (112, 178), (132, 180)]))
    if i > 0: b += ''.join(L(x+70+k*18, 132, x+96+k*16, 184, c='#7b5b2e', w=2) + L(x+176-k*18, 132, x+150-k*14, 184, c='#7b5b2e', w=2) for k in range(5))
    if i > 0: b += ''.join(O(x+c, d, 8, '#c6372c') for c, d in ([(100, 146), (126, 142), (148, 148), (116, 150), (138, 134)]))
    b += B(x+16, 206, 216, 62, NAVY, 10) + T(x+124, 237, m, 17, 700, '#fff') + T(x+124, 290, a, 16, 600)
    if i < 2: b += L(x+249, 150, x+258, 150, w=4, arr=True)
b += B(14, 354, 772, 44, '#dff3e6', 10) + T(400, 376, 'Tranexamic acid is the opposite of group 3: it protects a good clot in heavy bleeding.', 16.5, 700, '#14532d')
save('pm11-clot', 11, 'A clot in three steps', 'Three boxes: platelets stick, stopped by aspirin; a fibrin net grows, stopped by heparin and warfarin; a finished clot is dissolved by alteplase.', b, 412)

# 12 refrigerator and vial monitor
b = T(400, 26, 'A safe vaccine refrigerator', 21, 700) + B(60, 50, 330, 360, '#dbe4ee', 14, NAVY, 4) + B(76, 66, 298, 74, '#cfe6fb', 6) + T(225, 90, 'Freezing part: ice packs', 16, 700) + T(225, 116, 'Nothing touches the cold wall', 14.5)
for y, s, c in [(150, 'Oral polio, measles-rubella, BCG', '#ffe2b8'), (222, 'Five-in-one, hepatitis B, HPV,|pneumococcus: in the middle', '#d8f0df'), (294, 'Diluents, newest behind,|first to expire in front', '#eadcf7')]:
    b += B(76, y, 298, 62, '#fff', 6) + B(98, y+8, 254, 44, c, 6) + T(225, y+30, s, 14.5, 700) + L(76, y+64, 374, y+64, c='#7b8794', w=3)
b += B(76, 366, 298, 34, SKY, 6) + T(225, 383, 'Water bottles, no food', 15, 700, '#fff')
b += B(430, 60, 340, 78, '#dff3e6', 10) + T(600, 84, '+2 to +8 °C', 24, 700, '#14532d') + T(600, 116, 'Read and write it twice a day', 16) + B(430, 152, 340, 78, '#e3effc', 10) + T(600, 176, 'Below 0 °C', 22, 700, '#1c4f8c') + T(600, 206, 'Hepatitis B and five-in-one are destroyed', 15) + B(430, 244, 340, 78, '#fde3de', 10) + T(600, 268, 'Above 8 °C', 22, 700, '#a3261a') + T(600, 298, 'Look at each vial monitor, call', 16) + B(430, 336, 340, 70, SUN, 10) + T(600, 371, 'Power failure: keep the door closed,|write the time, make the plan', 16, 700)
save('pm12-fridge', 12, 'A safe vaccine refrigerator', 'A refrigerator with ice packs above, oral polio and measles vaccine below them, freeze-sensitive vaccines in the middle, and water bottles at the bottom. The temperature stays between 2 and 8 degrees.', b, 426)
b = T(400, 26, 'The vial monitor shows heat', 21, 700)
for i, (c, h, s, f) in enumerate([('#fdfcff', 'Use', 'Square is white', '#dff3e6'), ('#c9bfe0', 'Use first', 'Square is lighter|than the circle', '#fff1c9'), ('#8f7fb8', 'Throw away', 'Square and circle|are the same', '#fde3de'), ('#4a3a78', 'Throw away', 'Square is darker', '#fde3de')]):
    x = 12+i*197; b += B(x, 52, 184, 240, f, 12) + O(x+92, 130, 54, '#8f7fb8') + B(x+66, 104, 52, 52, c, 0, '#8f7fb8' if i != 2 else 'none', 1) + T(x+92, 212, h, 20, 700) + T(x+92, 254, s, 16)
b += T(400, 318, 'It does not show frost. A frozen vaccine can have a perfect white square.', 17, 700, '#a3261a')
save('pm12-vvm', 12, 'The vial monitor shows heat', 'Four circles with a square inside. White or lighter square: use. Same colour or darker square: throw away.', b, 338)
