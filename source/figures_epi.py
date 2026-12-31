"""Own diagrams for EPI201 Epidemiology. Loaded by figures.py."""
EGL, ERL, EBL, EYL, EPL = '#dff3e6', '#fde3de', '#e3effc', '#fff4cc', '#ece6fb'
EGD, ERD, EBD, EYD, EPD, EGY = '#1d6b3f', '#a3261a', '#1b4f8a', '#7a5b00', '#5b3a9c', '#41536b'
def _ecard(x, y, w, h, head, txt, f=EBL, hf=NAVY, z=15, hz=16.5):
    return B(x, y, w, h, f, 12) + B(x, y, w, 36, hf, 12) + B(x, y+24, w, 12, hf, 0) + T(x+w/2, y+18, head, hz, 700, '#fff') + (T(x+w/2, y+36+(h-36)/2, txt, z) if txt else '')
def _earr(*p, c=INK, w=3.5, dash=''): return L(*p, c=c, w=w, arr=True, dash=dash)
def _epill(x, y, w, s, f=EYL, z=15, h=32, tc=INK): return B(x-w/2, y-h/2, w, h, f, h/2, INK, 1.5) + T(x, y, s, z, 700, tc)
def _eaxes(ox, oy, w, h, xl='', yl=''):
    return L(ox, oy, ox+w, oy, w=2.5) + L(ox, oy, ox, oy-h, w=2.5) + (T(ox+w/2, oy+34, xl, 14.5, 700) if xl else '') + (T(ox, oy-h-14, yl, 14, 700, INK, 'start') if yl else '')
def _ebars(ox, oy, vals, bw, gap, k, cols, labs=None, z=13):
    out = ''
    for ei, ev in enumerate(vals):
        ex = ox+gap+ei*(bw+gap); out += B(ex, oy-ev*k, bw, ev*k, cols[ei % len(cols)], 3)
        if labs: out += T(ex+bw/2, oy+16, labs[ei], z)
    return out

# ---------- 1 ----------
b = T(400, 26, 'Snow’s map: deaths cluster around one pump', 21, 700)
b += B(30, 50, 740, 330, '#f6f8fb', 14)
for ey in (110, 200, 290):
    b += B(40, ey, 720, 16, '#d8dee8', 3)
for ex in (150, 330, 520, 690):
    b += B(ex, 58, 16, 314, '#d8dee8', 3)
import random as _erand
_erng = _erand.Random(7)
for ei in range(70):
    er = abs(_erng.gauss(0, 1))*55; ea = _erng.uniform(0, 6.283)
    import math as _emath
    b += O(338+er*_emath.cos(ea)*1.4, 208+er*_emath.sin(ea), 5, HOT)
for (ex, ey) in ((120, 75), (470, 90), (250, 345), (600, 200), (430, 360), (700, 160)):
    b += O(ex, ey, 5, HOT)
b += B(258, 152, 160, 26, '#fff', 6, NAVY, 1.5) + T(338, 165, 'Broad Street pump', 14, 700, NAVY) + O(338, 208, 13, NAVY, '#fff', 3)
for (ex, ey) in ((95, 330), (640, 95), (700, 330)):
    b += O(ex, ey, 10, '#9fb6cf', '#fff', 2) + B(ex-44, ey+14, 88, 22, '#fff', 5) + T(ex, ey+25, 'other pump', 12.5, 700, EGY)
b += B(560, 236, 150, 44, '#fff', 8, INK, 1) + T(635, 258, 'Brewery: few deaths', 13.5, 700, EGD)
b += O(60, 410, 6, HOT) + T(72, 410, 'one death', 14, 400, INK, 'start') + O(200, 410, 10, NAVY) + T(216, 410, 'water pump', 14, 400, INK, 'start')
b += T(560, 410, 'Drawing after Snow, 1854; not to scale', 13.5, 400, EGY)
save('ep01-snow', 1, 'Snow’s map of cholera deaths', 'A street map in the style of John Snow’s 1854 map of London. Red dots, each one death from cholera, cluster closely around the Broad Street pump in the centre. Three other pumps further away have few deaths near them. A brewery near the pump, with its own well, had few deaths. The drawing is not to scale.', b, 430)

