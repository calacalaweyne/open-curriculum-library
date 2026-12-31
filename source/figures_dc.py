"""Original diagrams for EPI304 Communicable and Non-communicable Diseases. Loaded by figures.py. Each chapter runs in its own function, so that its helper names do not change those of other courses."""

# Chapter 1
# EPI304 chapter 1: two groups of disease
def _dc01():
    def cell(x, y, w, h, txt, fill, z=15, wt=400):
        return B(x, y, w, h, fill, 8, INK, 1.5) + T(x+w/2, y+h/2, txt, z, wt)

    # 1 comparison of the two groups
    b = T(400, 32, 'Two groups of disease differ in cause, course and control', 20, 700)
    b += B(170, 58, 300, 44, '#2b7fd9', 10) + T(320, 80, 'Communicable', 18, 700, '#fff')
    b += B(482, 58, 300, 44, '#ff7043', 10) + T(632, 80, 'Non-communicable', 18, 700, '#fff')
    rows = [('Cause', 'one agent: virus, bacterium,|parasite or its toxin', 'many risks together: tobacco,|food, inactivity, air, age'),
            ('Start', 'often sudden, after hours|to weeks of incubation', 'slow, over years,|often with no signs'),
            ('Course', 'often short: cure or death|(long in TB, HIV, hepatitis B)', 'long, often for life,|with complications'),
            ('Spread', 'from people, animals, water,|food, air or insects', 'does not pass|between people'),
            ('Control', 'break the chain: vaccines,|safe water, treat cases', 'lower risk, find early,|keep it controlled')]
    for i, (lab, a, c) in enumerate(rows):
        y = 114 + i*74
        b += B(18, y, 140, 64, NAVY, 8) + T(88, y+32, lab, 16, 700, '#fff')
        b += cell(170, y, 300, 64, a, '#e3effc')
        b += cell(482, y, 300, 64, c, '#fde6dc')
    b += B(18, 494, 764, 56, '#fff4cf', 10, '#c99a00', 2)
    b += T(400, 522, 'They meet in one person: diabetes and TB, HPV and cervical|cancer, hepatitis B and liver cancer, HIV and heart disease', 15, 600)
    save('dc01-compare', 1, 'Two groups of disease differ in cause, course and control', 'A table in two colours. Communicable diseases have one agent, a virus, bacterium, parasite or its toxin; often start suddenly after hours to weeks of incubation; are often short, ending in cure or death, but long in TB, HIV and hepatitis B; spread from people, animals, water, food, air or insects; and are controlled by breaking the chain with vaccines, safe water and treatment of cases. Non-communicable diseases have many risks together, such as tobacco, food, inactivity, polluted air and age; start slowly over years, often with no signs; last long, often for life, with complications; do not pass between people; and are controlled by lowering risk, finding them early and keeping them controlled. A yellow band says that both groups meet in one person: diabetes and TB, HPV and cervical cancer, hepatitis B and liver cancer, HIV and heart disease.', b, 566)

    # 2 levels of prevention for one infection and one NCD
    b = T(400, 30, 'Four levels of prevention for an infection and a long-lasting disease', 19, 700)
    stages = ['No risk yet', 'Exposed or at risk', 'Disease, no signs', 'Ill']
    levels = [('Primordial', '#7e57c2'), ('Primary', '#2e9e6b'), ('Secondary', '#2b7fd9'), ('Tertiary', '#e0602f')]
    b += L(30, 66, 770, 66, c=INK, w=3, arr=True)
    for i, s in enumerate(stages):
        x = 30 + i*185
        b += T(x+92, 86, s, 15, 600)
        b += B(x+4, 104, 177, 44, levels[i][1], 8) + T(x+92, 126, levels[i][0], 17, 700, '#fff')
    ex = [('Tuberculosis', ['less crowded|houses with|good air', 'BCG for babies;|preventive|treatment for|contacts', 'ask every adult|about cough;|test contacts', 'support until|treatment ends;|lung care']),
          ('High blood pressure', ['less salt in|bread; safe|places to walk', 'no tobacco;|less salt;|more activity', 'measure blood|pressure in|every adult', 'daily medicine|and checks to|prevent stroke'])]
    for j, (name, cells) in enumerate(ex):
        y0 = 170 + j*162
        b += T(34, y0+10, name, 17, 700, NAVY, 'start')
        for i, c in enumerate(cells):
            x = 30 + i*185
            b += cell(x+4, y0+24, 177, 120, c, ['#ede4f8', '#dff3e8', '#e3effc', '#fde6dc'][i])
    b += T(400, 512, 'Early treatment of an infection is secondary prevention for the patient|and primary prevention for the family, because spread stops', 15, 600)
    save('dc01-levels', 1, 'Four levels of prevention for an infection and a long-lasting disease', 'An arrow runs through four stages: no risk yet, exposed or at risk, disease with no signs, and ill. Under them stand primordial, primary, secondary and tertiary prevention. For tuberculosis: less crowded houses with good air; BCG for babies and preventive treatment for contacts; asking every adult about cough and testing contacts; and support until treatment ends, with care of the lungs. For high blood pressure: less salt in bread and safe places to walk; no tobacco, less salt and more activity; measuring blood pressure in every adult; and daily medicine and checks to prevent stroke. A note says that early treatment of an infection is secondary prevention for the patient and primary prevention for the family, because spread stops.', b, 548)

_dc01()

# Chapter 2
# EPI304 chapter 2: how infections spread and are stopped
def _dc02():
    # 1 the chain of infection with the action that breaks each link
    b = T(400, 30, 'Break one link of the chain and spread stops', 21, 700)
    links = [('1  Agent', 'germ or its toxin', 'treat cases fully'),
             ('2  Reservoir', 'people, animals,|water, soil', 'find cases and|carriers; safe water'),
             ('3  Way out', 'cough, stool,|blood, skin', 'cough hygiene,|latrines'),
             ('4  Route', 'air, hands, water,|food, insects', 'ventilation, hand-|washing, bed nets'),
             ('5  Way in', 'lungs, mouth,|broken skin', 'masks, cooked food,|wound care'),
             ('6  Susceptible host', 'a person with|no immunity', 'vaccines, nutrition,|preventive medicine')]
    pos = [(30, 62), (290, 62), (550, 62), (550, 316), (290, 316), (30, 316)]
    cols = ['#d6e9fb', '#dff3e8', '#fff4cf', '#fde6dc', '#ede4f8', '#e3effc']
    for (name, what, brk), (x, y), c in zip(links, pos, cols):
        b += B(x, y, 220, 150, c, 12, INK, 2)
        b += T(x+110, y+24, name, 17, 700, NAVY)
        b += T(x+110, y+66, what, 15, 400)
        b += B(x+12, y+98, 196, 42, '#fff', 8, HOT, 2) + T(x+110, y+119, brk, 15, 600, '#b53c12')
    b += L(252, 137, 286, 137, arr=True) + L(512, 137, 546, 137, arr=True)
    b += L(660, 214, 660, 310, arr=True)
    b += L(548, 391, 514, 391, arr=True) + L(288, 391, 254, 391, arr=True)
    b += L(140, 314, 140, 218, arr=True)
    b += B(250, 236, 300, 56, NAVY, 28) + T(400, 264, 'Which link is easiest|to break for this disease?', 15, 700, '#fff')
    save('dc02-chain', 2, 'Break one link of the chain and spread stops', 'Six boxes in a ring joined by arrows. 1, agent, the germ or its toxin: treat cases fully. 2, reservoir, people, animals, water or soil: find cases and carriers and make water safe. 3, way out, cough, stool, blood or skin: cough hygiene and latrines. 4, route, air, hands, water, food or insects: ventilation, handwashing and bed nets. 5, way in, lungs, mouth or broken skin: masks, cooked food and wound care. 6, susceptible host, a person with no immunity: vaccines, nutrition and preventive medicine. In the centre: which link is easiest to break for this disease?', b, 486)

    # 2 measles timeline: incubation, infectious period, protecting a contact
    b = T(400, 30, 'Measles spreads before the rash: protect contacts fast', 20, 700)
    x0, d = 60, 22
    def X(day): return x0 + day*d
    b += L(X(0), 80, X(30), 80, w=2)
    for day in range(0, 31, 2):
        b += L(X(day), 74, X(day), 86, w=2) + T(X(day), 102, str(day), 15)
    b += T(X(15), 126, 'days after the child was infected at the funeral', 15, 600, NAVY)
    # child's course
    b += T(36, 160, 'Fatou', 16, 700, NAVY, 'start')
    b += B(X(0), 172, X(10)-X(0), 44, '#e3effc', 6, INK, 1.5) + T((X(0)+X(10))/2, 194, 'incubation: no signs', 15)
    b += B(X(10), 172, X(14)-X(10), 44, SUN, 6, INK, 1.5) + T((X(10)+X(14))/2, 194, 'fever,|red eyes', 15)
    b += B(X(14), 172, X(19)-X(14), 44, '#ff9b7a', 6, INK, 1.5) + T((X(14)+X(19))/2, 194, 'rash', 15, 700)
    b += B(X(10), 228, X(18)-X(10), 36, HOT, 6) + T((X(10)+X(18))/2, 246, 'infectious', 16, 700, '#fff')
    b += T(X(18)+8, 238, '4 days before to 4 days', 15, 600, '#b53c12', 'start') + T(X(18)+8, 258, 'after the rash: isolate', 15, 600, '#b53c12', 'start')
    # contact
    b += T(36, 300, 'Alhassane, exposed in the waiting room on day 14', 16, 700, NAVY, 'start')
    b += O(X(14), 330, 9, NAVY)
    b += B(X(14), 346, X(17)-X(14), 40, MINT, 6, INK, 1.5) + T((X(14)+X(17))/2, 366, 'vaccine', 15, 700)
    b += T(X(17)+8, 366, 'within 72 hours', 15, 600, NAVY, 'start')
    b += B(X(14), 396, X(20)-X(14), 40, '#c9e6f5', 6, INK, 1.5) + T((X(14)+X(20))/2, 416, 'immunoglobulin', 15, 400)
    b += T(X(20)+8, 416, 'within 6 days', 15, 600, NAVY, 'start')
    b += L(X(14), 462, X(28), 462, c=NAVY, w=3, dash='6 6', arr=True)
    b += T((X(14)+X(28))/2, 484, 'watch for fever and rash for 14 days', 15, 600)
    b += T(400, 520, 'Source: WHO measles fact sheet, 2026; CDC, 2026. Follow your national guideline', 15, 400, '#4a5d73')
    save('dc02-periods', 2, 'Measles spreads before the rash: protect contacts fast', 'A timeline in days after a child was infected at a funeral. Fatou has no signs during incubation until about day 10, then fever and red eyes, and a rash from day 14. She is infectious from 4 days before to 4 days after the rash starts, about day 10 to day 18, and is isolated until then. Her brother Alhassane is exposed in the waiting room on day 14. Measles vaccine within 72 hours, or immunoglobulin within 6 days, can protect him, and he is watched for fever and rash for 14 days. Sources: WHO measles fact sheet, 2026, and CDC, 2026.', b, 540)

