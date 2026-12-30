"""Original diagrams for SOC101. Loaded by figures.py."""
WARM, ROSE, LILA = '#fff6da', '#ffe3dc', '#ece6fb'
def _n(x, y, n, f=INK): return O(x, y, 18, f) + T(x, y, str(n), 20, 700, '#fff')
def _card(x, y, w, h, head, txt, f=SOFT, z=18, hz=21, hy=30): return B(x, y, w, h, f, 12, INK, 2) + T(x+w/2, y+hy, head, hz, 700) + (T(x+w/2, y+(h+hy+14)/2, txt, z) if txt else '')
def _man(x, y, f=SKY, s=SKIN, k=1): return B(x-20*k, y+18*k, 40*k, 52*k, f, 16*k) + O(x, y, 17*k, s)
def _path(d, f='none', c=INK, w=3, arr=False, dash=''): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' + (' marker-end="url(#a)"' if arr else '') + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def _hut(x, y, f=SUN, k=1): return B(x-26*k, y, 52*k, 36*k, f, 3, INK, 2) + _path(f'M{x-36*k} {y}L{x} {y-30*k}L{x+36*k} {y}Z', '#c98a5a', INK, 2) + B(x-8*k, y+12*k, 16*k, 24*k, NAVY, 2)

# 1 layers, river
b = ''
for i, (h, s, f) in enumerate([('Wider forces', 'laws, money, trade, peace, climate', LILA), ('Living and working', 'water, house, school, work, clinic', SOFT), ('Family and friends', 'help, advice, habits', MINT)]):
    x, y = 20+i*70, 14+i*84; b += B(x, y, 760-i*140, 364-i*100, f, 26, INK, 2) + T(400, y+28, h, 22, 700) + T(400, y+56, s, 19)
b += B(230, 268, 340, 62, WARM, 20, INK, 2) + _man(290, 283, HOT, SKIN, .55) + T(430, 299, 'The person', 22, 700)
save('so01-layers', 1, 'Layers around one person', 'One person stands in the middle. Around the person is a layer of family and friends: help, advice, habits. Around it is living and working: water, house, school, work, clinic. The outer layer is wider forces: laws, money, trade, peace, climate.', b, 392)
b = _path('M0 120Q200 60 400 130T800 120L800 230Q600 260 400 220T0 230Z', '#9fd0f5', SKY, 3)
b += B(20, 14, 170, 40, LILA, 20, INK, 2) + T(105, 34, 'Upstream', 21, 700) + B(315, 14, 170, 40, WARM, 20, INK, 2) + T(400, 34, 'Midstream', 21, 700) + B(610, 14, 170, 40, ROSE, 20, INK, 2) + T(695, 34, 'Downstream', 21, 700)
b += L(60, 90, 140, 90, w=8, c='#8a5a35') + L(140, 90, 156, 134, w=8, c='#8a5a35') + O(186, 158, 13, SKIN) + T(100, 72, 'broken bridge', 18, 700)
b += O(300, 170, 13, SKIN) + O(400, 188, 13, SKIN) + O(500, 176, 13, SKIN) + O(610, 182, 13, SKIN) + L(716, 110, 628, 172, w=4, c=HOT) + _man(730, 84, HOT) + ''.join(L(x-18, y+16, x+18, y+16, w=3, c=SKY) for x, y in [(300, 170), (400, 188), (500, 176), (610, 182)])
for x, s, f in [(20, 'Mend the bridge|conditions for all', LILA), (280, 'Teach people to swim|risks in daily life', WARM), (540, 'Pull people out|treat the ill', ROSE)]: b += B(x, 272, 240, 78, f, 12, INK, 2) + T(x+120, 311, s, 20)
b += L(200, 376, 600, 376, w=5, arr=True) + T(400, 402, 'the way of the water', 18)
save('so01-river', 1, 'The river: who mends the bridge?', 'A river flows from left to right. Upstream is a broken bridge, and people fall into the water. In the middle they swim or drift. Downstream a helper pulls them out. Upstream means to mend the bridge: conditions for all. Midstream means to teach people to swim: risks in daily life. Downstream means to pull people out: treat the ill.', b, 420)

