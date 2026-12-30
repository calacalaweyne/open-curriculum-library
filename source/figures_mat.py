"""Original diagrams for MAT103. Loaded by figures.py."""
WARM, ROSE, LILA, GRID = '#fff6da', '#ffe3dc', '#ece6fb', '#c9d3df'
def _c(x, y, w, h, s, f=SOFT, z=20, w8=700): return B(x, y, w, h, f, 12, INK, 2) + T(x+w/2, y+h/2, s, z, w8)
def _n(x, y, n, f=INK): return O(x, y, 18, f) + T(x, y, str(n), 20, 700, '#fff')
def _syr(x, y, w, frac, k=1, f='#9fd0ff'):
    return B(x, y, w, 44*k, '#fff', 6, INK, 3) + B(x+2, y+2, (w-4)*frac, 44*k-4, f, 3) + L(x+w*frac, y+2, x+w*frac, y+44*k-2, w=8) + L(x+w*frac, y+22*k, x+w+46, y+22*k, w=5) + L(x+w+46, y+4, x+w+46, y+44*k-4, w=6) + L(x-26, y+22*k, x, y+22*k, w=8)
def _axes(x0, y0, x1, y1, xt, yt): return L(x0, y0, x1, y0, w=3) + L(x0, y0, x0, y1, w=3) + T((x0+x1)/2, y0+54, xt, 19, 700) + T(x0-6, y1-20, yt, 19, 700, a='start')
def _poly(ps, c=HOT, w=5, d=''): return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"%s/>' % (' '.join(f'{x:.1f},{y:.1f}' for x, y in ps), c, w, f' stroke-dasharray="{d}"' if d else '')

# 1 place value, number line, order
b = ''
for i, (h, s, d) in enumerate([('Millions', '1,000,000', '4'), ('Hundred|thousands', '100,000', '0'), ('Ten|thousands', '10,000', '7'), ('Thousands', '1,000', '2'), ('Hundreds', '100', '5'), ('Tens', '10', '0'), ('Ones', '1', '0')]):
    x = 12+i*111; b += B(x, 40, 104, 84, [WARM, SOFT, SOFT, SOFT, MINT, MINT, MINT][i], 8, INK, 2) + T(x+52, 68 if '|' in h else 64, h, 17, 700) + T(x+52, 107, s, 15 if i < 2 else 17) + B(x, 132, 104, 96, '#fff', 8, INK, 3) + T(x+52, 182, d, 52, 700, HOT if d != '0' else INK)
b += T(400, 262, '4,072,500: four million, seventy-two thousand, five hundred', 21, 700) + L(740, 18, 60, 18, w=4, arr=True) + B(290, 4, 220, 28, '#fff', 4) + T(400, 18, 'each step × 10', 19, 700)
save('ma01-place', 1, 'Each place is worth ten times more', 'Seven boxes with the places millions, hundred thousands, ten thousands, thousands, hundreds, tens and ones. The digits are 4, 0, 7, 2, 5, 0, 0. An arrow to the left says: each step times 10. The number is 4,072,500.', b, 286)
b = L(40, 150, 764, 150, w=5, arr=True)
for i in range(-20, 11, 5): x = 100+(i+20)*20; b += L(x, 138, x, 162, w=4) + T(x, 184, str(i).replace('-', '−'), 21, 700)
b += O(100, 150, 11, '#4b9be8', INK, 2) + O(200, 150, 11, HOT, INK, 2) + T(100, 108, 'freezer|−20', 19, 700) + T(216, 108, 'too warm|−15', 19, 700) + L(500, 110, 500, 134, w=3, arr=True) + T(500, 92, 'zero', 19, 700)
b += L(300, 40, 100, 40, w=4, arr=True) + T(200, 22, 'less', 20, 700) + L(520, 40, 720, 40, w=4, arr=True) + T(620, 22, 'more', 20, 700)
save('ma01-line', 1, 'The number line', 'A line from minus 20 to 10. To the left is less, to the right is more. A freezer at minus 20 is on the left of minus 15, which is too warm.', b, 210)
b = ''
for i, (h, s, f) in enumerate([('Brackets', '( )', SUN), ('Powers', '3²', LILA), ('× and ÷', 'from left to right', MINT), ('+ and −', 'from left to right', SOFT)]):
    x = 14+i*197; b += B(x, 40, 180, 100, f, 14, INK, 2) + _n(x+90, 38, i+1) + T(x+90, 82, h, 24, 700) + T(x+90, 116, s, 18) + (L(x+182, 90, x+194, 90, w=5, arr=True) if i < 3 else '')
b += B(60, 176, 330, 118, '#fff', 12, INK, 2) + T(225, 204, '200 + 3 × 150', 24, 700) + T(225, 236, '200 + 450', 22) + T(225, 270, '= 650', 24, 700, '#14713d') + B(412, 176, 330, 118, '#fff', 12, INK, 2) + T(577, 204, '(200 + 3) × 150', 24, 700) + T(577, 236, '203 × 150', 22) + T(577, 270, '= 30,450', 24, 700)
save('ma01-order', 1, 'The right order', 'Four steps: 1 brackets, 2 powers, 3 multiply and divide from left to right, 4 add and subtract from left to right. Example: 200 + 3 × 150 = 200 + 450 = 650. With a bracket: (200 + 3) × 150 = 203 × 150 = 30,450.', b, 310)

