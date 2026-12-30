"""Original diagrams for NUR202 Adult Health Nursing I. Loaded by figures.py. Each chapter runs in its own function, so that its helper names do not change those of other courses."""

# Chapter 1
def _ahn01():
    # NUR202 chapter 1: original diagrams
    import math

    def ah_box(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'):
        return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)

    # 1 the clinical reasoning cycle
    b = T(400, 28, 'Clinical reasoning: a cycle that never stops', 21, 700)
    steps = [('1. Look', 'Who is this? What is new?'), ('2. Collect cues', 'See, hear, measure, read'), ('3. Process', 'Group cues; think of|the worst cause'),
             ('4. Name the problem', 'Nursing diagnosis'), ('5. Act and tell', 'First actions; SBAR'), ('6. Evaluate', 'Did it work? Look again'), ('7. Reflect', 'What did I learn?')]
    cx, cy, rx, ry = 400, 268, 292, 178
    pts = []
    for i in range(7):
        a = -math.pi/2 + i*2*math.pi/7
        pts.append((cx + rx*math.cos(a), cy + ry*math.sin(a)))
    # arrows along the ellipse, drawn first so the boxes sit on top
    for i in range(7):
        a1 = -math.pi/2 + i*2*math.pi/7 + 0.36
        a2 = -math.pi/2 + (i+1)*2*math.pi/7 - 0.36
        seg = []
        for k in range(9):
            a = a1 + (a2-a1)*k/8
            seg += [cx + rx*math.cos(a), cy + ry*math.sin(a)]
        b += L(*seg, c=SKY, w=4, arr=True)
    b += O(cx, cy, 82, NAVY) + T(cx, cy, 'The patient|and family|tell you|what changed', 16, 700, '#fff')
    for i, ((h, s), (x, y)) in enumerate(zip(steps, pts)):
        f = SUN if i == 4 else ('#fde3de' if i == 2 else SOFT)
        hh = 88 if '|' in s else 72
        b += B(x-104, y-hh/2, 208, hh, f, 12, NAVY, 2) + T(x, y-hh/2+22, h, 16.5, 700) + T(x, y+14 if '|' not in s else y+18, s, 14.5)
    save('ah01-cycle', 1, 'Clinical reasoning: a cycle that never stops', 'Seven boxes in a circle around the patient and family: look, collect cues, process, name the problem, act and tell, evaluate, reflect, and back to look.', b, 500)

    # 2 NEWS2 response steps
    b = T(400, 28, 'NEWS2: the higher the score, the faster the help', 21, 700)
    cols = [('0', 'Low', 'Every 12 hours', 'Continue care', '#e4f5ec', INK),
            ('1 to 4', 'Low', 'Every 4 to 6|hours', 'Registered|nurse assesses', MINT, INK),
            ('3 in one sign', 'Low to|medium', 'Every hour', 'Urgent review|by ward doctor', SUN, INK),
            ('5 to 6', 'Medium', 'Every hour', 'Urgent review;|think of sepsis', '#ffb38a', INK),
            ('7 or more', 'High', 'All the time', 'Emergency|team now', '#c62828', '#fff')]
    base = 430
    for i, (sc, risk, freq, act, f, c) in enumerate(cols):
        x = 14 + i*156; top = 196 - i*34; h = base - top
        b += B(x, top, 148, h, f, 10, NAVY, 2)
        b += T(x+74, top+26, sc, 17, 700, c) + T(x+74, top+66, risk, 15.5, 600, c)
        b += T(x+74, base-120, 'Measure:', 14.5, 700, c) + T(x+74, base-92, freq, 14.5, 400, c)
        b += T(x+74, base-44, act, 14.5, 700, c)
    b += L(40, 466, 760, 466, c=INK, w=4, arr=True) + T(400, 490, 'Worried with a low score? Call anyway.', 17, 700, '#b53c12')
    save('ah01-news2', 1, 'NEWS2: the higher the score, the faster the help', 'Five steps that rise from left to right: score 0, score 1 to 4, a 3 in one sign, score 5 to 6, and 7 or more. Each step says the risk, how often to measure and who must respond.', b, 506)
_ahn01()

# Chapter 2
def _ahn02():
    # NUR202 chapter 2: original diagrams

    # 1 dry, balanced or overloaded
    b = T(400, 28, 'Dry, balanced or overloaded? Put the signs together', 21, 700)
    cols = [('Too dry', '#ffe2c2', '#b35a00', ['Fast, weak pulse', 'Pressure falls on|standing', 'Cold hands, refill|more than 2 s', 'Flat neck veins', 'Little, dark urine', 'Weight falls']),
            ('Balanced', '#e4f5ec', '#1f6b45', ['Pulse and pressure|as usual', 'Warm hands', 'Moist tongue', 'Neck veins seen|only lying flat', 'Pale yellow urine', 'Weight steady']),
            ('Overloaded', '#e3effc', '#0b4f9c', ['Breathless lying flat', 'Crackles in the lungs', 'Full neck veins|when sitting', 'Swollen ankles,|sacrum', 'Pressure often high', 'Weight rises'])]
    for i, (h, f, c, items) in enumerate(cols):
        x = 16 + i*260
        b += B(x, 52, 248, 430, f, 14, c, 3) + T(x+124, 80, h, 19, 700, c)
        for k, s in enumerate(items):
            y = 106 + k*61
            b += B(x+14, y, 220, 52, '#fff', 10) + T(x+124, y+26, s, 15)
    b += L(270, 280, 272, 280, c='#fff')
    b += T(400, 508, 'Weigh daily: a sudden change of 1 kg is about 1 litre of water.', 16.5, 700)
    save('ah02-drywet', 2, 'Dry, balanced or overloaded', 'Three columns of signs. Too dry: fast weak pulse, pressure falls on standing, cold hands, flat neck veins, little dark urine, weight falls. Balanced. Overloaded: breathless lying flat, crackles, full neck veins when sitting, swollen ankles, weight rises.', b, 524)

    # 2 plan C timeline
    b = T(400, 28, 'Plan C for an adult: about 100 mL/kg in 3 hours (WHO)', 21, 700)
    x0, x1 = 60, 740; w = x1 - x0
    def tx(m): return x0 + w*m/180
    b += B(tx(0), 86, tx(30)-tx(0), 70, '#c62828', 8) + T((tx(0)+tx(30))/2, 121, '30 mL/kg|fast', 16, 700, '#fff')
    b += B(tx(30)+4, 86, tx(180)-tx(30)-4, 70, '#ffb38a', 8) + T((tx(30)+tx(180))/2, 121, '70 mL/kg over the next 2.5 hours', 17, 700)
    b += L(x0, 170, x1, 170, w=3)
    for m, s in [(0, '0'), (30, '30 min'), (60, '1 h'), (120, '2 h'), (180, '3 h')]:
        b += L(tx(m), 164, tx(m), 176, w=3) + T(tx(m), 194, s, 15, 600)
    for m in (30, 60, 90, 120, 150):
        b += O(tx(m), 234, 9, SKY)
    b += T(tx(90), 266, 'Reassess at least every 30 minutes: radial pulse, mind, drip, stool', 15.5, 600)
    b += B(30, 296, 360, 120, SOFT, 12) + T(210, 320, 'After the first 30 minutes', 16.5, 700) + T(210, 368, 'Pulse strong? More awake?|If not: tell the doctor.|A second fast part may be ordered.', 15)
    b += B(410, 296, 360, 120, '#e4f5ec', 12) + T(590, 320, 'At 3 hours', 16.5, 700) + T(590, 368, 'Classify again:|plan A, B or C.|ORS as soon as he can drink.', 15)
    b += B(30, 432, 740, 60, SUN, 12) + T(400, 462, 'Mr. Banda, 60 kg:  1.8 L in 30 minutes  +  4.2 L in 2.5 hours  =  6 L in 3 hours', 17, 700)
    save('ah02-planc', 2, 'Plan C for an adult', 'A timeline of 3 hours. Ringer\'s lactate 30 mL/kg in the first 30 minutes, then 70 mL/kg over 2.5 hours, with reassessment every 30 minutes. For a 60 kg man: 1.8 litres, then 4.2 litres, 6 litres in all.', b, 508)

    # 3 fluid balance
    b = T(400, 28, 'Mr. Banda, day 2: a 24-hour fluid balance', 21, 700)
    k = 0.085
    def stack(x, parts, title):
        s = T(x+90, 62, title, 18, 700); y = 440
        for name, ml, f in parts:
            h = ml*k; y -= h
            s += B(x, y, 180, h, f, 0, '#fff', 2) + T(x+90, y+h/2, f'{name}|{ml:,} mL', 15.5, 700)
        return s
    b += stack(120, [('ORS by mouth', 3000, MINT), ('Ringer\'s lactate IV', 1000, '#bfe1f7')], 'In: 4,000 mL')
    b += stack(330, [('Urine', 1500, SUN), ('Watery stool', 2000, '#ffcfa8')], 'Out: 3,500 mL')
    b += L(100, 440, 530, 440, w=3)
    b += B(560, 150, 220, 200, '#fff8e8', 12, NAVY, 2) + T(670, 184, 'Balance', 18, 700) + T(670, 230, '4,000 − 3,500', 17) + T(670, 272, '= +500 mL', 22, 700, '#1f6b45') + T(670, 318, 'Urine about 62 mL an|hour: above 30 mL', 15)
    b += T(400, 474, 'Stool is measured in the marked bucket of the cholera bed.', 16, 600)
    save('ah02-balance', 2, 'A 24-hour fluid balance', 'Two columns. In: ORS 3,000 mL and Ringer\'s lactate 1,000 mL, total 4,000 mL. Out: urine 1,500 mL and watery stool 2,000 mL, total 3,500 mL. Balance plus 500 mL.', b, 492)
