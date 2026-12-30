"""Original diagrams for NUR203 Adult Health Nursing II. Loaded by figures.py. Each chapter runs in its own function, so that its helper names do not change those of other courses."""

# Chapter 1
def _sg01():
    # NUR203 chapter 1: care before surgery
    def sg1box(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK): return B(x, y, w, h, f, 10) + T(x+w/2, y+h/2, s, z, k, c)

    # fasting timeline for an anaesthetic at 14:00
    b = T(400, 26, 'Fasting for an anaesthetic at 14:00 (healthy adult)', 21, 700)
    x0, px = 250, 50  # 04:00 at x0, 50 px per hour
    hx = lambda h: x0 + (h-4)*px
    for h in range(4, 15, 2): b += L(hx(h), 60, hx(h), 300, c='#c9d6e6', w=2) + T(hx(h), 318, f'{h:02d}:00', 15, 600)
    rows = [('Fatty food, meat', 6, '8 hours'), ('Light meal, milk', 8, '6 hours'), ('Clear fluids,|carbohydrate drink', 12, '2 hours')]
    for i, (s, stop, gap) in enumerate(rows):
        y = 78 + i*74
        b += T(20, y+24, s, 16, 700, a='start')
        b += B(hx(4), y, hx(stop)-hx(4), 48, MINT, 0) + B(hx(stop), y, hx(14)-hx(stop), 48, '#fde3de', 0)
        b += T((hx(4)+hx(stop))/2, y+24, 'May eat' if i < 2 else 'May drink', 15, 600) + T((hx(stop)+hx(14))/2, y+24, 'Stop: ' + gap if i < 2 else 'Stop|2 hours', 15, 700, '#8a1c0c')
    b += L(hx(14), 56, hx(14), 300, c=HOT, w=5) + T(hx(14)-6, 48, 'Anaesthetic', 15, 700, '#b53c12', 'end')
    b += B(20, 340, 760, 70, SOFT, 10) + T(400, 362, 'Chewing gum: out before the anaesthetic. Slow stomach (diabetes, pregnancy,', 15, 600) + T(400, 388, 'obstruction, emergency, GLP-1 injections): the anaesthetist may ask for longer.', 15, 600)
    save('sg01-fasting', 1, 'Fasting for an anaesthetic at 14:00', 'Timeline from 04:00 to 14:00 for a healthy adult before planned surgery: fatty food and meat until 06:00, a light meal or milk until 08:00, and clear fluids or a carbohydrate drink until 12:00. Slow stomach may need longer fasting.', b, 424)

    # consent check by the nurse
    b = T(400, 26, 'The nurse checks that consent is real', 21, 700)
    b += sg1box(200, 50, 400, 74, 'Ask: "Tell me in your own words what|the doctor will do, and on which side."', SOFT, 16, 600)
    b += L(400, 124, 400, 150, w=3, arr=True)
    qs = ['Knows the operation and side?', 'Knows why, the main risks|and other choices?', 'Decides freely, alert, no sedative?', 'Form complete, matches the list?']
    for i, s in enumerate(qs):
        y = 156 + i*58; b += B(200, y, 400, 48, '#fff', 10, NAVY, 2) + T(400, y+24, s, 15.5, 600)
    b += L(200, 267, 160, 267, w=3, arr=True) + L(600, 267, 640, 267, w=3, arr=True)
    b += B(16, 186, 140, 184, MINT, 12) + T(86, 210, 'All yes', 17, 700, '#14532d') + T(86, 286, 'Witness if|asked; keep|checking up|to theatre', 15, 400, INK)
    b += B(644, 186, 140, 184, '#fde3de', 12) + T(714, 210, 'Any no', 17, 700, '#8a1c0c') + T(714, 286, 'STOP. Tell|nurse in charge,|call surgeon,|interpreter', 15, 600, INK)
    b += B(150, 400, 500, 40, NAVY, 10) + T(400, 420, 'A signature alone is not consent', 17, 700, '#fff')
    save('sg01-consent', 1, 'The nurse checks that consent is real', 'The nurse asks the patient to explain the operation in their own words, then checks four points: the operation and side, why and the main risks, a free and alert decision, and a complete form. All yes: continue to check up to theatre. Any no: stop and call the surgeon.', b, 456)
_sg01()

# Chapter 2
def _sg02():
    # NUR203 chapter 2: care during surgery
    def sg2person(x, y, s, f, tc='#fff', lx=0, ly=44):
        return O(x, y, 24, f, '#fff', 3) + T(x+lx, y+ly, s, 15, 700, INK)

    # theatre layout seen from above
    b = T(400, 24, 'Who stands where in theatre', 21, 700)
    b += B(20, 44, 760, 396, '#f7fbff', 14, '#9fb6cf', 2)
    b += f'<rect x="250" y="70" width="400" height="300" rx="18" fill="#e3effc" stroke="{SKY}" stroke-width="3" stroke-dasharray="10 7"/>'
    b += T(320, 92, 'Sterile zone', 15, 700, '#1b5fae')
    b += B(280, 190, 270, 74, '#fff', 30, NAVY, 3) + O(312, 227, 20, SKIN) + T(440, 227, 'Patient on the table', 15, 600)
    b += B(36, 184, 100, 86, '#d9d2f5', 10) + T(86, 227, 'Anaesthesia|machine', 15, 600)
    b += sg2person(190, 150, 'Anaesthetist', '#7b5cd6', ly=-40) + sg2person(190, 304, 'Anaesthetic|nurse', '#7b5cd6', ly=48)
    b += sg2person(430, 150, 'Surgeon', NAVY, ly=-38) + sg2person(430, 304, 'Assistant', NAVY, ly=40)
    b += B(586, 130, 50, 196, '#fff', 8, '#9fb6cf', 2) + T(611, 228, 'Trolley', 15, 600)
    b += sg2person(540, 150, 'Scrub|nurse', SKY, ly=-44)
    b += sg2person(714, 330, 'Circulating|nurse', HOT, ly=-60)
    b += B(668, 130, 96, 70, SUN, 10) + T(716, 165, 'Count|board', 15, 700)
    for x, f, s in [(40, '#7b5cd6', 'Anaesthesia team'), (210, NAVY, 'Surgeons'), (322, SKY, 'Scrub nurse'), (452, HOT, 'Circulating nurse')]:
        b += O(x, 414, 9, f) + T(x+16, 414, s, 15, 600, INK, 'start')
    b += B(700, 398, 66, 32, '#8a5a35', 4) + T(733, 414, 'Door', 15, 700, '#fff')
    save('sg02-theatre', 2, 'Who stands where in theatre', 'Theatre seen from above. The patient lies on the table inside a dashed sterile zone with the surgeon, assistant, scrub nurse and instrument trolley. The anaesthetist and anaesthetic nurse are at the head beside the anaesthesia machine, outside the sterile zone. The circulating nurse works outside the sterile zone, near the count board and the closed door.', b, 450)

    # when to count
    b = T(400, 26, 'Count together, aloud, at five moments', 21, 700)
    st = [('1', 'Before the|operation'), ('2', 'Before closing a|cavity in a cavity'), ('3', 'Before the|wound is closed'), ('4', 'At skin|closure'), ('5', 'Permanent relief|of a nurse')]
    b += L(70, 110, 730, 110, c='#9fb6cf', w=6)
    for i, (n, s) in enumerate(st):
        x = 80 + i*160
        b += O(x, 110, 26, HOT if i < 4 else SUN, '#fff', 3) + T(x, 110, n, 20, 700) + T(x, 172, s, 15, 600)
    b += B(20, 216, 760, 44, SOFT, 10) + T(400, 238, 'Swabs, sharps and small items at all five. Instruments at 1, 3 and 5.', 16, 700)
    b += T(400, 290, 'If a count is wrong', 19, 700, '#8a1c0c')
    wr = [('Tell the surgeon:|stop closing', '#fde3de'), ('Search wound,|field, floor, bins', '#fde3de'), ('Count again|together', '#fde3de'), ('Not found: X-ray|before closing', '#fde3de'), ('Record and|report', SOFT)]
    for i, (s, f) in enumerate(wr):
        x = 20 + i*156
        b += B(x, 312, 140, 78, f, 10) + T(x+70, 351, s, 15, 600)
        if i < 4: b += L(x+141, 351, x+154, 351, w=3, arr=True)
    save('sg02-count', 2, 'Count together, aloud, at five moments', 'Five count moments: before the operation, before closing a cavity within a cavity, before closing the wound, at skin closure, and when the scrub or circulating nurse is permanently relieved. If the count is wrong: tell the surgeon, search, count again, X-ray before closing if not found, record and report.', b, 410)
_sg02()