# 2 bars, places, moving point
b = ''
for r, (n, t) in enumerate([(1, 1), (2, 1), (4, 3), (8, 6)]):
    y = 14+r*76
    for i in range(n): b += B(150+i*600/n, y, 600/n, 60, [SKY, SKY, '#ffb23e', '#ffb23e'][r] if i < t else '#fff', 0, INK, 3) + T(150+(i+.5)*600/n, y+30, '1 whole' if n == 1 else f'1/{n}', 20, 700, '#fff' if r < 2 and i < t else INK)
    b += T(136, y+30, ['1', '1/2', '3/4', '6/8'][r], 28, 700, a='end')
b += L(600, 156, 600, 312, w=5, c=HOT, dash='9 7') + T(400, 336, '3/4 and 6/8 are the same amount', 21, 700)
save('ma02-bars', 2, 'Parts of a whole', 'Four bars of equal length. The first is one whole. The second is cut in 2, and 1 part is coloured: one half. The third is cut in 4, and 3 parts are coloured: three quarters. The fourth is cut in 8, and 6 parts are coloured: six eighths. Three quarters and six eighths end at the same place.', b, 356)
b = ''
for i, (h, d, f) in enumerate([('tens', '1', MINT), ('ones', '2', MINT), ('', '.', '#fff'), ('tenths', '3', WARM), ('hundredths', '7', WARM), ('thousandths', '5', WARM)]):
    x = [30, 165, 300, 375, 510, 645][i]; w = 125 if h else 65
    b += (B(x, 10, w, 46, f, 8, INK, 2) + T(x+w/2, 33, h, 18, 700) + B(x, 64, w, 96, '#fff', 8, INK, 3) + T(x+w/2, 114, d, 52, 700)) if h else O(x+w/2, 134, 11, HOT)
b += T(332, 176, 'the point', 18, 700, HOT) + T(160, 190, 'whole', 21, 700) + T(572, 190, 'parts of one', 21, 700) + T(400, 228, '12.375 = 12 + 3/10 + 7/100 + 5/1000', 23, 700)
save('ma02-places', 2, 'Places after the point', 'The number 12.375. Before the point: 1 ten and 2 ones. After the point: 3 tenths, 7 hundredths and 5 thousandths.', b, 252)
b = ''
for y, a, r, op, c, s in [(10, '0.250', '250', '× 1,000', MINT, 'point 3 places right: larger'), (142, '75', '0.075', '÷ 1,000', ROSE, 'point 3 places left: smaller')]:
    b += _c(20, y, 200, 88, a, '#fff', 40) + L(228, y+44, 556, y+44, w=6, arr=True) + _c(306, y+14, 170, 60, op, c, 28) + _c(566, y, 214, 88, r, c, 40) + T(392, y+108, s, 21, 700)
save('ma02-point', 2, 'The point moves', '0.250 times 1,000 is 250: the point moves 3 places to the right, and the number is larger. 75 divided by 1,000 is 0.075: the point moves 3 places to the left, and the number is smaller.', b, 272)

# 3 hundred square, change, bag
b = ''
for r in range(10):
    for c in range(10): b += B(40+c*32, 14+r*32, 32, 32, '#ffb23e' if r*10+c < 25 else '#fff', 0, INK, 1.5)
b += T(200, 356, '25 of 100 squares', 21, 700)
for i, (h, s) in enumerate([('25%', 'percent'), ('25/100', 'fraction'), ('1/4', 'simple fraction'), ('0.25', 'decimal')]): b += B(430, 14+i*82, 340, 70, [SUN, SOFT, MINT, LILA][i], 12, INK, 2) + T(520, 49+i*82, h, 29, 700) + T(680, 49+i*82, s, 20)
save('ma03-hundred', 3, 'Twenty-five percent in four ways', 'A square of 100 small squares. 25 are coloured. The same amount can be written as 25%, 25/100, 1/4 or 0.25.', b, 378)
b = L(40, 290, 400, 290, w=3) + B(80, 70, 110, 220, SKY, 4, INK, 2) + B(250, 92, 110, 198, '#ffb23e', 4, INK, 2) + B(250, 70, 110, 22, '#fff', 0, HOT, 3) + T(135, 180, '60 kg', 25, 700, '#fff') + T(305, 190, '54 kg', 25, 700) + T(135, 314, 'old = 100%', 20, 700) + T(305, 314, 'new', 20, 700) + T(305, 46, '6 kg less', 20, 700, HOT)
b += B(430, 40, 350, 250, SOFT, 14) + T(605, 72, 'Change in percent', 23, 700) + _n(464, 122, 1) + T(494, 122, 'difference: 54 − 60 = −6', 20, a='start') + _n(464, 176, 2) + T(494, 176, 'divide by the OLD: −6 ÷ 60', 20, a='start') + _n(464, 230, 3) + T(494, 230, '× 100: −10%', 22, 700, a='start')
save('ma03-change', 3, 'The old value is the whole', 'Two bars. The old weight is 60 kg and is 100%. The new weight is 54 kg, 6 kg less. Three steps: difference 54 minus 60 is minus 6; divide by the old, minus 6 divided by 60; times 100 is minus 10%.', b, 336)
b = B(70, 30, 170, 230, '#dff0ff', 22, INK, 3) + B(136, 8, 38, 24, '#fff', 8, INK, 3) + B(100, 84, 110, 76, '#fff', 6, INK, 2) + T(155, 110, 'Glucose', 19, 700) + T(155, 138, '5%', 27, 700, HOT) + T(155, 222, '1,000 mL', 21, 700) + L(155, 262, 155, 306, w=7, c=SKY)
b += L(262, 146, 324, 146, w=6, arr=True)
for i, (v, g) in enumerate([('100 mL', '5 g'), ('500 mL', '25 g'), ('1,000 mL', '50 g')]):
    y = 22+i*92; b += _c(338, y, 190, 72, v, SOFT, 24) + L(534, y+36, 572, y+36, w=5, arr=True) + _c(584, y, 190, 72, g, SUN, 27)
