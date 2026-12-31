"""Own diagrams for NUR306 Older Adult, Rehabilitation and Palliative Nursing. Loaded by figures.py."""
GGL, GRL, GBL, GYL, GPL, GTL = '#dff3e6', '#fde3de', '#e3effc', '#fff4cc', '#ece6fb', '#dcf3f3'
GGD, GRD, GBD, GYD, GPD, GTD, GGY = '#1d6b3f', '#a3261a', '#1b4f8a', '#7a5b00', '#5b3a9c', '#14706f', '#41536b'
def _gcard(x, y, w, h, head, txt, f=GBL, hf=NAVY, z=15, hz=16.5):
    return B(x, y, w, h, f, 12) + B(x, y, w, 36, hf, 12) + B(x, y+24, w, 12, hf, 0) + T(x+w/2, y+18, head, hz, 700, '#fff') + (T(x+w/2, y+36+(h-36)/2, txt, z) if txt else '')
def _garr(*p, c=INK, w=3.5, dash=''): return L(*p, c=c, w=w, arr=True, dash=dash)
def _gpill(x, y, w, s, f=GYL, z=15, h=32, tc=INK): return B(x-w/2, y-h/2, w, h, f, h/2, INK, 1.5) + T(x, y, s, z, 700, tc)
def _gnum(x, y, n, f=HOT, r=15): return O(x, y, r, f, '#fff', 2) + T(x, y, str(n), 15, 700, '#fff')

# ---------- 1 ----------
b = T(400, 26, 'People aged 60 and over in the world', 22, 700)
_gox, _goy = 120, 340
b += L(_gox, _goy, 720, _goy, w=2.5)
for _gi, (_gyr, _gv, _gc) in enumerate([('2020', 1.0, SKY), ('2030', 1.4, '#1f8a70'), ('2050', 2.1, GPD)]):
    _gx = _gox+40+_gi*190
    b += B(_gx, _goy-_gv*120, 120, _gv*120, _gc, 6) + T(_gx+60, _goy-_gv*120-20, f'{_gv} billion'.replace('1.0 ', '1 '), 18, 700) + T(_gx+60, _goy+22, _gyr, 17, 700)
b += T(400, 392, 'In 2030, about 1 person in 6 will be aged 60 or over.', 16, 700, GGY)
b += T(400, 418, 'Source: WHO, Ageing and health fact sheet, 2025.', 13.5, 400, GGY)
save('ga01-ageing', 1, 'An ageing world', 'A bar chart of the number of people aged 60 and over in the world: about 1 billion in 2020, about 1.4 billion in 2030 and about 2.1 billion in 2050. In 2030 about 1 person in 6 will be aged 60 or over. Source: WHO, Ageing and health fact sheet, 2025.', b, 435)

b = T(400, 26, 'Normal ageing or a sign of disease?', 22, 700)
b += _gcard(20, 52, 370, 300, 'Often normal with age', 'Slower reactions||Harder to read small print||Some loss of muscle||Drier skin, grey hair||Takes longer to learn new things', GGL, GGD, 15.5)
b += _gcard(410, 52, 370, 300, 'Not normal: look for a cause', 'Sudden confusion||Falls||Incontinence||Weight loss, poor appetite||Losing the way in a known place', GRL, GRD, 15.5)
b += T(400, 390, 'A new loss of function is never "just old age".', 17, 700, GRD)
save('ga01-changes', 1, 'Normal ageing and disease', 'Two cards. Often normal with age: slower reactions, harder to read small print, some loss of muscle, drier skin and grey hair, taking longer to learn new things. Not normal, look for a cause: sudden confusion, falls, incontinence, weight loss and poor appetite, losing the way in a known place. A new loss of function is never just old age.', b, 410)

b = T(400, 26, 'Six areas of intrinsic capacity (WHO ICOPE)', 21, 700)
b += O(400, 232, 64, NAVY) + T(400, 232, 'What|matters to|the person', 15, 700, '#fff')
import math as _gmath
for _gi, (_gh, _gs, _gf, _ghf) in enumerate([('Cognition', 'three words,|time and place', GPL, GPD), ('Mobility', 'chair rise 5 times|within 14 seconds', GBL, GBD), ('Vitality', 'weight loss,|appetite', GYL, GYD), ('Vision', 'far, near,|eye disease', GTL, GTD), ('Hearing', 'whisper test', GGL, GGD), ('Psychological', 'low mood,|little interest', GRL, GRD)]):
    _ga = -_gmath.pi/2 + _gi*_gmath.pi/3
    _gx, _gy = 400+260*_gmath.cos(_ga), 232+122*_gmath.sin(_ga)
    b += L(400+64*_gmath.cos(_ga), 232+64*_gmath.sin(_ga), _gx-80*_gmath.cos(_ga), _gy-45*_gmath.sin(_ga), c=GGY, w=2, dash='5 5')
    b += _gcard(_gx-95, _gy-45, 190, 90, _gh, _gs, _gf, _ghf, 14, 15.5)
b += T(400, 428, 'Screen all six; assess more where a screen shows a problem.', 15, 400, GGY)
save('ga01-capacity', 1, 'Intrinsic capacity', 'A circle in the centre says what matters to the person. Around it are six cards, the six areas of intrinsic capacity in WHO ICOPE: cognition, with three words and orientation in time and place; mobility, with the chair rise five times within 14 seconds; vitality, with weight loss and appetite; vision, far and near and eye disease; hearing, with the whisper test; psychological, with low mood and little interest. Screen all six, and assess more where a screen shows a problem.', b, 445)

b = T(400, 26, 'Activities of daily living', 22, 700)
b += _gcard(20, 52, 370, 290, 'Basic: caring for the body', '', GGL, GGD)
for _gi, _gs in enumerate(['Washing and bathing', 'Dressing', 'Using the toilet', 'Continence', 'Eating', 'Moving from bed to chair']):
    b += O(50, 110+_gi*38, 7, GGD) + T(68, 110+_gi*38, _gs, 15.5, 400, INK, 'start')