_dc02()

# Chapter 3
# EPI304 chapter 3: diseases from water and food
def _dc03():
    # 1 incubation periods on one scale of days
    b = T(400, 30, 'The incubation period points to when the source was met', 20, 700)
    x0, d = 190, 8
    def X(day): return x0 + day*d
    b += L(X(0), 72, X(70), 72, w=2)
    for day in range(0, 71, 10):
        b += L(X(day), 66, X(day), 78, w=2) + T(X(day), 96, str(day), 15)
    b += T(X(35), 120, 'days from swallowing the germ to the first signs', 15, 600, NAVY)
    rows = [('Cholera', 0.5, 5, '12 hours to 5 days', '#2b7fd9'),
            ('Typhoid', 6, 30, '6 to 30 days', '#e0602f'),
            ('Hepatitis A', 14, 28, 'usually 14 to 28 days', '#2e9e6b'),
            ('Hepatitis E', 14, 70, '2 to 10 weeks', '#7e57c2')]
    for i, (name, a, c, txt, col) in enumerate(rows):
        y = 146 + i*66
        b += T(170, y+20, name, 16, 700, INK, 'end')
        b += B(X(a), y, X(c)-X(a), 40, col, 6)
        if c < 40:
            b += T(X(c)+10, y+20, txt, 15, 600, INK, 'start')
        else:
            b += T((X(a)+X(c))/2, y+20, txt, 15, 700, '#fff')
    b += B(30, 418, 740, 92, '#fff4cf', 10, '#c99a00', 2)
    b += T(400, 446, 'Soil worms: eggs in stool need about 3 weeks in warm, moist soil', 15, 600)
    b += T(400, 478, 'Cholera today: look at water and food of the last few days.|Hepatitis E today: look at water drunk weeks ago.', 15, 400)
    save('dc03-incubation', 3, 'The incubation period points to when the source was met', 'Bars on one scale from 0 to 70 days show how long after swallowing the germ the first signs appear: cholera 12 hours to 5 days; typhoid 6 to 30 days; hepatitis A usually 14 to 28 days; hepatitis E 2 to 10 weeks. A note says that soil worm eggs need about 3 weeks in warm, moist soil before they can infect. For cholera today, look at the water and food of the last few days; for hepatitis E today, look at water drunk weeks ago. Sources: WHO fact sheets.', b, 526)

    # 2 the three rehydration plans
    b = T(400, 30, 'Classify the dehydration, then choose the plan', 21, 700)
    b += B(150, 54, 500, 60, NAVY, 12) + T(400, 84, 'Look and feel: alertness, eyes, thirst, skin pinch', 16, 700, '#fff')
    plans = [('No dehydration', 'fewer than two signs', 'Plan A: at home', ['after each loose stool:', 'under 2 years 50-100 mL,', '2 years and over 100-200 mL;', 'zinc 10-14 days; feed;', 'return if danger signs'], '#dff3e8', '#2e9e6b'),
             ('Some dehydration', 'restless, sunken eyes,|drinks eagerly, slow pinch', 'Plan B: at the centre', ['ORS 75 mL per kg', 'in 4 hours, by cup', 'and spoon, small sips;', 'reassess after 4 hours', ''], '#fff4cf', '#c99a00'),
             ('Severe dehydration', 'lethargic, cannot drink,|very slow pinch', 'Plan C: now', ['Ringer\'s lactate 100 mL/kg:', 'under 12 months 30 in 1 h,', 'then 70 in 5 h; older 30', 'in 30 min, then 70 in 2.5 h;', 'ORS once able to drink'], '#fde6dc', '#e0602f')]
    for i, (h, sg, pl, lines, fill, col) in enumerate(plans):
        x = 22 + i*258
        b += L(400, 114, x+122, 140, c=INK, w=2, arr=True)
        b += B(x, 144, 244, 92, col, 10) + T(x+122, 166, h, 17, 700, '#fff') + T(x+122, 208, sg, 15, 400, '#fff')
        b += B(x, 246, 244, 194, fill, 10, col, 2) + T(x+122, 272, pl, 17, 700)
        for j, ln in enumerate(lines):
            b += T(x+122, 304+j*26, ln, 15)
    b += B(22, 454, 760, 62, '#e3effc', 10, SKY, 2)
    b += T(400, 485, 'Inés, 12 kg, some dehydration: 12 x 75 = 900 mL of ORS in 4 hours, about 225 mL each hour', 15, 700)
    b += T(400, 540, 'WHO plans (Pocket book, 2013). Not for severe acute malnutrition. Follow your hospital\'s protocol', 15, 400, '#4a5d73')
    save('dc03-plans', 3, 'Classify the dehydration, then choose the plan', 'Look and feel for alertness, eyes, thirst and skin pinch. No dehydration, fewer than two signs: plan A at home, after each loose stool 50 to 100 mL under 2 years and 100 to 200 mL from 2 years, zinc for 10 to 14 days, feeding, and return if danger signs. Some dehydration, restless, sunken eyes, drinks eagerly, slow skin pinch: plan B at the centre, ORS 75 mL per kg in 4 hours by cup and spoon in small sips, reassess after 4 hours. Severe dehydration, lethargic, cannot drink, very slow skin pinch: plan C now, Ringer\'s lactate 100 mL per kg; under 12 months 30 mL/kg in 1 hour then 70 in 5 hours; older 30 in 30 minutes then 70 in 2.5 hours; ORS once able to drink. Example: Inés, 12 kg, some dehydration, 12 times 75 is 900 mL of ORS in 4 hours, about 225 mL each hour. WHO plans; not for severe acute malnutrition; follow your hospital protocol.', b, 560)

_dc03()

