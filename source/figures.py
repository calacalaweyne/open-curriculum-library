"""Original diagrams for NUR101. Run: python3 figures.py  (writes src/figures/*.svg)"""
import math, pathlib
OUT = pathlib.Path(__file__).parent/'src/figures'; OUT.mkdir(parents=True, exist_ok=True)
INK, SKY, NAVY, HOT, SOFT, SUN, MINT, SKIN = '#0b2340', '#2b7fd9', '#0b2a4d', '#ff7043', '#e3effc', '#ffd967', '#bfe6d6', '#a9744f'
def T(x, y, s, z=16, w=400, f=INK, a='middle', lh=1.25):
    ls = s.split('|'); y0 = y - (len(ls)-1)*z*lh/2 + z*.35
    return ''.join(f'<text x="{x:.0f}" y="{y0+i*z*lh:.1f}" font-size="{z}" font-weight="{w}" fill="{f}" text-anchor="{a}">{l.replace("&","&amp;")}</text>' for i, l in enumerate(ls))
def B(x, y, w, h, f=SOFT, r=10, s='none', sw=2): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def O(x, y, r, f=SKY, s='none', sw=2): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def L(*p, c=INK, w=3, arr=False, dash=''):
    pts = ' '.join(f'{p[i]:.1f},{p[i+1]:.1f}' for i in range(0, len(p), 2))
    return f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{" marker-end=%s" % chr(34)+"url(#a)"+chr(34) if arr else ""}{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def P(d, f): return f'<path d="{d}" fill="{f}"/>'
FIG = {}
def save(id, ch, title, alt, body, h=450):
    FIG[id] = (ch, title, alt)
    (OUT/f'{id}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {h}" width="800" height="{h}" font-family="Inter,Arial,sans-serif" role="img"><title>{title}</title><desc>{alt}</desc><defs><marker id="a" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs><rect width="800" height="{h}" fill="#fff"/>{body}</svg>')
def body(x, y, k=1, shirt=SKY, pants=NAVY):
    g = [L(-44,84,-62,152,-72,222, c=SKIN, w=22), L(44,84,62,152,72,222, c=SKIN, w=22), O(-74,234,13,SKIN), O(74,234,13,SKIN),
         L(-21,205,-24,292,-24,378, c=SKIN, w=30), L(21,205,24,292,24,378, c=SKIN, w=30), L(-24,388,-32,394, c=SKIN, w=18), L(24,388,32,394, c=SKIN, w=18),
         B(-11,48,22,28,SKIN,4), O(0,30,27,SKIN), P('M-52 82Q-46 68 -18 68H18Q46 68 52 82L56 112L42 116L40 180H-40L-42 116L-56 112Z', shirt), P('M-40 176H40L42 250H6L0 212L-6 250H-42Z', pants)]
    return f'<g transform="translate({x} {y}) scale({k})">{"".join(g)}</g>'

# 1 timeline
ev = [('7th century', 'Rufaida Al-Aslamiyya|treats the wounded'), ('1854–56', 'Nightingale and Seacole|serve in the Crimean War'), ('1860', 'Training school for|nurses opens in London'), ('1899', 'International Council|of Nurses founded'), ('1967', 'Cicely Saunders opens|a modern hospice'), ('2025', 'Nursing defined again|for today’s world')]
b = L(50, 225, 755, 225, c=SKY, w=8)
for i, (d, s) in enumerate(ev):
    x = 95+i*122; up = i % 2 == 0; y = 120 if up else 330
    b += L(x, 225, x, 165 if up else 285, w=2) + O(x, 225, 13, HOT if i == 5 else NAVY, '#fff', 3) + B(x-88, y-46, 176, 92, SOFT) + T(x, y-22, d, 20, 700) + T(x, y+16, s, 14)
save('01-history', 1, 'Nursing through time', 'Timeline of six events in nursing history from the 7th century to 2025. Spacing is not to scale.', b)
# 2 determinants
b = ''
for r, f, s, tc in [(215, '#d3e6fb', 'Peace, government, economy, climate', INK), (174, '#a9cff7', 'Living and working conditions', INK), (133, '#6faeee', 'Family and community', INK), (92, SKY, 'Behaviour', '#fff'), (54, NAVY, '', '#fff')]:
    b += O(250, 225, r, f)
b += T(250, 225, 'The|person', 17, 700, '#fff') + T(250, 151, 'Behaviour', 15, 700, '#fff') + T(250, 112, 'Family and community', 15, 700) + T(250, 71, 'Living conditions', 15, 700) + T(250, 30, 'Wider conditions', 15, 700)
for y, h, s in [(60, 'Wider conditions', 'Peace, government, economy,|climate, discrimination'), (150, 'Living conditions', 'Water, housing, food, education,|work, health services'), (240, 'Family and community', 'Support, customs, conflict'), (315, 'Behaviour', 'Food, activity, tobacco, handwashing'), (390, 'The person', 'Age, sex, inheritance')]:
    b += T(490, y-14, h, 17, 700, a='start') + T(490, y+18 if '|' in s else y+10, s, 15, a='start')
save('02-determinants', 2, 'What makes us healthy or ill', 'Five circles around a person: the person, behaviour, family and community, living conditions, and wider conditions.', b)
# 2 levels
b = ''; lv = [('Specialist hospital', 'Complex care, teaching'), ('District hospital', 'Emergencies, operations, inpatients'), ('Health centre', 'Outpatients, birth, immunisation'), ('Clinic or health post', 'Basic treatment, prevention'), ('Community', 'Health education, early referral')]
for i, (a, s) in enumerate(lv):
    y, w0, w1 = 30+i*78, 96+i*84, 180+i*84-10; f = [NAVY, '#1b5fae', SKY, '#8fc0f3', '#cfe4fb'][i]; c = '#fff' if i < 3 else INK
    b += P(f'M{310-w0/2} {y}H{310+w0/2}L{310+w1/2} {y+70}H{310-w1/2}Z', f) + T(310, y+36, a.replace(' ', '|', 1) if i == 0 else a, 16 if i else 14, 700, c) + (T(568, y+35, s, 14, a='start') if i < 3 else '')
b += T(568, 300, lv[3][1].replace(', ', ',|'), 14, a='start') + T(568, 378, lv[4][1].replace(', ', ',|'), 14, a='start')
b = b.replace('Emergencies, operations, inpatients', 'Emergencies, operations').replace('Outpatients, birth, immunisation', 'Birth, immunisation')
b += L(35, 400, 35, 45, arr=True) + T(35, 425, 'Refer', 14, 700)
save('02-levels', 2, 'Levels of a health system', 'Pyramid with community care at the wide base, then clinic, health centre, district hospital and specialist hospital at the top. An arrow shows referral upward.', b)
# 3 consent
b = P('M400 30L700 130H100Z', NAVY) + T(400, 95, 'Valid consent', 24, 700, '#fff')
for i, (h, s) in enumerate([('Capacity', 'Can understand,|remember, weigh|and decide'), ('Information', 'Knows what, why,|benefits, risks|and choices'), ('Free choice', 'No force,|threat or|deception')]):
    b += B(130+i*190, 145, 160, 210, [SKY, '#8fc0f3', SUN][i], 4) + T(210+i*190, 180, h, 19, 700, '#fff' if i == 0 else INK) + T(210+i*190, 265, s, 15, 400, '#fff' if i == 0 else INK)
b += B(90, 365, 620, 40, NAVY, 4) + T(400, 385, 'Remove one pillar and the consent falls', 16, 700, '#fff')
save('03-consent', 3, 'Three pillars of valid consent', 'A building whose roof is valid consent, held by three pillars: capacity, information and free choice.', b)
# 4 SBAR
b = ''
for i, (l, h, s, e) in enumerate([('S', 'Situation', 'Who and what now?', '“Bed 4. Oxygen has fallen to 88%.”'), ('B', 'Background', 'What came before?', '“Admitted yesterday with pneumonia.”'), ('A', 'Assessment', 'What do I find and think?', '“Breathing 30, pulse 118. Getting worse.”'), ('R', 'Recommendation', 'What do I need, and when?', '“Please come and see her now.”')]):
    y = 25+i*103; b += B(30, y, 740, 90, SOFT) + B(30, y, 90, 90, [SKY, '#1b5fae', NAVY, HOT][i]) + T(75, y+45, l, 44, 700, '#fff') + T(140, y+30, h, 19, 700, a='start') + T(140, y+58, s, 15, a='start') + T(395, y+45, e, 16, 600, a='start')
save('04-sbar', 4, 'SBAR: a clear report', 'Four rows for situation, background, assessment and recommendation, each with an example sentence.', b)
# 5 process
b = ''; st = [('Assess', 'Collect information'), ('Diagnose', 'Name the problem'), ('Plan', 'Set a goal'), ('Implement', 'Act safely'), ('Evaluate', 'Did it work?')]
for i, (h, s) in enumerate(st):
    a = -90+i*72; q = lambda d, r=158: (400+r*1.45*math.cos(math.radians(d)), 228+r*math.sin(math.radians(d)))
    pts = [v for d in range(a+24, a+50, 5) for v in q(d)]; b += L(*pts, arr=True, w=4)
for i, (h, s) in enumerate(st):
    x, y = q(-90+i*72); b += B(x-80, y-36, 160, 72, HOT if i == 0 else [SKY, '#1b5fae', NAVY, SKY, '#1b5fae'][i], 14) + T(x, y-10, h, 20, 700, INK if i == 0 else '#fff') + T(x, y+15, s, 14, 400, INK if i == 0 else '#fff')
b += T(400, 236, 'If the goal is not met,|or the patient changes,|assess again', 16, 600)
save('05-process', 5, 'The nursing process is a cycle', 'Circle of five steps: assess, diagnose, plan, implement, evaluate, then assess again.', b)
# 6 chain
b = ''; ch = [('Organism', 'Clean, treat'), ('Reservoir', 'Clean water,|clean ward'), ('Way out', 'Cover wounds|and coughs'), ('Route', 'CLEAN YOUR|HANDS'), ('Way in', 'Protect skin,|remove tubes'), ('Person at risk', 'Vaccinate,|feed well')]
q = lambda a, r: (400+r*1.55*math.cos(math.radians(a)), 226+r*math.sin(math.radians(a)))
b += f'<ellipse cx="400" cy="226" rx="194" ry="125" fill="none" stroke="{NAVY}" stroke-width="12"/>'
for i, (h, s) in enumerate(ch):
    x, y = q(-90+i*60, 125); f = HOT if i == 3 else SKY; b += B(x-68, y-24, 136, 48, f, 24, '#fff', 4) + T(x, y, h, 16, 700, INK if i == 3 else '#fff')
    ox, oy = [(400, 42), (655, 163), (655, 290), (400, 412), (145, 290), (145, 163)][i]
    if i in (0, 3): b += T(400, 48 if i == 0 else 407, s.replace('|', ' '), 15, 700 if i == 3 else 400)
    else: b += T(705 if i < 3 else 95, y, s, 15)
b += T(400, 226, 'Break one link|and infection stops', 20, 700)
save('06-chain', 6, 'Break the chain of infection', 'Ring of six links: organism, reservoir, way out, route, way in and person at risk, each with a way to break it. Hand cleaning breaks the route.', b)
# 6 moments
b = B(150, 60, 500, 290, SOFT, 16) + T(400, 40, 'Patient zone', 17, 700) + B(270, 150, 270, 86, '#fff', 12, '#8fa9c4') + B(280, 160, 58, 66, '#cfe4fb', 10) + O(322, 193, 25, SKIN) + B(350, 160, 180, 66, SKY, 18) + B(565, 200, 56, 96, '#c9a27e', 6) + T(593, 312, 'Table', 13)
b += O(445, 193, 12, SUN, INK, 2) + L(445, 193, 445, 130) + T(445, 118, 'Drip or wound', 13)
mm = [(75, 193, '1', 'Before|touching'), (375, 285, '2', 'Before clean|procedure'), (490, 285, '3', 'After body|fluid'), (725, 193, '4', 'After|touching'), (725, 330, '5', 'After touching|surroundings')]
for x, y, n, s in mm: b += O(x, y-8, 22, HOT) + T(x, y-8, n, 21, 700) + T(x, y+36, s, 14, 600)
b += L(105, 185, 255, 185, arr=True) + L(552, 185, 692, 185, arr=True) + L(625, 285, 695, 318, arr=True)
b += T(330, 392, '1 and 2 protect the patient.  3, 4 and 5 protect you, others and the ward.', 16, 600)
save('06-moments', 6, 'Five moments for hand hygiene', 'A patient in bed inside the patient zone, with the five WHO moments marked before and after contact.', b, 420)
# 7 levels of processing
b = ''
for i, (h, s, n, e, f) in enumerate([('Critical', 'Enters sterile tissue or blood', 'STERILISE', 'Surgical instruments, needles', HOT), ('Semi-critical', 'Touches moist membranes or broken skin', 'HIGH-LEVEL DISINFECTION at least', 'Vaginal speculum, airway equipment', SUN), ('Non-critical', 'Touches intact skin', 'CLEAN, disinfect when needed', 'Stethoscope, bed rail, cuff', MINT)]):
    y = 30+i*120; b += B(30, y, 740, 105, f) + T(55, y+32, h, 22, 700, a='start') + T(55, y+66, s, 15, a='start') + T(420, y+32, n, 16, 700, a='start') + T(420, y+66, e, 15, a='start')
b += B(30, 390, 740, 40, NAVY) + T(400, 410, 'Always clean first. Dirt protects organisms.', 17, 700, '#fff')
save('07-levels', 7, 'How clean must it be?', 'Three levels: critical items are sterilised, semi-critical items need high-level disinfection at least, and non-critical items are cleaned.', b)
# 7 sterile field
b = B(70, 50, 340, 340, '#cfe4fb', 4) + B(100, 80, 280, 280, '#fff', 2, SKY, 3) + T(240, 66, 'Outer 2.5 cm: not sterile', 14, 700) + T(240, 205, 'Sterile area', 20, 700) + T(240, 240, 'Sterile touches|only sterile', 15)
b += T(240, 415, 'You stand here', 15, 700)
b += T(470, 75, 'Open the pack in this order', 18, 700, a='start')
for i, s in enumerate(['Far flap, away from you', 'One side flap', 'Other side flap', 'Near flap last, toward you']): b += O(490, 122+i*52, 19, HOT) + T(490, 122+i*52, str(i+1), 18, 700) + T(522, 122+i*52, s, 16, a='start')
b += B(460, 330, 310, 76, SUN) + T(615, 368, 'When in doubt,|treat it as not sterile', 18, 700)
save('07-field', 7, 'The sterile field', 'Sterile cloth seen from above with a 2.5 centimetre outer border that is not sterile, and the order for opening flaps: far, sides, near.', b)
# 8 temperature
b = ''; tx = lambda t: 60+(t-34)*85
for a, z, f, s, c in [(34, 35, SKY, 'Below 35|Hypothermia', '#fff'), (35, 36.1, '#cfe4fb', 'Low', INK), (36.1, 37.3, MINT, 'Usual', INK), (37.3, 38, SUN, 'Raised', INK), (38, 40, '#ffab8a', '38 or above|Fever', INK), (40, 42, HOT, 'Above 40 and|confused: heat|stroke emergency', INK)]:
    b += B(tx(a), 150, (z-a)*85, 100, f, 0) + T(tx((a+z)/2), 200, s, 12 if z-a < 2 else 14, 700, c)
for t in range(34, 43): b += L(tx(t), 250, tx(t), 262, w=2) + T(tx(t), 280, str(t), 16, 600)
b += T(400, 312, 'Core or mouth temperature in °C, adults', 15) + T(400, 80, 'Read the number, then look at the person', 24, 700)
b += B(60, 345, 680, 62, SOFT) + T(400, 376, 'Newborn: below 35.5 or at 37.5 and above is a danger sign. Refer.', 16, 700)
save('08-temperature', 8, 'Reading a temperature', 'Scale from 34 to 42 degrees Celsius showing hypothermia, usual, raised, fever and heat stroke ranges for adults, with newborn danger signs.', b)
# 8 pulse
b = body(300, 25, 1.0)
for x, y, s in [(12, 58, 'Carotid: collapse in adults'), (18, 122, 'Apical: irregular pulse'), (55, 146, 'Brachial: blood pressure, infants'), (76, 214, 'Radial: routine'), (20, 206, 'Femoral: shock, collapse'), (24, 294, 'Popliteal: behind the knee'), (15, 372, 'Posterior tibial: inner ankle'), (30, 392, 'Dorsalis pedis: top of foot')]:
    i = len([1 for _ in range(b.count('<!--p-->'))]); ly = 45+i*50; b += '<!--p-->' + L(300+x, 25+y, 455, ly, w=1.5, c='#5b7594') + O(300+x, 25+y, 8, HOT, '#fff', 2) + T(465, ly, s, 16, 600, a='start')
b += T(110, 80, 'Use your fingers,|not your thumb', 17, 700) + T(110, 180, 'Count for|60 seconds', 17, 700) + T(110, 290, 'Note rate,|rhythm and|strength', 17, 700)
save('08-pulse', 8, 'Where to feel the pulse', 'Front view of a clothed adult with eight pulse sites marked and labelled.', b)
# 9 blood pressure
b = T(400, 32, 'As air leaves the cuff, listen', 22, 700) + L(90, 60, 90, 360, w=3) + L(90, 360, 760, 360, w=3) + T(90, 46, 'mmHg', 14, 600)
yy = lambda p: 360-(p-40)*1.9; xx = lambda p: 110+(170-p)*4.9
for p in (60, 80, 100, 120, 140, 160): b += T(72, yy(p), str(p), 13)
b += P(f'M{xx(120)} {yy(120)}L{xx(80)} {yy(80)}V360H{xx(120)}Z', '#ffd3c4') + L(xx(170), yy(170)-0, xx(45), yy(45), c=SKY, w=5)
for p, h, s in [(120, 'First clear sound', 'SYSTOLIC 120'), (80, 'Sound disappears', 'DIASTOLIC 80')]: b += L(xx(p), yy(p), xx(p), 360, w=2, dash='5 5') + O(xx(p), yy(p), 9, HOT, '#fff', 3) + T(xx(p)+16, yy(p)-26, h+'|'+s, 15, 700, a='start')
b += T(200, 335, 'Silent', 16) + T((xx(120)+xx(80))/2, 335, 'Tapping sounds', 16, 700) + T(650, 335, 'Silent', 16) + T(425, 390, 'Release air at about 2 mmHg each second', 16, 600)
save('09-pressure', 9, 'Hearing the blood pressure', 'Graph of cuff pressure falling. Sounds begin at the systolic pressure, here 120, and disappear at the diastolic pressure, here 80.', b, 420)
# 10 cheese
b = ''; holes = [('Lighting', [(0, -70), (22, 20)]), ('Dry floor', [(-18, -20), (0, 60)]), ('Stick in|reach', [(12, -80), (-14, 70)]), ('Easy to|call', [(-14, -62), (18, 72)])]
for i, (s, hs) in enumerate(holes):
    x = 200+i*130; b += B(x-42, 80, 84, 250, SUN, 14, '#d9ac2b') + ''.join(O(x+dx, 205+dy, 14, '#fff', '#d9ac2b') for dx, dy in hs) + O(x, 205, 16, '#fff', '#d9ac2b') + T(x, 358, s, 15, 600)
b += L(60, 205, 672, 205, c=HOT, w=6) + P('M668 192L694 205L668 218Z', HOT) + T(75, 175, 'Danger', 17, 700) + T(742, 205, 'FALL', 20, 700) + T(400, 40, 'Harm happens when the holes line up', 22, 700) + T(400, 410, 'Close any one hole and the patient is safe', 18, 700)
save('10-cheese', 10, 'Why accidents happen', 'Four slices of cheese stand for safety barriers. An arrow passes through holes that line up and ends in a fall.', b)
# 11 angles
b = L(90, 380, 720, 380, c='#8fa9c4', w=10)
for a, s, f in [(0, 'Flat (supine)', '#8fa9c4'), (30, 'Semi-Fowler’s|15–45°', SKY), (55, 'Fowler’s|45–60°', NAVY), (80, 'High Fowler’s|60–90°', HOT)]:
    r = 270; x, y = 480-r*math.cos(math.radians(a)), 370-r*math.sin(math.radians(a)); b += L(480, 370, x, y, c=f, w=12)
    k = 1.17; b += T(480-r*k*math.cos(math.radians(a))-(45 if 0 < a < 60 else 0), (352 if a == 0 else 370-r*k*math.sin(math.radians(a))-(10 if a == 80 else 0)), s, 16, 700) if a else T(155, 408, s, 16, 700)
b += T(610, 160, 'Breathless?|Sit the person up', 20, 700) + T(610, 250, 'Meals: as near|to 90° as possible', 16) + T(610, 320, 'Tube feeding: 30–45°', 16)
save('11-angles', 11, 'Head-of-bed positions', 'Side view of a bed showing the back section flat, at 30, 55 and 80 degrees with position names.', b, 430)
# 11 pressure points
def lying(y): return B(110, y+34, 590, 26, '#cfe4fb', 6) + O(165, y+6, 28, SKIN) + L(200, y+12, 400, y+12, c=SKY, w=44) + L(400, y+14, 470, y+14, c=NAVY, w=40) + L(470, y+18, 640, y+18, c=SKIN, w=24) + L(645, y+22, 645, y-6, c=SKIN, w=18)
b = T(400, 28, 'Check these places at every turn', 22, 700) + lying(130)
for x, s in [(165, 'Back|of head'), (245, 'Shoulder|blades'), (330, 'Elbows,|spine'), (440, 'Tail|bone'), (645, 'Heels')]: b += O(x, 163, 10, HOT, '#fff', 2) + L(x, 176, x, 212, w=2) + T(x, 236, s, 15, 700)
b += T(60, 140, 'On the|back', 16, 700)
for i, (h, s) in enumerate([('On the side', 'Ear, shoulder, hip,|knees, ankles'), ('Sitting', 'Sitting bones,|tail bone, heels'), ('Under equipment', 'Tubing, casts,|masks')]): b += B(30+i*250, 290, 240, 110, SOFT) + T(150+i*250, 318, h, 17, 700) + T(150+i*250, 362, s, 15)
save('11-pressure', 11, 'Where pressure injury begins', 'Person lying on the back with pressure points marked at the back of head, shoulder blades, elbows and spine, tail bone and heels, and lists for side-lying, sitting and equipment.', b, 420)
# 12 bath
b = body(230, 20)
for n, x, y in [(1, -9, 24), (2, 4, 58), (3, 66, 170), (4, 0, 120), (5, 24, 330)]: b += O(230+x, 20+y, 13, HOT, '#fff', 2) + T(230+x, 20+y, str(n), 14, 700)
b += T(430, 38, 'Clean to less clean', 22, 700, a='start')
for i, s in enumerate(['Eyes: water only, inner corner to outer', 'Face, ears and neck', 'Arms, armpits and hands', 'Chest and abdomen, skin folds', 'Legs and feet, between the toes', 'New water: back, then buttocks', 'New water and cloth, gloves: genital area']): b += O(445, 88+i*46, 16, HOT if i < 5 else SUN) + T(445, 88+i*46, str(i+1), 16, 700) + T(472, 88+i*46, s, 15, 600, a='start')
b += T(600, 418, 'Uncover one part at a time', 16, 700)
save('12-bath', 12, 'Order of a bed bath', 'Clothed figure with numbers for the first five steps of a bed bath, and a list of seven steps from clean to less clean areas.', b)
# 13 fluid
b = T(400, 30, 'Balance = input − output', 24, 700) + L(90, 340, 560, 340, w=3); s0 = 340; k = .2
for x, items in [(150, [('Tea 200', 200, SKY), ('Water 250', 250, '#6faeee'), ('Soup 300', 300, '#a9cff7'), ('Infusion 500', 500, NAVY)]), (380, [('Urine 450', 450, SUN), ('Vomit 150', 150, HOT)])]:
    y = s0
    for s, v, f in items: y -= v*k; b += B(x, y, 130, v*k, f, 0) + T(x+65, y+v*k/2, s, 14, 700, '#fff' if f in (NAVY, SKY) else INK)
    b += T(x+65, y-16, f'{sum(v for _, v, _ in items):,} mL', 18, 700)
b += T(215, 362, 'Input', 17, 700) + T(445, 362, 'Output', 17, 700) + B(585, 130, 190, 170, SOFT) + T(680, 170, '1,250 − 600', 18) + T(680, 212, '+650 mL', 30, 700) + T(680, 262, 'Sweat and breath|are not counted', 14)
save('13-fluid', 13, 'Fluid balance', 'Stacked bars: input of 1,250 millilitres and output of 600 millilitres give a balance of plus 650 millilitres.', b, 390)
# basic life support
b = ''; st = [('1', 'Danger', 'Look around.|Is it safe?', SOFT, INK), ('2', 'Response', 'Shake and shout', SOFT, INK), ('3', 'Call', 'Shout for help. Phone.|Send for the defibrillator', SUN, INK), ('4', 'Breathing', 'Look, listen, feel:|10 seconds at most', SOFT, INK), ('5', 'Compress', '30 in the centre|of the chest', HOT, '#2b0b00'), ('6', 'Breathe', '2 breaths,|if trained', SKY, '#fff'), ('7', 'Shock', 'Switch it on.|Follow the voice', NAVY, '#fff')]
for i, (n, h, s, f, c) in enumerate(st):
    if i < 4: x, y = 105+i*197, 120
    else: x, y = 203+(i-4)*197, 325
    b += B(x-90, y-62, 180, 124, f, 14) + O(x-66, y-38, 15, '#fff', INK, 2) + T(x-66, y-38, n, 16, 700) + T(x+10, y-36, h, 19, 700, c) + T(x, y+18, s, 14.5, 400, c)
    if i < 3: b += L(x+92, y, x+103, y, w=3, arr=True)
b += L(696, 184, 696, 216, 203, 216, 203, 260, w=3, arr=True) + T(450, 202, 'Not breathing normally? Gasping is not breathing', 16, 700)
b += L(295, 312, 304, 312, w=3, arr=True) + L(304, 340, 295, 340, w=3, arr=True) + L(492, 325, 503, 325, w=3, arr=True)
b += T(400, 30, 'Adult who has collapsed', 24, 700) + T(400, 422, 'Press 5 to 6 cm deep, 100 to 120 times a minute. Let the chest rise. Keep pauses short.', 16, 600)
save('bls-sequence', 0, 'Basic life support for an adult', 'Seven steps: danger, response, call, breathing, 30 compressions, 2 breaths, and shock when the defibrillator arrives.', b, 450)
for _f in sorted(pathlib.Path(__file__).parent.glob('figures_*.py')): exec(_f.read_text())      # one file for the drawings of each course
if __name__ == '__main__': print(len(FIG), 'figures')
