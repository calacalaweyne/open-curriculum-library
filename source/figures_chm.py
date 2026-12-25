"""Original diagrams for CHM101. Loaded by figures.py."""
import math as _m
GRN, RED, BRN = '#2f8f6d', '#b3300d', '#8f4a0b'
def atom(x, y, r, s, f, c=INK, z=17): return O(x, y, r, f, INK, 1.5) + T(x, y+z*.35, s, z, 700, c)
def tube(x, y, w, h, lv, f): return B(x, y, w, h, '#fff', 14, INK, 3) + f'<path d="M{x+2} {y+h-lv}h{w-4}v{lv-14}q0 12 -12 12h-{w-28}q-12 0 -12 -12z" fill="{f}"/>'

# 1 staircase
b = T(400, 32, 'Each step is 1,000', 23, 700)
for i, (u, s, e, f, c) in enumerate([('kg', 'kilogram', '1 litre of water', NAVY, '#fff'), ('g', 'gram', 'A small paper clip', SKY2, INK), ('mg', 'milligram', 'A grain of sand', MINT, INK), ('µg', 'microgram', 'Too small to see', SUN, INK)]):
    x, y = 60+i*175, 110+i*62; b += B(x, y, 170, 400-y, f, 8) + T(x+85, y+38, u, 30, 700, c) + T(x+85, y+62, s, 15, 600, c)
    b += T(x+85, 388, e, 13.5, 400, c) if i < 3 else T(x+85, 388, e, 13.5, 400, c)
for i in range(3): x, y = 235+i*175, 98+i*62; b += Q(f'M{x-25} {y-2}q50 -22 60 48', 'none', HOT, 4) + P(f'M{x+26} {y+42}l18 0l-9 16z', HOT) + T(x+52, y+14, '× 1,000', 16, 700, a='start')
b += L(700, 432, 100, 432, w=4, c=NAVY, arr=True) + T(400, 458, 'Going back to a larger unit: divide by 1,000 at each step', 16, 600)
save('chem01-units', 1, 'The staircase of mass units', 'Four steps from kilogram down to gram, milligram and microgram. Multiply by 1,000 for each step down and divide by 1,000 for each step up.', b, 474)

# 1 meniscus
b = T(400, 30, 'Read at eye level, at the bottom of the curve', 22, 700)
b += B(330, 60, 150, 350, '#fff', 8, INK, 3) + P('M332 214Q405 262 478 214V402q0 6 -6 6H338q-6 0 -6 -6z', SKY2) + Q('M332 214Q405 262 478 214', 'none', SKY, 4)
for k in range(15):
    y = 390-k*22; b += L(330, y, 330+(46 if k % 5 == 0 else 26), y, w=2.5)
for k in range(3): b += T(388, 395-k*110, str(10+k*5), 16, 700, a='start')
def eye(x, y, f): return P(f'M{x-30} {y}Q{x} {y-24} {x+30} {y}Q{x} {y+24} {x-30} {y}Z', '#fff') + Q(f'M{x-30} {y}Q{x} {y-24} {x+30} {y}Q{x} {y+24} {x-30} {y}Z', 'none', INK, 2.5) + O(x, y, 11, f) + O(x, y, 4, INK)
b += L(650, 238, 408, 238, w=4, c=GRN, arr=True) + eye(690, 238, GRN) + T(690, 285, 'Correct: 17 mL', 17, 700, GRN)
b += L(652, 118, 484, 196, w=3, c=RED, dash='8 6') + eye(690, 100, RED) + T(690, 62, 'From above: too high', 15, 600, RED)
b += L(652, 368, 484, 284, w=3, c=RED, dash='8 6') + eye(690, 386, RED) + T(690, 430, 'From below: too low', 15, 600, RED)
b += T(165, 225, 'Bottom of|the curve', 17, 600) + L(225, 238, 400, 238, w=2.5, dash='5 5') + T(165, 330, 'Cylinder stands|on the table', 15, 400)
save('chem01-meniscus', 1, 'Reading a measuring cylinder', 'A cylinder with a curved water surface. The eye at the level of the curve reads 17 mL. Eyes above or below read a wrong value.', b, 444)