# Chapter 4
# EPI304 chapter 4: diseases through the air
def _dc04():
    def box(x, y, w, h, txt, fill, col=INK, z=15, wt=400, tc=INK):
        return B(x, y, w, h, fill, 10, col, 2) + T(x+w/2, y+h/2, txt, z, wt, tc)

    # 1 tracing the household contacts of a person with TB
    b = T(400, 30, 'Check every household contact of a person with TB', 20, 700)
    b += box(250, 52, 300, 50, 'Person with TB of the lungs', NAVY, NAVY, 16, 700, '#fff')
    b += L(400, 102, 400, 124, arr=True)
    b += box(170, 128, 460, 56, 'List every contact by age;|visit or invite them within days', '#e3effc', SKY)
    b += L(400, 184, 400, 206, arr=True)
    b += box(150, 210, 500, 64, 'Any symptom? Cough, fever, night sweats,|weight loss, or poor growth in a child', SUN, '#c99a00', 15, 600)
    b += L(250, 274, 170, 312, arr=True) + T(190, 288, 'yes', 15, 700, '#b53c12', 'end')
    b += L(550, 274, 630, 312, arr=True) + T(610, 288, 'no', 15, 700, '#2e7d4f', 'start')
    b += box(30, 316, 280, 60, 'Test: rapid molecular test,|X-ray or clinician by protocol', '#fde6dc', HOT)
    b += L(170, 376, 170, 398, arr=True)
    b += box(30, 402, 280, 60, 'TB found: treat and|support every dose', HOT, HOT, 15, 700, '#fff')
    b += L(310, 346, 456, 422, c='#2e7d4f', w=2, dash='6 6', arr=True) + T(392, 368, 'no TB', 15, 600, '#2e7d4f')
    b += box(460, 316, 310, 146, 'TB preventive treatment|by the national guideline.|First: children under 5|and people living with HIV', MINT, '#2e7d4f', 15, 600)
    b += L(170, 462, 170, 484, arr=True) + L(615, 462, 615, 484, arr=True)
    b += box(30, 488, 740, 50, 'Follow up everyone and record the results on the contact form', '#ede4f8', '#7e57c2', 15, 700)
    save('dc04-contacts', 4, 'Check every household contact of a person with TB', 'A flow chart. A person has TB of the lungs. List every contact by age and visit or invite them within days. Ask each about symptoms: cough, fever, night sweats, weight loss, or poor growth in a child. Yes: test with a rapid molecular test, X-ray or clinician by protocol; if TB is found, treat and support every dose; if not, go to preventive treatment. No: offer TB preventive treatment by the national guideline, first to children under 5 and people living with HIV. Follow up everyone and record the results on the contact form.', b, 556)

    # 2 ventilation in a waiting room
    b = T(400, 30, 'Let the air cross the room and carry the germs out', 20, 700)
    def room(x, title, good):
        s = T(x+175, 70, title, 17, 700, '#b53c12' if not good else '#2e7d4f')
        s += B(x, 90, 350, 260, '#f7f9fc', 4, INK, 4)
        if good:
            s += B(x-6, 170, 12, 100, '#bfe6d6', 2) + B(x+344, 170, 12, 100, '#bfe6d6', 2)
            for yy in (190, 220, 250):
                s += L(x+20, yy, x+330, yy, c=SKY, w=3, arr=True)
            s += O(x+60, 124, 16, NAVY) + T(x+110, 124, 'nurse', 15, 600, NAVY, 'start')
            s += O(x+300, 300, 16, HOT) + T(x+225, 300, 'coughing|patient, masked', 15, 600, '#b53c12')
            s += O(x+90, 300, 12, '#9fb3c8') + O(x+130, 300, 12, '#9fb3c8')
            s += T(x+175, 378, 'windows open on opposite walls', 15, 600)
        else:
            s += B(x-6, 200, 12, 50, '#9fb3c8', 2)
            for (cx, cy) in [(120, 150), (170, 200), (220, 160), (260, 240), (150, 270), (230, 300), (300, 190), (90, 230)]:
                s += O(x+cx, cy, 7, '#ffb39b')
            for i, cx in enumerate((80, 140, 200, 260)):
                s += O(x+cx, 320, 12, '#9fb3c8' if i != 2 else HOT)
            s += T(x+175, 378, 'small closed window: germs stay', 15, 600)
        return s
    b += room(30, 'Poor: closed and crowded', False)
    b += room(420, 'Better: cross-ventilation', True)
    tips = ['Wait outside under a shade', 'Seat coughing patients near the open window', 'Air flows from the nurse to the patient and out', 'Fast-track coughing patients; masks; cough hygiene']
    b += B(30, 400, 740, 132, '#fff4cf', 10, '#c99a00', 2)
    for i, t in enumerate(tips):
        b += T(60, 426+i*28, '- ' + t, 15, 600, INK, 'start')
    b += T(400, 556, 'WHO (2009): at least 60 L/s per patient in wards and outpatient areas, 160 L/s in airborne rooms', 15, 400, '#4a5d73')
    save('dc04-air', 4, 'Let the air cross the room and carry the germs out', 'Two waiting rooms seen from above. Poor: a crowded room with one small closed window, where particles from a coughing patient stay in the air. Better: windows open on opposite walls, so air crosses the room from the nurse towards a masked coughing patient seated near the far window and out. Tips: wait outside under a shade; seat coughing patients near the open window; let air flow from the nurse to the patient and out; fast-track coughing patients, give masks and teach cough hygiene. WHO, 2009: at least 60 litres a second per patient in wards and outpatient areas, and 160 in rooms for airborne precautions.', b, 574)

_dc04()