_ahn02()

# Chapter 3
def _ahn03():
    # NUR202 chapter 3: original diagrams

    # 1 pain scales
    b = T(400, 28, 'Choose one scale that fits the patient, and keep it', 21, 700)
    grad = ['#2e9d5b', '#5aae4f', '#86be45', '#b2cc3e', '#d9d23a', '#f2c230', '#f5a623', '#f2862a', '#ea642c', '#de4430', '#c62828']
    b += T(20, 64, 'Numbers', 17, 700, a='start')
    for i, c in enumerate(grad):
        x = 40 + i*66
        b += B(x, 78, 60, 52, c, 8) + T(x+30, 104, str(i), 20, 700, '#fff' if i not in (3, 4, 5) else INK)
    b += T(20, 160, 'Words', 17, 700, a='start')
    for x0, x1, s in [(40, 100, 'None'), (106, 298, 'Mild'), (304, 496, 'Moderate'), (502, 760, 'Severe')]:
        b += B(x0, 172, x1-x0, 40, SOFT, 8) + T((x0+x1)/2, 192, s, 16, 700)
    b += T(20, 238, 'Faces', 17, 700, a='start')
    def face(cx, cy, k, f):
        s = O(cx, cy, 34, f, INK, 2.5) + O(cx-12, cy-9, 4, INK) + O(cx+12, cy-9, 4, INK)
        m = 14 - k*9
        s += f'<path d="M{cx-15} {cy+14} Q{cx} {cy+14+m} {cx+15} {cy+14}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        if k >= 2: s += L(cx-21, cy-15, cx-7, cy-21, w=2.5) + L(cx+21, cy-15, cx+7, cy-21, w=2.5)
        return s
    for i, (cx, c) in enumerate([(70, '#cfeedd'), (202, '#eef3c8'), (400, '#fde7b0'), (631, '#f9c3b5')]):
        b += face(cx, 292, i, c)
    b += T(400, 350, 'The patient points to the face that shows how much it hurts.', 15.5)
    b += B(20, 374, 760, 128, '#fff8e8', 12, NAVY, 2) + T(400, 398, 'Cannot report pain (advanced dementia): watch 5 minutes, PAINAD', 17, 700)
    for i, s in enumerate(['Breathing', 'Sounds', 'Face', 'Body', 'Consoling']):
        x = 36 + i*150
        b += B(x, 418, 136, 66, '#fff', 10) + T(x+68, 440, s, 16, 700) + T(x+68, 466, '0, 1 or 2', 15)
    save('ah03-scales', 3, 'Pain scales', 'A row of numbers from 0 to 10, coloured from green to red, with the words none, mild, moderate and severe below. Four drawn faces from smiling to crying. A box with the five items of the PAINAD scale, each scored 0, 1 or 2.', b, 516)

    # 2 sedation before breathing
    b = T(400, 28, 'After an opioid: sleepiness comes before slow breathing', 21, 700)
    rows = [('S', 'Asleep, wakes easily', 'Acceptable', '#e4f5ec', INK),
            ('1', 'Awake and alert', 'Acceptable', '#e4f5ec', INK),
            ('2', 'A little drowsy, wakes easily', 'Acceptable: watch', MINT, INK),
            ('3', 'Often drowsy, falls asleep|while talking', 'Hold the opioid, check|breathing, call', '#ffb38a', INK),
            ('4', 'Hardly wakes to voice|or touch', 'Emergency: airway, help,|naloxone by protocol', '#c62828', '#fff')]
    for i, (lv, see, do, f, c) in enumerate(rows):
        y = 56 + i*80
        b += B(120, y, 660, 70, f, 10, NAVY, 2) + O(170, y+35, 24, '#fff', NAVY, 2) + T(170, y+35, lv, 19, 700)
        b += T(360, y+35, see, 16, 600, c) + T(640, y+35, do, 16, 700, c)
    b += L(60, 70, 60, 440, c='#b53c12', w=6, arr=True) + T(40, 255, 'Deeper and deeper', 16, 700, '#b53c12', 'middle').replace('<text ', '<text transform="rotate(-90 40 255)" ', 1)
    b += T(450, 472, 'Count breathing for a full minute. Snoring can be a blocked airway.', 16, 700)
    save('ah03-sedation', 3, 'Sleepiness comes before slow breathing', 'Five levels of sedation after an opioid. Asleep but easy to wake, awake, and a little drowsy are acceptable. Often drowsy and falling asleep while talking: hold the opioid and call. Hardly wakes: emergency.', b, 492)
_ahn03()