# 2 tree, two ways
b = L(20, 236, 780, 236, w=4, c='#8a5a35') + _path('M372 236L380 150L420 150L428 236Z', '#8a5a35', INK, 2)
for x, y, r in [(400, 96, 86), (300, 118, 66), (500, 118, 66)]: b += O(x, y, r, '#a9dcc0')
b += T(400, 66, 'We see', 22, 700) + T(400, 116, 'clothes, food, greeting,|language, music, feasts', 20)
for d in ['M385 236Q360 300 220 320', 'M395 236Q390 320 300 420', 'M405 236Q410 320 500 420', 'M415 236Q440 300 580 320']: b += _path(d, c='#8a5a35', w=9)
for x, y, s in [(150, 326, 'What is good?|What is right?'), (280, 438, 'Who may touch me?|Who decides?'), (524, 438, 'What is clean?|What is shame?'), (650, 326, 'What comes|after death?')]: b += B(x-102, y-34, 204, 68, WARM, 14, INK, 2) + T(x, y, s, 20)
b += T(110, 268, 'We do not see', 22, 700)
save('so02-tree', 2, 'The tree of culture', 'A tree. Above the ground is what we see: clothes, food, greeting, language, music, feasts. Below the ground are the roots, which we do not see: what is good and right, who may touch me and who decides, what is clean and what is shame, what comes after death.', b, 490)
b = _card(20, 116, 210, 120, 'First idea', '“Many people here|fast this month.”', SOFT, 19) + L(234, 150, 300, 96, w=5, arr=True) + L(234, 204, 300, 260, w=5, arr=True)
b += _card(310, 26, 210, 120, 'Generalisation', '“And you?|Are you fasting?”', MINT, 19) + L(524, 86, 568, 86, w=5, arr=True) + _card(578, 26, 204, 120, 'You learn', '“No, I have diabetes.|My doctor said no.”', WARM, 18)
b += _card(310, 206, 210, 120, 'Stereotype', '“So this patient|is fasting.”', ROSE, 19) + L(524, 266, 568, 266, w=5, arr=True) + _card(578, 206, 204, 120, 'You miss it', 'no breakfast given,|low blood sugar', ROSE, 18)
b += T(400, 358, 'The question makes the difference.', 22, 700)
save('so02-start', 2, 'One idea, two ways', 'A first idea: many people here fast this month. Way one, generalisation: and you, are you fasting? You learn: no, I have diabetes, my doctor said no. Way two, stereotype: so this patient is fasting. You miss it: no breakfast given, low blood sugar. The question makes the difference.', b, 384)

# 3 circle, steps
b = _path('M400 74A150 150 0 1 1 399 74', c='#c9d3df', w=10) + _man(400, 196, HOT) + T(400, 288, 'the patient', 20, 700)
for x, y, h, s, f in [(400, 62, 'Notices', '“You are hot.”', WARM), (640, 156, 'Gives advice', 'aunt, neighbour', SOFT), (580, 348, 'Says yes', 'father, elder', LILA), (220, 348, 'Holds the money', 'brother abroad', MINT), (160, 156, 'Does the work', 'daughter, 13', ROSE)]: b += B(x-110, y-42, 220, 84, f, 18, INK, 2) + T(x, y-14, h, 21, 700) + T(x, y+16, s, 19)
b += T(400, 424, 'Who is silent in this circle?', 22, 700)
save('so03-circle', 3, 'Five roles around one decision', 'The patient stands in the middle of a circle. Around the patient are five roles: one notices, one gives advice, one says yes, one holds the money, one does the work. Below: who is silent in this circle?', b, 446)
b = ''
for i, (h, s, f) in enumerate([('Alone', '“I do this|with all.”', WARM), ('Ask', '“Whom do you|want here?”', SOFT), ('Invite', 'greet the|elder', MINT), ('Patient first', 'look at|the patient', LILA), ('Alone again', '“Is this what|you want?”', WARM)]):
    x = 8+i*159; b += _card(x, 44, 148, 150, h, s, f, 19, 21, 50) + _n(x+74, 44, i+1) + (L(x+149, 120, x+157, 120, w=4) if i < 4 else '')
