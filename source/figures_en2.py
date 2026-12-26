"""Original diagrams for ENG102. Loaded by figures.py."""
VIO2 = '#8f1d4a'
# 1 plan of a text
b = B(40, 14, 230, 470, '#fff', 8, INK, 3) + T(155, 42, 'The cold room', 19, 700)
for i, f in enumerate([SOFT, HOT, SUN, MINT, MINT, HOT, MINT, SOFT]):
    y = 64+i*51; b += B(58, y, 194, 42, f, 5) + T(74, y+21, str(i+1), 17, 700) + ''.join(L(94, y+12+k*9, 238-k*22, y+12+k*9, w=2, c='#7d8fa3') for k in range(3))
for y0, y1, h, s in [(64, 106, 'Situation', 'What was it like?'), (115, 208, 'Problem and first try', 'What was wrong? What did not help?'), (217, 310, 'Solution', 'Where did the idea come from? Who paid?'), (319, 361, 'New problem', 'What went wrong? Which rules?'), (370, 463, 'Result and limit', 'What is better? What is not solved?')]:
    m = (y0+y1)/2; b += L(278, y0+4, 292, y0+4, 292, y1-4, 278, y1-4, w=3) + L(292, m, 322, m, w=3) + T(334, m-12, h, 21, 700, a='start') + T(334, m+13, s, 18, a='start')
save('en201-map', 1, 'The plan of a text', 'A page with eight paragraphs, numbered 1 to 8. Brackets join them to five parts of the plan. Paragraph 1: situation. Paragraphs 2 and 3: problem and first try. Paragraphs 4 and 5: solution. Paragraph 6: new problem. Paragraphs 7 and 8: result and limit. Each part has a question.', b, 498)

# 2 future forms
b = T(400, 26, 'What does the speaker want to show?', 22, 700)
for i, (h, s, e, f, c) in enumerate([('will', 'I decide now', 'I will open the door.', SUN, INK), ('be going to', 'I have a plan', 'I am going to learn French.', MINT, INK), ('present continuous', 'It is arranged', 'I am meeting her at ten.', SKY, '#fff'), ('present simple', 'It is on a timetable', 'The bus leaves at six.', NAVY, '#fff')]):
    y = 50+i*78; b += B(20, y, 230, 64, f, 10) + T(135, y+32, h, 21, 700, c) + L(256, y+32, 288, y+32, w=4, arr=True) + T(302, y+32, s, 20, 700, a='start') + T(510, y+32, e, 19, a='start')
b += L(20, 368, 780, 368, w=2, c='#b8c4d2') + T(400, 392, 'After when, before, after, until, as soon as: use the present', 20, 700) + B(90, 412, 300, 50, SOFT, 8, INK, 2) + T(240, 437, 'When I arrive,', 21, 600) + B(410, 412, 300, 50, SUN, 8, INK, 2) + T(560, 437, 'I will call you.', 21, 600)
save('en202-future', 2, 'Four ways to talk about the future', 'Four rows. Will: I decide now, I will open the door. Be going to: I have a plan, I am going to learn French. Present continuous: it is arranged, I am meeting her at ten. Present simple: it is on a timetable, The bus leaves at six. Below: after when, before, after, until and as soon as, use the present: When I arrive, I will call you.', b, 478)

# 3 rules
b = ''
for i, (h, s, e, f, c) in enumerate([('must, have to', 'It is necessary', 'You must wear a helmet.', NAVY, '#fff'), ('should', 'It is a good idea', 'You should drink water.', SKY, '#fff'), ('can, may', 'It is allowed', 'You may use the wood.', MINT, INK), ('do not have to', 'It is not necessary. You can choose', 'You do not have to pay.', SUN, INK), ('must not', 'It is forbidden. Do not do it', 'You must not touch the wire.', VIO2, '#fff')]):
    y = 14+i*84; b += B(20, y, 230, 70, f, 10) + T(135, y+35, h, 22, 700, c) + T(272, y+20, s, 20, 700, a='start') + T(272, y+50, e, 19, a='start')
