"""Original diagrams for ETH301 Nursing Ethics and Health Law. Loaded by figures.py. All in one function, so that helper names stay inside."""
def _eth():
    G, R, Y, U, V = '#dff3e6', '#fde3de', '#fff4cc', '#e3effc', '#ece6fb'
    GT, RT, YT = '#1d6b3f', '#a3261a', '#7a5b00'
    def P(d, f='none', st=None, w=2): return f'<path d="{d}" fill="{f}"' + (f' stroke="{st}" stroke-width="{w}" stroke-linecap="round"' if st else '') + '/>'
    def ti(s): return T(400, 26, s, 21, 700)
    def bx(x, y, w, h, s, f=U, z=16, k=600, c=INK, st=None): return (B(x, y, w, h, f, 12, st, 2) if st else B(x, y, w, h, f, 12)) + T(x+w/2, y+h/2, s, z, k, c)
    def cd(x, y, w, h, head, s, hf=NAVY, f='#f7fbff', z=15.5): return B(x, y, w, h, f, 12) + B(x, y, w, 40, hf, 12) + B(x, y+26, w, 14, hf, 0) + T(x+w/2, y+20, head, 16.5, 700, '#fff') + T(x+w/2, y+40+(h-40)/2, s, z, 500)
    def ar(*p, c=INK, w=4): return L(*p, c=c, w=w, arr=True)
    def pn(x, y, f, s=1.0): return O(x, y, 15*s, f) + P(f'M{x-24*s:.1f} {y+52*s:.1f} Q{x-24*s:.1f} {y+19*s:.1f} {x} {y+19*s:.1f} Q{x+24*s:.1f} {y+19*s:.1f} {x+24*s:.1f} {y+52*s:.1f}Z', f)

    # 1 lenses
    b = ti('Four lamps on one problem')
    b += O(400, 226, 74, Y, INK, 2.5) + T(400, 226, 'What should|I do?', 18, 700)
    for x, y, h, s, hf in [(20, 56, 'Duty', '"Could everybody act|like this?"', '#1b5fae'), (530, 56, 'Consequence', '"What brings the most|good, the least harm?"', GT), (20, 288, 'Virtue', '"What would an honest,|brave, kind nurse do?"', '#6b3fa0'), (530, 288, 'Care', '"Who depends on whom?|How do we stay close?"', '#a3293d')]:
        b += cd(x, y, 250, 108, h, s, hf)
    b += ar(272, 130, 334, 182) + ar(528, 130, 466, 182) + ar(272, 330, 334, 270) + ar(528, 330, 466, 270)
    save('et01-lenses', 1, 'Four lamps on one problem', 'In the middle stands the question: what should I do? Four cards point to it. Duty asks if everybody could act like this. Consequence asks what brings the most good and the least harm. Virtue asks what an honest, brave and kind nurse would do. Care asks who depends on whom.', b, 412)

    # 1 aims
    b = ti('What the higher aims of Islamic law protect')
    for i, (h, s, f) in enumerate([('Faith', 'Time and place|for prayer', U), ('Life', 'Treat, prevent,|save', R), ('Mind', 'Sleep, sobriety,|mental health', V), ('Family line', 'Safe birth,|children', G), ('Property', 'No needless|cost', Y)]):
        x = 20+i*154; b += B(x, 60, 144, 170, f, 14) + T(x+72, 100, h, 19, 700) + L(x+30, 122, x+114, 122, w=2, c='#8fa3b8') + T(x+72, 172, s, 15.5, 500)
        b += L(x+72, 230, x+72, 262, w=4, c='#8fa3b8')
    b += B(20, 262, 760, 56, NAVY, 10) + T(400, 290, 'Health care serves all five, and first of all life', 19, 700, '#fff')
    save('et01-aims', 1, 'The five aims, and health care', 'Five pillars stand on one base. Faith: time and place for prayer. Life: treat, prevent, save. Mind: sleep, sobriety, mental health. Family line: safe birth and children. Property: no needless cost. The base says that health care serves all five, and first of all life.', b, 334)

    # 1 icn
    b = ti('ICN Code of Ethics for Nurses, 2021: four parts')
    for (x, y), n, h, s, hf in zip([(20, 56), (410, 56), (20, 206), (410, 206)], '1234', ['Patients and other people', 'Practice', 'The profession', 'Global health'], ['Rights, true information, consent,|confidentiality, dignity', 'Responsibility, competence,|learning, own health, safety', 'Standards, research,|a safe and fair place of work', 'Health as a right, fairness,|environment, cooperation'], ['#a3293d', '#1b5fae', GT, '#7a5b00']):
        b += cd(x, y, 370, 136, n + '. ' + h, s, hf, z=16.5)
    save('et01-icn', 1, 'The four parts of the ICN Code of 2021', 'Four cards. One: nurses and patients or other people, with rights, true information, consent, confidentiality and dignity. Two: practice, with responsibility, competence, learning, own health and safety. Three: the profession, with standards, research and a safe and fair place of work. Four: global health, with health as a right, fairness, environment and cooperation.', b, 358)

    # 1 boundary
    b = ti('Whose need am I serving now?')
    for i, (h, s, f, c) in enumerate([('Go on', 'Greeting at the market|Tea with the whole team|A distant relative,|and the team knows it', G, GT), ('Stop and think', 'My private number|A gift during treatment|Caring for my brother|"Only I understand her"', Y, YT), ('Crossed', 'A love affair with a patient|Money, land or a favour|Secret meetings|Religious pressure', R, RT)]):
        x = 20+i*262; b += B(x, 56, 236, 214, f, 14) + O(x+30, 84, 15, c) + T(x+54, 84, h, 18.5, 700, c, 'start') + T(x+118, 186, s, 15.5, 500)
    b += ar(60, 300, 740, 300, c='#a3261a', w=6) + T(60, 326, 'The need of the patient', 16, 700, GT, 'start') + T(740, 326, 'My own need', 16, 700, RT, 'end')
    save('et01-boundary', 1, 'Green, yellow and red', 'Three boxes from green to red. Green, go on: greeting at the market, tea with the team, a distant relative known to the team. Yellow, stop and think: a private number, a gift during treatment, caring for a brother, the feeling that only I understand her. Red, crossed: a love affair, money or a favour, secret meetings, religious pressure. An arrow goes from the need of the patient to my own need.', b, 344)

    # 1 method
    b = ti('CARE-D+: a method for hard cases')
    S = [('Name it', 'Gap, dilemma,|distress or|temptation?'), ('Collect', 'Facts, and|what the|patient wants'), ('Ask', 'Who is|affected?'), ('Recognise', 'Principles,|law, code,|faith'), ('Explore', 'At least three|options'), ('Decide', 'With a senior.|Do it')]
    for i, (h, s) in enumerate(S):
        x = 14+i*131; b += cd(x, 58, 118, 142, h, s, '#7a5b00' if i == 0 else NAVY, z=14.5)
        if i < 5: b += ar(x+118, 128, x+131, 128, w=3)
    b += ar(728, 200, 728, 232)
    for x, w, h, s, f in [(20, 240, 'Light test', 'Could it be read aloud|to my team?', Y), (275, 240, 'Change test', 'Would I think so if I|were the patient?', V), (530, 250, 'Rule test', 'Should every nurse|do this?', G)]:
        b += B(x, 236, w, 100, f, 12) + T(x+w/2, 260, h, 17, 700) + T(x+w/2, 302, s, 15.5, 500)
    b += T(400, 360, 'If a test fails, go back and explore again. Review the next day.', 16, 700)
    save('et01-method', 1, 'CARE-D+ with three tests', 'Six steps in a row: name the kind of problem, collect facts, ask who is affected, recognise principles and rules, explore at least three options, decide with a senior and do it. Below are three tests: could it be read aloud, would I think so if I were the patient, should every nurse do this. If a test fails, explore again.', b, 380)

    # 2 ladder
    b = ti('The higher rule wins')
    for i, (h, s) in enumerate([('Constitution', 'the highest law'), ('Treaties the country has accepted', 'for example the rights of the child'), ('Acts of parliament', 'health act, nursing act, criminal code'), ('Regulations', 'registration, notifiable diseases'), ('Professional code and standards', 'conduct, scope of practice'), ('Hospital policy', 'who may do what here')]):
        w = 330+i*78; x = 375-w/2; b += B(x, 54+i*58, w, 50, ['#0b2545', '#174a7c', '#1b5fae', '#3b7cc4', '#cfe0f4', '#e3effc'][i], 8) + T(370, 71+i*58, h, 16.5, 700, '#fff' if i < 4 else INK) + T(370, 91+i*58, s, 14, 500, '#fff' if i < 4 else INK)
    b += ar(770, 390, 770, 66, c=HOT, w=6)
    save('et02-ladder', 2, 'The ladder of rules', 'Six steps from the top: constitution, treaties, acts of parliament, regulations, professional code and standards, hospital policy. An arrow points upwards: the higher rule wins.', b, 414)

    # 2 doors
    b = ti('One event can open five doors')
    b += bx(290, 50, 220, 54, 'Serious harm to a patient', R, 17, 700)
    for i, (h, s, c) in enumerate([('Criminal court', 'Was it a crime?|Fine or prison', '#a3261a'), ('Civil court', 'Who pays for|the loss?', '#1b5fae'), ('Regulator', 'Safe to work|as a nurse?', '#6b3fa0'), ('Employer', 'Contract or|policy broken?', '#7a5b00'), ('Elders, religious|court', 'How is peace|restored?', '#1d6b3f')]):
        x = 16+i*156; b += L(400, 104, x+72, 150, c='#8fa3b8', w=3, arr=True)
        b += B(x, 154, 144, 210, c, 10) + B(x+10, 166, 124, 188, '#fffdf7', 6) + O(x+122, 264, 5, c) + T(x+72, 204, h, 15.5, 700, c) + T(x+72, 304, s, 14.5, 500)
    b += T(400, 390, 'Settlement between families does not close the other doors', 17, 700)
    save('et02-doors', 2, 'Five doors after serious harm', 'After serious harm to a patient, five doors can open at the same time: the criminal court, the civil court, the regulator, the employer, and elders or a religious court. A settlement between families does not close the other doors.', b, 410)

    # 2 chain
    b = ti('Negligence: a chain with four links')
    for i, (h, s, f) in enumerate([('Duty', 'Was she|my patient?', U), ('Breach', 'Was care below|the standard?', Y), ('Cause', 'Did this lead|to the harm?', V), ('Harm', 'Was there|real damage?', R)]):
        x = 20+i*195; b += f'<rect x="{x}" y="64" width="178" height="130" rx="62" fill="{f}" stroke="{INK}" stroke-width="5"/>' + T(x+89, 104, h, 20, 700) + T(x+89, 148, s, 15.5, 500)
        if i < 3: b += f'<rect x="{x+160}" y="112" width="54" height="34" rx="17" fill="#fff" stroke="{INK}" stroke-width="5"/>'
    b += bx(20, 222, 370, 62, 'All four links: the claim can succeed', R, 17, 700, RT) + bx(410, 222, 370, 62, 'One link is missing: it usually fails', G, 17, 700, GT)
    save('et02-chain', 2, 'The four links of negligence', 'A chain with four links: duty, was she my patient; breach, was the care below the standard; cause, did this lead to the harm; harm, was there real damage. With all four links the claim can succeed. If one is missing, it usually fails.', b, 302)

    # 2 record
    b = ti('How to correct a paper record')
    for x, h, c, m in [(20, 'Right', GT, 'ok'), (410, 'Wrong', RT, 'no')]:
        b += B(x, 54, 370, 220, '#fffdf7', 10, c, 3) + T(x+20, 80, h, 18, 700, c, 'start')
        for y in (120, 160): b += L(x+20, y+16, x+350, y+16, c='#d5dee8', w=1.5)
    b += T(40, 122, '18:30', 16, 700, a='start') + T(110, 122, 'BP 146/92', 17, 500, a='start') + L(106, 122, 192, 122, c=INK, w=2.5) + T(210, 122, 'BP 104/62', 17, 700, a='start') + T(110, 162, 'wrong bed, 18:34, F. Noor, RN', 15.5, 500, a='start') + T(40, 222, 'One line, still readable.|Right text, time, signature', 16, 600, GT, 'start')
    b += T(430, 122, '18:30', 16, 700, a='start') + B(496, 104, 124, 36, '#e9edf2', 4) + T(558, 122, 'painted over', 14, 500, '#41536b') + T(636, 122, 'BP 104/62', 17, 700, a='start') + T(430, 222, 'Nobody can see what stood there.|It looks as if something is hidden', 16, 600, RT, 'start')
    save('et02-record', 2, 'Correct an error so that it can still be read', 'Two chart pages. Right: the wrong blood pressure has one line through it and can still be read, beside it stand the right value, the reason, the time and the signature. Wrong: the first value is painted over, and nobody can see what stood there.', b, 290)

    # 3 capacity
    b = ti('Capacity for this decision, now')
    for i, (h, s) in enumerate([('Understand', '"Tell me in your|own words."'), ('Remember', 'Ask again after|some minutes'), ('Weigh', '"What is good, what|is bad for you?"'), ('Tell', 'Words, signs,|writing, blinking')]):
        x = 20+i*195; b += cd(x, 56, 175, 116, h, s)
    b += ar(300, 174, 220, 214, c=GT) + ar(500, 174, 580, 214, c=RT) + T(214, 192, 'All four', 15.5, 700, GT, 'end') + T(590, 192, 'One is missing', 15.5, 700, RT, 'start')
    b += bx(20, 220, 370, 92, 'The person decides,|also if we think it is unwise', G, 17, 700) + bx(410, 220, 370, 92, 'Help first, wait if possible, test again.|Then ask: what would this person want?', Y, 16, 700)
    b += T(400, 336, 'Age, diagnosis, deafness or lack of schooling are never proof', 16.5, 700)
    save('et03-capacity', 3, 'The four abilities of capacity', 'Four cards: understand, remember, weigh, tell the choice. If all four are there, the person decides, also if we think the choice is unwise. If one is missing: help first, wait if possible, test again, then ask what this person would want. Age, a diagnosis, deafness or lack of schooling are never proof.', b, 354)

    # 3 restraint
    b = ti('From help to restraint: stay as low as possible')
    for i, (h, s, f) in enumerate([('1. Find the cause', 'Oxygen, sugar, pain,|bladder, fever, fear', '#c9ebd5'), ('2. Calm', 'One voice, a relative,|light, glasses', '#dff3e6'), ('3. Safe place', 'Low bed, a person|to watch', '#fff4cc'), ('4. Medicine', 'Only prescribed.|Watch breathing', '#ffe0b8'), ('5. Restraint', 'Immediate danger,|nothing else worked', '#fbc7bf')]):
        x = 20+i*153; h0 = 90+i*42; b += B(x, 360-h0, 145, h0, f, 8) + T(x+72, 360-h0+24, h, 15.5, 700) + T(x+72, 360-h0+62, s, 13.8, 500)
    b += bx(20, 62, 420, 62, 'Never face down. Nothing on neck or chest.|Somebody stays. Check at least every 15 minutes', R, 15.5, 700, RT)
    save('et03-restraint', 3, 'Five steps, and restraint is the last', 'A stair with five steps. One: find the cause. Two: calm. Three: a safe place. Four: medicine only on a prescription. Five: restraint only in immediate danger when nothing else has worked. Warning: never face down, nothing on neck or chest, somebody stays, check at least every 15 minutes.', b, 376)

    # 4 share
    b = ti('May I share this information?')
    qs = ['Do I know who asks,|and is it needed?', 'Has the patient agreed?', 'Does the law or a|court ask for it?', 'Is somebody in|serious danger?']
    ys = [58, 142, 226, 310]
    for i, (q, y) in enumerate(zip(qs, ys)):
        b += bx(250, y, 270, 62, q, U, 16.5, 700)
        if i < 3: b += ar(385, y+62, 385, y+84) + T(398, y+73, 'yes' if i == 0 else 'no', 15, 700, INK, 'start')
    b += ar(250, 89, 210, 89, c=RT) + T(230, 74, 'no', 15, 700, RT) + bx(20, 58, 190, 62, 'Do not share', R, 17, 700, RT)
    b += ar(385, 372, 385, 398) + T(398, 384, 'no', 15, 700, RT, 'start') + bx(285, 402, 200, 40, 'Do not share', R, 16.5, 700, RT)
    for y in ys[1:]: b += ar(520, y+31, 566, y+31, c=GT) + T(543, y+17, 'yes', 15, 700, GT)
    b += B(570, 142, 212, 230, G, 12) + T(676, 170, 'Share', 18, 700, GT) + T(676, 270, 'the smallest part,|only with the person|who needs it.||Tell the patient first,|if it is safe.|Write it down', 15.5, 600)
    save('et04-share', 4, 'May I share this information?', 'A decision path. Do I know who asks, and is it needed? If no, do not share. If yes: has the patient agreed? If no: does the law or a court ask for it? If no: is somebody in serious danger? If yes at any of these three, share the smallest part, only with the person who needs it, tell the patient first if it is safe, and write it down. Otherwise do not share.', b, 456)

    # 4 protect
    b = ti('Breaking a secret to protect somebody')
    b += L(400, 120, 400, 330, w=8, c=NAVY) + B(330, 326, 140, 18, NAVY, 6) + L(170, 150, 630, 150, w=7, c=NAVY) + O(400, 112, 13, HOT)
    for x in (170, 630): b += L(x, 150, x-60, 222, w=2.5) + L(x, 150, x+60, 222, w=2.5) + P(f'M{x-96} 222 H{x+96} Q{x} 292 {x-96} 222Z', '#cfe0f4', INK, 2)
    b += T(170, 84, 'The secret', 18, 700) + T(170, 112, 'trust, safety, truth', 15, 500) + T(630, 84, 'The other person', 18, 700) + T(630, 112, 'life and health', 15, 500)
    for i, s in enumerate(['Serious harm', 'Probable and near', 'Known person, no|other protection', 'All tried with|the patient']):
        b += bx(20+i*195, 366, 175, 56, f'{s}', Y, 15.5, 700)
    b += T(400, 446, 'All four are needed. The senior team decides, never one nurse alone', 16.5, 700)
    save('et04-protect', 4, 'Four conditions for breaking a secret', 'A balance. On one side the secret, with trust, safety and truth. On the other side another person, with life and health. Below are four conditions that are all needed: serious harm, probable and near, a known person without other protection, and everything tried with the patient. The senior team decides, never one nurse alone.', b, 464)

    # 4 phone
    b = ti('Before you take or send a picture')
    b += B(40, 56, 170, 300, '#24364d', 24) + B(52, 84, 146, 238, '#eef4fb', 6) + O(125, 340, 9, '#8fa3b8')
    b += T(125, 118, 'Ward group|30 people', 15, 700) + B(64, 146, 122, 74, '#f3c9b0', 8) + P('M96 200 q26 -40 58 -8', 'none', '#a3261a', 6) + T(125, 256, '"Careful with the|baker at the bridge"', 13.5, 600) + L(58, 90, 192, 316, c='#c0392b', w=8) + L(192, 90, 58, 316, c='#c0392b', w=8)
    for i, s in enumerate(['Is it needed for the care?', 'Has the patient agreed?', 'No face, name, tattoo or place?', 'Is it the approved system?', 'Will I delete it from the phone?']):
        y = 58+i*48; b += B(250, y, 400, 40, G, 8) + O(272, y+20, 12, '#fff', GT, 2.5) + P(f'M{266} {y+20} l5 6 l9 -12', 'none', GT, 3) + T(296, y+20, s, 16.5, 600, INK, 'start') + T(700, y+20, 'yes', 16.5, 700, GT)
    b += bx(250, 304, 500, 52, 'One "no": do not take it, do not send it', R, 17.5, 700, RT)
    save('et04-phone', 4, 'Five questions before a picture', 'A phone with a message about a patient in a ward group of 30 people is crossed out. Five questions: is it needed for the care, has the patient agreed, no face, name, tattoo or place, is it the approved system, will I delete it from the phone. One no means: do not take it and do not send it.', b, 372)

    # 5 ways
    b = ti('Five ways to share something scarce')
    for i, (h, s, w, f) in enumerate([('Equal', 'The same|for all', 'Some need|more', U), ('Arrival', 'First come,|first served', 'Ignores|danger', Y), ('Need', 'The sickest|first', 'May use|much', G), ('Benefit', 'Most lives|saved', 'Leaves some|people out', V), ('Chance', 'A lottery', 'Only when all|else is equal', '#eef2f6')]):
        x = 16+i*156; b += B(x, 56, 144, 198, f, 12) + T(x+72, 82, h, 18, 700) + T(x+72, 126, s, 15.5, 600) + L(x+20, 158, x+124, 158, c='#8fa3b8', w=2) + T(x+72, 180, 'Weak side', 13.5, 700, RT) + T(x+72, 218, w, 14.5, 500)
    b += bx(16, 272, 768, 56, 'Never counts: money, name, group, faith, sex, politics, friendship, blame', R, 17, 700, RT)
    save('et05-ways', 5, 'Five ways to share, with the weak side', 'Five cards with a weak side each. Equal: the same for all, but some need more. Arrival: first come, first served, but it ignores danger. Need: the sickest first, but it may use much. Benefit: most lives saved, but it leaves some people out. Chance: a lottery, only when all else is equal. Money, name, group, faith, sex, politics, friendship and blame never count.', b, 344)

    # 5 triage
    b = ti('Who is seen first?')
    P0 = [('A', '#1d6b3f', 'cut on|the hand'), ('B', '#c98a00', 'fever,|drinks'), ('C', '#c0392b', 'cannot|breathe'), ('D', '#1d6b3f', 'old cough'), ('E', '#c0392b', 'heavy|bleeding')]
    b += T(20, 62, 'Order of arrival', 17, 700, a='start') + T(20, 224, 'Order of need', 17, 700, a='start')
    for i, (n, c, s) in enumerate(P0):
        x = 100+i*150; b += pn(x, 96, c) + T(x, 126, n, 17, 700, '#fff') + T(x, 176, s, 14.5, 600)
    for i, k in enumerate([2, 4, 1, 0, 3]):
        n, c, s = P0[k]; x = 100+i*150; b += pn(x, 258, c) + T(x, 288, n, 17, 700, '#fff') + T(x, 338, ['now', 'now', 'soon', 'can wait', 'can wait'][i], 15.5, 700, c)
    b += L(20, 204, 780, 204, c='#c9d6e6', w=2) + T(400, 368, 'Look again at everybody who waits, because need can change', 16.5, 700)
    save('et05-triage', 5, 'From the order of arrival to the order of need', 'Five people have come in the order A cut on the hand, B fever but drinks, C cannot breathe, D old cough, E heavy bleeding. By need the order becomes C and E now, B soon, A and D can wait. Everybody who waits is looked at again.', b, 386)

    # 5 pay
    b = ti('The patient cannot pay: what now?')
    b += bx(290, 52, 220, 50, 'Is life in danger?', U, 18, 700) + ar(290, 77, 212, 120, c=RT) + ar(510, 77, 588, 120, c=GT) + T(236, 82, 'yes', 16, 700, RT) + T(564, 82, 'no', 16, 700, GT)
    b += bx(20, 126, 360, 88, 'Treat now.|Talk about money later', R, 19, 700, RT)
    b += B(410, 126, 370, 176, G, 12) + T(595, 150, 'Look for a way together', 17, 700, GT) + T(595, 226, 'Cheaper medicine or free program?|Is each test needed?|Social worker, poor fund, zakat|Two services on one day', 16, 500)
    b += bx(20, 232, 360, 70, 'Never keep a patient or a body|because of a bill', Y, 16.5, 700)
    save('et05-pay', 5, 'When the patient cannot pay', 'Is life in danger? If yes, treat now and talk about money later. If no, look for a way together: cheaper medicine or a free program, is each test needed, social worker, poor fund or zakat, two services on one day. Never keep a patient or a body because of a bill.', b, 318)

    # 6 first
    b = ti('Life first')
    b += B(20, 54, 470, 214, G, 14) + T(255, 80, 'Now', 20, 700, GT)
    for i, s in enumerate(['Call for help', 'Airway and oxygen', 'Two lines, blood group', 'Medicine for bleeding, warmth', 'Her own yes, if she can speak']): b += O(50, 112+i*31, 9, GT) + T(72, 112+i*31, s, 17, 600, INK, 'start')
    b += B(520, 54, 260, 214, '#eef2f6', 14) + T(650, 80, 'Can wait', 20, 700, '#41536b')
    for i, s in enumerate(['Who gave permission?', 'Who pays?', 'What did she do?']): b += bx(536, 104+i*52, 228, 42, s, '#fff', 16, 600)
    b += bx(20, 284, 760, 48, 'None of these three questions stops the bleeding', NAVY, 18, 700, '#fff')
    save('et06-first', 6, 'What comes now, and what can wait', 'Now: call for help, airway and oxygen, two lines and blood group, medicine for bleeding and warmth, and her own yes if she can speak. Can wait: who gave permission, who pays, what did she do. None of these three questions stops the bleeding.', b, 348)

    # 6 spacing
    b = ti('Free choice lies between two kinds of pressure')
    b += B(290, 60, 220, 190, G, 16, GT, 4) + T(400, 90, 'Her free choice', 19, 700, GT) + T(400, 174, 'True information|Several methods|May say yes or no|May stop at any time', 16.5, 600)
    b += cd(20, 60, 216, 190, 'Pressure to use it', 'Food only for users|No clear consent|Implant is not removed', '#a3261a', R, 15.5) + cd(564, 60, 216, 190, 'Pressure not to', 'Permission of a man|Wrong facts|Laughing at her', '#a3261a', R, 15.5)
    b += ar(238, 155, 284, 155, c=RT, w=7) + ar(562, 155, 516, 155, c=RT, w=7)
    b += T(400, 282, 'WHO: wait at least 24 months after a live birth before trying again', 17, 700)
    save('et06-spacing', 6, 'Free choice between two kinds of pressure', 'In the middle her free choice: true information, several methods, may say yes or no, may stop at any time. From the left comes pressure to use a method: food only for users, no clear consent, an implant that is not removed. From the right comes pressure not to use it: permission of a man, wrong facts, laughing at her. WHO advises waiting at least 24 months after a live birth.', b, 300)

    # 6 no
    b = ti('A calm no, in four steps')
    for i, (h, s, c, f) in enumerate([('Respect', '"I see that you|want the best for|your daughter."', '#1b5fae', U), ('No', '"I do not do this|in any form."', '#a3261a', R), ('Reason', '"It harms her today|and at birth. It has|no benefit."', '#7a5b00', Y), ('Door', '"May we talk about|what worries you?"', '#1d6b3f', G)]):
        x = 20+i*195; b += cd(x, 58, 175, 146, h, s, c, f, 15.5)
        if i < 3: b += ar(x+175, 130, x+195, 130, w=3)
    b += bx(20, 222, 760, 48, 'A girl is in danger: tell your senior today', NAVY, 18, 700, '#fff')
    save('et06-no', 6, 'A calm no, in four steps', 'Four steps. Respect: I see that you want the best for your daughter. No: I do not do this in any form. Reason: it harms her today and at birth, it has no benefit. Door: may we talk about what worries you? If a girl is in danger, tell your senior today.', b, 286)

    # 7 lives
    b = ti('LIVES: first support')
    for i, (l, h, s, f) in enumerate([('L', 'Listen', '"I am listening.|Take your time."', U), ('I', 'Inquire', '"What do you|need most?"', V), ('V', 'Validate', '"It is not|your fault."', R), ('E', 'Enhance safety', '"Is it safe to|go home today?"', Y), ('S', 'Support', '"I know somebody|who can help."', G)]):
        x = 16+i*156; b += B(x, 56, 144, 200, f, 14) + O(x+72, 98, 28, NAVY) + T(x+72, 98, l, 27, 700, '#fff') + T(x+72, 148, h, 17, 700) + T(x+72, 206, s, 14.8, 500)
    b += T(400, 282, 'Alone with her. Nobody can hear. For an adult, the decision is hers', 17, 700)
    save('et07-lives', 7, 'LIVES: five steps of first support', 'Five cards. L, listen: I am listening, take your time. I, inquire: what do you need most? V, validate: it is not your fault. E, enhance safety: is it safe to go home today? S, support: I know somebody who can help. Alone with her, nobody can hear. For an adult, the decision is hers. From the World Health Organization.', b, 300)

    # 7 time
    b = ti('After rape: what helps, and until when')
    X = lambda h: 60+h*5.4
    b += L(60, 176, 760, 176, w=5, c=NAVY)
    for h, s in [(0, 'now'), (24, '1 day'), (72, '72 hours'), (120, '5 days')]: b += L(X(h), 166, X(h), 188, w=4, c=NAVY) + T(X(h), 206, s, 16, 700)
    b += B(60, 62, 72*5.4, 40, R, 8) + T(60+36*5.4, 82, 'Medicine to prevent HIV', 16.5, 700, RT) + B(60, 112, 120*5.4, 40, Y, 8) + T(60+60*5.4, 132, 'Emergency contraception', 16.5, 700, YT)
    b += B(60, 228, 700, 44, G, 8) + T(410, 250, 'At any time: injuries, LIVES, infections, vaccines, mental health', 16.5, 700, GT)
    b += T(400, 298, 'The earlier, the better. It is never too late to come', 18, 700)
    save('et07-time', 7, 'What helps after rape, and until when', 'A time line from now to 5 days. Medicine to prevent HIV starts within 72 hours. Emergency contraception works within 5 days. At any time: care of injuries, LIVES, treatment of infections, vaccines and mental health care. The earlier the better, and it is never too late to come.', b, 316)

    # 7 child
    b = ti('Where children hurt themselves, and where not')
    def kid(x, f): return O(x, 100, 30, f, INK, 2) + B(x-32, 134, 64, 92, f, 20, INK, 2) + B(x-60, 140, 24, 84, f, 12, INK, 2) + B(x+36, 140, 24, 84, f, 12, INK, 2) + B(x-30, 224, 26, 100, f, 12, INK, 2) + B(x+4, 224, 26, 100, f, 12, INK, 2)
    b += kid(130, '#f1d3b8') + kid(490, '#f1d3b8')
    for x, y in [(130, 80), (130, 114), (82, 182), (178, 182), (113, 274), (147, 274), (113, 306), (147, 306)]: b += O(x, y, 9, '#3aa566')
    for x, y in [(461, 100), (519, 100), (490, 134), (478, 178), (504, 196), (474, 214), (442, 152), (538, 152)]: b += O(x, y, 10, '#c0392b')
    b += T(216, 128, 'Often from play:', 17, 700, GT, 'start') + T(216, 206, 'forehead, chin,|elbows, knees,|shins', 16, 500, INK, 'start')
    b += T(576, 88, 'Look twice:', 17, 700, RT, 'start') + T(576, 178, 'ears, neck, back,|belly, buttocks,|upper arms,|any bruise in a|baby who does|not crawl', 16, 500, INK, 'start')
    b += bx(20, 340, 760, 48, 'A sign is not proof. A well-founded worry goes to the senior today', NAVY, 17.5, 700, '#fff')
    save('et07-child', 7, 'Places of injury in children', 'Two outlines of a child. Green points for injuries that often come from play: forehead, chin, elbows, knees and shins. Red points where we look twice: ears, neck, back, belly, buttocks, upper arms, and any bruise in a baby who does not crawl. A sign is not proof. A well-founded worry goes to the senior today.', b, 404)

    # 7 refer
    b = ti('A warm handover')
    b += pn(100, 96, '#1b5fae', 1.3) + T(100, 186, 'Nurse', 17, 700) + pn(400, 96, '#a3293d', 1.3) + T(400, 186, 'She decides', 17, 700) + pn(700, 96, '#1d6b3f', 1.3) + T(700, 186, 'Helper', 17, 700)
    b += ar(150, 126, 346, 126, c='#1b5fae', w=5) + T(248, 104, '"May I call her now?"', 15.5, 600) + ar(454, 126, 650, 126, c='#1d6b3f', w=5) + T(552, 104, 'first talk together', 15.5, 600)
    for i, s in enumerate(['Ask what|she wants', 'Call together,|or go with her', 'Share only|what is needed', 'Safe time and|telephone', 'Normal date|to come back']): b += bx(16+i*156, 216, 144, 64, s, [U, V, Y, G, U][i], 15.5, 700)
    save('et07-refer', 7, 'A warm handover to the next helper', 'The nurse stands beside the survivor, who decides, and both call the helper together. Five rules: ask what she wants, call together or go with her, share only what is needed, agree on a safe time and telephone, and give a normal date to come back.', b, 296)

    # 8 truth
    b = ti('"Do not tell him": ask him how he wants it')
    b += bx(215, 50, 370, 66, '"Some people want to know everything.|What about you?"', NAVY, 17, 700, '#fff')
    for i, (h, s, f) in enumerate([('"Tell me everything"', 'The senior clinician|tells him, with time,|in private', G), ('"Tell my son"', 'This is his choice.|Write it down.|Ask again later', U), ('"What did my family say?"', 'He is probably afraid.|"What worries you|most?"', Y)]):
        x = 20+i*262; b += ar(400, 118, x+118, 156, w=3.5) + B(x, 160, 236, 142, f, 12) + T(x+118, 186, h, 16.5, 700) + T(x+118, 246, s, 16, 500)
    b += T(400, 328, 'We force nothing on him, and we do not lie to him', 18, 700)
    save('et08-truth', 8, 'Ask the patient how much he wants to know', 'The nurse asks: some people want to know everything, what about you? If he says tell me everything, the senior clinician tells him with time and in private. If he says tell my son, this is his choice, write it down and ask again later. If he asks what the family said, he is probably afraid: ask what worries him most. We force nothing on him and we do not lie.', b, 346)

    # 8 goals
    b = ti('Does this treatment still help?')
    for i, (q, s) in enumerate([('1. What is the goal?', 'Cure, more time, comfort?'), ('2. Can it reach the goal?', 'Several clinicians agree'), ('3. What is the burden?', 'Pain, tubes, infection, distance'), ('4. What did he want?', 'His words, his values, his faith')]):
        b += B(20, 54+i*58, 420, 50, U, 10) + T(36, 70+i*58, q, 16.5, 700, INK, 'start') + T(36, 91+i*58, s, 14.5, 500, INK, 'start')
    b += ar(444, 100, 496, 84) + ar(444, 164, 496, 164) + ar(444, 230, 496, 244)
    b += bx(500, 54, 280, 62, 'It helps: go on', G, 17.5, 700, GT) + bx(500, 132, 280, 66, 'Nobody is sure:|a trial with a date', Y, 17, 700, YT) + bx(500, 214, 280, 66, 'It no longer helps:|stop it, and go on caring', R, 17, 700, RT)
    b += T(400, 312, 'The need of another patient for the machine is a separate question', 16.5, 700)
    save('et08-goals', 8, 'Four questions about a treatment', 'Four questions: what is the goal, can the treatment reach it, what is the burden, what did he want. Three results: it helps, go on; nobody is sure, a trial with a date; it no longer helps, stop it and go on caring. The need of another patient for the machine is a separate question.', b, 330)

    # 8 three
    b = ti('Three things that are not the same')
    for i, (h, a, c, l, hf, f) in enumerate([('Stopping a treatment', 'To end a burden|without benefit', 'The illness', 'Accepted in many|countries, with rules', '#1b5fae', U), ('Strong pain relief', 'To end the pain', 'The illness', 'Accepted|and required', '#1d6b3f', G), ('Ending a life', 'Death', 'The injection', 'Forbidden in|most countries', '#a3261a', R)]):
        x = 128+i*220; b += B(x, 54, 208, 256, f, 12) + B(x, 54, 208, 42, hf, 12) + B(x, 82, 208, 14, hf, 0) + T(x+104, 75, h, 16.5, 700, '#fff') + T(x+104, 134, a, 16, 600) + T(x+104, 204, c, 16, 600) + T(x+104, 272, l, 16, 600)
    for y, s in [(134, 'Aim'), (204, 'Cause|of death'), (272, 'Law')]: b += T(16, y, s, 16.5, 700, INK, 'start')
    b += L(16, 170, 776, 170, c='#8fa3b8', w=1.5) + L(16, 236, 776, 236, c='#8fa3b8', w=1.5)
    save('et08-three', 8, 'Stopping a treatment, pain relief, ending a life', 'A table with three columns. Stopping a treatment: the aim is to end a burden without benefit, the cause of death is the illness, accepted in many countries with rules. Strong pain relief: the aim is to end the pain, the cause of death is the illness, accepted and required. Ending a life: the aim is death, the cause is the injection, forbidden in most countries.', b, 326)

    # 8 meeting
    b = ti('The family meeting')
    b += O(170, 200, 78, '#e9d8c3', '#7a5b00', 3) + T(170, 200, 'Water,|quiet, time', 16, 700)
    for x, y, s, c, dy in [(170, 72, 'Doctor', '#1b5fae', -28), (60, 120, 'Nurse', '#1b5fae', -28), (280, 120, 'Adviser', '#7a5b00', -28), (60, 262, 'Son', '#a3293d', 66), (170, 300, 'Wife', '#a3293d', 66), (280, 262, 'Daughter', '#a3293d', 66)]: b += pn(x, y, c, .8) + (T(x+(0 if x == 170 else (-2 if x < 170 else 2)), y+dy, s, 14.5, 700) if s != 'Doctor' else T(x+22, y-4, s, 14.5, 700, INK, 'start'))
    for i, s in enumerate(['Prepare: the team agrees on the facts', 'Open: "What have you understood?"', 'Tell: one clear sentence, then silence', 'Listen: "What would he say?"', 'Advise: they do not carry it alone', 'Give time, with a date', 'Write it down']):
        y = 54+i*46; b += O(400, y+19, 17, NAVY) + T(400, y+19, str(i+1), 16, 700, '#fff') + B(428, y, 352, 38, U if i % 2 else '#f1f6fc', 8) + T(442, y+19, s, 16, 600, INK, 'start')
    save('et08-meeting', 8, 'Seven steps of a family meeting', 'Doctor, nurse, adviser, son, wife and daughter sit around one table. Seven steps: prepare, open with what have you understood, tell in one clear sentence and be silent, listen and ask what he would say, advise so that they do not carry it alone, give time with a date, write it down.', b, 384)

    # 8 donation
    b = ti('Two teams, and no money')
    b += cd(20, 56, 230, 150, 'Team 1', 'Cares for the patient.|Confirms the death by|strict tests and the law', '#1b5fae', U, 16) + cd(550, 56, 230, 150, 'Team 2', 'Transplants.|Takes no part in|declaring death', '#1d6b3f', G, 16)
    b += cd(285, 56, 230, 150, 'Trained person', 'Speaks with the family,|after they have|understood the death', '#7a5b00', Y, 16) + ar(251, 131, 284, 131) + ar(516, 131, 549, 131)
    b += bx(20, 226, 370, 62, 'Free consent of the donor,|or of the family by the law', G, 16.5, 700, GT) + bx(410, 226, 370, 62, 'Never bought, sold or forced', R, 17.5, 700, RT)
    save('et08-donation', 8, 'Separate teams for death and for transplant', 'Team one cares for the patient and confirms the death by strict tests and the law. A trained person then speaks with the family after they have understood the death. Team two transplants and takes no part in declaring death. Organ donation needs free consent of the donor, or of the family by the law. Organs are never bought, sold or forced.', b, 304)

    # 9 just
    b = ti('A fair answer to three kinds of behaviour')
    for i, (h, s, a, hf, f) in enumerate([('Human error', 'A slip that nobody|wanted', 'Console,|repair the system', '#1d6b3f', G), ('Risky habit', 'A short cut that|became normal', 'Coach, remove|the reason', '#7a5b00', Y), ('Reckless, dishonest', 'A danger that was known,|a wrong that was wanted', 'Stop, investigate,|discipline', '#a3261a', R)]):
        x = 20+i*262; b += cd(x, 54, 236, 118, h, s, hf, f, 16) + ar(x+118, 174, x+118, 202) + bx(x, 206, 236, 66, a, hf, 17, 700, '#fff')
    b += T(400, 302, 'Would three other nurses have done the same? Then look at the system', 17, 700)
    save('et09-just', 9, 'Just culture: three kinds of behaviour', 'Three columns. Human error, a slip that nobody wanted: console and repair the system. Risky habit, a short cut that became normal: coach and remove the reason. Reckless or dishonest act, a danger that was known or a wrong that was wanted: stop, investigate, discipline. Test: would three other nurses have done the same? Then look at the system.', b, 320)

    # 9 tell
    b = ti('Telling the patient about an error')
    for i, (h, s) in enumerate([('Make safe', 'Treat first,|call the senior'), ('What happened', 'Facts, simple|words'), ('Sorry', '"I am very|sorry."'), ('What it means', 'For your body,|today and later'), ('What we do', 'Find out how.|Prevent the next'), ('Come back', 'On time, also|without news')]):
        x, y = 20+(i % 3)*262, 54+(i//3)*132; b += cd(x, y, 236, 106, f'{i+1}. {h}', s, ['#a3261a', NAVY, '#6b3fa0', NAVY, NAVY, '#1d6b3f'][i], z=16.5)
        if i % 3 < 2: b += ar(x+237, y+54, x+261, y+54, w=3.5)
    b += T(400, 326, 'The senior leads, the nurse is there. No guesses, no blame', 17, 700)
    save('et09-tell', 9, 'Six steps to tell a patient about an error', 'Six steps: make safe, treat first and call the senior; say what happened with facts and simple words; say I am very sorry; say what it means for the body today and later; say what we do to find out how and prevent the next one; come back on time, also without news. The senior leads and the nurse is there. No guesses and no blame.', b, 344)

    # 9 report
    b = ti('From opinion to fact')
    b += T(180, 58, 'Opinion', 18, 700, RT) + T(600, 58, 'Fact', 18, 700, GT)
    for i, (o, f) in enumerate([('"During the night"', '"02:15, ward B, bed 6"'), ('"He was fine"', '"Awake, breathing 14, saturation 96%"'), ('"The nurse was careless"', '"Gave 10 mg. The order was 5 mg"'), ('"The doctor knows"', '"02:20 Dr A informed by telephone"'), ('"Bad organisation"', '"Two strengths in the same drawer"')]):
        y = 78+i*52; b += bx(20, y, 320, 42, o, R, 16.5, 600) + ar(344, y+21, 396, y+21) + bx(400, y, 380, 42, f, G, 16.5, 700)
    save('et09-report', 9, 'Five opinions, and the facts behind them', 'Five pairs. During the night becomes 02:15, ward B, bed 6. He was fine becomes awake, breathing 14, saturation 96 percent. The nurse was careless becomes gave 10 mg, the order was 5 mg. The doctor knows becomes 02:20 doctor A informed by telephone. Bad organisation becomes two strengths in the same drawer.', b, 354)

    # 9 steps
    b = ti('Raising a concern, step by step')
    for i, (h, s) in enumerate([('The person', 'if it is safe,|and no crime'), ('Nurse in charge', 'today, then|in writing'), ('Next level', 'nursing manager,|director, committee'), ('Outside', 'regulator, ministry,|police'), ('Public', 'only after|legal advice')]):
        x = 20+i*153; h0 = 100+i*46; b += B(x, 368-h0, 145, h0, ['#dff3e6', '#cfe8f7', '#cfe0f4', '#ffe0b8', '#fbc7bf'][i], 8) + O(x+72, 368-h0+24, 15, NAVY) + T(x+72, 368-h0+24, str(i+1), 16, 700, '#fff') + T(x+72, 368-h0+54, h, 16, 700) + T(x+72, 368-h0+82, s, 13.5, 500)
    b += bx(20, 52, 380, 50, 'Danger now: act at once, then report', R, 17, 700, RT) + bx(20, 108, 380, 60, 'A crime, or a child in danger: start with|step 2 or 3. Do not warn the person', Y, 15.5, 700)
    save('et09-steps', 9, 'Five steps to raise a concern', 'A stair with five steps: the person, if it is safe and no crime; the nurse in charge, today and then in writing; the next level, such as the nursing manager, director or committee; outside, such as the regulator, ministry or police; and the public only after legal advice. In danger now, act at once and then report. In a crime or when a child is in danger, start with step 2 or 3 and do not warn the person.', b, 384)
_eth()