b += _path('M82 200Q82 250 400 250Q718 250 718 204', c=HOT, w=4, arr=True, dash='8 8') + T(400, 276, 'The first and the last word belong to the patient.', 21, 700)
save('so03-steps', 3, 'Five steps to include the family', 'Five steps. 1 alone: I do this with all. 2 ask: whom do you want here? 3 invite: greet the elder. 4 patient first: look at the patient. 5 alone again: is this what you want? The first and the last word belong to the patient.', b, 300)

# 4 year, reach
b = ''
for i, (h, s, u, f) in enumerate([('Rain', 'grass near the hills|milk, weddings', 'malaria: nets|weigh the children', MINT), ('After the rain', 'move to the river|market is open', 'big vaccine days|at the market', SOFT), ('Dry', 'long ways to water|animals are thin', 'outreach at the well|food for children', WARM), ('Very dry', 'families split up|crowds at the well', 'watch for cough|and diarrhoea', ROSE)]):
    x = 8+i*198; b += B(x, 14, 188, 336, f, 14, INK, 2) + T(x+94, 42, h, 22, 700) + T(x+94, 86, s, 18) + L(x+20, 120, x+168, 120, w=1)
    b += {0: ''.join(L(x+40+j*36, 140, x+30+j*36, 172, w=4, c=SKY) for j in range(4)), 1: _path(f'M{x+16} 158Q{x+54} 136 {x+94} 158T{x+172} 158', c=SKY, w=8), 2: O(x+94, 158, 22, SUN, INK, 2), 3: O(x+94, 158, 25, HOT, INK, 2)}[i]
    b += _path(f'M{x+54} 268Q{x+70} 214 {x+94} 212Q{x+118} 214 {x+134} 268Z', '#fff', INK, 3) + _path(f'M{x+84} 268Q{x+94} 236 {x+104} 268Z', NAVY, INK, 2) + T(x+94, 300, u, 18, 700)
b += T(400, 376, 'Plan the service around the year of the people.', 21, 700)
save('so04-year', 4, 'One year of a herding family', 'Four parts of the year. Rain: grass near the hills, milk, weddings; the service brings nets against malaria and weighs the children. After the rain: move to the river, market is open; big vaccine days at the market. Dry: long ways to water, animals are thin; outreach at the well and food for children. Very dry: families split up, crowds at the well; watch for cough and diarrhoea.', b, 398)
b = B(20, 150, 150, 110, '#fff', 8, INK, 3) + P('M85 170h20v22h22v20h-22v22h-20v-22h-22v-20h22Z', HOT) + T(95, 284, 'Fixed clinic', 20, 700)
for x, y, s in [(330, 80, 'Outreach|fixed days'), (560, 60, 'Mobile team|for weeks'), (330, 330, 'Community|health worker'), (590, 330, 'Telephone|advice')]: b += B(x-90, y-34, 180, 68, [WARM, MINT, LILA, ROSE][[330, 560, 331, 590].index(x if y < 200 or x != 330 else 331)], 14, INK, 2) + T(x, y, s, 20, 700)
b += L(174, 180, 236, 108, w=5, arr=True) + L(424, 78, 464, 72, w=5, arr=True, dash='8 8') + L(174, 236, 236, 306, w=5, arr=True) + L(424, 330, 494, 330, w=5, arr=True, dash='3 9')
for x, y in [(470, 190), (560, 210), (650, 180), (730, 220)]: b += _hut(x, y, SUN, .8)
b += L(330, 118, 440, 180, w=3) + L(580, 98, 600, 158, w=3) + L(330, 292, 440, 224, w=3) + L(610, 292, 640, 226, w=3) + T(500, 262, 'homes, wells, market', 19)
save('so04-reach', 4, 'Five ways to reach people', 'A fixed clinic on the left and homes, wells and a market on the right. Between them are four more ways: outreach on fixed days, a mobile team for weeks, a community health worker, and advice by telephone.', b, 384)