# Chapter 4
def _ahn04():
    """Diagrams for NUR202 chapter 4 (respiratory conditions I)."""
    def ah4box(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'): return B(x, y, w, h, f, 10, st) + T(x+w/2, y+h/2, s, z, k, c)

    # CURB-65
    b = T(400, 28, 'CURB-65: one point for each sign', 22, 700)
    for i, (l, s) in enumerate([('C', 'New|confusion'), ('U', 'Urea above|7 mmol/L'), ('R', 'Breathing rate|30 or more'), ('B', 'Systolic below 90|or diastolic 60|or less'), ('65', 'Age 65|or more')]):
        x = 16+i*156
        b += B(x, 56, 144, 160, SOFT, 12, NAVY) + O(x+72, 98, 30, NAVY) + T(x+72, 98, l, 24, 700, '#fff') + T(x+72, 172, s, 15)
    b += T(400, 246, 'Add the points', 17, 700) + L(400, 258, 400, 278, w=3, arr=True)
    for i, (h, s, f, c) in enumerate([('0 to 1', 'Low risk:|home treatment|may be possible', MINT, INK), ('2', 'Intermediate risk:|hospital care|is usually needed', SUN, INK), ('3 to 5', 'High risk:|senior review,|intensive care?', HOT, '#2b0b00')]):
        x = 30+i*252
        b += B(x, 286, 236, 132, f, 12) + T(x+118, 312, 'Score '+h, 19, 700, c) + T(x+118, 370, s, 15.5, 400, c)
    b += T(400, 446, 'Without a blood test for urea the score is CRB-65. Always score NEWS2 as well.', 15.5, 600)
    save('ah04-curb', 4, 'CURB-65: one point for each sign', 'Five signs give one point each: new confusion, urea above 7 mmol/L, breathing rate 30 or more, low blood pressure, age 65 or more. A score of 0 to 1 is low risk, 2 is intermediate and 3 to 5 is high risk.', b, 464)

    # asthma attack ladder
    b = T(400, 28, 'How severe is the asthma attack?', 22, 700)
    cols = [('Mild to moderate', MINT, INK, ['Talks in phrases', 'Breathing rate raised', 'Pulse 100 to 120', 'SpO\u2082 90 to 95%'], 'Reliever by spacer,|count again'),
            ('Severe', SUN, INK, ['Talks in words', 'Sits bent forward', 'Rate above 30', 'Pulse above 120', 'SpO\u2082 below 90%'], 'Call the doctor now,|oxygen 93 to 95%'),
            ('Life-threatening', HOT, '#2b0b00', ['Drowsy or confused', 'Silent chest', 'Weak breathing', 'Blue lips'], 'Emergency team,|stay with the patient')]
    for i, (h, f, c, items, act) in enumerate(cols):
        x = 16+i*260
        b += B(x, 54, 248, 306, f, 14) + T(x+124, 82, h, 19, 700, c)
        for j, s in enumerate(items): b += T(x+124, 122+j*34, s, 16, 400, c)
        b += B(x+14, 292, 220, 58, '#fff', 10, NAVY) + T(x+124, 321, act, 15, 700)
        if i < 2: b += L(x+250, 200, x+258, 200, w=3, arr=True)
    b += T(400, 388, 'A silent chest is not better: almost no air moves. Numbers for adults, GINA 2025.', 15.5, 600)
    save('ah04-asthma', 4, 'How severe is the asthma attack?', 'Three columns. Mild to moderate: talks in phrases, pulse 100 to 120, SpO2 90 to 95%. Severe: talks in words, rate above 30, pulse above 120, SpO2 below 90%, call the doctor. Life-threatening: drowsy, silent chest, call the emergency team.', b, 408)
_ahn04()

# Chapter 5
def _ahn05():
    """Diagrams for NUR202 chapter 5 (respiratory conditions II)."""
    def ah5col(x, y, w, h, head, items, f, hc=NAVY):
        s = B(x, y, w, h, f, 14) + B(x, y, w, 52, hc, 14) + B(x, y+30, w, 22, hc, 0) + T(x+w/2, y+26, head, 18, 700, '#fff')
        for j, it in enumerate(items): s += B(x+14, y+66+j*72, w-28, 60, '#fff', 10) + T(x+w/2, y+96+j*72, it, 15.5, 600)
        return s

    # airborne: three layers
    b = T(400, 28, 'Three layers stop tuberculosis in the air', 22, 700)
    b += ah5col(16, 54, 248, 350, '1. People and rules', ['Triage: see|coughing patients first', 'Separate from others', 'Start treatment|quickly', 'Medical mask and|cough etiquette'], SOFT)
    b += ah5col(276, 54, 248, 350, '2. Air', ['Open windows on|opposite sides', 'Air flows away|from others', 'Upper-room UV|lamps if installed', 'No coughing in|closed small rooms'], MINT, '#1f6b45')
    b += ah5col(536, 54, 248, 350, '3. Staff protection', ['Respirator:|N95 or FFP2', 'Seal check|every time', 'Not a medical mask|for staff in the room', 'Fit test where|available'], '#fff1c9', '#8a5a00')
    b += T(400, 432, 'WHO 2022. Start with the first layer: it protects everyone in the building.', 16, 600)
    save('ah05-airborne', 5, 'Three layers stop tuberculosis in the air', 'Three columns. People and rules: triage, separation, quick treatment, masks for patients. Air: open windows, airflow away from others, ultraviolet lamps. Staff protection: N95 or FFP2 respirator with a seal check.', b, 452)

    # chest drain
    b = T(400, 28, 'A chest drain works only when the bottle stays low', 22, 700)
    b += B(40, 70, 230, 190, '#fde3de', 40, '#a92f1d', 3) + T(155, 96, 'Chest', 18, 700)
    b += P('M 90 120 Q 70 180 95 240 L 150 240 Q 160 180 150 120 Z', '#f6b3ab') + P('M 160 120 Q 170 180 160 240 L 215 240 Q 240 180 220 120 Z', '#f6b3ab')
    b += T(155, 196, 'Pleural|space', 14.5, 600)
    b += L(200, 222, 300, 222, 300, 330, 352, 330, 352, 392, c='#555', w=7)
    b += B(310, 350, 120, 130, '#e3effc', 12, NAVY, 3) + B(312, 410, 116, 68, '#9ccbf4', 10)
    b += L(352, 392, 352, 436, c='#555', w=7) + L(398, 350, 398, 330, c='#555', w=5)
    b += O(362, 422, 5, '#fff', NAVY, 2) + O(370, 404, 4, '#fff', NAVY, 2)
    b += L(20, 486, 780, 486, c='#888', w=3) + T(70, 506, 'Floor', 15, 600, '#555', 'start')
    b += L(285, 260, 285, 470, c=HOT, w=3, dash='6 6') + T(278, 300, 'Always|below|the chest', 15, 700, '#b53c12', 'end')
    for i, (h, s) in enumerate([('Upright, low', 'On the floor or a holder, never above'), ('Water swings', 'with each breath: the tube is open'), ('Bubbles', 'air still leaks from the lung'), ('Do not clamp', 'a bubbling drain without an order')]):
        y = 76+i*96
        b += B(470, y, 310, 82, SOFT if i < 3 else '#fff1c9', 10) + T(625, y+27, h, 17, 700) + T(625, y+56, s, 15)
    save('ah05-drain', 5, 'A chest drain works only when the bottle stays low', 'A tube runs from the pleural space to a bottle with water on the floor below the chest. Boxes: keep it upright and low, the water swings with breathing, bubbles mean an air leak, do not clamp a bubbling drain.', b, 520)

    # oxygen targets
    b = T(400, 28, 'Give oxygen to a target, not to 100%', 22, 700)
    top, bot = 70, 400
    def ah5y(v): return bot - (v-80)*(bot-top)/20
    for v in range(80, 101, 2):
        y = ah5y(v); b += L(120, y, 680, y, c='#d8e2ee', w=1) + T(110, y, f'{v}%', 15, 400, INK, 'end')
    b += L(120, top, 120, bot, w=2)
    b += B(170, ah5y(98), 200, ah5y(94)-ah5y(98), MINT, 8, '#1f6b45', 2) + T(270, (ah5y(98)+ah5y(94))/2, '94 to 98%', 18, 700, '#14532d')
    b += B(430, ah5y(92), 200, ah5y(88)-ah5y(92), SUN, 8, '#8a5a00', 2) + T(530, (ah5y(92)+ah5y(88))/2, '88 to 92%', 18, 700, '#5a3a00')
    b += T(270, ah5y(92.3), 'Most acutely|ill adults', 16, 600) + T(530, ah5y(86.3), 'Risk of high carbon|dioxide, such as COPD', 16, 600)
    b += B(150, 414, 520, 40, '#fde3de', 10) + T(410, 434, 'Below target: check patient and device, then report', 15.5, 700, '#7a1f12')
    b += T(400, 474, 'British Thoracic Society 2017. Follow the target written on the prescription.', 15, 600)
    save('ah05-oxygen', 5, 'Give oxygen to a target, not to 100%', 'A scale of oxygen saturation from 80 to 100%. Green band 94 to 98% for most acutely ill adults. Yellow band 88 to 92% for patients at risk of high carbon dioxide, such as COPD.', b, 492)
_ahn05()

# Chapter 6
def _ahn06():
    """Diagrams for NUR202 chapter 6 (hypertension)."""
    def ah6lab(x, y, h, s, f=SOFT): return B(x, y, 300, 62, f, 10) + T(x+150, y+20, h, 16.5, 700) + T(x+150, y+44, s, 14.5)

    # correct measurement
    b = T(400, 28, 'Seven checks for a true blood pressure', 22, 700)
    b += L(30, 400, 470, 400, c='#888', w=3)
    b += L(120, 150, 120, 330, c='#8a5a00', w=10) + L(120, 300, 230, 300, c='#8a5a00', w=10) + L(130, 300, 130, 398, c='#8a5a00', w=8) + L(225, 300, 225, 398, c='#8a5a00', w=8)
    b += L(260, 236, 420, 236, c='#8a5a00', w=10) + L(400, 236, 400, 398, c='#8a5a00', w=8)
    b += L(150, 160, 146, 290, c=SKY, w=46)
    b += L(146, 292, 250, 292, c=NAVY, w=32) + L(250, 292, 256, 384, c=NAVY, w=26) + L(250, 392, 290, 392, c=INK, w=12)
    b += O(158, 108, 32, SKIN)
    b += L(162, 152, 196, 222, c=SKIN, w=20) + L(196, 226, 300, 226, c=SKIN, w=18) + O(304, 226, 10, SKIN)
    b += L(170, 168, 186, 200, c=NAVY, w=30)
    b += O(150, 205, 9, '#d7263d') + T(214, 172, 'cuff', 15, 700, NAVY, 'start')
    b += L(130, 205, 330, 205, c='#d7263d', w=2, dash='5 5') + T(338, 200, 'heart level', 14.5, 600, '#b3261e', 'start')
    for i, (h, s) in enumerate([('1. Rest 3 to 5 minutes', 'no smoking, coffee or exercise for 30 min'), ('2. No talking', 'before or during the reading'), ('3. Back supported', 'on the back of the chair'), ('4. Feet flat', 'legs not crossed'), ('5. Bare arm on a table', 'cuff at the level of the heart'), ('6. Right cuff size', 'bladder covers 75 to 100% of the arm'), ('7. Three readings', '1 minute apart; average the last two')]):
        b += ah6lab(484, 48+i*68, h, s, '#fff1c9' if i == 5 else SOFT)
    save('ah06-measure', 6, 'Seven checks for a true blood pressure', 'A person sits on a chair with the back supported, feet flat and the bare arm resting on a table with the cuff at heart level. Seven checks: rest, no talking, back supported, feet flat, arm at heart level, right cuff size, three readings averaging the last two.', b, 530)

    # levels and actions
    b = T(400, 28, 'From the reading to the action', 22, 700)
    rows = [('Normal', 'below 130/85', 'Healthy habits; measure at each visit', MINT, INK),
            ('High-normal', '130 to 139 / 85 to 89', 'Lifestyle; medicines if heart disease', '#e9f5d0', INK),
            ('Grade 1', '140 to 159 / 90 to 99', 'Confirm on another day; lifestyle; medicines', SUN, INK),
            ('Grade 2', '160 / 100 or more', 'Confirm soon; usually two medicines', '#ffb38a', '#2b0b00'),
            ('Severe', '180 / 110 or more', 'Look for organ damage now', HOT, '#2b0b00')]
    for i, (h, v, a, f, c) in enumerate(rows):
        y = 52+i*72
        b += B(20, y, 760, 62, f, 10) + T(36, y+31, h, 18, 700, c, 'start') + T(300, y+31, v, 16.5, 600, c) + T(590, y+31, a, 15, 400, c)
    b += B(20, 418, 760, 62, '#fde3de', 10, '#a92f1d', 2) + T(400, 437, 'With chest pain, confusion, fits, weakness, breathlessness or pregnancy:', 15.5, 700, '#7a1f12') + T(400, 462, 'hypertensive emergency. Call now. Lower in controlled steps.', 15.5, 700, '#7a1f12')
    b += T(400, 504, 'Clinic readings in mmHg, ISH 2020 and WHO 2021. One high reading is not a diagnosis.', 15, 600)
    save('ah06-levels', 6, 'From the reading to the action', 'Five bands: normal below 130/85, high-normal 130 to 139 over 85 to 89, grade 1 140 to 159 over 90 to 99, grade 2 160 over 100 or more, severe 180 over 110 or more. With signs of organ damage it is a hypertensive emergency.', b, 522)
_ahn06()

# Chapter 7
def _ahn07():
    # NUR202 chapter 7: coronary heart disease. Own helpers only.
    def ah7box(x, y, w, h, s, f=SOFT, z=15, k=400, c=INK, st='none'): return B(x, y, w, h, f, 10, st) + T(x+w/2, y+h/2, s, z, k, c)
    def ah7clock(cx, cy, r=24): return O(cx, cy, r, '#fff', NAVY, 3) + L(cx, cy, cx, cy-r+7, w=3) + L(cx, cy, cx+r-9, cy, w=3)

    # ah07-tenminutes
    b = T(400, 26, 'Chest pain: the first ten minutes', 21, 700)
    b += L(20, 64, 780, 64, c=SKY, w=8) + T(20, 88, '0 min', 15, 700, a='start') + T(780, 88, '10 min', 15, 700, a='end')
    steps = [('1', 'Stop, sit up,|call for help.|Stay with|the patient', SUN), ('2', 'Pulse, pressure,|breathing,|saturation,|warning score', SOFT), ('3', '12-lead ECG|within 10 min.|Show it to the|doctor at once', '#fde3de'), ('4', 'Aspirin to chew.|Nitrate if the|pressure allows.|Oxygen only if low', SOFT), ('5', 'Cannula, blood|for troponin.|Defibrillator|near', SOFT)]
    for i, (n, s, f) in enumerate(steps):
        x = 10+i*158
        b += B(x, 104, 148, 150, f, 12, NAVY) + O(x+24, 128, 15, NAVY) + T(x+24, 128, n, 16, 700, '#fff') + T(x+74, 196, s, 15)
    b += L(400, 254, 400, 284, w=3, arr=True) + ah7box(250, 288, 300, 44, 'What does the ECG show?', NAVY, 17, 700, '#fff')
    b += L(330, 332, 205, 332, 205, 356, w=3, arr=True) + L(470, 332, 595, 332, 595, 356, w=3, arr=True)
    b += B(20, 360, 370, 112, '#fde3de', 12, HOT) + T(205, 382, 'ST raised (STEMI): artery closed', 16, 700)
    b += T(205, 428, 'Open it fast: catheter (PCI) within|120 min, or a clot-dissolving|medicine within 10 min', 15)
    b += B(410, 360, 370, 112, SOFT, 12, SKY) + T(595, 382, 'ST not raised', 16, 700)
    b += T(595, 428, 'Troponin and repeated ECGs|decide. Still treat it as|an emergency', 15)
    b += T(400, 500, 'Never leave the patient alone. Never let the patient walk.', 17, 700, '#b3261e')
    save('ah07-tenminutes', 7, 'Chest pain: the first ten minutes', 'Five steps in ten minutes: stop and call for help; vital signs and warning score; ECG within 10 minutes; aspirin, nitrate if the pressure allows and oxygen only if low; cannula, troponin and defibrillator. The ECG then decides: raised ST means opening the artery fast; no raised ST means troponin and repeated ECGs.', b, 520)

    # ah07-nitrateplan
    b = T(400, 26, 'The nitrate plan at home', 21, 700)
    row = [('Chest pain', 'Stop and|sit down', SUN), ('Dose 1', 'One spray or|tablet under|the tongue', SOFT), ('Dose 2', 'Pain still there|after 5 minutes?|Take one more', SOFT), ('Call for help', 'Pain still there|5 minutes later?|Emergency now', HOT)]
    for i, (h, s, f) in enumerate(row):
        x = 14+i*196
        b += B(x, 60, 180, 170, f, 14, NAVY) + T(x+90, 88, h, 18, 700, '#2b0b00' if f == HOT else INK) + T(x+90, 160, s, 15.5, 400, '#2b0b00' if f == HOT else INK)
        if i < 3: b += L(x+181, 145, x+193, 145, w=3, arr=True)
    for i in (1, 2): b += ah7clock(14+i*196+90+98, 268) + T(14+i*196+188, 310, '5 min', 15, 700)
    b += B(14, 250, 180, 90, MINT, 12) + T(104, 295, 'Pain gone at any|step? Rest, and tell|the clinic', 15)
    b += B(14, 360, 772, 92, '#f7fbff', 12, SKY) + T(400, 384, 'Always', 17, 700)
    b += T(400, 425, 'Sit while you use it: it can make you dizzy. Do not drive yourself.|Never with sildenafil or a similar medicine. Keep tablets in the dark bottle.', 15.5)
    save('ah07-nitrateplan', 7, 'The nitrate plan at home', 'Four boxes: chest pain, stop and sit; one dose under the tongue; a second dose if the pain is still there after 5 minutes; call for emergency help if the pain is still there 5 minutes after the second dose. If the pain goes, rest and tell the clinic. Sit while using it, do not drive, never with sildenafil.', b, 470)
_ahn07()

# Chapter 8
def _ahn08():
    # NUR202 chapter 8: heart failure and rheumatic disease. Own helpers only.
    def ah8pts(p): return 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in p)

    # ah08-weight
    b = T(400, 26, 'The daily weight shows water before the ankles do', 21, 700)
    x0, x1, ytop, ybot = 120, 740, 70, 330
    def wy(kg): return ybot - (kg-69.5)/3.0*(ybot-ytop)
    b += B(x0, ytop, x1-x0, ybot-ytop, '#f7fbff', 0)
    for kg in (70, 71, 72):
        b += L(x0, wy(kg), x1, wy(kg), c='#c9d9ee', w=2, dash='6 6') + T(x0-12, wy(kg), f'{kg} kg', 15, 400, INK, 'end')
    b += L(x0, ytop, x0, ybot, x1, ybot, w=3)
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']; kgs = [70.0, 70.1, 70.0, 70.8, 71.5, 72.3]
    xs = [x0+60+i*110 for i in range(6)]
    b += B(xs[2]-20, ytop+4, xs[5]-xs[2]+40, ybot-ytop-8, '#fde3de', 10)
    b += f'<path d="{ah8pts([(x, wy(k)) for x, k in zip(xs, kgs)])}" fill="none" stroke="{SKY}" stroke-width="5" stroke-linejoin="round"/>'
    for x, k, d in zip(xs, kgs, days):
        b += O(x, wy(k), 9, NAVY, '#fff', 3) + T(x, ybot+24, d, 15, 700) + T(x, wy(k)-24, f'{k:.1f}', 15, 700)
    b += B(400, 88, 190, 58, HOT, 12) + T(495, 117, '+2.3 kg in 3 days:|call the doctor', 16, 700, '#2b0b00')
    b += B(20, 382, 760, 96, MINT, 12)
    b += T(400, 404, 'Weigh the same way every day', 17, 700)
    b += T(400, 448, 'Every morning, after passing urine, before breakfast,|same clothes, same scale. 1 kg gained is about 1 litre of water.', 15.5)
    save('ah08-weight', 8, 'The daily weight shows water before the ankles do', 'A line chart of daily weight from Monday to Saturday: 70.0, 70.1, 70.0, 70.8, 71.5 and 72.3 kg. From Wednesday to Saturday the gain is 2.3 kg in 3 days, more than 2 kg, so the nurse calls the doctor. Weigh every morning after passing urine, before breakfast, in the same clothes on the same scale.', b, 500)

    # ah08-pregnancy
    b = T(400, 26, 'When the heart works hardest in pregnancy', 21, 700)
    b += B(330, 56, 130, 250, '#fde3de', 0) + B(470, 56, 120, 250, '#fbd5cf', 0) + B(600, 56, 120, 250, '#f8b9ae', 0)
    b += L(60, 306, 770, 306, w=3) + L(60, 306, 60, 56, w=3)
    b += T(72, 74, 'Work of the heart', 15, 700, INK, 'start')
    curve = [(60, 280), (140, 240), (230, 180), (330, 140), (420, 132), (470, 130), (500, 98), (520, 124), (540, 92), (560, 120), (580, 86), (605, 78), (650, 84), (690, 104), (720, 150), (760, 230)]
    b += f'<path d="{ah8pts(curve)}" fill="none" stroke="#b3261e" stroke-width="5" stroke-linejoin="round"/>'
    for x, s in [(130, 'Early|pregnancy'), (395, 'Middle and|late pregnancy'), (530, 'Labour'), (660, 'First 3 days|after birth')]:
        b += T(x, 334, s, 15, 700)
    for i, (h, s) in enumerate([('1  Blood volume high', 'A narrow valve cannot|let more blood through'), ('2  Labour', 'Each contraction pushes|blood into the heart'), ('3  After birth', 'Heart failure is|most common now')]):
        x = 20+i*256
        b += B(x, 372, 244, 104, SOFT, 12, NAVY) + T(x+122, 396, h, 16, 700) + T(x+122, 442, s, 15)
    for x, n in [(395, '1'), (530, '2'), (660, '3')]: b += O(x, 210 if n != '1' else 200, 16, NAVY) + T(x, 210 if n != '1' else 200, n, 16, 700, '#fff')
    save('ah08-pregnancy', 8, 'When the heart works hardest in pregnancy', 'A curve of the work of the heart: it rises through pregnancy, has peaks in labour and is highest in the first three days after birth. Three shaded danger times: high blood volume from mid-pregnancy, labour, and the first days after birth, when heart failure is most common.', b, 496)
