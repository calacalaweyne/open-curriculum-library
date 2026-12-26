"""Original diagrams for PSY201. Loaded by figures.py."""
WARM, ROSE, LILA = '#fff6da', '#ffe3dc', '#ece6fb'
def _n(x, y, n, f=INK): return O(x, y, 18, f) + T(x, y, str(n), 20, 700, '#fff')
def _card(x, y, w, h, head, txt, f=SOFT, z=18, hz=21, hy=30): return B(x, y, w, h, f, 12, INK, 2) + T(x+w/2, y+hy, head, hz, 700) + (T(x+w/2, y+(h+hy+14)/2, txt, z) if txt else '')
def _face(x, y, r=24, m=0, f=SUN):
    k = r/24; q = {1: f'M{x-10*k} {y+7*k}Q{x} {y+17*k} {x+10*k} {y+7*k}', 0: f'M{x-9*k} {y+10*k}L{x+9*k} {y+10*k}', -1: f'M{x-10*k} {y+14*k}Q{x} {y+4*k} {x+10*k} {y+14*k}'}[m]
    return O(x, y, r, f, INK, 2.5) + O(x-8*k, y-5*k, 3*k, INK) + O(x+8*k, y-5*k, 3*k, INK) + f'<path d="{q}" fill="none" stroke="{INK}" stroke-width="{2.6*k}" stroke-linecap="round"/>'
def _man(x, y, f=SKY, s=SKIN): return B(x-24, y+22, 48, 66, f, 20) + O(x, y, 21, s)

# 1 three circles
b = ''.join(f'<circle cx="{x}" cy="{y}" r="152" fill="{c}" fill-opacity=".55" stroke="{INK}" stroke-width="3"/>' for x, y, c in [(400, 170, '#bfe3ff'), (296, 336, '#ffe9a8'), (504, 336, '#ffc9bd')])
b += T(400, 66, 'Biological', 24, 700) + T(400, 108, 'genes, germs, organs,|age, medicines', 18) + T(250, 344, 'Psychological', 22, 700) + T(256, 392, 'thoughts, feelings,|habits, beliefs', 18) + T(552, 344, 'Social', 24, 700) + T(546, 392, 'family, work, money,|culture, services', 18)
b += O(400, 276, 50, '#fff', INK, 3) + T(400, 276, 'The|person', 20, 700)
save('hp01-model', 1, 'The biopsychosocial model', 'Three circles that overlap. Biological: genes, germs, organs, age, medicines. Psychological: thoughts, feelings, habits, beliefs. Social: family, work, money, culture, services. Where all three overlap stands the person.', b, 506)

# 2 three delays
b = L(40, 330, 770, 330, w=10, c='#b9a88f')
for i, (h, s, f, w) in enumerate([('Deciding', 'does not see the danger|shame, cost|somebody else decides', WARM, 'at home'), ('Reaching', 'far away, bad road|no money for transport|night', SOFT, 'on the way'), ('Receiving', 'long wait, no staff|no medicine|rude words', ROSE, 'in the clinic')]):
    x = 30+i*252; b += _card(x, 60, 232, 180, h, s, f, 18, 23, 36) + _n(x+116, 58, i+1) + L(x+116, 242, x+116, 312, w=4, arr=True) + O(x+116, 330, 13, HOT, INK, 3) + T(x+116, 370, w, 20, 700)
b += T(400, 410, 'Each delay can cost a life. Each one needs another kind of help.', 19)
save('hp02-delays', 2, 'Three delays on the way to care', 'A road with three places. At home, delay 1, deciding: does not see the danger, shame, cost, somebody else decides. On the way, delay 2, reaching: far away, bad road, no money for transport, night. In the clinic, delay 3, receiving: long wait, no staff, no medicine, rude words.', b, 440)