b += T(556, 312, 'the strength stays 5%, the amount grows', 20, 700)
save('ma03-bag', 3, 'What 5% means', 'A bag of 1,000 mL of glucose 5%. In 100 mL there are 5 g, in 500 mL 25 g, and in 1,000 mL 50 g. The strength stays 5%, and the amount grows with the volume.', b, 334)

# 4 parts, double line, two kinds
b = ''
for i in range(10): b += B(40+i*72, 60, 72, 96, HOT if i == 0 else '#bfe3ff', 0, INK, 3) + T(76+i*72, 108, 'product' if i == 0 else 'water', 16, 700, '#fff' if i == 0 else INK)
b += L(40, 40, 112, 40, w=3) + T(76, 22, '1 part', 20, 700) + L(112, 40, 760, 40, w=3) + T(436, 22, '9 parts', 20, 700) + L(40, 178, 760, 178, w=3) + T(400, 202, '10 parts in all', 23, 700) + _c(70, 232, 300, 62, '1 part to 9 parts', SOFT, 23) + T(400, 263, '=', 34, 700) + _c(430, 232, 300, 62, '1 in 10', SUN, 23)
save('ma04-parts', 4, 'One part to nine parts is one in ten', 'A bar with 10 equal parts. 1 part is product, and 9 parts are water. 1 part to 9 parts is the same as 1 in 10.', b, 312)
b = L(90, 90, 770, 90, w=5, arr=True) + L(90, 190, 770, 190, w=5, arr=True) + T(78, 90, 'mL', 22, 700, a='end') + T(78, 190, 'mg', 22, 700, a='end')
for v in range(0, 9): x = 110+v*76; b += L(x, 78, x, 102, w=4 if v in (1, 5, 8) else 2) + L(x, 178, x, 202, w=4 if v in (1, 5, 8) else 2) + T(x, 58, str(v), 23 if v in (1, 5, 8) else 18, 700 if v in (1, 5, 8) else 400, HOT if v in (1, 8) else INK) + T(x, 226, str(v*24), 23 if v in (1, 5, 8) else 18, 700 if v in (1, 5, 8) else 400, HOT if v in (1, 8) else INK) + (L(x, 104, x, 174, w=3, dash='6 6', c=HOT if v != 5 else INK) if v in (1, 5, 8) else '')
b += '<path d="M486 26Q336 -8 192 34" fill="none" stroke="%s" stroke-width="4" marker-end="url(#a)"/>' % INK + B(300, 0, 76, 30, '#fff', 4) + T(338, 15, '÷ 5', 22, 700) + '<path d="M192 250Q440 296 712 252" fill="none" stroke="%s" stroke-width="4" marker-end="url(#a)"/>' % INK + B(410, 258, 76, 32, '#fff', 4) + T(448, 274, '× 8', 22, 700)
save('ma04-lines', 4, 'First one, and then as many as you want', 'Two lines, one for mL and one for mg. 5 mL go with 120 mg. Divide by 5: 1 mL goes with 24 mg. Multiply by 8: 8 mL go with 192 mg.', b, 300)
b = _axes(70, 270, 370, 60, 'patients', 'meals') + _poly([(70, 270), (350, 80)], '#1a8a4a', 6) + T(220, 24, 'Together', 24, 700) + T(256, 232, 'double, double', 19, 700)
b += _axes(470, 270, 770, 60, 'rate of the drip', 'hours') + _poly([(470+x, 270-9000/(x+18)*.42) for x in range(4, 285, 8)], HOT, 6) + T(620, 24, 'Opposite', 24, 700) + T(650, 130, 'double, half', 19, 700)
save('ma04-two', 4, 'Together or opposite', 'Two graphs. Left, together: more patients, more meals; the line goes up. Right, opposite: a faster drip, fewer hours; the curve goes down.', b, 340)

# 5 stairs, syringe, thermometer, spoons
b = ''
for i, (h, s, f) in enumerate([('kg', 'a bag of|sugar', LILA), ('g', 'a paper|clip', SOFT), ('mg', 'dust', WARM), ('microgram', 'too small|to see', ROSE)]):
    x = 16+i*194; y = 90+i*56; b += B(x, y, 186, 350-y, f, 0, INK, 3) + T(x+93, y+30, h, 26, 700) + T(x+93, y+66 if '|' in s else y+58, s, 18)
    if i < 3: b += '<path d="M%s %sQ%s %s %s %s" fill="none" stroke="%s" stroke-width="5" marker-end="url(#a)"/>' % (x+110, y-8, x+230, y-32, x+274, y+46, HOT) + T(x+252, y-26, '× 1,000', 21, 700, HOT)