# 2 atom
b = T(265, 32, 'A sodium atom', 23, 700)
for r in (78, 128, 176): b += O(265, 235, r, 'none', SKY, 2.5)
b += O(265, 235, 43, '#fff1e6', INK, 2)
for k in range(23):
    a, r = k*2.4, 7.2*_m.sqrt(k); b += O(265+r*_m.cos(a), 235+r*_m.sin(a), 7.5, HOT if k % 2 else '#c9d3e0', INK, 1)
for n, r, o in [(2, 78, .4), (8, 128, .2), (1, 176, -.5)]:
    for k in range(n): a = o+k*2*_m.pi/n; b += O(265+r*_m.cos(a), 235+r*_m.sin(a), 11, NAVY) + T(265+r*_m.cos(a), 239+r*_m.sin(a), '−', 15, 700, '#fff')
b += B(480, 70, 300, 130, SOFT, 14) + O(510, 102, 10, HOT, INK, 1) + T(532, 108, '11 protons, positive', 17, 600, a='start') + O(510, 136, 10, '#c9d3e0', INK, 1) + T(532, 142, '12 neutrons, no charge', 17, 600, a='start') + O(510, 170, 10, NAVY) + T(532, 176, '11 electrons, negative', 17, 600, a='start')
b += T(480, 240, 'Shells: 2, 8 and 1', 18, 700, a='start') + T(480, 292, 'The one outer electron|is easily lost. Then the atom|becomes the ion Na⁺.', 16, 400, a='start')
b += T(480, 376, 'Not to scale: the real nucleus|is about 10,000 times smaller|than the atom.', 14.5, 400, a='start')
save('chem02-atom', 2, 'Inside an atom', 'A sodium atom with a nucleus of 11 protons and 12 neutrons, and 11 electrons in three shells of 2, 8 and 1.', b, 430)

# 2 body
b = T(400, 32, 'Elements by mass of the body', 23, 700); x = 40
for n, p, f, c in [('Oxygen', 65, SKY, '#fff'), ('Carbon', 18, NAVY, '#fff'), ('Hydrogen', 10, SUN, INK), ('N', 3, HOT, INK), ('', 4, MINT, INK)]:
    w = p*7.2; b += B(x, 56, w-2, 84, f, 4) + (T(x+w/2, 94, n, 17 if p > 12 else 13, 700, c) if n else '') + T(x+w/2, 118, f'{p}%', 16 if p > 12 else 12.5, 600, c); x += w
b += T(702, 164, 'N: nitrogen 3%|All others 4%', 14, 400) + T(330, 178, 'Four elements make 96%', 17, 600)
b += B(90, 215, 620, 215, '#dcecff', 18) + E(400, 325, 160, 84, '#fff1e6', SKIN, 5) + T(400, 268, 'Inside the cell', 16, 700) + T(125, 246, 'Fluid outside the cell', 16, 700, a='start')
for x, y in [(330, 310), (385, 300), (440, 315), (350, 350), (410, 345), (465, 350)]: b += atom(x, y, 19, 'K⁺', VIO, '#fff', 14)
b += atom(385, 384, 14, 'Na⁺', SUN, INK, 11)
for x, y in [(140, 290), (195, 330), (145, 375), (215, 395), (600, 280), (660, 330), (605, 390)]: b += atom(x, y, 19, 'Na⁺', SUN, INK, 13)
for x, y in [(200, 280), (125, 332), (660, 275), (595, 335), (665, 390)]: b += atom(x, y, 17, 'Cl⁻', MINT, INK, 13)
b += atom(560, 405, 14, 'K⁺', VIO, '#fff', 11)
save('chem02-body', 2, 'Elements and ions of the body', 'A bar shows oxygen 65%, carbon 18%, hydrogen 10%, nitrogen 3% and others 4%. Below, a cell with much potassium inside, and much sodium and chloride outside.', b, 446)