# Chapter 3
def _sg03():
    # NUR203 chapter 3: anaesthesia and recovery

    # airway sounds
    b = T(400, 26, 'Look and listen: the sound shows the airway problem', 21, 700)
    cards = [('Snoring', 'Tongue blocks|the throat', 'Chin lift or|jaw thrust,|side position', SUN),
             ('Gurgling', 'Fluid, blood|or vomit', 'Suction the|mouth, turn|on the side', '#ffd3c4'),
             ('Crowing', 'Vocal cords|in spasm or|swollen', 'Call the|anaesthetist,|100% oxygen', '#ffab8a'),
             ('Silence', 'Chest moves,|no air: total|blockage', 'Emergency:|open airway,|bag and mask', HOT)]
    for i, (h, c, a, f) in enumerate(cards):
        x = 16 + i*196
        b += B(x, 52, 180, 58, f, 12) + T(x+90, 81, h, 19, 700, '#2b0b00')
        b += T(x+90, 128, 'Cause', 15, 700, '#5b7594') + B(x, 140, 180, 92, SOFT, 10) + T(x+90, 186, c, 15, 600)
        b += L(x+90, 236, x+90, 256, w=3, arr=True)
        b += T(x+90, 276, 'Act now', 15, 700, '#5b7594') + B(x, 288, 180, 92, '#fff', 10, NAVY, 2) + T(x+90, 334, a, 15, 600)
    b += B(16, 396, 768, 44, NAVY, 10) + T(400, 418, 'Slow, shallow breaths and hard to wake: count for a full minute and call', 16, 700, '#fff')
    save('sg03-airway', 3, 'The sound shows the airway problem', 'Four cards. Snoring: the tongue blocks the throat, so chin lift or jaw thrust. Gurgling: fluid in the throat, so suction and side position. Crowing: vocal cords in spasm or swollen, so call the anaesthetist and give 100% oxygen. Silence with chest movement: total blockage, an emergency.', b, 452)

    # modified Aldrete score
    b = T(400, 24, 'Modified Aldrete score: ready to leave recovery?', 21, 700)
    cols = [(176, '2 points', MINT), (378, '1 point', SUN), (580, '0 points', '#fde3de')]
    for x, h, f in cols: b += B(x, 44, 196, 36, f, 8) + T(x+98, 62, h, 16, 700)
    rows = [('Activity', 'Moves 4 limbs', 'Moves 2 limbs', 'Moves no limb'),
            ('Breathing', 'Deep breaths,|coughs freely', 'Short of breath|or shallow', 'Not breathing'),
            ('Circulation', 'Pressure within 20%|of the value before', 'Pressure 20 to 49%|different', 'Pressure 50% or|more different'),
            ('Consciousness', 'Fully awake', 'Wakes when called', 'No response'),
            ('Oxygen', 'Above 92% on air', 'Needs oxygen to|stay above 90%', 'Below 90%|with oxygen')]
    for j, (h, *c) in enumerate(rows):
        y = 88 + j*62
        b += B(16, y, 154, 56, NAVY, 8) + T(93, y+28, h, 16, 700, '#fff')
        for (x, _, f), s in zip(cols, c): b += B(x, y, 196, 56, '#fff', 8, '#c9d6e6', 2) + T(x+98, y+28, s, 15, 600)
    b += B(16, 404, 760, 44, SOFT, 10) + T(396, 426, 'Total 9 or 10: usually ready for the ward, if the other criteria are met', 16, 700)
    save('sg03-aldrete', 3, 'Modified Aldrete score', 'Table of the modified Aldrete score. Activity, breathing, circulation, consciousness and oxygen saturation each score 2, 1 or 0 points. A total of 9 or 10 usually means the patient is ready for the ward, if the other discharge criteria are met.', b, 462)
_sg03()

# Chapter 4
def _sg04():
    # NUR203 chapter 4: care after surgery

    # trend of Mr. Diallo: pulse rises while pressure holds
    b = T(400, 24, 'The pulse speaks first: Mr. Diallo, day 1', 21, 700)
    X = [150, 280, 410, 540, 670]; tm = ['22:00', '00:00', '02:00', '04:00', '06:00']
    yv = lambda v: 380 - (v-60)*2.6   # 60 at y=380, 180 at y=68
    b += L(100, 64, 100, 380, 730, 380, w=2.5)
    for v in (60, 80, 100, 120, 140, 160): b += L(100, yv(v), 730, yv(v), c='#e3ebf5', w=1.5) + T(88, yv(v), str(v), 15, 600, INK, 'end')
    for x, t in zip(X, tm): b += T(x, 402, t, 15, 600)
    pul = [82, 86, 88, 104, 118]; sys_ = [120, 118, 116, 114, 112]
    b += L(*[c for x, v in zip(X, pul) for c in (x, yv(v))], c=HOT, w=5) + L(*[c for x, v in zip(X, sys_) for c in (x, yv(v))], c=SKY, w=5)
    for x, v in zip(X, pul): b += O(x, yv(v), 8, HOT, '#fff', 2)
    for x, v in zip(X, sys_): b += O(x, yv(v), 8, SKY, '#fff', 2)
    b += T(690, yv(118)-28, 'Pulse 118', 16, 700, '#b53c12') + T(690, yv(112)+30, 'Systolic 112', 16, 700, '#1b5fae')
    b += B(150, 70, 300, 64, '#fff4ef', 10, HOT, 2) + T(300, 102, 'Drain 50 mL → 400 mL|Thirsty, "I feel strange"', 15, 600)
    b += B(110, 418, 620, 36, NAVY, 8) + T(420, 436, 'Act on the trend: call now, before the pressure falls', 16, 700, '#fff')
    save('sg04-trend', 4, 'The pulse speaks first', 'Chart of pulse and systolic pressure from 22:00 to 06:00. The pulse rises from 82 to 118 while the systolic pressure stays near 112 to 120. The drain rises from 50 to 400 mL and the patient is thirsty. Act on the trend before the pressure falls.', b, 466)

    # VTE prevent and recognise
    b = T(400, 24, 'Clots after surgery: prevent, then recognise', 21, 700)
    b += T(200, 62, 'Prevent', 19, 700, '#14532d')
    prev = [('Assess clot and bleeding|risk on admission', MINT), ('Walk early, move the feet,|drink enough', MINT), ('Stockings fitted to size,|or pump sleeves', MINT), ('Anticoagulant by order;|watch for bleeding', MINT)]
    for i, (s, f) in enumerate(prev):
        y = 80 + i*86; b += B(30, y, 340, 70, f, 12) + O(64, y+35, 18, '#1f7a4d') + T(64, y+35, str(i+1), 17, 700, '#fff') + T(220, y+35, s, 15.5, 600)
    b += T(600, 62, 'Recognise', 19, 700, '#8a1c0c')
    b += B(420, 80, 350, 150, SOFT, 12) + T(595, 104, 'Clot in the leg (DVT)', 17, 700) + T(595, 170, 'One calf swollen, painful,|warm, red. Sometimes no signs.|Do not rub. Report now.', 15.5, 600)
    b += B(420, 246, 350, 150, '#fde3de', 12, HOT, 3) + T(595, 270, 'Clot in the lung (PE)', 17, 700, '#8a1c0c') + T(595, 336, 'Sudden breathlessness, chest|pain, fast pulse, low SpO₂.|EMERGENCY: call, oxygen, stay.', 15.5, 600)
    b += B(30, 420, 740, 36, NAVY, 8) + T(400, 438, 'No stockings in leg artery disease, neuropathy, fragile skin or severe swelling', 15.5, 700, '#fff')
    save('sg04-vte', 4, 'Clots after surgery: prevent, then recognise', 'Four prevention steps: assess risk on admission, walk early and drink, fitted stockings or pump sleeves, anticoagulant by order. Signs of a clot in the leg: one swollen, painful, warm calf. Signs of a clot in the lung: sudden breathlessness, chest pain, fast pulse, low SpO2, an emergency.', b, 468)
_sg04()