_ahn08()

# Chapter 9
def _ahn09():
    # NUR202 chapter 9: anaemia and blood conditions. Own helpers only.
    def ah9card(x, y, w, h, head, sub, f=SOFT): return B(x, y, w, h, f, 12, NAVY) + T(x+w/2, y+26, head, 16, 700) + T(x+w/2, y+h/2+18, sub, 15)

    # ah09-bedside
    b = T(400, 26, 'A safe transfusion: four things match, then watch', 21, 700)
    cards = [('Patient says', 'Full name and|date of birth|(never "Are you...?")', SUN), ('Wristband', 'Name, date of|birth, hospital|number', SOFT), ('Blood bag label', 'Same details,|group, unit number,|expiry, bag intact', '#fde3de'), ('Prescription', 'Same patient,|right component', SOFT)]
    for i, (h, s, f) in enumerate(cards):
        x = 14+i*196
        b += ah9card(x, 52, 178, 132, h, s, f)
        if i < 3: b += T(x+187, 118, '=', 24, 700)
    b += B(150, 196, 500, 40, NAVY, 10) + T(400, 216, 'Two people check at the bed. Any difference: no blood', 15.5, 700, '#fff')
    b += L(40, 316, 760, 316, c=SKY, w=8)
    marks = [(60, 'Before', 'Vital signs|within 60 min'), (215, 'Start', 'Slowly; stay and|watch 15 min'), (370, '15 min', 'Vital signs|again'), (525, 'During', 'Ask, look,|by protocol'), (680, 'End', 'Within 4 h of|cold storage')]
    for x, h, s in marks:
        b += O(x, 316, 14, HOT if h == 'Start' else NAVY, '#fff', 3) + T(x, 282, h, 16, 700) + T(x, 366, s, 15)
    b += B(20, 400, 760, 50, MINT, 12) + T(400, 425, 'Blood set with filter, 0.9% sodium chloride only, no medicines in the line', 15.5, 700)
    save('ah09-bedside', 9, 'A safe transfusion: four things match, then watch', 'Four cards that must match at the bed: what the patient says, the wristband, the blood bag label and the prescription. Two people check; any difference means no blood. A timeline: vital signs before, start slowly and stay for 15 minutes, vital signs at 15 minutes, observation during, finish within 4 hours of leaving cold storage. Use a blood set with a filter and only 0.9% sodium chloride.', b, 466)

    # ah09-reaction
    b = T(400, 26, 'Something is wrong during a transfusion: stop first', 21, 700)
    b += B(14, 52, 300, 360, '#fde3de', 14, HOT) + T(164, 80, 'Watch for', 18, 700)
    for i, s in enumerate(['Fever, chills, shaking', 'Pain in the back or loins', 'Dark red urine', 'Itching, hives, swollen lips', 'Breathless, wheeze, crackles', 'Low pressure, fast pulse', '"I feel something is wrong"']):
        b += O(42, 120+i*41, 6, HOT) + T(58, 120+i*41, s, 15.5, 400, INK, 'start')
    b += L(318, 232, 352, 232, w=4, arr=True)
    steps = [('1', 'Stop the transfusion', HOT, '#2b0b00'), ('2', 'Keep the vein open: saline, new set', SOFT, INK), ('3', 'Call the doctor; stay', SOFT, INK), ('4', 'Check identity; vital signs', SOFT, INK), ('5', 'Keep the bag; tell the blood bank', SOFT, INK), ('6', 'Samples, record, incident report', SOFT, INK)]
    for i, (n, s, f, c) in enumerate(steps):
        y = 52+i*61
        b += B(360, y, 426, 52, f, 10, NAVY) + O(388, y+26, 16, NAVY) + T(388, y+26, n, 16, 700, '#fff') + T(414, y+26, s, 16, 700 if i == 0 else 400, c, 'start')
    b += T(400, 440, 'Only the doctor decides whether a transfusion may start again.', 16, 700, '#b3261e')
    save('ah09-reaction', 9, 'Something is wrong during a transfusion: stop first', 'Signs to watch for: fever and chills, back or loin pain, dark red urine, itching and hives or swollen lips, breathlessness, low pressure and fast pulse, and the patient feeling that something is wrong. Six steps: stop the transfusion; keep the vein open with saline through a new set; call the doctor and stay; check identity and vital signs; keep the bag and tell the blood bank; take samples, record and write an incident report.', b, 460)