b += _gcard(410, 52, 370, 290, 'Instrumental: living at home', '', GBL, GBD)
for _gi, _gs in enumerate(['Using the telephone', 'Shopping', 'Cooking', 'Housework and laundry', 'Transport', 'Medicines and money']):
    b += O(440, 110+_gi*38, 7, GBD) + T(458, 110+_gi*38, _gs, 15.5, 400, INK, 'start')
b += T(400, 372, 'Instrumental activities are often lost first.', 16.5, 700, GGY)
b += T(400, 398, 'Ask: alone, with help, or not at all?', 15.5, 400, GGY)
save('ga01-adl', 1, 'Activities of daily living', 'Two cards. Basic activities, caring for the body: washing and bathing, dressing, using the toilet, continence, eating, moving from bed to chair. Instrumental activities, living at home: using the telephone, shopping, cooking, housework and laundry, transport, medicines and money. Instrumental activities are often lost first. Ask whether the person does each one alone, with help or not at all.', b, 415)

# ---------- 2 ----------
b = T(400, 26, 'Finding older people at risk of falls', 22, 700)
b += _gcard(20, 52, 360, 200, 'Ask three questions', 'Have you fallen in the past year?||Do you feel unsteady?||Do you worry about falling?', GYL, GYD, 15)
b += _garr(386, 152, 420, 152)
b += _gcard(426, 52, 354, 200, 'If any answer is yes', 'Timed Up and Go:|12 seconds or more = risk||Watch the walk and the turn', GBL, GBD, 15)
b += _garr(603, 258, 603, 290)
b += B(20, 296, 760, 90, GRL, 12) + T(400, 322, 'High risk: a fall with injury, two or more falls, frailty,', 15.5, 700, GRD) + T(400, 350, 'a long lie on the floor, or a blackout', 15.5, 700, GRD) + T(400, 374, 'Full falls assessment and a plan', 14.5, 400, GRD)
b += T(400, 412, 'After CDC STEADI and the World guidelines for falls prevention, 2022.', 13.5, 400, GGY)
save('ga02-screen', 2, 'Screening for falls', 'Ask three questions: have you fallen in the past year, do you feel unsteady, do you worry about falling. If any answer is yes, do the Timed Up and Go, where 12 seconds or more shows risk, and watch the walk and the turn. High risk is a fall with injury, two or more falls, frailty, a long lie on the floor or a blackout: do a full falls assessment and plan. After CDC STEADI and the World guidelines for falls prevention, 2022.', b, 430)

b = T(400, 26, 'Why older people fall', 22, 700)
for _gi, (_gh, _gs, _gf, _ghf) in enumerate([('The body', 'weak legs, poor balance||poor sight||low blood pressure|on standing||foot pain', GBL, GBD), ('Medicines', 'sleeping tablets||water tablets||blood pressure tablets||four or more medicines', GYL, GYD), ('The home', 'poor light at night||loose mats, wet floors||steps without a rail||a far latrine', GGL, GGD)]):
    b += _gcard(20+_gi*258, 52, 244, 270, _gh, _gs, _gf, _ghf, 15)
b += B(20, 338, 760, 56, GRL, 12) + T(400, 366, 'Most falls have more than one cause, and many can be changed.', 16, 700, GRD)
save('ga02-causes', 2, 'Causes of falls', 'Three cards. The body: weak legs and poor balance, poor sight, low blood pressure on standing, foot pain. Medicines: sleeping tablets, water tablets, blood pressure tablets, four or more medicines. The home: poor light at night, loose mats and wet floors, steps without a rail, a far latrine. Most falls have more than one cause, and many can be changed.', b, 410)

b = T(400, 26, 'A plan to prevent the next fall', 22, 700)
b += B(250, 52, 300, 92, GGD, 14) + T(400, 80, 'Strength and balance', 18, 700, '#fff') + T(400, 106, '3 or more times a week,', 14.5, 400, '#fff') + T(400, 126, 'at least 12 weeks', 14.5, 400, '#fff')
for _gi, (_gh, _gs) in enumerate([('Medicines', 'review with|the prescriber'), ('Eyes', 'test, glasses,|cataract'), ('Feet', 'treat pain,|good shoes'), ('Night', 'a pot and|a light'), ('Home', 'remove mats,|add rails'), ('Fear', 'talk; teach how|to get up')]):
    _gx = 20+_gi*128
    b += B(_gx, 196, 118, 118, GBL if _gi % 2 == 0 else GYL, 12) + T(_gx+59, 222, _gh, 16, 700) + T(_gx+59, 270, _gs, 13.5)
    b += L(400, 146, _gx+59, 192, c=GGY, w=2)
b += T(400, 350, 'Exercise works best; the other actions add to it.', 16, 700, GGD)
b += T(400, 376, 'World guidelines for falls prevention, 2022.', 13.5, 400, GGY)
save('ga02-prevent', 2, 'Preventing falls', 'In the centre, the action that works best: strength and balance exercise three or more times a week for at least 12 weeks. Six other actions add to it: review medicines with the prescriber; eyes, with a test, glasses and cataract surgery; feet, with treatment of pain and good shoes; at night, a pot and a light; the home, with mats removed and rails added; fear, by talking and teaching how to get up. Source: World guidelines for falls prevention, 2022.', b, 395)