# Chapter 5
def _sg05():
    # NUR203 chapter 5: checking a wound drain, checking a stoma and fitting the pouch
    RED5, GREEN5, BROWN5, PALE5 = '#c62828', '#4f8a2b', '#7a4a1e', '#f3e6a8'

    def box5(x, y, w, h, head, text, fill=SOFT, edge=NAVY):
        return B(x, y, w, h, fill, 10, edge, 2) + T(x+14, y+24, head, 16, 700, INK, 'start') + T(x+14, y+54 if '|' not in text else y+62, text, 14.5, 400, INK, 'start')

    # 1 checking a drain
    b = T(400, 28, 'Check a drain from the skin to the bag', 21, 700)
    # body side with wound and tube
    b += P('M40 70 H300 Q318 150 300 230 H40 Z', '#e9c9a8')
    b += T(120, 100, 'Abdomen', 15, 700, INK)
    b += B(178, 140, 60, 16, '#ffffff', 4, '#8a6a4a', 2)
    b += L(208, 148, 208, 250, 186, 330, 186, 360, c='#9aa7b8', w=9)
    b += B(126, 360, 120, 130, '#fde3de', 14, NAVY, 2) + B(132, 412, 108, 72, '#e8a0a0', 10)
    b += L(126, 410, 246, 410, c=NAVY, w=2, dash='5 4') + T(186, 396, '18:00', 14.5, 700)
    # numbered points
    pts = [(208, 148, 1), (232, 186, 2), (203, 290, 3), (248, 372, 4), (186, 452, 5)]
    for x, y, n in pts:
        b += O(x, y, 13, HOT, '#fff', 2) + T(x, y, str(n), 14.5, 700, '#fff')
    items = [('1. Site', 'Dry? Red? Leaking?'), ('2. Fixed', 'Stitch and tape hold it'), ('3. Tube', 'Not bent, not pulled'), ('4. Bag below wound', 'Suction bottle squeezed'), ('5. Fluid', 'Amount, colour, smell;|mark the level and time')]
    for i, (h, s) in enumerate(items):
        y = 60 + i*84
        b += box5(330, y, 210, 96 if i == 4 else 76, h, s)
    b += T(668, 62, 'What the fluid tells you', 16, 700)
    cols = [(PALE5, 'Pale yellow', 'Expected', INK), ('#f2b8b8', 'Pink, getting paler', 'Expected', INK), (RED5, 'Fresh red, rising', 'Bleeding: call', '#fff'), (GREEN5, 'Green', 'Bile leak: call', '#fff'), (BROWN5, 'Brown, smells', 'Bowel leak: call', '#fff'), ('#d9d4c4', 'Cloudy, with fever', 'Infection: call', INK)]
    for i, (f, h, s, c) in enumerate(cols):
        y = 80 + i*64
        b += B(556, y, 224, 56, f, 10, NAVY, 1.5) + T(668, y+18, h, 14.5, 700, c) + T(668, y+40, s, 14.5, 400, c)
    b += B(40, 500, 740, 40, NAVY, 10) + T(410, 520, 'Record every amount in the fluid balance chart', 16, 700, '#fff')
    save('sg05-drain', 5, 'Check a drain from the skin to the bag', 'A drawing of the side of an abdomen with a drain from the wound to a bag below it. Five numbered checks: the site, the fixing, the tube, the bag below the wound and the fluid. A colour list says pale yellow and pink fluid are expected, while fresh red blood, green bile, brown fluid that smells and cloudy fluid with fever must be reported.', b, 556)

    # 2 checking a stoma and fitting the pouch
    b = T(400, 28, 'Look at the stoma, then cut the hole to fit', 21, 700)
    st = [('#e2504a', 'Red or pink, moist', 'Healthy', '#1f6b45'), ('#c9a3a8', 'Pale or dusky', 'Report now', '#b53c12'), ('#2b1d1d', 'Black or dark purple', 'Report at once:|no blood supply', '#b53c12')]
    for i, (f, h, s, c) in enumerate(st):
        cx = 140 + i*260
        b += O(cx, 130, 66, '#e9c9a8') + O(cx, 130, 40, f, '#ffffff' if i == 0 else 'none', 3)
        if i == 0: b += O(cx-12, 118, 7, '#ffd0cc')
        b += T(cx, 222, h, 16, 700) + T(cx, 254 if '|' not in s else 262, s, 15.5, 700, c)
    b += L(40, 296, 760, 296, c='#c3cfdc', w=2)
    fits = [('Too large', 'Liquid stool burns|the skin', 54, '#b53c12'), ('Right: 1 to 3 mm larger', 'Skin protected;|stoma not cut', 42, '#1f6b45'), ('Too small', 'The edge cuts|the stoma', 34, '#b53c12')]
    for i, (h, s, r, c) in enumerate(fits):
        cx = 140 + i*260
        b += O(cx, 404, 70, '#e9c9a8') + O(cx, 404, r, '#ffffff', NAVY, 2) + O(cx, 404, 38, '#e2504a')
        if i == 0: b += O(cx, 404, 54, 'none', '#d98a6a', 6) + O(cx, 404, 38, '#e2504a')
        if i == 2: b += O(cx, 404, 38, 'none', '#7a1010', 4) + O(cx, 404, 34, '#e2504a')
        b += T(cx, 502, h, 16, 700, c)
        b += T(cx, 542, s, 15, 400)
    b += T(400, 320, 'Measure with the guide at every change in the first 6 to 8 weeks: the stoma shrinks', 15, 700)
    save('sg05-stoma', 5, 'Look at the stoma, then cut the hole to fit', 'Top row: three stomas. A red or pink moist stoma is healthy. A pale or dusky one and a black or dark purple one must be reported. Bottom row: a pouch hole that is too large leaves skin open to stool, a hole 1 to 3 millimetres larger than the stoma is right, and a hole that is too small cuts the stoma. Measure at every change in the first 6 to 8 weeks.', b, 574)
_sg05()

# Chapter 6
def _sg06():
    # NUR203 chapter 6: the catheter care bundle, KDIGO staging of acute kidney injury

    def box6(x, y, w, h, n, head, text, fill=SOFT):
        return (B(x, y, w, h, fill, 10, NAVY, 2) + O(x+24, y+h/2, 15, HOT, '#fff', 2) + T(x+24, y+h/2, str(n), 15, 700, '#fff')
                + T(x+50, y+22, head, 15.5, 700, INK, 'start') + T(x+50, y+48, text, 14.5, 400, INK, 'start'))

    # 1 catheter bundle
    b = T(400, 28, 'Seven checks for every catheter, every day', 21, 700)
    # bed and patient, side view
    b += B(30, 210, 360, 22, '#c3cfdc', 6) + L(44, 232, 44, 330, c='#8fa9c4', w=8) + L(376, 232, 376, 330, c='#8fa9c4', w=8)
    b += L(20, 330, 400, 330, c='#5b7594', w=4) + T(210, 350, 'Floor', 14.5, 600, '#5b7594')
    b += O(70, 176, 24, SKIN) + L(96, 186, 220, 186, c=SKY, w=36) + L(220, 190, 360, 194, c=SKIN, w=22)
    b += B(96, 164, 280, 14, '#e3effc', 6)
    # catheter tube to bag
    b += L(214, 198, 232, 204, 262, 206, 300, 220, 300, 250, 290, 262, c='#f3c74f', w=5)
    b += B(248, 262, 78, 52, '#f7e9a0', 10, NAVY, 2) + L(287, 314, 287, 322, c=NAVY, w=4)
    b += B(246, 195, 26, 14, '#ffffff', 3, NAVY, 1.5) + L(262, 262, 262, 232, c=NAVY, w=3) + L(312, 262, 312, 232, c=NAVY, w=3)
    # pointer markers
    for x, y, n in [(62, 132, 1), (259, 176, 2), (318, 232, 3), (340, 286, 4), (232, 222, 5), (300, 210, 6), (226, 300, 7)]:
        b += O(x, y, 12, HOT, '#fff', 2) + T(x, y, str(n), 14.5, 700, '#fff')
    items = [('Still needed today?', 'Write the reason'), ('Fixed to the thigh', 'No pull on the bladder neck'), ('Tube without bends', 'Urine must flow freely'),
             ('Bag below the bladder', 'Never on the floor'), ('Closed system', 'Never disconnect the tube'), ('Sample from the port', 'Clean it; sterile syringe'), ('Empty into a clean jug', 'One for each patient')]
    for i, (h, s) in enumerate(items):
        b += box6(420, 50 + i*66, 360, 58, i+1, h, s)
    b += B(30, 380, 360, 140, '#fde3de', 12, '#b53c12', 2) + T(210, 404, 'Do not', 17, 700, '#b53c12')
    b += T(50, 440, 'Wash the meatus with antiseptic', 14.5, 400, INK, 'start') + T(50, 468, 'Change catheters by the calendar', 14.5, 400, INK, 'start') + T(50, 496, 'Wash out the bladder routinely', 14.5, 400, INK, 'start')
    save('sg06-catheter', 6, 'Seven checks for every catheter, every day', 'A patient in bed with a urinary catheter to a bag that hangs on the bed frame below the bladder and above the floor. Seven numbered checks: still needed today, fixed to the thigh, tube without bends, bag below the bladder and off the floor, closed system, sample from the port, empty into a clean jug for each patient. A box lists what not to do: antiseptic on the meatus, changes by the calendar and routine bladder washouts.', b, 530)

    # 2 KDIGO staging
    b = T(400, 28, 'Stage acute kidney injury by the worse of two signs (KDIGO 2012)', 20, 700)
    cols = [('Stage 1', SUN, INK, 'Creatinine 1.5 to 1.9 times|baseline, or up 26.5 µmol/L|in 48 hours', 'Urine below 0.5 mL/kg/h|for 6 to 12 hours'),
            ('Stage 2', '#ffb38a', INK, 'Creatinine 2.0 to 2.9 times|baseline', 'Urine below 0.5 mL/kg/h|for 12 hours or more'),
            ('Stage 3', '#c62828', '#fff', 'Creatinine 3 times baseline,|or 353.6 µmol/L or more,|or dialysis started', 'Urine below 0.3 mL/kg/h|for 24 hours, or none|for 12 hours')]
    base = 400
    for i, (h, f, c, cr, ur) in enumerate(cols):
        x = 28 + i*252; top = 140 - i*44
        b += B(x, top, 240, base - top, f, 12, NAVY, 2) + T(x+120, top+26, h, 19, 700, c)
        b += T(x+120, base-172, cr, 14.5, 400, c) + L(x+20, base-108, x+220, base-108, c=c, w=1.5, dash='5 4') + T(x+120, base-58, ur, 14.5, 400, c)
    b += L(40, 420, 760, 420, c=INK, w=4, arr=True) + T(400, 444, 'The higher the stage, the more injured the kidney: act faster', 16, 700)
    b += B(28, 466, 744, 54, SOFT, 10) + T(400, 493, 'Mr. Wang: 90 mL ÷ 60 kg ÷ 6 h = 0.25 mL/kg/h for 6 hours  →  stage 1 by urine. Report now.', 15.5, 700)
    save('sg06-aki', 6, 'Stage acute kidney injury by the worse of two signs', 'Three columns that rise from stage 1 to stage 3. Each gives the creatinine limit and the urine limit of the KDIGO 2012 criteria. An example: 90 millilitres in 6 hours for a patient of 60 kilograms is 0.25 millilitres per kilogram each hour, which is stage 1 by urine.', b, 534)