b += L(680, 301, 768, 301, 768, 385, 680, 385, w=4, c=VIO2) + T(712, 332, 'not the', 17, 700, VIO2) + T(712, 354, 'same!', 17, 700, VIO2)
save('en203-rules', 3, 'Rules, advice and permission', 'Five rows. Must, have to: it is necessary, You must wear a helmet. Should: it is a good idea, You should drink water. Can, may: it is allowed, You may use the wood. Do not have to: it is not necessary, you can choose, You do not have to pay. Must not: it is forbidden, You must not touch the wire. A bracket joins the last two rows with the words: not the same.', b, 446)

# 4 conditions
b = ''
for i, (h, a_, r, s, f, c) in enumerate([('Always true', 'If you heat ice,', 'it melts.', 'if + present, present', MINT, INK), ('Possible', 'If it rains,', 'we will stay at home.', 'if + present, will + base verb', SUN, INK), ('Not real now', 'If I had a car,', 'I would drive.', 'if + past, would + base verb', VIO2, '#fff')]):
    y = 14+i*142; b += B(20, y, 160, 122, f, 12) + T(100, y+61, h, 21, 700, c) + B(200, y, 230, 70, SOFT, 8, INK, 2) + T(315, y+35, a_, 21, 600) + L(434, y+35, 466, y+35, w=4, arr=True) + B(476, y, 304, 70, '#fff', 8, INK, 2) + T(628, y+35, r, 21, 600) + T(490, y+98, s, 20, 700)
b += T(315, 446, 'condition', 19, 700) + T(628, 446, 'result', 19, 700)
save('en204-conditions', 4, 'Three kinds of condition', 'Three rows, each with a condition and a result. Always true: If you heat ice, it melts. If and present, present. Possible: If it rains, we will stay at home. If and present, will and base verb. Not real now: If I had a car, I would drive. If and past, would and base verb.', b, 464)

# 5 process
st = [('collected', SOFT), ('sorted', SOFT), ('mixed|with water', MINT), ('cleaned', MINT), ('pressed', SUN), ('dried', SUN)]
b = T(400, 26, 'Old paper goes in, new paper comes out', 22, 700)
for i, (s, f) in enumerate(st):
    x, y = (30+i*262 if i < 3 else 30+(5-i)*262), (54 if i < 3 else 196)
    b += B(x, y, 210, 92, f, 12, INK, 2) + O(x+24, y+24, 15, INK) + T(x+24, y+24, str(i+1), 17, 700, '#fff') + T(x+118, y+50, 'is '+s, 20, 700)
b += L(242, 100, 284, 100, w=4, arr=True) + L(504, 100, 546, 100, w=4, arr=True) + L(659, 150, 659, 188, w=4, arr=True) + L(552, 242, 510, 242, w=4, arr=True) + L(290, 242, 248, 242, w=4, arr=True)
b += L(20, 312, 780, 312, w=2, c='#b8c4d2') + B(30, 330, 350, 112, SOFT, 10) + T(205, 356, 'Process: I want to understand', 19, 700) + T(205, 392, 'The paper is sorted.', 21) + T(205, 422, 'be + past participle', 18, 600)
b += B(420, 330, 350, 112, SUN, 10) + T(595, 356, 'Instruction: I want to do it', 19, 700) + T(595, 392, 'Sort the paper.', 21) + T(595, 422, 'base verb', 18, 600)
save('en205-process', 5, 'A process and an instruction', 'Six steps in order: old paper is collected, is sorted, is mixed with water, is cleaned, is pressed, is dried. Below, two boxes. Process, I want to understand: The paper is sorted, be and past participle. Instruction, I want to do it: Sort the paper, base verb.', b, 456)