# 3 balance
b = P('M400 168L352 416H448Z', NAVY) + B(300, 414, 200, 16, INK, 6) + L(110, 208, 690, 128, w=10) + O(400, 168, 15, HOT, INK, 3)
b += L(110, 208, 60, 268, w=3) + L(110, 208, 270, 268, w=3) + B(24, 268, 290, 142, SOFT, 12, INK, 3) + T(168, 294, 'Reasons to act', 21, 700) + T(168, 354, 'it can happen to me|it would be serious|the action helps|I can do it', 18)
b += L(690, 128, 530, 188, w=3) + L(690, 128, 740, 188, w=3) + B(486, 188, 290, 124, ROSE, 12, INK, 3) + T(630, 214, 'Barriers', 21, 700) + T(630, 264, 'cost, heat, time|fear, shame|what others say', 18)
b += B(250, 20, 300, 62, SUN, 30, INK, 2) + T(400, 51, 'Push to act: today, now', 21, 700) + L(400, 86, 400, 140, w=4, arr=True)
save('hp03-balance', 3, 'The health belief model as a balance', 'A pair of scales. On the lower, heavier left side are reasons to act: it can happen to me, it would be serious, the action helps, I can do it. On the higher right side are barriers: cost, heat, time, fear, shame, what others say. Above it is the push to act: today, now.', b, 446)
b = ''
for i, (h, s, f) in enumerate([('Attitude', 'Is it good or bad for me?', WARM), ('Social norm', 'What do others do|and expect?', SOFT), ('Control', 'Can I do it?', LILA)]):
    y = 16+i*132; b += _card(14, y, 262, 114, h, s, f, 18, 21, 28) + L(280, y+57, 344, 210+(i-1)*22, w=4, arr=True)
b += _card(354, 150, 170, 120, 'Intention', 'I plan to do it', MINT, 18) + L(528, 210, 566, 210, w=5) + T(572, 128, 'the gap', 21, 700, HOT) + L(572, 146, 572, 186, w=4, c=HOT, dash='4 8') + L(572, 234, 572, 274, w=4, c=HOT, dash='4 8') + L(580, 210, 608, 210, w=5, arr=True) + _card(620, 150, 166, 120, 'Behaviour', 'I do it', SUN, 18)
save('hp03-planned', 3, 'From three sources to an intention, and to behaviour', 'Attitude, is it good or bad for me; social norm, what do others do and expect; and control, can I do it, lead to the intention, I plan to do it. Between the intention and the behaviour, I do it, there is a gap.', b, 412)

# 4 habit loop, chart
b = _card(290, 16, 220, 112, '1  Cue', 'I put on my|night clothes', SUN) + _card(540, 260, 230, 112, '2  Action', 'I clean my teeth', MINT) + _card(30, 260, 230, 112, '3  Reward', 'a fresh mouth', ROSE)
b += '<path d="M518 84Q640 120 654 246" fill="none" stroke="%s" stroke-width="6" marker-end="url(#a)"/><path d="M530 330Q400 392 274 330" fill="none" stroke="%s" stroke-width="6" marker-end="url(#a)"/><path d="M146 252Q160 120 280 84" fill="none" stroke="%s" stroke-width="6" marker-end="url(#a)"/>' % (INK, INK, INK) + T(400, 216, 'Same place, same time,|every day', 22, 700)
save('hp04-habit', 4, 'How a habit works', 'A circle of three parts. 1 cue: I put on my night clothes. 2 action: I clean my teeth. 3 reward: a fresh mouth. The reward leads back to the cue. In the middle: same place, same time, every day.', b, 396)
b = T(400, 26, 'Evenings in bed before 23.00, out of 7', 21, 700)
for v in range(0, 8): b += L(90, 370-v*42, 770, 370-v*42, w=1, c='#c9d3df') + T(66, 370-v*42, str(v), 18)
for i, (n, v) in enumerate([('Baseline', 2), ('Week 1', 4), ('Week 2', 5), ('Week 3', 3), ('Week 4', 5)]):
    x = 130+i*130; b += B(x, 370-v*42, 84, v*42, '#9aa9ba' if i == 0 else SKY, 4) + T(x+42, 370-v*42-18, str(v), 22, 700) + T(x+42, 396, n, 19, 700)