_sg06()

# Chapter 7
def _sg07():
    # NUR203 chapter 7: continuous bladder irrigation, the painful scrotum

    # 1 continuous bladder irrigation
    b = T(400, 28, 'Bladder irrigation: watch the colour, count the true urine', 21, 700)
    # pole and irrigation bag
    b += L(70, 60, 70, 300, c='#8fa9c4', w=6) + L(50, 64, 110, 64, c='#8fa9c4', w=6)
    b += B(82, 74, 64, 92, '#eef6ff', 10, NAVY, 2) + T(114, 112, 'Saline', 14.5, 700) + T(114, 134, 'in', 14.5, 400)
    b += L(114, 166, 114, 216, 168, 236, c=SKY, w=5, arr=True)
    # bladder with catheter
    b += O(224, 250, 58, '#f6d3d3', NAVY, 2) + T(224, 230, 'Bladder', 14.5, 700)
    b += L(224, 300, 224, 330, c='#f3c74f', w=10)
    b += L(224, 330, 224, 360, 270, 392, c='#e0a3a3', w=6, arr=True)
    b += B(270, 380, 104, 92, '#f2b8b8', 10, NAVY, 2) + T(322, 412, 'Drainage', 14.5, 700) + T(322, 436, 'out', 14.5, 400)
    b += T(150, 352, 'Three-way|catheter', 14.5, 600, INK)
    # colour guide
    b += T(600, 64, 'What the drainage shows', 16.5, 700)
    rows = [('#f6c6c6', 'Light pink', 'Rate is right', INK), ('#d9534f', 'Red', 'Run the fluid faster', '#fff'), ('#7a1010', 'Dark red with clots', 'Faster; report if it|does not clear', '#fff'), ('#ffffff', 'Nothing drains, pain', 'STOP the fluid, check|the tube, call', '#b53c12')]
    for i, (f, h, s, c) in enumerate(rows):
        y = 76 + i*82
        b += B(420, y, 360, 76, f, 10, NAVY if i < 3 else '#b53c12', 2 if i < 3 else 3) + T(436, y+22, h, 15.5, 700, c, 'start') + T(436, y+50 if '|' not in s else y+55, s, 14.5, 400, c, 'start')
    b += B(420, 412, 360, 112, SOFT, 12, NAVY, 2) + T(600, 434, 'True urine output', 16, 700)
    b += T(600, 466, 'Drained 2,400 mL', 15, 400) + T(600, 490, '− fluid given 2,000 mL', 15, 400) + T(600, 512, '= urine 400 mL', 15.5, 700, '#1f6b45')
    save('sg07-irrigation', 7, 'Bladder irrigation: watch the colour, count the true urine', 'Saline runs from a bag on a pole into the bladder through a three-way catheter and drains into a bag. A colour guide: light pink means the rate is right, red means run faster, dark red with clots means run faster and report if it does not clear, and no drainage with pain means stop the fluid, check the tube and call. A box shows that 2,400 millilitres drained minus 2,000 millilitres of fluid given equals 400 millilitres of urine.', b, 536)

    # 2 painful scrotum
    b = T(400, 28, 'Sudden pain in a testis is torsion until a surgeon says otherwise', 20, 700)
    cols = [('Testicular torsion', '#fde3de', '#b53c12', ['Sudden, severe pain;|often wakes him', 'Nausea or vomiting', 'Newborns and teenagers', 'Testis may lie high|or across'], 'Call the surgeon now.|No scan delay.'),
            ('Epididymo-orchitis', '#e3effc', NAVY, ['Pain grows over|hours to days', 'Fever, burning urine,|discharge', 'Under 35: often sexually|transmitted infection', 'Over 35: often urinary|infection'], 'Antibiotics by order,|test and treat partners')]
    for i, (h, f, c, items, act) in enumerate(cols):
        x = 20 + i*390
        b += B(x, 52, 370, 330, f, 14, c, 3) + T(x+185, 80, h, 18, 700, c)
        for k, s in enumerate(items):
            y = 100 + k*58
            b += B(x+14, y, 342, 50, '#ffffff', 10) + T(x+185, y+25, s, 14.5, 400)
        b += B(x+14, 334, 342, 40, c, 10) + T(x+185, 354, act.replace('|', ' '), 14.5, 700, '#fff')
    b += T(400, 412, 'Can the testis be saved? Time since the pain began', 16.5, 700)
    segs = [(40, 300, '#1f9d55', '4 to 6 hours: 90 to 100%'), (300, 560, '#f0a030', '12 hours: 20 to 50%'), (560, 760, '#c62828', '24 hours: almost none')]
    for x1, x2, f, s in segs:
        b += B(x1, 432, x2-x1-6, 48, f, 8) + T((x1+x2-6)/2, 456, s, 15, 700, '#fff')
    b += T(400, 508, 'Source: Agency for Clinical Innovation, NSW Health', 14.5, 400, '#5b7594')
    save('sg07-scrotum', 7, 'Sudden pain in a testis is torsion until a surgeon says otherwise', 'Two columns. Testicular torsion: sudden severe pain that often wakes him, nausea or vomiting, newborns and teenagers, testis high or lying across; call the surgeon now, no scan delay. Epididymo-orchitis: pain grows over hours to days, fever, burning urine or discharge, under 35 often a sexually transmitted infection, over 35 often a urinary infection; antibiotics and partner treatment. A time bar: within 4 to 6 hours 90 to 100 percent of testes can be saved, at 12 hours 20 to 50 percent, at 24 hours almost none.', b, 524)
_sg07()