# 6 relative clause
b = B(20, 14, 300, 60, SKY, 8) + T(170, 44, 'I know a woman.', 22, 700, '#fff') + B(480, 14, 300, 60, SUN, 8) + T(630, 44, 'She repairs radios.', 22, 700) + T(400, 44, '+', 32, 700)
b += L(170, 80, 220, 122, w=4, arr=True) + L(630, 80, 580, 122, w=4, arr=True) + B(60, 130, 280, 66, SKY, 8) + T(200, 163, 'I know a woman', 23, 700, '#fff') + B(340, 130, 100, 66, HOT, 0) + T(390, 163, 'who', 24, 700) + B(440, 130, 300, 66, SUN, 8) + T(590, 163, 'repairs radios.', 23, 700)
b += T(400, 222, 'who takes the place of she. Do not say both', 20, 600) + L(20, 246, 780, 246, w=2, c='#b8c4d2')
for i, (w_, s, e) in enumerate([('who', 'people', 'the man who sold it'), ('which, that', 'things and animals', 'the bus that goes to the port'), ('where', 'places', 'the room where we eat'), ('whose', 'owning', 'a girl whose brother plays')]):
    y = 262+i*52; b += B(20, y, 180, 44, HOT, 8) + T(110, y+22, w_, 21, 700) + T(220, y+22, s, 20, 700, a='start') + T(430, y+22, e, 20, a='start')
save('en206-relative', 6, 'Two sentences become one', 'I know a woman, plus, She repairs radios, becomes: I know a woman who repairs radios. Who takes the place of she. Below: who for people, the man who sold it. Which or that for things and animals, the bus that goes to the port. Where for places, the room where we eat. Whose for owning, a girl whose brother plays.', b, 478)

# 7 two speakers
b = B(30, 10, 740, 470, '#fff', 8, INK, 3) + T(50, 36, '9 May: Should the market open at night?', 20, 700, a='start') + L(30, 60, 770, 60, w=3) + L(400, 60, 400, 322, w=3)
b += B(32, 62, 366, 42, SKY, 0) + T(215, 83, 'L = Mrs Lund, sells soup', 19, 700, '#fff') + B(402, 62, 366, 42, SUN, 0) + T(585, 83, 'O = Mr Okafor, lives above', 19, 700)
for y, l, r in [(134, '+ workers have no time by day', ''), (178, '+ cooler in the evening', '– noise under the window'), (222, '+ jobs for young people', '– rubbish in the morning'), (266, '', '– children: school at 7')]: b += T(48, y, l, 19, a='start') + T(418, y, r, 19, a='start')
b += L(330, 178, 408, 178, w=2.5, arr=True) + T(400, 304, 'answers stand on the same line', 16, 600, VIO2)
b += L(30, 322, 770, 322, w=3) + B(32, 324, 736, 56, MINT, 0) + T(50, 352, 'Both: two evenings a week, until ten, cleaning at the end', 20, 700, a='start') + L(30, 380, 770, 380, w=3) + T(50, 406, 'Summary', 19, 700, a='start') + T(50, 446, 'They discuss whether a market should open at night. L thinks ...,|but O is worried about .... In the end, both agree to ...', 18, a='start')
b = b.replace('answers stand on the same line', '')
save('en207-speakers', 7, 'Notes for two speakers', 'A page with the title Should the market open at night? Two columns. Left, Mrs Lund, who sells soup, with plus signs: workers have no time by day, cooler in the evening, jobs for young people. Right, Mr Okafor, who lives above, with minus signs: noise under the window, rubbish in the morning, children go to school at seven. An arrow joins a point and its answer on the same line. Below: Both agree on two evenings a week, until ten, with cleaning at the end. At the bottom is a space for the summary.', b, 492)