b += L(650, 384, 150, 384, w=5, arr=True) + B(304, 366, 192, 36, '#fff', 4) + T(400, 384, 'going up: ÷ 1,000', 21, 700)
save('ma05-stairs', 5, 'The staircase of mass', 'Four stairs going down: kg, g, mg, microgram. Each step down is times 1,000. Going up is divided by 1,000.', b, 408)
b = B(120, 70, 560, 90, '#fff', 8, INK, 4) + B(123, 73, 360, 84, '#bfe3ff', 4) + L(488, 73, 488, 157, w=12) + L(494, 115, 770, 115, w=8) + L(770, 80, 770, 150, w=9) + L(60, 115, 120, 115, w=10)
for i in range(0, 16): x = 120+i*35; b += L(x, 70, x, 70+(34 if i % 5 == 0 else 18), w=4 if i % 5 == 0 else 2) + (T(x, 46, str(i//5), 25, 700) if i % 5 == 0 else '')
b += T(700, 46, 'mL', 22, 700) + L(400, 232, 400, 172, w=4, arr=True, c=HOT) + T(400, 254, '1.6 mL', 26, 700, HOT) + L(295, 184, 330, 184, w=4) + T(250, 212, 'one space: 1 ÷ 5 = 0.2 mL', 19, 700)
b = b.replace(B(123, 73, 360, 84, '#bfe3ff', 4), B(123, 73, 272, 84, '#bfe3ff', 4)).replace(L(488, 73, 488, 157, w=12), L(406, 73, 406, 157, w=12)).replace(L(494, 115, 770, 115, w=8), L(412, 115, 770, 115, w=8))
save('ma05-syringe', 5, 'Count the spaces', 'A syringe with the numbers 0, 1, 2 and 3 mL. Between two numbers there are 5 spaces, so one space is 0.2 mL. The liquid reaches the third line after 1: 1.6 mL.', b, 280)
b = B(80, 118, 640, 44, '#fff', 22, INK, 3) + B(100, 128, 40+470, 24, '#ff8a75', 12) + O(76, 140, 34, '#ff8a75', INK, 3)
for c, n in [(0, 'water freezes'), (8, ''), (2, ''), (20, 'room'), (37, 'body'), (39, ''), (50, '')]:
    x = 140+c*11.2; b += L(x, 106, x, 118, w=3) + L(x, 162, x, 174, w=3)
    if c not in (2, 8, 39): b += T(x, 90, f'{c}', 23, 700) + T(x, 194, f'{round(c*1.8+32, 1):g}', 23, 700) + (T(x, 58, n, 18) if n else '')
b += T(756, 90, '°C', 25, 700) + T(756, 194, '°F', 25, 700) + T(196, 226, '2 to 8 °C: refrigerator', 18, 700, '#1f63b5', a='start') + L(162, 212, 230, 212, w=6, c='#1f63b5')
b += _c(150, 254, 500, 50, '°C  × 1.8  + 32  = °F', SUN, 25)
b = b.replace(B(100, 128, 510, 24, '#ff8a75', 12), B(100, 128, 40+37*11.2, 24, '#ff8a75', 12))
save('ma05-thermo', 5, 'Two scales for one temperature', 'A thermometer with two scales. 0 degrees Celsius is 32 Fahrenheit, water freezes. 20 is 68, room. 37 is 98.6, body. 50 is 122. The refrigerator for vaccines is between 2 and 8 degrees Celsius. Celsius times 1.8 plus 32 gives Fahrenheit.', b, 316)
b = ''
for i, (v, s, c) in enumerate([(2.5, 'small spoon', ROSE), (5, 'the dose', MINT), (7.3, 'large spoon', ROSE)]):
    x = 60+i*250; r = 26+v*5; b += (f'<ellipse cx="{x+90}" cy="90" rx="{r*1.25:.0f}" ry="{r:.0f}" fill="#dfe6ee" stroke="{INK}" stroke-width="3"/><ellipse cx="{x+90}" cy="92" rx="{r*1.02:.0f}" ry="{r*.76:.0f}" fill="#9fd0ff"/>' + L(x+90+r*1.25, 90, x+90+r*1.25+52, 78, w=9)) if i != 1 else _syr(x+20, 68, 120, .5)
    b += _c(x+10, 178, 170, 86, f'{v} mL|{round(v/5*100)}% of 5 mL', c, 21) + T(x+94, 288, s, 20, 700)
save('ma05-spoons', 5, 'Kitchen spoons are not measures', 'A small spoon holds 2.5 mL, 50% of a dose of 5 mL. A syringe holds exactly 5 mL, 100%. A large spoon holds 7.3 mL, 146%.', b, 308)

# 6 sizes, doubling, pH
b = L(40, 170, 770, 170, w=5, arr=True)
for i, (p, s, r, f) in enumerate([('10⁻⁷', 'virus', 5, ROSE), ('10⁻⁶', 'bacterium', 8, '#b9e6c9'), ('10⁻⁵', 'red cell', 13, '#ff8a75'), ('10⁻⁴', 'a hair,|across', 18, '#b9a88f'), ('10⁻³', 'pinhead', 24, GRID), ('10⁰', 'child', 40, SUN)]):
    x = 86+i*122; b += L(x, 158, x, 182, w=4) + O(x, 134-r, r, f, INK, 2) + T(x, 206, p+' m', 23, 700) + T(x, 240, s, 19)
b += T(647, 170, '//', 30, 700, HOT) + T(330, 26, 'one step to the right: 10 times larger', 21, 700)
save('ma06-sizes', 6, 'Sizes as powers of ten', 'A line of sizes in metres, not to scale. About ten to the minus 7: virus. Minus 6: bacterium. Minus 5: red cell. Minus 4: a hair, across. Minus 3: pinhead. Ten to the 0, one metre: child. One step to the right is ten times larger.', b, 270)
b = _axes(110, 330, 770, 50, 'hours', 'bacteria')
for v in range(0, 5): y = 330-v*62; b += (L(110, y, 770, y, w=1, c=GRID) if v else '') + T(98, y, f'{v*100000:,}', 18, a='end')
ps = [(t/3, 100*2**t) for t in range(0, 13)]; b += _poly([(110+h*160, 330-n/100000*62) for h, n in [(k/30, 100*2**(k/10)) for k in range(0, 121)]], HOT, 6)
for h, n in [(1, 800), (2, 6400), (3, 51200), (4, 409600)]: b += O(110+h*160, 330-n/100000*62, 8, '#fff', INK, 3) + T(110+h*160, 354, str(h), 20, 700) + T(110+h*160-14, 330-n/100000*62-24, f'{n:,}', 20, 700, a='end' if h > 2 else 'middle')
b += T(330, 150, 'It looks harmless|for a long time', 21, 700)
save('ma06-double', 6, 'From 100 to more than 400,000 in four hours', 'A curve of bacteria that begin at 100 and double every 20 minutes. After 1 hour 800, after 2 hours 6,400, after 3 hours 51,200, after 4 hours 409,600. The curve is flat for a long time and then very steep.', b, 396)
b = ''
for i in range(0, 15):
    c = ['#e8503a', '#ea6440', '#ec7a48', '#ef9152', '#f2aa5e', '#f5c46c', '#f3dc86', '#cfe3a0', '#a8dba8', '#86cdb8', '#6fb9c8', '#629fcf', '#5a85c9', '#546cbc', '#4f56ab'][i]; b += B(28+i*50, 100, 50, 66, c, 0, INK, 1.5) + T(53+i*50, 133, str(i), 24, 700, '#fff' if i < 2 or i > 11 else INK)
b += T(130, 192, 'more acid', 21, 700) + T(690, 192, 'less acid', 21, 700)
for v, s, y in [(1.5, 'stomach', 60), (5.5, 'skin', 60), (7.4, 'blood', 60)]: b += T(53+v*50, y, s, 20, 700) + L(53+v*50, 74, 53+v*50, 96, w=3, arr=True)
b += '<path d="M403 210Q378 236 354 212" fill="none" stroke="%s" stroke-width="4" marker-end="url(#a)"/>' % INK + T(400, 256, 'one step down: 10 times more H⁺', 22, 700) + T(400, 22, 'pH', 26, 700)
save('ma06-ph', 6, 'The pH scale', 'A coloured scale from 0 to 14. Low numbers are more acid, high numbers are less acid. The stomach is near 1.5, the skin near 5.5, and blood 7.4. One step down means ten times more hydrogen ions.', b, 280)

# 7 balance, bmi
def _bal(y, l, r, s): return L(180, y+70, 620, y+70, w=9) + P(f'M400 {y+72}L372 {y+118}H428Z', NAVY) + _c(110, y, 220, 60, l, SUN, 27) + _c(470, y, 220, 60, r, MINT, 27) + T(400, y+30, '=', 36, 700)
b = _bal(6, '3x + 200', '500', '') + T(716, 92, '− 200 on|both sides', 20, 700, HOT) + _bal(140, '3x', '300', '') + T(716, 226, '÷ 3 on|both sides', 20, 700, HOT) + _bal(274, 'x', '100', '')
save('ma07-balance', 7, 'An equation is a level balance', 'Three balances. 3x plus 200 equals 500. Take 200 from both sides: 3x equals 300. Divide both sides by 3: x equals 100.', b, 402)
X = lambda v: 40+(v-14)*36; b = ''
for a0, a1, s, f in [(14, 18.5, 'under-|weight', '#bfe3ff'), (18.5, 25, 'normal|range', '#b9e6c9'), (25, 30, 'over-|weight', '#ffe08a'), (30, 34, 'obesity', '#ffb09e')]: b += B(X(a0), 60, X(a1)-X(a0), 92, f, 0, INK, 2) + T((X(a0)+X(a1))/2, 106, s, 21, 700)
for v in (18.5, 25, 30): b += T(X(v), 176, f'{v:g}', 24, 700) + L(X(v), 54, X(v), 160, w=4)
b += T(400, 22, 'BMI of an adult, kg ÷ (m × m)', 22, 700) + L(X(22.9), 238, X(22.9), 158, w=4, c=HOT, arr=True) + T(X(22.9), 256, 'Mr Petrov: 22.9', 21, 700, HOT)
save('ma07-bmi', 7, 'The ranges of the BMI for adults', 'A bar with four ranges. Below 18.5 underweight, 18.5 to 24.9 normal range, 25 to 29.9 overweight, 30 and more obesity. Mr Petrov with 22.9 is in the normal range.', b, 276)

# 8 label, path, range, stop
b = B(30, 20, 320, 150, WARM, 6, INK, 3) + T(190, 46, 'ORDER', 20, 700) + T(190, 84, 'Medicine Lumo', 21) + T(190, 122, '180 mg', 32, 700, HOT) + T(190, 152, 'by mouth, now', 18) + _c(110, 184, 160, 48, 'want', HOT, 24).replace(f'fill="{INK}"', 'fill="#fff"')
b += B(470, 8, 90, 26, GRID, 6, INK, 3) + B(410, 34, 210, 196, '#fff', 14, INK, 3) + T(515, 62, 'Lumo syrup', 21, 700) + T(515, 112, '120 mg', 30, 700, '#1f63b5') + T(515, 146, 'in 5 mL', 28, 700, '#14713d') + T(515, 204, 'bottle: 100 mL', 17)
b += L(690, 100, 622, 110, w=4, arr=True) + _c(692, 74, 96, 48, 'have', SOFT, 23) + L(690, 160, 616, 148, w=4, arr=True) + _c(692, 140, 96, 48, 'volume', MINT, 21) + T(710, 212, 'not needed', 18, 700) + L(658, 210, 596, 206, w=3, arr=True)
b += _c(130, 262, 540, 60, '180 ÷ 120 × 5 = 7.5 mL', SUN, 29)
save('ma08-label', 8, 'Where the facts stand', 'An order: medicine Lumo, 180 mg, by mouth, now. This is what we want. A bottle: 120 mg in 5 mL. 120 mg is what we have, and 5 mL is the volume. The size of the bottle, 100 mL, is not needed. 180 divided by 120 times 5 is 7.5 mL.', b, 340)
b = ''
for i, (h, s, f) in enumerate([('Read', 'want, have,|volume', SOFT), ('Convert', 'one unit', WARM), ('Estimate', 'more or|less?', MINT), ('Calculate', 'step by step', LILA), ('Compare', 'estimate|and range', MINT), ('Check', 'a second|person, alone', SUN)]):
    x = 20+(i % 3)*262; y = 40+(i//3)*170; b += B(x, y, 236, 118, f, 14, INK, 2) + _n(x+118, y-2, i+1) + T(x+118, y+42, h, 26, 700) + T(x+118, y+82, s, 20) + (L(x+240, y+59, x+256, y+59, w=5, arr=True) if i % 3 < 2 else '')
b += L(662, 162, 662, 176, 138, 176, 138, 186, w=4, arr=True)
save('ma08-path', 8, 'Six steps for every dose', 'Six steps: 1 read what you want, what you have and the volume. 2 convert to one unit. 3 estimate, more or less. 4 calculate step by step. 5 compare with the estimate and the range. 6 check by a second person, alone.', b, 336)
def _rng(y, lo, hi, v, k, ok, s):
    x = lambda q: 60+q*2.8; return T(60, y-46, s, 20, 700, a='start') + L(60, y, 740, y, w=4) + B(x(lo), y-20, x(hi)-x(lo), 40, '#9bdcb3', 4, INK, 2) + T(x(lo), y+40, str(lo), 21, 700) + T(x(hi), y+40, str(hi), 21, 700) + O(x(v), y, 13, '#14713d' if ok else HOT, INK, 3) + T(x(v)+(0 if not ok else -4), y-36, f'order {v}', 20, 700, '#14713d' if ok else HOT) + (T(x(v)+(56 if ok else 30), y+40, 'in the range' if ok else 'STOP: telephone', 20, 700, '#14713d' if ok else HOT, a='start'))
b = _rng(80, 140, 210, 200, 1, True, 'Child of 14 kg') + _rng(212, 90, 135, 180, 1, False, 'Child of 9 kg') + T(400, 292, 'mg for one dose, with 10 to 15 mg for each kg', 20, 700)
b = b.replace(T(60+200*2.8-4, 44, 'order 200', 20, 700, '#14713d'), T(60+200*2.8-4, 44, 'order 200', 20, 700, '#14713d'))
save('ma08-range', 8, 'Inside or outside the range', 'Two lines in mg for one dose. A child of 14 kg: the range is 140 to 210, and the order of 200 is in the range. A child of 9 kg: the range is 90 to 135, and the order of 180 is outside. Stop and telephone.', b, 312)
b = P('M322 20H478L560 102V218L478 300H322L240 218V102Z', '#d93a22') + T(400, 160, 'STOP', 62, 700, '#fff')
for x, y, s in [(14, 26, 'more than 2 or 3|tablets or ampoules'), (14, 124, 'a tiny part|of a tablet'), (14, 222, 'far from|my estimate'), (576, 26, 'outside|the range'), (576, 124, 'the family says:|“never so much”'), (576, 222, 'not sure of a letter,|point or unit')]: b += _c(x, y, 212, 78, s, WARM, 18)
save('ma08-stop', 8, 'Six reasons to stop and ask', 'A stop sign with six reasons: more than 2 or 3 tablets or ampoules; a tiny part of a tablet; far from my estimate; outside the range; the family says never so much; not sure of a letter, point or unit.', b, 320)

# 9 dilution, drip, tape
def _jug(x, top, lvl, f, n=0, dots=()):
    return B(x, top, 170, 300-top, '#fff', 8, INK, 3) + B(x+3, 300-lvl, 164, lvl-3, f, 5) + ''.join(O(x+q, 300-r, 6, HOT) for q, r in dots)
D = [(30, 12), (62, 24), (96, 10), (132, 22), (48, 34), (84, 36), (116, 34), (148, 38)]
b = _jug(60, 60, 48, '#ffd9b8', dots=D) + L(262, 200, 370, 200, w=6, arr=True) + T(316, 160, '+ 1,800 mL|water', 21, 700) + _jug(400, 60, 226, '#e3f1ff', dots=[(30, 30), (80, 60), (134, 40), (50, 110), (110, 120), (150, 150), (40, 180), (96, 200)])
b += T(145, 326, '200 mL of 5%', 22, 700) + T(485, 326, '2,000 mL of 0.5%', 22, 700) + _c(604, 90, 184, 150, 'the same|8 points,|more space', SUN, 21)
save('ma09-dilute', 9, 'The amount stays, the volume grows', 'Left: 200 mL of 5%, with 8 points close together. Add 1,800 mL of water. Right: 2,000 mL of 0.5%, with the same 8 points and more space between them.', b, 350)
b = ''
for i, (f, n, r) in enumerate([(20, 42, 9), (60, 125, 5)]):
    x = 60+i*390; b += B(x, 10, 110, 74, '#dff0ff', 14, INK, 3) + T(x+55, 47, '500 mL', 20, 700) + L(x+55, 86, x+55, 116, w=5) + B(x+22, 116, 66, 116, '#fff', 12, INK, 3) + B(x+25, 194, 60, 35, '#9fd0ff', 8) + ''.join(O(x+55, 130+k*(22 if i == 0 else 13), r, '#3f8ee0', INK, 1.5) for k in range(3 if i == 0 else 5)) + L(x+55, 234, x+55, 282, w=5)
    b += T(x+130, 128, f'{f} drops|in 1 mL', 23, 700, a='start') + T(x+130, 198, f'{n} drops|each minute', 23, 700, HOT, a='start')
b += T(400, 310, 'both: 500 mL in 4 hours, 125 mL each hour', 21, 700)
save('ma09-drip', 9, 'The same rate with two kinds of set', 'Two drip chambers for 500 mL in 4 hours, 125 mL each hour. The set with 20 drops in 1 mL needs about 42 drops each minute. The set with 60 small drops in 1 mL needs 125 drops each minute.', b, 332)
b = B(80, 20, 230, 340, '#e9f4ff', 26, INK, 3) + B(83, 190, 224, 167, '#9fd0ff', 22) + B(250, 60, 46, 278, '#fff', 3, INK, 2)
for i in range(11): y = 74+i*25.4; b += L(250, y, 266, y, w=2) + (T(281, y, f'{(8+i):02d}', 16, 700) if i % 2 == 0 else '')
b += T(160, 46, '1,000 mL', 21, 700) + L(440, 125, 300, 125, w=4, arr=True, c='#14713d') + T(452, 119, '10:00: it should be here,|200 mL gone', 21, 700, '#14713d', a='start') + L(440, 201, 300, 201, w=4, arr=True, c=HOT) + T(452, 206, '10:00: it is here,|500 mL gone', 21, 700, HOT, a='start') + _c(452, 266, 320, 70, 'Too fast: look at the patient,|call the nurse', SUN, 19)
save('ma09-tape', 9, 'A strip of tape with the hours', 'A bag of 1,000 mL with a strip of tape from 08 to 18 hours. At 10:00 it should have lost 200 mL. It has lost 500 mL. It is too fast: look at the patient, call the nurse.', b, 376)

# 10 fever, slope, growth, half-life, cut axis
b = _axes(90, 320, 770, 54, 'time', '°C'); Y = lambda t: 320-(t-36)*62
for v in range(36, 41): b += L(90, Y(v), 770, Y(v), w=1.5, c=GRID) + T(76, Y(v), str(v), 20, 700, a='end')
pts = [(6, 37.4), (10, 38.6), (14, 39.2), (18, 38.4), (22, 37.8), (30, 37.2)]; X = lambda h: 110+(h-6)*26.5
b += L(90, Y(38), 770, Y(38), w=3, c=HOT, dash='10 7') + T(766, Y(38)-14, 'fever from here', 18, 700, HOT, a='end') + _poly([(X(h), Y(t)) for h, t in pts], '#1f63b5', 5)
for h, t in pts: b += O(X(h), Y(t), 7, '#fff', '#1f63b5', 4) + T(X(h), 344, f'{h % 24:02d}:00', 18) + T(X(h)+{18: 24, 6: 14}.get(h, 0), Y(t)+(26 if h == 6 else -22), str(t), 19, 700)
b = b.replace(T(430, 374, 'time', 19, 700), T(430, 378, 'time', 19, 700))
save('ma10-temp', 10, 'A temperature chart', 'A line graph of temperature. 06:00: 37.4. 10:00: 38.6. 14:00: 39.2. 18:00: 38.4. 22:00: 37.8. 06:00 the next day: 37.2. A broken line at 38 degrees shows where fever begins.', b, 396)
b = _axes(90, 330, 640, 54, 'hours', 'mL gone'); X = lambda h: 90+h*104; Y = lambda v: 330-v*.52
for v in range(100, 501, 100): b += L(90, Y(v), 640, Y(v), w=1.5, c=GRID) + T(78, Y(v), str(v), 19, 700, a='end')
for h in range(0, 6): b += T(X(h), 354, str(h), 19, 700)
b += _poly([(X(0), Y(0)), (X(5), Y(500))], '#1f63b5', 6) + L(X(1), Y(100), X(4), Y(100), X(4), Y(400), w=4, c=HOT, dash='9 7') + O(X(1), Y(100), 8, '#fff', INK, 3) + O(X(4), Y(400), 8, '#fff', INK, 3) + B(X(2.5)-60, Y(100)+8, 120, 30, '#fff', 4) + T(X(2.5), Y(100)+24, '3 hours', 21, 700, HOT) + T(X(4)+12, Y(230), '300 mL', 21, 700, HOT, a='start') + _c(620, 60, 170, 92, '300 ÷ 3 =|100 mL|each hour', SUN, 20)
save('ma10-slope', 10, 'Slope: how much up for one step to the right', 'A straight line. After 1 hour 100 mL are gone, and after 4 hours 400 mL. The change is 300 mL in 3 hours, so the slope is 100 mL each hour.', b, 400)
M = [3.3, 4.5, 5.6, 6.4, 7.0, 7.5, 7.9, 8.3, 8.6, 8.9, 9.2, 9.4, 9.6]; W = [2.5, 3.4, 4.3, 5.0, 5.6, 6.0, 6.4, 6.7, 6.9, 7.1, 7.4, 7.6, 7.7]
b = _axes(80, 350, 640, 50, 'age in months', 'kg'); X = lambda m: 80+m*46; Y = lambda k: 350-(k-2)*36
for v in range(2, 11): b += L(80, Y(v), 640, Y(v), w=1.5, c=GRID) + T(68, Y(v), str(v), 18, 700, a='end')
for m in range(0, 13, 2): b += T(X(m), 374, str(m), 19, 700)
b += _poly([(X(i), Y(k)) for i, k in enumerate(M)], '#14713d', 5) + _poly([(X(i), Y(k)) for i, k in enumerate(W)], '#8a96a3', 4, '10 7') + _poly([(X(3), Y(6.4)), (X(5), Y(7.0)), (X(7), Y(7.1))], HOT, 6) + ''.join(O(X(m), Y(k), 8, '#fff', HOT, 4) for m, k in [(3, 6.4), (5, 7.0), (7, 7.1)])
b += T(650, Y(9.6), 'median', 20, 700, '#14713d', a='start') + T(650, Y(7.7), 'lower line,|−2 SD', 19, 700, '#5b6875', a='start') + L(524, 286, 412, 180, w=3, arr=True, c=HOT) + T(526, 316, 'Emil: the line|becomes flat', 20, 700, HOT)
save('ma10-growth', 10, 'Weight of boys in the first year', 'A growth chart for boys from 0 to 12 months with values of the WHO Child Growth Standards. The median rises from 3.3 to 9.6 kg. The lower line rises from 2.5 to 7.7 kg. Emil has 6.4 kg at 3 months, 7.0 at 5 months and 7.1 at 7 months: his line becomes flat.', b, 420)
b = _axes(90, 330, 770, 54, 'hours', 'mg in 1 L'); X = lambda h: 90+h*32; Y = lambda v: 330-v*3.1
for v in range(20, 81, 20): b += L(90, Y(v), 770, Y(v), w=1.5, c=GRID) + T(78, Y(v), str(v), 19, 700, a='end')
b += _poly([(X(h/4), Y(80*.5**(h/16))) for h in range(0, 84)], '#7a4bd0', 6)
for h, v in [(0, 80), (4, 40), (8, 20), (12, 10), (16, 5), (20, 2.5)]: b += O(X(h), Y(v), 8, '#fff', INK, 3) + T(X(h), 354, str(h), 19, 700) + T(X(h)+22, Y(v)-20, f'{v:g}', 21, 700)
b += T(520, 110, 'Every 4 hours the level|falls to one half', 22, 700)
save('ma10-half', 10, 'The half-life', 'A falling curve. The level is 80 mg in 1 litre at the start, 40 after 4 hours, 20 after 8, 10 after 12, 5 after 16 and 2.5 after 20 hours. Every 4 hours it falls to one half.', b, 398)
b = ''
for x, h, a0, k in [(80, 'Axis from 0', 0, 3.8), (480, 'Axis from 49', 49, 60)]:
    b += T(x+130, 24, h, 22, 700) + L(x, 270, x+270, 270, w=3) + L(x, 270, x, 56, w=3)
    for i, v in enumerate([50, 52]): z = (v-a0)*k; b += B(x+40+i*115, 270-z, 80, z, [SKY, '#ffb23e'][i], 3, INK, 2) + T(x+80+i*115, 270-z-16 if z < 190 else 270-z-16, str(v), 22, 700) + T(x+80+i*115, 292, ['May', 'June'][i], 19)
    for v in ([0, 25, 50] if a0 == 0 else [49, 50, 51, 52]): b += T(x-10, 270-(v-a0)*k, str(v), 18, 700, a='end')
b += T(400, 326, 'the same two numbers: visits a day', 21, 700)
save('ma10-cut', 10, 'The same numbers, two pictures', 'Two bar charts of the same numbers: 50 visits a day in May and 52 in June. On the left the axis begins at 0, and the bars look nearly equal. On the right it begins at 49, and the second bar looks three times as high.', b, 346)