_ahn09()

# Chapter 10
def _ahn10():
    # NUR202 chapter 10: upper digestive conditions (original diagrams)
    def ah_box(x, y, w, h, head, text, fill=SOFT, hc=INK, tc=INK, hz=17, tz=15):
        return B(x, y, w, h, fill, 12) + T(x+w/2, y+26, head, hz, 700, hc) + T(x+w/2, y+h/2+18, text, tz, 400, tc)

    # 10 H. pylori: test, treat, test again
    b = T(400, 28, 'Helicobacter pylori: test, treat, test again', 21, 700)
    st = [('Before', 'No -prazole|for 2 weeks.|No antibiotic|for 4 weeks', SUN),
          ('Test', 'Breath test|or stool test', SOFT),
          ('Treat', '-prazole and|2 or more|antibiotics,|often bismuth', MINT),
          ('Wait', '4 weeks or more|after the end.|No -prazole in|the last 2 weeks', SUN),
          ('Test again', 'Breath test|proves the cure', SOFT)]
    for i, (h, s, f) in enumerate(st):
        x = 10+i*158; b += B(x, 54, 144, 214, f, 12) + O(x+24, 80, 15, NAVY) + T(x+24, 80, str(i+1), 16, 700, '#fff') + T(x+88, 80, h, 17, 700) + T(x+72, 176, s, 15)
        if i < 4: b += L(x+145, 161, x+156, 161, w=3, arr=True)
    b += B(10, 284, 780, 46, NAVY, 10) + T(400, 307, 'Treatment lasts 14 days: every dose, even when the pain is gone.', 17, 700, '#fff')
    b += T(400, 356, 'Still positive after treatment? The doctor chooses another combination.', 16)
    save('ah10-hpylori', 10, 'Helicobacter pylori: test, treat, test again', 'Five steps: no proton pump inhibitor for 2 weeks and no antibiotic for 4 weeks; breath or stool test; treatment with a proton pump inhibitor and two or more antibiotics for 14 days; wait at least 4 weeks; breath test to prove cure.', b, 376)

    # 10 first minutes of a bleed
    b = T(400, 28, 'The first minutes of an upper digestive bleed', 21, 700)
    steps = ['Stay, call for help, NEWS2, SBAR', 'Airway: on the side, suction, oxygen to target', 'Two large cannulas. Blood: Hb, group, clotting, urea',
             'Fluid and blood as ordered, each unit checked', 'Nothing by mouth: endoscopy within 24 hours', 'Every 15 min: pulse, pressure, vomit, stool, urine']
    for i, s in enumerate(steps):
        y = 52+i*58; b += B(14, y, 500, 48, SOFT if i % 2 == 0 else '#fff', 10, NAVY, 2) + O(42, y+24, 15, HOT) + T(42, y+24, str(i+1), 16, 700, '#2b0b00') + T(68, y+24, s, 16, 600, a='start')
    b += B(534, 52, 252, 220, '#fde3de', 14, '#b3261e', 3) + T(660, 82, 'Liver disease?', 18, 700, '#8a1c14') + T(660, 108, 'Think of varices', 17, 700, '#8a1c14')
    b += T(660, 168, 'At once, as ordered:|a medicine that|narrows the vessels,|and an antibiotic', 15.5) + T(660, 246, 'Endoscopy within 12 h', 16, 700)
    b += B(534, 288, 252, 108, SUN, 14) + T(660, 342, 'Stable patient:|transfuse at Hb|7 g/dL or less,|8 with heart disease', 15.5)
    b += B(14, 410, 772, 46, NAVY, 10) + T(400, 433, 'The pulse rises first. The blood pressure falls late.', 18, 700, '#fff')
    save('ah10-bleed', 10, 'The first minutes of an upper digestive bleed', 'Six steps: call and score, protect the airway, two cannulas and blood tests, fluid and blood as ordered, nothing by mouth for endoscopy within 24 hours, and checks every 15 minutes. With liver disease think of varices: vessel-narrowing medicine, antibiotic and endoscopy within 12 hours.', b, 470)