# 3 bonds
b = ''
for i, (h, s) in enumerate([('Ionic', 'One atom gives, the other takes'), ('Covalent', 'Two atoms share'), ('Hydrogen bond', 'Molecules attract weakly')]): b += B(12+i*262, 12, 252, 366, SOFT, 14) + T(138+i*262, 46, h, 21, 700) + T(138+i*262, 354, s, 14, 600)
b += atom(85, 130, 40, 'Na', SUN) + atom(190, 130, 46, 'Cl', MINT) + O(132, 92, 8, NAVY) + Q('M112 84Q136 62 158 88', 'none', HOT, 4) + P('M150 86l16 -2l-5 15z', HOT)
b += L(138, 188, 138, 216, w=3, arr=True) + atom(96, 268, 34, 'Na⁺', SUN) + atom(180, 268, 50, 'Cl⁻', MINT) + T(138, 336, '', 12)
b += O(362, 190, 62, SKY2, INK, 1.5) + O(440, 190, 62, SKY2, INK, 1.5) + P('M401 142Q425 190 401 238Q377 190 401 142Z', SUN) + O(401, 178, 8, NAVY) + O(401, 203, 8, NAVY) + T(340, 197, 'H', 24, 700) + T(462, 197, 'H', 24, 700) + T(401, 288, 'One shared pair|of electrons: H–H', 15, 400)
def wat(x, y, a, k=1):
    a = _m.radians(a); s = ''
    for d in (-.91, .91): s += O(x+36*k*_m.cos(a+d), y+36*k*_m.sin(a+d), 17*k, '#fff', INK, 1.5) + T(x+36*k*_m.cos(a+d), y+36*k*_m.sin(a+d)+5*k, 'H', 14*k, 700)
    return s + O(x, y, 28*k, HOT, INK, 1.5) + T(x, y+7*k, 'O', 20*k, 700)
b += wat(662, 128, 90) + wat(640, 268, 90) + L(638, 178, 640, 236, w=4, c=VIO, dash='4 7') + T(720, 214, 'attraction', 14.5, 600, VIO)
save('chem03-bonds', 3, 'Three kinds of attraction', 'Ionic bond: sodium gives an electron to chlorine and the two ions attract. Covalent bond: two hydrogen atoms share a pair of electrons. Hydrogen bond: a weak attraction between two water molecules.', b, 390)

# 3 water
b = T(190, 32, 'One water molecule', 20, 700) + T(570, 32, 'Water around the ions of salt', 20, 700)
b += O(130, 262, 46, '#fff', INK, 2) + O(250, 262, 46, '#fff', INK, 2) + O(190, 180, 74, HOT, INK, 2) + T(190, 190, 'O', 34, 700) + T(127, 274, 'H', 25, 700) + T(253, 274, 'H', 25, 700)
b += T(190, 88, 'slightly negative (δ−)', 16, 600, RED) + T(190, 336, 'slightly positive (δ+)', 16, 600, NAVY) + L(377, 50, 377, 370, w=1.5, c='#9fb3c8')
for cx, f, s, flip in [(478, SUN, 'Na⁺', 0), (672, MINT, 'Cl⁻', 180)]:
    b += atom(cx, 205, 28, s, f, INK, 16)
    for k in range(5): a = 72*k-90; r = 68 if flip == 0 else 80; b += wat(cx+r*_m.cos(_m.radians(a)), 205+r*_m.sin(_m.radians(a)), a+flip, .52)
b += T(478, 330, 'Oxygen side turns|to the positive ion', 14.5, 600) + T(672, 330, 'Hydrogen side turns|to the negative ion', 14.5, 600)
save('chem03-water', 3, 'Water is polar', 'A bent water molecule with a slightly negative oxygen and two slightly positive hydrogens. Around a sodium ion the oxygen sides face inward. Around a chloride ion the hydrogen sides face inward.', b, 384)

