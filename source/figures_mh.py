"""Own diagrams for NUR301. Loaded by figures.py."""
M1, M2, M3 = '#fff6da', '#ffe3dc', '#ece6fb'
M_C = [SOFT, M1, MINT, M2, M3, SOFT, M1, MINT, M2]
def m_p(d, f='none', c=INK, w=3, arr=False, dash=''): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' + (' marker-end="url(#a)"' if arr else '') + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def m_e(x, y, a, b_, f='none', s=INK, w=3, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b_}" fill="{f}" stroke="{s}" stroke-width="{w}"' + (f' transform="rotate({rot} {x} {y})"' if rot else '') + '/>'
def m_n(x, y, n, f=NAVY): return O(x, y, 19, f) + T(x, y, str(n), 20, 700, '#fff')
def m_cards(items, cols=2, h=100, top=14, gap=14, z=18, num=False, fills=None):
    w = (760-(cols-1)*gap)/cols; b = ''
    for i, (a, s) in enumerate(items):
        x, y = 20+(i % cols)*(w+gap), top+(i//cols)*(h+gap)
        b += B(x, y, w, h, (fills or M_C)[i % 9], 12, INK, 2) + T(x+w/2+(14 if num else 0), y+27, a, 20, 700) + T(x+w/2, y+(h+42)/2, s, z)
        if num: b += m_n(x+27, y+27, i+1)
    return b, top+((len(items)+cols-1)//cols)*(h+gap)
def m_rows(items, h=58, top=14, lw=220, gap=8, z=18, num=False, fills=None, hf=NAVY):
    b = ''
    for i, (a, s) in enumerate(items):
        y = top+i*(h+gap); b += B(20, y, 760, h, (fills or M_C)[i % 9], 10) + B(20, y, lw, h, hf, 10) + T(20+lw/2, y+h/2, (f'{i+1}. ' if num else '')+a, 19, 700, '#fff') + T(38+lw, y+h/2, s, z, a='start')
    return b, top+len(items)*(h+gap)
def m_flow(items, y=20, h=120, z=17, fills=None):
    n = len(items); w = (760-(n-1)*26)/n; b = ''
    for i, (a, s) in enumerate(items):
        x = 20+i*(w+26); b += B(x, y, w, h, (fills or M_C)[i % 9], 12, INK, 2) + T(x+w/2, y+26, a, 20, 700) + T(x+w/2, y+(h+42)/2, s, z)
        if i < n-1: b += L(x+w+3, y+h/2, x+w+22, y+h/2, w=4, arr=True)
    return b
def m_fact(y, s, h=46): return B(20, y, 760, h, NAVY, 10) + T(400, y+h/2, s, 20, 700, '#fff')

# 1
b = T(400, 22, 'Maternal deaths for each 100,000 live births', 21, 700)
for i, (n, v, f) in enumerate([('Low-income countries', 346, HOT), ('World', 197, SKY), ('Goal for 2030', 70, SUN), ('High-income countries', 10, '#4fae8b')]):
    y = 48+i*58; b += T(218, y+22, n, 19, 700 if i < 2 else 400, a='end') + B(232, y, v*1.2, 44, f, 6) + T(232+v*1.2+14, y+22, ('below ' if i == 2 else 'about ' if i in (0, 3) else '')+str(v), 21, 700, a='start')
b += m_fact(290, 'More than 700 women die each day. Most of them could live.') + T(400, 358, 'Source: WHO, 2025 (numbers of 2023)', 17)
save('mh01-numbers', 1, 'How far apart the numbers are', 'Bars show maternal deaths for each 100,000 live births: low-income countries about 346, world 197, the goal for 2030 below 70, high-income countries about 10. More than 700 women die each day.', b, 376)
b = m_flow([('1. Deciding', 'Sign not known,|the one who|decides is away'), ('2. Reaching', 'Distance, road,|no vehicle,|cost'), ('3. Receiving', 'Fee first,|no blood,|no staff')], 14, 140, 19, [M1, SOFT, M2]) + m_flow([('What helps', 'Teach danger|signs, agree|in advance'), ('What helps', 'Driver, money,|waiting home'), ('What helps', 'Treat first,|full box, drills')], 200, 124, 19, [MINT]*9).replace('marker-end="url(#a)"', 'stroke-opacity="0"')
b += ''.join(L(x, 156, x, 192, w=4, arr=True) for x in (138, 400, 662)) + m_fact(340, 'The third delay belongs to us.')
save('mh01-delays', 1, 'Three delays, and what helps', 'Three boxes in a row. Deciding: the sign is not known or the one who decides is away. Reaching: distance, road, no vehicle, cost. Receiving: fee first, no blood, no staff. Under each box stands what helps.', b, 402)
# 2 pelvis
b = ''
for i, (n, a, c, s1, s2, t) in enumerate([('Inlet', 104, 74, '13', '11', 'widest from|side to side'), ('Cavity', 90, 88, '12', '12', 'round'), ('Outlet', 74, 104, '11', '13', 'widest from|front to back')]):
    x = 140+i*260; b += T(x, 24, n, 24, 700) + m_e(x, 160, a, c, SOFT, NAVY, 8) + T(x, 300, t, 20, 700) + L(x-a+10, 160, x+a-10, 160, w=3, c=HOT) + L(x, 160-c+10, x, 160+c-10, w=3, c=SKY) + B(x-a/2-30, 164, 60, 28, '#fff', 6) + T(x-a/2, 178, s1+' cm', 18, 700, '#b83a12') + B(x+6, 108, 60, 28, '#fff', 6) + T(x+36, 122, s2+' cm', 18, 700, '#155a9c')
    if i < 2: b += L(x+112, 160, x+146, 160, w=5, arr=True)
b += T(140, 58, 'back', 17) + T(140, 262, 'front', 17) + m_fact(334, 'So the head enters looking to the side and must turn.')
save('mh02-pelvis', 2, 'Three levels of the pelvis', 'Three ovals seen from above. The inlet is 13 cm from side to side and 11 cm from front to back. The cavity is round, 12 by 12 cm. The outlet is 11 cm from side to side and 13 cm from front to back. The head enters looking to the side and must turn.', b, 396)
b = ''
for i in range(28):
    a_ = -math.pi/2 + i*2*math.pi/28; f = HOT if i < 5 else ('#4fae8b' if 8 <= i <= 13 else SOFT)
    b += O(230+158*math.cos(a_), 196+158*math.sin(a_), 17, f, INK, 2) + T(230+158*math.cos(a_), 196+158*math.sin(a_), str(i+1), 16, 700, '#fff' if f in (HOT,) else INK)
b += T(230, 170, 'A cycle of|28 days', 24, 700) + T(230, 232, 'ovulation about|day 14', 18)
for y, f, h, s in [(30, HOT, 'Bleeding', 'day 1 is the first day of blood'), (110, '#4fae8b', 'Fertile days', 'five days before the egg|leaves, and that day'), (204, SOFT, 'Other days', 'the second half is fixed:|about 14 days')]: b += O(446, y+14, 14, f, INK, 2) + T(472, y+14, h, 21, 700, a='start') + T(472, y+(42 if '|' not in s else 52), s, 18, a='start')
b += B(430, 296, 350, 84, NAVY, 10) + T(605, 338, 'Count backwards:|35-day cycle − 14 = about day 21', 20, 700, '#fff')
save('mh02-cycle', 2, 'A cycle in 28 beads', 'A ring of 28 beads. Beads 1 to 5 are bleeding. Beads 9 to 14 are the fertile days. The second half has about 14 days. For a cycle of 35 days, ovulation is at about day 21.', b, 396)
# 3
b, y = m_cards([('Nausea', 'dry snack before getting up;|ginger'), ('Heartburn', 'small meals, sit up,|head of the bed higher'), ('Constipation', 'water, fruit, fibre,|walking'), ('Leg cramps', 'stretch the calf,|toes up'), ('Back pain', 'exercise, belt,|pillow between the knees'), ('Swollen feet', 'legs up; first measure|the blood pressure')], 2, 98, z=19)
save('mh03-comfort', 3, 'Small help for common problems', 'Six cards. Nausea: dry snack, ginger. Heartburn: small meals, sit up. Constipation: water, fruit, fibre, walking. Leg cramps: stretch the calf. Back pain: exercise, belt, pillow. Swollen feet: legs up, but first measure the blood pressure.', b, y)
b = m_flow([('Last period', '3 June 2026'), ('+ 7 days', '10 June'), ('− 3 months', '10 March 2027'), ('Longer cycle', '35 days: + 7')], 14, 96, 19) + L(400, 112, 400, 140, w=4, arr=True) + B(180, 148, 440, 54, HOT, 12) + T(400, 175, 'Expected: about 17 March 2027', 23, 700)
b += T(400, 230, 'How exact is each method?', 21, 700)
for i, (n, w_, f, s) in enumerate([('Early ultrasound', 60, '#4fae8b', 'best, before 24 weeks'), ('Last period', 100, SKY, 'good, if she is sure'), ('Height of uterus', 230, SUN, 'rough: ± 2 to 3 weeks or more'), ('Late ultrasound', 250, HOT, 'poor: ± 3 weeks')]): y = 252+i*42; b += T(200, y+16, n, 19, 700, a='end') + B(216, y, w_, 32, f, 6) + T(230+w_, y+16, s, 18, a='start')
save('mh03-dates', 3, 'Dating a pregnancy', 'Last period 3 June 2026, plus 7 days is 10 June, minus 3 months is 10 March 2027, plus 7 days for a cycle of 35 days is 17 March 2027. Below, bars show the possible error: early ultrasound smallest, then last period, height of the uterus and late ultrasound.', b, 426)
# 4
b, y = m_cards([('Herself', 'age, home, work,|who decides'), ('This pregnancy', 'last period, bleeding,|movements'), ('Earlier ones', 'one by one: bleeding,|fits, operation, alive?'), ('Health', 'illness, medicines,|allergies, vaccines'), ('Private', 'cutting, mood,|safety at home'), ('Her wishes', '“What was good, and|what was bad?”')], 3, 112, z=18)
save('mh04-history', 4, 'Six parts of the history', 'Six cards: herself, this pregnancy, earlier pregnancies one by one, health, private questions about cutting, mood and safety, and her wishes.', b+m_fact(y+2, 'The past predicts the next: bleeding, fits and operations return.'), y+62)
b = m_p('M250 20Q160 60 170 150Q180 330 250 392', 'none', SKIN, 6) + m_p('M550 20Q640 60 630 150Q620 330 550 392', 'none', SKIN, 6) + O(400, 206, 6, INK) + m_p('M340 382Q400 400 460 382', 'none', INK, 5)
for w_, y, c in [(12, 356, '#4fae8b'), (20, 214, SKY), (28, 158, HOT), (36, 52, NAVY), (40, 84, '#8a5cc7')]: b += m_p(f'M{400-(382-y)*.42:.0f} 382Q{400-(382-y)*.5:.0f} {y} 400 {y}Q{400+(382-y)*.5:.0f} {y} {400+(382-y)*.42:.0f} 382', 'none', c, 4) + L(404, y, 660, y, w=2, c=c, dash='6 6') + T(668, y, f'{w_} weeks', 20, 700, a='start')
b += T(90, 206, 'navel', 18, 700) + L(122, 206, 388, 206, w=1.5) + T(90, 382, 'pubic bone', 18, 700) + L(140, 382, 334, 382, w=1.5) + T(90, 50, 'below the|breastbone', 18, 700) + L(140, 50, 390, 50, w=1.5)
save('mh04-abdomen', 4, 'How high is the uterus?', 'The belly with lines for the top of the uterus: 12 weeks just above the pubic bone, 20 weeks near the navel, 28 weeks between navel and breastbone, 36 weeks below the breastbone, 40 weeks a little lower again.', b, 416)
b, y = m_cards([('Blood', 'haemoglobin,|blood group and Rh'), ('Three together', 'HIV, syphilis,|hepatitis B'), ('Urine', 'protein each time,|infection at the start'), ('Sugar', 'by national plan,|often 24–28 weeks'), ('Scan', 'one before|24 weeks'), ('If needed', 'malaria with fever,|TB with cough')], 3, 106, z=18)
save('mh04-tests', 4, 'The tests at a glance', 'Six cards: blood for haemoglobin and group; HIV, syphilis and hepatitis B together; urine for protein each time and infection at the start; sugar by national plan; one scan before 24 weeks; malaria and TB tests if needed.', b+m_fact(y+2, 'A test helps only when the result leads to treatment.'), y+62)
b, y = m_rows([('Now', 'bleeding, fits, 160/110, strong pain, no movements,|wants to die, or is in danger at home'), ('Within days', 'earlier caesarean, stillbirth or eclampsia, twins,|diabetes, heart disease, HIV, very young'), ('Routine', 'no finding, with a birth plan and danger signs|all the same')], 82, 14, 170, 12, 19, fills=[M2, M1, MINT])
save('mh04-triage', 4, 'Now, within days, or routine', 'Three rows. Now: bleeding, fits, pressure 160/110, strong pain, no movements, wants to die or is in danger at home. Within days: earlier caesarean, stillbirth or eclampsia, twins, diabetes, heart disease, HIV, very young. Routine: no finding, but with a birth plan and danger signs.', b, y)
# 5
b = m_flow([('In the bag', 'Iron and folic acid|given'), ('In the mouth', 'water or orange,|same hour each day'), ('In the blood', 'haemoglobin|rises')], 14, 100, 19, [M1, SOFT, MINT])
c, y = m_rows([('Black stool', 'good: it shows that she takes it'), ('Stomach hurts', 'at bedtime, or with a little food'), ('Tea, coffee, milk', 'not together with iron'), ('Calcium', 'some hours apart from iron'), ('Small children', 'keep it high: iron can kill a child')], 48, 132, 210)
save('mh05-supplement', 5, 'From the bag to the blood', 'Three steps: in the bag, in the mouth, in the blood. Five rows: black stool is good, take it at bedtime if the stomach hurts, no tea, coffee or milk with it, calcium some hours apart, keep it away from children.', b+c, y+4)
b = L(60, 150, 770, 150, w=5, arr=True)
for i, (x, t, s) in enumerate([(90, 'now', 'not yet'), (235, '4 weeks|later', '1–3 years'), (390, '6 months|later', '5 years'), (545, '1 year|later', '10 years'), (695, '1 year|later', 'childbearing|years')]): b += O(x, 150, 30, [SUN, SKY, '#4fae8b', HOT, NAVY][i], INK, 2) + T(x, 150, str(i+1), 26, 700, '#fff' if i == 4 else INK) + T(x, 82, t, 19, 700) + T(x, 216, s, 19)
b += T(400, 28, 'Dose, and the shortest time after the dose before', 19) + T(400, 256, 'protects for about', 18) + m_fact(280, 'Dose 2 at least 2 weeks before the birth')
save('mh05-tetanus', 5, 'Five tetanus doses', 'A line with five doses: 1 now, 2 four weeks later, 3 six months later, 4 one year later, 5 one year later. Protection grows from none to 1 to 3 years, 5 years, 10 years and all childbearing years. Dose 2 is given at least 2 weeks before the birth.', b, 342)
b = B(290, 130, 220, 110, HOT, 16, INK, 2) + T(400, 185, 'A quiet day|for a wild night', 22, 700)
for i, (h, s) in enumerate([('Where?', 'which hospital'), ('How?', 'driver, day and night'), ('Money', 'in a known place'), ('Who decides?', 'agreed today'), ('With whom?', 'companion'), ('Blood', 'two possible donors'), ('Children', 'a neighbour'), ('Bag', 'card, cloths, cap')]):
    x, y = [(20, 14), (283, 14), (546, 14), (20, 144), (546, 144), (20, 274), (283, 274), (546, 274)][i]; b += B(x, y, 234, 84, M_C[i], 12, INK, 2) + T(x+117, y+27, h, 20, 700) + T(x+117, y+58, s, 18)
save('mh05-plan', 5, 'Eight parts of a birth plan', 'In the middle: a quiet day for a wild night. Around it: where, how to get there by day and night, money, who decides, companion, blood donors, who stays with the children, and the bag.', b, 372)
b, y = m_cards([('Head', 'strong headache, fits'), ('Eyes', 'sees lights'), ('Breath', 'short of breath at rest'), ('Face and hands', 'swollen'), ('Belly', 'strong pain that stays'), ('Baby', 'moves less, or not at all'), ('Down', 'blood or water'), ('Whole body', 'fever and weak')], h=84)
save('mh05-danger', 5, 'The body is the list', 'Eight cards of danger signs from head to foot: strong headache and fits, sees lights, short of breath at rest, swollen face and hands, strong belly pain, baby moves less, blood or water from below, fever.', b, y)
# 6
b = ''
for i, (h, s, w_, f) in enumerate([('First stage, latent', 'up to 5 cm|no fixed length', 200, M1), ('First stage, active', '5 to 10 cm|up to 12 h, later 10 h', 230, SOFT), ('Second', 'to the birth|up to 3 h, later 2 h', 180, MINT), ('Third', 'placenta|30 min', 120, M2)]):
    x = 20+[0, 210, 450, 640][i]; b += B(x, 90, w_, 120, f, 12, INK, 2) + T(x+w_/2, 118, h, 19, 700) + T(x+w_/2, 164, s, 18)
for x, r in [(60, 5), (150, 13), (232, 19), (430, 38)]: b += O(x, 44, r, '#fff', HOT, 6)
b += T(500, 44, 'cervix opens', 18, a='start') + L(20, 232, 780, 232, w=4, arr=True) + m_fact(250, 'Then two hours of close watching: the most dangerous time for bleeding') + T(400, 318, 'Usual longest times. Source: WHO, 2018', 17)
save('mh06-stages', 6, 'The stages of labour', 'Four boxes: latent first stage up to 5 cm without fixed length; active first stage 5 to 10 cm, usually up to 12 hours in a first and 10 hours in a later labour; second stage up to 3 or 2 hours; third stage up to 30 minutes. Then two hours of close watching.', b, 336)
b, y = m_cards([('A companion', 'whom she chooses'), ('Move', 'walk, sit, kneel, lean'), ('Drink and eat', 'as she wishes'), ('Touch', 'sacrum, back, warm pack'), ('Breath and voice', 'long breath out,|one calm person'), ('Bladder', 'every two hours')], 3, 100, z=18)
save('mh06-support', 6, 'Six kinds of support', 'Six cards: a companion whom she chooses, movement, drink and food, touch, breath and voice, an empty bladder every two hours.', b+m_fact(y+2, '26 trials: more normal births, 25% fewer caesarean sections'), y+62)
# 7
b = B(200, 12, 400, 404, '#fff', 6, INK, 3); y = 22
for i, (s, h, f) in enumerate([('1. Woman and start', 34, M1), ('2. Supportive care', 50, MINT), ('3. Baby', 66, SOFT), ('4. Woman', 56, M1), ('5. Progress', 78, M2), ('6. Medicines', 34, SOFT), ('7. Decisions together', 44, M3)]):
    b += B(208, y, 384, h, f, 4) + T(220, y+h/2, s, 19, 700, a='start') + (B(446, y+4, 50, h-8, '#ffb59c', 3) if 0 < i < 5 else '') + (''.join(L(506+k*20, y+4, 506+k*20, y+h-4, w=1.2) for k in range(5)) if 0 < i < 5 else ''); y += h+4
b += T(100, 70, 'New: companion,|drink, pain relief,|position', 18, 700) + T(100, 270, 'New: a time|limit for each|centimetre', 18, 700) + T(700, 120, 'Alert column:|does the value|stand here?|Circle it.', 18, 700) + L(630, 120, 502, 120, w=2.5, arr=True, c=INK) + T(700, 378, 'What, who,|when again?', 18, 700) + L(640, 378, 598, 384, w=2.5, arr=True) + L(168, 80, 204, 88, w=2.5, arr=True) + L(160, 270, 204, 270, w=2.5, arr=True)
save('mh07-lcg', 7, 'The Labour Care Guide in seven parts', 'A sheet with seven parts: woman and start, supportive care, baby, woman, progress, medicines, decisions together. A column named Alert stands beside parts 2 to 5. New are supportive care and a time limit for each centimetre.', b, 430)
b = ''
for x, n, r in [(200, 'First stage', [('Baby’s heart', '30 min', HOT), ('Contractions', '30 min', SKY), ('Support', '1 hour', '#4fae8b'), ('Pulse, pressure', '4 hours', SUN), ('Cervix', '4 hours', M3)]), (600, 'Second stage', [('Baby’s heart', '5 min', HOT), ('Contractions', '15 min', SKY), ('Support', '15 min or so', '#4fae8b')])]:
    b += T(x, 24, n, 24, 700)
    for i, (h, s, f) in enumerate(r): b += B(x-180, 48+i*56, 360, 46, '#fff', 10, INK, 2) + O(x-154, 71+i*56, 13, f, INK, 2) + T(x-130, 71+i*56, h, 20, a='start') + T(x+166, 71+i*56, s, 21, 700, a='end')
b += B(420, 224, 360, 96, NAVY, 10) + T(600, 272, 'One alert value?|Check more often.', 22, 700, '#fff')
save('mh07-clock', 7, 'How often?', 'First stage: heart of the baby and contractions every 30 minutes, support every hour, pulse and pressure every 4 hours, cervix every 4 hours. Second stage: heart every 5 minutes, contractions every 15 minutes, support about every 15 minutes. One alert value: check more often.', b, 338)
b = ''
for i, (h, s, d, c) in enumerate([('Early', 'slows with the contraction,|back when it ends', 'M0 20H60Q105 78 150 20H220', '#4fae8b'), ('Variable', 'sharp, at different moments:|cord pressed', 'M0 20H40L58 76L74 20H140L152 70L170 20H220', '#d99a00'), ('Late', 'begins after the top, comes|back slowly: lacks oxygen', 'M0 20H104Q150 78 200 22L220 20', '#d23c12')]):
    x = 20+i*260; b += B(x, 12, 240, 276, ['#eef9f4', M1, M2][i], 12, INK, 2) + T(x+120, 40, h, 23, 700) + f'<g transform="translate({x+10} 62)">{m_p(d, "none", c, 5)}</g>' + m_p(f'M{x+10} 214H{x+66}Q{x+115} 130 {x+164} 214H{x+230}', '#d8dee8', INK, 3) + L(x+115, 78, x+115, 210, w=1.5, dash='5 5') + T(x+120, 256, s, 17)
b += T(400, 310, 'upper line: heart of the baby · lower line: contraction', 18) + m_fact(330, 'Late: call, left side, stop oxytocin, look for the cause')
save('mh07-heart', 7, 'Three ways of slowing', 'Three panels, each with the heart of the baby above and a contraction below. Early: slows with the contraction. Variable: sharp falls at different moments. Late: begins after the top of the contraction and recovers slowly; the baby lacks oxygen.', b, 392)
b = ''
for i, (h, s) in enumerate([('Assess', 'woman, baby,|progress'), ('Record', 'at once,|real time'), ('Check', 'alert column:|circle'), ('Plan', 'what, who,|when again')]):
    x, y = [(290, 12), (546, 140), (290, 268), (34, 140)][i]; b += B(x, y, 220, 104, M_C[i], 14, INK, 2) + T(x+110, y+28, h, 23, 700) + T(x+110, y+70, s, 19)
b += m_p('M520 60Q640 70 654 128', arr=True, w=5) + m_p('M656 254Q650 320 522 324', arr=True, w=5) + m_p('M280 324Q160 320 146 256', arr=True, w=5) + m_p('M144 130Q160 70 278 62', arr=True, w=5) + T(400, 192, 'with her', 24, 700)
save('mh07-cycle', 7, 'Assess, record, check, plan', 'Four boxes in a circle around the words with her: assess woman, baby and progress; record at once; check the alert column and circle; plan what, who and when again.', b, 386)
# 8
b, y = m_cards([('On the side', 'rest, slow birth'), ('Hands and knees', 'back pain,|baby back to back'), ('Kneeling, leaning', 'on the bed or|the companion'), ('Squatting', 'more room|at the outlet'), ('Half sitting', 'if she likes it'), ('Flat on the back', 'only if she wants|it, never as a rule')], 3, 108, z=18, fills=[MINT]*5+[M2]*4)
save('mh08-positions', 8, 'She chooses the position', 'Six cards: on the side, hands and knees, kneeling and leaning, squatting, half sitting; flat on the back only if she wants it, never as a rule.', b, y)
b = B(20, 12, 370, 300, M1, 14, INK, 2) + B(410, 12, 370, 300, MINT, 14, INK, 2) + T(205, 40, 'For the mother', 23, 700) + T(595, 40, 'For the baby', 23, 700)
for i, s in enumerate(['gloves, sterile set', 'medicine for the uterus, ready', 'measuring drape for the blood', 'IV set and emergency box', 'companion, warm cloths']): b += O(48, 84+i*46, 8, HOT) + T(68, 84+i*46, s, 20, a='start')
for i, s in enumerate(['room 25 °C, no draught', 'two dry cloths and a cap', 'bag and mask, tested', 'cord clamp, name bands, clock', 'a person who is free']): b += O(438, 84+i*46, 8, SKY) + T(458, 84+i*46, s, 20, a='start')
save('mh08-table', 8, 'Ready for two', 'Two lists. For the mother: gloves and sterile set, medicine for the uterus ready, measuring drape, IV set and emergency box, companion and warm cloths. For the baby: room at 25 degrees, two dry cloths and cap, tested bag and mask, cord clamp, name bands and clock, a person who is free.', b+m_fact(326, 'Ready before the head is seen, at every birth'), 388)
b, y = m_cards([('Slowly', 'one hand lets the head|come, small breaths'), ('Cord?', 'feel around the neck'), ('Wait', 'the head turns|by itself'), ('Shoulders', 'gently down,|then up, never pull'), ('On her belly', 'say the time, dry'), ('A second baby?', 'feel the belly,|only then the medicine')], 3, 112, z=18, num=True)
save('mh08-birth', 8, 'Six moments of the birth', 'Six numbered cards: let the head come slowly, feel for the cord, wait while the head turns by itself, guide the shoulders down then up without pulling, baby on her belly with the time said, feel for a second baby before the medicine.', b, y)
b = m_flow([('1. Medicine', 'after the last baby,|for every woman'), ('2. Cord', 'not before|1 minute'), ('3. Placenta', 'guided out by|a trained person')], 14, 104, 19) + m_flow([('4. Uterus', 'hard as a|forehead?'), ('5. Look', 'placenta whole?|tears?'), ('6. Measure', 'the blood,|for every woman')], 146, 104, 19, [M2, M3, MINT]) + m_fact(270, 'Never pull on the cord of a soft uterus')
save('mh08-third', 8, 'The third stage in six steps', 'Six steps: medicine after the last baby for every woman, cord not before one minute, placenta guided out by a trained person, feel if the uterus is hard, look at the placenta and for tears, measure the blood. Never pull on the cord of a soft uterus.', b, 332)
b = m_p('M60 24H300L240 250Q180 300 120 250Z', '#fff', INK, 4) + P('M92 144H268L238 246Q180 292 122 246Z', '#e2674a') + L(84, 144, 300, 144, w=4, c=HOT) + L(68, 84, 300, 84, w=4, c=NAVY) + T(180, 104, '500 mL', 22, 700) + T(180, 168, '300 mL', 22, 700, '#fff')
b += B(320, 24, 460, 78, M2, 12, INK, 2) + T(550, 63, '500 mL or more:|treat, also with normal signs', 20, 700) + B(320, 116, 460, 142, M1, 12, INK, 2) + T(550, 142, '300 mL or more and one of these: treat', 20, 700) + T(550, 204, 'pulse above 100 · shock index above 1|systolic below 100|diastolic below 60', 19)
b += m_fact(290, 'Shock index = pulse ÷ systolic: 118 ÷ 96 = 1.23, danger') + T(400, 356, 'Source: WHO, 2025', 17)
save('mh08-blood', 8, 'Two lines on the drape', 'A measuring drape with lines at 300 and 500 mL. At 500 mL or more treat, also with normal signs. At 300 mL or more treat when the pulse is above 100, the shock index above 1, systolic below 100 or diastolic below 60. Example: 118 divided by 96 is 1.23.', b, 374)
b = B(250, 120, 300, 90, HOT, 16, INK, 2) + T(400, 165, 'Together,|not one by one', 24, 700)
for i, (h, s) in enumerate([('Early detection', 'measure the blood'), ('Massage', 'until it is hard'), ('Oxytocic medicine', 'by protocol'), ('Tranexamic acid', 'within 3 hours'), ('IV fluid', 'warm, wide cannula'), ('Examine', 'tears, bladder, placenta')]):
    x, y = [(20, 14), (283, 14), (546, 14), (20, 234), (283, 234), (546, 234)][i]; b += B(x, y, 234, 84, M_C[i], 12, INK, 2) + T(x+117, y+28, h, 20, 700) + T(x+117, y+58, s, 18)
save('mh08-emotive', 8, 'First response to bleeding', 'Around the words together, not one by one: early detection by measuring, massage, oxytocic medicine, tranexamic acid within 3 hours, IV fluid, examine for tears, bladder and placenta.', b+m_fact(336, 'Not better? Call the doctor: theatre or referral'), 398)
# 9
b = L(50, 60, 760, 60, w=6, arr=True)
for x, t in [(60, '0'), (290, '30 s'), (500, '60 s'), (690, '1–3 min')]: b += O(x, 60, 9, HOT) + T(x, 28, t, 21, 700)
for i, (x, h, s, f) in enumerate([(20, 'Dry', 'on her belly:|breathes or cries?', M1), (215, 'Skin to skin', 'wet cloth away,|cap on', SOFT), (410, 'Breathes: leave', 'no breath:|bag and mask', M2), (605, 'Cord', 'clamp and cut', MINT)]): b += B(x, 92, 178, 118, f, 12, INK, 2) + T(x+89, 120, h, 20, 700) + T(x+89, 166, s, 18)
save('mh09-minute', 9, 'The first minute', 'A time line. At 0 dry the baby on her belly and look if it breathes. At 30 seconds skin to skin with a cap. By 60 seconds: breathes, leave it; no breath, bag and mask. After 1 to 3 minutes clamp and cut the cord.', b+m_fact(228, 'You cannot know before which baby will need the bag.'), 290)
b = m_flow([('Dry, rub', '“Help!”'), ('Head in line', 'mask tight'), ('Breathe, 2, 3', 'about 40|a minute'), ('Chest rises?', 'look|each time')], 14, 100, 19, [M1, SOFT, MINT, HOT]) + T(400, 146, 'The chest does not rise? Correct:', 22, 700) + m_flow([('Mask', 'place again'), ('Head', 'position'), ('Mouth', 'clear, open'), ('Pressure', 'a little more')], 166, 88, 19, [M2]*9)
save('mh09-breath', 9, 'The first breath within a minute', 'First row: dry and rub, call for help; head in line with a tight mask; breathe, two, three, about 40 a minute; does the chest rise? If it does not rise, correct the mask, the head, the mouth and the pressure.', b+m_fact(274, 'First breath with the bag before 60 seconds'), 336)
b, y = m_cards([('Wet skin', 'dry, change the cloth,|no bath for 24 hours'), ('Cold table, scale', 'mother’s skin,|warm cloth between'), ('Moving air', 'close the door, no fan,|25 °C or more'), ('Cold wall near by', 'move the bed away')], 2, 98, z=19)
save('mh09-warm', 9, 'Four ways of losing heat', 'Four cards: wet skin, dry and no bath for 24 hours; cold table or scale, use the skin of the mother; moving air, close the door, no fan, 25 degrees or more; a cold wall near by, move the bed.', b+m_fact(y+2, 'Normal: 36.5 to 37.5 °C. Below 35.5 °C: refer.'), y+62)
# 10
b = L(50, 96, 765, 96, w=6, arr=True)
for i, (x, h, s) in enumerate([(110, '24 hours', 'first contact'), (300, '48–72 hours', 'second'), (490, '7–14 days', 'third'), (680, 'Week 6', 'fourth')]): b += m_n(x, 96, i+1, HOT) + T(x, 44, h, 23, 700) + T(x, 138, s, 19)
c, y = m_cards([('The mother', 'bleeding, uterus, pressure,|fever, breasts, mood'), ('The baby', 'feeding, weight, breathing,|warmth, colour, cord')], 2, 104, 166, z=19)
save('mh10-contacts', 10, 'Four contacts after birth', 'Four points on a line: within 24 hours, 48 to 72 hours, 7 to 14 days, week 6. At each one look at the mother and the baby.', b+c+m_fact(y+2, 'First ask her: “How are you?”'), y+62)
b, y = m_rows([('Womb', 'foul smell, tender belly'), ('Wound', 'red, opens, pus'), ('Breast', 'red wedge, pain'), ('Urine, kidney', 'burning, pain in the side'), ('Lungs, leg, malaria', 'cough, swollen leg, fever with chills')], 46, 14, 230)
save('mh10-sepsis', 10, 'Fever: where does it come from?', 'Five rows: womb with foul smell and tender belly; wound red or open; breast with a red wedge; urine or kidney with burning or pain in the side; lungs, leg or malaria. Sepsis is treated within the first hour.', b+m_fact(y+4, 'Sepsis: help and antibiotic by order within the first hour'), y+64)
b = ''
for i, (h, s, f) in enumerate([('Blues', 'day 3 to 5|tears and laughter|sleeps when she can||Rest, help, look again', MINT), ('Depression', 'weeks or months|no joy, guilt|no sleep||Screen, talk, treat', M1), ('Psychosis', 'sudden, first 2 weeks|confused, voices|awake for days||Emergency: never alone', M2)]): x = 20+i*258; b += B(x, 14, 244, 212, f, 14, INK, 2) + T(x+122, 46, h, 25, 700) + T(x+122, 140, s, 19)
save('mh10-mind', 10, 'Blues, depression, psychosis', 'Three columns. Blues: day 3 to 5, tears and laughter, rest and help. Depression: weeks or months, no joy, guilt, no sleep; screen, talk, treat. Psychosis: sudden in the first two weeks, confused, voices, awake for days; emergency, never alone.', b+m_fact(244, 'Ask: “Do you sometimes think of ending your life?”'), 306)
b, y = m_cards([('Much blood', 'a pad in less|than an hour'), ('Head', 'strong headache,|lights, fits'), ('Fever', 'and weak'), ('Breath', 'fast or hard'), ('Belly', 'strong pain'), ('Leg', 'one swollen, hot')], 3, 94, z=18, fills=[M2, M1]*5)
save('mh10-danger', 10, 'Mother at home: go now', 'Six cards: a pad soaked in less than an hour; strong headache, lights or fits; fever and weak; fast or hard breathing; strong belly pain; one swollen hot leg. Also thoughts of harming herself or the baby.', b+m_fact(y+2, 'Also: thoughts of harming herself or the baby'), y+62)
# 11
b = B(20, 14, 366, 210, M1, 14, INK, 2) + B(414, 14, 366, 210, MINT, 14, INK, 2) + T(203, 46, 'Prolactin makes milk', 23, 700) + T(597, 46, 'Oxytocin brings milk', 23, 700) + T(203, 134, 'needs sucking,|also at night|an empty breast|works faster', 20) + T(597, 134, 'needs closeness,|smell, calm|stress and pain|hold it back', 20)
save('mh11-milk', 11, 'Two hormones, one feed', 'Two boxes. Prolactin makes milk; it needs sucking, also at night, and an empty breast works faster. Oxytocin brings milk; it needs closeness, smell and calm; stress and pain hold it back.', b+m_fact(242, 'More sucking gives more milk'), 304)
b, y = m_rows([('Sore nipple', 'correct the attachment first'), ('Both hard, day 3–5', 'feed often; warm before, cold after'), ('One lump, no fever', 'feed often, other position, stroke gently'), ('Red wedge, fever', 'mastitis: go on feeding, rest; see a clinician'), ('“Not enough milk”', 'watch a feed, count wet nappies, look at the weight')], 50, 14, 230)
save('mh11-problems', 11, 'Five problems, first help', 'Five rows: sore nipple, correct the attachment; both breasts hard, feed often, warm before and cold after; one lump without fever, feed often in another position; red wedge with fever, mastitis, go on feeding and see a clinician; not enough milk, watch a feed, count nappies, look at the weight.', b, y+4)
b = L(50, 70, 770, 70, w=5, arr=True)
for i, (x, t, s) in enumerate([(90, '06:30', 'feed'), (245, '09:30', 'express'), (400, '12:30', 'express'), (555, '16:30', 'feed'), (705, 'night', 'feed')]): b += O(x, 70, 15, [HOT, SKY, SKY, HOT, NAVY][i], INK, 2) + T(x, 32, t, 21, 700) + T(x, 108, s, 20)
c, y = m_cards([('Room, to 25 °C', '4 hours'), ('Refrigerator', '4 days'), ('Freezer', 'best 6 months')], 3, 84, 136, z=23)
save('mh11-work', 11, 'A working day with milk', 'A day line: feed at 06:30, express at 09:30 and 12:30, feed at 16:30 and at night. Fresh milk keeps 4 hours in a room up to 25 degrees, 4 days in a refrigerator, best within 6 months in a freezer.', b+c+m_fact(y+2, 'A clean corner with a door. Not the toilet.')+T(400, y+66, 'Storage times: CDC, 2026, for healthy term babies', 17), y+82)
# 12
b, y = m_rows([('Type 1', 'clitoral glans and/or its hood removed'), ('Type 2', 'also the small lips, with or without the large lips'), ('Type 3', 'narrowed by a cover of scar: must be opened'), ('Type 4', 'all other harm: pricking, piercing, burning')], 58, 14, 150, fills=[SOFT, M1, M2, M3])
save('mh12-types', 12, 'Four types', 'Four rows. Type 1: clitoral glans and/or hood removed. Type 2: also the small lips, with or without the large lips. Type 3: narrowed by a cover of scar, must be opened. Type 4: all other harm such as pricking, piercing, burning.', b+m_fact(y+4, 'No benefit for health in any type'), y+64)
b = m_flow([('Ask', 'alone, with|her own word'), ('Look once', 'consent,|chaperone'), ('Draw', 'type, opening,|how many fingers'), ('Plan', 'when to open,|who is with her')], 14, 118, 18)
save('mh12-assess', 12, 'One good look saves five', 'Four steps: ask alone with her own word; look once with consent and a chaperone; draw the type, the urine opening and how many fingers pass; plan when to open and who is with her.', b+m_fact(150, 'A calm face is the first treatment.'), 212)
b = L(60, 76, 770, 76, w=6, arr=True) + B(60, 62, 190, 28, '#ffb59c', 6) + B(330, 62, 145, 28, '#8fd1b4', 6) + B(690, 62, 60, 28, SUN, 6) + T(155, 34, 'weeks 1–12: not now', 19, 700) + T(402, 34, 'weeks 20–28: best', 19, 700) + T(706, 34, 'in labour', 19, 700)
c, y = m_cards([('In pregnancy', 'quiet, planned, time to heal,|right if birth may be at home'), ('In labour', 'one procedure only,|needs a trained team ready')], 2, 104, 112, z=19, fills=[MINT, M1]*5)
save('mh12-when', 12, 'When is the scar opened?', 'A line of pregnancy: not in weeks 1 to 12, best in weeks 20 to 28, or in labour. In pregnancy it is quiet and planned with time to heal. In labour there is one procedure only, but a trained team must be ready.', b+c+m_fact(y+2, 'She decides, after a talk with a drawing.'), y+62)
b = m_flow([('Before', 'talk, consent,|pain relief,|companion, tray'), ('During', 'trained provider opens;|you hold her hand|and watch her face'), ('After', 'edges sewn separately,|watch 2–4 hours,|warm water, visit')], 14, 146, 18, [SOFT, M1, MINT])
save('mh12-open', 12, 'Your part in the opening', 'Three boxes. Before: talk, consent, pain relief, companion and tray. During: the trained provider opens, the nurse holds her hand and watches her face. After: edges are sewn separately, watch 2 to 4 hours, warm water, visit.', b+m_fact(178, 'A student never opens a scar.'), 240)
b = m_flow([('1. Hear', '“You are afraid|that he will not|accept you.”'), ('2. Say it clearly', '“I will not close it.|It would hurt you and|the next baby.”'), ('3. Offer', '“I can talk with him|today, and visit you|next week.”')], 14, 150, 18, [MINT, M2, SOFT])
save('mh12-answer', 12, 'No, with an open door', 'Three steps for the request to close the scar again: hear the fear, say clearly that you will not close it because it would hurt her and the next baby, offer a talk and a visit.', b, 178)
# 13
b = L(40, 110, 770, 110, w=5, arr=True) + O(92, 110, 12, NAVY) + B(130, 96, 440, 28, '#8fd1b4', 8) + T(350, 72, 'at least 24 months of rest', 22, 700) + O(590, 110, 12, HOT) + T(590, 146, 'next|pregnancy', 18, 700) + O(724, 110, 12, NAVY) + T(92, 138, 'birth', 18, 700) + T(724, 138, 'next birth', 18, 700)
c, y = m_cards([('Mother', 'iron and strength|come back'), ('Next baby', 'heavier, stronger'), ('Older child', 'two years of milk')], 3, 94, 182, z=19)
save('mh13-spacing', 13, 'Time between births', 'A line from one birth to the next: at least 24 months of rest before the next pregnancy. The mother gets iron and strength back, the next baby is heavier and stronger, the older child has two years of milk.', b+c, y)
b = m_flow([('No bleeding', 'since the birth'), ('Only the breast', 'day and night'), ('Under 6 months', 'age of the baby')], 14, 100, 20, [MINT]*9).replace('marker-end="url(#a)"', 'stroke-opacity="0"') + T(267, 64, '+', 30, 700) + T(533, 64, '+', 30, 700)
save('mh13-lam', 13, 'Three times yes', 'Three boxes joined by plus signs: no bleeding since the birth, only the breast day and night, the baby is under 6 months. All three yes: about 98 of 100 women are protected. One no: another method today.', b+B(20, 132, 370, 64, '#4fae8b', 10)+T(205, 164, 'All three yes:|98 of 100 protected', 20, 700)+B(410, 132, 370, 64, HOT, 10)+T(595, 164, 'One no:|another method today', 20, 700), 212)
b = T(476, 22, 'birth', 17).replace('476', '256')
for k, t in enumerate(['birth', '3 weeks', '6 weeks', '6 months']): b += T([250, 380, 510, 700][k], 22, t, 18, 700) + L([250, 380, 510, 700][k], 36, [250, 380, 510, 700][k], 286, w=1.5, dash='4 6')
b = b.replace(T(256, 22, 'birth', 17), '')
for i, (n, bars) in enumerate([('Condom', [(250, 780, '#4fae8b')]), ('Implant, injection', [(250, 510, SUN), (510, 780, '#4fae8b')]), ('IUD', [(250, 278, '#4fae8b'), (278, 423, '#ffb59c'), (423, 780, '#4fae8b')]), ('Breastfeeding (LAM)', [(250, 700, '#4fae8b')]), ('Combined pill', [(250, 510, '#e2674a'), (510, 700, '#ffb59c'), (700, 780, '#4fae8b')])]):
    y = 46+i*48; b += T(236, y+17, n, 18, 700, a='end') + ''.join(B(p, y, q-p, 34, f, 4) for p, q, f in bars)
for x, f, s in [(40, '#4fae8b', 'yes'), (130, SUN, 'usually yes'), (290, '#ffb59c', 'usually no'), (450, '#e2674a', 'no')]: b += B(x, 304, 24, 24, f, 4) + T(x+32, 316, s, 18, a='start')
save('mh13-start', 13, 'Breastfeeding: when can each method begin?', 'Bars from birth to after 6 months for a mother who breastfeeds. Condom from birth. Implant and injection usually yes in the first 6 weeks, then yes. IUD within 48 hours, usually not until 4 weeks, then yes. Breastfeeding as a method up to 6 months. Combined pill no in the first 6 weeks, usually no until 6 months, then yes.', b+T(660, 316, 'Source: WHO, 2025', 17), 340)
b, y = m_cards([('Greet', 'alone, door closed'), ('Ask', 'her wish first'), ('Tell', 'two or three|that fit'), ('Help', 'she decides'), ('Explain', 'side effects first,|danger signs'), ('Return', 'come at any time,|also to stop')], 3, 100, z=19, num=True)
save('mh13-counsel', 13, 'Six steps of counselling', 'Six numbered cards: greet alone with the door closed; ask her wish first; tell about two or three methods that fit; help while she decides; explain side effects first and danger signs; return at any time, also to stop.', b, y)
