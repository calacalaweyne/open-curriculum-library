"""Original diagrams for ENT401 Entrepreneurship and Innovation in Health. Loaded by figures.py. All in one function, so that helper names stay inside."""
def _bz():
    G, R, Y, U, V, OF = '#dff3e6', '#fde3de', '#fff4cc', '#e3effc', '#ece6fb', '#ffe9d6'
    GT, RT, YT, BT, VT, GR, OR = '#1d6b3f', '#a3261a', '#7a5b00', '#1b5fae', '#6b3fa0', '#8fa3b8', '#c2410c'
    def P(d, f='none', st=None, w=2): return f'<path d="{d}" fill="{f}"' + (f' stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if st else '') + '/>'
    def ti(s): return T(400, 26, s, 21, 700)
    def bx(x, y, w, h, s, f=U, z=16, k=600, c=INK): return B(x, y, w, h, f, 12) + T(x+w/2, y+h/2, s, z, k, c)
    def cd(x, y, w, h, head, s, hf=NAVY, f='#f7fbff', z=15.5, hz=16.5): return B(x, y, w, h, f, 12) + B(x, y, w, 40, hf, 12) + B(x, y+26, w, 14, hf, 0) + T(x+w/2, y+20, head, hz, 700, '#fff') + T(x+w/2, y+40+(h-40)/2, s, z, 500)
    def ar(*p, c=INK, w=4): return L(*p, c=c, w=w, arr=True)
    def pn(x, y, f, s=1.0): return O(x, y, 15*s, f) + P(f'M{x-24*s:.1f} {y+52*s:.1f} Q{x-24*s:.1f} {y+19*s:.1f} {x} {y+19*s:.1f} Q{x+24*s:.1f} {y+19*s:.1f} {x+24*s:.1f} {y+52*s:.1f}Z', f)
    def tick(x, y, c='#fff', w=4): return P(f'M{x-8} {y} L{x-2} {y+7} L{x+9} {y-8}', 'none', c, w)
    def cross(x, y, c='#fff', w=4): return L(x-7, y-7, x+7, y+7, c=c, w=w) + L(x+7, y-7, x-7, y+7, c=c, w=w)
    def num(x, y, n, c=NAVY, r=16): return O(x, y, r, c) + T(x, y, str(n), 16, 700, '#fff')
    def house(x, y, f, s=1.0): return P(f'M{x-34*s} {y} L{x} {y-30*s} L{x+34*s} {y}Z', f) + B(x-25*s, y, 50*s, 36*s, f, 0) + B(x-7*s, y+12*s, 14*s, 24*s, '#fff', 0)
    def row(items, y, h, w=None, x0=14, gap=14, arrows=False, z=15.5, hz=16.5):
        n = len(items); w = w or (800-2*x0-(n-1)*gap)/n; o = ''
        for i, (hd, s, c, f) in enumerate(items): x = x0+i*(w+gap); o += cd(x, y, w, h, hd, s, c, f, z, hz) + (ar(x+w+1, y+h/2, x+w+gap-1, y+h/2, w=3) if arrows and i < n-1 else '')
        return o

    b = ti('Two ways to build something new')
    b += B(20, 54, 370, 214, G, 14) + B(410, 54, 370, 214, U, 14) + pn(88, 98, GT, 1.1) + house(88, 208, GT, 1.0) + T(250, 84, 'Entrepreneur', 20, 700, GT) + T(250, 160, 'starts something|of his or her own|and carries the risk', 17, 500) + T(250, 236, 'a home care service', 16, 700)
    b += B(434, 84, 92, 150, '#fff', 6, BT, 3) + ''.join(B(446+c*26, 96+r*30, 16, 16, '#cfe0f5', 2) for r in range(2) for c in range(3)) + pn(480, 172, BT, .95) + T(660, 84, 'Intrapreneur', 20, 700, BT) + T(660, 160, 'builds something new|inside the hospital|as an employee', 17, 500) + T(660, 236, 'a discharge corner', 16, 700)
    b += bx(20, 284, 760, 44, 'Both: see a need, test small, count, tell the truth', NAVY, 17.5, 700, '#fff')
    save('bz01-paths', 1, 'Entrepreneur and intrapreneur', 'Two people. The entrepreneur stands beside an own house: starts something of his or her own and carries the risk, for example a home care service. The intrapreneur stands inside a hospital: builds something new as an employee, for example a discharge corner. Both see a need, test small, count and tell the truth.', b, 344)

    b = ti('Where does the money come from, and where does it go?')
    for i, (h, a, z, d, c, f) in enumerate([('Commercial', 'Customers', 'Owners', 'the poor are|left out', RT, R), ('Social enterprise', 'Customers,|contracts', 'Back into|the service', 'the aim is|forgotten', GT, G), ('Charity', 'Gifts, grants', 'The service', 'the giver stops', VT, V), ('Inside a hospital', 'Hospital|budget', 'Patients and|hospital', 'one person|leaves', BT, U)]):
        x = 14+i*196; b += B(x, 54, 184, 272, f, 12) + B(x, 54, 184, 40, c, 12) + B(x, 80, 184, 14, c, 0) + T(x+92, 74, h, 17, 700, '#fff') + bx(x+14, 106, 156, 50, a, '#fff', 15.5) + ar(x+92, 158, x+92, 182, c=c) + bx(x+14, 188, 156, 50, z, '#fff', 15.5) + T(x+92, 258, 'Danger:', 15, 700, RT) + T(x+92, 294, d, 15, 500)
    save('bz01-models', 1, 'Four models and the way of the money', 'Four columns. Commercial: money from customers goes to the owners; danger: the poor are left out. Social enterprise: money from customers and contracts goes back into the service; danger: the aim is forgotten. Charity: gifts and grants go to the service; danger: the giver stops. Inside a hospital: the budget of the hospital brings a gain for patients and the hospital; danger: one person leaves.', b, 340)

    b = ti('Two people do not know the same')
    b += pn(110, 120, BT, 1.6) + T(110, 226, 'Nurse', 18, 700, BT) + pn(690, 120, OR, 1.6) + T(690, 226, 'Patient', 18, 700, OR)
    b += B(190, 66, 210, 62, U, 10) + T(295, 97, 'knows if it is needed,|and what it costs', 15.5, 600) + B(190, 142, 210, 62, U, 10) + T(295, 173, 'knows the|other choices', 15.5, 600) + B(500, 66, 110, 62, OF, 10) + T(555, 97, 'has pain', 15.5, 600) + B(500, 142, 110, 62, OF, 10) + T(555, 173, 'must trust', 15.5, 600)
    b += ar(456, 136, 412, 136, c=HOT, w=5) + ar(452, 136, 490, 136, c=HOT, w=5) + T(451, 108, 'the gap', 18, 700, OR)
    b += bx(20, 246, 760, 48, 'The gap gives power. A code, a licence and honesty close it', NAVY, 17.5, 700, '#fff')
    save('bz01-gap', 1, 'The gap in knowledge', 'On the left a nurse, who knows if something is needed, what it costs and which other choices exist. On the right a patient, who has pain and must trust. Between them is a gap. The gap gives power. A code, a licence and honesty close it.', b, 310)

    b = ti('Four questions about fair profit')
    for i, (h, s, c, f) in enumerate([('Need', 'Would I give it|to my own mother?', GT, G), ('Truth', 'Price, benefit, risk,|cheaper choice?', BT, U), ('Freedom', 'Can the person|say no?', VT, V), ('The poorest', 'What if somebody|cannot pay?', OR, OF)]):
        x = 14+i*196; b += B(x, 54, 184, 170, f, 12) + num(x+92, 82, i+1, c, 18) + T(x+92, 120, h, 19, 700, c) + T(x+92, 172, s, 15.5, 500)
    b += bx(14, 240, 380, 48, 'Four times yes: a fair offer', G, 17.5, 700, GT) + bx(406, 240, 380, 48, 'One no: change the service', R, 17.5, 700, RT)
    save('bz01-fair', 1, 'Four questions about fair profit', 'Four cards. Need: would I give it to my own mother? Truth: does the person know price, benefit, risk and the cheaper choice? Freedom: can the person say no? The poorest: what if somebody cannot pay? Four times yes is a fair offer. One no means: change the service.', b, 304)

    b = ti('Open twice, close twice')
    b += P('M40 170 L210 66 L380 170 L210 274Z', U, BT, 3) + P('M420 170 L590 66 L760 170 L590 274Z', G, GT, 3) + ar(382, 170, 416, 170)
    b += T(128, 170, 'Look, listen', 16.5, 700, BT) + T(292, 170, 'Choose the|real problem', 16.5, 700, BT) + T(508, 170, 'Many ideas', 16.5, 700, GT) + T(672, 170, 'Choose|and test', 16.5, 700, GT)
    b += L(210, 80, 210, 260, c=BT, w=2, dash='6 6') + L(590, 80, 590, 260, c=GT, w=2, dash='6 6') + T(210, 300, '1. The right problem', 18, 700, BT) + T(590, 300, '2. The right answer', 18, 700, GT)
    save('bz02-diamond', 2, 'The double diamond', 'Two diamonds one after the other. In the first, look and listen widely, then choose the real problem. In the second, produce many ideas, then choose and test. The first finds the right problem, the second the right answer.', b, 322)

    b = ti('Ask about yesterday, not about tomorrow')
    b += L(40, 176, 760, 176, w=5, c=GR) + O(400, 176, 14, NAVY) + T(400, 208, 'today', 17, 700) + bx(30, 60, 330, 84, '"Tell me about the last time|your dressing was changed."', G, 16.5, 600) + bx(440, 60, 330, 84, '"Would you use|a home service?"', R, 16.5, 600)
    b += T(195, 208, 'what really happened', 17, 700, GT) + T(605, 208, 'a polite yes', 17, 700, RT) + O(60, 60, 16, GT) + tick(60, 60) + O(470, 60, 16, RT) + cross(470, 60)
    b += bx(30, 232, 740, 46, 'Ask, count to five, write the exact words', NAVY, 17.5, 700, '#fff')
    save('bz02-interview', 2, 'Good and weak interview questions', 'A line of time with today in the middle. On the side of the past stands a good question: Tell me about the last time your dressing was changed; it shows what really happened. On the side of the future stands a weak question: Would you use a home service; it brings a polite yes. Ask, count to five, and write the exact words.', b, 294)

    b = ti('Which assumption do we test first?')
    X0, Y0 = 130, 300
    b += B(X0, 60, 310, 120, U, 0) + B(X0+310, 60, 310, 120, R, 0) + B(X0, 180, 310, 120, '#f1f5fa', 0) + B(X0+310, 180, 310, 120, '#f1f5fa', 0)
    b += ar(X0, Y0, 768, Y0) + ar(X0, Y0, X0, 48) + T(440, 326, 'how little we know', 16.5, 700) + T(68, 120, 'very bad|if wrong', 15.5, 700) + T(68, 240, 'not bad|if wrong', 15.5, 700)
    b += T(X0+155, 82, 'Watch', 16.5, 700, BT) + T(X0+465, 82, 'TEST FIRST', 18, 700, RT)
    for x, y, s, f in [(150, 100, 'Bus costs more|than the dressing', '#fff'), (450, 100, 'Families open|the door', '#fff'), (600, 100, 'They pay for|a second visit', '#fff'), (520, 212, 'They like the|blue uniform', '#fff'), (200, 212, 'Cards are printed|on both sides', '#fff')]: b += bx(x, y, 140 if x != 150 else 160, 62, s, f, 14.5, 600)
    save('bz02-assume', 2, 'A map of assumptions', 'A map with two directions: how bad it is if we are wrong, and how little we know. Very bad and little known, so test first: families open the door, and they pay for a second visit. Very bad but known, so watch: the bus costs more than the dressing. Not bad: they like the blue uniform; cards are printed on both sides.', b, 344)

    b = ti('Low-cost: only what the patient needs')
    for i, (h, s, c, f) in enumerate([('Take away', '6 pieces in the|pack, not 14', BT, U), ('Use what|is there', 'a telephone|as a reminder', GT, G), ('Share|the task', 'the family learns|a simple dressing', VT, V), ('Go to|the people', 'a table at|the market', OR, OF), ('Make it|here', 'oxygen through|a bottle of water', YT, Y)]):
        x = 14+i*157; b += B(x, 54, 144, 160, f, 12) + num(x+72, 78, i+1, c) + T(x+72, 122, h, 17, 700, c) + T(x+72, 180, s, 14.5, 500)
    b += bx(14, 230, 772, 50, 'Red line: nothing home-made goes into the body without approval and a specialist', R, 16.5, 700, RT)
    save('bz02-low', 2, 'Five ways to a low-cost innovation', 'Five cards: take away, for example 6 pieces in the pack and not 14; use what is there, a telephone as a reminder; share the task, the family learns a simple dressing; go to the people, a table at the market; make it here, oxygen through a bottle of water. A red line: nothing home-made goes into the body without approval and a specialist.', b, 296)

    b = ti('Five people around one visit')
    b += O(400, 190, 62, OF, OR, 3) + pn(400, 158, OR, 1.05) + T(400, 232, 'User', 16.5, 700, OR)
    for x, y, h, s, c, f, p in [(20, 54, 'Carer', 'the daughter: less work,|a clear answer', GT, G, (274, 118, 344, 160)), (526, 54, 'Payer', 'the son abroad: price,|a receipt', BT, U, (526, 118, 456, 160)), (20, 222, 'Decider', 'the uncle: honour,|safety, time of day', VT, V, (274, 268, 344, 222)), (526, 222, 'Referrer', 'the ward: is my|patient safe?', YT, Y, (526, 268, 456, 222))]:
        b += cd(x, y, 254, 102, h, s, c, f) + L(*p, c=c, w=4)
    b += T(400, 350, 'Ask the user: "What may I tell the others?"', 18, 700)
    save('bz03-roles', 3, 'User, carer, payer, decider, referrer', 'The user is in the middle. Around him are four others: the carer, a daughter who wants less work and a clear answer; the payer, a son abroad who wants the price and a receipt; the decider, an uncle who thinks of honour, safety and the time of day; and the referrer, the ward that asks if the patient is safe. Ask the user: what may I tell the others?', b, 370)

    b = ti('What does one dressing really cost Mr Karim?')
    b += T(150, 96, 'Health centre', 17, 700, INK, 'middle') + T(150, 186, 'Home visit', 17, 700)
    x = 240
    for v, s, c in [(3, '3|fee', BT), (8, '8|bus for two', OR), (6, '6|lost pay', RT)]: w = v*26; b += B(x, 66, w-3, 60, c, 4) + T(x+w/2, 96, s, 15.5, 700, '#fff'); x += w
    b += T(x+12, 96, '= 17', 22, 700, RT, 'start') + B(240, 156, 15*26-3, 60, GT, 4) + T(240+195, 186, '15  all included', 16.5, 700, '#fff') + T(240+15*26+12, 186, '= 15', 22, 700, GT, 'start')
    b += bx(20, 240, 760, 48, 'The price on the wall is the smallest part', NAVY, 17.5, 700, '#fff')
    save('bz03-cost', 3, 'The real cost of one dressing', 'Two bars. At the health centre the fee is 3, the bus for two people 8 and the lost pay of the daughter 6, together 17 units. A home visit costs 15 units with everything included. The price on the wall is the smallest part.', b, 304)

    b = ti('From the town to a number')
    for i, (w, s, src, f, c) in enumerate([(560, '160 new patients with wounds in a month', 'registers', NAVY, '#fff'), (450, '40 of them miss dressings', 'weak: check again', BT, '#fff'), (380, 'each needs 4 visits: 160 visits', 'ward sister', '#8fc0f3', INK), (320, 'we reach 3 of 4: 120 visits', 'a guess: test it', '#cfe4fb', INK)]):
        y = 54+i*62; b += P(f'M{300-w/2} {y} H{300+w/2} L{300+w/2-28} {y+52} H{300-w/2+28}Z', f) + T(300, y+26, s, 16.5, 700, c) + T(790, y+26, src, 15.5, 700, RT if i in (1, 3) else GT, 'end')
    b += bx(20, 312, 760, 46, 'Bad case: we reach only 1 of 4, so 40 visits', R, 17.5, 700, RT)
    save('bz03-funnel', 3, 'Estimating the need step by step', 'A funnel with four steps and the source of each: 160 new patients with wounds in a month, from the registers; 40 of them miss dressings, a weak number to check again; each needs four visits, together 160, from the ward sister; we reach three of four, 120 visits, a guess to test. In the bad case we reach only one of four, 40 visits.', b, 374)

    b = ti('Four pay, a fifth comes free')
    for i in range(5):
        x = 100+i*150; free = i == 4; b += pn(x, 84, OR if free else BT, 1.3) + (bx(x-50, 166, 100, 40, '15' if not free else '0', OF if free else U, 18, 700))
    b += T(400, 236, 'the same nurse, the same care, the same waiting time', 17.5, 700)
    b += bx(20, 258, 244, 60, 'One quiet question|for everybody', G, 16, 700, GT) + bx(278, 258, 244, 60, 'Somebody outside|helps to choose', G, 16, 700, GT) + bx(536, 258, 244, 60, 'The price is said|before the visit', G, 16, 700, GT)
    save('bz03-fair', 3, 'Free places without shame', 'Five patients. Four pay 15 units, and the fifth pays nothing. All have the same nurse, the same care and the same waiting time. There is one quiet question for everybody, somebody outside helps to choose, and the price is said before the visit.', b, 334)

    b = ti('A service on one page')
    def cell(x, y, w, h, n, hd, s, c, f): return B(x, y, w, h, f, 6, c, 2) + num(x+19, y+20, n, c, 13).replace('font-size="16"', 'font-size="14"') + T(x+38, y+20, hd, 16, 700, c, 'start') + T(x+w/2, y+34+(h-34)/2, s, 14.5, 500)
    b += cell(14, 52, 150, 208, 8, 'Partners', 'hospital,|health centre,|pharmacy,|driver', VT, V) + cell(170, 52, 150, 101, 6, 'Activities', 'plan, sterilise,|dress, teach', BT, U) + cell(170, 159, 150, 101, 7, 'Resources', 'nurses, bags,|steriliser', BT, U)
    b += cell(326, 52, 150, 208, 2, 'Value', 'a clean dressing|at home,|no lost day', OR, OF) + cell(482, 52, 150, 101, 4, 'Relations', 'same nurse,|call next day', GT, G) + cell(482, 159, 150, 101, 3, 'Channels', 'ward sister,|telephone', GT, G) + cell(638, 52, 148, 208, 1, 'People', 'after an|operation;|diabetes with|a wound', GT, G)
    b += cell(14, 266, 383, 74, 9, 'Costs', 'material, transport, pay, rent', YT, Y) + cell(403, 266, 383, 74, 5, 'Income', '15 units for each visit', YT, Y) + cell(14, 346, 772, 66, 10, 'Safety and limits', 'no operation, no new medicine; fever or dead tissue: hospital today', RT, R)
    save('bz04-canvas', 4, 'The business model on one page', 'A page with ten boxes, filled in for the invented service Clean Step. 1 People, 2 Value, 3 Channels, 4 Relationship, 5 Income, 6 Activities, 7 Resources, 8 Partners, 9 Costs, and as an extra box for health, 10 Safety and limits: no operation, no new medicine; fever or dead tissue means hospital today. Based on the Business Model Canvas of Osterwalder and Pigneur.', b, 426)

    b = ti('Say what gets better')
    for i, (a, z) in enumerate([('We use sterile technique', 'Your wound heals, and you keep your day\'s pay'), ('We offer foot checks', 'We find a small wound before it is large'), ('We have electronic records', 'You do not tell your story again')]):
        y = 84+i*66; b += bx(20, y, 280, 54, a, '#eef2f7', 16, 600, '#41536b') + ar(304, y+27, 356, y+27) + bx(362, y, 418, 54, z, G, 16, 700, GT)
    b += T(160, 64, 'What we do', 17, 700, '#41536b') + T(571, 64, 'What the patient gets', 17, 700, GT)
    save('bz04-value', 4, 'From what we do to what gets better', 'Three pairs. We use sterile technique becomes: your wound heals, and you keep your day\'s pay. We offer foot checks becomes: we find a small wound before it is large. We have electronic records becomes: you do not tell your story again.', b, 290)

    b = ti('Each way of paying pulls')
    b += L(70, 180, 730, 180, w=5, c=GR) + ar(120, 180, 62, 180, c=RT) + ar(680, 180, 738, 180, c=RT) + O(400, 180, 16, GT) + tick(400, 180) + T(400, 214, 'what the patient needs', 16.5, 700, GT) + T(96, 214, 'too little', 17, 700, RT) + T(704, 214, 'too much', 17, 700, RT)
    b += bx(40, 74, 220, 74, 'One fixed price|until the wound is closed', U, 15.5, 700) + bx(410, 74, 172, 74, 'A fee for|each visit', OF, 16, 700) + bx(596, 74, 172, 74, 'Selling|goods', V, 16, 700) + ar(400, 136, 400, 136)
    b += bx(20, 244, 760, 50, 'Rule: a written plan at the start, and a second nurse looks at long ones', NAVY, 17, 700, '#fff')
    b = b.replace(ar(400, 136, 400, 136), '')
    save('bz04-income', 4, 'The pull of each way of paying', 'A line with what the patient needs in the middle. One fixed price until the wound is closed pulls towards too little. A fee for each visit and the sale of goods pull towards too much. A rule against it: a written plan at the start, and a second nurse looks at long ones.', b, 310)

    b = ti('Do the boxes fit together?')
    for i, (h, q) in enumerate([('People', 'Has each group|a value?'), ('Value', 'Is there an activity|for each promise?'), ('Activities', 'Is each one in|the costs?'), ('Partners', 'What does each|one gain?'), ('Income', 'Does it come|before the bills?'), ('Safety', 'Is there a|number to call?')]):
        x, y = 14+(i % 3)*262, 54+(i//3)*122; c, f = [(GT, G), (OR, OF), (BT, U), (VT, V), (YT, Y), (RT, R)][i]; b += B(x, y, 248, 108, f, 12) + O(x+44, y+54, 27, c) + T(x+44, y+54, '?', 28, 700, '#fff') + T(x+158, y+28, h, 17.5, 700, c) + T(x+158, y+70, q, 15.5, 500)
    b += T(400, 318, 'If one wheel is missing, the machine stands still', 18, 700)
    save('bz04-check', 4, 'Six checks for a business model', 'Six questions. People: has each group a value? Value: is there an activity for each promise? Activities: is each one in the costs? Partners: what does each one gain? Income: does it come before the bills? Safety: is there a number to call? If one wheel is missing, the machine stands still.', b, 338)

    b = ti('Many cheap rounds')
    k = P('M400 74 A106 106 0 0 1 494 230', 'none', BT, 9) + P('M480 252 A106 106 0 0 1 320 252', 'none', GT, 9) + P('M306 230 A106 106 0 0 1 388 74', 'none', OR, 9)
    for x, y, s, c in [(400, 78, 'Build', BT), (498, 236, 'Measure', GT), (302, 236, 'Learn', OR)]: k += O(x, y, 47, c) + T(x, y, s, 17.5, 700, '#fff')
    k += T(400, 182, 'again', 18, 700) + bx(560, 62, 224, 62, 'something small|that people can see', U, 15.5, 600) + bx(562, 206, 222, 62, 'what people do,|with a number', G, 15.5, 600) + bx(16, 206, 222, 62, 'keep, change|or stop', OF, 15.5, 600)
    k += L(449, 80, 556, 90, c=BT, w=2, dash='5 6') + bx(16, 62, 270, 62, 'Before the start: "We are|right if 15 of 20 pay"', Y, 15.5, 700, YT)
    b += f'<g transform="translate(0 26)">{k}</g>'
    save('bz05-loop', 5, 'Build, measure, learn', 'A circle with three stations: build something small that people can see; measure what people do, with a number; learn, and keep, change or stop. Then again. Before the start you write the number: we are right if 15 of 20 pay.', b, 330)

    b = ti('From one hour to four weeks')
    for i, (h, s, c) in enumerate([('Drawing', '1 hour', '#8fc0f3'), ('Role play', '1 afternoon', '#6faeee'), ('Paper form', '1 day', SKY), ('By hand', '1 week', '#1b5fae'), ('One day|table', '1 day', '#164a8a'), ('Pilot', '4 weeks,|permission', NAVY)]):
        x, hh = 16+i*129, 70+i*32; b += B(x, 300-hh, 122, hh, c, 6) + T(x+61, 300-hh+32, h, 16.5, 700, INK if i < 2 else '#fff') + T(x+61, 324 if '|' not in s else 332, s, 15, 600)
    b += T(250, 82, 'One prototype answers one question', 18, 700) + T(250, 112, 'Start low and cheap', 17, 500)
    save('bz05-ladder', 5, 'The ladder of prototypes', 'Six steps that become higher: a drawing in one hour, a role play in one afternoon, a paper form in one day, by hand in one week, a table for one day, and a pilot of four weeks with permission. One prototype answers one question. Start low and cheap.', b, 354)

    b = ti('The gate before the first patient')
    b += B(330, 60, 14, 220, NAVY, 2) + B(456, 60, 14, 220, NAVY, 2) + B(322, 52, 156, 22, NAVY, 4) + pn(400, 158, OR, 1.5)
    for i, s in enumerate(['Written permission', 'Only known, approved care', 'A senior who answers']): b += O(36, 86+i*66, 17, GT) + tick(36, 86+i*66) + bx(62, 62+i*66, 254, 48, s, G, 16, 600)
    for i, s in enumerate(['Who is not taken', 'Danger signs, where to go', 'A stop rule']): b += O(764, 86+i*66, 17, GT) + tick(764, 86+i*66) + bx(484, 62+i*66, 254, 48, s, G, 16, 600)
    b += bx(20, 296, 370, 48, 'Test: time, price, way, message', U, 16.5, 700, BT) + bx(410, 296, 370, 48, 'Never: an unproven treatment', R, 16.5, 700, RT)
    save('bz05-gate', 5, 'What must be ready before a pilot', 'A patient stands in a gate. Beside it are six ticks: written permission, only known and approved care, a senior who answers, who is not taken, danger signs and where to go, and a stop rule. A pilot tests time, price, way and message. It never tests an unproven treatment.', b, 360)

    b = ti('Eleven of twenty paid again (invented)')
    for i in range(20): b += pn(70+(i % 10)*48, 78+(i//10)*78, GT if i < 11 else '#c3ccd8', .95)
    b += T(292, 226, 'aim: 15, seen: 11', 19, 700) + B(562, 56, 224, 180, '#f7fbff', 12) + T(674, 78, 'Why did 9 not pay?', 16, 700)
    for i, (n, s) in enumerate([(5, 'too much at once'), (2, 'can do it alone'), (2, 'want the evening')]): b += num(588, 118+i*42, n, [OR, GT, BT][i]) + T(614, 118+i*42, s, 15.5, 600, INK, 'start')
    b += bx(20, 256, 244, 46, 'Keep', '#eef2f7', 17, 700, '#64748b') + bx(278, 256, 244, 46, 'Change one thing', G, 17.5, 700, GT) + bx(536, 256, 244, 46, 'Stop', '#eef2f7', 17, 700, '#64748b')
    save('bz05-result', 5, 'The result of the invented pilot', 'Twenty patients, eleven of them green: they paid for a second visit. The aim was 15. Of the nine others, five said it was too much at once, two can now do it alone, and two want a visit in the evening. Of the three decisions keep, change one thing and stop, the group chooses change one thing.', b, 318)

    b = ti('The same idea in three places')
    for i, (h, s, a, z, la, lz, c) in enumerate([('Bangladesh 2015', 'special hospital,|close watching', 4, 15, '4%', '15%', GT), ('Malawi 2019', 'district ward, no doctor|each day, high risk', 17, 11, '17%', '11%', RT), ('Ethiopia 2024', '12 hospitals, doctors|supervise', 0, 1, '0%', '1%', GT)]):
        x = 20+i*262; b += B(x, 52, 236, 262, '#f7fbff', 12) + B(x, 52, 236, 36, c, 12) + B(x, 74, 236, 14, c, 0) + T(x+118, 70, h, 17, 700, '#fff') + T(x+118, 116, s, 14.5, 600)
        for k, (v, l, f) in enumerate([(a, la, OR), (z, lz, BT)]): bx0 = x+44+k*88; b += B(bx0, 296-v*7.2, 60, max(v*7.2, 2), f, 3) + T(bx0+30, 296-v*7.2-13, l, 17, 700, f)
        b += L(x+20, 297, x+216, 297, w=2)
    b += B(120, 330, 20, 20, OR, 3) + T(148, 340, 'bubble CPAP', 16, 700, OR, 'start') + B(300, 330, 20, 20, BT, 3) + T(328, 340, 'ordinary oxygen', 16, 700, BT, 'start') + T(500, 340, 'children who died in hospital', 15.5, 600, INK, 'start')
    save('bz05-cpap', 5, 'Bubble CPAP in three trials', 'Share of children who died in hospital. Bangladesh 2015, a special hospital with close watching: 4 percent with bubble CPAP and 15 percent with ordinary oxygen. Malawi 2019, a district ward without a doctor each day and with children at high risk: 17 percent and 11 percent. Ethiopia 2024, 12 hospitals where doctors supervised: 0 percent and 1 percent.', b, 366)

    b = ti('Three kinds of cost')
    b += row([('Once', 'bags, steriliser,|licence, first stock||980', NAVY, U), ('Every month', 'pay, room, telephone,|cleaning, insurance||600', BT, U), ('With each visit', 'dressing, gloves,|transport, fee||6', GT, G)], 54, 170, z=16, hz=18)
    b += bx(14, 240, 772, 48, 'Most often forgotten: your own pay, broken things, visits that nobody pays', Y, 17, 700, YT)
    save('bz06-costs', 6, 'Start-up, fixed and variable costs', 'Three cards for Clean Step. Once, the start-up costs: bags, steriliser, licence, first stock, 980 units. Every month, the fixed costs: pay, room, telephone, cleaning, insurance, 600 units. With each visit, the variable costs: dressing, gloves, transport, fee, 6 units. Most often forgotten are your own pay, broken things, and visits that nobody pays.', b, 304)

    b = ti('Where is a fair price?')
    XX = lambda v: 90+(v-10)*62
    b += L(60, 190, 760, 190, w=5, c=GR) + ''.join(L(XX(v), 182, XX(v), 198, w=3) + T(XX(v), 218, str(v), 16, 700) for v in range(10, 21)) + B(XX(12), 170, XX(17)-XX(12), 40, G, 4) + L(60, 190, 760, 190, w=5, c=GR) + ''.join(T(XX(v), 218, '', 16) for v in (10,))
    b += ar(XX(12), 110, XX(12), 164, c=BT) + bx(XX(12)-80, 56, 160, 54, 'Floor: 12|what it costs us', U, 15.5, 700, BT) + ar(XX(17), 110, XX(17), 164, c=RT) + bx(XX(17)-88, 56, 200, 54, 'Ceiling: 17|the real cost today', R, 15.5, 700, RT) + O(XX(15), 190, 21, GT) + T(XX(15), 190, '15', 17, 700, '#fff')
    b += L(XX(14), 244, XX(20), 244, w=6, c=YT) + T(XX(17), 266, 'neighbours: 14 to 20', 16.5, 700, YT) + T(170, 262, 'The 3 above the floor|carry free visits', 16.5, 700, GT)
    save('bz06-price', 6, 'Floor, ceiling and neighbours', 'A line of prices from 10 to 20 units. The floor is 12, what a visit costs the service. The ceiling is 17, the real cost for the patient today. Neighbours ask 14 to 20. Clean Step chooses 15. The three units above the floor carry free visits.', b, 292)

    b = ti('Break-even: 15 units, one of five visits free')
    X, Yv = (lambda n: 90+n*4), (lambda v: 330-v*.145)
    for v in (0, 600, 1200, 1800): b += L(90, Yv(v), 730, Yv(v), c='#e3eaf2', w=1.5) + T(80, Yv(v), str(v), 14.5, 600, '#41536b', 'end')
    b += P(f'M{X(0)} {Yv(600)} L{X(100)} {Yv(1200)} L{X(0)} {Yv(0)}Z', R) + P(f'M{X(100)} {Yv(1200)} L{X(150)} {Yv(1800)} L{X(150)} {Yv(1500)}Z', G)
    b += L(X(0), Yv(600), X(150), Yv(1500), c=RT, w=5) + L(X(0), Yv(0), X(150), Yv(1800), c=GT, w=5) + ''.join(T(X(n), 350, str(n), 14.5, 600) for n in (0, 50, 100, 150)) + T(410, 374, 'visits in a month', 16, 700)
    b += O(X(100), Yv(1200), 10, NAVY) + bx(X(100)+22, Yv(1200)+22, 168, 50, '100 visits:|80 paid, 20 free', NAVY, 15.5, 700, '#fff') + T(X(150)+6, Yv(1800), 'income', 16, 700, GT, 'start') + T(X(150)+6, Yv(1500), 'costs', 16, 700, RT, 'start') + T(X(22), Yv(500), 'loss', 17, 700, RT) + T(X(142), Yv(1580), 'gain', 15.5, 700, GT)
    save('bz06-breakeven', 6, 'The break-even point', 'A chart with visits in a month and units. The costs begin at 600 and rise by 6 for each visit. The income begins at 0 and rises by 12 on average for each visit, because one of five visits is free. The lines meet at 100 visits, 80 paid and 20 free, with 1,200 units. Before this point there is a loss, after it a gain.', b, 392)

    b = ti('The valley before the hill (invented)')
    X, Yv = (lambda m: 110+m*88), (lambda v: 92-v*.19)
    for v in (0, -300, -600, -900): b += L(110, Yv(v), 700, Yv(v), c='#9fb0c3' if v == 0 else '#e3eaf2', w=2) + T(100, Yv(v), str(v).replace('-', '−'), 14.5, 600, '#41536b', 'end')
    vals = [0, -420, -720, -900, -960, -900, -780]
    b += P('M' + ' L'.join(f'{X(m)} {Yv(v):.1f}' for m, v in enumerate(vals)) + f' L{X(6)} {Yv(0)} L{X(0)} {Yv(0)}Z', R) + L(*[c for m, v in enumerate(vals) for c in (X(m), Yv(v))], c=RT, w=5) + ''.join(O(X(m), Yv(v), 7, RT) + T(X(m), 72, str(m), 15, 600) for m, v in enumerate(vals) if m) + T(60, 72, 'month', 15, 700)
    b += T(X(4), Yv(-960)+26, 'deepest: −960', 17, 700, RT) + bx(20, 316, 178, 50, 'Start-up|980', U, 16, 700) + T(213, 341, '+', 22, 700) + bx(228, 316, 178, 50, 'Valley|960', R, 16, 700, RT) + T(421, 341, '+', 22, 700) + bx(436, 316, 150, 50, 'Bad luck|60', Y, 16, 700, YT) + T(602, 341, '=', 22, 700) + bx(618, 316, 162, 50, '2,000', NAVY, 20, 700, '#fff')
    save('bz06-cash', 6, 'Cash flow in the first six months', 'A line of the added results with invented numbers: minus 420 after month 1, minus 720, minus 900, minus 960 in month 4, the deepest point, then minus 900 and minus 780. The money that is needed: start-up 980, valley 960 and 60 for bad luck, together 2,000 units.', b, 382)

    b = ti('Two pockets')
    for x, h, s, c, f in [(20, 'The service', 'each visit has a number|and a receipt', BT, U), (530, 'You', 'your pay, once a month,|written down', GT, G)]: b += B(x, 60, 250, 150, f, 16, c, 3) + P(f'M{x} 96 Q{x+125} 126 {x+250} 96', 'none', c, 3) + T(x+125, 80, h, 18.5, 700, c) + T(x+125, 164, s, 16, 500)
    b += ar(274, 118, 524, 118, c=GT) + T(400, 98, 'pay', 17, 700, GT) + L(524, 168, 274, 168, c=RT, w=4, dash='8 8') + O(400, 168, 17, RT) + cross(400, 168) + T(400, 202, 'no "until tomorrow"', 15.5, 700, RT)
    b += row([('Same day', 'write each payment', NAVY, '#f7fbff'), ('Every evening', 'book = drawer', NAVY, '#f7fbff'), ('Two people', 'one writes, one counts', NAVY, '#f7fbff')], 230, 88, z=16)
    save('bz06-book', 6, 'Two pockets and three habits', 'Two pockets: the money of the service, where each visit has a number and a receipt, and your own money, which gets your pay once a month and written down. Nothing is taken until tomorrow. Three habits: write each payment on the same day; every evening the book and the drawer are equal; two people, one writes and one counts.', b, 334)

    b = ti('Where the first 2,000 units come from')
    x = 20
    for v, h, s, c in [(900, 'Own savings', '900', NAVY), (600, 'Loan without interest', '600', BT), (500, 'Partner', '500', GT)]: w = v*.38; b += B(x, 54, w-4, 66, c, 6) + T(x+w/2-2, 87, f'{h}|{s}', 16, 700, '#fff'); x += w
    for i, (h, s, c, f) in enumerate([('What I give', 'my own safety', NAVY, '#eef2f7'), ('What I give', '600 back,|with gain or loss', BT, U), ('What I give', 'a part of the gain;|shares the loss', GT, G)]): b += cd(20+i*262, 138, 236, 104, h, s, c, f, 16)
    b += bx(20, 258, 760, 50, 'For each offer: "How much do I pay back altogether, and when?"', Y, 17.5, 700, YT)
    save('bz06-finance', 6, 'Three sources of the first money', 'A bar of 2,000 units: own savings 900, a loan without interest 600, and a partner 500. For savings I give my own safety. For the loan I give 600 back, with gain or loss. The partner gets a part of the gain and shares the loss. For each offer ask: how much do I pay back altogether, and when?', b, 324)

    b = ti('Two keys for one door')
    b += B(345, 62, 110, 180, '#cfe0f5', 6, NAVY, 4) + O(436, 156, 7, NAVY) + T(400, 106, 'Open for|patients', 16.5, 700)
    for x, h, c, f, L4 in [(20, 'The business', BT, U, ['name, registration', 'tax number', 'municipality', 'staff, fire, waste']), (520, 'The profession', GT, G, ['own valid licence', 'private practice', 'approval of the place', 'licence of each nurse'])]:
        b += cd(x, 56, 260, 196, h, '', c, f, hz=18) + ''.join(O(x+28, 118+k*33, 7, c) + T(x+46, 118+k*33, s, 16, 600, INK, 'start') for k, s in enumerate(L4))
    b += ar(284, 154, 338, 154, c=BT) + ar(516, 154, 462, 154, c=GT) + bx(20, 270, 760, 48, 'Ask the regulator in writing, before you rent a room', NAVY, 17.5, 700, '#fff')
    save('bz07-permits', 7, 'Two kinds of permission', 'A door that is open for patients needs two keys. The business: name and registration, tax number, municipality, staff, fire and waste. The profession: own valid licence, private practice, approval of the place, licence of each nurse. Ask the regulator in writing, before you rent a room.', b, 334)

    b = ti('Four gates')
    for i, (h, s, c) in enumerate([('Law', 'allowed to a|nurse, here?', BT), ('Ability', 'learned, and|done recently?', VT), ('Order', 'prescription or|doctor there?', YT), ('Place', 'ready if it|goes wrong?', GT)]):
        x = 24+i*166; b += P(f'M{x} 210 V104 Q{x+68} 34 {x+136} 104 V210', '#f7fbff', c, 7) + T(x+68, 104, h, 19, 700, c) + T(x+68, 156, s, 15.5, 500) + ar(x+138, 184, x+164, 184, w=3)
    b += O(736, 150, 44, GT) + tick(736, 150, w=8) + T(736, 214, 'offer it', 17, 700, GT) + bx(20, 236, 760, 48, 'One no: stop, learn, or show the person the right place', R, 17.5, 700, RT)
    save('bz07-gates', 7, 'Four gates before you offer something', 'Four gates in a row. Law: is it allowed to a nurse, here? Ability: learned, and done recently? Order: is there a prescription or a doctor? Place: are we ready if it goes wrong? After four gates you may offer it. One no means: stop, learn, or show the person the right place.', b, 300)

    b = ti('A good no shows the way')
    b += row([('1. Hear', '"You are worried|about him."', GT, G), ('2. Limit', '"I may not give|this injection."', RT, R), ('3. Reason', '"It can harm him|if it is a virus."', VT, V), ('4. Way', '"He must see the|doctor today."', BT, U)], 54, 130, arrows=True, gap=22, z=15.5, hz=18)
    b += bx(14, 200, 772, 46, 'Then write it down, with the time', NAVY, 17.5, 700, '#fff')
    save('bz07-no', 7, 'Four steps of a good no', 'Four steps: hear, "You are worried about him"; say the limit, "I may not give this injection"; give the reason, "It can harm him if it is a virus"; show the way, "He must see the doctor today". Then write it down, with the time.', b, 262)

    b = ti('Papers that protect')
    for i, (h, s, c, f) in enumerate([('Patient', ['Consent', 'Record', 'Referral note', 'Price list'], OR, OF), ('Staff', ['Contract', 'Vaccination', 'Accident insurance', 'Own licence'], GT, G), ('Service', ['Permissions', 'Contracts with partners', 'Incident book', 'Bills and tax'], BT, U)]):
        x = 20+i*262; b += cd(x, 54, 236, 192, h, '', c, f, hz=18) + ''.join(B(x+20, 108+k*34, 17, 21, '#fff', 2, c, 2) + T(x+48, 119+k*34, t, 16, 600, INK, 'start') for k, t in enumerate(s))
    b += bx(20, 262, 760, 46, 'Each permission has an end date: renew three months before', Y, 17, 700, YT)
    save('bz07-papers', 7, 'Papers for patients, staff and service', 'Three lists. For the patient: consent, record, referral note, price list. For staff: contract, vaccination, accident insurance, own licence. For the service: permissions, contracts with partners, incident book, bills and tax. Each permission has an end date; renew it three months before.', b, 324)

    b = ti('What patients see, and what they cannot see')
    b += B(20, 142, 760, 190, '#dcebfa', 0) + P('M400 56 L478 142 H322Z', '#fff', GR, 3) + P('M322 142 H478 L560 208 L520 296 L400 324 L286 298 L246 214Z', '#a9cdf0', BT, 3) + L(20, 142, 780, 142, c=SKY, w=4)
    b += T(170, 90, 'smile, sofa,|clean uniform', 17, 700) + ar(262, 96, 356, 112, w=3) + T(402, 218, 'sterile instruments,|skill, honest records,|errors, waste', 16.5, 700)
    b += bx(566, 158, 206, 54, 'Open the packet|in front of them', '#fff', 15.5, 700, GT) + bx(566, 220, 206, 46, 'Show your numbers', '#fff', 15.5, 700, GT) + bx(566, 274, 206, 46, 'Hang up the licence', '#fff', 15.5, 700, GT)
    save('bz08-iceberg', 8, 'Visible and hidden quality', 'An iceberg. Above the water is what patients see: smile, sofa, clean uniform. Under the water is what they cannot see: sterile instruments, skill, honest records, errors, waste. Three ways to show it: open the packet in front of them, show your numbers, hang up the licence.', b, 346)

    b = ti('Four numbers each month (invented)')
    for i, (h, a, z, la, lz, aim) in enumerate([('On time', 71, 85, '71%', '85%', 'aim 90%'), ('Infections', 60, 20, '3', '1', 'aim 0'), ('Plan finished', 75, 87, '75%', '87%', 'aim 90%'), ('Complaints', 80, 100, '4', '5', 'answer all in 3 days')]):
        x = 14+i*196; b += B(x, 52, 184, 240, '#f7fbff', 12) + T(x+92, 74, h, 17.5, 700)
        for k, (v, l, m, c) in enumerate([(a, la, 'May', GR), (z, lz, 'June', BT)]): b0 = x+28+k*70; b += B(b0, 240-v*1.2, 58, v*1.2, c, 4) + T(b0+29, 240-v*1.2-13, l, 17, 700, INK if k == 0 else BT) + T(b0+29, 254, m, 14.5, 600)
        b += T(x+92, 278, aim, 15, 700, GT)
    b += T(400, 316, 'More complaints can mean: somebody listens', 17.5, 700)
    save('bz08-dash', 8, 'A sheet with four numbers', 'Four small charts with invented numbers for May and June. On time: 71 and 85 percent, aim 90. Infections: 3 and 1, aim 0. Plan finished: 75 and 87 percent, aim 90. Complaints: 4 and 5, all to be answered in 3 days. More complaints can mean that somebody listens.', b, 334)

    b = ti('A complaint in six steps')
    for i, (h, s, c, f) in enumerate([('Listen', '"Tell me from|the beginning."', BT, U), ('Thank', '"I would be|angry too."', BT, U), ('Say sorry', '"I am sorry that|you waited."', VT, V), ('Find out', '"I will call you|by Thursday."', YT, Y), ('Repair', '"I will come myself|tomorrow."', GT, G), ('Learn', 'change one thing,|write it down', GT, G)]):
        x, y = 14+(i % 3)*264, 54+(i//3)*128; b += cd(x, y, 244, 108, f'{i+1}. {h}', s, c, f, 16, 17.5) + (ar(x+245, y+54, x+263, y+54, w=3) if i % 3 < 2 else '')
    b += T(400, 322, 'Never: "You are the first who complains"', 17.5, 700, RT)
    save('bz08-complaint', 8, 'Six steps after a complaint', 'Six steps: listen, "Tell me from the beginning"; thank, "I would be angry too"; say sorry, "I am sorry that you waited"; find out, "I will call you by Thursday"; repair, "I will come myself tomorrow"; learn, change one thing and write it down. Never say: you are the first who complains.', b, 340)

    b = ti('What goes where after a home visit')
    def bin_(x, c, f): return P(f'M{x-52} 92 H{x+52} L{x+42} 196 H{x-42}Z', f, c, 4) + B(x-60, 78, 120, 14, c, 4)
    for i, (h, s, c, f, w) in enumerate([('Sharps', 'needles, blades', YT, '#ffe58a', 'at the bedside'), ('Infectious', 'blood, pus', RT, '#f9c4bb', 'taken away'), ('Medicines', 'old, damaged', BT, '#c7dcf5', 'back to the pharmacy'), ('Ordinary', 'packets, paper', '#475569', '#d9dfe7', 'like waste at home')]):
        x = 106+i*196; b += bin_(x, c, f) + T(x, 144, h, 16.5, 700, c) + T(x, 222, s, 16, 600) + T(x, 248, w, 15.5, 700, c)
    b += bx(20, 270, 760, 46, 'The nurse takes the dangerous waste away. Nothing stays behind the house', NAVY, 17, 700, '#fff')
    save('bz08-waste', 8, 'Four kinds of waste', 'Four bins. Sharps such as needles and blades go into a closed box at the bedside. Infectious waste with blood or pus is taken away. Old or damaged medicines go back to the pharmacy. Ordinary packets and paper are like waste at home. The nurse takes the dangerous waste away. Nothing stays behind the house. The colours differ between countries.', b, 332)

    b = ti('From "never heard" to "call them!"')
    for i, (h, s, f, c) in enumerate([('Know', 'a list on|the ward', '#cfe4fb', INK), ('Understand', 'one message,|the price', '#8fc0f3', INK), ('Trust', 'licence, an|honest answer', SKY, '#fff'), ('Try', 'somebody answers|the telephone', '#1b5fae', '#fff'), ('Tell others', 'on time|and kind', NAVY, '#fff')]):
        x, y = 16+i*155, 190-i*26; b += B(x, y, 148, 282-y, f, 6) + T(x+74, y+24, h, 17.5, 700, c) + T(x+74, y+24+34, s, 14.5, 600, c)
    b += P('M700 62 Q560 34 420 64', 'none', HOT, 4) + ar(430, 61, 404, 70, c=HOT) + T(250, 82, 'the best marketing|is the last visit', 18, 700, OR)
    save('bz09-path', 9, 'Five steps to trust', 'Five steps that go up: know, by a list on the ward; understand, by one message and the price; trust, by the licence and an honest answer; try, somebody answers the telephone; tell others, because the visit was on time and kind. An arrow leads back: the best marketing is the last visit.', b, 298)

    b = ti('One message in four parts')
    b += B(60, 54, 680, 168, '#fff', 14, NAVY, 3)
    for i, (s, l, c, f) in enumerate([('A wound at home?', 'for whom', OR, OF), ('A nurse changes your dressing at home, also in the evening.', 'what gets better', GT, G), ('15 units, material included.', 'price', BT, U), ('Call or ask your ward sister.', 'what to do now', VT, V)]):
        y = 64+i*38; b += B(74, y, 490, 33, f, 6) + T(86, y+17, s, 15.5, 700, INK, 'start') + T(584, y+17, l, 16, 700, c, 'start')
    b += T(400, 246, '25 words. No miracle, no fear', 18, 700)
    save('bz09-message', 9, 'A message of 25 words', 'A message with four parts. For whom: A wound at home? What gets better: A nurse changes your dressing at home, also in the evening. Price: 15 units, material included. What to do now: Call or ask your ward sister. It has 25 words, no miracle and no fear.', b, 266)

    b = ti('The cost of one new patient (invented)')
    for i, (h, n, v, l, c) in enumerate([('Visit to the wards', '15 patients', .7, '0.70', GT), ('Leaflets', '12 patients', 5, '5', BT), ('Local radio', '20 patients', 7.5, '7.50', OR), ('Told by a patient', '9 patients', 0, '0', GT)]):
        y = 62+i*52; b += T(216, y+12, h, 16.5, 700, INK, 'end') + T(216, y+30, n, 14, 500, '#41536b', 'end') + B(230, y, max(v*58, 3), 38, c, 4) + T(240+max(v*58, 3), y+19, l+' units', 16.5, 700, c, 'start')
    b += bx(20, 282, 760, 46, 'Ask also who came, not only how many', NAVY, 17.5, 700, '#fff')
    save('bz09-channels', 9, 'What each channel costs', 'Bars with invented numbers for the cost of one new patient: a visit to the wards 0.70 units with 15 patients, leaflets 5 units with 12 patients, local radio 7.50 units with 20 patients, told by a patient 0 units with 9 patients. Ask also who came, not only how many.', b, 344)

    b = ti('What may be seen on the internet?')
    def phone(x, c): return B(x, 54, 180, 270, '#1f2937', 20) + B(x+10, 74, 160, 226, '#fff', 6) + O(x+90, 312, 6, '#fff')
    b += phone(110, GT) + phone(510, RT) + ''.join(bx(120, 82+k*54, 160, 46, s, G, 14.5, 700, GT) for k, s in enumerate(['hours and price', 'how to look at|your feet', 'the team,|if they agree', 'emergency number'])) + ''.join(bx(520, 82+k*54, 160, 46, s, R, 14.5, 700, RT) for k, s in enumerate(['any patient,|also without face', '"before and after"', 'advice for one|person in public', 'a story with details']))
    b += O(200, 54, 20, GT) + tick(200, 54) + O(600, 54, 20, RT) + cross(600, 54) + T(400, 172, 'What is out|does not|come back', 18, 700)
    save('bz09-social', 9, 'Green and red posts', 'Two telephones. The green one shows hours and price, how to look at your feet, the team if they agree, and the emergency number. The red one shows what is not allowed: any patient, also without the face, before and after pictures, advice for one person in public, and a story with details. What is out does not come back.', b, 340)

    b = ti('Traffic light for health claims')
    b += B(30, 54, 110, 256, '#1f2937', 18)
    for i, (h, s, c, f) in enumerate([('Untrue, exaggerated, frightening', '"Guaranteed"   "cures diabetes"   "no side effects"', '#dc2626', R), ('True for some, or not sure', '"Most small wounds heal in two to four weeks"', '#eab308', Y), ('True, clear, can be shown', '"Look at your feet each day to find wounds early"', '#16a34a', G)]):
        y = 96+i*86; b += O(85, y, 34, c) + B(164, y-36, 616, 72, f, 12) + T(184, y-14, h, 17.5, 700, INK, 'start') + T(184, y+14, s, 15.5, 500, INK, 'start')
    save('bz09-claims', 9, 'Red, yellow and green claims', 'A traffic light. Red: untrue, exaggerated or frightening, such as guaranteed, cures diabetes, no side effects. Yellow: true for some or not sure, such as most small wounds heal in two to four weeks. Green: true, clear and can be shown, such as look at your feet each day to find wounds early.', b, 324)

    b = ti('Ready to grow?')
    for i, (q, a, c, f) in enumerate([('Is it good?', 'not yet: 85% on time', YT, Y), ('Does it carry itself?', 'yes, a little', GT, G), ('Does it work without me?', 'no', RT, R), ('Is there a need?', 'yes, five each week', GT, G), ('Do I want it?', 'one yes, one not yet', YT, Y)]):
        y = 54+i*46; b += num(40, y+19, i+1) + bx(66, y, 330, 38, q, '#eef2f7', 16.5, 700) + ar(400, y+19, 440, y+19, w=3) + bx(446, y, 334, 38, a, f, 16.5, 700, c)
    b += bx(20, 290, 760, 46, 'First make it good, then make it larger', NAVY, 17.5, 700, '#fff')
    save('bz10-ready', 10, 'Five questions before growth', 'Five questions with the answers for Clean Step. Is it good? Not yet, 85 percent on time. Does it carry itself? Yes, a little. Does it work without me? No. Is there a need? Yes, five each week. Do I want it? One yes, one not yet. First make it good, then make it larger.', b, 352)

    b = ti('A second team costs first')
    X, Yv = (lambda n: 80+(n-60)*3.7), (lambda v: 190-v*.24)
    b += L(80, 190, 740, 190, w=3, c=GR) + T(748, 190, '0', 16, 700, INK, 'start') + ''.join(T(X(n), 344, str(n), 14.5, 600) for n in (60, 100, 130, 170, 200, 220)) + T(420, 368, 'visits in a month', 16, 700)
    b += L(X(60), Yv(-240), X(140), Yv(240), c=BT, w=5) + L(X(60), Yv(-660)+0, X(60), Yv(-660), c=OR, w=1) if 0 else L(X(60), Yv(-240), X(140), Yv(240), c=BT, w=5)
    b += L(X(115), Yv(-330), X(220), Yv(300), c=OR, w=5) + L(X(130), 60, X(130), 324, c=NAVY, w=2, dash='6 6')
    b += O(X(130), Yv(180), 9, BT) + T(X(130)-14, Yv(180)-8, '+180', 18, 700, BT, 'end') + O(X(130), Yv(-240), 9, OR) + T(X(130)+16, Yv(-240)+6, '−240', 18, 700, OR, 'start') + O(X(170), 190, 8, NAVY) + T(X(170)+10, 212, '170 visits', 16, 700, INK, 'start') + O(X(100), 190, 8, NAVY) + T(X(100)+8, 212, '100', 16, 700, INK, 'start')
    b += T(X(75), 152, 'one team', 17, 700, BT) + T(X(190), 112, 'two teams', 17, 700, OR, 'end')
    save('bz10-step', 10, 'The result with one team and with two teams', 'A chart with visits in a month and what is over. With one team the line crosses zero at 100 visits; at 130 visits 180 units are over. With two teams the line crosses zero at 170 visits; at 130 visits 240 units are missing.', b, 386)

    b = ti('Write it while you are friends')
    b += pn(80, 110, BT, 1.5) + pn(720, 110, GT, 1.5) + T(80, 212, 'Rahma', 17, 700, BT) + T(720, 212, 'Partner', 17, 700, GT) + B(150, 52, 500, 232, '#fffdf5', 6, YT, 3) + T(400, 76, 'Agreement', 19, 700, YT)
    for k, s in enumerate(['What does each one give?', 'How do we share gain and loss?', 'Who decides? Care: always the nurse', 'What if we do not agree?', 'What if one leaves, is ill or dies?']): b += num(182, 110+k*34, k+1, YT, 13) + T(206, 110+k*34, s, 17, 600, INK, 'start')
    b += T(400, 308, 'Money never decides about care', 18.5, 700, RT)
    save('bz10-agree', 10, 'Five points of an agreement', 'Rahma and a partner with a paper between them. Five points: what does each one give, how do we share gain and loss, who decides, and care is always decided by the nurse, what if we do not agree, and what if one leaves, is ill or dies. Money never decides about care.', b, 328)

    b = ti('How likely, and how bad?')
    cs = [[Y, R, '#f7b7ad'], [G, Y, R], [G, G, Y]]
    for r in range(3):
        for c in range(3): b += B(130+c*216, 52+r*84, 212, 80, cs[r][c], 4)
    for c, r, s in [(0, 0, 'unsterile instrument|attack on the way'), (1, 0, 'needle injury'), (1, 1, 'telephone lost|Rahma is ill'), (2, 1, 'late payments'), (0, 2, 'sign falls down'), (2, 2, 'visit cancelled|in the rain')]: b += T(236+c*216, 92+r*84, s, 15.5, 600)
    b += T(66, 92, 'very bad', 16, 700) + T(66, 176, 'bad', 16, 700) + T(66, 260, 'small', 16, 700) + ''.join(T(236+c*216, 318, s, 16, 700) for c, s in enumerate(['rare', 'sometimes', 'often']))
    for i, (s, f, c) in enumerate([('Avoid', R, RT), ('Reduce', OF, OR), ('Share', U, BT), ('Accept', G, GT)]): b += bx(20+i*193, 340, 181, 42, s, f, 17.5, 700, c)
    save('bz10-matrix', 10, 'A map of risks', 'A table with nine fields: rare, sometimes, often and small, bad, very bad. Rare and very bad: unsterile instrument, attack on the way. Sometimes and very bad: needle injury. Sometimes and bad: telephone lost, Rahma is ill. Often and bad: late payments. Rare and small: the sign falls down. Often and small: a visit cancelled in the rain. Four answers: avoid, reduce, share, accept.', b, 398)

    b = ti('Safe on a home visit')
    b += house(400, 118, '#cfe0f5', 1.9) + pn(400, 148, OR, .01)
    for x, y, h, s, c in [(20, 56, 'Before', 'list with place and time;|first visit in two', BT), (530, 56, 'At the door', 'message: "I am going in";|park to leave', GT), (20, 206, 'Inside', 'sit near the door;|know the word for help', VT), (530, 206, 'After', 'message: "I am out"', GT)]: b += cd(x, y, 250, 112, h, s, c, '#f7fbff', 15.5, 17)
    b += T(400, 232, 'No message?', 18, 700, RT) + T(400, 276, '30 minutes: call|no answer:|start the plan', 16.5, 600) + bx(20, 334, 760, 46, 'You may leave at any time. No dressing is worth your life', NAVY, 17.5, 700, '#fff')
    save('bz10-visit', 10, 'Safety rules for a home visit', 'Around a house are four cards. Before: a list with place and time, first visit in two. At the door: send the message I am going in, park so that you can leave. Inside: sit near the door, know the word for help. After: send the message I am out. If no message comes, call after 30 minutes, and if there is no answer start the plan. You may leave at any time. No dressing is worth your life.', b, 396)

    b = ti('Leaving well')
    b += L(40, 86, 760, 86, w=6, c=GR)
    for i, (h, s, c, f) in enumerate([('3 months', 'tell staff, partners,|regulator', BT, U), ('2 months', 'tell each patient;|list of places', BT, U), ('1 month', 'handover, debts,|last pay', VT, V), ('Last day', 'stock, waste,|licences', OR, OF), ('Afterwards', 'records locked;|what did we learn?', GT, G)]):
        x = 14+i*157; b += O(x+72, 86, 13, c) + T(x+72, 60, h, 16.5, 700, c) + bx(x, 112, 144, 88, s, f, 14.5, 600)
    b += bx(14, 218, 772, 48, 'Handing over to another nurse or the public service is often the best end', NAVY, 17, 700, '#fff')
    save('bz10-leave', 10, 'Closing a service in order', 'A line of time. Three months before: tell staff, partners and the regulator. Two months: tell each patient, with a list of places. One month: handover, debts, last pay. Last day: stock, waste, licences. Afterwards: records stay locked; what did we learn? Handing over to another nurse or to the public service is often the best end.', b, 282)
_bz()