b += L(90, 370, 770, 370, w=3) + L(236, 60, 236, 370, w=3, dash='8 8') + T(250, 70, 'the plan begins', 18, a='start') + T(562, 424, 'two examinations', 18)
save('hp04-chart', 4, 'Noor’s four weeks', 'A bar chart: evenings in bed before 23.00, out of 7. Baseline 2. The plan begins. Week 1: 4. Week 2: 5. Week 3: 3, with two examinations. Week 4: 5.', b, 446)

# 5 five A's
b = ''
for i, (h, s, f) in enumerate([('Ask', 'Do you use|tobacco?', SOFT), ('Advise', 'Stopping is|the best thing|for your health', WARM), ('Assess', 'Would you|like to try?', MINT), ('Assist', 'choose a day|make a plan', LILA), ('Arrange', 'See you|next week', ROSE)]):
    x = 8+i*159; b += _card(x, 44, 148, 178, h, s, f, 18, 23, 48) + _n(x+74, 44, i+1)
b += L(400, 228, 400, 262, 240, 262, 240, 292, w=4, arr=True, dash='8 8') + B(60, 298, 360, 62, '#fff', 30, INK, 3) + T(240, 329, 'No? “May I ask you next time?”', 20, 700)
b += L(720, 226, 720, 262, 620, 262, 620, 292, w=4, arr=True) + B(470, 298, 300, 62, SUN, 30, INK, 3) + T(620, 329, 'A slip? Try again.', 20, 700)
save('hp05-five', 5, 'Short advice in five steps', 'Five steps. 1 ask: do you use tobacco? 2 advise: stopping is the best thing for your health. 3 assess: would you like to try? 4 assist: choose a day, make a plan. 5 arrange: see you next week. If the answer in step 3 is no: may I ask you next time? If there is a slip: try again.', b, 376)

# 6 appraisal, response
b = _card(20, 130, 160, 110, 'Event', 'examination', SOFT, 20) + L(184, 185, 218, 185, w=5, arr=True) + _card(228, 116, 214, 138, 'Question 1', 'Is it a danger|for me?', WARM, 20) + L(446, 185, 480, 185, w=5, arr=True) + _card(490, 116, 220, 138, 'Question 2', 'What can I do|about it?', WARM, 20)
b += L(560, 258, 460, 314, w=5, arr=True) + L(640, 258, 666, 314, w=5, arr=True) + B(180, 322, 330, 92, ROSE, 12, INK, 2) + _face(222, 368, 26, -1) + T(384, 368, 'More than I can do:|threat, long stress', 20, 700) + B(540, 322, 250, 92, MINT, 12, INK, 2) + _face(580, 368, 26, 1) + T(692, 368, 'I have a way:|challenge', 20, 700)
b += T(400, 50, 'The same event, two questions, two results', 22, 700)
save('hp06-appraisal', 6, 'Two questions in the head', 'An event, for example an examination, leads to question 1, is it a danger for me, and question 2, what can I do about it. If it is more than I can do, it is a threat and long stress. If I have a way, it is a challenge.', b, 432)
b = B(270, 10, 260, 62, SUN, 12, INK, 3) + T(400, 41, 'The brain sees a danger', 21, 700) + L(330, 76, 210, 106, w=5, arr=True) + L(470, 76, 590, 106, w=5, arr=True)
b += B(20, 114, 368, 226, ROSE, 14, INK, 2) + T(204, 142, 'Fast way: seconds', 22, 700) + T(204, 176, 'nerves and adrenaline', 19) + T(204, 262, 'heart and breathing fast|sugar into the blood|muscles ready|stomach slow, mouth dry', 19, lh=1.4)
b += B(412, 114, 368, 226, WARM, 14, INK, 2) + T(596, 142, 'Slow way: minutes to hours', 22, 700) + T(596, 176, 'hormones and cortisol', 19) + T(596, 262, 'keeps sugar in the blood|helps the body to go on|when there is enough,|the brain stops the signal', 19, lh=1.4)
b += L(204, 344, 300, 384, w=5, arr=True) + L(596, 344, 500, 384, w=5, arr=True) + B(220, 392, 360, 74, MINT, 14, INK, 3) + T(400, 429, 'Back to rest: slow heart,|digestion, sleep', 20, 700)
save('hp06-response', 6, 'The stress response', 'The brain sees a danger. The fast way takes seconds, with nerves and adrenaline: heart and breathing fast, sugar into the blood, muscles ready, stomach slow and mouth dry. The slow way takes minutes to hours, with hormones and cortisol: keeps sugar in the blood, helps the body to go on, and when there is enough, the brain stops the signal. Both end with going back to rest: slow heart, digestion, sleep.', b, 480)