# 8 line chart
V = [40, 50, 65, 65, 45, 80]; X = [130+i*122 for i in range(6)]; Y = lambda v: 400-v*3.35
b = T(400, 24, 'People who borrowed a bicycle, January to June', 21, 700)
for k in range(0, 101, 20): b += (L(90, Y(k), 760, Y(k), w=1.5, c='#c9d3df') if k else '') + T(78, Y(k), str(k), 17, a='end')
b += L(90, 50, 90, 400, 764, 400, w=4) + ''.join(L(X[i], Y(V[i]), X[i+1], Y(V[i+1]), w=6, c=SKY) for i in range(5)) + ''.join(O(x, Y(v), 9, NAVY) + T(x, 422, m, 17) for x, v, m in zip(X, V, ['January', 'February', 'March', 'April', 'May', 'June']))
b += ''.join(T(X[i], Y(V[i])+d, str(V[i]), 19, 700) for i, d in [(0, 26), (1, 26), (2, -22), (3, -22), (4, 26), (5, -22)])
b += T(222, 190, 'rose', 21, 700, VIO2) + T(435, 134, 'stayed the same', 20, 700, VIO2) + T(604, 192, 'fell', 21, 700, VIO2) + T(645, 138, 'rose sharply', 20, 700, VIO2)
b += f'<g transform="rotate(-90 28 225)">{T(28, 225, "Number of people", 17, 600)}</g>' + T(425, 450, 'Month', 17, 600)
save('en208-line', 8, 'A line chart and its words', 'A line chart: people who borrowed a bicycle, January to June. January 40, February 50, March 65, April 65, May 45, June 80. The scale begins at zero. Words on the line: rose from January to March, stayed the same in April, fell in May, rose sharply in June.', b, 466)

# 9 email
b = B(230, 10, 550, 450, '#fff', 12, INK, 3) + B(230, 10, 550, 60, SOFT, 12) + L(230, 70, 780, 70, w=2)
for n, y, h, y0, s in [(1, 40, 'Subject', 40, 'Slides of 4 May, ENG102, group B'), (2, 100, 'Opening', 100, 'Dear Dr Weber,'), (3, 160, 'Who and why', 160, 'My name is Ines Moreau. I am in group B|of ENG102. I was absent on 4 May.'), (4, 248, 'Details and request', 248, 'I would like to read the slides before the|test. Could you tell me where to find them?'), (5, 330, 'Closing sentence', 330, 'Thank you for your help.'), (6, 402, 'Closing and name', 402, 'Kind regards,|Ines Moreau')]:
    b += O(24, y, 16, VIO2) + T(24, y, str(n), 18, 700, '#fff') + T(48, y, h, 18, 700, a='start') + T(254, y0, s, 20, 700 if n == 1 else 400, a='start')
save('en209-email', 9, 'The six parts of a formal email', 'An email with six numbered parts. 1 Subject: Slides of 4 May, ENG102, group B. 2 Opening: Dear Dr Weber. 3 Who and why: My name is Ines Moreau. I am in group B of ENG102. I was absent on 4 May. 4 Details and request: I would like to read the slides before the test. Could you tell me where to find them? 5 Closing sentence: Thank you for your help. 6 Closing and name: Kind regards, Ines Moreau.', b, 472)

# 10 bridge
b = B(20, 20, 270, 300, SOFT, 10, INK, 3) + B(510, 20, 270, 300, MINT, 10, INK, 3) + T(155, 50, 'Paragraph 1', 19) + T(155, 80, 'Problem', 25, 700) + T(645, 50, 'Paragraph 2', 19) + T(645, 80, 'Solution', 25, 700)
for x, ls in [(155, ['point', 'reason', 'example', 'result']), (645, ['bridge sentence', 'change 1 + purpose', 'change 2', 'result and limit'])]:
    for i, s in enumerate(ls): b += B(x-115, 106+i*52, 230, 42, SUN if s == 'bridge sentence' else '#fff', 6, INK, 2) + T(x, 127+i*52, s, 19, 700 if s == 'bridge sentence' else 400)
b += P('M290 236Q400 130 510 236V262Q400 158 290 262Z', HOT) + ''.join(L(x, y, x, 300, w=3, c='#c9502b') for x, y in [(330, 226), (365, 206), (400, 198), (435, 206), (470, 226)]) + L(290, 300, 510, 300, w=5, c='#c9502b')
b += T(400, 120, 'looks back|and goes on', 20, 700) + B(60, 344, 680, 66, SUN, 10) + T(400, 377, 'To bring the students back, the college made two changes.', 21, 700) + T(240, 432, 'looks back', 18, 600) + T(570, 432, 'goes on', 18, 600)
save('en210-bridge', 10, 'Two paragraphs and a bridge', 'Two boxes joined by a bridge. Left, paragraph 1, problem: point, reason, example, result. Right, paragraph 2, solution: bridge sentence, change 1 and purpose, change 2, result and limit. The bridge looks back and goes on. Example: To bring the students back, the college made two changes. The first part looks back, and the second part goes on.', b, 452)