# Chapter 8
def _sg08():
    # NUR203 chapter 8: original diagrams
    def _sg08():
        def box(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'):
            return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)

        # 1 time windows counted from last known well
        b = T(400, 28, 'Count from the last time the patient was normal', 21, 700)
        x0, ph = 60, 85  # 00:00 at x=60, 85 px per hour
        def X(h): return x0 + h*ph
        b += L(X(0), 300, X(8), 300, c=INK, w=3)
        for h in range(9):
            b += L(X(h), 294, X(h), 306, c=INK, w=2) + T(X(h), 324, f'0{h}:00', 14.5)
        # bars
        b += B(X(1), 96, X(5.5)-X(1), 46, SKY, 8) + T((X(1)+X(5.5))/2, 119, 'Clot-dissolving medicine: up to 4.5 h', 16, 700, '#fff')
        b += B(X(1), 156, X(7)-X(1), 46, NAVY, 8) + T((X(1)+X(7))/2, 179, 'Clot removal by catheter: up to 6 h', 16, 700, '#fff')
        b += L(X(7), 179, X(8)-6, 179, c=NAVY, w=3, dash='6 6', arr=True) + T(X(7.55), 214, 'Some:|up to 24 h', 14.5, 600, NAVY)
        # pins
        b += L(X(1), 96, X(1), 300, c='#1f7a4d', w=3) + O(X(1), 300, 9, '#1f7a4d')
        b += L(X(5+10/60), 232, X(5+10/60), 300, c='#b53c12', w=3) + O(X(5+10/60), 300, 9, '#b53c12')
        b += B(X(1)-60, 352, 210, 56, '#e4f5ec', 10, '#1f7a4d') + T(X(1)+45, 380, '01:00 last known well:|talks with his wife', 15, 600, '#14532d')
        b += B(X(5+10/60)-118, 352, 236, 56, '#fde3de', 10, '#b53c12') + T(X(5+10/60), 380, '05:10 found:|weak arm, strange words', 15, 600, '#7a2210')
        b += L(X(5.5), 142, X(5.5), 300, c=SKY, w=2, dash='5 5') + L(X(5+10/60), 250, X(5.5), 250, c='#b53c12', w=4) + T(X(5.33)-150, 252, 'Only 20 minutes left for|the medicine at 05:10', 15, 700, '#b53c12')
        b += T(400, 440, 'Times from NICE NG128 (2019, updated 2025). The stroke team decides; the nurse calls fast.', 15)
        save('sg08-timewindow', 8, 'Count from the last time the patient was normal', 'A time line from midnight to 08:00. The patient was last known well at 01:00 and found at 05:10. A bar shows the clot-dissolving medicine up to 4.5 hours, until 05:30, so only 20 minutes are left at 05:10. A longer bar shows clot removal by catheter up to 6 hours, and for some patients up to 24 hours.', b, 460)

        # 2 signs climb as the pressure rises
        b = T(400, 28, 'Signs climb as the pressure in the skull rises', 21, 700)
        steps = [('Change of mind', 'Restless, confused,|sleepy', SUN, INK), ('Headache and|vomiting', 'Worse lying flat|or in the morning', '#ffc48a', INK),
                 ('Falling GCS', 'New weakness|on one side', '#ff8a65', INK), ('Late: brainstem|is pressed', 'Large fixed pupil,|high pressure,|slow pulse,|irregular breaths', '#c62828', '#fff')]
        for i, (h, s, f, c) in enumerate(steps):
            x = 24 + i*190; top = 300 - i*70; hh = 410 - top
            b += B(x, top, 178, hh, f, 12, NAVY, 2) + T(x+89, top+32, h, 16.5, 700, c) + T(x+89, top+(80 if i < 3 else 118), s, 15, 400, c)
        b += L(40, 238, 330, 120, c=INK, w=4, arr=True) + T(150, 140, 'Pressure rises', 17, 700)
        b += B(24, 424, 752, 50, '#e4f5ec', 10, '#1f7a4d') + T(400, 449, 'Act and call at the first step: head up 30°, neck straight, SBAR', 17, 700, '#14532d')
        save('sg08-pressure', 8, 'Signs climb as the pressure in the skull rises', 'Four steps that rise from left to right: change of mind, then headache and vomiting, then falling GCS and new weakness, and last a large fixed pupil with high pressure, slow pulse and irregular breathing. A note says to act at the first step.', b, 490)

        # 3 care of the unconscious patient
        b = T(400, 28, 'The nurse does what the patient cannot do', 21, 700)
        b += O(400, 268, 92, NAVY) + T(400, 268, 'Unconscious|patient: say|the name before|each touch', 16, 700, '#fff')
        items = [('Airway', 'Side position,|suction, GCS 8: call'), ('Eyes', 'Close lids,|ointment as ordered'), ('Mouth', 'Clean and moist,|head to the side'),
                 ('Skin', 'Turn, check|pressure points'), ('Food and fluid', 'Tube feeds|head up 30°'), ('Bladder, bowel', 'Output chart,|no constipation'),
                 ('Safety', 'Bed low,|no heat packs'), ('Family', 'Explain, let them|help and pray')]
        pos = [(400, 92), (618, 140), (676, 268), (618, 396), (400, 444), (182, 396), (124, 268), (182, 140)]
        for (h, s), (x, y) in zip(items, pos):
            b += L(400 + (x-400)*0.42, 268 + (y-268)*0.42, 400 + (x-400)*0.70, 268 + (y-268)*0.70, c=SKY, w=3)
            b += B(x-96, y-38, 192, 76, SOFT if h != 'Airway' else SUN, 12, NAVY, 2) + T(x, y-17, h, 16, 700) + T(x, y+15, s, 14.5)
        save('sg08-unconscious', 8, 'The nurse does what the patient cannot do', 'A circle for the unconscious patient with eight boxes around it: airway, eyes, mouth, skin, food and fluid, bladder and bowel, safety, and family, each with its main nursing action.', b, 500)
    _sg08()
_sg08()

# Chapter 9
def _sg09():
    # NUR203 chapter 9: original diagrams
    def _sg09():
        # 1 status epilepticus clock
        b = T(400, 28, 'A seizure clock: act at 5 minutes', 21, 700)
        x0, pm = 40, 20  # minute 0 at x=40, 20 px per minute, to 36 min
        def X(m): return x0 + m*pm
        b += B(X(0), 70, X(5)-X(0), 40, SUN, 0) + B(X(5), 70, X(30)-X(5), 40, '#ff8a65', 0) + B(X(30), 70, X(36)-X(30), 40, '#c62828', 0)
        b += T((X(0)+X(5))/2, 90, 'Protect', 14.5, 700) + T((X(5)+X(30))/2, 90, 'Status epilepticus: treat now', 16, 700) + T((X(30)+X(36))/2, 90, 'Harm', 14.5, 700, '#fff')
        b += L(X(0), 130, X(36), 130, c=INK, w=3)
        for m in (0, 5, 10, 15, 20, 25, 30, 35):
            b += L(X(m), 124, X(m), 136, c=INK, w=2) + T(X(m), 152, f'{m} min', 14.5)
        events = [(0, 'Note the time.|Protect head,|side position,|nothing in|the mouth', SOFT),
                  (5, 'Call the team.|Give the first|medicine by|protocol', '#ffe2c2'),
                  (12.5, 'Not stopped|5 to 10 min|later: second|dose', '#ffe2c2'),
                  (20, 'Still not|stopped: next|medicine into|a vein', '#ffe2c2'),
                  (30, 'After 30 min:|lasting brain|damage likely', '#fde3de')]
        for i, (m, s, f) in enumerate(events):
            cx = [92, 246, 400, 554, 708][i]
            b += L(X(m), 160, X(m), 174, cx, 174, cx, 186, c=NAVY, w=2) + B(cx-70, 188, 140, 120, f, 10, NAVY, 2) + T(cx, 248, s, 14.5)
        b += B(40, 326, 720, 52, '#e4f5ec', 10, '#1f7a4d') + T(400, 351, 'After each dose: watch the breathing and saturation, check glucose', 16.5, 700, '#14532d')
        b += T(400, 400, 'Times from ILAE (2015) and NICE NG217 (2022). Follow your hospital protocol.', 15)
        save('sg09-status', 9, 'A seizure clock: act at 5 minutes', 'A time line from 0 to 35 minutes. At 0 note the time and protect. At 5 minutes it is status epilepticus: call the team and give the first benzodiazepine. If the seizure has not stopped 5 to 10 minutes later, a second dose, then a second-line medicine into a vein. After 30 minutes lasting brain damage is likely. After each dose watch the breathing.', b, 420)

        # 2 log roll team seen from above
        b = T(400, 28, 'The log roll: one leader, one body, one command', 21, 700)
        b += B(170, 150, 520, 130, '#f2f5f9', 14, '#8aa0b8', 2)
        b += O(214, 215, 30, SKIN) + B(244, 175, 300, 80, SKY, 18) + B(544, 183, 130, 28, NAVY, 10) + B(544, 219, 130, 28, NAVY, 10)
        b += B(238, 204, 14, 22, '#e9eef5', 4)
        def person(x, y, n, f=SUN):
            return O(x, y, 24, f, NAVY, 2) + T(x, y, str(n), 17, 700)
        b += person(104, 215, 1, '#ffb38a')
        for x, n in [(300, 2), (440, 3), (590, 4)]:
            b += person(x, 316, n)
        b += person(440, 114, 5, MINT)
        b += T(92, 300, 'Leader:|holds the head,|gives every|command', 15, 600)
        b += T(300, 372, 'Shoulder|and chest', 15) + T(440, 372, 'Hip', 15) + T(590, 372, 'Legs', 15)
        b += T(600, 96, 'Checks the back and the skin,|changes the sheet', 15, 600, a='middle')
        b += L(700, 190, 700, 300, c='#b53c12', w=4, arr=True) + T(745, 245, 'Roll|toward|2, 3, 4', 14.5, 700, '#b53c12')
        b += B(40, 410, 720, 50, SOFT, 10) + T(400, 435, '"Ready, steady, roll": head, shoulders and hips turn together', 17, 700)
        save('sg09-logroll', 9, 'The log roll: one leader, one body, one command', 'A patient lies on a bed seen from above. Person 1 at the head holds the head in line and gives every command. Persons 2, 3 and 4 stand on one side at the shoulder, hip and legs and roll the patient toward them. Person 5 on the other side checks the back and the skin.', b, 478)
    _sg09()
_sg09()