# 5 cost, wells, move
b = T(400, 26, '“The clinic is free.” One visit of Mr Osei', 22, 700); x = 20
for h, v, f in [('Bus', 40, SOFT), ('Card', 10, SUN), ('X-ray', 80, MINT), ('Tablets', 70, LILA), ('Lost pay', 100, ROSE)]:
    w = v*2.533; b += B(x, 60, w, 96, f, 4, INK, 2) + (T(x+w/2, 108, f'{h}|{v}', 20, 700) if v > 10 else L(x+w/2, 158, x+w/2, 186, w=2)+T(x+w/2, 200, f'{h} {v}', 20, 700)); x += w
b += L(20, 226, 520, 226, w=3) + L(20, 218, 20, 234, w=3) + L(520, 218, 520, 234, w=3) + T(270, 252, 'direct: 200 coins', 20) + L(530, 226, 780, 226, w=3, c=HOT) + L(530, 218, 530, 234, w=3, c=HOT) + L(780, 218, 780, 234, w=3, c=HOT) + T(655, 252, 'indirect: 100 coins', 20)
b += B(200, 278, 400, 58, WARM, 28, INK, 2) + T(400, 307, 'Together 300 coins = 3 days of work', 21, 700)
save('so05-cost', 5, 'What a free visit costs', 'A bar shows the cost of one visit of Mr Osei. Bus 40, card 10, X-ray 80, tablets 70: direct cost 200 coins. Lost pay 100: indirect cost. Together 300 coins, or three days of work.', b, 352)
b = ''
for k, (h, s, rope, f) in enumerate([('Equal', 'Everybody gets the same rope', (126, 126, 126), ROSE), ('Equitable', 'Everybody gets the rope that reaches', (70, 120, 176), MINT)]):
    ox = 10+k*396; b += B(ox, 10, 384, 356, f, 14, INK, 2) + T(ox+192, 40, h, 24, 700) + T(ox+192, 70, s, 19)
    for i, (dep, r) in enumerate(zip((70, 120, 176), rope)):
        x = ox+74+i*118; b += _man(x-30, 100, [SKY, HOT, NAVY][i], SKIN, .6) + B(x-6, 142, 40, dep+22, '#e9dcc8', 3, INK, 2) + B(x-4, 142+dep, 36, 20, SKY, 2) + L(x-18, 116, x+14, 124, x+14, 142+min(r, dep+6), w=3, c='#8a5a35') + B(x+5, 138+min(r, dep+6), 18, 14, INK, 2)
save('so05-equity', 5, 'Three wells', 'Two pictures with three wells: one shallow, one deeper, one very deep. Equal: everybody gets the same rope, and the third person does not reach the water. Equitable: everybody gets the rope that reaches, and all three have water.', b, 380)
b = L(20, 250, 780, 250, w=10, c='#b9a88f')
for i, (h, s, f) in enumerate([('Before', 'fear, hunger|no vaccines', WARM), ('On the way', 'thirst, injury|violence, birth', ROSE), ('Camp, host', 'crowds, measles|no tablets', SOFT), ('Later', 'no papers|and no work', LILA), ('Return', 'no clinic yet|mines, land', MINT)]):
    x = 8+i*159; b += _card(x, 40, 148, 150, h, s, f, 18, 21, 36) + L(x+74, 194, x+74, 232, w=3) + O(x+74, 250, 12, HOT, INK, 3)