# 11 essay
b = P('M190 14H610L500 118H300Z', NAVY) + T(400, 40, 'Introduction', 21, 700, '#fff') + T(400, 68, 'the topic, then', 18, 400, '#fff') + T(400, 96, 'my main point', 19, 700, '#fff')
for y, h, s in [(128, 'Body 1: first point', 'reason, example, result'), (222, 'Body 2: second point', 'bridge, reason, example, result')]: b += B(210, y, 380, 84, SUN, 8, INK, 2) + T(400, y+28, h, 21, 700) + T(400, y+58, s, 18)
b += P('M300 316H500L610 420H190Z', SKY) + T(400, 340, 'my main point', 19, 700, '#fff') + T(400, 366, 'in new words, and what follows', 18, 400, '#fff') + T(400, 396, 'Conclusion', 21, 700, '#fff')
b += L(150, 66, 104, 66, 104, 370, 150, 370, w=4, c=VIO2) + T(20, 218, 'They|must|match', 19, 700, VIO2, a='start')
for y, s in [(66, '40 to 60 words'), (218, '160 to 190 words'), (368, '40 to 60 words')]: b += T(700, y, s, 18, 700)
save('en211-essay', 11, 'The shape of a short essay', 'Four blocks. The introduction is wide at the top and narrow at the bottom: the topic, then my main point, 40 to 60 words. Two body blocks: first point with reason, example and result; second point with bridge, reason, example and result; together 160 to 190 words. The conclusion is narrow at the top and wide at the bottom: my main point in new words, and what follows, 40 to 60 words. A line joins introduction and conclusion: they must match.', b, 434)

# 12 discussion
b = O(210, 220, 92, '#e9dcc6', INK, 3) + T(210, 208, 'Our|question', 22, 700) + T(210, 254, '10 minutes', 18)
for x, y, h, s, f, c in [(210, 60, 'Leader', 'asks all', NAVY, '#fff'), (84, 220, 'Time-|keeper', '', SUN, INK), (336, 220, 'Note|taker', '', MINT, INK), (210, 380, 'Speaker', 'reports', HOT, INK)]: b += O(x, y, 52, f, INK, 2) + T(x, y-8 if s else y, h, 18, 700, c) + (T(x, y+16, s, 13.5, 400, c) if s else '')
b += L(420, 20, 420, 430, w=2, c='#b8c4d2')
for i, (h, s, f, c) in enumerate([('Opinion', 'I think that ...', NAVY, '#fff'), ('Reason', 'because ...', SKY, '#fff'), ('Example', 'For example, ...', SUN, INK)]):
    y = 20+i*76; b += B(450, y, 140, 56, f, 8) + T(520, y+28, h, 20, 700, c) + T(606, y+28, s, 20, a='start') + (L(520, y+58, 520, y+70, w=3, arr=True) if i < 2 else '')
b += L(440, 250, 780, 250, w=2, c='#b8c4d2')
for i, (h, s) in enumerate([('Agree', 'Yes, and another reason is ...'), ('Partly', 'That is true, but ...'), ('Disagree', 'I see it differently, because ...'), ('Include', 'What do you think, Tesfaye?')]): y = 276+i*42; b += T(446, y, h, 18, 700, a='start', f=VIO2) + T(532, y, s, 17.5, a='start')
save('en212-discussion', 12, 'A discussion with four roles', 'Left: a round table with the words Our question, 10 minutes, and four people: leader, who asks everybody; timekeeper; note taker; speaker, who tells the result. Right: opinion, I think that; reason, because; example, for example. Below: agree, Yes, and another reason is; partly, That is true, but; disagree, I see it differently, because; include, What do you think, Tesfaye?', b, 446)