b = T(400, 26, 'Frailty: low reserve', 22, 700)
b += T(400, 58, 'Five signs (Fried and colleagues, 2001). Three or more: frail.', 15.5, 700, GGY)
for _gi, (_gh, _gs) in enumerate([('Weight loss', 'without trying'), ('Exhaustion', 'everything|is an effort'), ('Weak grip', 'weak hands'), ('Slow walking', 'slow steps'), ('Low activity', 'little moving')]):
    _gx = 20+_gi*154
    b += B(_gx, 80, 144, 104, GYL, 12) + _gnum(_gx+72, 100, _gi+1, GYD, 13) + T(_gx+72, 132, _gh, 15.5, 700) + T(_gx+72, 160, _gs, 13.5)
b += B(20, 206, 370, 140, GRL, 12) + T(205, 232, 'A small stress, a large loss', 16.5, 700, GRD) + T(205, 286, 'An infection or a new medicine|can bring confusion, falls|and loss of independence', 14.5)
b += B(410, 206, 370, 140, GGL, 12) + T(595, 232, 'Frailty can be slowed', 16.5, 700, GGD) + T(595, 286, 'Exercise, enough protein,|medicine review,|treatment of illnesses', 14.5)
save('ga02-frailty', 2, 'Frailty', 'Five signs of frailty after Fried and colleagues, 2001: weight loss without trying, exhaustion, weak grip, slow walking and low activity. Three or more signs mean frailty. In a frail person a small stress, such as an infection or a new medicine, can bring confusion, falls and loss of independence. Frailty can be slowed with exercise, enough protein, a review of medicines and treatment of illnesses.', b, 365)

# ---------- 3 ----------
b = T(400, 26, 'Three causes of confusion', 22, 700)
_grows = [('', 'Delirium', 'Dementia', 'Depression'), ('Start', 'sudden: hours, days', 'slow: months, years', 'weeks'), ('Attention', 'poor', 'good at first', 'slow, "I don\'t know"'), ('Course', 'goes up and down', 'slowly worse', 'low most days'), ('Can it be reversed?', 'often, if the|cause is treated', 'usually not', 'yes, with|treatment')]
for _gr, _grow in enumerate(_grows):
    for _gc, _gs in enumerate(_grow):
        _gx = 20+(_gc*190 if _gc else 0) + (0 if _gc == 0 else 0)
        _gw = 180 if _gc else 180
        _gy = 52+_gr*68
        _gf = (NAVY, GRD, GPD, GBD)[_gc] if _gr == 0 else ('#f2f4f7' if _gc == 0 else (GRL, GPL, GBL)[_gc-1] if _gc else '#fff')
        if _gr == 0 and _gc == 0: _gf = '#fff'
        b += B(_gx, _gy, _gw, 60, _gf, 8) + T(_gx+_gw/2, _gy+30, _gs, 15 if _gr else 17, 700 if (_gr == 0 or _gc == 0) else 400, '#fff' if _gr == 0 else INK)
b += T(400, 412, 'A person with dementia can also get delirium: a sudden change is an emergency.', 14.5, 700, GRD)
save('ga03-three', 3, 'Delirium, dementia and depression', 'A table that compares three causes of confusion. Delirium starts suddenly over hours or days, attention is poor, it goes up and down, and it can often be reversed if the cause is treated. Dementia starts slowly over months or years, attention is good at first, it slowly gets worse and usually cannot be reversed. Depression develops over weeks, the person is slow and says I do not know, mood is low most days, and it can be reversed with treatment. A person with dementia can also get delirium, and a sudden change is an emergency.', b, 425)