# Chapter 10
def _sg10():
    # NUR203 chapter 10: original diagrams
    def _sg10():
        # 1 compartment syndrome: early and late signs
        b = T(400, 28, 'Compartment syndrome: do not wait for the pulse to go', 21, 700)
        b += B(24, 56, 360, 262, '#fff1c9', 14, '#b35a00', 3) + T(204, 84, 'Early: act now', 19, 700, '#7a3d00')
        for i, s in enumerate(['Pain much worse than|the injury suggests', 'Severe pain when you|stretch fingers or toes', 'Pain not helped|by strong medicine']):
            b += B(44, 106+i*68, 320, 58, '#fff', 10) + T(204, 135+i*68, s, 15.5, 600)
        b += B(416, 56, 360, 262, '#fde3de', 14, '#b3261e', 3) + T(596, 84, 'Late: muscle may be dying', 19, 700, '#8a1c14')
        for i, s in enumerate(['Numbness, tingling', 'Weak or no movement', 'Pale, cold, weak or|absent pulse']):
            b += B(436, 106+i*68, 320, 58, '#fff', 10) + T(596, 135+i*68, s, 15.5, 600)
        b += L(386, 187, 412, 187, c=INK, w=4, arr=True)
        acts = ['1. Release all|bandage and|padding to skin', '2. Limb at heart|level, not higher', '3. Call the|surgeon now|(SBAR)', '4. Nothing by|mouth; recheck|in 30 minutes']
        for i, s in enumerate(acts):
            x = 24 + i*190
            b += B(x, 362, 178, 96, '#e4f5ec', 12, '#1f7a4d', 2) + T(x+89, 410, s, 15, 700, '#14532d')
        b += T(400, 482, 'Early signs from BOAST (2014, updated 2025). Check hourly in patients at risk; compare with the other limb.', 14.5)
        save('sg10-nvcheck', 10, 'Compartment syndrome: do not wait for the pulse to go', 'Two boxes. Early signs, act now: pain much worse than the injury, severe pain when fingers or toes are stretched, pain not helped by strong medicine. Late signs, muscle may be dying: numbness, weakness, pale cold limb and weak pulse. Below, four actions: release bandages to the skin, limb at heart level, call the surgeon, nothing by mouth and recheck in 30 minutes.', b, 500)

        # 2 skin traction set-up
        b = T(400, 28, 'Traction works only when the weight hangs free', 21, 700)
        b += L(40, 430, 760, 430, c='#8aa0b8', w=3)
        b += B(60, 232, 540, 34, '#dfe7f0', 8, '#8aa0b8', 2) + L(80, 266, 80, 430, c='#8aa0b8', w=6) + L(580, 266, 580, 430, c='#8aa0b8', w=6)
        # patient lying, head left
        b += O(110, 204, 24, SKIN) + B(136, 186, 200, 46, SKY, 16) + B(330, 200, 220, 26, SKIN, 10)
        b += B(470, 194, 88, 38, '#f5f0e6', 6, '#8a6d3b', 2)  # boot with tapes
        b += O(554, 236, 9, '#c62828')  # heel point
        # rope and pulley
        b += L(558, 213, 652, 213, c=INK, w=3) + L(666, 228, 666, 330, c=INK, w=3)
        b += O(652, 228, 15, '#fff', NAVY, 4) + L(600, 266, 600, 180, 652, 180, 652, 213, c='#8aa0b8', w=5)
        b += B(642, 330, 48, 60, '#5b6b7d', 6) + T(666, 360, 'kg', 15, 700, '#fff')
        # labels
        b += B(430, 62, 230, 62, SOFT, 10) + T(545, 93, 'Rope in the groove;|knots away from pulley', 15, 600) + L(600, 124, 646, 196, c=NAVY, w=2)
        b += B(700, 334, 94, 56, '#e4f5ec', 8, '#1f7a4d') + T(747, 362, 'Hangs|free', 15, 700, '#14532d')
        b += B(160, 62, 236, 62, SOFT, 10) + T(278, 93, 'Body in line; foot|clear of the bed end', 15, 600) + L(320, 124, 420, 196, c=NAVY, w=2)
        b += B(312, 296, 236, 62, '#fde3de', 10) + T(430, 327, 'Check the heel and the|skin under the tapes', 15, 600) + L(500, 296, 550, 246, c=NAVY, w=2)
        b += B(100, 296, 190, 62, '#fff1c9', 10) + T(195, 327, 'Never lift the|weight without order', 15, 600)
        b += T(400, 462, 'Wrong: a weight on the floor or on the bed pulls nothing.', 16, 700, '#b53c12')
        save('sg10-traction', 10, 'Traction works only when the weight hangs free', 'Side view of a patient in skin traction. A rope runs from a boot on the leg over a pulley at the end of the bed to a weight that hangs free above the floor. Labels: rope in the groove, body in line, check the heel and the skin under the tapes, never lift the weight without an order. A weight on the floor or bed pulls nothing.', b, 480)
    _sg10()
_sg10()

# Chapter 11
def _sg11():
    def _sg11():
        # NUR203 chapter 11: skin conditions and burns. Own helpers only.
        SK = '#f6d5b8'
        def sg11body(cx, y, view):
            b = T(cx, y, view, 18, 700)
            b += O(cx, y+48, 28, SK, NAVY, 2) + T(cx, y+48, '4.5%', 15, 700)
            b += B(cx-46, y+82, 92, 150, SK, 10, NAVY, 2) + T(cx, y+157, '18%', 20, 700)
            for s in (-1, 1):
                ax = cx + s*67 - 17
                b += B(ax, y+84, 34, 150, SK, 10, NAVY, 2)
                b += T(cx + s*108, y+150, '4.5%', 15, 700)
                b += L(cx + s*86, y+150, cx + s*91, y+150, w=2)
                lx = cx + s*29 - 17
                b += B(lx, y+240, 34, 170, SK, 10, NAVY, 2) + T(lx+17, y+325, '9%', 16, 700)
            if view == 'Front':
                b += B(cx-12, y+232, 24, 22, '#ffe9a8', 4, NAVY, 2) + T(cx, y+268, '1%', 14.5, 700)
            return b
        b = T(400, 26, 'The rule of nines for an adult', 21, 700)
        b += sg11body(135, 52, 'Front') + sg11body(400, 52, 'Back')
        b += T(267, 492, 'Whole arm 9%. Whole leg 18%. Front and back of the trunk 18% each.', 15, 600)
        # hand
        hx, hy = 540, 70
        b += B(hx, hy, 240, 200, '#f7fbff', 12, SKY)
        b += T(hx+120, hy+24, 'The palm method', 16, 700)
        px = hx+90
        for i in range(4): b += B(px+i*16, hy+44, 13, 52, SK, 6, NAVY, 1.5)
        b += B(px, hy+90, 62, 60, SK, 10, NAVY, 1.5) + L(px+4, hy+120, px-18, hy+98, c=NAVY, w=13) + L(px+4, hy+120, px-18, hy+98, c=SK, w=9)
        b += T(hx+120, hy+174, "Patient's own hand, palm|and fingers: about 1%", 15)
        # child
        b += B(hx, hy+214, 240, 96, '#fff8e8', 12, SUN)
        b += T(hx+120, hy+238, 'A child is different', 16, 700) + T(hx+120, hy+280, 'Head about 18%|Each leg about 13.5%', 15)
        # example
        b += B(hx, hy+324, 240, 100, '#fde3de', 12, HOT)
        b += T(hx+120, hy+348, 'Mrs. Rahman', 16, 700) + T(hx+120, hy+392, 'Front of trunk 18%|+ right arm 9% = 27%', 15)
        save('sg11-ruleofnines', 11, 'The rule of nines for an adult', 'Front and back of an adult body. Head 4.5% on each side, each arm 4.5% on each side, front and back of the trunk 18% each, each leg 9% on each side, genital area 1%. A hand with palm and fingers is about 1%. In a child the head is about 18% and each leg about 13.5%. Example: front of trunk and right arm make 27%.', b, 510)

        # fluid plan
        b = T(400, 26, 'Fluid for Mrs. Rahman by the Parkland formula', 21, 700)
        b += B(40, 48, 720, 46, SOFT, 10) + T(400, 71, '4 mL  ×  60 kg  ×  27%  =  6,480 mL in the first 24 hours', 17, 700)
        x0, k = 50, 700/24
        X = lambda h: x0 + h*k
        b += B(X(0), 150, X(2)-X(0), 70, '#d9d9d9', 0) + B(X(2), 150, X(8)-X(2), 70, HOT, 0) + B(X(8), 150, X(24)-X(8), 70, MINT, 0)
        b += L(X(0), 150, X(24), 150, X(24), 220, X(0), 220, X(0), 150, w=2)
        b += T((X(2)+X(8))/2, 185, '3,240 mL in 6 h|= 540 mL/h', 15.5, 700, '#2b0b00')
        b += T((X(8)+X(24))/2, 185, 'Second half: 3,240 mL in 16 h = about 203 mL/h', 16, 700)
        b += T(X(1), 132, 'Before|arrival', 14.5, 600)
        for h, s in [(0, 'Burn|08:00'), (2, 'Arrival|10:00'), (8, '8 h|16:00'), (24, '24 h|08:00')]:
            b += L(X(h), 220, X(h), 236, w=3) + T(X(h), 258, s, 15, 700)
        b += T((X(2)+X(8))/2, 128, 'First half by 8 h', 15, 700)
        rows = [('The clock starts at|the burn, not at arrival', SUN), ('Measure urine every hour.|Target 0.5 mL/kg/h|= 30 mL/h', SOFT), ('Urine low? Check the|catheter, report with SBAR,|change fluid by order', '#fde3de')]
        for i, (s, f) in enumerate(rows):
            x = 40 + i*244
            b += B(x, 298, 232, 76, f, 12, NAVY) + T(x+116, 336, s, 15)
        b += T(400, 410, 'Newer guidance starts at 2 mL × kg × % for adults. Follow your hospital\'s protocol.', 15.5, 600)
        save('sg11-fluidplan', 11, 'Fluid for Mrs. Rahman by the Parkland formula', 'A 24-hour time line from the burn at 08:00. Arrival at 10:00. The first half, 3,240 mL, runs from 10:00 to 16:00 at 540 mL per hour. The second half, 3,240 mL, runs over 16 hours at about 203 mL per hour. The clock starts at the burn. Urine is measured every hour with a target of 30 mL per hour. Newer guidance starts at 2 mL.', b, 430)
    _sg11()