# 7 coping, map, look listen link
b = B(230, 12, 340, 70, SUN, 14, INK, 3) + T(400, 47, 'Can I change it now?', 24, 700) + L(320, 86, 210, 130, w=5, arr=True) + L(480, 86, 590, 130, w=5, arr=True) + T(214, 98, 'yes', 21, 700) + T(588, 98, 'no', 21, 700)
b += _card(20, 138, 366, 170, 'Work on the problem', 'plan, ask, learn,|save, say no', SOFT, 21, 23, 36) + _card(414, 138, 366, 170, 'Take care of the feeling', 'talk, pray, walk, breathe,|cry, laugh, find a meaning', LILA, 21, 23, 36) + L(200, 312, 330, 352, w=5, arr=True) + L(600, 312, 470, 352, w=5, arr=True) + B(170, 358, 460, 64, MINT, 14, INK, 2) + T(400, 390, 'Most real troubles need both', 23, 700)
save('hp07-coping', 7, 'Which way of coping fits?', 'Can I change it now? Yes: work on the problem, plan, ask, learn, save, say no. No: take care of the feeling, talk, pray, walk, breathe, cry, laugh, find a meaning. Most real troubles need both.', b, 440)
b = ''
for x, y, s, w, d in [(150, 90, 'Mother', 11, ''), (400, 56, 'Prayer group', 5, ''), (660, 100, 'Work mate Ali', 11, ''), (130, 330, 'Neighbour', 5, ''), (400, 392, 'Brother:|always quarrel', 4, '9 9'), (670, 320, 'Office for|flood help', 5, '')]: b += L(400, 220, x, y, w=w, c=HOT if d else SKY, dash=d)
for x, y, s, f in [(150, 90, 'Mother', MINT), (400, 50, 'Prayer group', SOFT), (660, 100, 'Work mate Ali', MINT), (130, 330, 'Neighbour', SOFT), (400, 392, 'Brother:|always quarrel', ROSE), (670, 320, 'Office for|flood help', SOFT)]: b += B(x-92, y-34, 184, 68, f, 34, INK, 2) + T(x, y, s, 20, 700)
b += O(400, 220, 58, SUN, INK, 3) + T(400, 220, 'Yusuf', 24, 700) + L(20, 466, 80, 466, w=11, c=SKY) + T(90, 466, 'gives strength', 18, a='start') + L(290, 466, 350, 466, w=5, c=SKY) + T(360, 466, 'a little', 18, a='start') + L(520, 466, 580, 466, w=4, c=HOT, dash='9 9') + T(590, 466, 'costs strength', 18, a='start')
save('hp07-map', 7, 'A support map', 'Yusuf stands in the middle. Thick lines, gives strength: mother and work mate Ali. Thin lines, a little: prayer group, neighbour, office for flood help. Broken line, costs strength: brother, always quarrel.', b, 490)
b = ''
for i, (h, s, f) in enumerate([('Look', 'Is it safe?|Who is injured?|Who is alone?', SUN), ('Listen', 'Go near, say your name|Ask what is needed|Help to calm', SOFT), ('Link', 'Water and blanket|Family, services|True information', MINT)]):
    x = 16+i*262; b += _card(x, 46, 244, 226, h, s, f, 20, 27, 58) + _n(x+122, 46, i+1) + (L(x+246, 160, x+256, 160, w=5, arr=True) if i < 2 else '')