_ahn10()

# Chapter 11
def _ahn11():
    # NUR202 chapter 11: liver and bowel conditions (original diagrams)
    def ah_ell(cx, cy, rx, ry, f, s='none', sw=2): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'

    # 11 ascites: three daily checks
    b = T(400, 28, 'Ascites: three checks every day', 21, 700)
    for i, (h, s) in enumerate([('1. Weigh', 'Every morning,|same scale, after|passing urine'), ('2. Measure the girth', 'At the navel, at a|line marked on|the skin'), ('3. Count the salt', 'No added salt.|Fluid limit only|when ordered')]):
        x = 14+i*262; c = x+124; b += B(x, 50, 248, 300, SOFT, 14) + T(c, 76, h, 18, 700) + T(c, 290, s, 15.5)
        if i == 0:
            b += B(c-70, 196, 140, 26, NAVY, 6) + B(c-56, 128, 112, 66, '#fff', 10, NAVY, 3) + O(c, 161, 24, '#fff', SKY, 4) + L(c, 161, c+14, 147, c=HOT, w=4) + T(c, 113, 'kg', 15, 700)
        if i == 1:
            b += ah_ell(c, 166, 74, 62, '#f3d6c4', SKIN, 3) + L(c-74, 166, c+74, 166, c=HOT, w=4, dash='8 6') + O(c, 166, 5, '#7a4a2f') + T(c, 196, 'navel', 15, 600)
        if i == 2:
            b += P(f'M{c-26} 150Q{c-26} 112 {c} 112Q{c+26} 112 {c+26} 150Z', '#cfd8e3') + B(c-30, 148, 60, 76, '#fff', 8, NAVY, 3) + ''.join(O(c-10+a, 128+d, 3, NAVY) for a, d in [(0, 0), (10, -6), (20, 0)]) + L(c-50, 230, c+50, 120, c='#b3261e', w=6)
    b += B(14, 364, 772, 70, NAVY, 10) + T(400, 399, 'Weight loss on water tablets: at most about 0.5 kg a day,|or about 1 kg a day when the legs are swollen (EASL, 2018)', 16.5, 700, '#fff')
    save('ah11-ascites', 11, 'Ascites: three checks every day', 'Three panels: weigh every morning on the same scale, measure the girth at the navel at a marked line, and limit salt with no added salt. The safe weight loss on water tablets is about 0.5 kg a day, or 1 kg with swollen legs.', b, 448)

    # 11 triggers of hepatic encephalopathy
    b = T(400, 28, 'Hepatic encephalopathy: look for the trigger', 21, 700)
    b += O(400, 210, 92, '#ece2fa', '#6a3fb5', 4) + T(400, 196, 'Ammonia|reaches|the brain', 18, 700, '#3b1f73')
    trig = [('Infection', 'fever may be absent', 150, 92), ('Bleeding', 'from varices or ulcer', 650, 92), ('Constipation', 'no stool for days', 110, 212),
            ('Water tablets', 'too much, dehydration', 690, 212), ('Low sodium|or potassium', '', 150, 332), ('Sleeping tablets,|sedatives', '', 650, 332)]
    for h, s, x, y in trig:
        b += B(x-108, y-36, 216, 72, '#fff7e0' if s else '#fde3de', 12, NAVY, 2)
        b += (T(x, y-10, h, 17, 700) + T(x, y+16, s, 15)) if s else T(x, y, h, 16.5, 700)
        b += L(x+(110 if x < 400 else -110), y, 400+(-96 if x < 400 else 96)*0.95, 210+(y-210)*0.35, c='#6a3fb5', w=3, arr=True)
    b += B(14, 384, 772, 70, NAVY, 10) + T(400, 419, 'Treat the trigger. Lactulose until 2 to 3 soft stools a day.|Keep a stool chart.', 17, 700, '#fff')
    save('ah11-encephalopathy', 11, 'Hepatic encephalopathy: look for the trigger', 'A brain in the centre, with six triggers around it: infection, bleeding, constipation, too much water tablet, low sodium or potassium, and sleeping tablets. Treat the trigger and give lactulose until 2 to 3 soft stools a day.', b, 468)