b += T(400, 292, 'At every point: “Which tablets did you take each day at home?”', 21, 700)
save('so05-move', 5, 'Health on the way', 'A road with five points. Before: fear, hunger, no vaccines. On the way: thirst, injury, violence, birth. Camp or host family: crowds, measles, no tablets. Later: no papers and no work. Return: no clinic yet, mines, land. At every point ask: which tablets did you take each day at home?', b, 316)

# 6 role, stigma
b = B(14, 14, 376, 220, MINT, 14, INK, 2) + T(202, 44, 'Two rights', 23, 700) + T(202, 100, '1  Rest from normal duties|for a time', 20) + T(202, 172, '2  No blame:|“It is not your fault.”', 20)
b += B(410, 14, 376, 220, WARM, 14, INK, 2) + T(598, 44, 'Two duties', 23, 700) + T(598, 100, '3  Want to get well', 20) + T(598, 172, '4  Look for help|and work together with it', 20)
b += B(14, 256, 772, 60, ROSE, 14, INK, 2) + T(400, 286, 'And if the illness never ends? And if there is no money to rest?', 21, 700)
save('so06-role', 6, 'The sick role', 'The sick role has two rights and two duties. Rights: 1 rest from normal duties for a time, 2 no blame, it is not your fault. Duties: 3 want to get well, 4 look for help and work together with it. Below are two questions: and if the illness never ends? And if there is no money to rest?', b, 332)
b = ''
for i, (h, s, f) in enumerate([('Label', '“She has fits.”', SOFT), ('Bad picture', '“They are|dangerous.”', WARM), ('Us and them', '“Not one|of us.”', LILA), ('Loss', 'no school,|no marriage', ROSE)]):
    x, y = 10+i*198, 30+i*42; b += _card(x, y, 186, 122, h, s, f, 20, 22, 34) + _n(x+22, y, i+1) + (L(x+188, y+80, x+196, y+88, w=5) if i < 3 else '')
b += B(20, 236, 330, 86, SUN, 14, INK, 3) + T(185, 279, 'Power makes it real:|who has the desk and the key?', 20, 700)
save('so06-stigma', 6, 'How stigma is made', 'Four steps go down. 1 label: she has fits. 2 bad picture: they are dangerous. 3 us and them: not one of us. 4 loss: no school, no marriage. Power makes it real: who has the desk and the key?', b, 338)

# 7 sort, bridge, norm
b = B(230, 12, 340, 62, SUN, 14, INK, 3) + T(400, 43, 'What have you used so far?', 22, 700)
for i, (h, s, u, f) in enumerate([('Helpful', 'warm drink, song,|massage, prayer', 'support', MINT), ('Harmless', 'amulet, blessing', 'leave, keep clean', SOFT), ('Harmful', 'burns, tight splint,|dung on the cord', 'explain, protect', ROSE), ('Not known', 'a root, a powder', 'ask, look, tell', LILA)]):
    x = 8+i*198; b += L(400+(i-1.5)*60, 78, x+94, 118, w=4, arr=True) + B(x, 126, 188, 200, f, 14, INK, 2) + T(x+94, 154, h, 22, 700) + T(x+94, 210, s, 18) + L(x+20, 256, x+168, 256, w=1) + T(x+94, 290, u, 18, 700)