b = T(400, 26, 'Daily care that prevents delirium', 22, 700)
for _gi, (_gh, _gs, _gf, _ghf) in enumerate([('Senses', 'glasses on,|hearing aids in', GBL, GBD), ('Orientation', 'clock, calendar,|names, light by day', GYL, GYD), ('Drink and eat', 'help with drinks|and meals', GGL, GGD), ('Move', 'walk three times|a day if safe', GTL, GTD), ('Sleep', 'quiet at night,|no new sleeping tablet', GPL, GPD), ('Family', 'familiar faces|and voices', GRL, GRD)]):
    _gx, _gy = 20+(_gi % 3)*258, 52+(_gi//3)*164
    b += _gcard(_gx, _gy, 244, 150, _gh, _gs, _gf, _ghf, 15)
b += T(400, 396, 'After Inouye and colleagues, 1999.', 13.5, 400, GGY)
save('ga03-prevent', 3, 'Preventing delirium', 'Six cards of daily care that prevents delirium: senses, with glasses on and hearing aids in; orientation, with a clock, a calendar, names and light by day; drink and eat, with help with drinks and meals; move, walking three times a day if safe; sleep, quiet at night and no new sleeping tablet; family, with familiar faces and voices. After Inouye and colleagues, 1999.', b, 410)

b = T(400, 26, 'Speaking with a person with dementia', 22, 700)
b += _gcard(20, 52, 370, 280, 'Helps', '', GGL, GGD)
for _gi, _gs in enumerate(['Face the person; use the name', 'One idea at a time', 'Short, calm sentences', 'Show as well as tell', 'Join the feeling', 'Wait for the answer']):
    b += O(46, 108+_gi*36, 7, GGD) + T(62, 108+_gi*36, _gs, 15, 400, INK, 'start')
b += _gcard(410, 52, 370, 280, 'Harms', '', GRL, GRD)
for _gi, _gs in enumerate(['Talking over the person', 'Many questions at once', 'Arguing about the facts', 'Testing: "Who am I?"', 'Speaking to them as a child', 'Hurrying']):
    b += O(436, 108+_gi*36, 7, GRD) + T(452, 108+_gi*36, _gs, 15, 400, INK, 'start')
b += B(20, 346, 760, 60, GYL, 12) + T(400, 376, 'Behaviour is often a message: pain, fear, hunger, a full bladder.', 15.5, 700, GYD)
save('ga03-talk', 3, 'Communication in dementia', 'Two cards. What helps: face the person and use the name, one idea at a time, short calm sentences, show as well as tell, join the feeling, wait for the answer. What harms: talking over the person, many questions at once, arguing about the facts, testing with who am I, speaking to them as a child, hurrying. Behaviour is often a message of pain, fear, hunger or a full bladder.', b, 420)

# ---------- 4 ----------
b = T(400, 26, 'Four types of urinary incontinence', 22, 700)
for _gi, (_gh, _gs, _gc, _gf, _ghf) in enumerate([('Stress', 'leaks with a cough,|laugh or lifting', 'pelvic floor|exercises', GBL, GBD), ('Urge', 'a sudden strong need;|leaks on the way', 'bladder training,|toilet plan', GYL, GYD), ('Overflow', 'the bladder does not|empty; dribbling', 'report: check|for a blockage', GRL, GRD), ('Functional', 'cannot reach the|toilet in time', 'a pot near the bed,|help to walk', GGL, GGD)]):
    _gx = 20+_gi*193
    b += _gcard(_gx, 52, 183, 270, _gh, '', _gf, _ghf) + T(_gx+91, 130, _gs, 14) + L(_gx+20, 182, _gx+163, 182, c=GGY, w=1.5) + T(_gx+91, 204, 'Care', 14, 700, _ghf) + T(_gx+91, 250, _gc, 14)
b += B(20, 338, 760, 60, '#f6f8fb', 12) + T(400, 368, 'Always look for treatable causes: infection, constipation, medicines.', 15.5, 700)
save('ga04-types', 4, 'Types of incontinence', 'Four cards. Stress incontinence: leaks with a cough, laugh or lifting; care with pelvic floor exercises. Urge incontinence: a sudden strong need and leaking on the way; care with bladder training and a toilet plan. Overflow: the bladder does not empty and there is dribbling; report and check for a blockage. Functional: the person cannot reach the toilet in time; care with a pot near the bed and help to walk. Always look for treatable causes such as infection, constipation and medicines.', b, 410)

b = T(400, 26, 'Pressure injury: check and protect', 22, 700)
b += lying(100)
for _gx, _gs in [(150, 'Back of|head'), (255, 'Shoulder|blades'), (440, 'Sacrum'), (645, 'Heels')]:
    b += O(_gx, 133, 10, HOT, '#fff', 2) + L(_gx, 146, _gx, 170, w=2) + T(_gx, 192, _gs, 14, 700)
b += _gcard(20, 222, 370, 170, 'Check every shift', 'Braden 18 or less: risk||Dark skin: look for a darker|or purple area; feel for heat,|firmness or a soft, boggy feel', GYL, GYD, 14.5)
b += _gcard(410, 222, 370, 170, 'SSKIN', 'Surface: mattress, cushion|Skin checks|Keep moving|Incontinence: clean and dry|Nutrition and drinks', GGL, GGD, 14.5)
save('ga04-pressure', 4, 'Pressure injury', 'A person lying on the back, with the pressure areas marked: back of the head, shoulder blades, sacrum and heels. Check every shift: a Braden score of 18 or less shows risk. On dark skin, look for a darker or purple area and feel for heat, firmness or a soft boggy feel. SSKIN: surface such as mattress and cushion, skin checks, keep moving, incontinence with clean and dry skin, and nutrition and drinks.', b, 405)

b = T(400, 26, 'Mini Nutritional Assessment, short form', 22, 700)
b += T(400, 58, 'Six questions give a score from 0 to 14', 15.5, 700, GGY)
_gx0, _gw = 40, 720
b += B(_gx0, 90, _gw*8/15, 60, GRL, 10) + B(_gx0+_gw*8/15, 90, _gw*4/15, 60, GYL, 0) + B(_gx0+_gw*12/15, 90, _gw*3/15, 60, GGL, 10)
b += T(_gx0+_gw*4/15, 120, '0 to 7: malnourished', 16, 700, GRD) + T(_gx0+_gw*10/15, 120, '8 to 11: at risk', 15, 700, GYD) + T(_gx0+_gw*13.5/15, 120, '12 to 14', 15, 700, GGD)
for _gk in range(0, 15, 2): b += T(_gx0+_gw*(_gk+0.5)/15, 166, str(_gk), 13)
b += _gcard(20, 192, 244, 190, 'The questions', 'Less food?|Weight loss?|Mobility?|Illness or stress?|Memory or mood?|BMI or calf', GBL, GBD, 14)
b += _gcard(278, 192, 244, 190, 'At risk', 'Help with meals,|snacks, weigh monthly,|check teeth and mouth', GYL, GYD, 14)
b += _gcard(536, 192, 244, 190, 'Malnourished', 'Report; dietitian;|more energy and protein;|check swallowing', GRL, GRD, 14)
save('ga04-mna', 4, 'Nutrition screening', 'The Mini Nutritional Assessment short form gives a score from 0 to 14 from six questions about less food, weight loss, mobility, illness or stress, memory or mood, and the body mass index or calf size. A score of 12 to 14 is normal, 8 to 11 is at risk, and 0 to 7 is malnourished. At risk: help with meals, snacks, weigh monthly and check teeth and mouth. Malnourished: report, involve the dietitian, more energy and protein, and check swallowing.', b, 395)

# ---------- 5 ----------
b = T(400, 26, 'How ageing changes medicines', 22, 700)
for _gi, (_gh, _gs, _gf, _ghf) in enumerate([('Kidneys', 'slower: medicines|stay longer', GBL, GBD), ('Liver', 'slower: some|medicines build up', GYL, GYD), ('Water and fat', 'less water, more fat:|levels change', GTL, GTD), ('Brain', 'more sensitive:|confusion, falls', GPL, GPD)]):
    b += _gcard(20+_gi*193, 52, 183, 170, _gh, _gs, _gf, _ghf, 14.5)
b += B(150, 246, 500, 70, NAVY, 14) + T(400, 281, 'Start low and go slow', 22, 700, '#fff')
b += T(400, 346, 'The prescriber sets doses with the national formulary.', 15.5, 700, GGY)
b += T(400, 372, 'The nurse watches for side effects and reports them.', 15.5, 400, GGY)
save('ga05-body', 5, 'Medicines and the ageing body', 'Four cards. Kidneys are slower, so medicines stay longer. The liver is slower, so some medicines build up. There is less water and more fat, so levels change. The brain is more sensitive, so confusion and falls are more common. The rule is start low and go slow. The prescriber sets doses with the national formulary, and the nurse watches for side effects and reports them.', b, 390)

b = T(400, 26, 'The prescribing cascade', 22, 700)
for _gi, (_gs, _gf) in enumerate([('Medicine A|for blood pressure', GBL), ('Side effect:|swollen ankles', GRL), ('Taken for a new|illness', GYL), ('Medicine B:|a water tablet', GBL), ('More side effects:|toilet at night, falls', GRL)]):
    _gx = 20+_gi*156
    b += B(_gx, 80, 140, 110, _gf, 12) + T(_gx+70, 135, _gs, 14)
    if _gi < 4: b += _garr(_gx+142, 135, _gx+154, 135, w=3)
b += B(20, 222, 760, 110, GGL, 12) + T(400, 252, 'Ask: could this new problem be caused by a medicine?', 17, 700, GGD) + T(400, 290, 'Report to the prescriber, who may change medicine A', 15.5) + T(400, 314, 'instead of adding medicine B.', 15.5)
b += T(400, 362, 'After Rochon and Gurwitz, 1997. An example; other medicines can do the same.', 13.5, 400, GGY)
save('ga05-cascade', 5, 'The prescribing cascade', 'A chain of five boxes: medicine A for blood pressure; a side effect, swollen ankles; the side effect is taken for a new illness; medicine B, a water tablet, is added; more side effects follow, such as going to the toilet at night and falls. Ask whether a new problem could be caused by a medicine, and report to the prescriber, who may change medicine A instead of adding medicine B. After Rochon and Gurwitz, 1997.', b, 380)

b = T(400, 26, 'A medicine review, step by step', 22, 700)
for _gi, (_gh, _gs) in enumerate([('Bring all', 'every box and bottle,|also from the market'), ('List', 'name, strength, how it|is really taken, reason'), ('Ask', 'side effects, problems|with taking them'), ('Look', 'duplicates, interactions,|harmful groups'), ('Report', 'questions for|the prescriber'), ('Simplify', 'a plan, a box,|teach the family')]):
    _gx, _gy = 20+(_gi % 3)*258, 52+(_gi//3)*160
    b += B(_gx, _gy, 244, 146, GBL if _gi < 3 else GYL, 12) + _gnum(_gx+30, _gy+28, _gi+1, NAVY) + T(_gx+134, _gy+28, _gh, 17, 700) + T(_gx+122, _gy+92, _gs, 14)
b += T(400, 390, 'Only the prescriber starts, changes or stops a medicine.', 15.5, 700, GRD)
save('ga05-review', 5, 'The medicine review', 'Six steps of a medicine review: 1, bring every box and bottle, also from the market; 2, list each name, strength, how it is really taken and the reason; 3, ask about side effects and problems with taking them; 4, look for duplicates, interactions and harmful groups; 5, report questions to the prescriber; 6, simplify with a plan and a box, and teach the family. Only the prescriber starts, changes or stops a medicine.', b, 405)

# ---------- 6 ----------
b = T(400, 26, 'The ICF model (WHO, 2001)', 22, 700)
b += B(250, 50, 300, 54, NAVY, 12) + T(400, 77, 'Health condition: stroke', 16, 700, '#fff')
for _gi, (_gh, _gs, _gf, _ghf) in enumerate([('Body function', 'weak right arm|and leg', GBL, GBD), ('Activities', 'cannot walk or|dress alone', GYL, GYD), ('Participation', 'cannot farm or|go to the mosque', GGL, GGD)]):
    _gx = 20+_gi*258
    b += _gcard(_gx, 140, 244, 120, _gh, _gs, _gf, _ghf, 14.5) + L(400, 106, _gx+122, 136, c=GGY, w=2)
b += _gcard(20, 290, 370, 110, 'Environment', 'no ramp; a caring wife;|a community health worker', GTL, GTD, 14.5)
b += _gcard(410, 290, 370, 110, 'Personal factors', 'age 64, a farmer,|strong faith', GPL, GPD, 14.5)
b += L(205, 288, 205, 262, c=GGY, w=2) + L(595, 288, 595, 262, c=GGY, w=2)
save('ga06-icf', 6, 'The ICF model', 'The ICF model of WHO, 2001, with Mr. Omar as the example. The health condition is a stroke. Body function: weak right arm and leg. Activities: he cannot walk or dress alone. Participation: he cannot farm or go to the mosque. These are all linked. Environment: no ramp, a caring wife, a community health worker. Personal factors: age 64, a farmer, strong faith.', b, 415)

b = T(400, 26, 'From a vague goal to a SMART goal', 22, 700)
b += B(20, 56, 230, 80, GRL, 12) + T(135, 96, '"Walk better"', 18, 700, GRD) + _garr(256, 96, 296, 96)
b += B(302, 56, 478, 80, GGL, 12) + T(541, 84, '"Walk to the yard with a frame and', 15.5, 700, GGD) + T(541, 108, 'one helper, within four weeks"', 15.5, 700, GGD)
for _gi, (_gl, _gh, _gs) in enumerate([('S', 'Specific', 'to the yard'), ('M', 'Measurable', 'with a frame,|one helper'), ('A', 'Achievable', 'he can stand|already'), ('R', 'Relevant', 'he wants to sit|with neighbours'), ('T', 'Timed', 'within four|weeks')]):
    _gx = 20+_gi*154
    b += B(_gx, 166, 144, 170, GBL, 12) + O(_gx+72, 196, 20, NAVY) + T(_gx+72, 196, _gl, 18, 700, '#fff') + T(_gx+72, 238, _gh, 15, 700) + T(_gx+72, 290, _gs, 14)
b += T(400, 368, 'The person chooses what matters; the team helps to make it SMART.', 15.5, 700, GGY)
save('ga06-goals', 6, 'SMART goals', 'A vague goal, walk better, becomes a SMART goal: walk to the yard with a frame and one helper within four weeks. Specific: to the yard. Measurable: with a frame and one helper. Achievable: he can already stand. Relevant: he wants to sit with his neighbours. Timed: within four weeks. The person chooses what matters, and the team helps to make it SMART.', b, 385)

b = T(400, 26, 'Moving safely after a stroke', 22, 700)
b += _gcard(20, 52, 370, 250, 'Lying on the weak side', '', GBL, GBD)
for _gi, _gs in enumerate(['Head on a pillow', 'Weak shoulder brought forward,|not lain on', 'Weak arm out, palm up', 'Strong leg bent forward|on a pillow']):
    b += _gnum(46, 112+_gi*46, _gi+1, GBD, 12) + T(66, 112+_gi*46, _gs, 14.5, 400, INK, 'start')
b += _gcard(410, 52, 370, 250, 'Bed to chair', '', GGL, GGD)
for _gi, _gs in enumerate(['Chair on the strong side', 'Feet flat, lean forward', 'Support at the hips', 'Turn on the strong leg,|sit down slowly']):
    b += _gnum(436, 112+_gi*46, _gi+1, GGD, 12) + T(456, 112+_gi*46, _gs, 14.5, 400, INK, 'start')
b += B(20, 318, 760, 64, GRL, 12) + T(400, 350, 'Never pull or lift by the weak arm: it damages the shoulder.', 16, 700, GRD)
save('ga06-position', 6, 'Positioning and moving after a stroke', 'Two cards. Lying on the weak side: head on a pillow; weak shoulder brought forward and not lain on; weak arm out with the palm up; strong leg bent forward on a pillow. Moving from bed to chair: chair on the strong side; feet flat and lean forward; support at the hips; turn on the strong leg and sit down slowly. Never pull or lift by the weak arm, because it damages the shoulder.', b, 395)

b = T(400, 26, 'Using a walking stick', 22, 700)
b += O(170, 90, 26, SKIN) + L(170, 118, 170, 250, c=SKY, w=36) + L(150, 250, 140, 380, c=NAVY, w=20) + L(190, 250, 196, 380, c='#9fb6cf', w=20)
b += L(155, 136, 120, 200, 114, 244, c=SKIN, w=14) + L(114, 248, 110, 380, c=GYD, w=7) + B(100, 378, 20, 10, INK, 3)
b += L(185, 136, 210, 200, 214, 244, c=SKIN, w=14)
b += T(110, 410, 'stick', 14, 700, GYD) + T(205, 410, 'weak leg', 14, 700, GGY) + T(140, 46, '', 12)
b += L(226, 244, 256, 244, c=HOT, w=2, dash='4 4') + T(262, 244, 'top of the stick|at the wrist crease', 14, 700, HOT, 'start')
b += _gcard(440, 270, 340, 140, 'Remember', 'Hold it in the hand opposite|the weak leg; move them together.|A rubber tip that is not worn.', GYL, GYD, 14)
b += B(440, 60, 340, 190, GBL, 12) + T(610, 86, 'Assistive products', 16.5, 700, GBD) + T(610, 168, 'More than 2.5 billion people|need at least one: glasses, hearing|aids, wheelchairs, sticks, frames.||WHO and UNICEF, 2022', 14)
save('ga06-devices', 6, 'Walking stick and assistive products', 'A person stands with a walking stick in the hand opposite the weak leg. The top of the stick is at the level of the wrist crease. Remember: hold the stick in the hand opposite the weak leg and move them together, with a rubber tip that is not worn. More than 2.5 billion people need at least one assistive product, such as glasses, hearing aids, wheelchairs, sticks and frames. Source: WHO and UNICEF, 2022.', b, 425)

# ---------- 7 ----------
b = T(400, 26, 'Palliative care starts early', 22, 700)
b += P('M60 60 L740 60 L740 70 L60 230 Z', '#b9d6f5') + P('M60 230 L740 70 L740 230 Z', '#bfe6c9')
b += T(80, 100, 'Treatment to control the disease', 16, 700, GBD, 'start') + T(720, 200, 'Palliative care', 16, 700, GGD, 'end')
b += T(60, 270, 'diagnosis', 14, 700, INK, 'start') + T(740, 270, 'death', 14, 700, INK, 'end') + T(740, 294, 'then bereavement support for the family', 14, 700, GPD, 'end')
b += _garr(60, 250, 740, 250, w=2.5)
b += B(20, 312, 760, 96, GYL, 12) + T(400, 336, 'About 56.8 million people need palliative care each year;', 15.5, 700, GYD) + T(400, 364, 'only about 14% of those who need it receive it.', 15.5, 700, GYD) + T(400, 392, 'WHO, Palliative care fact sheet, 2020.', 13.5, 400, GGY)
save('ga07-model', 7, 'Palliative care alongside treatment', 'A drawing of time from diagnosis to death. At first most care aims to control the disease, and a small part is palliative care. As the illness advances, palliative care grows larger. Support continues for the family in bereavement. About 56.8 million people need palliative care each year, and only about 14 percent of those who need it receive it. Source: WHO, Palliative care fact sheet, 2020.', b, 420)

b = T(400, 26, 'Assess pain, and the whole person', 22, 700)
b += _gcard(20, 52, 340, 250, 'PAINAD: 0 to 10', '', GBL, GBD)
for _gi, _gs in enumerate(['Breathing', 'Negative sounds', 'Face', 'Body language', 'Consolability']):
    b += O(50, 108+_gi*36, 7, GBD) + T(68, 108+_gi*36, _gs, 15.5, 400, INK, 'start')
b += T(190, 290, 'each 0 to 2 (Warden and colleagues, 2003)', 13, 400, GGY)
b += O(590, 176, 50, NAVY) + T(590, 176, 'Total|pain', 15, 700, '#fff')
for _gi, (_gs, _gx, _gy, _gf) in enumerate([('Body', 590, 76, GRL), ('Mind', 730, 176, GYL), ('Family and|social life', 590, 276, GGL), ('Spirit', 450, 176, GPL)]):
    b += B(_gx-62, _gy-30, 124, 60, _gf, 12) + T(_gx, _gy, _gs, 14.5, 700)
b += B(20, 318, 760, 64, '#f6f8fb', 12) + T(400, 350, 'Ask, use a scale, watch the face and body, and ask again after relief.', 15, 700)
save('ga07-pain', 7, 'Assessing pain', 'On the left, PAINAD for people who cannot say their pain, scored 0 to 10: breathing, negative sounds, face, body language and consolability, each 0 to 2, after Warden and colleagues, 2003. On the right, total pain in the centre, with four parts around it: body, mind, family and social life, and spirit. Ask, use a scale, watch the face and body, and ask again after relief.', b, 395)

b = T(400, 26, 'Relieving pain', 22, 700)
for _gi, (_gs, _gc) in enumerate([('Step 1: non-opioid', '#7fc7a2'), ('Step 2: opioid for|mild to moderate pain', '#f2c14e'), ('Step 3: opioid for|moderate to severe pain', '#ef8a62')]):
    b += B(40+_gi*30, 300-_gi*80, 360-_gi*60, 70, _gc, 8) + T(220, 335-_gi*80, _gs, 14.5, 700)
b += T(220, 392, 'The WHO ladder (1986): a useful picture', 13.5, 400, GGY)
b += _gcard(430, 52, 350, 330, 'WHO principles, 2018', '', GBL, GBD)
for _gi, (_gh, _gs) in enumerate([('By mouth', 'whenever possible'), ('By the clock', 'regular times'), ('For the individual', 'the dose that works'), ('Attention to detail', 'plan, side effects')]):
    b += T(452, 116+_gi*66, _gh, 16, 700, INK, 'start') + T(452, 140+_gi*66, _gs, 14, 400, GGY, 'start')
b += T(605, 370, 'Doses: prescriber and national formulary', 12.5, 700, GRD)
save('ga07-ladder', 7, 'Pain relief', 'On the left, the WHO pain ladder of 1986 as a useful picture: step 1, a non-opioid; step 2, an opioid for mild to moderate pain; step 3, an opioid for moderate to severe pain. On the right, the four WHO principles of 2018: by mouth whenever possible; by the clock at regular times; for the individual, with the dose that works; with attention to detail, with a plan and prevention of side effects. Doses are set by the prescriber with the national formulary.', b, 405)

b = T(400, 26, 'Caring for a cancer wound', 22, 700)
for _gi, (_gh, _gs, _gf, _ghf) in enumerate([('Comfort', 'pain relief before|changes; gentle hands', GBL, GBD), ('Smell', 'clean gently; an|absorbent dressing;|ask about a medicine', GYL, GYD), ('Bleeding', 'non-stick dressing;|press gently; report', GRL, GRD), ('Dignity', 'privacy; plan for|visitors; listen', GPL, GPD)]):
    b += _gcard(20+(_gi % 2)*390, 52+(_gi//2)*160, 370, 146, _gh, _gs, _gf, _ghf, 14.5)
b += T(400, 392, 'The aim is comfort and dignity, not healing.', 16, 700, GGY)
save('ga07-wound', 7, 'Fungating wounds', 'Four cards for the care of a cancer wound. Comfort: pain relief before dressing changes and gentle hands. Smell: clean gently, use an absorbent dressing and ask the prescriber about a medicine. Bleeding: a non-stick dressing, press gently and report. Dignity: privacy, a plan for visitors and listening. The aim is comfort and dignity, not healing.', b, 410)

# ---------- 8 ----------
b = T(400, 26, 'SPIKES: six steps for serious news', 22, 700)
for _gi, (_gl, _gh, _gs) in enumerate([('S', 'Setting', 'private, sit down,|people chosen'), ('P', 'Perception', '"What do you|understand?"'), ('I', 'Invitation', '"How much would|you like to know?"'), ('K', 'Knowledge', 'a warning, plain|words, small parts'), ('E', 'Emotions', 'pause; respond|with empathy'), ('S', 'Strategy', 'next steps|and summary')]):
    _gx = 20+_gi*128
    b += B(_gx, 60, 118, 230, (GBL, GYL, GGL, GTL, GRL, GPL)[_gi], 12) + O(_gx+59, 92, 22, NAVY) + T(_gx+59, 92, _gl, 19, 700, '#fff') + T(_gx+59, 140, _gh, 14.5, 700) + T(_gx+59, 210, _gs, 12.5)
b += T(400, 326, 'Baile and colleagues, 2000. Ask, tell, then ask again.', 14.5, 700, GGY)
save('ga08-spikes', 8, 'SPIKES', 'Six steps for sharing serious news. Setting: a private place, sit down, with the people the patient chooses. Perception: ask what the person understands. Invitation: ask how much they would like to know. Knowledge: a warning, plain words, small parts. Emotions: pause and respond with empathy. Strategy and summary: next steps. After Baile and colleagues, 2000. Ask, tell, then ask again.', b, 345)

b = T(400, 26, 'When the family asks you not to tell', 22, 700)
for _gi, _gs in enumerate(['Thank them and listen', 'Explore why: fear, love, culture, faith', 'Explain: no forcing, and no lying', 'Agree to ask the patient what he wants to know', 'Plan the talk together with the team']):
    _gy = 60+_gi*62
    b += B(120, _gy, 560, 50, (GBL, GYL, GRL, GGL, GPL)[_gi], 25) + _gnum(150, _gy+25, _gi+1, NAVY) + T(420, _gy+25, _gs, 15.5, 700)
    if _gi < 4: b += _garr(400, _gy+51, 400, _gy+60, w=2.5)
b += T(400, 392, 'The patient decides how much to know and who is told.', 15.5, 700, GGY)
save('ga08-family', 8, 'When the family asks you not to tell', 'Five steps. 1, thank the family and listen. 2, explore why they ask: fear, love, culture or faith. 3, explain that you will not force news and will not lie. 4, agree to ask the patient what he wants to know. 5, plan the talk together with the team. The patient decides how much to know and who is told.', b, 410)

# ---------- 9 ----------
b = T(400, 26, 'Ask about faith and customs; do not guess', 22, 700)
b += B(20, 52, 760, 56, NAVY, 12) + T(400, 80, '"What is important to you and your family at this time?"', 16.5, 700, '#fff')
b += _gcard(20, 124, 370, 230, 'Many Muslim families wish', 'family present; the Qur\'an|the shahada, gently|facing the qibla if possible|washing by Muslims|of the same sex|burial as soon as possible', GGL, GGD, 14.5)
b += _gcard(410, 124, 370, 230, 'Other faiths and customs', 'a priest or faith leader|prayers and readings|who may touch the body|clothes, music, silence|no religion: own customs', GPL, GPD, 14.5)
b += T(400, 384, 'Practices differ between families, so always ask.', 16, 700, GGY)
save('ga09-faith', 9, 'Faith and customs at the end of life', 'A question at the top: what is important to you and your family at this time? Many Muslim families wish the family to be present and to read the Qur\'an, the shahada gently, facing the qibla if possible, washing by Muslims of the same sex, and burial as soon as possible. Other faiths and customs may wish a priest or faith leader, prayers and readings, rules about who may touch the body, clothes, music or silence; people with no religion have their own customs. Practices differ between families, so always ask.', b, 400)

b = T(400, 26, 'Grief moves back and forth', 22, 700)
b += _gcard(20, 52, 300, 200, 'Facing the loss', 'crying, remembering,|longing, visiting|the grave', GBL, GBD, 15)
b += _gcard(480, 52, 300, 200, 'Rebuilding life', 'work, new roles,|caring for children,|seeing friends', GGL, GGD, 15)
b += _garr(330, 120, 470, 120, w=4) + _garr(470, 184, 330, 184, w=4)
b += T(400, 100, 'back', 14, 700, GGY) + T(400, 210, 'and forth', 14, 700, GGY)
b += B(20, 272, 760, 116, GRL, 12) + T(400, 296, 'Needs more help:', 16, 700, GRD) + T(400, 334, 'intense longing and pain for six months or more that|disrupt daily life; depression; thoughts of suicide', 14.5)
b += T(400, 412, 'Dual process model: Stroebe and Schut, 1999. Prolonged grief: WHO ICD-11.', 13.5, 400, GGY)
save('ga09-grief', 9, 'The dual process model of grief', 'Two cards with arrows between them. Facing the loss: crying, remembering, longing, visiting the grave. Rebuilding life: work, new roles, caring for children, seeing friends. Grieving people move back and forth between the two, and both are healthy. Grief needs more help when intense longing and pain last six months or more and disrupt daily life, or with depression or thoughts of suicide. Dual process model after Stroebe and Schut, 1999; prolonged grief in WHO ICD-11.', b, 425)

b = T(400, 26, 'The needs of a family caregiver', 22, 700)
b += O(400, 228, 62, HOT) + T(400, 228, 'The|carer', 17, 700, '#fff')
for _gi, (_gh, _gs, _gf) in enumerate([('Skills', 'teach and|teach back', GBL), ('Information', 'what to expect,|whom to call', GYL), ('Rest', 'share care,|respite', GGL), ('Own health', 'sleep, food,|a check-up', GTL), ('Feelings', 'listen; counselling', GPL), ('Money', 'social support,|zakat, charity', GRL), ('Family', 'a meeting to|share tasks', '#f6f8fb')]):
    _ga = -_gmath.pi/2 + _gi*2*_gmath.pi/7
    _gx, _gy = 400+270*_gmath.cos(_ga), 228+142*_gmath.sin(_ga)
    b += L(400+62*_gmath.cos(_ga), 228+62*_gmath.sin(_ga), _gx-60*_gmath.cos(_ga), _gy-34*_gmath.sin(_ga), c=GGY, w=2, dash='5 5')
    b += B(_gx-84, _gy-38, 168, 76, _gf, 12) + T(_gx, _gy-18, _gh, 15, 700) + T(_gx, _gy+14, _gs, 13)
b += T(400, 412, 'Ask in private. The Zarit Burden Interview measures strain (Zarit and colleagues, 1980).', 13.5, 400, GGY)
save('ga09-carer', 9, 'Caregiver needs', 'The carer in the centre, with seven needs around: skills, by teaching and teach-back; information on what to expect and whom to call; rest, by sharing care and respite; own health, with sleep, food and a check-up; feelings, by listening and counselling; money, with social support, zakat and charity; family, with a meeting to share tasks. Ask in private. The Zarit Burden Interview measures carer strain, after Zarit and colleagues, 1980.', b, 425)
