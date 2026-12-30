"""Own diagrams for STA201 Probability and Biostatistics. Loaded by figures.py."""
import math as _sm
SG, SR, SB, SY, SP = '#dff3e6', '#fde3de', '#e3effc', '#fff4cc', '#ece6fb'
SRED, SGRN, SBRN, SGRY = '#a3261a', '#1d6b3f', '#7a5b00', '#41536b'
def _sc(x, y, w, h, head, txt, f=SB, hf=NAVY, z=15.5, hz=17):
    return B(x, y, w, h, f, 12) + B(x, y, w, 38, hf, 12) + B(x, y+26, w, 12, hf, 0) + T(x+w/2, y+19, head, hz, 700, '#fff') + (T(x+w/2, y+38+(h-38)/2, txt, z) if txt else '')
def _sa(*p, c=INK, w=4, dash=''): return L(*p, c=c, w=w, arr=True, dash=dash)
def _sp(x, y, w, s, f=SY, z=15, h=32): return B(x-w/2, y-h/2, w, h, f, h/2, INK, 1.5) + T(x, y, s, z, 700)
def _sax(ox, oy, w, h, xl='', yl=''):
    return L(ox, oy, ox+w, oy, w=2.5) + L(ox, oy, ox, oy-h, w=2.5) + (T(ox+w/2, oy+36, xl, 15, 700) if xl else '') + (T(ox, oy-h-16, yl, 14, 700, INK, 'start') if yl else '')
def _sbell(ox, oy, w, h, mu=0.0, sd=1.0, lo=-3.6, hi=3.6, n=120):
    pts = []
    for i in range(n+1):
        z = lo+(hi-lo)*i/n; pts += [ox+w*i/n, oy-h*_sm.exp(-0.5*((z-mu)/sd)**2)]
    return pts
def _sfill(ox, oy, w, h, a, b2, f, lo=-3.6, hi=3.6, n=80):
    d = f'M{ox+w*(a-lo)/(hi-lo):.1f} {oy}'
    for i in range(n+1):
        z = a+(b2-a)*i/n; d += f' L{ox+w*(z-lo)/(hi-lo):.1f} {oy-h*_sm.exp(-0.5*z*z):.1f}'
    return P(d+f' L{ox+w*(b2-lo)/(hi-lo):.1f} {oy}Z', f)