save('so07-sort', 7, 'Four groups of treatment', 'The question: what have you used so far? Four groups. Helpful, for example warm drink, massage, song, prayer: support. Harmless, for example amulet or blessing: leave it and keep it clean. Harmful, for example burns, dung on the cord, tight splint: explain, protect. Not known, for example a root or a powder: ask, look, tell.', b, 340)
b = _path('M0 300L0 170L170 170L200 300Z', '#cfe3b4', INK, 2) + _path('M800 300L800 170L630 170L600 300Z', '#cfe3b4', INK, 2) + _path('M190 290Q400 250 610 290L610 330L190 330Z', '#9fd0f5', SKY, 2) + _path('M160 170Q400 60 640 170', c='#8a5a35', w=14) + ''.join(L(220+i*60, 146-28*(1-abs(i-3)/3)-4, 220+i*60, 104-28*(1-abs(i-3)/3), w=4, c='#8a5a35') for i in range(7))
b += _hut(80, 128) + T(80, 200, 'The healer', 21, 700) + T(82, 242, 'near, trusted,|has time', 19) + B(690, 104, 80, 62, '#fff', 4, INK, 3) + P('M724 114h12v14h14v12h-14v14h-12v-14h-14v-12h14Z', HOT) + T(722, 200, 'The clinic', 21, 700) + T(722, 242, 'tests, medicine,|operation', 19)
b += L(300, 62, 500, 62, w=5, arr=True) + T(400, 36, 'danger signs: “Go now”, with a card', 20, 700) + L(500, 190, 300, 190, w=5, arr=True) + T(400, 222, '“Thank you. The boy is well.”', 20, 700)
save('so07-bridge', 7, 'A bridge with traffic in both directions', 'A bridge between the healer, who is near, trusted and has time, and the clinic with tests, medicine and operation. From healer to clinic: danger signs, go now, with a card. From clinic to healer: thank you, the boy is well.', b, 336)
b = ''
for k, (h, f, s) in enumerate([('One family alone', ROSE, 'loses friends and marriage|and goes back'), ('Many families together', MINT, 'public promise:|“None of us will do it.”')]):
    ox = 10+k*396; b += B(ox, 10, 384, 320, f, 14, INK, 2) + T(ox+192, 40, h, 23, 700)
    for r in range(2):
        for c in range(5): b += _hut(ox+52+c*70, 108+r*84, SUN if (k == 0 and (r, c) == (1, 2)) or k == 1 else '#b7c0cc', .75)
    b += T(ox+192, 288, s, 20, 700)
b += T(400, 354, 'yellow = has stopped      grey = goes on', 19)
save('so07-norm', 7, 'Why families must stop together', 'Two pictures with ten houses. One family alone has stopped: it loses friends and marriage and goes back. Many families together have stopped, with a public promise: none of us will do it.', b, 376)

# 8 ladder, speak
b = L(120, 14, 60, 420, w=9, c='#8a5a35') + L(400, 14, 460, 420, w=9, c='#8a5a35')
for i, (s, f) in enumerate([('management, senior doctor', LILA), ('junior doctor, head nurse', LILA), ('nurse, midwife, laboratory', SOFT), ('student, cleaner, guard', WARM), ('patient and family', ROSE)]): b += B(92-i*9, 34+i*74, 336+i*18, 54, f, 8, INK, 2) + T(260, 61+i*74, s, 20, 700)
b += L(500, 60, 500, 360, w=6, arr=True) + T(516, 60, 'orders go down easily', 20, 700, a='start') + L(560, 360, 560, 128, w=6, c=HOT, dash='10 12', arr=True) + T(576, 208, 'What do people below|see that the top|does not see?', 20, a='start') + T(576, 330, 'news goes up slowly', 20, 700, a='start')
save('so08-ladder', 8, 'The ladder', 'A ladder with five steps. From top to bottom: management and senior doctor; junior doctor and head nurse; nurse, midwife and laboratory; student, cleaner and guard; patient and family. Orders go down easily. News goes up slowly. What do people below see that the top does not see?', b, 434)
b = ''
for i, (h, s, f) in enumerate([('Stop', '“Excuse me.|Before you go:”', SUN), ('Fact', '“His throat was|tight last night.”', SOFT), ('Worry', '“I am worried|about an allergy.”', ROSE), ('Wish', '“Could you look|at it first?”', MINT)]):
    x = 8+i*198; b += _card(x, 40, 188, 150, h, s, f, 19, 24, 52) + _n(x+94, 40, i+1) + (L(x+189, 120, x+197, 120, w=5) if i < 3 else '')
