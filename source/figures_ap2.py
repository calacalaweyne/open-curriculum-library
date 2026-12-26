"""Original diagrams for ANA102. Loaded by figures.py."""
RED1, BLU1, RED2, BLU2 = '#d11f1f', '#2b5fd0', '#f6b3ab', '#b9d2f8'
def curve(pts, c=INK, w=4, dash=''):  # smooth line through points
    d = f'M{pts[0][0]} {pts[0][1]}'
    for i in range(len(pts)-1):
        p0, p1, p2, p3 = pts[max(i-1, 0)], pts[i], pts[i+1], pts[min(i+2, len(pts)-1)]
        d += f'C{p1[0]+(p2[0]-p0[0])/6:.1f} {p1[1]+(p2[1]-p0[1])/6:.1f} {p2[0]-(p3[0]-p1[0])/6:.1f} {p2[1]-(p3[1]-p1[1])/6:.1f} {p2[0]} {p2[1]}'
    return Q(d, 'none', c, w, dash)
def labv(x1, y1, x2, y2, s, z=15, up=True): return lead(x1, y1, x2, y2) + T(x2, y2+(-12 if up else 13), s, z, 600)
def redcell(x, y, r=13): return E(x, y, r, r*.72, '#e5533d', '#a92f1d', 1.5) + E(x, y, r*.45, r*.28, '#f08a78')

# 1 clot
b = ''
for i, (h, s) in enumerate([('1. The vessel narrows', 'Less blood reaches the hole'), ('2. Platelets make a plug', 'They stick and call others'), ('3. Fibrin makes a net', 'The net holds the plug')]):
    x = 16 + i*262; b += B(x, 14, 244, 330, SOFT, 14) + T(x+122, 40, h, 18, 700) + T(x+122, 322, s, 15)
    t0, t1 = (150, 238) if i == 0 else (112, 266)
    b += B(x+10, t0, 224, t1-t0, '#fbd5cf', 0) + B(x+10, t0-12, 224, 12, '#c9543f', 0) + B(x+10, t1, 86, 12, '#c9543f', 0) + B(x+148, t1, 86, 12, '#c9543f', 0)
    for k in range(5): b += redcell(x+34+k*44, t0+24+(k % 2)*18)
    if i == 0: b += L(x+122, 80, x+122, 130, c=HOT, w=5, arr=True) + L(x+48, 300, x+48, 258, c=HOT, w=5, arr=True) + redcell(x+122, 262) + redcell(x+128, 288)
    if i > 0:
        for px, py in [(104, 262), (120, 254), (136, 264), (112, 274), (130, 276), (122, 266)]: b += E(x+px, py, 10, 7, '#f1c232', '#b8860b', 1.5)
    if i == 2:
        for dx, dy, ex, ey in [(94, 246, 152, 284), (96, 284, 150, 246), (94, 264, 152, 262), (110, 242, 134, 288), (136, 242, 108, 288)]: b += L(x+dx, dy, x+ex, ey, c=VIO, w=3)
        b += redcell(x+122, 246, 10)
save('ap01-clot', 1, 'Three steps that stop bleeding', 'Three pictures of a cut vessel: the vessel becomes narrow, platelets fill the hole, and threads of fibrin hold the plug.', b, 358)

# 1 groups
b = T(400, 30, 'Who can give red cells to whom?', 22, 700)
def person(x, y, s, f, c='#fff'): return O(x, y, 44, f) + T(x, y, s, 25, 700, c)
b += person(400, 100, 'O', NAVY) + person(180, 235, 'A', HOT, '#2b0b00') + person(620, 235, 'B', SKY) + person(400, 370, 'AB', VIO)
b += L(358, 122, 226, 202, w=4, arr=True) + L(442, 122, 574, 202, w=4, arr=True) + L(400, 148, 400, 320, w=4, arr=True) + L(222, 262, 352, 344, w=4, arr=True) + L(578, 262, 448, 344, w=4, arr=True)
b += T(556, 82, 'No A mark and no B mark:|fits all four groups', 15, 600, a='start') + T(60, 165, 'Anti-B|in the plasma', 15, 600, a='start') + T(740, 165, 'Anti-A|in the plasma', 15, 600, a='end') + T(462, 382, 'No anti-A and no anti-B:|can receive from all four', 15, 600, a='start')
b += B(60, 425, 680, 34, SUN, 10) + T(400, 442, 'Rh counts too: a person who is Rh-negative receives Rh-negative cells', 16, 600)
save('ap01-groups', 1, 'Safe red cells', 'Arrows show that group O red cells fit all groups, A fits A and AB, B fits B and AB, and AB fits only AB. Each group can also receive its own.', b, 470)