# 4 balance
b = T(400, 32, 'CH₄ + 2 O₂ → CO₂ + 2 H₂O', 25, 700)
def met(x, y): return ''.join(O(x+dx, y+dy, 15, '#fff', INK, 1.5) for dx, dy in [(-30, -22), (30, -22), (-30, 22), (30, 22)]) + O(x, y, 25, NAVY) + T(x, y+6, 'C', 17, 700, '#fff') + ''.join(T(x+dx, y+dy+5, 'H', 12, 700) for dx, dy in [(-31, -23), (31, -23), (-31, 23), (31, 23)])
def oxy(x, y): return O(x-20, y, 24, HOT, INK, 1.5) + O(x+20, y, 24, HOT, INK, 1.5) + T(x-22, y+6, 'O', 16, 700) + T(x+22, y+6, 'O', 16, 700)
def cdi(x, y): return O(x-42, y, 24, HOT, INK, 1.5) + O(x+42, y, 24, HOT, INK, 1.5) + O(x, y, 25, NAVY) + T(x, y+6, 'C', 17, 700, '#fff') + T(x-46, y+6, 'O', 16, 700) + T(x+46, y+6, 'O', 16, 700)
b += met(100, 145) + T(172, 152, '+', 26, 700) + oxy(250, 105) + oxy(250, 185) + L(330, 145, 415, 145, w=5, c=HOT, arr=True) + cdi(520, 145) + T(620, 152, '+', 26, 700) + wat(705, 90, 90, .9) + wat(705, 180, 90, .9)
b += B(60, 250, 290, 118, SOFT, 12) + B(450, 250, 290, 118, SOFT, 12) + T(205, 280, 'Before', 18, 700) + T(595, 280, 'After', 18, 700)
for x, ls in [(205, 'Carbon 1, hydrogen 4|Oxygen 4'), (595, 'Carbon 1, hydrogen 4|Oxygen 2 + 2 = 4')]: b += T(x, 330, ls, 17, 400, lh=1.5)
b += T(400, 318, '=', 40, 700, GRN)
save('chem04-balance', 4, 'A balanced equation', 'Methane and two oxygen molecules become carbon dioxide and two water molecules. Both sides have 1 carbon, 4 hydrogen and 4 oxygen atoms.', b, 384)