b += T(400, 312, 'Do not press people to tell the story.', 21, 700)
save('hp07-look', 7, 'Look, listen, link', 'Three steps. 1 look: is it safe, who is injured, who is alone? 2 listen: go near, say your name, ask what is needed, help to calm. 3 link: water and blanket, family, services, true information. Do not press people to tell the story.', b, 340)

# 8 gate, circle
b = ''
for k, (t, f, g, n, h1, h2) in enumerate([('Gate open: more pain', ROSE, 60, 5, 'fear, alone,', 'poor sleep, only the pain'), ('Gate nearly closed: less pain', MINT, 16, 1, 'rubbing, calm, company,', 'attention elsewhere, medicine')]):
    y = 14+k*230; b += B(10, y, 780, 212, f, 14, INK, 2) + T(400, y+28, t, 23, 700) + B(28, y+80, 130, 66, '#fff', 12, INK, 2) + T(93, y+113, 'Injury', 21, 700) + B(642, y+80, 130, 66, SUN, 12, INK, 2) + T(707, y+113, 'Brain', 21, 700)
    b += B(385, y+50, 26, 64-g/2, NAVY, 3) + B(385, y+114+g/2, 26, 48-g/2+4, NAVY, 3) + ''.join(L(168, y+92+j*10.5, 368, y+92+j*10.5, w=4, c=HOT) for j in range(5)) + ''.join(L(420, y+113+(j-(n-1)/2)*10.5, 626, y+113+(j-(n-1)/2)*10.5, w=4, c=HOT, arr=(n == 1 or j == 2)) for j in range(n)) + T(400, y+190, h1+' '+h2, 19)
b += ''
save('hp08-gate', 8, 'The gate in the spinal cord', 'Two pictures. In both, five signals go from an injury toward a gate in the spinal cord. When the gate is open, all five go on to the brain: more pain. This happens with fear, being alone, poor sleep, and thinking only of the pain. When the gate is nearly closed, one goes on: less pain. This happens with rubbing, calm, company, attention elsewhere, and medicine.', b, 470)
b = ''
pts = [(400, 62, 'Pain', ROSE), (650, 180, '“Something|is breaking”', WARM), (560, 350, 'Moves less', SOFT), (240, 350, 'Weak muscles', SOFT), (150, 180, 'Life becomes small', LILA)]
for x, y, s, f in pts: b += B(x-128, y-36, 256, 72, f, 36, INK, 2) + T(x, y, s, 21, 700)
for a, c in [((530, 80), (620, 138)), ((650, 220), (612, 308)), ((428, 350), (376, 350)), ((188, 312), (160, 222)), ((180, 142), (268, 82))]: b += L(*a, *c, w=5, arr=True)
b += B(284, 172, 232, 92, MINT, 14, INK, 3) + T(400, 218, 'The way out:|small steps', 23, 700) + L(470, 268, 516, 308, w=5, arr=True, c=INK, dash='8 8')
save('hp08-circle', 8, 'The fear circle, and the way out', 'A circle: pain; the thought, something is breaking; moves less; weak muscles; life becomes small; and back to pain. In the middle is the way out: small steps, which begin at moving less.', b, 404)