# Chapter 5
# EPI304 chapter 5: diseases from insects and animals
def _dc05():
    def box(x, y, w, h, fill, text, z=15, wt=400, stroke=INK, col=INK):
        return B(x, y, w, h, fill, 10, stroke, 2) + T(x + w/2, y + h/2, text, z, wt, col)

    # 1. five routes from insects and animals to people
    b = T(400, 30, 'Each disease has a link you can break', 21, 700)
    b += T(125, 66, 'Where it comes from', 15, 700, NAVY) + T(370, 66, 'Disease', 15, 700, NAVY) + T(645, 66, 'Break the chain', 15, 700, NAVY)
    rows = [('Anopheles mosquito|bites dusk to dawn', 'Malaria', 'Nets, spraying,|test and treat', '#d9e8fb'),
            ('Aedes mosquito|bites in the day', 'Dengue', 'Empty and clean water|containers every week', '#e3f4ec'),
            ('Sandfly|bites at night', 'Leishmaniasis', 'Early test and treatment,|nets, spraying', '#fff1c7'),
            ('Dog saliva|bite, scratch, lick', 'Rabies', 'Wash 15 minutes, vaccine;|vaccinate dogs', '#fde2dc'),
            ('Goat, sheep, cow|raw milk, birth fluids', 'Brucellosis', 'Boil milk, gloves|at animal births', '#efe3f7')]
    for i, (src, dis, brk, f) in enumerate(rows):
        y = 84 + i*78
        b += box(20, y, 210, 64, f, src, 15, 600)
        b += L(232, y+32, 284, y+32, arr=True)
        b += box(290, y+8, 160, 48, NAVY, dis, 16, 700, NAVY, '#fff')
        b += L(452, y+32, 504, y+32, arr=True)
        b += box(510, y, 270, 64, '#ffffff', brk, 15, 600, HOT)
    save('dc05-routes', 5, 'Each disease has a link you can break', 'Five rows. Malaria comes from the Anopheles mosquito, which bites from dusk to dawn; nets, spraying and test-and-treat break the chain. Dengue comes from the Aedes mosquito, which bites in the day; emptying and cleaning water containers every week breaks it. Leishmaniasis comes from the sandfly, which bites at night; early test and treatment, nets and spraying break it. Rabies comes from dog saliva by a bite, scratch or lick; washing the wound for 15 minutes, vaccine, and vaccinating dogs break it. Brucellosis comes from goats, sheep and cows through raw milk and birth fluids; boiling milk and gloves at animal births break it.', b, 486)

    # 2. fever in a malaria area: test before treat
    b = T(400, 30, 'Test every fever before you treat for malaria', 21, 700)
    b += box(270, 54, 260, 50, SOFT, 'Fever in a malaria area', 16, 700, NAVY)
    b += L(400, 106, 400, 134, arr=True)
    b += box(270, 140, 260, 56, SUN, 'Any danger sign?', 16, 700)
    b += L(532, 168, 572, 168, arr=True) + T(552, 152, 'Yes', 15, 700, '#b53c12')
    b += box(580, 122, 200, 92, '#fde2dc', 'Severe malaria:|first treatment by|protocol, refer now', 15, 700, HOT)
    b += L(400, 198, 400, 238, arr=True) + T(420, 218, 'No', 15, 700, NAVY, 'start')
    b += box(250, 244, 300, 56, MINT, 'Rapid test or microscopy', 16, 700, NAVY)
    b += L(330, 302, 200, 352, arr=True) + L(470, 302, 600, 352, arr=True)
    b += T(232, 318, 'Positive', 15, 700, NAVY) + T(568, 318, 'Negative', 15, 700, NAVY)
    b += box(30, 358, 340, 112, '#e3f4ec', 'Uncomplicated malaria:|ACT by national guideline,|every dose, danger signs,|a net for the child', 15, 600, NAVY)
    b += box(430, 358, 340, 112, '#fff7e0', 'Not malaria today:|no malaria medicine; look|for pneumonia, typhoid,|dengue, urine infection', 15, 600, HOT)
    save('dc05-fever', 5, 'Test every fever before you treat for malaria', 'A flow chart. Fever in a malaria area: first look for any danger sign. If yes, it is severe malaria: give the first treatment by protocol and refer now. If no, do a rapid test or microscopy. If positive, it is uncomplicated malaria: treat with an artemisinin-based combination by the national guideline, teach the family to give every dose and the danger signs, and give a net for the child. If negative, it is not malaria today: give no malaria medicine and look for pneumonia, typhoid, dengue or urine infection.', b, 490)

    # 3. the course of dengue
    b = T(400, 30, 'In dengue, danger comes as the fever falls', 21, 700)
    x0, dx = 90, 66
    def X(d): return x0 + d*dx
    b += B(X(4.6), 52, X(6.6)-X(4.6), 176, '#fde2dc', 6)
    b += T((X(4.6)+X(6.6))/2, 74, 'Critical phase|24 to 48 hours', 15, 700, '#b53c12')
    def Y(c): return 210 - (c-37)*36
    pts = [(0, 37), (0.5, 39.8), (1.5, 40), (2.5, 39.6), (3.5, 39.9), (4.3, 39.4), (4.9, 37.6), (5.4, 37), (10, 37)]
    flat = []
    for d, c in pts: flat += [X(d), Y(c)]
    b += L(*flat, c=HOT, w=5)
    b += T(X(2), Y(40)-16, 'High fever 2 to 7 days', 15, 700, '#b53c12')
    b += L(X(0), 222, X(10), 222, c=INK, w=2)
    for d in range(1, 11):
        b += L(X(d), 218, X(d), 226, c=INK, w=2) + T(X(d)-dx/2, 240, str(d), 15, 400)
    b += T(X(10), 262, 'days of illness', 15, 400, INK, 'end')
    ph = [(20, 'Fever phase', 'paracetamol, fluids,|no ibuprofen or aspirin', SOFT),
          (280, 'Critical phase', 'watch for warning signs;|refer at once', '#fde2dc'),
          (540, 'Recovery', 'appetite returns;|fluid goes back', MINT)]
    for x, h, s, f in ph:
        b += B(x, 280, 240, 92, f, 10, INK, 2) + T(x+120, 302, h, 16, 700) + T(x+120, 344, s, 15, 400)
    b += B(20, 388, 760, 92, '#fff7e0', 10, HOT, 2)
    b += T(400, 410, 'Warning signs (WHO, 2009)', 16, 700, '#b53c12')
    b += T(400, 452, 'belly pain, vomiting that does not stop, bleeding gums or nose,|fluid in belly or chest, restless or drowsy, large liver', 15, 600)
    save('dc05-dengue', 5, 'In dengue, danger comes as the fever falls', 'A line shows high fever from day 1 to about day 4 or 5 of the illness, then it falls to normal. The time just after the fever falls is shaded as the critical phase, lasting 24 to 48 hours. Below, three boxes: in the fever phase give paracetamol and fluids, and no ibuprofen or aspirin; in the critical phase watch for warning signs and refer at once; in recovery the appetite returns and the fluid goes back into the vessels. The warning signs from WHO 2009 are belly pain, vomiting that does not stop, bleeding gums or nose, fluid in the belly or chest, being restless or drowsy, and a large liver.', b, 500)

_dc05()

# Chapter 6
# EPI304 chapter 6: HIV, hepatitis B and C, and sexually transmitted infections
def _dc06():
    # 1. the 95-95-95 cascade, as a share of all people living with HIV
    b = T(400, 30, 'The biggest gaps are in testing and treatment', 21, 700)
    b += B(150, 54, 26, 20, '#ffffff', 4, NAVY, 2) + T(184, 64, 'Target if 95-95-95 is met', 15, 600, INK, 'start')
    b += B(450, 54, 26, 20, SKY, 4) + T(484, 64, 'Reached in 2025 (UNAIDS)', 15, 600, INK, 'start')
    base, k = 400, 2.9
    b += L(80, base, 770, base, c=INK, w=2)
    for v in (25, 50, 75, 100):
        y = base - v*k
        b += L(80, y, 770, y, c='#d5dde6', w=1) + T(72, y, f'{v}%', 15, 400, INK, 'end')
    groups = [('Know their status', 95, 88), ('On treatment', 90, 78), ('Virus suppressed', 86, 74)]
    for i, (name, tg, got) in enumerate(groups):
        cx = 200 + i*220
        b += B(cx-74, base - tg*k, 68, tg*k, '#ffffff', 4, NAVY, 2) + T(cx-40, base - tg*k - 14, f'{tg}%', 15, 700, NAVY)
        b += B(cx+6, base - got*k, 68, got*k, SKY, 4) + T(cx+40, base - got*k - 14, f'{got}%', 15, 700, NAVY)
        b += T(cx, base + 24, name, 16, 700)
    b += B(40, 440, 720, 58, '#fff7e0', 10, HOT, 2)
    b += T(400, 469, 'Share of ALL people with HIV. Target: 95% × 95% × 95% = 86%.|2025: 88% know, 89% of them treated, 95% of those suppressed = 74%', 15, 600)
    save('dc06-cascade', 6, 'The biggest gaps are in testing and treatment', 'Paired bars show the share of all people living with HIV at each step, the target if 95-95-95 is met against what was reached in 2025 by UNAIDS data. Know their status: target 95 percent, reached 88 percent. On treatment: target 90 percent, reached 78 percent. Virus suppressed: target 86 percent, reached 74 percent. A note explains that 95 times 95 times 95 percent gives 86 percent, and that in 2025, 88 percent knew, 89 percent of them were treated and 95 percent of those were suppressed, which gives 74 percent.', b, 516)

    # 2. triple elimination across pregnancy
    b = T(400, 30, 'One antenatal visit, three tests, three protected babies', 21, 700)
    cols = [('First visit', 170), ('During pregnancy', 380), ('Birth and baby', 590)]
    for s, x in cols:
        b += B(x, 52, 200, 40, NAVY, 8) + T(x+100, 72, s, 16, 700, '#fff')
    rows = [('HIV', SOFT, ['Test every woman;|ART at once|if positive', 'ART every day;|viral load|by schedule', 'Baby: preventive|medicine; virus test|at birth or 6 weeks']),
            ('Syphilis', '#fff1c7', ['Test every woman;|treat the|same day', 'Treat partners;|retest by|protocol', 'Check the baby;|treat if the mother|was treated late']),
            ('Hepatitis B', MINT, ['Test every|woman|(HBsAg)', 'High viral load:|antiviral by|guideline', 'Birth dose|within 24 hours,|then the series'])]
    for j, (name, f, cells) in enumerate(rows):
        y = 104 + j*112
        b += B(20, y, 140, 96, f, 10, INK, 2) + T(90, y+48, name, 17, 700)
        for i, c in enumerate(cells):
            x = cols[i][1]
            b += B(x, y, 200, 96, '#ffffff', 10, INK, 2) + T(x+100, y+48, c, 15, 400)
            if i < 2:
                b += L(x+200, y+48, x+208, y+48, c=INK, w=2)
    b += B(20, 446, 770, 50, '#fde2dc', 10, HOT, 2)
    b += T(405, 471, 'WHO targets: HIV and syphilis 95% tested and treated; birth dose 90%', 16, 700)
    save('dc06-triple', 6, 'One antenatal visit, three tests, three protected babies', 'A grid with three rows, HIV, syphilis and hepatitis B, and three columns, first visit, during pregnancy, and birth and baby. HIV: test every woman and start ART at once if positive; take ART every day with viral load by schedule; the baby receives preventive medicine and a virus test at birth or 6 weeks. Syphilis: test every woman and treat the same day; treat partners and retest by protocol; check the baby and treat if the mother was treated late. Hepatitis B: test every woman for HBsAg; if the viral load is high, an antiviral by guideline; birth dose within 24 hours, then the series. A banner gives the WHO validation targets: for HIV and syphilis 95 percent of women tested and treated, and hepatitis B birth dose 90 percent.', b, 514)