_sg11()

# Chapter 12
def _sg12():
    def _sg12():
        # NUR203 chapter 12: eye conditions. Own helpers only.
        # sg12-trachoma
        b = T(400, 26, 'How trachoma blinds, and how SAFE stops it', 21, 700)
        steps = [('Infection again|and again', 'TF, TI', SOFT), ('Scars inside|the upper lid', 'TS', SOFT), ('Lashes turn in|and rub the eye', 'TT', SUN), ('Cloudy|cornea', 'CO', '#fde3de'), ('Blindness', 'Hard to|reverse', HOT)]
        for i, (h, g, f) in enumerate(steps):
            x = 10 + i*158
            dark = f == HOT
            b += B(x, 56, 146, 130, f, 12, NAVY) + T(x+73, 98, h, 16, 700, '#2b0b00' if dark else INK) + T(x+73, 152, g, 15, 600 if i < 4 else 400, '#2b0b00' if dark else INK)
            if i < 4: b += L(x+147, 121, x+155, 121, w=3, arr=True)
        b += T(400, 214, 'WHO grades: TF follicles, TI intense inflammation, TS scarring, TT trichiasis, CO corneal opacity', 15, 600)
        safe = [('S', 'Surgery', 'Turns the lid out|for trichiasis'), ('A', 'Antibiotics', 'Azithromycin for|whole communities'), ('F', 'Face washing', 'Clean eyes and|noses of children'), ('E', 'Environment', 'Water and|latrines')]
        for i, (k, h, s) in enumerate(safe):
            x = 10 + i*197
            b += B(x, 240, 185, 132, MINT if i else '#fff8e8', 12, '#1f7a4d' if i else SUN, 2) + O(x+34, 274, 22, NAVY) + T(x+34, 274, k, 20, 700, '#fff') + T(x+118, 274, h, 16, 700) + T(x+92, 334, s, 15)
        b += T(400, 400, 'A, F and E stop new infection. S protects an eye that is already damaged.', 16, 700)
        save('sg12-trachoma', 12, 'How trachoma blinds, and how SAFE stops it', 'Five steps: repeated infection (TF, TI), scars inside the upper lid (TS), lashes turn in and rub the eye (TT), cloudy cornea (CO), blindness. Below, SAFE: surgery turns the lid out, antibiotics such as azithromycin for whole communities, face washing for children, water and latrines.', b, 420)

        # sg12-aftercataract
        b = T(400, 26, 'Home care after cataract surgery', 21, 700)
        cols = [('Do', MINT, '#1f7a4d', ['Shield at night,|about a week', 'Drops exactly as|prescribed', 'Wash hands first', 'Clean lids with boiled,|cooled water, inner|corner outwards']),
                ('Avoid', '#fff1c9', '#b07a00', ['Rubbing or pressing|the eye', 'Soap and water|in the eye', 'Heavy lifting and|bending', 'Swimming and dust,|about a month']),
                ('Come back at once', '#fde3de', HOT, ['More pain', 'Worse sight after|it was better', 'More redness, swollen|lid, sticky discharge', 'Flashes, new floaters|or a shadow'])]
        for i, (h, f, s, items) in enumerate(cols):
            x = 12 + i*262
            b += B(x, 52, 252, 310, f, 14, s, 3) + T(x+126, 80, h, 18, 700)
            y = 128
            for it in items:
                n = it.count('|') + 1
                b += O(x+22, y, 5, s) + T(x+136, y + (n-1)*9.4, it, 15, 400)
                y += 26 + n*19
        b += T(400, 392, 'Mild grittiness and watering are normal. Follow your own eye unit\'s leaflet: times differ.', 15.5, 600)
        save('sg12-aftercataract', 12, 'Home care after cataract surgery', 'Three columns. Do: shield at night for about a week, drops exactly as prescribed, wash hands first, clean the lids with boiled cooled water from the inner corner outwards. Avoid: rubbing the eye, soap and water in the eye, heavy lifting and bending, swimming and dust for about a month. Come back at once: more pain, worse sight, more redness, swollen lid, sticky discharge, flashes, floaters or a shadow.', b, 412)
    _sg12()
_sg12()