# 5 dilution
b = T(400, 32, 'C₁ × V₁ = C₂ × V₂', 26, 700)
import random as _r; _q = _r.Random(5)
def dots(x, y, w, h, n):
    g = [(x+12+(w-24)*(i+.5)/5, y+10+(h-20)*(j+.5)/(n/5)) for j in range(n//5) for i in range(5)]; return ''.join(O(px+_q.uniform(-4, 4), py+_q.uniform(-4, 4), 5.5, HOT, INK, 1) for px, py in g[:n])
b += B(70, 200, 120, 130, SKY2, 8, INK, 3) + dots(70, 200, 120, 130, 20) + T(130, 360, 'Stock: small volume,|strong', 16, 600)
b += T(285, 268, '+', 34, 700) + B(330, 90, 120, 240, '#e6f2ff', 8, INK, 3) + T(390, 215, 'Water|only', 17, 600) + T(390, 360, 'Nothing dissolved|is added', 16, 600)
b += L(475, 258, 545, 258, w=5, c=HOT, arr=True) + B(575, 70, 160, 260, '#d3e8fd', 8, INK, 3) + dots(575, 70, 160, 260, 20) + T(655, 360, 'Final: large volume,|weak', 16, 600)
b += B(130, 398, 540, 40, SOFT, 10) + T(400, 424, '20 particles before and 20 particles after', 18, 700)
save('chem05-dilution', 5, 'What happens in a dilution', 'A small volume of strong stock with 20 particles is mixed with water. The final large volume still has 20 particles, but they are farther apart.', b, 452)

# 5 serial
b = T(400, 32, 'Each step: 1 mL into 9 mL of water', 22, 700)
for i, (n, d, s, o) in enumerate([('Stock', '', '10%', 1), ('Tube 1', '1 in 10', '1%', .55), ('Tube 2', '1 in 100', '0.1%', .3), ('Tube 3', '1 in 1,000', '0.01%', .14), ('Tube 4', '1 in 10,000', '0.001%', .05)]):
    x = 42+i*155; b += tube(x+24, 118, 72, 190, 140, '#fff') + f'<path d="M{x+26} 168h68v126q0 12 -12 12h-44q-12 0 -12 -12z" fill="{RED}" fill-opacity="{o}"/>'
    b += T(x+60, 340, n, 17, 700) + T(x+60, 364, s, 18, 700, RED) + T(x+60, 388, d, 15, 400)
    if i < 4: b += Q(f'M{x+64} 112Q{x+138} 48 {x+208} 104', 'none', HOT, 4) + P(f'M{x+198} 104l18 -4l-4 18z', HOT) + T(x+137, 98, '1 mL', 15, 700)
b += T(400, 422, 'Mix well, and use a clean pipette for every step', 16, 600)
save('chem05-serial', 5, 'A serial dilution', 'Stock of 10% and four tubes. One millilitre moves from tube to tube into 9 mL of water, so the strength falls to 1%, 0.1%, 0.01% and 0.001%.', b, 438)

# 6 bars
b = T(400, 30, 'Osmolarity of fluids (mOsm/L)', 22, 700); X = lambda v: 250+v*.44
b += B(X(275), 50, X(295)-X(275)+4, 336, '#ffd9cb', 2) + T(X(285)+2, 408, 'Blood plasma: 275 to 295', 15, 700, RED)
for i, (n, v, f) in enumerate([('Sterile water', 0, SKY), ('Sodium chloride 0.45%', 154, SKY), ('Oral rehydration solution', 245, GRN), ("Ringer's lactate", 273, GRN), ('Glucose 5% (in the bag)', 278, GRN), ('Sodium chloride 0.9%', 308, GRN), ('Sodium chloride 3%', 1026, VIO)]):
    y = 60+i*46; b += T(240, y+22, n, 15.5, 600, a='end') + B(250, y+4, max(v*.44, 3), 28, f, 4) + T(X(v)+8 if v < 1000 else X(v)-10, y+24, f'{v:,}', 15.5, 700, INK if v < 1000 else '#fff', a='start' if v < 1000 else 'end')
b += T(100, 436, 'Weaker than blood', 14.5, 600, SKY) + T(330, 436, 'Close to blood', 14.5, 600, GRN) + T(560, 436, 'Much stronger than blood', 14.5, 600, VIO)
save('chem06-bars', 6, 'Fluids compared with blood', 'Bars of osmolarity: sterile water 0, sodium chloride 0.45% 154, oral rehydration solution 245, Ringer lactate 273, glucose 5% 278, sodium chloride 0.9% 308 and sodium chloride 3% 1,026. Blood plasma is 275 to 295.', b, 450)

# 6 ors
b = T(400, 30, 'One litre of oral rehydration solution', 22, 700); y = 372
for n, v, f, c, w in [('Citrate', 10, SKIN, INK, 'Citrate 10: corrects the acid in the blood'), ('Potassium', 20, VIO, '#fff', 'Replaces lost potassium'), ('Chloride', 65, MINT, INK, 'Goes with sodium and potassium'), ('Glucose', 75, HOT, INK, 'Opens the door for sodium'), ('Sodium', 75, SUN, INK, 'Replaces lost salt; water follows')]:
    h = v*1.28; y -= h; m = y+h/2; b += B(150, y, 160, h-2, f, 3) + (T(230, m+4, f'{n} {v}', 16, 700, c) if v > 15 else ''); b += L(316, m, 350, m, w=2) + T(360, m+5, w, 16, 600, a='start')
b += Q('M136 58V372M136 58h12M136 372h12', 'none', INK, 2.5) + T(75, 205, '245|mOsm/L', 20, 700) + T(400, 412, '75 + 75 + 65 + 20 + 10 = 245', 19, 700)
save('chem06-ors', 6, 'What is in oral rehydration solution', 'A stacked column with sodium 75, glucose 75, chloride 65, potassium 20 and citrate 10. Together they give 245 mOsm/L. Each part has its reason.', b, 430)

# 7 ph
cols = ['#b3300d', '#d0451b', '#e8622f', '#f58a4b', '#fbb25d', '#fdd77a', '#e7e58b', '#a9d79b', '#7cc6b0', '#5fb0c9', '#4d92cf', '#4a72c4', '#4d56b3', '#4a3f9a', '#3a2c7d']
b = T(110, 34, 'More H⁺', 18, 700, RED) + T(400, 34, 'Neutral', 18, 700) + T(690, 34, 'Less H⁺', 18, 700, '#3a2c7d') + ''.join(B(25+k*50, 50, 49, 60, c, 3) + T(49.5+k*50, 88, str(k), 19, 700, '#fff' if k < 3 or k > 9 else INK) for k, c in enumerate(cols))
P_ = lambda v: 49.5+v*50
for v, s, y in [(1.8, 'Stomach|juice', 185), (2.9, 'Vinegar', 250), (5.2, 'Skin', 185), (6.2, 'Urine', 250), (9.4, 'Soap', 185), (12, 'Household|bleach', 185)]: b += L(P_(v), 116, P_(v), y-22, w=2) + T(P_(v), y, s, 15.5, 600)
b += L(P_(7.4), 116, P_(7.4), 262, w=4, c=RED) + B(P_(7.4)-105, 264, 210, 58, '#ffd9cb', 10, RED) + T(P_(7.4), 297, 'Arterial blood|7.35 to 7.45', 16, 700)
b += T(400, 356, 'One step to the left means 10 times more H⁺', 18, 700)
for k in range(3): b += Q(f'M{P_(7-k)} 372q-25 26 -48 2', 'none', HOT, 3) + T(P_(7-k)-25, 407, '× 10', 14, 700)
save('chem07-ph', 7, 'The pH scale', 'A scale from 0 to 14. Stomach juice about 2, vinegar about 3, skin about 5, urine about 6, arterial blood 7.35 to 7.45, soap about 9 and household bleach about 12. Each step to the left is 10 times more hydrogen ions.', b, 416)

# 7 buffer
b = T(400, 32, 'Two organs hold the balance', 23, 700)
b += B(20, 60, 190, 130, '#dcecff', 16) + E(85, 122, 27, 42, HOT, RED, 2) + E(143, 122, 27, 42, HOT, RED, 2) + L(114, 74, 114, 104, w=6, c=RED) + T(114, 182, 'Lungs: minutes', 15.5, 700)
b += B(590, 60, 190, 130, '#fff1e6', 16) + P('M655 88q-32 4 -30 36t32 36q14 -4 6 -20t0 -30t-8 -22z', RED) + P('M715 88q32 4 30 36t-32 36q-14 -4 -6 -20t0 -30t8 -22z', RED) + T(685, 182, 'Kidneys: hours to days', 15.5, 700)
for x, s, f, c in [(115, 'CO₂', SKY2, INK), (315, 'H₂CO₃', SOFT, INK), (520, 'H⁺', HOT, INK), (685, 'HCO₃⁻', MINT, INK)]: b += B(x-62, 246, 124, 62, f, 14, INK, 1.5) + T(x, 285, s, 23, 700, c)
b += T(217, 286, '⇌', 34, 700) + T(418, 286, '⇌', 34, 700) + T(602, 286, '+', 28, 700) + T(217, 256, '+ H₂O', 15, 600)
b += L(115, 240, 115, 200, w=5, c=SKY, arr=True) + L(685, 200, 685, 240, w=5, c=GRN, arr=True) + L(560, 240, 640, 200, w=4, c=RED, arr=True)
b += T(235, 220, 'breathed out', 15, 600) + T(740, 226, 'kept', 15, 600) + T(575, 205, 'removed', 15, 600)
b += B(120, 338, 560, 76, SOFT, 12) + T(400, 381, 'Too much acid: the reaction runs to the left,|and the lungs breathe out more CO₂', 17, 600)
save('chem07-buffer', 7, 'The bicarbonate buffer', 'Carbon dioxide and water form carbonic acid, which gives hydrogen ions and bicarbonate. The reaction goes both ways. The lungs remove carbon dioxide in minutes. The kidneys remove hydrogen ions and keep bicarbonate over hours to days.', b, 428)

# 8 boyle
b = ''
for i, (h, d) in enumerate([('Breathing in', 1), ('Breathing out', 0)]):
    x = 200+i*400; w, bot = (112, 330) if d else (88, 285)
    b += T(x, 32, h, 22, 700) + Q(f'M{x-30} 104Q{x-w-18} 130 {x-w-8} {bot}M{x+30} 104Q{x+w+18} 130 {x+w+8} {bot}', 'none', SKIN, 13)
    b += P(f'M{x-12} 140Q{x-w+4} 150 {x-w+12} {bot-16}Q{x-w/2} {bot-(4 if d else 34)} {x-12} {bot-(4 if d else 44)}Z', '#ffb08f') + P(f'M{x+12} 140Q{x+w-4} 150 {x+w-12} {bot-16}Q{x+w/2} {bot-(4 if d else 34)} {x+12} {bot-(4 if d else 44)}Z', '#ffb08f') + L(x, 66, x, 142, w=11, c=SKY)
    b += Q(f'M{x-w-8} {bot+4}' + (f'Q{x} {bot+12} {x+w+8} {bot+4}' if d else f'Q{x} {bot-80} {x+w+8} {bot+4}'), 'none', RED, 8)
    b += (L(x+34, 58, x+34, 108, w=6, c=NAVY, arr=True) if d else L(x+34, 108, x+34, 58, w=6, c=NAVY, arr=True)) + T(x+50, 90, 'air in' if d else 'air out', 16, 700, a='start')
    b += (L(x, bot+20, x, bot+52, w=6, c=HOT, arr=True) if d else L(x, bot+42, x, bot-14, w=6, c=HOT, arr=True))
b += L(400, 40, 400, 370, w=1.5, c='#9fb3c8')
b += T(200, 410, 'Diaphragm down: more volume,|less pressure', 17, 600) + T(600, 410, 'Diaphragm up: less volume,|more pressure', 17, 600)
save('chem08-boyle', 8, "Boyle's law in the chest", 'Breathing in: the diaphragm moves down, the chest becomes larger, the pressure falls and air flows in. Breathing out: the diaphragm moves up, the chest becomes smaller, the pressure rises and air flows out.', b, 446)

# 8 partial
b = T(400, 30, 'Oxygen pressure falls at each step (mmHg)', 22, 700)
for i, (n, v, f, c) in enumerate([('Dry air|at sea level', 160, SKY, '#fff'), ('Moist air|in the airways', 150, SKY, '#fff'), ('Air sacs', 100, HOT, INK), ('Arteries', 95, RED, '#fff'), ('Tissue|and veins', 40, VIO, '#fff')]):
    x = 50+i*145; h = v*1.75; b += B(x, 340-h, 112, h, f, 8) + T(x+56, 340-h+32, ('about ' if i > 1 else '')+str(v), 19 if i < 2 else 17, 700, c) + T(x+56, 364, n, 15, 600)
    if i < 4: b += L(x+118, 332, x+140, 332, w=4, arr=True)
b += T(400, 418, 'Gases always move from high to low partial pressure', 17, 600)
save('chem08-partial', 8, 'The path of oxygen', 'Five bars of oxygen pressure: dry air 160, moist air 150, air sacs about 100, arteries about 95, tissue and veins about 40 mmHg.', b, 432)

# 9 groups
b = ''
for i, (n, s, e) in enumerate([('Alcohol', '–OH', 'Hand rub'), ('Aldehyde', '–CHO', 'Glucose'), ('Ketone', '–CO–', 'Acetone'), ('Carboxylic acid', '–COOH', 'Vinegar'), ('Ester', '–COO–', 'Fats, aspirin'), ('Amine', '–NH₂', 'Adrenaline'), ('Amide', '–CONH–', 'Proteins')]):
    x, y = (15+i*196, 14) if i < 4 else (113+(i-4)*196, 226); f, c = [(SKY2, INK), (SUN, INK), ('#ffb08f', INK), (MINT, INK), ('#dcd2ff', INK), ('#cfe4fb', INK), ('#ffd9cb', INK)][i]
    b += B(x, y, 184, 200, SOFT, 14) + T(x+92, y+32, n, 18, 700)
    mid = n in ('Ketone', 'Ester', 'Amide'); b += L(x+14, y+98, x+30, y+86, x+46, y+98, w=5) + (L(x+138, y+98, x+154, y+86, x+170, y+98, w=5) if mid else '') + B(x+(46 if mid else 50), y+70, 92 if mid else 118, 52, f, 26, INK, 1.5) + T(x+(92 if mid else 109), y+103, s, 20 if mid else 22, 700, c) + T(x+92, y+165, e, 17, 600)
save('chem09-groups', 9, 'Seven functional groups', 'Cards for alcohol –OH, aldehyde –CHO, ketone –CO–, carboxylic acid –COOH, ester –COO–, amine –NH2 and amide –CONH–, each with an example.', b, 440)

# 10 half-life
b = T(400, 30, 'Half is gone after every half-life', 22, 700) + L(90, 60, 90, 350, 760, 350, w=3)
pts = [(90+k*130/10, 350-270*2**(-k/10)) for k in range(0, 48)]
b += L(*[v for p in pts for v in p], c=HOT, w=5)
for k, v in enumerate(['100', '50', '25', '12.5', '6.25']):
    x, h = 90+k*130, 270*2**-k; b += B(x-17, 350-h, 34, h, SKY2 if k else SKY, 4) + O(x, 350-h, 7, RED) + T(x+(26 if k else 28), 350-h-(9 if k else -6), v+'%', 18, 700, a='start') + T(x, 374, str(k), 17, 700)
b += T(420, 402, 'Number of half-lives', 17, 600) + T(80, 50, 'Activity', 15, 600)
b += B(480, 70, 290, 112, SOFT, 12) + T(500, 98, 'One half-life', 16, 700, a='start') + T(500, 142, 'Fluorine-18: 110 minutes|Technetium-99m: 6 hours|Iodine-131: 8 days', 15.5, 400, a='start')
save('chem10-halflife', 10, 'Half-life', 'A falling curve: 100% at the start, then 50%, 25%, 12.5% and 6.25% after one, two, three and four half-lives.', b, 418)

# 10 storage
b = T(400, 30, 'A safe chemical store', 22, 700)
def bot(x, y, s, f, c=INK, h=70): return B(x, y-h, 62, h, f, 8, INK, 1.5) + B(x+20, y-h-13, 22, 14, INK, 3) + B(x+4, y-h+18, 54, 30, '#fff', 3) + T(x+31, y-h+38, s, 11.5, 700)
for x, n in [(20, 'Locked cabinet 1'), (285, 'Locked cabinet 2'), (550, 'Fireproof cabinet')]:
    b += B(x, 56, 230, 330, '#f4f8fd', 8, INK, 3) + T(x+115, 82, n, 16, 700) + ''.join(B(x+4, y, 222, 8, BRN, 0) for y in (190, 290, 372))
b += bot(45, 190, 'Soap', SKY2) + bot(125, 190, 'Soda', SKY2) + bot(60, 372, 'Bleach', SUN, h=66) + bot(150, 372, 'Bleach', SUN, h=66)
b += bot(310, 190, 'Salts', MINT) + bot(395, 190, 'Salts', MINT) + bot(355, 372, 'Acid', HOT, h=66)
b += bot(575, 190, 'Alcohol', '#dcd2ff') + bot(665, 190, 'Alcohol', '#dcd2ff') + bot(615, 372, 'Acetone', '#dcd2ff', h=66)
b += L(253, 330, 282, 330, w=5, c=RED) + L(260, 316, 275, 344, w=5, c=RED) + L(275, 316, 260, 344, w=5, c=RED)
b += T(135, 250, 'Cleaners without acid', 15.5, 600) + T(400, 250, 'Acids low down', 15.5, 600) + T(665, 250, 'Far from heat', 15.5, 600)
b += T(400, 416, 'Never together: chlorine with acid or ammonia', 17, 700, RED) + T(400, 442, 'Food, drinking water and medicines are kept in another room', 16, 600)
save('chem10-storage', 10, 'Which chemicals must stand apart', 'Three cabinets: chlorine bleach with soap in the first, acid low down in the second, alcohol and acetone in a fireproof third. Chlorine never stands with acid or ammonia. Food and medicines are in another room.', b, 456)
