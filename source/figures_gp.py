"""Original diagrams for RES401 Graduation Project. Loaded by figures.py. All in one function, so that helper names stay inside."""
def _gp():
    G, R, Y, U, V = '#dff3e6', '#fde3de', '#fff4cc', '#e3effc', '#ece6fb'
    GT, RT, YT, BT, VT, GR, OR = '#1d6b3f', '#a3261a', '#7a5b00', '#1b5fae', '#6b3fa0', '#8fa3b8', '#c2410c'
    def P(d, f='none', st=None, w=2): return f'<path d="{d}" fill="{f}"' + (f' stroke="{st}" stroke-width="{w}" stroke-linecap="round"' if st else '') + '/>'
    def ti(s): return T(400, 26, s, 21, 700)
    def bx(x, y, w, h, s, f=U, z=16, k=600, c=INK): return B(x, y, w, h, f, 12) + T(x+w/2, y+h/2, s, z, k, c)
    def cd(x, y, w, h, head, s, hf=NAVY, f='#f7fbff', z=15.5, hz=16.5): return B(x, y, w, h, f, 12) + B(x, y, w, 40, hf, 12) + B(x, y+26, w, 14, hf, 0) + T(x+w/2, y+20, head, hz, 700, '#fff') + T(x+w/2, y+40+(h-40)/2, s, z, 500)
    def ar(*p, c=INK, w=4): return L(*p, c=c, w=w, arr=True)
    def pn(x, y, f, s=1.0): return O(x, y, 15*s, f) + P(f'M{x-24*s:.1f} {y+52*s:.1f} Q{x-24*s:.1f} {y+19*s:.1f} {x} {y+19*s:.1f} Q{x+24*s:.1f} {y+19*s:.1f} {x+24*s:.1f} {y+52*s:.1f}Z', f)
    def tick(x, y, c='#fff', w=4): return P(f'M{x-8} {y} L{x-2} {y+7} L{x+9} {y-8}', 'none', c, w)

    b = ti('Five papers before the first day')
    for i, (h, s) in enumerate([('Ethics', 'letter with|number, date'), ('Place', 'written|permission'), ('Changes', 'all asked for|are done'), ('Tool', 'the approved|version'), ('Supervisor', '"It may begin",|signed')]):
        x = 14+i*156; b += B(x, 56, 146, 150, '#fff', 8, GR, 2) + O(x+73, 84, 17, GT) + tick(x+73, 84) + T(x+73, 122, h, 17.5, 700) + T(x+73, 166, s, 15.5, 500)
    b += bx(14, 226, 380, 50, 'All five on paper: begin', G, 17.5, 700, GT) + bx(406, 226, 380, 50, 'One is missing: no data, no pilot test', R, 17, 700, RT)
    save('gp01-gate', 1, 'Five papers before a study begins', 'Five sheets with a green tick: ethics letter with number and date, written permission of the place, all changes that were asked for are done, the approved version of the tool, and the signature of the supervisor that it may begin. If all five are on paper, begin. If one is missing, no data and no pilot test.', b, 292)

    b = ti('One leads, a second one knows it too')
    for i, (n, h, s, c, f) in enumerate([('Hawa', 'Participants', 'Lina knows it too', RT, R), ('Samuel', 'Data', 'Hawa knows it too', BT, U), ('Lina', 'Text', 'Samuel knows it too', GT, G)]):
        x = 20+i*262; b += B(x, 54, 236, 186, f, 12) + pn(x+118, 82, c, 1.05) + T(x+118, 156, n, 17, 700, c) + T(x+118, 184, h, 19, 700) + T(x+118, 214, s, 15.5, 500)
    b += bx(20, 256, 760, 46, 'All three: collect, discuss, write, answer questions on every part', NAVY, 17, 700, '#fff')
    save('gp01-team', 1, 'Who leads and who knows', 'Three people. Hawa leads participants, and Lina knows it too. Samuel leads data, and Hawa knows it too. Lina leads the text, and Samuel knows it too. All three collect, discuss, write and answer questions on every part.', b, 318)

    b = ti('Fifteen weeks')
    for i, (h, a, z, c) in enumerate([('Start, pilot test', 1, 2, BT), ('Collection', 3, 4, GT), ('Entry, analysis', 5, 7, VT), ('Review', 8, 8, HOT), ('Chapters of the report', 9, 11, BT), ('Final report', 12, 13, GT), ('Defence', 14, 14, HOT), ('Completion', 15, 15, NAVY)]):
        y = 82+i*32; b += T(204, y+13, h, 15.5, 600, INK, 'end') + B(214+(a-1)*38, y, (z-a+1)*38-4, 26, c, 5)
    for w in range(15): b += T(232+w*38, 62, str(w+1), 15, 700)
    b += B(214, 346, 566, 24, '#ffd9c7', 5) + T(204, 358, 'Writing', 15.5, 700, OR, 'end') + T(497, 358, 'two sentences each day, from week 1', 15.5, 700, OR)
    save('gp01-weeks', 1, 'The fifteen weeks of the project', 'A chart of 15 weeks. Weeks 1 and 2 start and pilot test, 3 and 4 collection, 5 to 7 entry and analysis, 8 review, 9 to 11 chapters of the report, 12 and 13 final report, 14 defence, 15 completion. Writing runs through all weeks: two sentences each day.', b, 384)

    b = ti('Test, repair, train, begin')
    for i, (h, s, c) in enumerate([('Test', '10 similar people,|with consent', BT), ('Look', 'Words, time,|order, feelings', VT), ('Repair', 'New version|with a date', YT), ('Train', 'Everybody in|the same way', GT), ('Begin', 'No more|changes', NAVY)]):
        x = 14+i*158; b += cd(x, 56, 138, 116, h, s, c) + (ar(x+139, 114, x+157, 114, w=3) if i < 4 else '')
    b += L(400, 176, 400, 200, 84, 200, w=3, c=RT) + ar(84, 200, 84, 176, c=RT, w=3) + T(242, 218, 'much was wrong? test again', 15.5, 700, RT) + bx(480, 194, 306, 44, 'These ten are not in the results', Y, 16.5, 700, YT)
    save('gp02-pilot', 2, 'The way of the pilot test', 'Five steps: test with 10 similar people and with consent, look at words, time, order and feelings, repair into a new version with a date, train everybody in the same way, begin with no more changes. If much was wrong, test again. The ten people are not in the results.', b, 254)

    b = ti('Do two people see the same? "Whole packet"')
    for r, (nm, y) in enumerate([('Samuel', 84), ('Hawa', 140)]):
        b += T(110, y, nm, 17.5, 700, INK, 'end')
        for k in range(10):
            yes = k < 9 if r == 0 else k < 6; b += O(150+k*62, y, 21, GT if yes else RT) + (tick(150+k*62, y) if yes else L(142+k*62, y-8, 158+k*62, y+8, c='#fff', w=4) + L(158+k*62, y-8, 142+k*62, y+8, c='#fff', w=4))
    b += B(492, 54, 182, 116, 'none', 10, HOT, 4) + T(583, 190, 'different', 16, 700, OR) + T(350, 190, 'the same: 6 + 1 = 7 of 10', 16, 700)
    b += bx(20, 218, 370, 54, 'Rule: turn the packet over.|Does powder fall out? Then "no"', Y, 16.5, 700) + bx(410, 218, 370, 54, 'After the rule: 9 of 10|Aim: 9 of 10 on each step', G, 16.5, 700, GT)
    save('gp02-agree', 2, 'Agreement between two observers', 'Two lines with ten marks each. Samuel says yes nine times and no once. Hawa says yes six times and no four times. They are the same in 7 of 10 and different in 3. A rule is made: turn the packet over, and if powder falls out it is no. After the rule they agree in 9 of 10.', b, 288)

    b = ti('One day of collection')
    for i, (h, s, c, f) in enumerate([('Before', ['Room, water, soap, bottles', 'Sheets with numbers', 'List: who was chosen?'], BT, U), ('With each person', ['Invite, read aloud', '"In your own words?"', 'Ask and observe', 'Check the sheet', 'Show the right way'], GT, G), ('After', ['Count: yes + no = invited', 'Two locked places', 'Field diary'], VT, V)]):
        x = 20+i*262; b += cd(x, 54, 236, 220, h, '', c, f, hz=18) + (ar(x+237, 164, x+261, 164) if i < 2 else '')
        for k, t in enumerate(s): b += O(x+20, 116+k*32, 10, c) + T(x+20, 116+k*32, str(k+1), 13, 700, '#fff') + T(x+38, 116+k*32, t, 15, 600, INK, 'start')
    b += T(400, 304, 'If the numbers do not fit, look for the error today', 17.5, 700)
    save('gp03-day', 3, 'One day of collection', 'Three cards. Before: room, water, soap, bottles; sheets with numbers; the list of who was chosen. With each person: invite and read aloud, ask for own words, ask and observe, check the sheet, show the right way. After: count that yes and no make the number invited, two locked places, field diary. If the numbers do not fit, look for the error today.', b, 322)

    b = ti('Plan and reality (invented)')
    X, Yv = (lambda d: 90+d*48), (lambda v: 300-v*.78)
    for v in (0, 100, 200, 300): b += L(90, Yv(v), 600, Yv(v), c='#e3eaf2', w=1.5) + T(80, Yv(v), str(v), 14.5, 600, '#41536b', 'end')
    real = [0, 28, 55, 80, 97, 116, 138, 176, 212, 246, 276]
    b += L(*[c for d in range(11) for c in (X(d), Yv(d*27))], c=GR, w=4, dash='9 7') + L(*[c for d, v in enumerate(real) for c in (X(d), Yv(v))], c=BT, w=5) + ''.join(O(X(d), Yv(v), 6, BT) for d, v in enumerate(real) if d)
    b += ''.join(T(X(d), 320, str(d), 14.5, 600) for d in range(1, 11)) + T(330, 344, 'day of collection', 15.5, 700)
    b += T(606, Yv(270)+14, 'plan: 270', 15.5, 700, '#41536b', 'start') + T(606, Yv(276)-8, 'reality: 276', 15.5, 700, BT, 'start') + ar(470, 252, 384, 210, c=HOT, w=3) + bx(474, 232, 306, 50, 'Three days below the plan:|a second table on day 7', '#ffe9d6', 15.5, 700, OR)
    save('gp04-count', 4, 'A daily chart of the collection', 'A line chart with invented numbers for ten days. The plan rises evenly to 270. The real line rises from 28 on day 1 to 80 on day 3, then falls below the plan: 97, 116 and 138 on days 4 to 6. After three days below the plan the group adds a second table on day 7, and the line reaches 276 on day 10.', b, 360)

    b = ti('Enter twice, compare, look at the paper')
    b += B(20, 104, 130, 96, '#fff', 8, GR, 2) + ''.join(L(36, 128+k*18, 134, 128+k*18, c=GR, w=3) for k in range(4)) + T(85, 220, '276 sheets', 16.5, 700)
    b += ar(152, 130, 206, 92) + ar(152, 174, 206, 212) + bx(210, 62, 170, 56, 'File A|Samuel', U, 16.5, 700) + bx(210, 186, 170, 56, 'File B|Hawa', V, 16.5, 700) + ar(382, 92, 430, 130) + ar(382, 212, 430, 174)
    b += bx(434, 116, 150, 72, 'Compare|53 cells differ', Y, 16.5, 700) + ar(586, 152, 626, 152) + bx(630, 104, 150, 96, 'Paper decides.|Log. Then|freeze', G, 16.5, 700, GT)
    b += T(400, 280, '53 of 4,416 cells = 1.2%', 18, 700)
    save('gp05-enter', 5, 'Double entry', 'The 276 sheets are entered twice: file A by Samuel and file B by Hawa. The files are compared, and 53 cells differ, which is 1.2 percent of 4,416. The paper decides, the change is written in the log, and then the file is frozen.', b, 298)

    b = ti('The way of the participants (invented)')
    b += bx(120, 54, 250, 50, '900 on the list', U, 17.5, 700) + ar(245, 104, 245, 130) + bx(120, 134, 250, 50, '300 chosen and invited', U, 17.5, 700) + ar(245, 184, 245, 240) + ar(370, 212, 450, 212, c=RT) + L(245, 212, 372, 212, w=4, c=RT) + bx(454, 162, 326, 100, '24 did not take part|15 had no time|6 did not want to|3 had a child who needed care', R, 15.5, 600)
    b += bx(120, 244, 250, 50, '276 took part (92%)', G, 17.5, 700, GT) + ar(245, 294, 245, 330) + bx(120, 334, 250, 50, '276 in the main result', G, 17.5, 700, GT) + bx(454, 324, 326, 70, '262 in the tables with schooling|(14 unknown)', Y, 15.5, 600) + ar(372, 359, 450, 359, c=YT)
    save('gp06-flow', 6, 'Flow diagram of the participants', 'A flow diagram with invented numbers. 900 on the list, 300 chosen and invited. 24 did not take part: 15 had no time, 6 did not want to, 3 had a child who needed care. 276 took part, 92 percent, and all are in the main result. 262 are in the tables with schooling, because it is unknown for 14.', b, 408)

    b = ti('Which step is right? (276 caregivers, invented)')
    for i, (s, n) in enumerate([('1. Washes hands with soap', 232), ('2. Clean water', 243), ('3. Measures one litre', 178), ('4. Whole packet', 262), ('5. Stirs until dissolved', 254), ('6. Use within 24 hours', 221)]):
        v = n/2.76; y = 54+i*40; c = '#d97706' if n == 178 else BT; b += T(262, y+15, s, 16, 700 if n == 178 else 600, INK, 'end') + B(274, y, v*4.3, 30, c, 5) + T(274+v*4.3-10, y+15, f'{v:.0f}%', 16, 700, '#fff', 'end') + T(282+v*4.3, y+15, str(n), 15, 600, INK, 'start')
    b += T(400, 318, 'Measuring one litre is the weakest step', 18, 700, OR)
    save('gp06-steps', 6, 'The six steps of preparing ORS', 'A bar chart with invented data of 276 caregivers. Washes hands with soap 84 percent, clean water 88, measures one litre 64, whole packet 95, stirs until dissolved 92, use within 24 hours 80. Measuring one litre is the weakest step.', b, 336)

    b = ti('Compare inside each layer (invented)')
    for i, (h, a, n1, c, n2, d) in enumerate([('All', 64.8, '105 of 162', 40.4, '46 of 114', '24'), ('Less than 5 years of school', 54.5, '36 of 66', 32.0, '24 of 75', '22'), ('5 years or more', 72.7, '64 of 88', 57.6, '19 of 33', '15')]):
        x = 20+i*262; b += B(x, 52, 236, 262, '#f1f6fc' if i else Y, 12) + T(x+118, 74, h, 16.5, 700) + L(x+20, 256, x+216, 256, c=GR, w=2)
        for k, (v, n, cc) in enumerate([(a, n1, GT), (c, n2, '#d97706')]): b += B(x+36+k*88, 256-v*2, 72, v*2, cc, 4) + T(x+72+k*88, 256-v*2+18, f'{v}%', 16, 700, '#fff') + T(x+72+k*88, 272, n, 14, 600)
        b += T(x+118, 298, f'Difference {d} points', 16, 700)
    b += B(180, 330, 20, 20, GT, 3) + T(208, 340, 'has seen a demonstration', 15.5, 600, INK, 'start') + B(450, 330, 20, 20, '#d97706', 3) + T(478, 340, 'has not', 15.5, 600, INK, 'start')
    save('gp07-layers', 7, 'The same comparison in two layers of schooling', 'Three pairs of bars with invented data. All: 64.8 percent correct with a demonstration and 40.4 without, difference 24 points. Less than 5 years of school: 54.5 and 32.0, difference 22 points. 5 years or more: 72.7 and 57.6, difference 15 points. The difference becomes smaller, but it stays in both layers.', b, 364)

    b = ti('Each objective has its answer')
    for i, (l, r, c, f) in enumerate([('Who took part?', 'Flow and table 1', NAVY, '#e9edf2'), ('Objective 1', '55% are correct (table 2)', BT, U), ('Objective 2', 'One litre is the weakest step (figure 2)', GT, G), ('Objective 3', '24 points more after a demonstration (table 3)', VT, V), ('Additional', 'With this name, at the end', YT, Y)]):
        y = 50+i*50; b += bx(20, y, 200, 42, l, c, 16.5, 700, '#fff') + ar(222, y+21, 266, y+21) + bx(270, y, 510, 42, r, f, 16.5, 600)
    b += T(400, 322, 'Each number has one home: text, table or figure', 17.5, 700)
    save('gp08-order', 8, 'The order of the results', 'Five lines. Who took part: flow and table 1. Objective 1: 55 percent are correct, table 2. Objective 2: one litre is the weakest step, figure 2. Objective 3: 24 points more after a demonstration, table 3. Additional: with this name, at the end. Each number has one home: text, table or figure.', b, 340)

    b = ti('The report is an hourglass')
    b += P('M120 48 H480 L370 168 H230Z', U) + P('M230 174 H370 V234 H230Z', '#a9c8ec') + P('M230 240 H370 L480 372 H120Z', G)
    b += T(300, 74, 'Large problem', 16, 600) + T(300, 106, 'What is known', 16, 600) + T(300, 144, 'Gap, aim', 17, 700) + T(300, 204, 'Methods|Results', 16.5, 700) + T(300, 262, 'Answer', 17, 700) + T(300, 292, 'Other studies, reasons', 15, 600) + T(300, 322, 'Limits', 16, 600) + T(300, 352, 'What it means', 16, 600)
    b += T(520, 104, 'Introduction:|from wide to narrow', 16.5, 700, BT, 'start') + T(520, 304, 'Discussion:|from narrow to wide', 16.5, 700, GT, 'start') + L(384, 144, 500, 144, 500, 204, w=3, c=HOT) + L(500, 204, 500, 262, w=3, c=HOT) + ar(500, 262, 376, 262, c=HOT, w=3) + T(516, 204, 'the aim is answered here', 15.5, 700, OR, 'start')
    save('gp09-hourglass', 9, 'The shape of a report', 'An hourglass. The introduction goes from wide to narrow: large problem, what is known, gap and aim. In the narrow middle stand methods and results. The discussion goes from narrow to wide: the answer, other studies and reasons, limits, what it means. The aim at the end of the introduction is answered at the beginning of the discussion.', b, 388)

    b = ti('A limit has a direction')
    for x, h in [(140, 'What?'), (400, 'In which direction?'), (660, 'How much does it matter?')]: b += T(x, 56, h, 17.5, 700)
    for i, (a, d, m, c) in enumerate([('They knew that|they were observed', 'True share is|probably lower', 'Middle: we stood|two metres away', RT), ('Riverside teaches|each Monday', 'Lower in clinics|without teaching', 'Large for|other places', RT), ('14 do not say how|long they were in school', 'Unknown', 'Small: only in|one table', GR)]):
        y = 76+i*76; b += bx(20, y, 240, 62, a, U, 15.5, 600) + ar(262, y+31, 292, y+31, w=3) + bx(296, y, 208, 62, '', '#f7fbff') + T(386, y+31, d, 15.5, 700) + (ar(482, y+16, 482, y+48, c=RT) if c == RT else T(482, y+31, '?', 24, 700, '#41536b')) + ar(506, y+31, 536, y+31, w=3) + bx(540, y, 240, 62, m, Y, 15.5, 600)
    save('gp09-limits', 9, 'Three limits with direction and weight', 'Three lines. They knew that they were observed: the true share is probably lower; middle weight, because we stood two metres away. Riverside teaches each Monday: the share is lower in clinics without teaching; large for other places. 14 people do not say how long they were in school: direction unknown; small, only in one table.', b, 312)

    b = ti('From the plan to the report')
    b += cd(20, 54, 340, 196, 'Proposal: will', '', BT, U, hz=18) + cd(440, 54, 340, 196, 'Report: did', '', GT, G, hz=18) + ar(364, 152, 434, 152, w=6)
    for i, (a, c) in enumerate([('We will invite 300', 'We invited 300, 276 took part'), ('Three days a week', 'Five days, one more helper'), ('Entered twice', '1.2% differed, repaired')]): b += T(190, 122+i*44, a, 16.5, 600) + T(610, 122+i*44, c, 16.5, 600)
    b += bx(20, 268, 760, 46, 'A change is normal. A hidden change is a fault', Y, 17.5, 700)
    save('gp10-tense', 10, 'From will to did', 'Two cards. Proposal: we will invite 300; three days a week; entered twice. Report: we invited 300, 276 took part; five days and one more helper; 1.2 percent differed and were repaired. A change is normal, a hidden change is a fault.', b, 330)

    b = ti('An abstract of 250 words')
    x = 20
    for h, n, s, c in [('Why', 50, 'Problem|and aim', BT), ('How', 70, 'Design, people,|tool', VT), ('What we found', 90, 'Number, main result|with interval', GT), ('So what', 40, 'Answer,|next step', OR)]:
        w = n*3.04-6; b += B(x, 56, w, 58, c, 8) + T(x+w/2, 85, h, 17, 700, '#fff') + T(x+w/2, 136, f'{n} words', 15.5, 700) + T(x+w/2, 176, s, 15, 500); x += w+6
    b += bx(20, 214, 376, 46, 'Each number as in the report', G, 16.5, 700, GT) + bx(404, 214, 376, 46, 'The end says no more than the results', R, 16.5, 700, RT)
    save('gp11-abstract', 11, 'The four parts of an abstract', 'A bar with four parts of an abstract of 250 words. Why: 50 words, problem and aim. How: 70 words, design, people, tool. What we found: 90 words, number and main result with interval. So what: 40 words, answer and next step. Each number is as in the report. The end says no more than the results.', b, 276)

    b = ti('Read, close, say, write, compare')
    for i, (h, s, c) in enumerate([('Read', 'until you|understand', BT), ('Close', 'the text', VT), ('Say', 'it aloud to|somebody', YT), ('Write', 'in your|own words', GT), ('Compare', 'and add the|source', RT)]):
        x = 14+i*158; b += cd(x, 54, 138, 106, h, s, c) + (ar(x+139, 108, x+157, 108, w=3) if i < 4 else '')
    b += bx(20, 180, 376, 76, 'Three words changed|= still copied', R, 17, 700, RT) + bx(404, 180, 376, 76, 'Own words without a source|= still copied', R, 17, 700, RT)
    save('gp11-words', 11, 'From another text to your own words', 'Five steps: read until you understand, close the text, say it aloud to somebody, write in your own words, compare and add the source. Three words changed is still copied. Own words without a source is still copied.', b, 272)

    b = ti('Four rounds, one question each time')
    for i, (h, s, c, w) in enumerate([('1. Thread', 'Has each objective an answer?', BT, 700), ('2. Paragraphs', 'One idea? Said only once?', VT, 600), ('3. Sentences', 'Short, clear, right tense?', GT, 500), ('4. Numbers and form', 'The same everywhere?', OR, 400)]):
        y = 50+i*62; b += P(f'M{400-w/2} {y} H{400+w/2} L{400+w/2-40} {y+54} H{400-w/2+40}Z', c) + T(400, y+17, h, 16.5, 700, '#fff') + T(400, y+38, s, 15.5, 600, '#fff')
    b += T(400, 322, 'First what is large, then what is small. Four different days', 17.5, 700)
    save('gp12-rounds', 12, 'Four rounds of revision', 'A funnel with four rounds. Thread: has each objective an answer? Paragraphs: one idea, said only once? Sentences: short, clear, right tense? Numbers and form: the same everywhere? First what is large, then what is small, on four different days.', b, 340)

    b = ti('Fifteen minutes')
    x = 20
    for h, m, c in [('Start,|problem', 2, BT), ('Aim', 1, VT), ('Methods,|people', 3.5, GT), ('Results', 4, OR), ('Meaning,|limits', 3, BT), ('Next', 1.5, GT)]:
        w = m*50.6-5; b += B(x, 56, w, 70, c, 6) + T(x+w/2, 91, h, 15, 700, '#fff') + T(x+w/2, 146, f'{m:g} min' if m > 1 else '1', 15, 600); x += w+5.2
    b += B(20, 172, 370, 110, R, 10) + T(205, 194, 'Weak slide', 16, 700, RT) + T(205, 238, '"Results 1"|12 lines of text', 16, 500) + B(410, 172, 370, 110, G, 10) + T(595, 194, 'Strong slide', 16, 700, GT) + T(595, 238, '"About half prepare it correctly"|one chart', 16, 500)
    save('gp13-slides', 13, 'How to use fifteen minutes', 'A bar of 15 minutes: start and problem 2, aim 1, methods and people 3.5, results 4, meaning and limits 3, next step 1.5. A weak slide has the title Results 1 and 12 lines of text. A strong slide has the title About half prepare it correctly and one chart.', b, 298)

    b = ti('One result, four ways to tell it')
    b += O(400, 178, 58, NAVY) + T(400, 178, 'The|result', 18, 700, '#fff')
    for x, y, h, s, c, f, p in [(20, 54, 'Caregivers', 'Bottle and packet,|local language, 5 minutes', GT, G, (346, 154, 286, 122)), (520, 54, 'Health centre', 'One page,|three suggestions', BT, U, (454, 154, 514, 122)), (20, 204, 'District, university', 'Report and|abstract', VT, V, (346, 206, 286, 238)), (520, 204, 'Ethics committee', 'Final note:|the study is closed', YT, Y, (454, 206, 514, 238))]: b += cd(x, y, 260, 104, h, s, c, f) + ar(*p)
    b += T(400, 336, 'The people who gave the answers hear them first', 17.5, 700)
    save('gp13-share', 13, 'Giving the result back', 'In the middle stands the result, with arrows to four groups. Caregivers: bottle and packet, local language, five minutes. Health centre: one page with three suggestions. District and university: report and abstract. Ethics committee: a final note that the study is closed. The people who gave the answers hear them first.', b, 354)
_gp()