# 2 heart
b = Q('M250 110Q210 160 214 250Q230 370 400 450Q570 390 590 250Q590 150 540 110Z', '#f3c1b4', '#b3543f', 3)
b += Q('M262 132Q236 180 246 226H380V132Z', BLU2, BLU1, 2.5) + Q('M250 254Q260 350 386 410V254Z', BLU2, BLU1, 2.5) + Q('M420 132V226H548Q552 170 530 132Z', RED2, RED1, 2.5) + Q('M424 254V400Q520 360 536 254Z', RED2, RED1, 2.5)
b += T(312, 178, 'Right|atrium', 17, 700) + T(330, 330, 'Right|ventricle', 17, 700) + T(486, 178, 'Left|atrium', 17, 700) + T(474, 330, 'Left|ventricle', 17, 700)
b += L(286, 240, 344, 240, c='#fff', w=9) + L(286, 240, 312, 250, c=INK, w=3) + L(344, 240, 318, 250, c=INK, w=3) + L(454, 240, 512, 240, c='#fff', w=9) + L(454, 240, 480, 250, c=INK, w=3) + L(512, 240, 486, 250, c=INK, w=3)
b += Q('M300 60V128', 'none', BLU1, 24) + Q('M362 262Q372 150 372 58', 'none', BLU1, 20) + Q('M446 262Q428 150 432 52', 'none', RED1, 22) + Q('M640 160H540', 'none', RED1, 20)
b += L(300, 62, 300, 120, c='#fff', w=3, arr=True) + L(371, 120, 371, 66, c='#fff', w=3, arr=True) + L(432, 120, 432, 62, c='#fff', w=3, arr=True) + L(636, 160, 560, 160, c='#fff', w=3, arr=True)
b += T(210, 62, '1. From the body|(vena cava)', 15, 600) + T(352, 24, '2. To the lungs', 15, 600, a='middle') + T(476, 56, '4. To the body (aorta)', 15, 600, a='start') + T(650, 160, '3. From the lungs|(pulmonary veins)', 15, 600, a='start')
b += lab(290, 244, 176, 300, 'Tricuspid|valve', 15, 'end') + lab(512, 244, 640, 236, 'Mitral valve', 15) + lab(360, 256, 176, 356, 'Pulmonary|valve', 15, 'end') + lab(446, 254, 640, 296, 'Aortic valve', 15) + lab(540, 356, 640, 356, 'Thick wall', 15) + lab(402, 340, 402, 474, 'Septum', 15)
b += B(20, 410, 150, 26, BLU2, 6) + T(95, 423, 'Little oxygen', 14, 600) + B(20, 442, 150, 26, RED2, 6) + T(95, 455, 'Rich in oxygen', 14, 600)
save('ap02-heart', 2, 'Four rooms and four valves', 'Heart seen from the front. Blood from the body enters the right atrium and right ventricle and goes to the lungs. It returns to the left atrium and left ventricle and goes to the aorta.', b, 490)

# 2 conduction
b = Q('M70 60Q30 110 40 200Q60 320 200 390Q340 330 356 200Q360 110 320 60Z', '#f7d3c9', '#b3543f', 3) + L(198, 200, 198, 384, c='#b3543f', w=12) + L(46, 196, 350, 196, c='#b3543f', w=5)
b += Q('M92 92Q140 120 188 176', 'none', SUN, 6) + Q('M96 88Q190 60 290 110', 'none', SUN, 5, '8 7') + Q('M192 184V236M192 236Q190 330 176 366Q90 320 72 230M204 236Q206 330 220 366Q310 320 326 230', 'none', '#e0a100', 6)
b += O(88, 88, 15, HOT) + O(190, 180, 13, HOT) + lab(88, 88, 390, 66, '1. SA node: 60–100 a minute') + lab(190, 180, 390, 130, '2. AV node: short pause') + lab(196, 226, 390, 190, '3. Bundle of His') + lab(310, 290, 390, 250, '4. Purkinje fibres')
ecg = [(400, 370), (440, 370), (455, 352), (472, 370), (500, 370), (510, 382), (524, 292), (538, 396), (548, 370), (590, 370), (616, 340), (642, 370), (700, 370)]
b += B(390, 280, 390, 150, '#fff8f0', 10, '#e4c9ae', 1.5) + Q('M' + 'L'.join(f'{x} {y}' for x, y in ecg) + 'H760', 'none', INK, 3.5)
b += T(455, 334, 'P', 17, 700, HOT) + T(556, 300, 'QRS', 17, 700, HOT) + T(616, 322, 'T', 17, 700, HOT) + T(585, 414, 'P atria · QRS ventricles · T recovery', 14, 600)
save('ap02-conduction', 2, 'The signal and the ECG', 'The signal starts in the SA node, waits in the AV node and runs through the bundle of His and the Purkinje fibres. Beside it an ECG with P, QRS and T.', b, 445)

# 3 pressure
b = T(400, 28, 'Pressure falls along the way', 22, 700)
cols = [('Aorta', RED1), ('Arteries', RED1), ('Arterioles', '#e0705f'), ('Capillaries', VIO), ('Venules', '#7f9fe0'), ('Veins', BLU1), ('Venae cavae', BLU1)]
for i, (s, c) in enumerate(cols): b += B(90+i*98, 60, 94, 270, '#f4f8fc' if i % 2 else SOFT, 0) + T(137+i*98, 352, s, 14, 700, c)
for v in (0, 40, 80, 120): b += L(86, 320-v*2, 776, 320-v*2, c='#c9d6e4', w=1) + T(78, 320-v*2, str(v), 14, a='end')
wave = []
import math as _m
for k in range(0, 197):
    x = 90 + k; f = k/196; amp = 40*(1-f*.6); mid = 100 - 6*f; wave.append((x, 320-2*(mid+amp/2*_m.sin(k/196*_m.pi*2*7))))