# Chapter 13
def _sg13():
    """Diagrams for NUR203 chapter 13 (ear, nose and throat). Loaded by figures.py."""
    def sg13_box(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, r=10, st='none'): return B(x, y, w, h, f, r, st) + T(x+w/2, y+h/2, s, z, k, c)

    # 1 nosebleed first aid
    b = T(400, 28, 'Stop a nosebleed: lean forward and pinch the soft part', 21, 700)
    for i in range(4):
        x = 14+i*196
        b += B(x, 52, 184, 250, '#f7fbff', 14, NAVY, 2) + O(x+26, 78, 15, SKY) + T(x+26, 79, str(i+1), 16, 700, '#fff')
    # panel 1: person in profile, leaning forward
    x = 14
    b += f'<g transform="translate({x+80} 122) rotate(25)">' + B(-28, 34, 56, 92, SKY, 16) + O(0, 0, 30, '#e8c39e', '#a9744f', 2) + P('M27 -6 L40 8 L27 12 Z', '#e8c39e') + O(10, -6, 3, INK) + '</g>'
    b += O(x+118, 166, 5, '#c62828') + O(x+118, 188, 5, '#c62828') + O(x+118, 210, 5, '#c62828')
    b += T(x+92, 268, 'Sit up and|lean forward', 16, 700)
    # panel 2: nose from the front, pinched at the soft part
    x = 210; cx = x+92
    b += P(f'M{cx-46} 90 Q{cx-56} 200 {cx} 226 Q{cx+56} 200 {cx+46} 90 Z', '#f3dcc4')
    b += P(f'M{cx-9} 100 L{cx+9} 100 L{cx+12} 140 L{cx-12} 140 Z', '#c9a27e')
    b += P(f'M{cx-12} 140 L{cx+12} 140 L{cx+26} 184 Q{cx} 196 {cx-26} 184 Z', '#e8c39e') + O(cx-10, 184, 4, '#7a4a2a') + O(cx+10, 184, 4, '#7a4a2a')
    b += B(cx-58, 158, 34, 20, '#a9744f', 10) + B(cx+24, 158, 34, 20, '#a9744f', 10)
    b += L(cx-10, 108, cx+10, 130, c='#b3261e', w=4) + L(cx+10, 108, cx-10, 130, c='#b3261e', w=4) + T(cx+8, 80, 'Bone: no', 15, 700, '#b3261e', 'start')
    b += T(cx, 244, 'Soft part: yes', 15, 700, '#1f6b45')
    b += T(cx, 278, 'Pinch the soft part', 16, 700)
    # panel 3: spit into a bowl
    x = 406
    b += P(f'M{x+40} 170 Q{x+92} 236 {x+144} 170 Z', '#bfe6d6') + L(x+36, 170, x+148, 170, c='#1f7a4d', w=4)
    b += O(x+80, 150, 5, '#c62828') + O(x+98, 128, 5, '#c62828') + O(x+90, 104, 5, '#c62828')
    b += T(x+92, 262, 'Breathe through|the mouth, spit|into a bowl', 16, 700)
    # panel 4: clock with 15 minutes
    x = 602; cx, cy = x+92, 150
    b += O(cx, cy, 54, '#fff', NAVY, 4) + P(f'M{cx} {cy} L{cx} {cy-50} A50 50 0 0 1 {cx+50} {cy} Z', SUN) + L(cx, cy, cx, cy-40, w=4) + L(cx, cy, cx+32, cy, w=4) + O(cx, cy, 5, INK)
    b += T(cx, 262, '10 to 15 minutes|without letting go', 16, 700)
    b += sg13_box(14, 318, 380, 82, 'Never tip the head back|and never lie flat', '#fde3de', 17, 700, '#8a1c12')
    b += sg13_box(406, 318, 380, 82, 'Call for help: longer than 15 min,|heavy, head injury, dizzy,|or on blood thinners', NAVY, 16, 600, '#fff')
    save('sg13-nosebleed', 13, 'Stop a nosebleed', 'Four steps: sit up and lean forward, pinch the soft part of the nose and not the bone, breathe through the mouth and spit into a bowl, keep the pressure for 10 to 15 minutes. Never tip the head back. Call for help if it lasts longer than 15 minutes, is heavy, follows a head injury, the patient is dizzy or takes blood thinners.', b, 414)

    # 2 airway danger signs
    b = T(400, 28, 'A closing upper airway: see the signs, act at once', 21, 700)
    b += B(14, 52, 370, 352, '#fff4e5', 14, HOT, 2) + T(199, 80, 'Danger signs', 19, 700, '#8a3b00')
    for i, (h, s) in enumerate([('Stridor', 'high, harsh sound|when breathing in'), ('Drooling', 'cannot swallow saliva'), ('Voice', 'muffled, or none'), ('Tripod position', 'sits forward, neck|stretched, mouth open'), ('Late', 'blue lips, sleepy,|falling SpO₂')]):
        y = 98+i*60
        b += B(28, y, 342, 52, '#fde3de' if i == 4 else '#fff', 10) + T(42, y+26, h, 16, 700, '#8a1c12' if i == 4 else INK, 'start') + T(358, y+26, s, 14.5, 400, INK, 'end')
    b += B(398, 52, 388, 352, '#e4f5ec', 14, '#1f7a4d', 2) + T(592, 80, 'Do now', 19, 700, '#14532d')
    for i, s in enumerate(['Call senior help and the|anaesthetist; stay', 'Keep the patient sitting,|in the position they choose', 'Keep calm; no tongue|depressor, no throat swab', 'Oxygen if tolerated,|nothing by mouth', 'Airway trolley and suction|to the bedside; SBAR']):
        y = 98+i*60
        b += B(412, y, 360, 52, '#fff', 10) + O(438, y+26, 15, '#1f7a4d') + T(438, y+27, str(i+1), 16, 700, '#fff') + T(462, y+26, s, 15, 600, INK, 'start')
    b += T(400, 430, 'Causes: epiglottitis, quinsy, neck abscess, allergy, burns, a foreign body, bleeding.', 16, 600)
    save('sg13-airway', 13, 'A closing upper airway', 'Left: danger signs of a blocked upper airway: stridor, drooling, a muffled voice, the tripod position, and late signs of blue lips, sleepiness and falling saturation. Right: call senior help and the anaesthetist, keep the patient sitting, keep calm with no tongue depressor or throat swab, oxygen and nothing by mouth, airway trolley and SBAR.', b, 450)
_sg13()

# Chapter 14
def _sg14():
    """Diagrams for NUR203 chapter 14 (cancer nursing). Loaded by figures.py."""
    def sg14_box(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, r=10, st='none'): return B(x, y, w, h, f, r, st) + T(x+w/2, y+h/2, s, z, k, c)

    # 1 fever after chemotherapy
    b = T(400, 28, 'Fever after chemotherapy is an emergency', 21, 700)
    b += sg14_box(14, 50, 772, 62, 'Temperature 38 °C or more, shivering, or simply feeling unwell|in the days or weeks after chemotherapy', '#fde3de', 17, 700, '#8a1c12')
    b += L(400, 112, 400, 132, w=3, arr=True)
    steps = [('Come now', 'do not wait|for clinic'), ('Vital signs', 'early warning|score, SBAR'), ('Blood cultures', 'and blood count'), ('First IV|antibiotic', 'at once, target|within 1 hour'), ('Watch', 'pressure, urine,|confusion')]
    for i, (h, s) in enumerate(steps):
        x = 14+i*156
        b += B(x, 138, 148, 150, '#fff', 12, NAVY, 2) + O(x+74, 166, 16, NAVY) + T(x+74, 167, str(i+1), 16, 700, '#fff') + T(x+74, 214, h, 17, 700) + T(x+74, 262, s, 14.5)
        if i < 4: b += L(x+149, 213, x+155, 213, w=3, arr=True)
    b += B(14, 306, 772, 96, '#f7fbff', 12, SKY, 2) + T(400, 330, 'Do not', 17, 700, '#b3261e')
    b += T(210, 368, 'wait for the blood count|before the antibiotic', 15.5, 600) + T(590, 368, 'take a rectal temperature|or give suppositories', 15.5, 600)
    save('sg14-fever', 14, 'Fever after chemotherapy is an emergency', 'A fever of 38 degrees or more, shivering or feeling unwell after chemotherapy leads to five steps: come now, vital signs and early warning score, blood cultures and blood count, the first intravenous antibiotic at once with a target of within one hour, then watch for shock. Do not wait for the blood count before the antibiotic, and do not take a rectal temperature.', b, 416)

    # 2 SPIKES
    b = T(400, 28, 'SPIKES: six steps for giving bad news', 21, 700)
    cols = ['#e3effc', '#e4f5ec', '#fff1c9', '#fde3de', '#efe4fb', '#e3effc']
    items = [('S', 'Setting', 'Private room,|sit down,|enough time'), ('P', 'Perception', 'What do you|know already?'), ('I', 'Invitation', 'How much do|you want to|know, and with|whom?'), ('K', 'Knowledge', 'Warn first,|then simple,|small pieces'), ('E', 'Emotions', 'Silence, name|the feeling,|stay'), ('S', 'Strategy and|summary', 'Next steps,|teach-back,|next meeting')]
    for i, (l, h, s) in enumerate(items):
        x = 12+i*131
        b += B(x, 52, 123, 270, cols[i], 12, NAVY, 2) + T(x+61, 94, l, 44, 800, NAVY) + T(x+61, 148, h, 16, 700) + T(x+61, 230, s, 14.5)
        if i < 5: b += L(x+124, 187, x+130, 187, w=3, arr=True)
    b += T(400, 350, 'The patient decides how much to hear and who is present.', 17, 700, '#1f6b45')
    save('sg14-spikes', 14, 'SPIKES: six steps for giving bad news', 'Six tiles: Setting (private room, sit down, enough time), Perception (what do you know already), Invitation (how much do you want to know and with whom), Knowledge (warn first, then simple small pieces), Emotions (silence, name the feeling, stay), Strategy and summary (next steps, teach-back, next meeting).', b, 370)

    # 3 cervical cancer 90-70-90
    b = T(400, 28, 'Ending cervical cancer: 90-70-90 by 2030', 21, 700)
    for i, (n, h, s, f) in enumerate([('90%', 'Vaccinate', 'of girls fully|vaccinated against|HPV by age 15', '#2b7fd9'), ('70%', 'Screen', 'of women screened with|a high-performance|test by 35 and 45', '#1f7a4d'), ('90%', 'Treat', 'of women with pre-|cancer or cancer|treated', '#c2410c')]):
        cx = 140+i*260
        b += O(cx, 118, 58, f) + T(cx, 120, n, 30, 800, '#fff') + T(cx, 198, h, 18, 700, f) + T(cx, 248, s, 15)
    b += L(40, 320, 760, 320, w=4, arr=True) + T(770, 346, 'Age', 15, 700, INK, 'end')
    for x, a, s in [(90, '9 to 14', 'HPV vaccine,|one or two doses'), (290, '25', 'first HPV test|with HIV,|then every 3 to 5 years'), (500, '30', 'first HPV test,|then every 5 to 10 years'), (700, '35 and 45', 'at least two|tests in life')]:
        b += O(x, 320, 9, NAVY) + T(x, 300, a, 16, 700) + T(x, 376, s, 14.5)
    b += B(40, 414, 720, 44, '#e4f5ec', 10) + T(400, 436, 'A positive test leads to treatment, often at the same visit: screen and treat.', 15.5, 600, '#14532d')
    save('sg14-cervix', 14, 'Ending cervical cancer: 90-70-90 by 2030', 'Three targets: 90% of girls vaccinated against HPV by 15, 70% of women screened with an HPV test by 35 and 45, 90% of women with pre-cancer or cancer treated. An age line shows the vaccine at 9 to 14, the first HPV test at 25 for women with HIV and at 30 for others, and at least two tests in life by 35 and 45.', b, 470)
_sg14()