_ahn11()

# Chapter 12
def _ahn12():
    # NUR202 chapter 12: diabetes I (original diagrams)
    AH_OK, AH_PRE, AH_DM = '#bfe6d6', '#ffe08a', '#f7b3a8'

    # 12 diagnostic values on three scales
    b = T(400, 28, 'Normal, prediabetes or diabetes?', 21, 700)
    rows = [('Fasting glucose', 'mmol/L', 4.0, 9.0, [(5.6, '5.6'), (6.1, '6.1'), (7.0, '7.0')], 5.6, 7.0, 6.1),
            ('2 hours after|75 g glucose', 'mmol/L', 5.0, 13.0, [(7.8, '7.8'), (11.1, '11.1')], 7.8, 11.1, None),
            ('HbA1c', '%', 5.0, 7.5, [(5.7, '5.7'), (6.5, '6.5')], 5.7, 6.5, None)]
    X0, X1 = 190, 780
    for i, (name, unit, lo, hi, ticks, pre, dm, who) in enumerate(rows):
        y = 64+i*112; sx = lambda v: X0+(v-lo)/(hi-lo)*(X1-X0)
        b += T(14, y+22, name, 17, 700, a='start') + T(14, y+(58 if '|' in name else 46), unit, 15, 400, '#44546a', a='start')
        b += B(X0, y, sx(pre)-X0, 44, AH_OK, 0) + B(sx(pre), y, sx(dm)-sx(pre), 44, AH_PRE, 0) + B(sx(dm), y, X1-sx(dm), 44, AH_DM, 0)
        if who: b += B(sx(pre), y, sx(who)-sx(pre), 44, '#fff3c4', 0) + ''.join(L(sx(pre)+k*10, y+44, sx(pre)+k*10+10, y, c='#c9a227', w=2) for k in range(int((sx(who)-sx(pre))//10)))
        b += B(X0, y, X1-X0, 44, 'none', 0, NAVY, 2)
        b += T((X0+sx(pre))/2, y+22, 'Normal', 16, 700, '#14532d') + T((sx(who or pre)+sx(dm))/2, y+22, 'Prediabetes', 16, 700, '#6b4e00') + T((sx(dm)+X1)/2, y+22, 'Diabetes', 16, 700, '#8a1c14')
        for v, s in ticks: b += L(sx(v), y-6, sx(v), y+52, c=NAVY, w=3) + T(sx(v), y+68, s, 15.5, 700)
    b += B(14, 388, 772, 92, SOFT, 10) + T(400, 412, 'Striped part: prediabetes for ADA (from 5.6), normal for WHO (below 6.1).', 15.5, 400)
    b += T(400, 438, 'In mg/dL: 5.6 = 100, 6.1 = 110, 7.0 = 126, 7.8 = 140, 11.1 = 200.', 15.5, 600)
    b += T(400, 464, 'Without clear signs, confirm with a second test.', 15.5, 700)
    save('ah12-diagnosis', 12, 'Normal, prediabetes or diabetes?', 'Three coloured scales. Fasting glucose: diabetes from 7.0 mmol/L, prediabetes from 5.6 (ADA) or 6.1 (WHO). Two-hour glucose: prediabetes from 7.8, diabetes from 11.1. HbA1c: prediabetes from 5.7%, diabetes from 6.5%.', b, 494)

    # 12 insulin and heat
    b = T(400, 28, 'Insulin and heat: what to tell the patient', 21, 700)
    zones = [('#b3261e', 'Never: sun, car, window, metal roof, constant heat.|At a constant 37 °C insulin lost strength in 1 to 2 weeks', '#fff'),
             (AH_PRE, 'A room that swings from 25 to 37 °C between night|and day: insulin in use kept its strength for 4 weeks', INK),
             (AH_OK, 'In use: room temperature below the maker\'s limit|(often 25 or 30 °C), about 4 weeks. Write the date', INK),
             ('#bcd8f7', 'Unopened stock: refrigerator, 2 to 8 °C,|away from the freezer part', INK),
             (NAVY, 'Frozen once: throw it away,|even if it looks normal', '#fff')]
    b += B(46, 52, 40, 380, '#fff', 20, NAVY, 3) + O(66, 440, 26, '#b3261e', NAVY, 3) + B(56, 70, 20, 380, '#b3261e', 8)
    for i, (f, s, c) in enumerate(zones):
        y = 52+i*78; b += B(110, y, 450, 68, f, 10) + T(335, y+34, s, 15, 600, c) + L(88, y+34, 106, y+34, c=NAVY, w=3)
    cx = 680
    b += P(f'M{cx-82} 150Q{cx-96} 290 {cx-58} 350L{cx+58} 350Q{cx+96} 290 {cx+82} 150Z', '#c5794a') + P(f'M{cx-56} 172Q{cx-66} 280 {cx-38} 328L{cx+38} 328Q{cx+66} 280 {cx+56} 172Z', '#e8b48f')
    b += B(cx-30, 220, 60, 70, '#ffffff', 8, NAVY, 2) + T(cx, 255, 'bag', 15, 700) + B(cx-92, 138, 184, 18, '#8a4b2a', 8)
    b += T(cx, 96, 'Clay pot cooler', 17, 700) + T(cx, 122, 'wet sand between pots', 15) + T(cx, 384, 'About 2 °C cooler.|Insulin in a closed bag', 15.5, 600)
    b += B(110, 452, 676, 40, SOFT, 10) + T(448, 472, 'No refrigerator never means no insulin.', 17, 700)
    save('ah12-insulinheat', 12, 'Insulin and heat: what to tell the patient', 'A thermometer with five zones: never in the sun or constant heat; a room swinging from 25 to 37 degrees kept insulin strong for 4 weeks; in use below the maker limit for about 4 weeks; unopened at 2 to 8 degrees; frozen insulin thrown away. A clay pot cooler is about 2 degrees cooler, with the insulin in a closed bag.', b, 504)
_ahn12()

# Chapter 13
def _ahn13():
    """NUR202 chapter 13 diagrams: the hypoglycaemia steps and the foot check."""
    def box13(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'): return B(x, y, w, h, f, 12, st, 2) + T(x+w/2, y+h/2, s, z, k, c)
    def dn13(x, y1, y2): return L(x, y1, x, y2-6, w=3, arr=True)

    # ah13-hypo: what to do when the sugar is low
    b = T(400, 28, 'Low sugar: act first, then call', 21, 700)
    b += box13(250, 50, 300, 58, 'Glucose below 4.0 mmol/L,|or signs and no meter', HOT, 16, 700, '#2b0b00')
    b += L(400, 108, 400, 124, 200, 124, 200, 140, w=3, arr=True) + L(400, 124, 600, 124, 600, 140, w=3, arr=True)
    b += box13(40, 144, 320, 50, 'Awake and can swallow', MINT, 17, 700) + box13(440, 144, 320, 50, 'Cannot swallow safely', '#fde3de', 17, 700)
    b += dn13(200, 194, 214) + box13(40, 214, 320, 62, '15 to 20 g of fast sugar|juice, sugar water, glucose tablets', SOFT, 15.5)
    b += dn13(200, 276, 296) + box13(40, 296, 320, 58, 'Measure again after|10 to 15 minutes', SOFT, 15.5)
    b += dn13(200, 354, 374) + box13(40, 374, 320, 62, 'Still low: repeat, up to 3 times.|Then call the doctor', SUN, 15.5)
    b += dn13(200, 436, 456) + box13(40, 456, 320, 58, 'Better: bread or the next meal,|and find the cause', MINT, 15.5)
    b += dn13(600, 194, 214) + box13(440, 214, 320, 62, 'Nothing by mouth.|Recovery position, airway', SOFT, 15.5)
    b += dn13(600, 276, 296) + box13(440, 296, 320, 58, 'Call for help now', SOFT, 15.5, 700)
    b += dn13(600, 354, 374) + box13(440, 374, 320, 62, 'Glucose into a vein, or glucagon|into a muscle, by protocol', SUN, 15.5)
    b += dn13(600, 436, 456) + box13(440, 456, 320, 58, 'Measure after 10 minutes;|awake: give food', MINT, 15.5)
    b += T(400, 548, 'Then: measure often (sulfonylurea or long insulin), record, report with SBAR.', 15.5, 600)
    save('ah13-hypo', 13, 'Low sugar: act first, then call', 'A flow chart. Glucose below 4.0 mmol/L. If the patient is awake and can swallow: 15 to 20 g of fast sugar, measure after 10 to 15 minutes, repeat up to 3 times, then bread or a meal. If the patient cannot swallow: nothing by mouth, recovery position, call for help, glucose into a vein or glucagon by protocol, measure after 10 minutes.', b, 572)

    # ah13-foot: where and how to test feeling
    def foot13(cx, cy, f=1):
        X = lambda d: cx+d*f
        g = P(f'M{X(-50)} {cy-78} C{X(-58)} {cy-20} {X(-30)} {cy+20} {X(-36)} {cy+80} C{X(-40)} {cy+132} {X(30)} {cy+136} {X(28)} {cy+80} C{X(30)} {cy+30} {X(54)} {cy-20} {X(48)} {cy-74} C{X(30)} {cy-98} {X(-36)} {cy-98} {X(-50)} {cy-78} Z', '#f3d2b5')
        for i, (dx, dy, r) in enumerate([(-34, -96, 16), (-6, -104, 11), (14, -102, 10), (32, -95, 9), (47, -84, 8)]):
            g += O(X(dx), cy+dy, r, '#f3d2b5', '#a9744f', 2)
            if i in (0, 2, 4): g += O(X(dx), cy+dy, 5.5, HOT, '#fff', 1.5)
        return g
    b = T(400, 28, 'Test feeling in both feet', 21, 700)
    b += B(20, 52, 360, 380, SOFT, 14) + T(200, 80, 'Ipswich touch test', 18, 700)
    b += foot13(130, 216, -1) + foot13(270, 216, 1) + T(130, 362, 'Left', 15, 600) + T(270, 362, 'Right', 15, 600)
    b += T(200, 400, 'Touch the 1st, 3rd and 5th toe tips|1 to 2 seconds, eyes closed', 15.5)
    b += B(420, 52, 360, 380, '#fff8e8', 14) + T(600, 80, '10 g monofilament', 18, 700)
    b += B(560, 104, 80, 30, NAVY, 8) + L(600, 134, 600, 214, c=NAVY, w=3) + P('M600 214 Q640 238 600 262', 'none') + L(600, 214, 618, 238, 600, 262, c=NAVY, w=3) + T(660, 172, 'thread', 15, 400, INK, 'start')
    b += L(540, 268, 660, 268, c=SKIN, w=10)
    b += T(600, 306, 'Press until the thread bends,|about 2 seconds', 15.5)
    b += T(600, 364, '3 sites on each foot.|Not on a callus, scar or wound', 15.5)
    b += B(20, 446, 760, 54, MINT, 12) + T(400, 473, 'Not felt at 2 or more sites: feeling is lost. Teach daily foot care.', 16, 700)
    save('ah13-foot', 13, 'Test feeling in both feet', 'Two feet seen from above with a mark on the tips of the 1st, 3rd and 5th toes for the Ipswich touch test. Beside them a 10 g monofilament pressed on the skin until it bends. Not felt at 2 or more sites means that feeling is lost.', b, 516)
_ahn13()

# Chapter 14
def _ahn14():
    """NUR202 chapter 14 diagrams: checks after thyroid surgery, and the steroid sick-day steps."""
    def box14(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'): return B(x, y, w, h, f, 12, st, 2) + T(x+w/2, y+h/2, s, z, k, c)

    # ah14-neckcheck: four checks after thyroid surgery
    b = T(400, 28, 'After thyroid surgery: check four things', 21, 700)
    # head and neck in the middle
    b += O(400, 128, 52, '#e9c4a2') + B(372, 170, 56, 92, '#e9c4a2', 10) + P('M300 300 Q300 256 372 250 H428 Q500 256 500 300 Z', SKY)
    b += B(366, 214, 68, 16, '#fff', 6, '#9aa7b8', 2) + L(372, 222, 428, 222, c=HOT, w=3, dash='5 4')
    b += T(400, 330, 'Sit up 45° or more,|neck supported', 15.5, 600)
    items = [
        (24, 58, 'Breathing', 'Noisy breathing (stridor),|breathless', '#fde3de', (372, 200)),
        (24, 216, 'Neck swelling', 'Tight neck, hard to swallow.|A dry dressing can mislead', '#fde3de', (372, 222)),
        (556, 58, 'Voice', 'Hoarse or weak voice', SUN, (428, 200)),
        (556, 216, 'Calcium', 'Tingling lips and fingers,|cramps: day 1 to 3', SUN, (428, 222)),
    ]
    for x, y, h, s, f, (tx, ty) in items:
        b += B(x, y, 220, 118, f, 12) + T(x+110, y+28, h, 18, 700) + T(x+110, y+76, s, 15)
        sx = x+220 if x < 400 else x
        b += L(sx, y+59, tx, ty, c='#5b6b7f', w=2)
    b += B(24, 372, 752, 52, NAVY, 12) + T(400, 398, 'Swelling with hard breathing: call the surgeon at once. Airway first.', 16.5, 700, '#fff')
    save('ah14-neckcheck', 14, 'After thyroid surgery: check four things', 'A head and neck with a wound on the front of the neck. Four boxes point to it: breathing (stridor), neck swelling from bleeding although the dressing may be dry, a hoarse voice, and tingling from low calcium on day 1 to 3. The patient sits up at 45 degrees or more.', b, 440)

    # ah14-sickday: steroid sick-day steps
    b = T(400, 28, 'Steroid sick-day rules: more stress needs more steroid', 21, 700)
    steps = [
        ('Well', 'Usual dose|every day.|Never stop|suddenly', MINT),
        ('Fever or|infection', 'Extra dose|as in your plan,|until well', SOFT),
        ('Vomited|once', 'Take the|repeat dose|in your plan', SUN),
        ('Vomited|again', 'Emergency|injection, and|go to hospital', '#fbc4b8'),
        ('Collapse,|confused', 'Hydrocortisone|100 mg IV or IM,|ambulance', HOT),
    ]
    for i, (h, s, f) in enumerate(steps):
        x = 14 + i*156; y = 300 - i*56; c = '#2b0b00' if i == 4 else INK
        b += B(x, y+140, 148, 452-y-140, '#eef2f7', 0) if y+150 < 452 else ''
        b += B(x, y, 148, 150, f, 12) + T(x+74, y+30, h, 16, 700, c) + T(x+74, y+104, s, 14.5, 400, c)
        if i < 4: b += L(x+120, y-6, x+150, y-40, c=INK, w=3, arr=True)
    b += L(14, 452, 786, 452, c='#9aa7b8', w=2)
    b += T(400, 482, 'Always carry the steroid card. Tell staff before any operation, procedure or birth.', 16, 600)
    save('ah14-sickday', 14, 'Steroid sick-day rules', 'Five steps that rise like stairs: well, usual dose; fever or infection, extra dose by plan; vomited once, repeat dose; vomited again, emergency injection and hospital; collapse or confusion, hydrocortisone 100 mg IV or IM and an ambulance.', b, 502)
_ahn14()