_dc06()

# Chapter 7
# EPI304 chapter 7: outbreaks
def _dc07():
    # 1. from a signal to an alert, and the 7-1-7 targets
    b = T(400, 30, 'A signal becomes an alert only after it is checked', 21, 700)
    src = ['Clinic|register', 'Community|health worker', 'Teacher or|faith leader', 'Pharmacist|or shop', 'Veterinary|worker', 'Radio or|a phone call']
    for i, s in enumerate(src):
        x = 21 + i*128
        b += B(x, 56, 118, 56, '#f4f8fd', 10, NAVY, 1.5) + T(x+59, 84, s, 15, 600)
        b += L(x+59, 112, x+59, 132, c=NAVY, w=2)
    b += L(80, 132, 720, 132, c=NAVY, w=2) + L(88, 132, 88, 150, c=NAVY, w=2, arr=True)
    steps = [('Signal', 'raw report', SUN), ('Triage', 'health? new?', SOFT), ('Verify', 'is it true?', SOFT), ('Assess risk', 'how serious?', SOFT), ('Alert and', 'respond', '#fde2dc')]
    for i, (h, s, f) in enumerate(steps):
        x = 20 + i*156
        b += B(x, 154, 136, 76, f, 10, INK, 2) + T(x+68, 180, h, 16, 700) + T(x+68, 208, s, 15, 400)
        if i < 4:
            b += L(x+137, 192, x+153, 192, c=INK, w=2, arr=True)
    b += T(88, 254, 'not yet checked', 15, 600, '#8a5a00')
    b += T(712, 254, 'verified: act now', 15, 700, '#b53c12')
    b += T(400, 300, 'Speed targets (WHO, 7-1-7)', 17, 700, NAVY)
    x0, u = 40, 48
    segs = [(7, 'Detect within 7 days|of the start', SKY), (1, '', SUN), (7, 'Respond within 7 days|of notification', MINT)]
    x = x0
    for d, s, f in segs:
        w = d*u
        b += B(x, 318, w, 70, f, 6, INK, 1.5)
        if s:
            b += T(x+w/2, 353, s, 15, 700, '#fff' if f == SKY else INK)
        x += w
    b += T(x0+7*u+u/2, 353, '1', 16, 700)
    b += L(x0+7*u+u/2, 392, x0+7*u+u/2, 418, c=INK, w=2)
    b += T(x0+7*u+u/2, 436, 'Notify the district within 1 day of detection', 15, 700)
    save('dc07-signal', 7, 'A signal becomes an alert only after it is checked', 'Six sources of signals sit at the top: the clinic register, a community health worker, a teacher or faith leader, a pharmacist or shop, a veterinary worker, and the radio or a phone call. Below, five steps in a row: signal, a raw report not yet checked; triage, is it about health and is it new; verify, is it true; assess the risk, how serious is it; and alert and respond, verified so act now. At the bottom, the WHO 7-1-7 speed targets: detect within 7 days of the start, notify the district within 1 day of detection, and respond within 7 days of notification.', b, 456)

    # 2. a weekly chart with baseline and alert threshold
    b = T(400, 30, 'Above the alert line: report today and investigate', 21, 700)
    base, k = 400, 6
    b += L(90, base, 760, base, c=INK, w=2)
    for v in (10, 20, 30, 40, 50):
        y = base - v*k
        b += L(90, y, 760, y, c='#d5dde6', w=1) + T(80, y, str(v), 15, 400, INK, 'end')
    b += T(80, 78, 'cases', 15, 400, INK, 'end')
    weeks = [18, 21, 20, 24, 22, 41]
    for i, v in enumerate(weeks):
        x = 120 + i*104
        f = HOT if i == 5 else (SKY if i >= 2 else '#9fc3ea')
        b += B(x, base - v*k, 64, v*k, f, 4) + T(x+32, base - 20, str(v), 16, 700, NAVY if i < 2 else '#fff')
        b += T(x+32, base + 22, f'Week {i+1}', 15, 600)
    yb, ya = base - 22*k, base - 33*k
    b += L(90, yb, 760, yb, c=NAVY, w=3, dash='8 6') + L(90, ya, 760, ya, c='#b53c12', w=3, dash='8 6')
    b += L(110, 66, 150, 66, c='#b53c12', w=3, dash='8 6') + T(158, 66, 'Alert: 1.5 × 22 = 33 cases', 15, 700, '#b53c12', 'start')
    b += L(430, 66, 470, 66, c=NAVY, w=3, dash='8 6') + T(478, 66, 'Baseline: mean of weeks 3 to 5 = 22', 15, 700, NAVY, 'start')
    b += B(40, 436, 720, 50, '#fff7e0', 10, HOT, 2) + T(400, 461, 'Baseline (20 + 24 + 22) ÷ 3 = 22.  Week 6 has 41 cases: above 33, so act', 15, 700)
    save('dc07-threshold', 7, 'Above the alert line: report today and investigate', 'A bar chart of weekly cases of acute watery diarrhoea in a camp: week 1, 18; week 2, 21; week 3, 20; week 4, 24; week 5, 22; week 6, 41. A dashed line shows the baseline, the mean of weeks 3 to 5, at 22 cases, and a higher dashed line shows the alert threshold at 1.5 times 22, which is 33 cases. Week 6, with 41 cases, is above the alert line, so the health post reports today and investigates.', b, 500)

_dc07()

# Chapter 8
def _dc08():
    # EPI304 chapter 8: risk factors of non-communicable disease
    def bx(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'):
        return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)

    # 1. from risk factors to disease
    b = T(400, 30, 'From risk factors to disease', 21, 700)
    b += T(130, 70, 'Risk factors', 17, 700, NAVY) + T(400, 70, 'Changes in the body', 17, 700, NAVY) + T(670, 70, 'Diseases', 17, 700, NAVY)
    left = ['Tobacco', 'Harmful use of alcohol', 'Unhealthy food', 'Too little activity', 'Polluted air']
    for i, s in enumerate(left):
        b += bx(20, 88 + i*62, 220, 50, s, SUN, 16)
    mid = ['High blood pressure', 'High blood glucose', 'Overweight', 'Abnormal blood fats']
    for i, s in enumerate(mid):
        b += bx(290, 132 + i*68, 220, 54, s, '#ffd2bf', 16)
    right = [('Heart attack,|stroke', '20 million'), ('Cancers', 'nearly 10 million'), ('Chronic lung|disease', '4.5 million'), ('Diabetes and its|kidney disease', '2.4 million')]
    for i, (s, n) in enumerate(right):
        y = 96 + i*76
        b += B(560, y, 220, 64, HOT, 10) + T(625, y+32, s, 15, 700, '#fff') + T(735, y+32, n.replace(' ', '|', 1) if n.startswith('nearly') else n.replace(' ', '|'), 15, 400, '#fff')
    b += L(246, 266, 282, 266, c=NAVY, w=5, arr=True) + L(516, 266, 552, 266, c=NAVY, w=5, arr=True)
    b += L(246, 113, 552, 113, c='#7a8ea6', w=2, dash='6 6', arr=True)
    b += T(400, 98, 'some also directly', 15, 600, '#3d5875')
    b += B(20, 410, 760, 50, '#e6ebf1', 10) + T(400, 435, 'Behind them: poverty, ageing, fast-growing towns, cheap sweet and salty food, advertising', 15, 600, NAVY)
    b += T(400, 484, 'Deaths in 2023. Source: WHO, Noncommunicable diseases fact sheet, 2026', 15, 400, '#3d5875')
    save('dc08-chain', 8, 'From risk factors to disease', 'Three columns joined by arrows. Five risk factors on the left: tobacco, harmful use of alcohol, unhealthy food, too little activity and polluted air. They lead to changes in the body in the middle: high blood pressure, high blood glucose, overweight and abnormal blood fats, and some lead to disease directly. On the right are the four main diseases with deaths in 2023: heart attack and stroke 20 million, cancers nearly 10 million, chronic lung disease 4.5 million, diabetes and its kidney disease 2.4 million. A band below says that poverty, ageing, fast-growing towns, cheap sweet and salty food and advertising lie behind them.', b, 500)

    # 2. the AUDIT-C score card
    b = T(400, 28, 'Score the AUDIT-C: three questions, 0 to 12 points', 21, 700)
    qs = [('1. How often do you have a drink containing alcohol?',
           ['Never', 'Monthly|or less', '2 to 4 times|a month', '2 to 3 times|a week', '4 or more|times a week'], 2),
          ('2. How many drinks on a typical day when you drink?',
           ['1 or 2', '3 or 4', '5 or 6', '7 to 9', '10 or more'], 3),
          ('3. How often six or more drinks on one occasion?',
           ['Never', 'Less than|monthly', 'Monthly', 'Weekly', 'Daily or|almost daily'], 3)]
    for r, (q, opts, pick) in enumerate(qs):
        y = 60 + r*118
        b += T(30, y+12, q, 16, 700, INK, 'start')
        for i, o in enumerate(opts):
            x = 30 + i*150
            f = HOT if i == pick else SOFT
            c = '#fff' if i == pick else INK
            b += B(x, y+30, 140, 74, f, 10, NAVY if i == pick else 'none', 2)
            b += T(x+70, y+52, o, 15, 600, c) if '|' in o else T(x+70, y+56, o, 15, 600, c)
            b += T(x+70, y+92, f'{i} point' + ('' if i == 1 else 's'), 15, 700, c)
    b += bx(30, 420, 360, 64, "Mr. Huamán (orange): 2 + 3 + 3 = 8|risky drinking", '#ffe3d6', 16, 700)
    b += bx(410, 420, 360, 64, 'Positive: men 4 or more,|women 3 or more', MINT, 16, 700)
    b += T(400, 510, 'One drink = about 10 g of alcohol. Sources: Babor and others, WHO, 2001; Bradley and others, 2007', 15, 400, '#3d5875')
    save('dc08-auditc', 8, 'Score the AUDIT-C', 'A score card with three questions, each with five answers worth 0 to 4 points. Question 1, how often do you drink: never, monthly or less, 2 to 4 times a month, 2 to 3 times a week, 4 or more times a week. Question 2, how many drinks on a typical day: 1 or 2, 3 or 4, 5 or 6, 7 to 9, 10 or more. Question 3, how often six or more drinks on one occasion: never, less than monthly, monthly, weekly, daily or almost daily. Mr. Huamán\'s answers are marked: 2 to 4 times a month, 7 to 9 drinks, weekly, giving 2 plus 3 plus 3 equals 8, risky drinking. A score of 4 or more in men and 3 or more in women is positive. One drink is about 10 g of alcohol.', b, 530)