b += Q('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in wave), 'none', RED1, 3)
b += curve([(wave[-1][0], wave[-1][1]), (330, 188), (380, 250), (430, 270), (482, 290), (560, 303), (640, 309), (700, 313), (776, 317)], RED1, 3.5)
b += T(30, 190, 'mmHg', 14, 600) + lab(98, 82, 126, 76, 'Systolic 120', 14) + lab(112, 163, 126, 210, 'Diastolic 80', 14) + lab(346, 208, 420, 130, 'Largest fall: here the|body controls pressure', 14) + lab(730, 314, 640, 262, 'Near zero', 14, 'end')
b += T(400, 384, 'Thick, elastic walls on the left. Thin walls and valves on the right.', 15, 600)
save('ap03-pressure', 3, 'Pressure in the vessels', 'A curve that falls from waves of 120 to 80 mmHg in the aorta, steeply in the arterioles, to about zero in the large veins.', b, 402)

# 4 response
b = T(400, 28, 'The second answer is faster and larger', 22, 700) + L(80, 330, 770, 330, w=3, arr=True) + L(80, 330, 80, 60, w=3, arr=True)
b += T(700, 356, 'Time', 16, 600) + T(92, 60, 'Antibodies in the blood', 15, 600, a='start')
b += curve([(130, 328), (180, 322), (225, 268), (260, 262), (300, 296), (350, 318)], HOT, 5) + curve([(150, 328), (215, 316), (275, 270), (320, 272), (380, 294), (440, 304)], SKY, 5)
b += curve([(470, 304), (490, 300), (515, 190), (545, 104), (590, 98), (660, 128), (760, 160)], SKY, 6) + curve([(470, 328), (500, 318), (530, 292), (560, 290), (620, 318)], HOT, 5)
b += L(130, 352, 130, 334, c=INK, w=4, arr=True) + L(470, 352, 470, 334, c=INK, w=4, arr=True) + T(130, 392, 'First meeting|or first vaccine', 14, 600) + T(470, 392, 'Second meeting|or next vaccine', 14, 600)
b += T(226, 246, 'IgM', 16, 700, '#a8431c') + T(330, 256, 'IgG', 16, 700, '#1D5FAE') + T(612, 80, 'IgG', 16, 700, '#1D5FAE') + T(596, 288, 'IgM', 16, 700, '#a8431c')
b += B(140, 116, 300, 74, SUN, 12) + T(290, 153, 'Between them: memory cells wait,|often for many years', 16, 600)
save('ap04-response', 4, 'First and second immune answer', 'After the first meeting antibodies rise slowly and stay low. After the second meeting IgG rises within days and much higher.', b, 418)

# 5 airways
b = Q('M330 26Q280 40 276 92L258 118L280 124Q276 152 300 156H350V196', 'none', SKIN, 5) + Q('M282 100Q320 88 352 104V190', 'none', HOT, 9) + Q('M296 138Q330 130 352 138', 'none', HOT, 7)
b += B(341, 190, 24, 100, '#dcecff', 4, SKY, 3) + ''.join(L(341, 206+k*13, 365, 206+k*13, c=SKY, w=4) for k in range(7)) + Q('M375 176V288', 'none', '#c98f6a', 8)
b += Q('M330 262Q240 270 214 360Q190 450 214 486Q290 470 334 486Q346 400 332 300Z', '#fbdcd6', '#c9786a', 3) + Q('M376 262Q466 270 492 360Q516 450 492 486Q440 474 416 480Q428 440 388 400Q364 380 374 300Z', '#fbdcd6', '#c9786a', 3)
b += Q('M353 288L316 334L292 392M316 334L262 356M292 392L262 430M292 392L306 440', 'none', SKY, 9) + Q('M353 288L418 326L440 376M418 326L462 350M440 376L424 420M440 376L468 426', 'none', SKY, 6)
b += Q('M196 506Q270 470 353 508Q440 470 512 506', 'none', '#b3300d', 7)
for x, y in [(255, 436), (246, 424), (262, 444), (302, 448), (314, 446)]: b += E(x, y, 8, 8, '#f7a8b8', '#c9546a', 1.5)
b += lab(300, 96, 190, 60, 'Nose', 15, 'end') + lab(352, 150, 540, 90, 'Pharynx (throat)', 15) + lab(353, 190, 540, 135, 'Epiglottis and larynx', 15) + lab(362, 236, 540, 180, 'Trachea with cartilage rings', 15) + lab(375, 262, 540, 225, 'Oesophagus lies behind', 15) + lab(330, 316, 176, 270, 'Right main bronchus:|wider and steeper', 15, 'end') + lab(420, 326, 540, 290, 'Left main bronchus', 15) + lab(254, 432, 176, 410, 'Air sacs', 15, 'end') + lab(490, 400, 540, 400, 'Left lung: two lobes', 15) + lab(214, 350, 176, 346, 'Right lung:|three lobes', 15, 'end') + lab(500, 500, 540, 480, 'Diaphragm', 15)
save('ap05-airways', 5, 'The way of the air', 'Nose, throat, larynx, trachea, bronchi and lungs above the diaphragm. The right main bronchus is wider and steeper than the left.', b, 530)

# 5 volumes
b = T(400, 26, 'What a spirometer shows', 22, 700); y0 = lambda v: 370 - v*.052
b += B(70, y0(5900), 470, y0(0)-y0(5900), SOFT, 0) + B(70, y0(1200), 470, y0(0)-y0(1200), '#d9e2ec', 0)
for v in (0, 1200, 2400, 2900, 5900): b += L(70, y0(v), 540, y0(v), c='#9db2c8', w=1.2, dash='5 5')
pts, x = [], 80
for k in range(3): pts += [(x, y0(2400)), (x+22, y0(2900))]; x += 44
pts += [(x, y0(2400)), (x+50, y0(5850)), (x+130, y0(1230)), (x+165, y0(2900)), (x+187, y0(2400)), (x+209, y0(2900)), (x+231, y0(2400)), (x+253, y0(2900)), (x+275, y0(2400))]
b += curve(pts, SKY, 4)
for v0, v1, s in [(2400, 2900, 'Tidal volume 500'), (2900, 5900, 'Inspiratory reserve 3,000'), (1200, 2400, 'Expiratory reserve 1,200'), (0, 1200, 'Residual volume 1,200:|always stays in the lung')]: b += L(552, y0(v0)-3, 552, y0(v1)+3, c=NAVY, w=5) + T(564, (y0(v0)+y0(v1))/2, s, 15, 700, a='start')
b += T(400, 398, 'All values in mL, for an average adult. Healthy people differ.', 14)
b += T(60, y0(5900), '5,900', 13, a='end') + T(60, y0(2900), '2,900', 13, a='end') + T(60, y0(2400)+4, '2,400', 13, a='end') + T(60, y0(1200), '1,200', 13, a='end') + T(60, y0(0), '0', 13, a='end')
save('ap05-volumes', 5, 'Lung volumes', 'Quiet breaths of 500 mL, then the deepest breath in and out. About 1,200 mL always stay in the lung.', b, 414)

# 6 exchange
b = T(400, 28, 'Gases move from high to low pressure (mmHg)', 21, 700)
b += E(400, 122, 66, 60, '#eaf4ff', SKY, 4)
b += T(400, 110, 'Air sac', 16, 700) + T(400, 134, 'O₂ 104 · CO₂ 40', 14, 600)
b += Q('M130 250V206Q130 192 150 192H400', 'none', BLU1, 24) + Q('M400 192H650Q670 192 670 206V250', 'none', RED1, 24) + Q('M130 250V354Q130 372 150 372H400', 'none', BLU1, 24) + Q('M400 372H650Q670 372 670 354V250', 'none', RED1, 24)
b += E(400, 440, 150, 40, PINK, SKIN, 3) + T(400, 430, 'Tissue cells', 16, 700) + T(400, 453, 'O₂ below 40 · CO₂ above 45', 14, 600)
b += L(372, 172, 372, 210, c=SUN, w=5, arr=True) + L(428, 212, 428, 170, c='#5a6b7d', w=5, arr=True) + L(372, 366, 372, 410, c=SUN, w=5, arr=True) + L(428, 412, 428, 366, c='#5a6b7d', w=5, arr=True)
b += L(130, 330, 130, 270, c='#fff', w=3, arr=True) + L(670, 230, 670, 310, c='#fff', w=3, arr=True)
b += B(170, 246, 190, 70, BLU2, 10) + T(265, 281, 'To the lung|O₂ 40 · CO₂ 45', 16, 600) + B(440, 246, 190, 70, RED2, 10) + T(535, 281, 'To the body|O₂ 95–100 · CO₂ 40', 16, 600)
b += L(610, 90, 650, 90, c=SUN, w=5, arr=True) + T(662, 90, 'Oxygen', 14, 600, a='start') + L(610, 118, 650, 118, c='#5a6b7d', w=5, arr=True) + T(662, 118, 'Carbon dioxide', 14, 600, a='start')
save('ap06-exchange', 6, 'Exchange in lung and tissue', 'Oxygen moves from the air sac into the blood and from the blood into the cells. Carbon dioxide moves the other way.', b, 492)

# 6 curve
xx, yy = lambda v: 100 + v*5.6, lambda v: 340 - v*2.6
b = T(400, 28, 'Below 90% the blood loses oxygen fast', 22, 700) + B(xx(60), yy(100), xx(100)-xx(60), yy(0)-yy(100), '#e6f6ef', 0) + B(xx(0), yy(100), xx(60)-xx(0), yy(0)-yy(100), '#fdeee8', 0)
for v in (0, 25, 50, 75, 100): b += L(100, yy(v), 660, yy(v), c='#cfdbe7', w=1) + T(90, yy(v), f'{v}%', 14, a='end')
for v in (0, 20, 40, 60, 80, 100): b += T(xx(v), 360, str(v), 14)
sat = [(0, 0), (10, 13), (20, 35), (27, 50), (40, 75), (50, 85), (60, 90), (80, 95.5), (100, 98)]
b += curve([(xx(p), yy(s)) for p, s in sat], RED1, 5) + T(380, 384, 'Pressure of oxygen (mmHg)', 15, 600) + T(100, 58, 'Saturation of haemoglobin', 15, 600, a='start')
for p, s, tx, ty, w0, a0 in [(100, 98, 676, 86, 'Lung: 98%', 'start'), (60, 90, 470, 168, 'Edge: 90%', 'start'), (40, 75, 366, 216, 'Resting tissue: 75%', 'start')]: b += O(xx(p), yy(s), 8, NAVY) + lab(xx(p), yy(s), tx, ty, w0, 15, a0)
b += T(548, 300, 'Flat: safe reserve', 16, 700, '#1f6b4d') + T(268, 318, 'Steep: danger', 16, 700, '#a8431c')
save('ap06-curve', 6, 'The oxygen curve', 'Saturation stays above 90% while the pressure of oxygen falls from 100 to 60 mmHg. Below 60 it falls steeply.', b, 402)

# 7 tract
b = Q('M400 40V132', 'none', '#e39b86', 16) + E(400, 34, 30, 16, HOT) + Q('M400 132Q440 134 458 160Q474 206 420 214Q392 214 380 204Q392 176 392 132Z', '#f4b6a5', '#b3543f', 3)
b += Q('M240 150Q330 118 394 150Q386 196 300 204Q244 200 240 150Z', '#9a4b30', '#6e3120', 2) + E(322, 208, 11, 18, '#4fa36b', '#2c6b42', 2) + Q('M384 226Q430 218 478 228', 'none', '#f1c56a', 15)
b += Q('M380 206Q352 220 360 246Q372 256 392 252', 'none', '#e39b86', 14)
b += Q('M300 430V292Q300 270 330 270H480Q504 270 504 296V400Q504 424 470 424Q440 424 424 440V474', 'none', '#c98a5a', 26) + Q('M300 442Q296 462 310 470', 'none', '#c98a5a', 9)
b += Q('M392 252Q440 262 470 296Q340 292 334 318Q340 336 466 330Q474 352 344 352Q336 372 466 376Q466 396 350 392Q326 398 312 404', 'none', '#f0a58f', 13)
for x1, y1, x2, y2, s, a in [(400, 34, 560, 34, 'Mouth', 'start'), (400, 90, 560, 76, 'Oesophagus', 'start'), (450, 180, 560, 128, 'Stomach', 'start'), (460, 227, 560, 180, 'Pancreas', 'start'), (504, 320, 560, 300, 'Large intestine', 'start'), (440, 352, 560, 350, 'Small intestine', 'start'), (424, 462, 560, 440, 'Rectum and anus', 'start'), (262, 168, 200, 130, 'Liver', 'end'), (320, 212, 200, 200, 'Gallbladder', 'end'), (362, 232, 200, 256, 'Duodenum', 'end'), (306, 468, 200, 440, 'Appendix', 'end')]: b += lab(x1, y1, x2, y2, s, 16, a)
save('ap07-tract', 7, 'The digestive tract and its helpers', 'Mouth, oesophagus, stomach, small and large intestine, with liver, gallbladder and pancreas beside them.', b, 494)

# 7 swallow
b = ''
for i, (h, s) in enumerate([('Breathing', 'The airway is open'), ('Swallowing', 'The airway is covered'), ('Aspiration', 'Food enters the airway')]):
    x = 16 + i*262; b += B(x, 14, 244, 330, '#fdeee8' if i == 2 else SOFT, 14) + T(x+122, 40, h, 19, 700, '#a8431c' if i == 2 else INK) + T(x+122, 322, s, 14, 600)
    b += Q(f'M{x+40} 84Q{x+110} 62 {x+140} 100V180', 'none', '#f3c1b4', 26) + Q(f'M{x+34} 132Q{x+90} 112 {x+124} 150', 'none', '#e0705f', 22)
    b += Q(f'M{x+112} 200V296', 'none', '#a9cff7', 24) + Q(f'M{x+154} 176V296', 'none', '#e0b08f', 20)
    if i == 1: b += Q(f'M{x+92} 188Q{x+112} 176 {x+132} 190', 'none', NAVY, 9) + O(x+152, 214, 12, HOT) + L(x+152, 234, x+152, 276, c=HOT, w=5, arr=True) + L(x+78, 240, x+78, 196, c=NAVY, w=4, arr=True)
    else: b += Q(f'M{x+96} 192L{x+84} 158', 'none', NAVY, 9)
    if i == 0: b += L(x+112, 206, x+112, 280, c=NAVY, w=4, arr=True)
    if i == 2: b += O(x+112, 226, 12, HOT) + L(x+112, 246, x+112, 288, c=HOT, w=5, arr=True)
    b += T(x+62, 284, 'Air-|way', 14, 600) + T(x+204, 280, 'Oeso-|phagus', 14, 600)
b += T(400, 368, 'Dark blue: epiglottis. Orange: food.', 15, 600)
save('ap07-swallow', 7, 'Safe and unsafe swallowing', 'Three pictures of the throat: open airway while breathing, covered airway while swallowing, and food that falls into the airway.', b, 384)

# 8 villus
b = Q('M60 420V400Q110 400 130 370V140Q130 60 200 60T270 140V370Q290 400 330 400V420Z', '#fbd9cc', '#b3543f', 3) + Q('M60 400Q110 400 126 372V140Q126 56 200 56T274 140V372Q292 400 332 400', 'none', '#e0705f', 7, '14 4')
b += Q('M170 416V150Q172 104 200 104T232 150V416', 'none', RED1, 5) + ''.join(Q(f'M172 {150+k*44}Q200 {162+k*44} 231 {150+k*44}', 'none', VIO, 3) for k in range(6)) + Q('M201 420V150', 'none', '#e6b422', 14)
b += B(20, 420, 360, 26, '#e39b86', 0) + T(200, 433, 'Muscle', 14, 700)
b += O(60, 180, 9, SKY) + O(76, 206, 9, SKY) + O(52, 226, 9, SKY) + L(88, 200, 164, 200, c=SKY, w=4, arr=True) + E(346, 316, 14, 11, SUN, '#b8860b') + E(332, 344, 12, 9, SUN, '#b8860b') + L(318, 330, 214, 330, c='#b8860b', w=4, arr=True) + T(62, 154, 'Sugars,|amino acids', 14, 600) + T(352, 292, 'Fat', 14, 600)
b += lab(222, 124, 420, 90, 'Capillaries: sugars, amino acids, minerals', 15) + T(426, 114, 'to the portal vein and the liver', 15, a='start') + lab(203, 176, 420, 180, 'Lacteal (lymph): fats, vitamins A, D, E, K', 15) + T(426, 204, 'to the large veins near the heart', 15, a='start') + lab(272, 250, 420, 262, 'One layer of cells with microvilli,', 15) + T(426, 284, 'new every three to five days', 15, a='start')
b += B(420, 330, 350, 84, SUN, 12) + T(595, 372, 'Folds, villi and microvilli make|a surface of 30 m² or more', 16, 700)
save('ap08-villus', 8, 'One villus of the small intestine', 'A finger of the gut wall with capillaries that take sugars and amino acids, and a lymph vessel that takes fats.', b, 460)

# 9 fed
b = ''
for i, (h, s, f, arr) in enumerate([('After a meal', 'Insulin: store', '#e6f6ef', 1), ('Between meals', 'Glucagon: give back', '#fff3dc', 0)]):
    x = 16+i*392; b += B(x, 14, 376, 380, f, 14) + T(x+188, 42, h, 21, 700) + T(x+188, 70, s, 17, 600, '#1f6b4d' if arr else '#8F4A0B')
    b += B(x+118, 176, 140, 56, RED2, 12, RED1, 2) + T(x+188, 204, 'Glucose|in the blood', 16, 700)
    for bx, by, t1, t2 in [(x+20, 100, 'Gut', 'gives glucose' if arr else 'is empty'), (x+232, 100, 'Liver', 'stores glycogen' if arr else 'breaks glycogen'), (x+20, 270, 'Muscle', 'takes glucose' if arr else 'burns fat'), (x+232, 270, 'Fat tissue', 'stores fat' if arr else 'sets fat free')]:
        b += B(bx, by, 124, 54, '#fff', 10, '#9db2c8', 1.5) + T(bx+62, by+18, t1, 16, 700) + T(bx+62, by+39, t2, 14)
    if arr: b += L(x+100, 156, x+140, 176, c=NAVY, w=4, arr=True) + L(x+236, 176, x+276, 157, c=NAVY, w=4, arr=True) + L(x+140, 234, x+102, 266, c=NAVY, w=4, arr=True) + L(x+236, 234, x+274, 266, c=NAVY, w=4, arr=True)
    else: b += L(x+276, 156, x+238, 175, c=NAVY, w=4, arr=True) + Q(f'M{x+294} 326V342H{x+100}', 'none', '#b8860b', 4) + L(x+100, 342, x+82, 342, x+82, 328, c='#b8860b', w=4, arr=True) + L(x+188, 234, x+188, 262, c=NAVY, w=4, arr=True) + B(x+152, 266, 72, 40, SUN, 10) + T(x+188, 287, 'Brain', 15, 700)
    b += T(x+188, 366, 'The liver feeds the brain', 15, 600) if not arr else T(x+188, 366, 'All cells use glucose', 15, 600)
save('ap09-fed', 9, 'After a meal and between meals', 'After a meal insulin moves glucose into liver, muscle and fat tissue. Between meals glucagon lets the liver give glucose back, and muscle burns fat.', b, 408)

# 9 heat
b = E(400, 262, 74, 100, SKIN, '#b9805d', 2) + O(400, 128, 48, SKIN) + O(384, 124, 4, INK) + O(416, 124, 4, INK) + Q('M386 146Q400 156 414 146', 'none', INK, 3) + B(290, 366, 220, 16, '#8aa4bf', 4) + T(400, 262, '37 °C', 24, 700)
for x, y, h, s, col in [(20, 40, 'Radiation', 'Heat rays go to a cold wall', '#fff3dc'), (530, 40, 'Convection', 'Moving air takes heat away', SOFT), (20, 270, 'Evaporation', 'Water dries and takes heat', '#e6f6ef'), (530, 270, 'Conduction', 'Touching a cold table', '#ece4ff')]: b += B(x, y, 250, 84, col, 14) + T(x+125, y+28, h, 20, 700) + T(x+125, y+58, s, 15)
b += L(340, 190, 276, 112, c=HOT, w=5, arr=True) + L(460, 190, 524, 112, c=SKY, w=5, arr=True) + L(322, 280, 276, 300, c='#2f8f6d', w=5, arr=True) + L(440, 372, 526, 336, c=VIO, w=5, arr=True)
b += T(400, 414, 'If the air is hotter than the skin, only evaporation still cools the body.', 16, 600)
save('ap09-heat', 9, 'Four ways to lose heat', 'A person loses heat by radiation, convection, evaporation and conduction.', b, 432)

# 10 nephron
b = Q('M36 96H110', 'none', RED1, 12) + Q('M60 168H110', 'none', RED1, 8) + E(140, 132, 54, 54, '#fff3dc', '#c79a16', 5) + Q('M108 112Q150 96 160 118Q168 138 134 134Q112 136 122 156Q146 170 164 148', 'none', RED1, 7)
b += Q('M192 132Q214 132 220 112Q232 86 250 112Q262 150 280 124Q296 98 312 124V330Q312 372 344 372T376 330V150Q376 116 400 112Q424 104 438 124Q452 148 474 132H520', 'none', '#e0a93a', 20) + Q('M530 70V420', 'none', '#e0a93a', 26)
b += B(16, 216, 776, 2, '#b9c8d8', 0) + T(780, 236, 'Medulla: salty', 14, 600, a='end') + T(780, 203, 'Cortex', 14, 600, a='end')
b += T(120, 60, '1. Filtration', 17, 700, '#a8431c')
b += L(262, 96, 262, 58, c='#1f6b4d', w=5, arr=True) + T(278, 34, '2. Taken back: all glucose,|two thirds of the water', 14, 700, '#1f6b4d') + L(300, 300, 262, 300, c='#1f6b4d', w=5, arr=True) + T(218, 300, 'Water', 14, 700, '#1f6b4d') + L(388, 260, 424, 260, c='#1f6b4d', w=5, arr=True) + T(448, 260, 'Salt', 14, 700, '#1f6b4d')
b += L(438, 60, 438, 104, c=VIO, w=5, arr=True) + T(446, 34, '3. Added:|H⁺, potassium', 14, 700, VIO)
b += L(546, 300, 588, 300, c='#1f6b4d', w=5, arr=True) + T(598, 300, 'Water, if ADH is there', 14, 700, '#1f6b4d', a='start') + lab(500, 132, 598, 160, 'Aldosterone: sodium back', 14) + labv(140, 180, 100, 236, 'Glomerulus|in its capsule', 14, False) + labv(344, 380, 344, 404, 'Loop of Henle', 14, False) + lab(532, 90, 598, 90, 'Collecting duct', 14)
b += L(530, 424, 530, 456, c=INK, w=5, arr=True) + T(546, 446, 'Urine: about 1.5 of 180 litres', 15, 700, a='start')
save('ap10-nephron', 10, 'One nephron and its three steps', 'Blood is filtered in the glomerulus. The tubule takes back glucose, water and salt, adds acid and potassium, and the collecting duct sends urine on.', b, 466)

# 11 water
b = T(400, 28, 'A man of 70 kg has about 42 litres of water', 22, 700) + B(40, 60, 430, 270, SKY2, 16, SKY, 3) + B(490, 60, 180, 270, '#dff3ea', 16, '#2f8f6d', 3) + B(690, 60, 80, 270, RED2, 16, RED1, 3)
b += T(255, 130, 'Inside the cells', 20, 700) + T(255, 172, '28 litres', 28, 700, NAVY) + T(255, 230, 'Mainly potassium (K⁺)', 17, 600) + T(580, 130, 'Between|the cells', 18, 700) + T(580, 180, '11 litres', 24, 700, NAVY) + T(580, 230, 'Mainly|sodium (Na⁺)', 16, 600) + T(730, 130, 'Plasma', 16, 700) + T(730, 180, '3 litres', 17, 700, NAVY) + T(730, 230, 'Na⁺ and|protein', 14, 600)
b += L(436, 290, 526, 290, c=INK, w=4, arr=True) + L(526, 308, 436, 308, c=INK, w=4, arr=True) + L(650, 290, 708, 290, c=INK, w=4, arr=True) + L(708, 308, 650, 308, c=INK, w=4, arr=True)
b += T(255, 356, 'Two thirds', 16, 600) + T(630, 356, 'One third: this part is lost first', 16, 600) + B(140, 380, 520, 36, SUN, 10) + T(400, 398, 'Water follows salt from one space to the other', 17, 700)
save('ap11-water', 11, 'Where the body water lies', 'About 28 litres inside the cells with potassium, 11 litres between the cells and 3 litres in the plasma with sodium.', b, 430)

# 12 female
b = Q('M330 120Q400 96 470 120Q470 200 430 262H370Q330 200 330 120Z', '#f2a7a0', '#a8483f', 4) + Q('M362 138Q400 126 438 138Q430 200 408 250H392Q370 200 362 138Z', '#fbdcd6', '#c9786a', 2) + B(374, 262, 52, 34, '#e58c84', 8, '#a8483f', 3) + B(370, 296, 60, 100, '#f7c6bd', 14, '#a8483f', 3) + L(400, 262, 400, 296, c='#fff', w=5)
b += Q('M334 130Q250 84 196 120Q172 146 190 172', 'none', '#d9786c', 14) + Q('M466 130Q550 84 604 120Q628 146 610 172', 'none', '#d9786c', 14)
for x, s in ((190, -1), (610, 1)):
    for k in range(4): b += Q(f'M{x} 170Q{x+s*(k*8-12)} 184 {x+s*(k*10-15)} 192', 'none', '#d9786c', 5)
    b += E(x-s*30, 206, 34, 22, '#fff3dc', '#c79a16', 3) + O(x-s*40, 204, 7, HOT) + O(x-s*22, 210, 5, HOT) + O(x-s*28, 198, 4, HOT)
b += labv(250, 104, 180, 62, 'Uterine tube: fertilisation') + labv(220, 222, 150, 262, 'Ovary: eggs, hormones', 15, False) + lab(448, 170, 560, 262, 'Uterus: strong muscle', 15) + lab(420, 180, 560, 300, 'Endometrium: the lining', 15) + lab(424, 280, 560, 338, 'Cervix', 15) + lab(428, 350, 560, 376, 'Vagina', 15)
b += T(400, 420, 'Front view, cut open', 14)
save('ap12-female', 12, 'Female organs inside the body', 'Front view of the uterus with two uterine tubes and two ovaries, the cervix and the vagina.', b, 436)

# 12 cycle
xd = lambda d: 90 + (d-1)*23.8
b = T(400, 26, 'One cycle of 28 days', 22, 700) + B(xd(1), 50, xd(6)-xd(1), 330, '#fde3df', 0) + B(xd(6), 50, xd(14)-xd(6), 330, '#fff7e3', 0) + B(xd(14), 50, 24, 330, SUN, 0) + B(xd(15), 50, xd(29)-xd(15), 330, '#ece4ff', 0)
b += curve([(xd(1), 206), (xd(5), 200), (xd(9), 176), (xd(12), 96), (xd(13.5), 92), (xd(15), 150), (xd(18), 152), (xd(22), 128), (xd(26), 176), (xd(29), 206)], HOT, 5) + curve([(xd(1), 214), (xd(13), 212), (xd(16), 186), (xd(20), 106), (xd(23), 102), (xd(26), 160), (xd(29), 212)], VIO, 5) + curve([(xd(1), 208), (xd(11), 204), (xd(13), 170), (xd(14), 70), (xd(15), 170), (xd(17), 204), (xd(29), 210)], SKY, 4)
b += T(xd(9)-20, 118, 'Oestrogen', 15, 700, '#a8431c') + T(xd(24.7), 86, 'Progesterone', 15, 700, VIO) + T(xd(16.6), 66, 'LH', 15, 700, '#1D5FAE')
b += Q('M' + 'L'.join(f'{xd(d):.0f} {y}' for d, y in [(1, 268), (3, 300), (5, 322), (8, 312), (14, 276), (20, 258), (27, 252), (29, 262), (29, 330), (1, 330)]) + 'Z', '#f2a7a0', '#a8483f', 3) + T(xd(15), 304, 'Lining of the uterus', 15, 700)
for d in (1, 5, 14, 21, 28): b += T(xd(d)+12, 350, str(d), 15, 700)
b += T(46, 350, 'Day', 14, 600) + T(46, 140, 'Hor-|mones', 14, 600) + T(xd(3.5), 368, 'Bleeding', 13, 600) + T(xd(10), 368, 'Egg ripens', 13, 600) + T(xd(14.5), 396, 'The egg leaves', 14, 700) + T(xd(22), 368, 'Ready for an embryo', 13, 600)
save('ap12-cycle', 12, 'Hormones and lining in one cycle', 'Oestrogen rises before day 14, LH jumps up and the egg leaves, and progesterone is high afterwards. The lining is shed, grows and waits.', b, 412)

# 12 male
b = E(330, 130, 74, 52, SKY2, SKY, 3) + T(330, 130, 'Bladder', 16, 700) + Q('M370 168Q420 156 426 190Q392 200 352 190', '#f1c56a', '#b8860b', 2)
b += Q('M331 226V256Q330 276 290 280H170Q140 282 142 330', 'none', '#e3b59c', 44) + Q('M331 176V256Q330 278 290 280H176Q142 284 142 344', 'none', SUN, 7) + Q('M300 178H362L350 226H312Z', '#d9a0e0', '#8b4a96', 3) + Q('M331 172V232', 'none', SUN, 7)
b += E(300, 366, 62, 52, '#f3d3bf', '#b9805d', 3) + E(298, 368, 30, 38, '#fbe9dd', '#b9805d', 3) + Q('M322 336Q344 366 322 398', 'none', '#c2703f', 9) + Q('M326 336Q398 300 408 210Q412 178 380 180', 'none', '#2f8f6d', 6)
b += Q('M470 60V240Q460 292 440 300', 'none', '#c98a5a', 26)
b += lab(346, 200, 560, 160, 'Prostate: around the urethra', 15) + lab(400, 172, 560, 116, 'Seminal vesicle: fluid', 15) + lab(400, 252, 560, 216, 'Vas deferens: carries sperm', 15) + lab(326, 384, 560, 372, 'Epididymis: sperm ripen', 15) + lab(296, 380, 560, 410, 'Testis: sperm, testosterone', 15) + lab(470, 260, 560, 270, 'Rectum', 15) + lab(238, 366, 150, 396, 'Scrotum', 15, 'end') + labv(220, 281, 150, 222, 'Urethra: urine|and semen', 15)
save('ap12-male', 12, 'Male organs, side view', 'Bladder, prostate, seminal vesicle, urethra, testis with epididymis, and the vas deferens. The rectum lies behind.', b, 434)

# 13 circulation
b = ''
for i, h in enumerate(('Before birth', 'After the first breath')):
    x = 16+i*392; b += B(x, 14, 376, 430, SOFT if i == 0 else '#e6f6ef', 14) + T(x+188, 40, h, 20, 700)
    b += B(x+116, 74, 144, 52, '#d9e2ec' if i == 0 else '#cfe6ff', 12) + T(x+188, 100, 'Lungs: full of|fluid' if i == 0 else 'Lungs: open,|full of air', 15, 600)
    for bx, by, f, s in [(x+112, 190, BLU2, 'Right atrium'), (x+112, 250, BLU2, 'Right ventricle'), (x+192, 190, RED2, 'Left atrium'), (x+192, 250, RED2, 'Left ventricle')]: b += B(bx, by, 76, 54, f, 6, '#7a8da1', 1.5) + T(bx+38, by+(32 if 'at' in s else 27), s.replace(' ', '|'), 13, 600)
    b += Q(f'M{x+112} 277H{x+70}V100H{x+112}', 'none', BLU1, 6) + Q(f'M{x+268} 277H{x+318}V330', 'none', RED1, 8) + B(x+230, 334, 130, 44, RED2, 10) + T(x+295, 356, 'Aorta: body', 15, 700) + Q(f'M{x+262} 100H{x+288}V217H{x+270}', 'none', RED1, 6)
    if i == 0:
        b += L(x+174, 199, x+206, 199, c=HOT, w=3.5, arr=True) + Q(f'M{x+70} 155H{x+318}V277', 'none', HOT, 6, '10 7') + B(x+16, 388, 120, 44, MINT, 10) + T(x+76, 410, 'Placenta', 16, 700) + Q(f'M{x+36} 386V217H{x+100}', 'none', HOT, 7)
        b += T(x+48, 344, 'Ductus venosus|past the liver', 13, 700, '#a8431c', a='start') + T(x+180, 140, 'Ductus arteriosus', 13, 700, '#a8431c') + T(x+190, 174, 'Foramen ovale', 13, 700, '#a8431c')
        b += Q(f'M{x+296} 380V412H{x+144}', 'none', BLU1, 5)
    else:
        b += L(x+190, 192, x+190, 242, c=INK, w=6) + T(x+190, 172, 'Door shut', 14, 700) + T(x+182, 146, 'Duct closes: 1–3 days', 13, 600) + Q(f'M{x+230} 356H{x+40}V217H{x+106}', 'none', BLU1, 6) + T(x+134, 382, 'All blood now passes|the lungs', 15, 700)
save('ap13-circulation', 13, 'The way of the blood before and after birth', 'Before birth three short ways, shown in orange, lead blood past the liver and the lungs. After the first breath they close, and all blood passes the lungs.', b, 456)