b += L(400, 196, 400, 224, w=5, arr=True) + B(90, 232, 620, 62, WARM, 14, INK, 2) + T(400, 263, 'No answer? Say it once more. Then go to another person.', 20, 700)
save('so08-speak', 8, 'Speak up in four parts', 'Four parts. 1 stop: excuse me, before you go. 2 fact: his throat was tight last night. 3 worry: I am worried about an allergy. 4 wish: could you look at it first? No answer: say it once more, then go to another person.', b, 310)

# 9 cycle, map
b = ''
pts = [(400, 56, 'Question', 'small, open, safe', WARM), (660, 140, 'Permission', 'above and inside', LILA), (660, 300, 'Look and listen', 'notes on the same day', SOFT), (400, 386, 'Sort', 'papers, heaps, themes', MINT), (140, 300, 'Give back', '“Is this right?”', ROSE), (140, 140, 'Do better', 'what would|you change?', SOFT)]
for i, (x, y, h, s, f) in enumerate(pts): b += B(x-120, y-44, 240, 88, f, 16, INK, 2) + T(x, y-(16 if '|' not in s else 24), h, 21, 700) + T(x, y+(14 if '|' not in s else 14), s, 19) + _n(x-120, y-44+8, i+1)
for a, c in [((524, 66), (586, 90)), ((660, 188), (660, 246)), ((586, 348), (528, 376)), ((276, 376), (214, 350)), ((140, 252), (140, 194)), ((214, 92), (272, 68))]: b += L(*a, *c, w=5, arr=True)
b += T(400, 222, 'Respect|in every step', 23, 700)
save('so09-cycle', 9, 'The way of a community study', 'A circle with six steps. 1 question: small, open, safe. 2 permission: above and inside. 3 look and listen: notes on the same day. 4 sort: papers, heaps, themes. 5 give back: is this right? 6 do better: what would you change? In the middle: respect in every step.', b, 444)
b = B(10, 10, 780, 384, '#eef6e6', 14, INK, 2) + _path('M26 316Q200 250 400 306T774 280', c='#9fd0f5', w=26) + T(140, 330, 'river', 19) + _path('M60 60L400 170L740 100', c='#b9a88f', w=12) + _path('M400 170L400 296', c='#b9a88f', w=12)
for x, y in [(120, 130), (190, 160), (110, 200), (200, 220), (290, 90)]: b += _hut(x, y, SUN, .62)
b += B(610, 128, 66, 48, '#fff', 4, INK, 3) + P('M637 136h12v10h10v12h-10v10h-12v-10h-10v-12h10Z', HOT) + T(643, 198, 'clinic, 8 to 2', 19) + B(462, 178, 84, 44, LILA, 4, INK, 2) + T(504, 200, 'school', 19) + O(352, 226, 20, SKY, INK, 3) + T(262, 264, 'water, locked 9 to 4', 19, a='middle')
b += ''.join(_path(f'M{x} {y-15}L{x+4.4} {y-4.6}L{x+15} {y-4.6}L{x+6.6} {y+2.4}L{x+9.7} {y+13}L{x} {y+6.4}L{x-9.7} {y+13}L{x-6.6} {y+2.4}L{x-15} {y-4.6}L{x-4.4} {y-4.6}Z', '#2fa36b', INK, 1.5) for x, y in [(250, 196), (670, 240), (520, 44)])
b += T(272, 196, 'midwife', 19, a='start') + T(690, 240, 'youth club', 19, a='start') + T(542, 44, 'shop with telephone', 19, a='start') + _path('M596 330L664 330', c=HOT, w=6, dash='4 9') + T(630, 356, 'dark way', 19)
b += T(400, 420, 'green star = strength', 20, 700)
save('so09-map', 9, 'A map of the harbour quarter', 'A map with a road, a river, houses, a school, a clinic that is open from 8 to 2, and a water point that is locked from 9 to 4. Green stars mark strengths: a midwife, a youth club, a shop with a telephone. A broken line marks a dark way.', b, 440)