b = T(400, 26, 'The prevention paradox', 22, 700)
b += _ecard(40, 56, 330, 300, 'Few people at high risk', '', ERL, ERD)
b += _ecard(430, 56, 330, 300, 'Many people at low risk', '', EBL, NAVY)
for ei in range(10):
    b += O(80+(ei % 5)*62, 140+(ei//5)*60, 16, '#f3b3a8' if ei >= 3 else ERD)
b += T(205, 270, '1,000 mothers at high risk|risk 30% → 300 babies', 15, 700, ERD)
for ei in range(50):
    b += O(456+(ei % 10)*30, 116+(ei//10)*28, 9, NAVY if ei in (4, 17, 31) else '#9fc4ec')
b += T(595, 270, '9,000 mothers at low risk|risk 5% → 450 babies', 15, 700, NAVY)
b += T(400, 390, 'More cases come from the large group at small risk.', 16.5, 700, EGY)
b += T(400, 416, 'Invented numbers. After Rose, 1985.', 13.5, 400, EGY)
save('ep01-paradox', 1, 'The prevention paradox', 'Two panels. On the left, 1,000 mothers at high risk, with a 30 percent risk, give 300 babies with low birth weight. On the right, 9,000 mothers at low risk, with a 5 percent risk, give 450 babies. More cases come from the large group at small risk. The numbers are invented, after Rose, 1985.', b, 430)

b = T(400, 26, 'Levels of prevention along the course of disease', 21, 700)
b += _earr(50, 120, 760, 120, w=5)
for (ex, s) in ((90, 'Risk factors|in society'), (260, 'People|at risk'), (430, 'Disease|without signs'), (600, 'Signs and|illness')):
    b += O(ex+40, 120, 9, NAVY) + T(ex+40, 80, s, 14, 700)
for ei, (h, s, f, hf) in enumerate([('Primordial', 'laws, safe water,|tobacco tax', EPL, EPD), ('Primary', 'vaccines, nets,|hand washing', EGL, EGD), ('Secondary', 'screening,|early treatment', EYL, EYD), ('Tertiary', 'rehabilitation,|foot care in diabetes', ERL, ERD)]):
    ex = 50+ei*178
    b += L(ex+80, 129, ex+80, 168, w=2.5) + _ecard(ex, 168, 160, 140, h, s, f, hf, 14.5)
b += _ecard(230, 330, 340, 70, 'Quaternary', 'protect patients from too much care', SOFT, EGY, 14)
save('ep01-prevention', 1, 'Levels of prevention', 'An arrow from risk factors in society, to people at risk, to disease without signs, to signs and illness. Below it, four cards: primordial prevention, such as laws, safe water and tobacco tax; primary prevention, such as vaccines, nets and hand washing; secondary prevention, such as screening and early treatment; and tertiary prevention, such as rehabilitation and foot care in diabetes. A fifth card, quaternary prevention, protects patients from too much care.', b, 420)

# ---------- 2 ----------
b = T(400, 26, 'The epidemiological triad', 22, 700)
b += P('M400 80L640 360H160Z', '#eef4fb') + L(400, 80, 640, 360, 160, 360, 400, 80, c=SKY, w=4)
b += _ecard(300, 52, 200, 92, 'Agent', 'germ, toxin,|dose', ERL, ERD, 14)
b += _ecard(80, 300, 200, 100, 'Host', 'age, immunity,|nutrition, habits', EGL, EGD, 14)
b += _ecard(520, 300, 200, 100, 'Environment', 'water, housing,|climate, crowding', EBL, NAVY, 14)
b += _epill(400, 262, 150, 'Disease', EYL, 16, 36)
b += T(400, 210, 'Vector or vehicle|(mosquito, water, food)', 13.5, 700, EGY)
save('ep02-triad', 2, 'The epidemiological triad', 'A triangle. At the top, the agent: a germ, a toxin, and its dose. At the bottom left, the host: age, immunity, nutrition and habits. At the bottom right, the environment: water, housing, climate and crowding. Disease is in the middle, where they meet, often through a vector or vehicle such as a mosquito, water or food.', b, 420)

import math as _em2
def _epie(cx, cy, r, parts):
    out = ''; a0 = -_em2.pi/2
    for (fr, col, elab) in parts:
        a1 = a0+fr*2*_em2.pi
        x0, y0e, x1, y1e = cx+r*_em2.cos(a0), cy+r*_em2.sin(a0), cx+r*_em2.cos(a1), cy+r*_em2.sin(a1)
        out += f'<path d="M{cx} {cy} L{x0:.1f} {y0e:.1f} A{r} {r} 0 {1 if fr > 0.5 else 0} 1 {x1:.1f} {y1e:.1f} Z" fill="{col}" stroke="#fff" stroke-width="3"/>'
        am = (a0+a1)/2; out += T(cx+r*0.6*_em2.cos(am), cy+r*0.6*_em2.sin(am), elab, 12.5, 700, '#fff' if col in (ERD, NAVY, EGD, EPD) else INK)
        a0 = a1
    return out
b = T(400, 26, 'Three sufficient causes of tuberculosis', 22, 700)
for ei, parts in enumerate([[(0.34, ERD, 'Bacterium'), (0.33, NAVY, 'HIV'), (0.33, '#9fc4ec', 'Crowding')],
                            [(0.34, ERD, 'Bacterium'), (0.33, EGD, 'Malnutrition'), (0.33, '#bfe3cb', 'Smoking')],
                            [(0.34, ERD, 'Bacterium'), (0.33, EPD, 'Diabetes'), (0.33, SUN, 'Silica dust')]]):
    b += _epie(140+ei*260, 200, 100, parts) + T(140+ei*260, 330, f'Pie {ei+1}', 16, 700)
b += B(60, 360, 680, 56, EYL, 10) + T(400, 388, 'The bacterium is in every pie: a necessary cause.|Remove any one slice, and that pie cannot form.', 15, 700, EYD)
save('ep02-pies', 2, 'Component causes', 'Three pies, each a sufficient cause of tuberculosis. Every pie has the bacterium as one slice. Pie 1 adds HIV and crowding; pie 2 adds malnutrition and smoking; pie 3 adds diabetes and silica dust. The bacterium is in every pie, so it is a necessary cause. Removing any one slice stops that pie from forming.', b, 430)

b = T(400, 26, 'Natural history of disease', 22, 700)
for ei, (h, s, f, hf) in enumerate([('Susceptible', 'exposed|or at risk', EBL, NAVY), ('Subclinical', 'changes, no signs|found by a test', EYL, EYD), ('Clinical', 'signs and|symptoms', ERL, ERD), ('Outcome', 'recovery, disability|or death', SOFT, EGY)]):
    ex = 30+ei*190
    b += _ecard(ex, 60, 170, 120, h, s, f, hf, 14)
    if ei < 3: b += _earr(ex+172, 120, ex+188, 120)
b += L(80, 230, 760, 230, w=2.5)
b += O(200, 230, 8, ERD) + T(200, 256, 'infection', 13.5, 700)
b += O(420, 230, 8, NAVY) + T(420, 256, 'infectious', 13.5, 700)
b += O(560, 230, 8, EYD) + T(560, 256, 'first symptoms', 13.5, 700)
b += L(200, 290, 420, 290, c=NAVY, w=5) + T(310, 310, 'latent period', 14, 700, NAVY)
b += L(200, 340, 560, 340, c=EYD, w=5) + T(380, 360, 'incubation period', 14, 700, EYD)
b += L(420, 390, 720, 390, c=ERD, w=5) + T(570, 410, 'infectious period', 14, 700, ERD)
b += T(400, 440, 'If infectiousness starts before symptoms, spread starts unseen.', 15, 700, EGY)
save('ep02-history', 2, 'Natural history of disease', 'Four stages in a row: susceptible, exposed or at risk; subclinical, with changes but no signs, found by a test; clinical, with signs and symptoms; and outcome, recovery, disability or death. Below, a time line marks infection, the start of being infectious and the first symptoms. The latent period runs from infection to being infectious, the incubation period from infection to the first symptoms, and the infectious period after that. If infectiousness starts before symptoms, spread starts unseen.', b, 460)

b = T(400, 26, 'The iceberg of disease', 22, 700)
b += B(0, 150, 800, 300, '#dcecfb', 0) + L(0, 150, 800, 150, c=SKY, w=3)
b += P('M400 70L470 150H330Z', '#eef6fd') + L(330, 150, 400, 70, 470, 150, c=NAVY, w=2.5)
b += P('M330 150H470L600 300L560 420H240L200 300Z', '#b9d6f2')
b += T(560, 100, 'Seen in health facilities:|severe cases, deaths', 15, 700, NAVY, 'start')
b += T(400, 210, 'Mild illness, not seen', 15, 700)
b += T(400, 280, 'Early disease without signs', 15, 700)
b += T(400, 350, 'Infection without illness', 15, 700)
b += T(120, 300, 'Found by|surveys and|testing', 15, 700, EGD)
b += T(680, 300, 'Polio: many|silent infections|for each paralysed child', 13.5, 700, ERD)
save('ep02-iceberg', 2, 'The iceberg of disease', 'An iceberg. The small tip above the water is what health facilities see: severe cases and deaths. Below the surface are mild illness that is not seen, early disease without signs, and infection without illness, which surveys and testing can find. For polio, there are many silent infections for each paralysed child.', b, 440)

# ---------- 3 ----------
b = T(400, 26, 'The bath: prevalence, incidence and duration', 21, 700)
b += B(330, 56, 140, 34, EGY, 6) + B(390, 90, 20, 40, EGY, 4)
b += T(520, 78, 'Incidence: new cases flow in', 15, 700, EGD, 'start')
for ey in range(136, 190, 12): b += L(400, ey, 400, ey+6, c=SKY, w=4)
b += P('M180 190H620L590 360H210Z', '#ffffff') + L(180, 190, 210, 360, 590, 360, 620, 190, w=4)
b += P('M190 245H610L590 360H210Z', '#9fc4ec')
b += T(400, 300, 'Prevalence: the water in the bath', 17, 700, NAVY)
b += B(560, 360, 26, 30, EGY, 4) + _earr(573, 392, 573, 420, c=ERD)
b += T(600, 410, 'Recovery or death:|cases leave', 15, 700, ERD, 'start')
b += T(140, 410, 'A longer stay in the bath|(longer duration) raises prevalence', 14, 700, EGY)
save('ep03-bathtub', 3, 'The bath of prevalence', 'A bath. Water flows in from the tap: incidence, the new cases. The water in the bath is the prevalence. Water leaves through the drain: recovery or death. If cases stay longer in the bath, because they live longer without cure, the prevalence rises.', b, 440)

b = T(400, 26, 'Person-time: add the years at risk', 22, 700)
ox, oy = 150, 330
b += _eaxes(ox, oy, 560, 260, 'Years since the study began')
for ei in range(6): b += L(ox+ei*100, oy, ox+ei*100, oy+6, w=2) + T(ox+ei*100, oy+18, str(ei), 13)
for ei, (nm, st, yr, ev) in enumerate([('A', 0, 5, 'end'), ('B', 0, 3, 'inj'), ('C', 0, 4, 'left'), ('D', 1, 2, 'inj'), ('E', 4, 1, 'end')]):
    ey = 100+ei*46
    b += T(ox-24, ey, f'Worker {nm}', 14, 700, INK, 'end') + L(ox+st*100, ey, ox+(st+yr)*100, ey, c=SKY, w=10)
    b += T(ox+(st+yr)*100+14, ey, f'{yr}', 14, 700, NAVY, 'start')
    if ev == 'inj': b += O(ox+(st+yr)*100, ey, 10, HOT, '#fff', 2)
    if ev == 'left': b += T(ox+(st+yr)*100+34, ey, 'moved', 12.5, 400, EGY, 'start')
b += O(170, 398, 9, HOT) + T(186, 398, 'injury', 14, 400, INK, 'start')
b += B(300, 382, 440, 34, EYL, 10) + T(520, 399, '2 injuries ÷ 15 person-years = 13.3 for each 100', 15, 700, EYD)
save('ep03-persontime', 3, 'Person-time', 'Five health workers on a time line of 5 years. Worker A is followed 5 years; B 3 years, then an injury; C 4 years, then moved away; D joins at year 1 and has an injury after 2 years; E joins at year 4 and is followed 1 year. Together they give 15 person-years. 2 injuries divided by 15 person-years is 13.3 for each 100 person-years.', b, 430)

# ---------- 4 ----------
b = T(400, 26, 'Crude and age-standardised death rates', 22, 700)
ox, oy = 90, 330
b += _eaxes(ox, oy, 640, 260, '', 'Deaths for each 1,000 people')
for ev in (0, 4, 8, 12):
    b += L(ox-6, oy-ev*20, ox, oy-ev*20, w=2) + T(ox-12, oy-ev*20, str(ev), 13, 400, INK, 'end')
for ei, (elab, va, vb) in enumerate([('Crude rate', 5.3, 11.3), ('Standardised rate', 8.1, 6.7)]):
    ex = ox+70+ei*300
    b += B(ex, oy-va*20, 80, va*20, SKY, 4) + T(ex+40, oy-va*20-14, f'A {va}', 15, 700, NAVY)
    b += B(ex+100, oy-vb*20, 80, vb*20, HOT, 4) + T(ex+140, oy-vb*20-14, f'B {vb}', 15, 700, ERD)
    b += T(ex+90, oy+22, elab, 15, 700)
b += T(400, 390, 'B has more old people. For the same ages, B has fewer deaths.', 15.5, 700, EGY)
b += T(400, 414, 'Invented data, chapter 4.', 13, 400, EGY)
save('ep04-standard', 4, 'Crude and standardised rates', 'A bar chart of deaths for each 1,000 people in two districts. Crude rates: A 5.3, B 11.3. Age-standardised rates: A 8.1, B 6.7. B has more old people; for the same ages, B has fewer deaths. Invented data from chapter 4.', b, 430)

# ---------- 5 ----------
b = T(400, 26, 'Describe by person: rates by age and sex', 21, 700)
ox, oy = 100, 340
b += _eaxes(ox, oy, 640, 270, 'Age group (years)', 'New cases of tuberculosis for each 100,000')
for ev in (0, 100, 200, 300):
    b += L(ox-6, oy-ev*0.8, ox, oy-ev*0.8, w=2) + T(ox-12, oy-ev*0.8, str(ev), 13, 400, INK, 'end')
for ei, (ag, wm, mn) in enumerate([('0–14', 40, 45), ('15–24', 120, 150), ('25–44', 170, 290), ('45–64', 140, 260), ('65+', 130, 220)]):
    ex = ox+30+ei*124
    b += B(ex, oy-wm*0.8, 44, wm*0.8, '#f3a8c4', 3) + B(ex+48, oy-mn*0.8, 44, mn*0.8, NAVY, 3) + T(ex+46, oy+16, ag, 13.5)
b += B(560, 62, 22, 16, '#f3a8c4', 3) + T(590, 70, 'women', 14, 400, INK, 'start') + B(660, 62, 22, 16, NAVY, 3) + T(690, 70, 'men', 14, 400, INK, 'start')
b += T(400, 406, 'Invented pattern for teaching: always show rates by age and sex.', 13.5, 400, EGY)
save('ep05-agesex', 5, 'Rates by age and sex', 'A bar chart of new cases of tuberculosis for each 100,000 people by age group and sex. Rates are low in children and higher in adults, and higher in men than in women in each adult age group. The pattern is invented for teaching: always show rates by age and sex.', b, 420)

b = T(400, 26, 'Four patterns of time', 22, 700)
def _eline(ox, oy, pts, col=NAVY):
    return L(*[v for ei, pv in enumerate(pts) for v in (ox+ei*(300/(len(pts)-1)), oy-pv)], c=col, w=3.5)
for ei, (h, pts) in enumerate([('Secular trend: years', [90, 84, 80, 72, 66, 58, 50, 44, 38, 32]),
                               ('Cyclic: peaks every few years', [20, 70, 30, 15, 75, 25, 18, 72, 28, 16]),
                               ('Seasonal: each year', [10, 15, 50, 80, 40, 12, 14, 52, 82, 38, 12, 15]),
                               ('Short-term: an outbreak', [4, 4, 6, 60, 90, 40, 12, 5, 4, 4])]):
    ex, ey = 40+(ei % 2)*390, 170+(ei//2)*190
    b += B(ex, ey-120, 350, 150, SOFT, 12) + T(ex+175, ey-98, h, 15.5, 700) + L(ex+25, ey+10, ex+330, ey+10, w=2) + _eline(ex+25, ey, pts, [NAVY, EPD, EGD, ERD][ei])
save('ep05-time', 5, 'Patterns of time', 'Four small line graphs. A secular trend falls slowly over years. A cyclic pattern has peaks every few years. A seasonal pattern repeats each year. A short-term outbreak has one sharp peak.', b, 390)

b = T(400, 26, 'Real change or artefact?', 22, 700)
ox, oy = 90, 300
b += _eaxes(ox, oy, 300, 220, '', 'Cases recorded')
b += B(ox+40, oy-40, 80, 40, '#9fc4ec', 4) + B(ox+170, oy-200, 80, 200, HOT, 4)
b += T(ox+80, oy+18, 'Year 1', 14) + T(ox+210, oy+18, 'Year 2', 14) + T(ox+80, oy-54, '40', 15, 700) + T(ox+210, oy-214, '200', 15, 700)
b += T(240, 350, 'Tests given to every clinic in year 2', 14, 700, EGY)
ox = 480
b += _eaxes(ox, oy, 280, 220, '', 'Share of tests positive')
b += B(ox+30, oy-100, 80, 100, '#9fc4ec', 4) + B(ox+160, oy-96, 80, 96, '#9fc4ec', 4)
b += T(ox+70, oy+18, 'Year 1', 14) + T(ox+200, oy+18, 'Year 2', 14) + T(ox+70, oy-114, '5.0%', 15, 700) + T(ox+200, oy-110, '4.8%', 15, 700)
b += T(400, 396, 'Cases rose five times, but the share positive stayed the same:|more testing, not more infection.', 15, 700, ERD)
save('ep05-artefact', 5, 'Real change or artefact', 'Two bar charts. On the left, recorded cases rise from 40 in year 1 to 200 in year 2, after tests were given to every clinic. On the right, the share of tests that are positive stays about the same, 5.0 percent and 4.8 percent. Cases rose five times because of more testing, not more infection.', b, 430)

# ---------- 6 ----------
b = T(400, 26, 'The family of study designs', 22, 700)
b += _epill(400, 70, 200, 'Studies', '#fff', 17, 38)
b += L(400, 89, 400, 106, 190, 106, 190, 122, w=2.5) + L(400, 106, 610, 106, 610, 122, w=2.5)
b += _ecard(40, 124, 300, 60, 'Observational: people choose', '', EBL, NAVY, 14, 15) + _ecard(460, 124, 300, 60, 'Experimental: we decide', '', EGL, EGD, 14, 15)
b += L(190, 184, 190, 204, w=2.5)
for ei, (h, s) in enumerate([('Descrip-|tive', 'case series,|surveys'), ('Ecolo-|gical', 'groups'), ('Cross-|sectional', 'one time'), ('Case-|control', 'from|outcome|back'), ('Cohort', 'from|exposure|forward')]):
    ex = 20+ei*84
    b += B(ex, 210, 80, 150, EBL, 10, NAVY, 1.5) + T(ex+40, 246, h, 12.5, 700, NAVY) + T(ex+40, 314, s, 12, 400)
b += L(610, 184, 610, 210, w=2.5) + _ecard(500, 210, 220, 150, 'Randomised trial', 'chance decides|who gets the|intervention', EGL, EGD, 14)
b += T(400, 392, 'Weaker evidence for cause  →  stronger evidence for cause', 15, 700, EGY)
save('ep06-designs', 6, 'Study designs', 'A tree of study designs. Observational studies, where people choose their own exposure, are descriptive studies such as case series and surveys, ecological studies of groups, cross-sectional studies at one time, case-control studies going back from the outcome, and cohort studies going forward from the exposure. Experimental studies, where the investigator decides, are randomised trials in which chance decides who gets the intervention. From left to right, the evidence for cause is generally stronger.', b, 410)

b = T(400, 26, 'The two-by-two table', 22, 700)
for (ex, ey, w, h, f, s, z, tw, tc) in [(230, 60, 180, 50, NAVY, 'Cough', 16, 700, '#fff'), (420, 60, 180, 50, NAVY, 'No cough', 16, 700, '#fff'), (610, 60, 150, 50, EGY, 'Total', 16, 700, '#fff'),
                                       (40, 120, 180, 80, NAVY, 'Smokers', 16, 700, '#fff'), (40, 210, 180, 80, NAVY, 'Non-smokers', 16, 700, '#fff'),
                                       (230, 120, 180, 80, ERL, 'a = 30', 20, 700, ERD), (420, 120, 180, 80, EBL, 'b = 70', 20, 700, NAVY), (610, 120, 150, 80, SOFT, '100', 18, 700, INK),
                                       (230, 210, 180, 80, ERL, 'c = 30', 20, 700, ERD), (420, 210, 180, 80, EBL, 'd = 270', 20, 700, NAVY), (610, 210, 150, 80, SOFT, '300', 18, 700, INK)]:
    b += B(ex, ey, w, h, f, 8) + T(ex+w/2, ey+h/2, s, z, tw, tc)
b += B(40, 310, 720, 100, EYL, 12)
b += T(400, 336, 'Prevalence: smokers 30 ÷ 100 = 30%;  non-smokers 30 ÷ 300 = 10%', 15.5, 700, EYD)
b += T(400, 366, 'Prevalence ratio = 30% ÷ 10% = 3.0', 16.5, 700, EYD)
b += T(400, 394, 'Prevalence odds ratio = (a × d) ÷ (b × c) = 8,100 ÷ 2,100 = 3.86', 15.5, 700, EYD)
save('ep06-table', 6, 'The two-by-two table', 'A two-by-two table of smoking and cough. Smokers: 30 with cough, a, and 70 without, b; total 100. Non-smokers: 30 with cough, c, and 270 without, d; total 300. Prevalence is 30 percent in smokers and 10 percent in non-smokers. The prevalence ratio is 3.0. The prevalence odds ratio is a times d divided by b times c, 8,100 divided by 2,100, which is 3.86.', b, 420)

b = T(400, 26, 'An ecological study: one point for each country', 21, 700)
ox, oy = 110, 340
b += _eaxes(ox, oy, 560, 270, 'Average salt in the diet (grams a day)', 'Stroke deaths for each 100,000')
for (sx_, sy_) in [(5, 40), (6, 55), (7, 60), (8, 80), (8.5, 72), (9, 95), (10, 110), (11, 118), (12, 140), (6.5, 48), (9.5, 90), (11.5, 130)]:
    b += O(ox+(sx_-4)*62, oy-sy_*1.7, 9, NAVY, '#fff', 2)
b += L(ox+62, oy-38*1.7, ox+8*62, oy-142*1.7, c=HOT, w=3, dash='8 6')
b += B(430, 262, 320, 60, EYL, 10) + T(590, 292, 'A link between countries may not|hold for the people inside them', 14, 700, EYD)
b += T(400, 408, 'Invented data for teaching.', 13, 400, EGY)
save('ep06-ecological', 6, 'An ecological study', 'A scatter plot with one point for each of twelve countries: average salt in the diet in grams a day against stroke deaths for each 100,000. Countries with more salt have more stroke deaths, along a rising dashed line. A note says that a link between countries may not hold for the people inside them. The data are invented for teaching.', b, 420)

# ---------- 7 ----------
b = T(400, 26, 'A case-control study looks back', 22, 700)
b += _ecard(500, 70, 260, 120, 'Cases', 'people with|the disease', ERL, ERD, 15)
b += _ecard(500, 230, 260, 120, 'Controls', 'people without, from|the same population', EBL, NAVY, 15)
for (ey, f) in ((95, HOT), (165, '#f3b3a8'), (255, HOT), (325, '#9fc4ec')):
    pass
b += _ecard(60, 60, 260, 70, 'Exposed', '', SOFT, EYD, 14) + _ecard(60, 150, 260, 70, 'Not exposed', '', SOFT, EGY, 14)
b += _ecard(60, 240, 260, 70, 'Exposed', '', SOFT, EYD, 14) + _ecard(60, 320, 260, 70, 'Not exposed', '', SOFT, EGY, 14)
b += T(190, 108, '60', 18, 700, EYD) + T(190, 198, '40', 18, 700, EGY) + T(190, 288, '30', 18, 700, EYD) + T(190, 368, '70', 18, 700, EGY)
b += _earr(496, 120, 326, 95, c=ERD) + _earr(496, 140, 326, 185, c=ERD) + _earr(496, 280, 326, 275, c=NAVY) + _earr(496, 300, 326, 355, c=NAVY)
b += T(410, 210, 'look back', 15, 700, EGY)
b += T(400, 418, 'Start from the outcome; measure past exposure the same way in both groups.', 15, 700, EGY)
save('ep07-design', 7, 'Case-control design', 'Cases, people with the disease, and controls, people without it from the same population, are on the right. Arrows point back in time to the left, to exposure. Of 100 cases, 60 were exposed and 40 not. Of 100 controls, 30 were exposed and 70 not. The study starts from the outcome and measures past exposure the same way in both groups.', b, 436)

b = T(400, 26, 'The odds ratio', 22, 700)
b += _ecard(40, 60, 330, 170, 'Cases', '', ERL, ERD)
b += _ecard(430, 60, 330, 170, 'Controls', '', EBL, NAVY)
b += T(205, 130, 'Odds of exposure|= 60 ÷ 40 = 1.5', 18, 700, ERD)
b += T(595, 130, 'Odds of exposure|= 30 ÷ 70 = 0.43', 18, 700, NAVY)
b += B(140, 256, 520, 70, EYL, 12) + T(400, 291, 'OR = 1.5 ÷ 0.43 = (60 × 70) ÷ (30 × 40) = 3.5', 18, 700, EYD)
for ei, (s, f) in enumerate([('OR = 1:|no link', SOFT), ('OR above 1:|more exposure in cases', ERL), ('OR below 1:|less exposure in cases', EGL)]):
    b += B(40+ei*248, 350, 228, 46, f, 10) + T(154+ei*248, 373, s, 13.5, 700)
save('ep07-odds', 7, 'The odds ratio', 'Among cases, the odds of exposure are 60 divided by 40, which is 1.5. Among controls, 30 divided by 70, which is 0.43. The odds ratio is 1.5 divided by 0.43, the same as 60 times 70 divided by 30 times 40, which is 3.5. An OR of 1 means no link; more than 1, more exposure in cases; less than 1, less exposure in cases.', b, 410)

# ---------- 8 ----------
b = T(400, 26, 'A cohort study follows people forward', 22, 700)
b += _epill(110, 210, 160, 'Free of disease', SOFT, 14, 40)
b += _ecard(230, 70, 220, 110, 'Exposed', '1,200 quarry|workers', EYL, EYD, 14)
b += _ecard(230, 240, 220, 110, 'Not exposed', '1,800 other|workers', EBL, NAVY, 14)
b += _earr(190, 200, 226, 140) + _earr(190, 220, 226, 290)
b += _earr(456, 125, 540, 125, w=4) + _earr(456, 295, 540, 295, w=4) + T(498, 210, '5 years', 15, 700, EGY)
b += _ecard(550, 70, 220, 110, 'Tuberculosis', '36 of 1,200|risk 3.0%', ERL, ERD, 14)
b += _ecard(550, 240, 220, 110, 'Tuberculosis', '12 of 1,800|risk 0.67%', ERL, ERD, 14)
b += B(150, 372, 500, 44, EYL, 10) + T(400, 394, 'Relative risk = 3.0% ÷ 0.67% = 4.5', 17, 700, EYD)
save('ep08-design', 8, 'Cohort design', 'People free of disease are divided into exposed, 1,200 quarry workers, and not exposed, 1,800 other workers. Both groups are followed for 5 years. 36 of 1,200 exposed workers get tuberculosis, a risk of 3.0 percent; 12 of 1,800 others, a risk of 0.67 percent. The relative risk is 4.5.', b, 430)

b = T(400, 26, 'Risk difference and attributable fraction', 22, 700)
ox, oy = 120, 340
b += _eaxes(ox, oy, 340, 270, '', 'Cases for each 1,000 in 5 years')
for ev in (0, 10, 20, 30):
    b += L(ox-6, oy-ev*8, ox, oy-ev*8, w=2) + T(ox-12, oy-ev*8, str(ev), 13, 400, INK, 'end')
b += B(ox+40, oy-6.7*8, 100, 6.7*8, '#9fc4ec', 4) + T(ox+90, oy+18, 'Not exposed', 14)
b += B(ox+200, oy-6.7*8, 100, 6.7*8, '#9fc4ec', 0) + B(ox+200, oy-30*8, 100, (30-6.7)*8, HOT, 4)
b += T(ox+250, oy+18, 'Quarry workers', 14) + T(ox+250, oy-30*8-14, '30', 15, 700) + T(ox+90, oy-6.7*8-14, '6.7', 15, 700)
b += T(ox+250, oy-170, 'extra|23.3', 15, 700, '#fff')
b += B(500, 80, 270, 260, SOFT, 12)
b += T(635, 110, 'Of the cases in quarry workers', 14, 700) + T(635, 150, 'AF = 23.3 ÷ 30 = 78%', 17, 700, ERD) + T(635, 176, 'are due to the dust', 14)
b += L(520, 206, 750, 206, c='#cfd8e3', w=2)
b += T(635, 236, 'Of all cases in men, if', 14, 700) + T(635, 260, '40% work in the quarry', 14, 700) + T(635, 296, 'PAF = 58%', 17, 700, NAVY)
b += T(400, 400, 'Both assume that the link is causal.', 14.5, 700, EGY)
save('ep08-impact', 8, 'Impact measures', 'Bars of cases for each 1,000 in 5 years: 6.7 in the unexposed and 30 in quarry workers. The top part of the quarry bar, 23.3, is the extra risk, the risk difference. The attributable fraction in the exposed is 23.3 divided by 30, 78 percent. If 40 percent of men work in the quarry, the population attributable fraction is 58 percent. Both assume that the link is causal.', b, 420)

# ---------- 9 ----------
b = T(400, 26, 'A randomised controlled trial', 22, 700)
b += _ecard(30, 160, 150, 100, 'Eligible', 'informed|consent', SOFT, EGY, 14)
b += _earr(184, 210, 226, 210) + O(260, 210, 30, SUN, INK, 2) + T(260, 210, 'chance', 13, 700)
b += _earr(285, 192, 340, 120) + _earr(285, 228, 340, 300)
b += _ecard(344, 70, 170, 100, 'Vaccine', '5,000 children', EGL, EGD, 14)
b += _ecard(344, 250, 170, 100, 'Placebo', '5,000 children', EBL, NAVY, 14)
b += _earr(518, 120, 566, 120) + _earr(518, 300, 566, 300)
b += _ecard(570, 70, 200, 100, 'Severe diarrhoea', '20: risk 0.4%', ERL, ERD, 14)
b += _ecard(570, 250, 200, 100, 'Severe diarrhoea', '80: risk 1.6%', ERL, ERD, 14)
b += T(430, 215, 'blinded, followed|the same way', 13.5, 700, EGY)
b += B(100, 372, 600, 48, EYL, 10) + T(400, 396, 'Efficacy = (1.6 − 0.4) ÷ 1.6 = 75%;  NNT = 1 ÷ 0.012 = 84', 16, 700, EYD)
save('ep09-trial', 9, 'A randomised controlled trial', 'Eligible children whose parents give informed consent are allocated by chance to a vaccine or a placebo, 5,000 in each group. Both groups are blinded and followed the same way. 20 vaccinated children have severe diarrhoea, a risk of 0.4 percent, and 80 placebo children, 1.6 percent. Vaccine efficacy is 1.6 minus 0.4, divided by 1.6, which is 75 percent. The number needed to treat is 1 divided by 0.012, rounded up to 84.', b, 434)

# ---------- 10 ----------
b = T(400, 26, 'Three questions before a cause', 22, 700)
for ei, (h, s, f, hf) in enumerate([('Chance?', 'random error|smaller in large|studies|check the CI', EBL, NAVY), ('Bias?', 'systematic error|selection or|information|prevent by design', ERL, ERD), ('Confounding?', 'a third factor|linked to both|stratify, adjust,|randomise', EYL, EYD)]):
    ex = 30+ei*250
    b += _ecard(ex, 60, 230, 220, h, s, f, hf, 15, 18)
    if ei < 2: b += _earr(ex+232, 170, ex+248, 170)
b += _earr(400, 290, 400, 330) + _epill(400, 356, 360, 'Then judge cause (chapter 11)', EGL, 16, 42)
save('ep10-three', 10, 'Three questions before a cause', 'Three cards in a row. Chance: random error, smaller in large studies; check the confidence interval. Bias: systematic error from selection or information; prevent it by design. Confounding: a third factor linked to both exposure and outcome; stratify, adjust or randomise. Only then judge cause, in chapter 11.', b, 400)

b = T(400, 26, 'Misclassification', 22, 700)
ox, oy = 90, 300
for ei, (h, vals, f) in enumerate([('True OR', [3.0], EGD), ('Same errors in both groups', [1.8], NAVY), ('Errors differ|between groups', [1.2, 4.5], ERD)]):
    ex = 40+ei*250
    b += B(ex, 60, 230, 270, SOFT, 12) + T(ex+115, 86, h, 14.5, 700)
    b += L(ex+20, oy, ex+210, oy, w=2) + L(ex+20, oy-1*36, ex+210, oy-1*36, c=EGY, w=1.5, dash='6 5') + T(ex+214, oy-40, '1', 12, 400, EGY, 'start')
    for ej, ev in enumerate(vals):
        bx_ = ex+(85 if len(vals) == 1 else 45+ej*90)
        b += B(bx_, oy-ev*36, 60, ev*36, f, 4) + T(bx_+30, oy-ev*36-12, f'OR {ev}', 13.5, 700, f)
b += T(165, 352, 'the truth', 14, 700, EGD) + T(415, 352, 'pushed toward 1', 14, 700, NAVY) + T(665, 352, 'pushed either way', 14, 700, ERD)
b += T(400, 392, 'Invented values for teaching.', 13, 400, EGY)
save('ep10-misclass', 10, 'Misclassification', 'Three panels with bar heights for an odds ratio. The true OR is 3.0. With the same errors in both groups, non-differential misclassification, it is pushed toward 1, here 1.8. When errors differ between groups, differential misclassification, it can be pushed either way, here 1.2 or 4.5. A dashed line marks an OR of 1. Values are invented.', b, 410)

b = T(400, 26, 'A confounder is linked to both', 22, 700)
b += _ecard(40, 250, 220, 90, 'Exposure', 'drinking alcohol', EBL, NAVY, 14)
b += _ecard(540, 250, 220, 90, 'Outcome', 'lung cancer', ERL, ERD, 14)
b += _ecard(290, 60, 220, 90, 'Confounder', 'smoking', EYL, EYD, 14)
b += L(290, 130, 150, 248, c=EYD, w=4) + _earr(510, 130, 650, 246, c=EYD, w=4)
b += T(40, 196, 'drinkers smoke more', 13.5, 700, EYD, 'start') + T(760, 196, 'smoking causes it', 13.5, 700, EYD, 'end')
b += _earr(262, 295, 536, 295, c=EGY, w=3, dash='9 7') + T(400, 280, 'crude OR 2.16?', 15, 700, EGY)
b += B(120, 366, 560, 48, EGL, 10) + T(400, 390, 'Within smokers and within non-smokers: OR 1.0', 16.5, 700, EGD)
save('ep10-confounder', 10, 'A confounder', 'Three boxes. Smoking, the confounder, is at the top. A line joins it to drinking alcohol, the exposure, because drinkers smoke more. An arrow joins it to lung cancer, the outcome, because smoking causes it. A dashed arrow from alcohol to lung cancer shows the crude OR of 2.16. Within smokers and within non-smokers, the OR is 1.0.', b, 430)

# ---------- 11 ----------
b = T(400, 26, 'The Bradford Hill viewpoints (1965)', 22, 700)
for ei, (h, s) in enumerate([('Strength', 'a large RR'), ('Consistency', 'many studies'), ('Specificity', 'one outcome'), ('Temporality', 'cause first'), ('Gradient', 'more dose,|more disease'),
                             ('Plausibility', 'makes sense'), ('Coherence', 'fits the facts'), ('Experiment', 'removing it|lowers disease'), ('Analogy', 'similar causes')]):
    ex, ey = 30+(ei % 3)*250, 56+(ei//3)*118
    key = h == 'Temporality'
    b += _ecard(ex, ey, 230, 100, h + (' (essential)' if key else ''), s, ERL if key else EBL, ERD if key else NAVY, 14, 15)
save('ep11-hill', 11, 'The Bradford Hill viewpoints', 'Nine cards: strength, a large relative risk; consistency, many studies; specificity, one outcome; temporality, the cause comes first, marked essential; biological gradient, more dose more disease; plausibility, it makes sense; coherence, it fits the facts; experiment, removing it lowers disease; analogy, similar causes have similar effects.', b, 420)

b = T(400, 26, 'Strength of evidence for cause: a guide', 22, 700)
for ei, (s, f, c) in enumerate([('Systematic reviews of good trials', NAVY, '#fff'), ('Randomised controlled trials', '#1b5fae', '#fff'), ('Cohort studies', SKY, '#fff'), ('Case-control studies', '#8fc0f3', INK),
                                ('Cross-sectional and ecological', '#cfe4fb', INK), ('Case reports and opinion', '#eef4fb', INK)]):
    ey = 54+ei*58; w0, w1 = 250+ei*90, 310+ei*90
    b += P(f'M{400-w0/2} {ey}H{400+w0/2}L{400+w1/2} {ey+52}H{400-w1/2}Z', f) + T(400, ey+26, s, 14.5, 700, c)
b += T(400, 418, 'A large careful cohort can beat a small poor trial.', 14.5, 700, EGY)
save('ep11-pyramid', 11, 'Strength of evidence', 'A pyramid of six layers from top to bottom: systematic reviews of good trials, randomised controlled trials, cohort studies, case-control studies, cross-sectional and ecological studies, and case reports and opinion. It is a guide: a large careful cohort can beat a small poor trial.', b, 430)

# ---------- 12 ----------
b = T(400, 26, 'The window for screening', 22, 700)
b += _earr(50, 200, 760, 200, w=5)
b += O(120, 200, 10, NAVY) + T(120, 170, 'disease|begins', 14, 700)
b += O(330, 200, 10, EYD) + T(330, 170, 'a test can|find it', 14, 700)
b += O(600, 200, 10, ERD) + T(600, 170, 'signs|appear', 14, 700)
b += B(330, 226, 270, 56, EYL, 10) + T(465, 254, 'Preclinical phase:|screening works here', 15, 700, EYD)
b += B(600, 226, 160, 56, ERL, 10) + T(680, 254, 'Diagnosis', 15, 700, ERD)
b += T(400, 330, 'Screening helps only if early treatment does better than late treatment.', 15, 700, EGY)
save('ep12-window', 12, 'The window for screening', 'A time line. The disease begins, then a test can find it, then signs appear. The time between the test finding it and the signs is the preclinical phase, where screening works. After the signs come, the person is diagnosed. Screening helps only if early treatment does better than late treatment.', b, 360)

b = T(400, 26, 'Lead-time bias', 22, 700)
for ei, (h, ds, f) in enumerate([('Not screened', 560, ERD), ('Screened', 360, EGD)]):
    ey = 110+ei*130
    b += T(140, ey-30, h, 16, 700, f, 'start') + L(140, ey, 740, ey, c='#cfd8e3', w=3)
    b += O(200, ey, 9, NAVY) + T(200, ey+26, 'disease begins', 13)
    b += O(ds, ey, 10, f) + T(ds, ey+26, 'diagnosed', 13, 700, f)
    b += O(700, ey, 10, INK) + T(700, ey+26, 'death', 13, 700)
    b += L(ds, ey-12, 700, ey-12, c=f, w=5) + T((ds+700)/2, ey-28, f'survival {"2" if ei == 0 else "5"} years', 14, 700, f)
b += B(100, 330, 600, 64, EYL, 10) + T(400, 362, 'Same date of death: the longer "survival" comes only|from finding the disease earlier.', 15, 700, EYD)
save('ep12-leadtime', 12, 'Lead-time bias', 'Two time lines for the same disease. Without screening, the disease is diagnosed late, and survival after diagnosis is 2 years. With screening, it is diagnosed earlier, and survival after diagnosis is 5 years. Death comes on the same date in both. The longer survival comes only from finding the disease earlier.', b, 410)

# ---------- 13 ----------
b = T(400, 26, 'Surveillance: information for action', 22, 700)
for ei, (h, s, f, hf) in enumerate([('Health post', 'sees a case|that fits the|definition', EBL, NAVY), ('District', 'analyses by|person, place,|time; acts', EGL, EGD), ('Region', 'combines|and supports', EYL, EYD), ('Nation', 'policy; reports|to WHO under|the IHR', EPL, EPD)]):
    ex = 30+ei*190
    b += _ecard(ex, 70, 170, 150, h, s, f, hf, 14)
    if ei < 3: b += _earr(ex+172, 130, ex+188, 130)
b += L(690, 226, 690, 290, 115, 290, c=HOT, w=4) + _earr(115, 290, 115, 228, c=HOT, w=4)
b += T(400, 310, 'Feedback: bulletins, calls, visits', 15, 700, ERD)
b += B(150, 340, 500, 52, SOFT, 10) + T(400, 366, 'Without feedback, staff stop reporting.', 15.5, 700, EGY)
save('ep13-flow', 13, 'The flow of surveillance data', 'Four boxes with arrows. The health post sees a case that fits the definition and reports it. The district analyses by person, place and time, and acts. The region combines and supports. The nation sets policy and reports to WHO under the International Health Regulations. A red arrow carries feedback back to the health post, by bulletins, calls and visits. Without feedback, staff stop reporting.', b, 410)

b = T(400, 26, 'Ten steps of an outbreak investigation', 22, 700)
for ei, s in enumerate(['Prepare for field work', 'Confirm the outbreak', 'Verify the diagnosis', 'Define and find cases', 'Describe: person, place, time',
                        'Develop hypotheses', 'Test the hypotheses', 'Refine and study more', 'Control and prevent', 'Communicate the findings']):
    ex, ey = 40+(ei % 2)*370, 60+(ei//2)*66
    f = ERL if ei == 8 else EBL
    b += B(ex, ey, 350, 54, f, 10) + O(ex+30, ey+27, 18, ERD if ei == 8 else NAVY) + T(ex+30, ey+27, str(ei+1), 15, 700, '#fff') + T(ex+62, ey+27, s, 15, 700, INK, 'start')
b += T(400, 408, 'Control starts as soon as a source is suspected (after CDC).', 14.5, 700, ERD)
save('ep13-steps', 13, 'Ten steps of an outbreak investigation', 'Ten numbered steps: 1 prepare for field work; 2 confirm the outbreak; 3 verify the diagnosis; 4 define and find cases; 5 describe by person, place and time; 6 develop hypotheses; 7 test the hypotheses; 8 refine and study more; 9 control and prevent; 10 communicate the findings. Control starts as soon as a source is suspected. After CDC.', b, 424)

b = T(400, 26, 'Three shapes of epidemic curve', 22, 700)
for ei, (h, vals, f) in enumerate([('Point source', [0, 2, 9, 14, 8, 3, 1, 0, 0, 0, 0, 0], ERD), ('Continuing source', [0, 2, 5, 7, 8, 8, 7, 8, 7, 3, 1, 0], EYD), ('Propagated', [1, 2, 1, 0, 3, 6, 4, 1, 5, 10, 7, 2], NAVY)]):
    ex = 30+ei*255
    b += B(ex, 60, 235, 270, SOFT, 12) + T(ex+117, 84, h, 15.5, 700, f)
    for ej, ev in enumerate(vals):
        b += B(ex+18+ej*17, 300-ev*13, 16, ev*13, f, 0)
    b += L(ex+16, 300, ex+222, 300, w=2) + T(ex+117, 316, 'date of onset →', 12.5, 400, EGY)
b += T(165, 360, 'one meal', 14, 700, ERD) + T(400, 360, 'water point open', 14, 700, EYD) + T(655, 360, 'person to person', 14, 700, NAVY)
b += T(400, 396, 'Each bar is one time unit, about a quarter to a third of the incubation period.', 13.5, 400, EGY)
save('ep13-curves', 13, 'Epidemic curves', 'Three histograms of cases by date of onset. A point-source outbreak, after one meal, rises and falls sharply. A continuing source, such as an open water point, rises and stays high until the source is removed. A propagated outbreak, spread from person to person, comes in waves. Each bar is one time unit, about a quarter to a third of the incubation period.', b, 410)