_dc08()

# Chapter 9
def _dc09():
    # EPI304 chapter 9: blood pressure, heart disease and stroke
    def bx(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'):
        return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)

    # 1. the care cascade: 100 adults with hypertension
    b = T(400, 30, 'Of every 100 adults with hypertension', 21, 700)
    rows = [('Have hypertension', 100, NAVY), ('Diagnosed and treated', 44, SKY), ('Controlled', 23, '#2fa36b')]
    for i, (s, n, f) in enumerate(rows):
        y = 70 + i*96
        b += T(30, y+30, s, 17, 700, INK, 'start')
        for j in range(n):
            cx = 270 + (j % 25)*20; cy = y + 8 + (j // 25)*18
            b += O(cx, cy, 7, f)
        for j in range(n, 100):
            cx = 270 + (j % 25)*20; cy = y + 8 + (j // 25)*18
            b += O(cx, cy, 7, '#fff', '#b8c7d8', 1.5)
        b += T(30, y+58, f'{n}', 22, 700, f, 'start')
    b += bx(30, 366, 230, 66, 'Gap 1: not known|or not treated', '#ffe3d6', 15)
    b += bx(285, 366, 230, 66, 'Gap 2: treated but|not controlled', '#ffe3d6', 15)
    b += bx(540, 366, 230, 66, 'Close the gaps: measure,|confirm, treat, follow up', MINT, 15)
    b += T(400, 460, 'Adults aged 30 to 79, 2024. Source: WHO, Hypertension fact sheet, 2025', 15, 400, '#3d5875')
    save('dc09-cascade', 9, 'Of every 100 adults with hypertension', 'Three rows of 100 dots. All 100 adults have hypertension. Only 44 are diagnosed and treated. Only 23 have their blood pressure controlled. Two gaps are marked: people not known or not treated, and people treated but not controlled. The way to close them is to measure, confirm, treat and follow up. Adults aged 30 to 79 in 2024, from the WHO hypertension fact sheet, 2025.', b, 480)

    # 2. from one reading to a plan
    b = T(400, 28, 'One reading at the health centre: what next?', 21, 700)
    b += bx(200, 50, 400, 60, 'Measure correctly: rest, right cuff,|2 or 3 readings, average the last two', NAVY, 16, 700, '#fff')
    b += L(400, 112, 400, 140, c=NAVY, w=3, arr=True)
    b += bx(200, 144, 400, 66, 'Danger signs? Chest pain, stroke signs,|severe headache, breathlessness, confusion', SOFT, 15)
    b += L(602, 177, 640, 177, c=NAVY, w=3, arr=True) + T(621, 162, 'Yes', 15, 700)
    b += bx(644, 136, 140, 82, 'Emergency:|transport|and note', HOT, 15, 700, '#fff')
    b += L(400, 212, 400, 240, c=NAVY, w=3, arr=True) + T(414, 226, 'No', 15, 700, a='start')
    cols = [(20, 'Below 140/90', 'Lifestyle advice.|Measure again at|later visits, as your|protocol says', MINT),
            (283, '140/90 or more', 'Advice now. Confirm|on another day.|Risk chart. Treat|when confirmed', SUN),
            (546, 'Above 200/110', 'Same-day referral|(HEARTS-D, 2020).|PEN 2013 uses 200/120.|Follow your protocol', '#ffd2bf')]
    b += L(137, 252, 663, 252, c=NAVY, w=3) + L(137, 252, 137, 272, c=NAVY, w=3, arr=True) + L(400, 252, 400, 272, c=NAVY, w=3, arr=True) + L(663, 252, 663, 272, c=NAVY, w=3, arr=True)
    for x, h, s, f in cols:
        b += B(x, 276, 234, 160, f, 12) + T(x+117, 300, h, 17, 700) + T(x+117, 376, s, 15, 400)
    b += T(400, 466, 'Hypertension = 140/90 or more on two different days (WHO, 2025)', 16, 700, NAVY)
    save('dc09-bpflow', 9, 'One reading at the health centre: what next?', 'Flow chart. First measure correctly: rest, the right cuff, two or three readings and the average of the last two. Then look for danger signs: chest pain, stroke signs, severe headache, breathlessness or confusion; if present, it is an emergency: arrange transport and write a note. If not, the reading decides. Below 140/90: lifestyle advice and measure again at later visits as the protocol says. 140/90 or more: advice now, confirm on another day, use the risk chart and treat when confirmed. Above 200/110: same-day referral by HEARTS-D 2020; PEN 2013 uses 200/120; follow your protocol. Hypertension means 140/90 or more on two different days.', b, 490)
_dc09()

# Chapter 10
def _dc10():
    # EPI304 chapter 10: diabetes
    def bx(x, y, w, h, s, f=SOFT, z=15, k=600, c=INK, st='none'):
        return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)

    # 1. who to test and with which test
    b = T(400, 28, 'Who to test for diabetes, and how', 21, 700)
    xs = [20, 280, 540]
    who = ['Signs: thirst, much urine,|weight loss, tiredness,|blurred vision, slow wounds',
           'No signs: age 40 or more|and body mass index|25 or more',
           'Pregnant woman,|by the national|antenatal guideline']
    test = ['Fasting or random|plasma glucose', 'Fasting plasma|glucose', '75 g glucose test,|often at 24 to 28 weeks']
    res = ['Fasting 7.0 or more, or|random 11.1 or more|with signs: diabetes',
           'Fasting 7.0 or more:|repeat on another day|before the diagnosis',
           'WHO 2013 criteria:|gestational diabetes or|diabetes in pregnancy']
    for i, x in enumerate(xs):
        b += bx(x, 52, 240, 84, who[i], NAVY, 15, 700, '#fff')
        b += L(x+120, 138, x+120, 160, c=NAVY, w=3, arr=True)
        b += bx(x, 164, 240, 62, test[i], SUN, 16, 700)
        b += L(x+120, 228, x+120, 250, c=NAVY, w=3, arr=True)
        b += bx(x, 254, 240, 84, res[i], MINT if i < 2 else '#ffd2bf', 15)
    b += bx(20, 360, 760, 70, 'Glucose 18 mmol/L or more, or unwell: test urine ketones.|Ketones 2+ or more, or a thin young person with new diabetes: refer the same day', HOT, 16, 700, '#fff')
    b += T(400, 456, 'mmol/L × 18 = mg/dL. Sources: WHO HEARTS-D 2020; WHO PEN 2013; WHO 2013', 15, 400, '#3d5875')
    save('dc10-test', 10, 'Who to test for diabetes, and how', 'Three columns. People with signs such as thirst, much urine, weight loss, tiredness, blurred vision or slow wounds have a fasting or random plasma glucose; fasting 7.0 or more, or random 11.1 or more with signs, is diabetes. People without signs aged 40 or more with a body mass index of 25 or more have a fasting plasma glucose; a value of 7.0 or more is repeated on another day before the diagnosis. Pregnant women are tested by the national antenatal guideline, often with a 75 g glucose test at 24 to 28 weeks, and judged by the WHO 2013 criteria. A band below: glucose of 18 mmol/L or more, or an unwell person, needs a urine ketone test; ketones 2+ or more, or a thin young person with new diabetes, needs referral the same day.', b, 476)

    # 2. low and very high glucose at home or at the health post
    b = T(400, 28, 'Low or very high glucose: act and refer', 21, 700)
    b += B(20, 50, 370, 52, SKY, 10) + T(205, 76, 'Low: 3.9 mmol/L or less', 18, 700, '#fff')
    b += B(410, 50, 370, 52, HOT, 10) + T(595, 76, 'Very high: danger signs', 18, 700, '#fff')
    b += B(20, 110, 370, 124, SOFT, 10) + T(205, 172, 'Sweating, shaking, hunger,|fast heartbeat; then confusion,|strange behaviour, fits,|unconsciousness', 15, 600)
    b += B(410, 110, 370, 124, '#ffe3d6', 10) + T(595, 172, 'Nausea, vomiting, belly pain,|deep fast breathing,|drowsiness or confusion,|severe dehydration', 15, 600)
    b += B(20, 244, 370, 172, '#fff', 10, SKY, 3) + T(205, 330, 'Can swallow: 15 to 20 g fast sugar,|check after about 15 minutes,|repeat if low, then a starchy snack.|Cannot swallow: nothing by mouth,|side position, urgent help.|No meter? Treat as low', 15, 600)
    b += B(410, 244, 370, 172, '#fff', 10, HOT, 3) + T(595, 330, 'Refer to hospital at once.|At the health centre: 0.9%|sodium chloride drip by protocol|while transport comes.|Test urine ketones.|Send a referral note', 15, 600)
    b += bx(20, 428, 760, 56, 'After low glucose on a sulfonylurea or insulin: someone stays|with the person, and the medicine is reviewed the same day', MINT, 15, 700)
    b += T(400, 506, 'Sources: WHO HEARTS-D, 2020; NUR202 chapter 13. Follow your national protocol', 15, 400, '#3d5875')
    save('dc10-lowhigh', 10, 'Low or very high glucose: act and refer', 'Two columns. Low glucose, 3.9 mmol/L or less: sweating, shaking, hunger and a fast heartbeat, then confusion, strange behaviour, fits and unconsciousness. A person who can swallow takes 15 to 20 g of fast sugar, checks again after about 15 minutes, repeats if still low, then eats a starchy snack; a person who cannot swallow gets nothing by mouth, the side position and urgent help; with no meter, treat as low. Very high glucose with danger signs: nausea, vomiting, belly pain, deep fast breathing, drowsiness or confusion and severe dehydration. Refer to hospital at once; at the health centre start a 0.9% sodium chloride drip by protocol while transport comes, test urine ketones and send a note. After low glucose on a sulfonylurea or insulin, someone stays with the person and the medicine is reviewed the same day.', b, 520)
_dc10()

# Chapter 11
# EPI304 chapter 11: asthma, chronic lung disease and cancer
def _dc11():
    def card(x, y, w, hz, ch, col):
        s = B(x, y, w, 176, '#ffffff', 12, INK, 2)
        s += B(x, y, w, 70, col, 12) + B(x, y+50, w, 20, col, 0)
        s += T(x+w/2, y+35, hz, 16, 700)
        s += L(x+w/2, y+78, x+w/2, y+98, c=NAVY, w=3, arr=True)
        s += T(x+w/2, y+138, ch, 15, 600, NAVY)
        return s

    b = T(400, 30, 'Find the smoke and dust at home, then change one thing', 20, 700)
    cards = [('Cooking fire|inside the house', 'cook outside or by an|open door; a better|stove if possible', '#ffd2c2'),
             ('Tobacco smoke', 'no smoking inside|the home or the car', '#ffe9a8'),
             ('Dust and|dust mites', 'wipe with a damp cloth;|air the bedding|in the sun', '#e3effc'),
             ('Animals,|fur, feathers', 'keep animals out of|the sleeping room', '#f3d9b8'),
             ('Strong soap,|perfume, sprays', 'use mild soap with|no perfume; no|sprays near the child', '#f7d6e6'),
             ('Colds and|cold air', 'wash hands; cover|nose and mouth|in cold wind', MINT)]
    for i, (hz, ch, col) in enumerate(cards):
        x = 22 + (i % 3)*256; y = 58 + (i//3)*192
        b += card(x, y, 244, hz, ch, col)
    b += B(22, 446, 756, 58, SOFT, 12, SKY, 2)
    b += T(400, 475, 'Household air pollution caused about 2.9 million deaths in 2021 (WHO, 2025).|Change what the family can afford, and never blame.', 15, 600)
    save('dc11-home', 11, 'Find the smoke and dust at home, then change one thing', 'Six cards, each with a trigger at the top and an arrow to a change below. Cooking fire inside the house: cook outside or by an open door, and a better stove if possible. Tobacco smoke: no smoking inside the home or the car. Dust and dust mites: wipe with a damp cloth and air the bedding in the sun. Animals, fur and feathers: keep animals out of the sleeping room. Strong soap, perfume and sprays: use mild soap with no perfume and no sprays near the child. Colds and cold air: wash hands, and cover the nose and mouth in cold wind. A bar below says that household air pollution caused about 2.9 million deaths in 2021 (WHO, 2025), and asks the nurse to change what the family can afford and never to blame.', b, 520)

    # prevention and early detection across life
    b = T(400, 30, 'Cancer prevention and screening along a woman\'s life', 20, 700)
    b += L(30, 250, 790, 250, c=NAVY, w=6)
    pts = [(110, 'Birth', 'Hepatitis B|vaccine within|24 hours', SUN, 'up'),
           (226, '9 to 14 years', 'HPV vaccine,|1 or 2 doses', MINT, 'down'),
           (342, '25 years', 'Living with HIV:|screen every|3 to 5 years', '#f7d6e6', 'up'),
           (458, '30 years', 'HPV test|every 5 to|10 years', '#bcd9f5', 'down'),
           (574, '35 and 45', 'Two screens|by these ages|(70% target)', '#ffd2c2', 'up'),
           (690, '50 to 69', 'Mammography|where the|system can', '#ffe9a8', 'down')]
    for x, age, what, col, pos in pts:
        b += O(x, 250, 14, col, INK, 2)
        if pos == 'up':
            b += L(x, 236, x, 200, c=INK, w=2)
            b += B(x-95, 66, 190, 134, col, 10, INK, 2) + T(x, 92, age, 16, 700) + T(x, 152, what, 15, 400)
        else:
            b += L(x, 264, x, 296, c=INK, w=2)
            b += B(x-95, 296, 190, 124, col, 10, INK, 2) + T(x, 322, age, 16, 700) + T(x, 375, what, 15, 400)
    b += B(40, 436, 720, 62, SOFT, 12, SKY, 2)
    b += T(400, 467, 'All ages: no tobacco, less alcohol, know the early signs, come early.|A positive screening test needs a next step, not fear (WHO, 2026).', 15, 600)
    save('dc11-life', 11, 'Cancer prevention and screening along a woman\'s life', 'A timeline of a woman\'s life with six points. At birth, hepatitis B vaccine within 24 hours. At 9 to 14 years, HPV vaccine, one or two doses. At 25 years, a woman living with HIV starts cervical screening every 3 to 5 years. At 30 years, an HPV test every 5 to 10 years. By 35 and again by 45, two screens, the 70% target. At 50 to 69, mammography where the health system can provide it. A bar below: at all ages, no tobacco, less alcohol, know the early signs and come early; a positive screening test needs a next step, not fear (WHO, 2026).', b, 510)

_dc11()

# Chapter 12
# EPI304 chapter 12: mental health, epilepsy and injury
def _dc12():
    # treatment gap bars
    b = T(400, 30, 'Most people with these conditions get no care', 20, 700)
    rows = [('Psychosis', 40, '40% get care', '60% get none'),
            ('Depression', 33, 'about 1 in 3|get care', 'about 2 in 3 get none'),
            ('Epilepsy, low-|income countries', 25, 'about 1 in 4|get treatment', 'about 3 in 4 get none')]
    x0, W = 190, 580
    for i, (name, p, a, g) in enumerate(rows):
        y = 70 + i*110
        b += T(x0-14, y+36, name, 16, 700, INK, 'end')
        w = W*p/100
        b += B(x0, y, W, 72, '#fbe3dc', 10, HOT, 2)
        b += B(x0, y, w, 72, MINT, 10, NAVY, 2)
        b += T(x0+w/2, y+36, a, 15, 700, NAVY)
        b += T(x0+w+(W-w)/2, y+36, g, 15, 600, '#9a3412')
    b += B(30, 410, 740, 62, SOFT, 12, SKY, 2)
    b += T(400, 441, 'The treatment gap: people who need care but do not receive it.|WHO, Mental disorders, 2026; WHO, Epilepsy, 2024.', 15, 600)
    save('dc12-gap', 12, 'Most people with these conditions get no care', 'Three bars, each split into people who get care, in green, and the treatment gap, in orange. Psychosis: 40% get formal care and 60% get none. Depression: about 1 in 3 get care and about 2 in 3 get none. Epilepsy in low-income countries: about 1 in 4 get the treatment they need and about 3 in 4 get none. Note: the treatment gap is the people who need care but do not receive it. Sources: WHO fact sheets on mental disorders, 2026, and epilepsy, 2024.', b, 490)

    # four injuries
    def panel(x, y, head, num, items, col):
        s = B(x, y, 368, 196, '#ffffff', 12, INK, 2) + B(x, y, 368, 58, col, 12) + B(x, y+40, 368, 18, col, 0)
        s += T(x+184, y+20, head, 17, 700) + T(x+184, y+44, num, 15, 600)
        s += T(x+184, y+128, items, 15, 400)
        return s
    b = T(400, 30, 'Four common injuries, and what prevents them', 20, 700)
    b += panel(22, 54, 'Roads', 'about 1.16 million deaths a year', 'helmet on every motorcycle ride|seat belt and child seat|slower speed near homes, schools|no alcohol before driving', '#ffd2c2')
    b += panel(410, 54, 'Drowning', 'about 300,000 deaths a year', 'cover wells, tanks and buckets|barriers and playpens near water|day care for young children|swimming and safe rescue lessons', '#bcd9f5')
    b += panel(22, 266, 'Burns', 'about 163,000 deaths in 2023', 'safe stove, children away from fire|hot pots and liquids out of reach|cool running water for 20 minutes|never butter, oil or toothpaste', SUN)
    b += panel(410, 266, 'Falls', 'about 842,000 deaths in 2023', 'strength and balance exercise|clear floors, light, handrails|check medicines, eyes, shoes|guards on windows and stairs', MINT)
    b += T(400, 490, 'Numbers: WHO injury fact sheets, 2026.', 15, 600, NAVY)
    save('dc12-injury', 12, 'Four common injuries, and what prevents them', 'Four panels. Roads, about 1.16 million deaths a year: a helmet on every motorcycle ride, seat belt and child seat, slower speed near homes and schools, no alcohol before driving. Drowning, about 300,000 deaths a year: cover wells, tanks and buckets, barriers and playpens near water, day care for young children, swimming and safe rescue lessons. Burns, about 163,000 deaths in 2023: a safe stove with children away from the fire, hot pots and liquids out of reach, cool running water for 20 minutes, never butter, oil or toothpaste. Falls, about 842,000 deaths in 2023: strength and balance exercise, clear floors with light and handrails, checks of medicines, eyes and shoes, and guards on windows and stairs. Numbers from the WHO injury fact sheets, 2026.', b, 510)

_dc12()

# Chapter 13
# EPI304 chapter 13: one health centre for all
def _dc13():
    def node(x, y, w, h, s, f):
        return B(x, y, w, h, f, 14, INK, 2) + T(x+w/2, y+h/2, s, 17, 700)
    def tag(x, y, s, w=210):
        return B(x-w/2, y-24, w, 48, '#ffffff', 10, NAVY, 2) + T(x, y, s, 15, 600, NAVY)

    b = T(400, 30, 'Infections and long-term diseases meet in one person', 20, 700)
    d = 26
    b += node(40, 70+d, 200, 64, 'Tuberculosis', '#bcd9f5')
    b += node(40, 330+d, 200, 64, 'HIV', '#bcd9f5')
    b += node(560, 60+d, 200, 64, 'Diabetes', '#ffd2c2')
    b += node(560, 196+d, 200, 64, 'Heart disease', '#ffd2c2')
    b += node(560, 332+d, 200, 64, 'Cervical cancer', '#ffd2c2')
    b += L(240, 98+d, 560, 92+d, c=NAVY, w=3)
    b += L(140, 134+d, 140, 330+d, c=NAVY, w=3)
    b += L(240, 350+d, 560, 236+d, c=NAVY, w=3)
    b += L(240, 372+d, 560, 366+d, c=NAVY, w=3)
    b += tag(400, 95+d, 'diabetes: 2 to 3 times|the risk of TB')
    b += tag(140, 232+d, 'HIV: 12 times|more likely TB', 180)
    b += tag(400, 293+d, 'HIV: about twice|the risk')
    b += tag(400, 369+d, 'HIV: 6 times|the risk')
    b += T(140, 70, 'Infections', 16, 700, SKY)
    b += T(660, 70, 'Long-term diseases', 16, 700, '#c2410c')
    b += B(30, 446, 740, 70, MINT, 12, NAVY, 2)
    b += T(400, 481, 'Shared causes: tobacco, alcohol and undernutrition raise TB and NCDs.|Long illness raises depression. One visit can check for both.', 15, 600)
    save('dc13-meet', 13, 'Infections and long-term diseases meet in one person', 'Two infections on the left, tuberculosis and HIV, and three long-term diseases on the right, diabetes, heart disease and cervical cancer, joined by lines with labels. Diabetes gives 2 to 3 times the risk of TB (WHO, 2011). HIV makes TB 12 times more likely (WHO, 2026). HIV gives about twice the risk of heart disease (Shah and others, 2018). HIV gives 6 times the risk of cervical cancer (WHO, 2026). A bar below: tobacco, alcohol and undernutrition raise both TB and NCDs; long illness raises depression; one visit can check for both.', b, 536)

    # cohort and control rate
    b = T(400, 30, 'A cohort counts everyone who started, not only those who came', 20, 700)
    b += B(40, 58, 720, 54, SOFT, 12, SKY, 2) + T(400, 85, 'Cohort: 40 people started hypertension treatment, January to March', 16, 700)
    b += L(200, 116, 200, 150, c=NAVY, w=3, arr=True)
    b += T(222, 133, '6 months later: last visit, July to September', 15, 600, NAVY, 'start')
    x = 40; segs = [(22, MINT, '22 below 140/90'), (10, '#ffd2c2', '10 above|140/90'), (8, '#d9dee5', '8 no visit')]
    for n, col, s in segs:
        w = 720*n/40
        b += B(x, 160, w, 84, col, 6, INK, 2) + T(x+w/2, 202, s, 16, 700)
        x += w
    b += T(40, 270, '0', 15, 600, INK, 'start') + T(760, 270, '40 people', 15, 600, INK, 'end')
    b += B(40, 292, 350, 120, '#ffffff', 12, NAVY, 2)
    b += T(215, 322, 'Control rate', 17, 700, NAVY) + T(215, 362, '22 controlled ÷ 40 started', 16, 600) + T(215, 392, '= 55%', 20, 700, NAVY)
    b += B(410, 292, 350, 120, '#fff7e0', 12, HOT, 2)
    b += T(585, 352, 'The 8 with no visit stay|in the bottom number.|Trace them this week:|missed visits lower|the result.', 15, 600, '#9a3412')
    b += T(400, 440, 'Definition: HEARTS indicator (Campbell and others, 2018).', 15, 600, NAVY)
    save('dc13-cohort', 13, 'A cohort counts everyone who started, not only those who came', 'A box: a cohort of 40 people started hypertension treatment from January to March. An arrow: 6 months later, their last visit in July to September. A bar divided into 22 people with blood pressure below 140/90, 10 above 140/90 and 8 with no visit. The control rate is 22 controlled divided by 40 started, which is 55 percent. A note: the 8 with no visit stay in the bottom number, so trace them this week, because missed visits lower the result. Definition from the HEARTS indicator, Campbell and others, 2018.', b, 460)

_dc13()