# ---------- 1 ----------
b = T(400, 26, 'From a population to a sample', 22, 700)
b += B(20, 54, 420, 330, SB, 16) + T(230, 80, 'Population: all pregnant women', 16, 700, NAVY)
for si in range(70):
    qx, qy = 52+(si % 10)*38, 112+(si//10)*38; b += O(qx, qy, 10, HOT if si in (3, 15, 22, 31, 38, 44, 57, 66) else '#9fb6cf')
b += T(230, 368, 'Parameter: the true share (unknown)', 15, 700, SGRY)
b += _sa(450, 220, 520, 220) + T(486, 200, 'random', 14, 700)
b += B(530, 110, 250, 220, SY, 16) + T(655, 136, 'Sample', 16, 700, SBRN)
for si in range(8):
    qx, qy = 575+(si % 4)*54, 182+(si//4)*54; b += O(qx, qy, 12, HOT if si in (1, 6) else '#9fb6cf')
b += T(655, 300, 'Statistic: 2 of 8 = 25%', 15, 700, SBRN)
b += T(400, 412, 'The statistic estimates the parameter, if the sample is representative.', 15.5, 700, SGRY)
save('st01-sample', 1, 'Population and sample', 'On the left, a population of all pregnant women, shown as 70 dots, some coloured for anaemia; its true share is the parameter, which is unknown. An arrow marked random leads to a sample of 8 dots, 2 coloured: the statistic is 2 of 8, 25 percent. The statistic estimates the parameter if the sample is representative.', b, 430)

b = T(400, 26, 'Types of variable', 22, 700)
b += _sp(400, 70, 200, 'Variable', '#fff', 17, 38) + L(400, 89, 400, 110, 200, 110, 200, 128, w=2.5) + L(400, 110, 600, 110, 600, 128, w=2.5)
b += _sc(40, 130, 320, 60, 'Categorical: groups', '', SG, SGRN) + _sc(440, 130, 320, 60, 'Numerical: numbers', '', SB, NAVY)
for (bx, hh, ss, ff, hf) in [(40, 'Nominal', 'no order|blood group, sex|district', SG, SGRN), (210, 'Ordinal', 'ordered groups|pain: mild to severe|stage of ulcer', SG, SGRN),
                             (440, 'Discrete', 'counts|children, visits|pulse', SB, NAVY), (610, 'Continuous', 'any value in a range|weight, height|haemoglobin', SB, NAVY)]:
    b += L(bx+75, 190, bx+75, 214, w=2.5) + _sc(bx, 214, 150, 150, hh, ss, ff, hf, 14)
b += T(400, 396, 'The type decides the table, the graph and the test.', 15.5, 700, SGRY)
save('st01-types', 1, 'Types of variable', 'A tree. A variable is either categorical, with groups, or numerical, with numbers. Categorical variables are nominal, with no order, such as blood group, sex or district, or ordinal, with ordered groups, such as pain from mild to severe or the stage of an ulcer. Numerical variables are discrete counts, such as children, visits or pulse, or continuous, with any value in a range, such as weight, height or haemoglobin. The type decides the table, the graph and the test.', b, 414)

b = T(400, 26, 'Counts can mislead; rates compare', 22, 700)
for (bx, nm, d, pop, rt, ff, hf) in [(30, 'District A', 30, 1200, 25, SR, SRED), (420, 'District B', 45, 3000, 15, SB, NAVY)]:
    b += _sc(bx, 52, 350, 300, nm, '', ff, hf)
    b += T(bx+175, 118, f'{d} deaths', 22, 700, hf) + T(bx+175, 156, f'among {pop:,} children', 16)
    b += B(bx+40, 186, 270, 22, '#fff', 11, INK, 1) + B(bx+40, 186, 270*rt/30, 22, hf, 11)
    b += T(bx+175, 240, f'{d} ÷ {pop:,} × 1,000', 16) + T(bx+175, 284, f'= {rt} for each 1,000', 21, 700, hf)
b += T(400, 384, 'More deaths in B, but a higher rate in A.', 17, 700, SRED)
save('st01-rates', 1, 'Counts and rates', 'District A has 30 deaths among 1,200 children: 30 divided by 1,200 times 1,000 gives 25 for each 1,000. District B has 45 deaths among 3,000 children: 15 for each 1,000. B has more deaths, but A has the higher rate.', b, 404)

# ---------- 2 ----------
b = T(400, 26, 'Choose the graph for the data', 22, 700)
ox, oy = 40, 330
b += T(200, 66, 'Bar chart: categories', 16, 700, NAVY) + _sax(ox, oy, 320, 230)
for si, (nm, v) in enumerate([('Pneu.', 46), ('Diarr.', 38), ('Malaria', 52), ('Skin', 24), ('Other', 40)]):
    qx = ox+16+si*62; b += B(qx, oy-v*4, 44, v*4, SKY, 3) + T(qx+22, oy+16, nm, 12.5) + T(qx+22, oy-v*4-10, str(v), 12.5, 700)
ox = 440
b += T(600, 66, 'Histogram: numbers', 16, 700, SGRN) + _sax(ox, oy, 320, 230)
for si, v in enumerate([1, 2, 5, 3, 0, 1]):
    qx = ox+10+si*50; b += B(qx, oy-v*40, 50, v*40, SG, 0, SGRN, 1.5) + T(qx, oy+16, str(90+si*10), 12.5)
b += T(ox+310, oy+16, '150', 12.5) + T(600, oy+40, 'Haemoglobin (g/L) of 12 women', 13.5, 700)
b += T(400, 404, 'Bars with gaps for groups; bars that touch for a number scale.', 15.5, 700, SGRY)
save('st02-graphs', 2, 'Bar chart and histogram', 'Left, a bar chart of the diagnoses of 200 children: pneumonia 46, diarrhoea 38, malaria 52, skin infection 24, other 40, with gaps between the bars. Right, a histogram of the haemoglobin of 12 women, in classes of 10 grams per litre from 90 to 150, with counts 1, 2, 5, 3, 0 and 1; the bars touch. Bars with gaps are for groups; bars that touch are for a number scale.', b, 420)

b = T(400, 26, 'Symmetric and skewed data', 22, 700)
def _sskew(ox, a, f, ttl, mn, md, mo):
    s = T(ox+170, 64, ttl, 16, 700) + _sax(ox, 300, 340, 210); pts = []
    for i in range(101):
        x = i/100; y = (x**(a-1))*((1-x)**3) if a else _sm.exp(-0.5*((x-0.5)/0.15)**2)
        pts.append((ox+x*340, y))
    m = max(p[1] for p in pts); s += L(*[v for p in pts for v in (p[0], 300-p[1]/m*190)], c=f, w=4)
    for (xx2, nm, cc) in [(md, 'median', SGRN), (mn, 'mean', SRED)]:
        s += L(ox+xx2*340, 300, ox+xx2*340, 110, c=cc, w=2.5, dash='6 5') + T(ox+xx2*340, 100 if nm == 'mean' else 86, nm, 13.5, 700, cc)
    return s
b += _sskew(40, 0, SKY, 'Symmetric: mean = median', 0.5, 0.5, 0.5)
b += _sskew(420, 1.8, HOT, 'Skewed to the right', 0.31, 0.24, 0.16)
b += T(400, 350, 'A long tail of large values pulls the mean up.', 16, 700, SRED) + T(400, 380, 'For skewed data, such as hospital stays, report the median.', 15.5, 700, SGRY)
save('st02-skew', 2, 'Symmetric and skewed distributions', 'Left, a symmetric bell in which the mean and the median are at the same place. Right, a distribution skewed to the right with a long tail of large values; the mean lies to the right of the median, pulled up by the tail. For skewed data, such as hospital stays, report the median.', b, 400)

b = T(400, 26, 'A box plot of the haemoglobin of 12 women', 22, 700)
_ssc = lambda v: 60+(v-90)*12
b += L(_ssc(90), 300, _ssc(150), 300, w=2.5)
for v in range(90, 151, 10): b += L(_ssc(v), 300, _ssc(v), 308, w=2) + T(_ssc(v), 326, str(v), 13.5)
b += T(400, 352, 'Haemoglobin (g/L)', 15, 700)
b += L(_ssc(98), 200, _ssc(108.5), 200, w=3) + L(_ssc(122.5), 200, _ssc(140), 200, w=3) + L(_ssc(98), 180, _ssc(98), 220, w=3) + L(_ssc(140), 180, _ssc(140), 220, w=3)
b += B(_ssc(108.5), 160, (122.5-108.5)*12, 80, SB, 4, NAVY, 3) + L(_ssc(115.5), 160, _ssc(115.5), 240, c=SRED, w=4)
for (v, nm, qyy) in [(98, 'smallest|98', 128), (108.5, 'Q1|108.5', 128), (115.5, 'median|115.5', 96), (122.5, 'Q3|122.5', 128), (140, 'largest|140', 128)]:
    b += T(_ssc(v), qyy, nm, 13.5, 700, SRED if nm.startswith('median') else INK)
for v in [98, 104, 107, 110, 112, 115, 116, 118, 121, 124, 127, 140]: b += O(_ssc(v), 272, 5, HOT)
b += T(400, 390, 'The box holds the middle half (IQR = 14 g/L).', 15.5, 700, SGRY)
save('st02-box', 2, 'Box plot', 'A box plot on a scale of haemoglobin from 90 to 150 grams per litre. The whiskers run from the smallest value, 98, to the largest, 140. The box runs from the lower quartile, 108.5, to the upper quartile, 122.5, with the median at 115.5. Below the box, the 12 values are shown as dots. The box holds the middle half; the interquartile range is 14 grams per litre.', b, 408)

# ---------- 3 ----------
b = T(400, 26, 'The addition rule', 22, 700)
b += B(20, 50, 370, 290, SB, 14) + T(205, 76, 'Cannot happen together', 16, 700, NAVY)
b += O(130, 200, 72, SY, SBRN, 2.5) + O(280, 200, 72, SG, SGRN, 2.5) + T(130, 200, 'Group A|0.30', 15, 700) + T(280, 200, 'Group O|0.45', 15, 700)
b += T(205, 316, 'P(A or O) = 0.30 + 0.45 = 0.75', 15.5, 700)
b += B(410, 50, 370, 290, SR, 14) + T(595, 76, 'Can happen together', 16, 700, SRED)
b += O(545, 200, 82, SY, SBRN, 2.5) + '<g opacity="0.55">' + O(645, 200, 82, '#8fbbe8', NAVY, 2.5) + '</g>' + O(645, 200, 82, 'none', NAVY, 2.5)
b += T(508, 200, 'Smoker|0.25', 14.5, 700) + T(683, 200, 'Cough|0.30', 14.5, 700) + T(595, 200, 'both|0.15', 14, 700, SRED)
b += T(595, 316, 'P = 0.25 + 0.30 − 0.15 = 0.40', 15.5, 700)
b += T(400, 374, 'Subtract the overlap, or the people in both groups are counted twice.', 15.5, 700, SGRY)
save('st03-venn', 3, 'The addition rule', 'Left, two separate circles for blood group A, 0.30, and blood group O, 0.45, which cannot happen together: the probability of A or O is 0.30 plus 0.45, 0.75. Right, two overlapping circles for smoker, 0.25, and cough, 0.30, with an overlap of 0.15: the probability of smoker or cough is 0.25 plus 0.30 minus 0.15, 0.40. Subtract the overlap, or people in both groups are counted twice.', b, 392)

b = T(400, 26, 'A tree diagram for two births', 22, 700)
b += O(90, 220, 18, NAVY) + T(90, 220, 'Start', 11, 700, '#fff')
for (sy1, nm1) in [(120, 'Boy'), (320, 'Girl')]:
    b += L(108, 220, 260, sy1, w=3) + T(170, (220+sy1)/2-14 if sy1 < 220 else (220+sy1)/2+14, '0.5', 14, 700, SRED) + _sp(300, sy1, 80, nm1, SB if nm1 == 'Boy' else SR, 15)
    for (sy2, nm2) in [(sy1-50, 'Boy'), (sy1+50, 'Girl')]:
        b += L(340, sy1, 480, sy2, w=3) + T(420, (sy1+sy2)/2-12 if sy2 < sy1 else (sy1+sy2)/2+14, '0.5', 14, 700, SRED) + _sp(520, sy2, 80, nm2, SB if nm2 == 'Boy' else SR, 15)
        b += T(570, sy2, f'{nm1[0]}{nm2[0]}: 0.5 × 0.5 = 0.25', 15, 700, INK, 'start')
b += T(400, 408, 'Multiply along a path; add the paths that answer the question.', 15.5, 700, SGRY)
save('st03-tree', 3, 'Tree diagram', 'A tree for two births. From the start, two branches of 0.5 lead to boy and girl. From each, two more branches of 0.5 lead to boy and girl. The four paths are boy boy, boy girl, girl boy and girl girl, each 0.5 times 0.5, 0.25. Multiply along a path; add the paths that answer the question.', b, 424)

# ---------- 4 ----------
b = T(400, 26, 'Reversing the condition changes the group', 22, 700)
for (bx, hh, grp, num, den, res, ff, hf) in [(20, 'P(cough ∣ smoker)', 'Look at the 50 smokers', 30, 50, '0.60', SY, SBRN), (410, 'P(smoker ∣ cough)', 'Look at the 60 with a cough', 30, 60, '0.50', SB, NAVY)]:
    b += _sc(bx, 50, 370, 310, hh, '', ff, hf) + T(bx+185, 112, grp, 15.5, 700)
    for si in range(den):
        qx, qy = bx+40+(si % 10)*31, 140+(si//10)*30; b += O(qx, qy, 11, HOT if si < num else '#c9d3df')
    b += T(bx+185, 336, f'{num} ÷ {den} = {res}', 19, 700, hf)
b += T(400, 392, 'Always say which group you are looking at.', 16, 700, SRED)
save('st04-reverse', 4, 'Reversing a condition', 'Left: the probability of cough given smoker looks at the 50 smokers, of whom 30 cough: 30 divided by 50 is 0.60. Right: the probability of smoker given cough looks at the 60 people with a cough, of whom 30 smoke: 30 divided by 60 is 0.50. Always say which group you are looking at.', b, 408)

b = T(400, 26, 'Total probability and Bayes with 1,000 samples', 22, 700)
b += _sp(90, 220, 120, '1,000', '#fff', 17, 40)
for (sy1, nm, n, c, f) in [(120, 'Ward A', 600, 30, SY), (320, 'Ward B', 400, 40, SB)]:
    b += L(150, 220, 250, sy1, w=3) + _sp(320, sy1, 140, f'{nm}: {n}', f, 15)
    b += L(390, sy1, 470, sy1-40, w=3) + L(390, sy1, 470, sy1+40, w=3)
    b += _sp(560, sy1-40, 180, f'contaminated {c}', SR, 14) + _sp(560, sy1+40, 180, f'clean {n-c}', SG, 14)
b += B(660, 150, 128, 140, SR, 12, SRED, 2) + T(724, 186, '70|contaminated', 14.5, 700) + T(724, 246, 'from B:|40 ÷ 70 = 0.57', 14.5, 700, SRED)
b += T(400, 404, 'P(contaminated) = 0.03 + 0.04 = 0.07.   P(B ∣ contaminated) = 0.04 ÷ 0.07 = 0.57', 15, 700, SGRY)
save('st04-tree', 4, 'Total probability and Bayes', 'A tree with natural frequencies for 1,000 samples. 600 come from ward A, of which 30 are contaminated and 570 clean. 400 come from ward B, of which 40 are contaminated and 360 clean. In all, 70 are contaminated, and 40 of them come from B: 40 divided by 70 is 0.57. The probability of contamination is 0.03 plus 0.04, 0.07; the probability of ward B given contamination is 0.04 divided by 0.07, 0.57.', b, 420)

# ---------- 5 ----------
b = T(400, 26, 'The two-by-two table of a test', 22, 700)
b += T(400, 64, 'True condition', 16, 700, NAVY) + T(60, 210, 'Test|result', 16, 700, NAVY)
b += B(140, 80, 320, 40, NAVY, 8) + T(300, 100, 'Has the condition', 15, 700, '#fff') + B(470, 80, 300, 40, NAVY, 8) + T(620, 100, 'Does not have it', 15, 700, '#fff')
b += B(110, 130, 20, 120, HOT, 6) + B(110, 260, 20, 120, SKY, 6) + T(90, 190, '+', 22, 700, HOT) + T(90, 320, '−', 22, 700, NAVY)
for (q0x, q0y, ff, hh, ss) in [(140, 130, SG, 'a  True positive', 'correctly found'), (470, 130, SR, 'b  False positive', 'a false alarm'), (140, 260, SR, 'c  False negative', 'a missed case'), (470, 260, SG, 'd  True negative', 'correctly reassured')]:
    b += B(q0x, q0y, 320 if q0x == 140 else 300, 120, ff, 12) + T(q0x+(160 if q0x == 140 else 150), q0y+44, hh, 17, 700) + T(q0x+(160 if q0x == 140 else 150), q0y+80, ss, 15)
b += T(300, 410, 'Sensitivity = a ÷ (a + c)', 16, 700, SGRN) + T(620, 410, 'Specificity = d ÷ (b + d)', 16, 700, SGRN)
b += T(400, 442, 'PPV = a ÷ (a + b)        NPV = d ÷ (c + d)', 16, 700, SRED)
save('st05-table', 5, 'Two-by-two table of a test', 'A table with the true condition across the top and the test result down the side. Cell a, true positive, correctly found. Cell b, false positive, a false alarm. Cell c, false negative, a missed case. Cell d, true negative, correctly reassured. Sensitivity is a divided by a plus c; specificity is d divided by b plus d; the positive predictive value is a divided by a plus b; the negative predictive value is d divided by c plus d.', b, 462)

b = T(400, 26, 'The same test, two places: who tests positive?', 22, 700)
for (bx, hh, tp, fp, ppv, ff, hf) in [(20, 'Village: 20% have malaria', 19, 4, '19 of 23 = 83%', SG, SGRN), (410, 'City: 1% have malaria', 1, 5, 'about 1 in 6 = 16%', SR, SRED)]:
    b += _sc(bx, 50, 370, 300, hh, '', ff, hf) + T(bx+185, 108, 'Positive results in 100 children', 14.5, 700)
    for si in range(tp+fp):
        qx, qy = bx+50+(si % 8)*38, 150+(si//8)*42; b += O(qx, qy, 14, HOT if si < tp else '#c9d3df', INK, 1)
    b += O(bx+60, 296, 10, HOT, INK, 1) + T(bx+78, 296, 'malaria', 14, 400, INK, 'start') + O(bx+200, 296, 10, '#c9d3df', INK, 1) + T(bx+218, 296, 'false alarm', 14, 400, INK, 'start')
    b += T(bx+185, 330, 'PPV ' + ppv, 16, 700, hf)
b += T(400, 382, 'Sensitivity and specificity 95%. When few are ill, most positives are false.', 15.5, 700, SGRY)
save('st05-prevalence', 5, 'Prevalence changes the predictive value', 'The same test with 95 percent sensitivity and specificity in two places. In a village where 20 percent of children with fever have malaria, about 23 of 100 children test positive and 19 of them have malaria: a positive predictive value of 83 percent. In a city where 1 percent have malaria, about 6 of 100 test positive and only about 1 has malaria: 16 percent. When few are ill, most positive results are false.', b, 400)

b = T(400, 26, 'Moving the cut-off is a trade-off', 22, 700)
ox, oy, W, H = 60, 300, 680, 200
for (mu, cc, nm) in [(-1.2, SKY, 'healthy'), (1.2, HOT, 'ill')]:
    pts = []
    for i in range(121):
        z = -4+8*i/120; pts += [ox+W*i/120, oy-H*_sm.exp(-0.5*((z-mu)/0.9)**2)]
    b += L(*pts, c=cc, w=4) + T(ox+W*(mu+4)/8, oy-H-16, nm, 15, 700, cc)
b += L(ox, oy, ox+W, oy, w=2.5) + L(ox+W*4/8, oy+10, ox+W*4/8, oy-H-30, c=INK, w=3, dash='8 5') + T(ox+W/2, oy+28, 'cut-off', 14.5, 700)
b += T(ox+W/2-12, oy-H-40, '← lower: more found, more false alarms', 14, 700, SGRN, 'end') + T(ox+W/2+12, oy-H-40, 'higher: fewer false alarms, more missed →', 14, 700, SRED, 'start')
b += T(400, 352, 'Test value, for example blood glucose', 15, 700) + T(400, 384, 'No cut-off is free: weigh the harm of a missed case against a false alarm.', 15.5, 700, SGRY)
save('st05-cutoff', 5, 'Cut-off of a test', 'Two overlapping bell curves of a test value, one for healthy people and one for ill people, with a dashed cut-off line between them. Moving the cut-off lower finds more ill people but gives more false alarms; moving it higher gives fewer false alarms but misses more cases. No cut-off is free: weigh the harm of a missed case against a false alarm.', b, 400)

# ---------- 6 ----------
b = T(400, 26, "Pascal's triangle gives the combinations", 22, 700)
for rw in range(7):
    for k in range(rw+1):
        v = _sm.comb(rw, k); qx, qy = 400+(k-rw/2)*84, 70+rw*46
        b += O(qx, qy, 20, SY if rw == 5 else SB, NAVY if rw != 5 else SBRN, 1.5) + T(qx, qy, str(v), 15, 700)
    b += T(60, 70+rw*46, f'n = {rw}', 14, 700, SGRY, 'start')
b += T(400, 404, 'Each number is the sum of the two above it. Row 5: C(5, 2) = 10.', 15.5, 700, SGRY)
save('st06-pascal', 6, "Pascal's triangle", "Pascal's triangle for n from 0 to 6. Row 5, coloured, reads 1, 5, 10, 10, 5, 1: the numbers of ways to choose 0 to 5 things from 5. Each number is the sum of the two above it; the number of ways to choose 2 from 5 is 10.", b, 420)

b = T(400, 26, 'Binomial: patients cured out of 5 (cure rate 80%)', 22, 700)
ox, oy = 90, 330
b += _sax(ox, oy, 640, 260, 'Number cured', 'Probability')
for v in (0.1, 0.2, 0.3, 0.4): b += L(ox, oy-v*600, ox+640, oy-v*600, c='#e3e8ef', w=1.5) + T(ox-10, oy-v*600, f'{v:.1f}', 13, 400, INK, 'end')
for k, pv in enumerate([0.0003, 0.0064, 0.0512, 0.2048, 0.4096, 0.3277]):
    qx = ox+30+k*102; b += B(qx, oy-pv*600, 64, max(pv*600, 1), HOT if k >= 4 else SKY, 4) + T(qx+32, oy+18, str(k), 14, 700) + T(qx+32, oy-pv*600-12, f'{pv:.3f}', 13, 700)
b += T(400, 392, 'P(at least 4) = 0.410 + 0.328 = 0.737.  Expected number = 5 × 0.8 = 4.', 15.5, 700, SGRY)
save('st06-binomial', 6, 'Binomial distribution', 'A bar chart of the binomial distribution for 5 patients with a cure rate of 80 percent. The probabilities of 0 to 5 patients cured are 0.000, 0.006, 0.051, 0.205, 0.410 and 0.328. The bars for 4 and 5 are coloured: the probability of at least 4 cured is 0.737. The expected number is 5 times 0.8, 4.', b, 408)

# ---------- 7 ----------
b = T(400, 26, 'Poisson: arrivals in one hour (mean 3)', 22, 700)
ox, oy = 90, 330
b += _sax(ox, oy, 640, 260, 'Patients arriving in one hour', 'Probability')
for v in (0.05, 0.10, 0.15, 0.20): b += L(ox, oy-v*1000, ox+640, oy-v*1000, c='#e3e8ef', w=1.5) + T(ox-10, oy-v*1000, f'{v:.2f}', 13, 400, INK, 'end')
for k, pv in enumerate([0.0498, 0.1494, 0.2240, 0.2240, 0.1680, 0.1008, 0.0504, 0.0216, 0.0081, 0.0027]):
    qx = ox+16+k*62; b += B(qx, oy-pv*1000, 44, max(pv*1000, 1), HOT if k >= 6 else SKY, 4) + T(qx+22, oy+18, str(k), 14, 700)
b += L(ox+16+6*62-9, oy, ox+16+6*62-9, oy-250, c=SRED, w=2.5, dash='6 5') + T(ox+16+6*62+4, oy-236, 'more than 5: 0.084', 14.5, 700, SRED, 'start')
b += T(400, 392, 'One nurse can manage 5 an hour; more arrive in about 8 hours of 100.', 15.5, 700, SGRY)
save('st07-poisson', 7, 'Poisson distribution', 'A bar chart of the Poisson distribution with a mean of 3 patients an hour. The probabilities of 0 to 9 arrivals are 0.050, 0.149, 0.224, 0.224, 0.168, 0.101, 0.050, 0.022, 0.008 and 0.003. The bars from 6 upwards are coloured: the probability of more than 5 arrivals is 0.084. One nurse can manage 5 an hour; more arrive in about 8 hours of 100.', b, 408)

b = T(400, 26, 'Random events, or a cluster?', 22, 700)
import random as _sr
_rg = _sr.Random(7)
b += _sc(20, 50, 370, 300, 'Random: fits a Poisson', '', SG, SGRN) + _sc(410, 50, 370, 300, 'Clustered: overdispersed', '', SR, SRED)
for si in range(30): b += O(46+_rg.random()*318, 104+_rg.random()*226, 7, SGRN)
for si in range(30):
    cx2, cy2 = (520, 160) if si < 18 else (690, 280)
    b += O(cx2+_rg.gauss(0, 22), cy2+_rg.gauss(0, 18), 7, SRED) if si < 26 else O(436+_rg.random()*318, 104+_rg.random()*226, 7, SRED)
b += T(205, 374, 'variance ≈ mean', 16, 700, SGRN) + T(595, 374, 'variance much larger than mean', 16, 700, SRED)
b += T(400, 406, 'A cluster suggests an outbreak, a dangerous place or a changing rate.', 15.5, 700, SGRY)
save('st07-cluster', 7, 'Random and clustered events', 'Two maps with 30 events each. Left, events spread at random, which fits a Poisson distribution, with variance about equal to the mean. Right, most events gather in two clusters, so the variance is much larger than the mean. A cluster suggests an outbreak, a dangerous place or a changing rate.', b, 422)

# ---------- 8 ----------
b = T(400, 26, 'The normal distribution and the 68–95–99.7 rule', 22, 700)
ox, oy, W, H = 40, 300, 720, 230
b += _sfill(ox, oy, W, H, -3, 3, SY) + _sfill(ox, oy, W, H, -2, 2, SG) + _sfill(ox, oy, W, H, -1, 1, SB)
b += L(*_sbell(ox, oy, W, H), c=NAVY, w=4) + L(ox, oy, ox+W, oy, w=2.5)
for z in range(-3, 4):
    qx = ox+W*(z+3.6)/7.2; b += L(qx, oy, qx, oy+8, w=2) + T(qx, oy+24, f'{150+10*z}', 14, 700) + T(qx, oy+44, ('μ' if z == 0 else f'{z:+d} SD'), 13, 400, SGRY)
b += T(400, 220, '68%', 18, 700, NAVY) + T(400, 252, 'within 1 SD', 13.5)
b += B(40, 52, 250, 108, '#fff', 10, '#c9d3df', 1.5) + B(54, 66, 18, 18, SB, 3, NAVY, 1) + T(82, 75, '68% within 1 SD', 14.5, 700, INK, 'start') + B(54, 98, 18, 18, SG, 3, SGRN, 1) + T(82, 107, '95% within 2 SD', 14.5, 700, INK, 'start') + B(54, 130, 18, 18, SY, 3, SBRN, 1) + T(82, 139, '99.7% within 3 SD', 14.5, 700, INK, 'start')
b += T(400, 378, 'Haemoglobin of healthy men, N(150, 10) g/L (invented)', 15.5, 700, SGRY)
save('st08-normal', 8, 'The normal distribution', 'A bell curve of the haemoglobin of healthy men, normal with mean 150 and SD 10 grams per litre, with a scale from 120 to 180. The central band from 140 to 160, within 1 SD, holds 68 percent; within 2 SD, 130 to 170, 95 percent; within 3 SD, 120 to 180, 99.7 percent.', b, 396)

b = T(400, 26, 'A reference range holds 95% of healthy people', 22, 700)
ox, oy, W, H = 40, 290, 720, 210
b += _sfill(ox, oy, W, H, -3.6, -1.96, SR) + _sfill(ox, oy, W, H, 1.96, 3.6, SR) + _sfill(ox, oy, W, H, -1.96, 1.96, SG)
b += L(*_sbell(ox, oy, W, H), c=NAVY, w=4) + L(ox, oy, ox+W, oy, w=2.5)
for (z, nm) in [(-1.96, '130'), (0, '150'), (1.96, '170')]:
    qx = ox+W*(z+3.6)/7.2; b += L(qx, oy, qx, oy+8, w=2) + T(qx, oy+24, nm, 14, 700)
b += T(400, 220, '95%: reference range', 17, 700, SGRN) + T(400, 248, 'mean ± 1.96 SD', 14)
b += T(110, 214, '2.5% of|healthy|people', 14, 700, SRED) + T(690, 214, '2.5% of|healthy|people', 14, 700, SRED)
b += T(400, 352, 'Outside the range is not the same as ill. Look at the whole person.', 15.5, 700, SGRY)
save('st08-reference', 8, 'Reference range', 'A bell curve of healthy men with the middle 95 percent shaded, from 130 to 170 grams per litre, mean plus or minus 1.96 SD: the reference range. The two tails, below 130 and above 170, each hold 2.5 percent of healthy people. Outside the range is not the same as ill; look at the whole person.', b, 370)

# ---------- 9 ----------
b = T(400, 26, 'Four ways to take a random sample', 22, 700)
for si, (hh, ff, hf) in enumerate([('Simple random', SB, NAVY), ('Systematic', SG, SGRN), ('Stratified', SY, SBRN), ('Cluster', SR, SRED)]):
    bx = 12+si*197; b += _sc(bx, 50, 185, 260, hh, '', ff, hf)
    for k in range(36):
        qx, qy = bx+28+(k % 6)*26, 112+(k//6)*28
        if si == 0: on = k in (2, 9, 17, 22, 28, 33)
        elif si == 1: on = k % 6 == 3
        elif si == 2: on = k in (1, 4, 14, 16, 25, 34)
        else: on = k in (0, 1, 6, 7, 28, 29, 34, 35)
        b += O(qx, qy, 8, HOT if on else '#c9d3df')
    if si == 2:
        for qy in (153, 209): b += L(bx+14, qy, bx+171, qy, c=SBRN, w=2, dash='5 4')
    if si == 3:
        b += B(bx+16, 98, 50, 52, 'none', 8, SRED, 2) + B(bx+120, 238, 50, 52, 'none', 8, SRED, 2)
for si, s in enumerate(['every person,|the same chance', 'every k-th,|random start', 'random from|each group', 'random groups,|such as villages']):
    b += T(104+si*197, 340, s, 14)
b += T(400, 392, 'Random choice leaves only chance error, and chance can be measured.', 15.5, 700, SGRY)
save('st09-methods', 9, 'Ways of sampling', 'Four panels of 36 dots, with the chosen people coloured. Simple random: every person has the same chance. Systematic: every k-th person after a random start, a whole column. Stratified: a random sample from each of three groups. Cluster: two whole groups chosen at random, such as villages. Random choice leaves only chance error, and chance can be measured.', b, 410)

b = T(400, 26, 'The central limit theorem in a simulation', 22, 700)
def _shist(ox, ttl, vals, cc, note):
    s = T(ox+120, 66, ttl, 15.5, 700) + _sax(ox, 300, 240, 200); m = max(vals)
    for k, v in enumerate(vals): s += B(ox+4+k*20, 300-v/m*180, 18, v/m*180, cc, 2)
    return s + T(ox+120, 330, note, 13.5, 700, SGRY)
b += _shist(20, 'People: hospital stays', [30, 26, 19, 14, 10, 7, 5, 4, 3, 2, 1, 1], SR, 'skewed, mean 5.0, SD 4.0')
b += _shist(285, 'Means of samples of 5', [3, 9, 18, 24, 22, 15, 9, 5, 3, 2, 1, 1], SY, 'less skewed, SD 1.79')
b += _shist(550, 'Means of samples of 30', [1, 3, 8, 16, 24, 26, 20, 12, 6, 3, 1, 0.5], SG, 'close to normal, SD 0.74')
b += T(400, 372, 'Means centre on the true mean, and their SD = SD ÷ √n.', 15.5, 700, SGRY)
save('st09-clt', 9, 'Central limit theorem', 'Three histograms from a simulation. Left, the hospital stays of individual people, strongly skewed, mean 5.0 days, SD 4.0. Middle, the means of 1,000 samples of 5 people, less skewed, SD 1.79. Right, the means of samples of 30, close to a normal bell, SD 0.74. Means centre on the true mean, and their SD equals the SD divided by the square root of n.', b, 390)

# ---------- 10 ----------
b = T(400, 26, '20 samples, 20 confidence intervals', 22, 700)
_ssc2 = lambda v: 120+(v-0.65)*2600
b += L(_ssc2(0.75), 50, _ssc2(0.75), 352, c=SGRN, w=3, dash='8 5') + T(_ssc2(0.75), 370, 'true value 0.75', 14.5, 700, SGRN)
_rg2 = _sr.Random(11)
for si in range(20):
    c = 0.75+_rg2.gauss(0, 0.0217) if si != 13 else 0.70
    lo, hi = c-0.0424, c+0.0424; miss = hi < 0.75 or lo > 0.75; qy = 62+si*14.5
    b += L(_ssc2(lo), qy, _ssc2(hi), qy, c=SRED if miss else NAVY, w=3) + O(_ssc2(c), qy, 4, SRED if miss else NAVY)
for v in (0.65, 0.70, 0.75, 0.80, 0.85): b += T(_ssc2(v), 392, f'{v:.2f}', 13.5)
b += T(690, 120, 'About 19 in 20|contain the|true value', 14.5, 700, NAVY) + T(690, 260, 'Red: these|missed it', 14.5, 700, SRED)
save('st10-intervals', 10, 'Many confidence intervals', 'Twenty horizontal lines, each a 95 percent confidence interval for vaccination coverage from a different random sample of 400 children, with a dashed vertical line at the true value of 0.75. Almost all the intervals cross the true value; one, in red, misses it. About 19 in 20 intervals contain the true value.', b, 408)

# ---------- 11 ----------
b = T(400, 26, 'The p-value is the area in both tails', 22, 700)
ox, oy, W, H = 40, 290, 720, 210
b += _sfill(ox, oy, W, H, -3.6, -2.4, SR) + _sfill(ox, oy, W, H, 2.4, 3.6, SR)
b += L(*_sbell(ox, oy, W, H), c=NAVY, w=4) + L(ox, oy, ox+W, oy, w=2.5)
for (z, nm) in [(-2.4, '−2.4'), (0, '0'), (2.4, '+2.4')]:
    qx = ox+W*(z+3.6)/7.2; b += L(qx, oy, qx, oy+8, w=2) + T(qx, oy+24, nm, 14, 700)
b += _sa(ox+W*(3.0+3.6)/7.2, 200, ox+W*(2.7+3.6)/7.2, 278, w=3) + T(ox+W*(3.0+3.6)/7.2, 186, '0.008', 14, 700, SRED)
b += _sa(ox+W*(-3.0+3.6)/7.2, 200, ox+W*(-2.7+3.6)/7.2, 278, w=3) + T(ox+W*(-3.0+3.6)/7.2, 186, '0.008', 14, 700, SRED)
b += T(400, 200, 'If H₀ is true:|z is usually|near 0', 15, 700, NAVY)
b += T(400, 340, 'z-score of the result (62 of 100 against 50%)', 15, 700) + T(400, 372, 'p = 0.008 + 0.008 = 0.016', 17, 700, SRED)
save('st11-pvalue', 11, 'The p-value', 'A bell curve of the z-score if the null hypothesis is true; z is usually near 0. The result, 62 of 100 healed against an expected 50 percent, gives z = 2.4. The two tails beyond minus 2.4 and plus 2.4 are shaded, each about 0.008, so the p-value is 0.016.', b, 392)

b = T(400, 26, 'Significant is not the same as important', 22, 700)
_ssc3 = lambda v: 110+(v+2)*38
b += L(_ssc3(0), 60, _ssc3(0), 300, c=INK, w=2.5) + T(_ssc3(0), 316, 'no effect', 14, 700) + L(_ssc3(5), 60, _ssc3(5), 300, c=SGRN, w=2.5, dash='7 5') + T(_ssc3(5), 316, 'smallest change that matters', 14, 700, SGRN)
for si, (lo, hi, nm, cc) in enumerate([(0.6, 1.4, 'Huge study: real but tiny', SRED), (3, 13, 'Small study: may be important, not sure', SBRN), (6, 12, 'Clear and important', SGRN), (-1, 2, 'Probably no effect that matters', SGRY)]):
    qy = 100+si*56; b += L(_ssc3(lo), qy, _ssc3(hi), qy, c=cc, w=5) + O(_ssc3((lo+hi)/2), qy, 6, cc) + B(_ssc3(-1.6)-4, qy-31, len(nm)*8.3, 22, '#fff', 4) + T(_ssc3(-1.6), qy-20, nm, 14.5, 700, cc, 'start')
for v in (0, 5, 10): b += T(_ssc3(v), 340, f'{v} mmHg', 13.5)
b += T(400, 378, 'Fall in blood pressure, with 95% confidence intervals', 15, 700, SGRY)
save('st11-importance', 11, 'Significance and importance', 'Four 95 percent confidence intervals for a fall in blood pressure, with a line at no effect, 0, and a dashed line at the smallest change that matters, 5 millimetres of mercury. A huge study shows a fall from 0.6 to 1.4: real but tiny. A small study shows 3 to 13: may be important, but not sure. A third shows 6 to 12: clear and important. A fourth shows minus 1 to 2: probably no effect that matters.', b, 396)

# ---------- 12 ----------
b = T(400, 26, 'Which test?', 22, 700)
b += _sp(400, 68, 260, 'What kind of outcome?', '#fff', 16, 38)
b += L(400, 87, 400, 104, 200, 104, 200, 120, w=2.5) + L(400, 104, 600, 104, 600, 120, w=2.5)
b += _sc(40, 120, 320, 56, 'Numerical', '', SB, NAVY) + _sc(440, 120, 320, 56, 'Categorical (counts)', '', SY, SBRN)
for (bx, hh, ss, ff) in [(20, 'Two groups', 't-test|(Mann–Whitney)', SB), (150, 'Same people|twice', 'paired t-test|(Wilcoxon)', SB), (280, '3 or more', 'ANOVA|(Kruskal–Wallis)', SB)]:
    b += L(200, 176, bx+60, 196, w=2) + B(bx, 196, 120, 64, SP, 10) + T(bx+60, 228, hh, 14, 700) + B(bx, 268, 120, 64, ff, 10) + T(bx+60, 300, ss, 13.5, 700, NAVY)
for (bx, hh, ss) in [(470, 'Expected counts|5 or more', 'chi-square'), (630, 'Small|counts', "Fisher's exact")]:
    b += L(600, 176, bx+60, 196, w=2) + B(bx, 196, 120, 64, SP, 10) + T(bx+60, 228, hh, 14, 700) + B(bx, 268, 120, 64, SY, 10) + T(bx+60, 300, ss, 14, 700, SBRN)
b += T(400, 362, 'In brackets: rank tests for skewed or ordinal data.', 15.5, 700, SGRY)
save('st12-choose', 12, 'Choosing a test', 'A decision tree. For a numerical outcome: two groups, the t-test, or Mann-Whitney; the same people twice, the paired t-test, or Wilcoxon; three or more groups, ANOVA, or Kruskal-Wallis. For a categorical outcome with counts: expected counts of 5 or more, the chi-square test; small counts, Fisher exact test. The tests in brackets are rank tests for skewed or ordinal data.', b, 380)

# ---------- 13 ----------
b = T(400, 26, 'Age and blood pressure of 10 adults', 22, 700)
ox, oy = 90, 320
_ssx3 = lambda a: ox+(a-25)*11.5; _ssy3 = lambda v: oy-(v-110)*6
b += _sax(ox, oy, 620, 250, 'Age (years)', 'Systolic BP (mmHg)')
for a in range(30, 80, 10): b += T(_ssx3(a), oy+18, str(a), 13.5)
for v in (120, 130, 140, 150): b += T(ox-10, _ssy3(v), str(v), 13.5, 400, INK, 'end') + L(ox, _ssy3(v), ox+620, _ssy3(v), c='#e3e8ef', w=1.5)
b += L(_ssx3(28), _ssy3(97.85+0.6218*28), _ssx3(78), _ssy3(97.85+0.6218*78), c=SRED, w=3.5)
for a, v in zip(range(30, 80, 5), [118, 121, 119, 128, 126, 135, 131, 142, 138, 147]): b += O(_ssx3(a), _ssy3(v), 8, SKY, NAVY, 2)
b += B(110, 62, 280, 76, '#fff', 10, SRED, 1.5) + T(250, 86, 'BP = 97.9 + 0.622 × age', 15.5, 700, SRED) + T(250, 116, 'r = 0.95, R² = 0.90', 15, 700)
b += T(400, 384, 'Use the line only inside the range of the data (30 to 75 years).', 15.5, 700, SGRY)
save('st13-scatter', 13, 'Scatter plot with a regression line', 'A scatter plot of age, 30 to 75 years, against systolic blood pressure, 118 to 147 millimetres of mercury, for 10 adults. The dots rise from left to right close to a red line: blood pressure equals 97.9 plus 0.622 times age; r is 0.95 and R squared 0.90. Use the line only inside the range of the data.', b, 400)

b = T(400, 26, "Simpson's paradox: severity confounds the comparison", 22, 700)
ox, oy = 90, 300
b += _sax(ox, oy, 620, 230, '', 'Deaths (%)')
for v in (5, 10, 15, 20): b += T(ox-10, oy-v*10, str(v), 13.5, 400, INK, 'end') + L(ox, oy-v*10, ox+620, oy-v*10, c='#e3e8ef', w=1.5)
for gi, (nm, a1, b1) in enumerate([('Severe patients', 20, 15), ('Mild patients', 1, 1), ('All patients', 4.8, 12.2)]):
    gx = ox+40+gi*200
    b += B(gx, oy-a1*10, 60, max(a1*10, 2), '#f2c14e', 4) + B(gx+70, oy-b1*10, 60, max(b1*10, 2), SKY, 4)
    b += T(gx+30, oy-a1*10-12, f'{a1:g}%', 13.5, 700) + T(gx+100, oy-b1*10-12, f'{b1:g}%', 13.5, 700) + T(gx+65, oy+20, nm, 14.5, 700)
b += B(560, 64, 18, 18, '#f2c14e', 3) + T(586, 73, 'Hospital A', 14, 700, INK, 'start') + B(680, 64, 18, 18, SKY, 3) + T(706, 73, 'Hospital B', 14, 700, INK, 'start')
b += T(400, 348, 'B is better for severe patients, but looks worse overall,', 15.5, 700, SRED) + T(400, 374, 'because 80% of its patients are severe. Compare like with like.', 15.5, 700, SGRY)
save('st13-confounding', 13, "Simpson's paradox", 'Bars of death rates in two hospitals. For severe patients, hospital A 20 percent and B 15 percent. For mild patients, both 1 percent. For all patients together, A 4.8 percent and B 12.2 percent. B is better for severe patients but looks worse overall, because 80 percent of its patients are severe. Compare like with like.', b, 392)