# 9 waves, work
b = L(50, 330, 780, 330, w=4, arr=True) + L(50, 330, 50, 40, w=4, arr=True) + T(60, 24, 'how strong the feelings are', 18, a='start') + T(740, 356, 'time', 19)
b += '<path d="M54 300C70 60 100 60 130 170S190 280 230 210S290 290 340 270S390 130 430 140S490 290 540 285S580 180 615 190S680 300 760 298" fill="none" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % SKY
for x, y, s in [(140, 52, 'diagnosis'), (430, 100, 'new medicine'), (622, 140, 'a friend with the|same illness dies')]: b += T(x, y, s, 20, 700)
b += T(400, 396, 'Feelings come back like waves. There is no fixed order.', 21, 700)
save('hp09-waves', 9, 'Feelings after a diagnosis', 'A line goes up and down with time. It is highest after the diagnosis, becomes lower, and rises again with a new medicine and when a friend with the same illness dies. Feelings come back like waves. There is no fixed order.', b, 420)
b = ''
for i, (h, s, q, f) in enumerate([('Treatment', 'tablets, diet,|checks', 'Which part is|the hardest?', SOFT), ('Daily life', 'job, children,|friends', 'What have you had|to give up?', WARM), ('Feelings', 'fear, anger,|who am I now?', 'How do you manage|on bad days?', ROSE)]):
    x = 16+i*262; b += _card(x, 14, 244, 150, h, s, f, 20, 25, 34) + L(x+122, 168, x+122, 198, w=4, arr=True) + B(x, 206, 244, 92, '#fff', 30, INK, 2) + T(x+122, 252, q, 20, 700)
b += T(400, 330, 'We often ask only about the first one.', 21, 700)
save('hp09-work', 9, 'Three kinds of work', 'Three kinds of work of a person with a long-term illness, each with a question. Treatment, tablets, diet, checks: which part is the hardest? Daily life, job, children, friends: what have you had to give up? Feelings, fear, anger, who am I now: how do you manage on bad days? We often ask only about the first one.', b, 356)

# 10 loop, five reasons
b = _card(280, 14, 240, 104, '1  Explain', 'one to three things', SOFT, 20) + _card(530, 176, 250, 104, '2  Ask', '“Tell me in your words”', SUN, 19) + _card(280, 330, 240, 104, '3  Listen', 'What is missing?', LILA, 20) + _card(20, 176, 250, 104, '4  Explain again', 'in another way', ROSE, 20)
b += L(524, 80, 610, 166, w=6, arr=True) + L(610, 286, 530, 366, w=6, arr=True) + L(274, 366, 190, 290, w=6, arr=True) + L(190, 170, 270, 84, w=6, arr=True) + B(300, 190, 200, 76, MINT, 38, INK, 3) + T(400, 228, 'until it is|clear', 21, 700)
save('hp10-loop', 10, 'The teach-back circle', 'A circle of four steps. 1 explain, one to three things. 2 ask: tell me in your words. 3 listen: what is missing? 4 explain again in another way, and back to step 1, until it is clear.', b, 450)
b = ''
for i, (h, s, f) in enumerate([('Person', 'forgets, fears,|beliefs', ROSE), ('Illness', 'feels nothing,|or is sad', WARM), ('Treatment', 'side effects,|many tablets', SOFT), ('System', 'long wait,|empty store', LILA), ('Life', 'money, distance,|work, family', MINT)]):
    x = 8+i*159; b += _card(x, 12, 148, 134, h, s, f, 17, 21, 30) + L(x+74, 150, 400+(i-2)*34, 206, w=4, arr=True)
b += B(230, 214, 340, 70, '#fff', 14, INK, 3) + T(400, 249, 'A dose is not taken', 24, 700) + T(400, 316, 'Only one of the five groups is the person.', 21, 700)
save('hp10-five', 10, 'Five groups of reasons', 'Five groups of reasons lead to a dose that is not taken. Person: forgets, fears, beliefs. Illness: feels nothing, or is sad. Treatment: side effects, many tablets. System: long wait, empty store. Life: money, distance, work, family. Only one of the five groups is the person.', b, 340)

