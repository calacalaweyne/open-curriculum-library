"""Own charts and step diagrams for NUR302. Loaded by figures.py."""
H1, H2, H3 = '#fff6da', '#ffe3dc', '#ece6fb'
H_C = [SOFT, H1, MINT, H2, H3, SOFT, H1, MINT, H2, H3]
H_G = '#4fae8b'
def h_cards(items, cols=2, h=100, top=14, gap=14, z=18, num=False, fills=None):
    w = (760-(cols-1)*gap)/cols; b = ''
    for i, (a, s) in enumerate(items):
        x, y = 20+(i % cols)*(w+gap), top+(i//cols)*(h+gap)
        b += B(x, y, w, h, (fills or H_C)[i % 10], 12, INK, 2) + T(x+w/2+(14 if num else 0), y+27, a, 20, 700) + T(x+w/2, y+(h+42)/2, s, z)
        if num: b += O(x+27, y+27, 19, NAVY) + T(x+27, y+27, str(i+1), 20, 700, '#fff')
    return b, top+((len(items)+cols-1)//cols)*(h+gap)
def h_rows(items, h=58, top=14, lw=220, gap=8, z=18, num=False, fills=None, hf=None):
    b = ''
    for i, (a, s) in enumerate(items):
        y = top+i*(h+gap); c = (hf or [NAVY]*10)[i]; b += B(20, y, 760, h, (fills or H_C)[i % 10], 10) + B(20, y, lw, h, c, 10) + T(20+lw/2, y+h/2, (f'{i+1}. ' if num else '')+a, 19, 700, INK if c == SUN else '#fff') + T(38+lw, y+h/2, s, z, a='start')
    return b, top+len(items)*(h+gap)
def h_flow(items, y=20, h=120, z=17, fills=None):
    n = len(items); w = (760-(n-1)*26)/n; b = ''
    for i, (a, s) in enumerate(items):
        x = 20+i*(w+26); b += B(x, y, w, h, (fills or H_C)[i % 10], 12, INK, 2) + T(x+w/2, y+26, a, 20, 700) + T(x+w/2, y+(h+42)/2, s, z)
        if i < n-1: b += L(x+w+3, y+h/2, x+w+22, y+h/2, w=4, arr=True)
    return b
def h_fact(y, s, h=46): return B(20, y, 760, h, NAVY, 10) + T(400, y+h/2, s, 20, 700, '#fff')
def h_line(pts, c, w=4, dash=''): return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
H_W = {'SD3neg': [2.0, 2.7, 3.4, 4.0, 4.4, 4.8, 5.1, 5.3, 5.6, 5.8, 5.9, 6.1, 6.3, 6.4, 6.6, 6.7, 6.9, 7.0, 7.2], 'SD2neg': [2.4, 3.2, 3.9, 4.5, 5.0, 5.4, 5.7, 6.0, 6.3, 6.5, 6.7, 6.9, 7.0, 7.2, 7.4, 7.6, 7.7, 7.9, 8.1], 'SD0': [3.2, 4.2, 5.1, 5.8, 6.4, 6.9, 7.3, 7.6, 7.9, 8.2, 8.5, 8.7, 8.9, 9.2, 9.4, 9.6, 9.8, 10.0, 10.2], 'SD2': [4.2, 5.5, 6.6, 7.5, 8.2, 8.8, 9.3, 9.8, 10.2, 10.5, 10.9, 11.2, 11.5, 11.8, 12.1, 12.4, 12.6, 12.9, 13.2], 'SD3': [4.8, 6.2, 7.5, 8.5, 9.3, 10.0, 10.6, 11.1, 11.6, 12.0, 12.4, 12.8, 13.1, 13.5, 13.8, 14.1, 14.5, 14.8, 15.1]}      # WHO Child Growth Standards, weight for age, girls, months 0 to 18

# 1
b = T(400, 24, 'Deaths before the fifth birthday in 2024: about 4.9 million', 21, 700)
b += B(20, 48, 760*2.3/4.9, 70, HOT, 8) + B(20+760*2.3/4.9, 48, 760*2.6/4.9, 70, SKY, 8) + T(198, 83, 'first 28 days|2.3 million', 20, 700, '#fff') + T(578, 83, '1 to 59 months|2.6 million', 20, 700, '#fff')
b += T(400, 146, 'Where do these children live?', 21, 700)
for i, (n, v, f) in enumerate([('Sub-Saharan Africa', 58, HOT), ('Southern Asia', 25, SUN), ('All other regions', 17, H_G)]): y = 168+i*50; b += T(222, y+20, n, 19, 400, a='end') + B(236, y, v*8, 40, f, 6) + T(248+v*8, y+20, f'{v}%', 21, 700, a='start')
b += h_fact(326, 'Most of them could live with care that we know.') + T(400, 392, 'Source: UN Inter-agency Group for Child Mortality Estimation, March 2026', 17)
save('ch01-deaths', 1, 'Child deaths in numbers', 'A bar of 4.9 million deaths before the fifth birthday in 2024: 2.3 million in the first 28 days and 2.6 million from 1 to 59 months. Sub-Saharan Africa has 58 percent, Southern Asia 25 percent, all other regions 17 percent.', b, 410)
b, y = h_cards([('Be there', 'day and night,|also in the treatment room'), ('Know', 'plain words,|the truth, each day'), ('Do', 'feed, wash, hold,|watch for change'), ('Decide', 'plan together,|ask what works at home')], 2, 104, z=19, num=True)
save('ch01-family', 1, 'Four doors for the family', 'Four numbered cards: be there day and night, know the truth in plain words, do things such as feeding and holding, decide together what works at home.', b+h_fact(y+2, 'The family is a part of the team, not a visitor.'), y+62)
# 2 growth
def h_axes(top=30, bot=340, lo=2, hi=16, n=18):
    X = lambda m: 80+m*(620/n); Y = lambda k: bot-(k-lo)*(bot-top)/(hi-lo)
    b = ''.join(L(X(m), top, X(m), bot, w=1, c='#c9d3df') + (T(X(m), bot+18, str(m), 16) if m % 2 == 0 else '') for m in range(n+1)) + ''.join(L(80, Y(k), 700, Y(k), w=1, c='#c9d3df') + T(66, Y(k), str(k), 16) for k in range(lo, hi+1, 2))
    return b, X, Y
g_, X, Y = h_axes()
b = g_
for k, c, t in [('SD3', NAVY, '+3'), ('SD2', HOT, '+2'), ('SD0', H_G, '0 median'), ('SD2neg', HOT, '−2'), ('SD3neg', NAVY, '−3')]: b += h_line([(X(i), Y(v)) for i, v in enumerate(H_W[k])], c, 3.5) + T(708, Y(H_W[k][-1]), t, 17, 700, c, 'start')
pt = [(6, 7.0), (8, 7.1), (10, 7.0), (11, 6.8)]
b += h_line([(X(a), Y(v)) for a, v in pt], INK, 5) + ''.join(O(X(a), Y(v), 7, SUN, INK, 2.5) for a, v in pt) + T(X(11)+12, Y(6.8)+34, 'Leila', 19, 700, a='start')
b += T(390, 384, 'Age in months', 18, 700) + T(24, 16, 'kg', 18, 700, a='start') + T(400, 410, 'Curves: WHO Child Growth Standards, 2006, weight for age, girls', 16)
save('ch02-chart', 2, 'The chart, and the line of Leila', 'A growth chart for girls from birth to 18 months with the curves plus 3, plus 2, median, minus 2 and minus 3. The dots of Leila at 6, 8, 10 and 11 months lie flat at 7.0, 7.1, 7.0 and 6.8 kilograms, while the curves rise.', b, 424)
b = ''
for i, (n, s, p, f) in enumerate([('Parallel', 'grows well', [0, .25, .5, .75, 1], MINT), ('Flat', 'ask today', [.3, .42, .44, .45, .45], H1), ('Falls', 'act today', [.3, .5, .48, .36, .22], H2), ('Rises too fast', 'food and play', [0, .18, .5, .85, 1.25], H3), ('Jumps in days', 'press the feet', [.2, .3, .34, .35, 1.1], SOFT), ('Low, but parallel', 'small, and growing', [-.2, .05, .3, .55, .8], MINT)]):
    x, y = 20+(i % 3)*258, 14+(i//3)*196; b += B(x, y, 244, 182, f, 12, INK, 2)
    for o in (0, .3, -.3): b += h_line([(x+24+j*48, y+112-(j*.25+o)*54) for j in range(5)], '#9aa9ba', 2, '6 6' if o else '')
    b += h_line([(x+24+j*48, y+112-(v)*54) for j, v in enumerate(p)], HOT if i in (1, 2, 3, 4) else H_G, 6) + T(x+122, y+26 if i not in (3, 4) else y+26, n, 20, 700) + T(x+122, y+164, s, 18)
save('ch02-lines', 2, 'Read the line, not the dot', 'Six small charts. A line parallel to the curves means good growth. A flat line: ask today. A falling line: act today. A line that rises too fast: food and play. A jump in days: press the feet for swelling. Low but parallel: small and growing.', b, 410)
# 3
b = ''; X = lambda m: 238+m*29
for m in range(0, 19, 2): b += L(X(m), 14, X(m), 292, w=1, c='#c9d3df') + T(X(m), 308, str(m), 17)
for i, (n, a, z_) in enumerate([('Sits alone', 3.8, 9.2), ('Stands with help', 4.8, 11.4), ('Crawls', 5.2, 13.5), ('Walks with help', 6.0, 13.7), ('Stands alone', 6.9, 16.9), ('Walks alone', 8.2, 17.6)]): y = 20+i*45; b += T(226, y+17, n, 19, 700, a='end') + B(X(a), y, X(z_)-X(a), 34, [SKY, H_G, SUN, SKY, H_G, HOT][i], 8) + T((X(a)+X(z_))/2, y+17, f'{a} to {z_}', 18, 700, INK if i == 2 else '#fff')
save('ch03-windows', 3, 'Windows for six movements', 'Bars for the age in months at which healthy children reach six movements: sits alone 3.8 to 9.2, stands with help 4.8 to 11.4, crawls 5.2 to 13.5, walks with help 6.0 to 13.7, stands alone 6.9 to 16.9, walks alone 8.2 to 17.6.', b+T(500, 336, 'Age in months', 18, 700)+h_fact(352, 'The window is wide. A closed window needs an examination.')+T(400, 416, 'Source: WHO Multicentre Growth Reference Study Group, 2006', 16), 430)
b = h_flow([('The child', 'looks, points,|makes a sound'), ('You see it', '“You found|the cup!”'), ('You answer', 'smile, copy,|give, name'), ('You wait', 'count slowly|to five')], 14, 118, 19) + L(690, 140, 690, 176, w=4) + L(690, 176, 110, 176, w=4) + L(110, 176, 110, 142, w=4, arr=True) + T(400, 200, 'and the child answers again', 19, 700)
save('ch03-serve', 3, 'Back and forth, like a ball', 'Four steps in a circle: the child looks or makes a sound, you see it, you answer, you wait; then the child answers again.', b+h_fact(222, 'A telephone does not answer. A person does.'), 282)
# 4
b, y = h_cards([('Behaviour', 'looks at you? can be|comforted? strong cry?'), ('Breathing', 'fast? chest goes in?|nostrils wide? noise?'), ('Colour', 'pale? blue or grey?|patches?')], 3, 118, z=18, fills=[SOFT, H1, H2])
b += h_flow([('None wrong', 'go on calmly'), ('One wrong', 'move faster'), ('Two or three', 'call, treat now')], y+4, 84, 19, [MINT, H1, H2]).replace('marker-end="url(#a)"', 'stroke-opacity="0"')
save('ch04-door', 4, 'Ten seconds from the door', 'Three things to look at from the door: behaviour, breathing and colour. None wrong: go on calmly. One wrong: move faster. Two or three wrong: call and treat now.', b, y+100)
# 5
b, y = h_cards([('Assess', 'danger signs, four main|questions, food, vaccines'), ('Classify', 'each problem gets|a class and a colour'), ('Identify', 'the colour says|where to treat'), ('Treat', 'first dose now,|teach the rest'), ('Counsel', 'food, fluid,|when to return'), ('Follow up', 'a date; look at|everything again')], 3, 108, z=18, num=True)
c, y2 = h_rows([('Pink', 'severe: first treatment, then refer urgently'), ('Yellow', 'treat in the clinic, see again on a date'), ('Green', 'care at home, with the signs for return')], 46, y+4, 150, 8, 19, fills=[H2, H1, MINT], hf=['#c2415d', SUN, '#2f8a68'])
save('ch05-steps', 5, 'Six steps and three colours', 'Six numbered steps: assess, classify, identify treatment, treat, counsel, follow up. Pink means severe and refer. Yellow means treat in the clinic. Green means care at home.', b+c, y2+4)
b = ''
for i, (n, f, hf, l) in enumerate([('Severe', H2, '#c2415d', ['lethargic or unconscious', 'sunken eyes', 'drinks poorly or not', 'pinch: over 2 seconds']), ('Some', H1, SUN, ['restless, irritable', 'sunken eyes', 'drinks eagerly, thirsty', 'pinch: slowly']), ('None', MINT, '#2f8a68', ['alert', 'eyes normal', 'drinks normally', 'pinch: at once'])]):
    x = 20+i*258; b += B(x, 14, 244, 300, f, 12, INK, 2) + B(x, 14, 244, 48, hf, 12) + T(x+122, 38, n, 24, 700, INK if hf == SUN else '#fff') + ''.join(T(x+122, 92+j*46, s, 18) for j, s in enumerate(l)) + T(x+122, 286, ['Plan C, now', 'Plan B, 4 hours', 'Plan A, at home'][i], 21, 700)
save('ch05-dehydration', 5, 'How dry is this child?', 'Three columns. Severe: lethargic, sunken eyes, cannot drink, skin pinch longer than 2 seconds, plan C. Some: restless, sunken eyes, drinks eagerly, pinch slow, plan B. None: alert, plan A.', b+h_fact(328, 'Two signs in a column are enough. Begin on the left.'), 388)
# 6
b, y = h_rows([('Every sick child', 'cannot drink or breastfeed, becomes sicker,|or gets a fever'), ('With a cold', 'also: breathes fast, or breathing is difficult'), ('With diarrhoea', 'also: blood in the stool, or drinks poorly')], 74, 14, 210, 12, 20, fills=[H2, SOFT, H1], hf=['#c2415d', NAVY, NAVY])
save('ch06-return', 6, 'Come back at once', 'Three rows. Every sick child: cannot drink or breastfeed, becomes sicker, gets a fever. With a cold also: fast or difficult breathing. With diarrhoea also: blood in the stool or drinks poorly.', b+h_fact(y+2, '“What would make you come back in the night?”'), y+62)
# 7
b, y = h_cards([('Pneumonia', 'fever, fast breathing, chest goes in|antibiotic, oxygen, fluid'), ('Bronchiolitis', 'baby, cold first, then wheeze|clear nose, small feeds, oxygen'), ('Asthma', 'wheeze again and again, no fever|quick inhaler with spacer'), ('Croup', 'barks, harsh noise breathing in|calm on the lap, one dose of steroid')], 2, 122, z=19, fills=[H2, SOFT, H1, H3])
save('ch07-four', 7, 'Four illnesses side by side', 'Four cards. Pneumonia: fever, fast breathing, chest goes in; antibiotic, oxygen, fluid. Bronchiolitis: a baby with a cold and then wheeze; clear the nose, small feeds, oxygen. Asthma: wheeze again and again; inhaler with spacer. Croup: barking cough and stridor; keep calm, one dose of steroid.', b+h_fact(y+2, 'Breathing in or breathing out? The noise tells the place.'), y+62)
# 8
b = B(20, 60, 760, 60, '#f7d9c8', 0) + B(20, 210, 760, 60, '#f7c9c0', 0) + T(400, 32, 'Inside the bowel', 20, 700) + T(400, 90, 'bowel wall', 18) + T(400, 298, 'Blood', 20, 700) + B(330, 122, 140, 86, '#fff', 0)
b += T(170, 162, 'Water and salt alone|cannot pass', 20, 700, '#b83a12') + T(640, 162, 'Sugar opens the door,|salt and water follow', 20, 700, '#1c6e4f')
b += B(560, 60, 160, 60, '#fff', 0) + B(560, 210, 160, 60, '#fff', 0) + L(600, 52, 600, 118, w=6, c=SUN, arr=True) + L(640, 52, 640, 118, w=6, c=HOT, arr=True) + L(680, 52, 680, 118, w=6, c=SKY, arr=True) + L(600, 204, 600, 272, w=6, c=SUN, arr=True) + L(640, 204, 640, 272, w=6, c=HOT, arr=True) + L(680, 204, 680, 272, w=6, c=SKY, arr=True)
b = b.replace(B(330, 122, 140, 86, '#fff', 0), '') + ''.join(O(x, 340, 12, c, INK, 1.5) + T(x+20, 340, t, 18, a='start') for x, c, t in [(230, SUN, 'sugar'), (380, HOT, 'salt'), (520, SKY, 'water')])
save('ch08-door', 8, 'Why ORS works', 'A drawing of the bowel wall. Water and salt alone cannot pass when the bowel is ill. Sugar opens a door, and salt and water follow into the blood.', b, 366)
b = T(400, 24, 'Plan C: 100 ml for each kilogram into the vein', 21, 700)
for i, (n, a, z_, s1, s2) in enumerate([('Under 12 months', 1, 5, '30 ml/kg|1 hour', '70 ml/kg|5 hours'), ('12 months|to 5 years', .5, 2.5, '30|½ h', '70 ml/kg|2½ hours')]): y = 48+i*96; b += T(180, y+38, n, 20, 700, a='end') + B(196, y, a*94, 76, HOT, 6) + B(196+a*94, y, z_*94, 76, SKY, 6) + T(196+a*47, y+38, s1, 17, 700, '#fff') + T(196+a*94+z_*47, y+38, s2, 20, 700, '#fff')
b += h_fact(248, 'First press both feet: a malnourished child needs another plan.')
save('ch08-planc', 8, 'Plan C on the clock', 'Bars of time. Under 12 months: 30 ml for each kilogram in 1 hour, then 70 in 5 hours. From 12 months to 5 years: 30 in half an hour, then 70 in two and a half hours. First press both feet, because a malnourished child needs another plan.', b, 306)
b, y = h_cards([('Breast milk only', 'for six months'), ('Hands', 'soap at five moments'), ('Water', 'treated, covered,|taken with a ladle'), ('Toilet', 'also for the stool|of babies'), ('Food', 'cooked, hot,|covered'), ('Vaccines', 'rotavirus,|measles')], 3, 98, z=19)
save('ch08-prevent', 8, 'Six walls against diarrhoea', 'Six cards: only breast milk for six months; hands with soap; treated and covered water; a toilet, also for the stool of babies; cooked hot food; vaccines against rotavirus and measles.', b, y)
# 9
b = B(200, 14, 400, 60, NAVY, 12) + T(400, 44, 'Severe acute malnutrition', 22, 700, '#fff') + L(300, 78, 210, 108, w=4, arr=True) + L(500, 78, 590, 108, w=4, arr=True)
b += B(20, 114, 370, 190, H2, 12, INK, 2) + T(205, 142, 'One of these: hospital', 21, 700) + T(205, 222, 'a danger sign|an acute medical problem|oedema +++|fails the appetite test', 20)
b += B(410, 114, 370, 190, MINT, 12, INK, 2) + T(595, 142, 'All of these: at home', 21, 700) + T(595, 222, 'eats the test food well|no danger sign|no acute problem|seen every 1 to 2 weeks', 20)
save('ch09-where', 9, 'Hospital or home?', 'One box divides into two. Hospital if there is a danger sign, an acute medical problem, oedema of three plus or a failed appetite test. At home if the child eats the test food well and has no danger sign and no acute problem.', b+T(400, 328, 'WHO, 2023. Follow the guideline of your country.', 17), 344)
b, y = h_cards([('Heart', 'small and weak:|no fast fluid'), ('Liver', 'little sugar:|feed every 2 hours'), ('Fat', 'gone: keep warm,|skin to skin'), ('Bowel', 'thin wall:|small feeds'), ('Defence', 'weak: infection|without fever'), ('Cells', 'too much salt inside:|no salt, give potassium')], 3, 104, z=18)
save('ch09-body', 9, 'A body that saves energy', 'Six cards: weak heart, so no fast fluid; little sugar in the liver, so feed every 2 hours; no fat, so keep warm; thin bowel, so small feeds; weak defence, so infection without fever; too much salt in the cells, so no salt and give potassium.', b, y)
b = T(330, 20, '', 10) + T(450, 24, 'Days 1–2', 18, 700) + T(570, 24, 'Days 3–7', 18, 700) + T(702, 24, 'Weeks 2–6', 18, 700)
for i, (n, a, f) in enumerate([('1 Low sugar', (0, 1), HOT), ('2 Low temperature', (0, 1), HOT), ('3 Dehydration', (0, 1), HOT), ('4 Salts', (0, 3), SKY), ('5 Infection', (0, 2), HOT), ('6 Vitamins; iron later', (0, 3), SKY), ('7 Careful feeding', (0, 2), HOT), ('8 Food to catch up', (2, 3), H_G), ('9 Love and play', (0, 3), H_G), ('10 Prepare for home', (2, 3), H_G)]):
    y = 40+i*37; b += T(24, y+16, n, 19, 700, a='start') + ''.join(B(390+j*126, y, 122, 32, SOFT, 4) for j in range(3)) + B(390+a[0]*126, y, (a[1]-a[0])*126-4, 32, f, 4)
    if i == 5: b += T(453, y+16, 'no iron', 17, 700, '#fff')
save('ch09-tensteps', 9, 'Ten steps on the calendar', 'A calendar of ten steps. Sugar, temperature and dehydration on days 1 and 2. Infection and careful feeding in the first week. Salts, vitamins, love and play during the whole time, iron only later. Food to catch up and preparation for home in weeks 2 to 6.', b, 416)
# 10
b = L(60, 250, 770, 250, w=3, arr=True) + L(60, 250, 60, 30, w=3, arr=True) + h_line([(60, 210), (140, 210), (270, 70), (530, 70), (660, 205), (760, 210)], HOT, 6) + T(40, 210, '37', 17, 700) + T(38, 70, '39.5', 17, 700)
b += T(160, 280, 'Rises', 21, 700) + T(160, 322, 'shivers, cold hands:|cover lightly', 18) + T(400, 280, 'High', 21, 700) + T(400, 322, 'hot: clothes off,|drink', 18) + T(640, 280, 'Falls', 21, 700) + T(640, 322, 'sweats: dry clothes,|drink', 18)
save('ch10-fever', 10, 'Three phases of fever', 'A curve of temperature that rises, stays high and falls. While it rises the child shivers: cover lightly. While it is high: take clothes off and give drinks. While it falls the child sweats: dry clothes and drinks.', b+h_fact(352, 'Look at the behaviour, not only at the number.'), 412)
b, y = h_cards([('Brain', 'confused, fits,|unconscious'), ('Weak', 'cannot sit|or drink'), ('Sugar', 'below|2.5 mmol/l'), ('Blood', 'very pale,|bleeding'), ('Breath', 'deep and|laboured'), ('Heart', 'shock: cold,|weak fast pulse'), ('Liver', 'yellow eyes'), ('Kidney', 'dark or|little urine')], 4, 104, z=18, fills=[H2, H1, SOFT, H2, SOFT, H2, H1, H3])
save('ch10-malaria', 10, 'Severe malaria from head to foot', 'Eight cards with signs of severe malaria: confusion, fits or coma; cannot sit or drink; sugar below 2.5; very pale or bleeding; deep breathing; shock; yellow eyes; dark or little urine.', b+h_fact(y+2, 'One of them is enough. Check the glucose first.'), y+62)
# 11
b, y = h_flow([('1. Dose', 'kg × mg/kg|= mg'), ('2. Sensible?', 'one dose or a day?|below adult dose?'), ('3. Volume', 'need ÷ strength|× ml'), ('4. Look', 'does it fit this|child and syringe?')], 14, 124, 18), 140
b += B(20, 158, 760, 108, H1, 12, INK, 2) + T(400, 184, 'Sara, 6 kg: 15 mg for each kg. Bottle: 120 mg in 5 ml', 20, 700) + T(200, 222, '6 × 15 = 90 mg', 23, 700, '#b83a12') + T(560, 222, '90 ÷ 120 × 5 = 3.75 ml', 23, 700, '#b83a12') + T(400, 250, 'a number for calculating, not a prescription', 16)
save('ch11-steps', 11, 'From the weight to the syringe', 'Four steps: dose in mg from the weight, check if it is sensible, volume in ml, look at the syringe and the child. Example: 6 kg times 15 is 90 mg; 90 divided by 120 times 5 is 3.75 ml.', b, 280)
b = B(20, 14, 340, 130, SOFT, 12, INK, 2) + T(190, 42, 'First person', 21, 700) + T(190, 94, 'reads the order,|calculates, writes', 19) + B(440, 14, 340, 130, H1, 12, INK, 2) + T(610, 42, 'Second person', 21, 700) + T(610, 94, 'reads the order,|calculates alone', 19) + L(400, 10, 400, 150, w=5, c=HOT, dash='8 8') + T(400, 166, 'no peeking', 17, 700, '#b83a12')
b += L(190, 148, 330, 196, w=4, arr=True) + L(610, 148, 470, 196, w=4, arr=True) + B(220, 200, 360, 56, MINT, 12, INK, 2) + T(400, 228, 'Compare: the same number?', 21, 700)
save('ch11-check', 11, 'A true double check', 'Two people read the order and calculate separately, without seeing the result of the other. Then they compare the numbers.', b+h_fact(272, '“Is 4.8 right?” is not a check.'), 332)
b, y = h_rows([('Baby', 'breast during the needle, skin to skin, sugar drops'), ('1 to 3 years', 'on the lap, bubbles, song'), ('3 to 8 years', 'blow it away, story, numbing cream before'), ('Older', 'breathing, music, own choice')], 58, 14, 180, 10, 20)
save('ch11-pain', 11, 'Less pain without medicine', 'Four rows. Baby: breastfeeding during the needle, skin to skin, sugar drops. One to three years: on the lap, bubbles, song. Three to eight years: blowing, story, numbing cream. Older: breathing, music, own choice.', b+h_fact(y+2, 'Two methods at each procedure, and write if it helped.'), y+62)
# 12
b, y = h_rows([('Birth', 'BCG, hepatitis B in 24 hours, polio drops where advised'), ('6, 10, 14 weeks', 'DTP + hepatitis B + Hib, polio, pneumococcus, rotavirus'), ('14 weeks +', 'injected polio vaccine, again 4 months or more later'), ('9 months', 'measles and rubella 1'), ('15 to 18 months', 'measles and rubella 2; DTP booster from 12 months'), ('4–7, 9–15 years', 'tetanus and diphtheria boosters'), ('9 to 14 years', 'HPV, girls first')], 46, 14, 190, 7, 19)
save('ch12-schedule', 12, 'Vaccines from birth to 15 years', 'Seven rows with ages and vaccines: birth, 6, 10 and 14 weeks, 14 weeks and later, 9 months, 15 to 18 months, 4 to 15 years, and 9 to 14 years.', b+T(400, y+12, 'Short form of the WHO table, December 2025. Use the schedule of your country.', 17), y+28)
b = ''
for i, (c, n, s, f) in enumerate([('#ffffff', 'Use', 'square is lighter', '#1c6e4f'), ('#d9c6ea', 'Use first', 'still lighter', '#1c6e4f'), ('#8a5cc7', 'Throw away', 'same colour', '#b83a12'), ('#4b2a80', 'Throw away', 'darker', '#b83a12')]): x = 115+i*190; b += O(x, 86, 66, '#8a5cc7', INK, 2) + B(x-30, 56, 60, 60, c, 0) + T(x, 180, n, 22, 700, f) + T(x, 208, s, 18)
save('ch12-vvm', 12, 'The vaccine vial monitor', 'Four circles with a square inside. If the square is lighter than the circle, use the vaccine. If it has the same colour or is darker, throw it away.', b, 226)
b = h_flow([('Ask', '“What worries|you most?”'), ('Listen', 'be quiet,|repeat it'), ('Permission', '“May I tell you|what I know?”'), ('One fact', 'and one|true story'), ('Open door', '“When may I|see you?”')], 14, 118, 17)
save('ch12-talk', 12, 'Five steps with a parent who doubts', 'Five steps: ask what worries most, listen and repeat, ask for permission, give one fact and one story, leave the door open.', b+h_fact(148, 'They love their child, and they are afraid.'), 208)
# 13
b, y = h_flow([('Protest', 'cries, calls, clings|“Come back!”'), ('Despair', 'quiet, sad,|does not play'), ('Detachment', 'friendly to all, does|not greet the mother')], 14, 124, 19, [MINT, H1, H2]), 150
b += h_flow([('Healthy', 'comfort; mother stays'), ('Often called good', 'hold, bring the family'), ('Most serious', 'often called settled in')], 156, 84, 18, [SOFT]*3).replace('marker-end="url(#a)"', 'stroke-opacity="0"')
save('ch13-separation', 13, 'Three stages of separation', 'Three steps. Protest: cries and calls, which is healthy. Despair: quiet and sad, often called good. Detachment: friendly to all and does not greet the mother, the most serious stage, often called settled in.', b, 254)
b, y = h_cards([('History', 'does not fit, changes,|or comes late'), ('Bruises', 'baby who cannot move;|ears, neck, back, buttocks'), ('Burns', 'sharp edge, both feet,|small round'), ('Behaviour', 'frozen look, seeks|no comfort')], 2, 104, z=19, fills=[H2, H1, H2, SOFT])
save('ch13-signs', 13, 'What makes you worry', 'Four cards: a history that does not fit, changes or comes late; bruises in a baby who cannot move or on ears, neck, back and buttocks; burns with a sharp edge; a frozen look and a child who seeks no comfort.', b+h_fact(y+2, 'You report a worry. You do not prove a crime.'), y+62)
b, y = h_cards([('Medicines', 'shown on|the syringe'), ('Environment', 'bed, net,|who helps?'), ('Treatment', 'family does it,|you watch'), ('Health', 'one sentence,|danger signs'), ('Outpatient', 'date, place,|name'), ('Diet', 'one more meal|for two weeks')], 3, 100, z=19)
save('ch13-discharge', 13, 'METHOD for going home', 'Six cards: medicines, environment, treatment, health teaching, outpatient date, diet.', b+h_fact(y+2, 'Discharge begins on the first day.'), y+62)