# 11 ages
b = ''
for i, (a, q, h, f, s) in enumerate([('0 to 2', '“Are you|here?”', 'parent stays,|known cloth', WARM, .62), ('3 to 6', '“Was I|bad?”', '“Nobody’s|fault”; play', ROSE, .78), ('7 to 11', '“How does|it work?”', 'draw, simple|reasons', SOFT, .92), ('12 and older', '“What will my|friends think?”', 'privacy,|real decisions', LILA, 1.08)]):
    x = 100+i*200; b += B(x-94, 10, 188, 92, '#fff', 24, INK, 2) + T(x, 56, q, 20, 700) + P(f'M{x-12} 101L{x+12} 101L{x} 122Z', INK) + f'<g transform="translate({x} {262-88*s}) scale({s})">' + _man(0, 0, [SUN, HOT, SKY, NAVY][i], [SKIN, '#8a5a3a', '#c98f62', SKIN][i]) + '</g>' + L(x-60, 264, x+60, 264, w=3, c='#b9a88f') + B(x-94, 278, 188, 116, f, 12, INK, 2) + T(x, 302, a, 21, 700) + T(x, 350, h, 18)
save('hp11-ages', 11, 'What a child may think, and what helps', 'Four children, from small to tall. 0 to 2: are you here? Parent stays, known cloth. 3 to 6: was I bad? Nobody’s fault, play. 7 to 11: how does it work? Draw, simple reasons. 12 and older: what will my friends think? Privacy, real decisions.', b, 406)

# 12 two kinds of days
b = _card(20, 60, 300, 236, 'Toward the loss', 'cry|look at photographs|visit the grave|pray, remember', LILA, 21, 24, 38) + _card(480, 60, 300, 236, 'Toward life', 'cook, work|learn something new|see friends|laugh', MINT, 21, 24, 38)
b += '<path d="M326 120Q400 70 466 120" fill="none" stroke="%s" stroke-width="7" marker-end="url(#a)"/><path d="M474 236Q400 286 334 236" fill="none" stroke="%s" stroke-width="7" marker-end="url(#a)"/>' % (INK, INK) + T(400, 178, 'back and|forth', 23, 700) + T(400, 28, 'Grief', 27, 700) + T(400, 330, 'Both are needed. The order is different for each person.', 21, 700)
save('hp12-two', 12, 'Two kinds of days in grief', 'Two boxes with arrows that go back and forth. Toward the loss: cry, look at photographs, visit the grave, pray, remember. Toward life: cook, work, learn something new, see friends, laugh. Both are needed. The order is different for each person.', b, 356)

# 13 burnout, peer
b = ''
for i, (h, s, f, w) in enumerate([('No energy left', '“I am tired before|the shift begins.”', ROSE, 1), ('Distance', '“They only|complain.”', SOFT, 2), ('Feeling less able', '“Nothing that I do|helps.”', WARM, 3)]):
    x = 16+i*262; b += _card(x, 104, 244, 156, h, s, f, 20, 23, 38) + L(400, 68, x+122, 98, w=4, arr=True)
b += B(170, 10, 460, 58, SUN, 14, INK, 3) + T(400, 39, 'Long stress at work, not managed well', 22, 700) + T(400, 294, 'A problem of work, and not an illness (ICD-11)', 21, 700)
save('hp13-three', 13, 'Three signs of burnout', 'Long stress at work that is not managed well leads to three signs. No energy left: I am tired before the shift begins. Distance: they only complain. Feeling less able: nothing that I do helps. It is a problem of work, and not an illness, in ICD-11.', b, 320)
b = ''
for i, (h, s, f) in enumerate([('See', 'silent, late,|no lunch', WARM), ('Ask', 'alone: “How are|you, really?”', SOFT), ('Listen', 'no advice,|no judging', LILA), ('Help', 'with one|small thing', ROSE), ('Link', 'go with them,|ask again', MINT)]):
    x = 8+i*159; y = 176-i*30; b += _card(x, y, 148, 300-y, h, '', f, 17, 23, 48) + T(x+74, y+96, s, 18) + _n(x+74, y, i+1)
b += T(400, 332, 'Danger to life or to patients? Do not keep it to yourself.', 21, 700)
save('hp13-peer', 13, 'Peer support in five steps', 'Five steps that go up like stairs. 1 see: silent, late, no lunch. 2 ask, alone: how are you, really? 3 listen: no advice, no judging. 4 help with one small thing. 5 link: go with them, ask again. Danger to life or to patients: do not keep it to yourself.', b, 356)
