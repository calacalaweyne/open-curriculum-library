"""Original diagrams for BIO101. Loaded by figures.py."""
import math as _m
# 1 levels
b = T(400, 30, 'Each level is built from the one below', 23, 700)
for i, (h, s, f, c) in enumerate([('Atom', 'Oxygen', SOFT, INK), ('Molecule', 'Haemoglobin', '#cfe4fb', INK), ('Cell', 'Red blood cell', SKY2, INK), ('Tissue', 'Blood', MINT, INK), ('Organ', 'Heart', SUN, INK), ('Organ system', 'Circulation', '#ffb08f', INK), ('Person', 'A child', HOT, '#2b0b00'), ('Community', 'Family and village', NAVY, '#fff')]):
    x, t = 22+i*95, 322-i*33; b += B(x, t, 91, 400-t, f, 6) + T(x+45.5, t+20, h.replace(' ', '|') if ' ' in h else h, 14, 700, c) + T(x+45.5, (t+42+8*s.count(' ')) if ' ' not in h else t+58, s.replace(' ', '|'), 12.5, 400, c)
b += L(60, 270, 250, 170, w=3, arr=True) + T(110, 185, 'Larger and|more complex', 15, 600)
save('bio01-levels', 1, 'Levels of organisation', 'A staircase of eight levels: atom, molecule, cell, tissue, organ, organ system, person and community, with an example for each.', b, 420)

# 2 molecules
b = ''
for i, (h, u, w_) in enumerate([('Carbohydrates', 'Unit: simple sugar', 'Fast energy'), ('Lipids', 'Units: glycerol, fatty acids', 'Energy, membranes'), ('Proteins', 'Unit: amino acid', 'Work, structure, defence'), ('Nucleic acids', 'Unit: nucleotide', 'Information')]):
    x, y = 15+(i % 2)*393, 12+(i//2)*222; b += B(x, y, 377, 210, SOFT, 14) + T(x+20, y+28, h, 21, 700, a='start') + T(x+20, y+186, u, 14.5, 600, a='start') + T(x+357, y+186, w_, 14.5, 400, a='end')
def hexa(x, y, r, f): return P('M' + 'L'.join(f'{x+r*_m.cos(_m.pi/3*k):.1f} {y+r*_m.sin(_m.pi/3*k):.1f}' for k in range(6)) + 'Z', f)
b += L(60, 105, 350, 105, w=4) + ''.join(hexa(75+k*52, 105, 23, SUN) for k in range(6))
b += B(445, 70, 24, 80, HOT, 6)
for k in range(3): b += Q(f'M470 {82+k*27}' + ''.join(f'l12 {-7 if j % 2 == 0 else 7}' for j in range(22)), 'none', '#c79a16', 4)
cols = [SKY, HOT, MINT, SUN, VIO, NAVY]; pts = [(50, 340), (82, 316), (116, 330), (146, 306), (180, 322), (208, 350), (242, 344), (268, 316), (302, 322), (328, 350)]
b += L(*[v for p in pts for v in p], w=4) + ''.join(O(px, py, 14, cols[k % 6]) for k, (px, py) in enumerate(pts))
for k in range(9):
    x = 450+k*36; b += L(x, 304, x, 366, w=5, c=[SKY, HOT, '#2f8f6d', SUN][k % 4])
b += L(438, 302, 752, 302, w=6, c=NAVY) + L(438, 368, 752, 368, w=6, c=NAVY)
save('bio02-molecules', 2, 'Four families of large molecules', 'Four panels: a chain of sugars, a fat with glycerol and three fatty acids, a folded chain of amino acids, and a ladder of nucleic acid.', b, 446)

# 3 cell
b = E(400, 225, 232, 178, '#fff1e6', SKIN, 6) + E(385, 215, 78, 66, '#dcd2ff', VIO, 4) + O(400, 205, 22, VIO)
for k in range(3): b += Q(f'M{478+k*17} {160-k*6}Q{502+k*19} 215 {474+k*17} {272+k*6}', 'none', SKY, 5)
for y in (170, 192, 215, 238, 260): b += O(488+abs(y-215)*-.1, y, 4, NAVY)
for x, y, r in [(270, 160, -25), (300, 320, 15), (500, 330, -20)]: b += E(x, y, 38, 18, '#ffb08f', '#b3300d', 2.5, r) + f'<g transform="rotate({r} {x} {y})">' + Q(f'M{x-28} {y}l8 -9l8 18l8 -18l8 18l8 -18l8 9', 'none', '#b3300d', 2.5) + '</g>'
for k in range(4): b += Q(f'M{385-k*3} {318+k*13}Q{420} {308+k*13} {455+k*3} {318+k*13}', 'none', '#2f8f6d', 6)
b += O(230, 245, 17, SUN, '#c79a16') + O(255, 280, 12, SUN, '#c79a16') + B(330, 118, 30, 11, NAVY, 3) + B(348, 98, 11, 30, NAVY, 3) + O(420, 385, 3, NAVY) + O(330, 375, 4, NAVY) + O(560, 270, 4, NAVY) + O(300, 215, 4, NAVY)
for x1, y1, x2, y2, s, a in [(400, 205, 640, 60, 'Nucleus', 'start'), (508, 150, 640, 110, 'Rough endoplasmic|reticulum', 'start'), (560, 270, 640, 215, 'Ribosome', 'start'), (628, 250, 645, 265, 'Cell membrane', 'start'), (520, 330, 640, 325, 'Mitochondrion', 'start'), (440, 345, 640, 385, 'Golgi apparatus', 'start'), (340, 120, 165, 70, 'Centrioles', 'end'), (255, 158, 160, 135, 'Mitochondrion', 'end'), (225, 245, 160, 245, 'Lysosome', 'end'), (245, 325, 160, 355, 'Cytosol', 'end')]: b += lab(x1, y1, x2, y2, s, 15, a)
save('bio03-cell', 3, 'An animal cell', 'Cell with nucleus, rough endoplasmic reticulum, ribosomes, mitochondria, Golgi apparatus, lysosomes, centrioles, cytosol and membrane.', b, 440)
b = T(140, 28, 'Animal cell', 20, 700) + T(400, 28, 'Plant cell', 20, 700) + T(670, 28, 'Bacterium', 20, 700)
b += E(140, 190, 112, 120, '#fff1e6', SKIN, 5) + E(140, 185, 44, 38, '#dcd2ff', VIO, 4) + E(98, 255, 26, 13, '#ffb08f', '#b3300d') + E(195, 125, 26, 13, '#ffb08f', '#b3300d', 2, 20)
b += B(285, 62, 232, 256, '#cdebd0', 8, '#2f8f6d', 9) + B(296, 73, 210, 234, '#f3fbf0', 6, SKIN, 3) + B(345, 125, 112, 130, SKY2, 26, SKY, 2) + T(401, 190, 'Store of|water', 14, 600) + E(330, 275, 26, 20, '#dcd2ff', VIO, 4) + E(400, 95, 27, 12, '#2f8f6d') + E(470, 100, 24, 11, '#2f8f6d', rot=25) + E(410, 285, 27, 12, '#2f8f6d') + E(480, 280, 22, 11, '#ffb08f', '#b3300d')
b += B(585, 140, 170, 96, '#ffe08a', 46, '#8f4a0b', 8) + Q('M625 185q15 -28 30 0t30 0t28 4', 'none', VIO, 4) + ''.join(O(620+k*21, 212-(k % 2)*8, 3, NAVY) for k in range(6)) + Q('M755 190q18 -20 30 0', 'none', '#8f4a0b', 4)
for x, ls in [(140, 'Nucleus|Mitochondria|No cell wall'), (400, 'Nucleus, mitochondria|Chloroplasts|Wall of cellulose'), (670, 'No nucleus, no mitochondria|Small ribosomes|Wall with peptidoglycan')]: b += T(x, 370, ls, 15, 600)
b += T(670, 268, 'Really about 10 times smaller', 14, 400)
save('bio03-compare', 3, 'Three kinds of cell', 'Animal cell without a wall, plant cell with wall and chloroplasts, and bacterium with a wall and free DNA. The bacterium is drawn larger than it is.', b, 420)

# 4 osmosis
b = T(400, 28, 'Water moves toward the side with more dissolved particles', 21, 700)
for i, (h, s, n) in enumerate([('Hypotonic', 'Weaker than the cell', 4), ('Isotonic', 'Same strength', 16), ('Hypertonic', 'Stronger than the cell', 40)]):
    x = 15+i*262; b += B(x, 52, 247, 262, '#dcecff', 14); cx = x+123
    import random as _r; g = _r.Random(i+3)
    k = 0
    while k < n:
        px, py = g.uniform(x+12, x+235), g.uniform(64, 302)
        if _m.hypot(px-cx, py-183) > 98: b += O(px, py, 3.4, NAVY); k += 1
    if i == 0: b += O(cx, 183, 74, HOT, '#b3300d', 4) + ''.join(L(cx+_m.cos(a)*102, 183+_m.sin(a)*102, cx+_m.cos(a)*66, 183+_m.sin(a)*66, c=NAVY, w=4, arr=True) for a in (.6, 2.5, 3.8, 5.6))
    if i == 1: b += E(cx, 183, 56, 56, HOT, '#b3300d', 4) + O(cx, 183, 26, '#ff9a78') + L(cx+100, 165, cx+64, 165, w=4, arr=True, c=NAVY) + L(cx+64, 200, cx+100, 200, w=4, arr=True, c=NAVY)
    if i == 2: b += P('M' + 'L'.join(f'{cx+(46 if q % 2 else 32)*_m.cos(q*_m.pi/9):.1f} {183+(46 if q % 2 else 32)*_m.sin(q*_m.pi/9):.1f}' for q in range(18)) + 'Z', HOT) + ''.join(L(cx+_m.cos(a)*44, 183+_m.sin(a)*44, cx+_m.cos(a)*84, 183+_m.sin(a)*84, c=NAVY, w=4, arr=True) for a in (.6, 2.5, 3.8, 5.6))
    b += T(cx, 342, h, 20, 700) + T(cx, 367, s, 15) + T(cx, 394, ['Water enters. The cell may burst', 'Equal. The cell keeps its shape', 'Water leaves. The cell shrinks'][i], 14.5, 600)
save('bio04-osmosis', 4, 'Osmosis and a red blood cell', 'Three red cells: swollen in weak fluid with water entering, normal in fluid of equal strength, and shrunken in strong fluid with water leaving.', b, 420)

# 5 enzyme
b = T(210, 28, 'The enzyme is used again and again', 19, 700) + T(625, 28, 'Heat destroys, cold slows', 19, 700)
def enz(x, y): return Q(f'M{x-52} {y+40}V{y-10}H{x-24}V{y+10}L{x} {y+22}L{x+24} {y+10}V{y-10}H{x+52}V{y+40}Z', SKY, NAVY, 2)
def sbs(x, y, l=1, r=1): return (P(f'M{x-22-0} {y-18}H{x-1}V{y+17}L{x-22} {y+6}Z', SUN) if l else '') + (P(f'M{x+1} {y-18}H{x+22}V{y+6}L{x+1} {y+17}Z', '#ffb08f') if r else '')
b += enz(95, 160) + sbs(95, 90) + T(95, 220, '1 Substrate|comes near', 14.5, 600) + enz(300, 160) + sbs(300, 162) + T(300, 220, '2 It fits into|the active site', 14.5, 600)
b += enz(300, 340) + f'<g transform="translate(-26 -72) rotate(-14 300 340)">{sbs(300, 340, 1, 0)}</g>' + f'<g transform="translate(26 -72) rotate(14 300 340)">{sbs(300, 340, 0, 1)}</g>' + T(300, 402, '3 Two products leave', 14.5, 600) + enz(95, 340) + T(95, 402, '4 Ready again', 14.5, 600)
b += L(160, 160, 232, 160, w=4, arr=True) + L(372, 165, 398, 200, 398, 300, 374, 335, w=4, arr=True) + L(232, 345, 164, 345, w=4, arr=True) + L(95, 292, 95, 250, w=4, arr=True)
b += L(455, 340, 780, 340, w=3) + L(455, 340, 455, 70, w=3) + Q('M455 325C540 312 600 240 640 118C650 88 668 88 676 118C690 190 700 336 725 339H775', 'none', HOT, 5)
for v, x in [(0, 455), (20, 555), (37, 655), (60, 755)]: b += L(x, 340, x, 348, w=2) + T(x, 362, str(v), 14)
b += T(618, 390, 'Temperature in °C', 15, 600) + T(492, 58, 'Activity', 15, 600) + T(520, 280, 'Slow', 14, 600) + T(655, 75, 'Best', 14, 700) + T(748, 300, 'Shape|lost', 14, 600)
save('bio05-enzyme', 5, 'How an enzyme works', 'Left: a substrate fits into an enzyme, products leave, and the enzyme is ready again. Right: activity rises to a peak near 37 degrees and falls quickly above it.', b, 430)

# 6 respiration
b = B(12, 60, 216, 300, SOFT, 14) + B(248, 60, 540, 300, '#ffe3d6', 60, '#b3300d', 4) + T(120, 40, 'Cytosol', 19, 700) + T(518, 40, 'Mitochondrion', 19, 700, '#9c2a0b')
for x, y, w_, h, s, f, c in [(120, 175, 180, '1 Glycolysis', 'Glucose is split', SUN, INK), (380, 175, 200, '2 Citric acid cycle', 'Electrons are collected', MINT, INK), (652, 175, 215, '3 Electron transport', 'Electrons pass down a chain', NAVY, '#fff')]: b += B(x-w_/2, y-46, w_, 92, f, 14) + T(x, y-14, h, 17, 700, c) + T(x, y+16, s, 13.5, 400, c)
b += T(120, 88, 'Glucose', 16, 700) + L(120, 100, 120, 124, w=4, arr=True) + L(212, 175, 274, 175, w=4, arr=True) + T(243, 158, 'Pyruvate', 12.5, 600) + L(482, 175, 540, 175, w=4, arr=True) + T(512, 158, 'Electrons', 12.5, 600)
b += T(380, 88, 'Carbon dioxide leaves', 14.5, 600) + L(380, 126, 380, 103, w=3, arr=True) + T(610, 88, 'Oxygen in', 14.5, 700) + L(610, 102, 610, 124, w=3, arr=True) + T(712, 88, 'Water out', 14.5, 600) + L(712, 126, 712, 103, w=3, arr=True)
for x, n, r in [(120, '2 ATP', 32), (380, '2 ATP', 32), (652, 'about 26 to 28 ATP', 48)]: b += L(x, 224, x, 246, w=4, arr=True) + (O(x, 292, r, SUN, '#c79a16', 3) if r == 32 else E(x, 292, 92, 40, SUN, '#c79a16', 3)) + T(x, 292, n, 16, 700)
b += T(400, 390, 'Without oxygen, only step 1 continues: 2 ATP and lactate', 17, 700)
save('bio06-respiration', 6, 'Three stages of respiration', 'Glycolysis in the cytosol gives 2 ATP. In the mitochondrion the citric acid cycle gives 2 ATP and the electron transport chain about 26 to 28 ATP, using oxygen and making water.', b, 415)

# 7 mitosis
def chrom(x, y, c, k=1, r=0): return f'<g transform="rotate({r} {x} {y})">' + Q(f'M{x-8*k} {y-15*k}L{x+8*k} {y+15*k}M{x+8*k} {y-15*k}L{x-8*k} {y+15*k}', 'none', c, 5*k) + '</g>'
def rod(x, y, c, d=1): return Q(f'M{x-8*d} {y-13}L{x} {y}L{x-8*d} {y+13}', 'none', c, 5)
b = T(400, 28, 'Mitosis: one division, two equal cells', 22, 700); X = [82, 241, 400, 559, 718]
for x, h, s in zip(X, ['Prophase', 'Metaphase', 'Anaphase', 'Telophase', 'Two cells'], ['Prepare', 'Middle', 'Apart', 'Two nuclei', 'Same as before']): b += T(x, 268, h, 17, 700) + T(x, 293, s, 15)
for x in X[:3]: b += E(x, 150, 70, 78 if x != 400 else 74, '#fff1e6', SKIN, 4)
b += chrom(58, 128, SKY, 1, 20) + chrom(104, 122, HOT, 1, -15) + chrom(62, 178, HOT, .8, 40) + chrom(106, 176, SKY, .8, -30)
b += L(241, 80, 241, 220, c='#9fb3c8', w=2, dash='4 5') + ''.join(chrom(241, y, c, .85) for y, c in [(102, SKY), (134, HOT), (166, SKY), (198, HOT)])
for y, c in [(106, SKY), (136, HOT), (166, SKY), (194, HOT)]: b += rod(372, y, c, -1) + rod(428, y, c, 1)
b += L(388, 226, 360, 226, w=3, arr=True) + L(412, 226, 440, 226, w=3, arr=True)
b += Q('M559 100C530 70 488 90 488 150S530 230 559 200C588 230 630 210 630 150S588 70 559 100Z', '#fff1e6', SKIN, 4)
for cx in (521, 597): b += O(cx, 150, 25, '#dcd2ff', VIO, 3) + ''.join(L(cx-9+k*6, 142, cx-9+k*6, 158, c=[SKY, HOT][k % 2], w=3) for k in range(4))
for cy in (105, 200): b += O(718, cy, 42, '#fff1e6', SKIN, 4) + O(718, cy, 22, '#dcd2ff', VIO, 3) + ''.join(L(709+k*6, cy-8, 709+k*6, cy+8, c=[SKY, HOT][k % 2], w=3) for k in range(4))
for x in X[:4]: b += L(x+74, 150, x+84, 150, w=3, arr=True)
b += T(400, 328, 'Shown with 4 chromosomes. A human cell has 46.', 14.5)
save('bio07-mitosis', 7, 'Stages of mitosis', 'Five pictures: chromosomes shorten, line up in the middle, are pulled apart, two nuclei form, and two equal cells result.', b, 350)
b = T(400, 28, 'Meiosis: two divisions, four different cells', 22, 700) + O(110, 215, 68, '#fff1e6', SKIN, 4)
b += chrom(86, 190, SKY) + chrom(120, 190, HOT) + chrom(92, 246, SKY, .75) + chrom(122, 246, HOT, .75) + T(110, 320, 'Two pairs,|already copied', 15, 600)
for cy, a, c in [(130, SKY, HOT), (300, HOT, SKY)]: b += O(370, cy, 52, '#fff1e6', SKIN, 4) + chrom(354, cy, a) + chrom(388, cy, c, .75) + L(186, 200 if cy < 200 else 232, 308, cy+(12 if cy < 200 else -12), w=4, arr=True)
b += O(359, 141, 4, HOT) + O(349, 311, 4, SKY)
for k, cy in enumerate([88, 172, 258, 342]):
    a, c = [(SKY, HOT), (HOT, SKY)][k//2]; b += O(620, cy, 36, '#fff1e6', SKIN, 4) + L(608, cy-14, 608, cy+14, c=a, w=5) + L(632, cy-9, 632, cy+9, c=c, w=5) + L(428, 130 if k < 2 else 300, 578, cy, w=3, arr=True)
b += L(608, 180, 608, 186, c=HOT, w=5) + L(608, 350, 608, 356, c=SKY, w=5) + T(246, 70, 'Meiosis I|separates pairs', 15, 700) + T(500, 66, 'Meiosis II|separates copies', 15, 700) + T(370, 385, 'Half the number,|still double', 14.5, 600) + T(720, 215, 'Eggs or sperm:|half the number,|all different', 15, 700)
save('bio07-meiosis', 7, 'Meiosis', 'A cell with two pairs of chromosomes divides twice. The first division separates pairs, the second separates copies, giving four different cells with half the number.', b, 420)

# 8 protein
b = B(12, 40, 350, 340, '#ece6ff', 60, VIO, 4) + T(187, 72, 'Nucleus', 19, 700) + B(400, 40, 388, 340, SOFT, 14) + T(594, 72, 'Cytosol', 19, 700)
D1, M1 = 'ATGCCTGAG', 'AUGCCUGAG'; pal = {'A': '#c8f0dc', 'T': '#ffc9b5', 'U': '#ffc9b5', 'G': '#ffe08a', 'C': SKY2}
pair = dict(zip('ATGC', 'TACG'))
for k, ch in enumerate(D1): x = 48+k*31; b += B(x, 110, 28, 28, pal[ch], 4) + T(x+14, 124, ch, 15, 700) + B(x, 142, 28, 28, pal[pair[ch]], 4) + T(x+14, 156, pair[ch], 15, 700) + B(x, 262, 28, 28, pal[M1[k]], 4) + T(x+14, 276, M1[k], 15, 700)
b += L(44, 105, 330, 105, w=5, c=NAVY) + L(44, 175, 330, 175, w=5, c=NAVY) + T(187, 194, 'DNA', 15, 700) + L(187, 206, 187, 252, w=4, arr=True) + T(262, 230, '1 Transcription', 15, 700) + L(44, 296, 330, 296, w=5, c=HOT) + T(187, 316, 'Messenger RNA: U in place of T', 14.5, 600)
b += L(336, 276, 412, 276, w=4, arr=True)
b += E(594, 262, 172, 44, '#fff', SKY, 4)
for k, ch in enumerate(M1): x = 455+k*31; b += B(x, 262, 28, 28, pal[ch], 4) + T(x+14, 276, ch, 15, 700)
for k, (s, f) in enumerate([('Methio-|nine', MINT), ('Proline', SUN), ('Glutamic|acid', '#ffb08f')]):
    x = 500+k*93; b += L(x, 214, x, 256, w=3) + O(x, 172, 40, f, INK, 2) + T(x, 172, s, 13.5, 700) + (L(x+41, 172, x+52, 172, w=5) if k < 2 else '')
b += T(594, 116, 'Growing protein', 15, 600) + T(594, 326, '2 Translation at the ribosome', 15, 700) + T(594, 352, 'Three letters = one amino acid', 14.5)
save('bio08-protein', 8, 'From gene to protein', 'In the nucleus DNA is written as messenger RNA. At the ribosome the codons AUG, CCU and GAG are read and three amino acids are joined.', b, 400)

# 9 punnett
b = T(250, 28, 'Both parents are healthy carriers (AS)', 20, 700)
b += T(270, 66, 'Mother: A or S', 16, 700) + T(60, 240, 'Father:|A or S', 16, 700)
for k, a in enumerate('AS'): b += O(200+k*150, 100, 20, SKY if a == 'A' else HOT) + T(200+k*150, 100, a, 18, 700, '#fff' if a == 'A' else '#2b0b00') + O(100, 185+k*130 - (0), 20, SKY if a == 'A' else HOT) + T(100, 185+k*130, a, 18, 700, '#fff' if a == 'A' else '#2b0b00')
b = b.replace(T(60, 240, 'Father:|A or S', 16, 700), T(52, 250, 'Father:|A or S', 15, 700))
for (r, c), (g, s, f) in {(0, 0): ('AA', 'No sickle allele', MINT), (0, 1): ('AS', 'Healthy carrier', SKY2), (1, 0): ('AS', 'Healthy carrier', SKY2), (1, 1): ('SS', 'Sickle cell disease', '#ffb08f')}.items(): b += B(130+c*150, 125+r*130, 142, 122, f, 10) + T(201+c*150, 172+r*130, g, 32, 700) + T(201+c*150, 214+r*130, s, 13.5, 600)
b += T(620, 100, 'For each pregnancy', 19, 700)
for k, (n, s, f) in enumerate([(1, 'without the allele: 25%', MINT), (2, 'carrier: 50%', SKY2), (1, 'with the disease: 25%', '#ffb08f')]):
    y = 150+k*70
    for q in range(4): b += O(480+q*30, y, 12, f if q < n else '#e8edf3', INK if q < n else '#b9c6d4', 1.5)
    b += T(602, y, s, 15, 600, a='start')
b += B(455, 340, 330, 44, SUN, 10) + T(620, 362, 'Chance has no memory', 17, 700)
save('bio09-punnett', 9, 'Inheritance of sickle cell disease', 'Square for two carrier parents: one AA, two AS and one SS. Each pregnancy has a 25 percent chance of the disease.', b, 405)

# 10 tissues: shape fits work
b = T(400, 28, 'The shape of a tissue fits its work', 22, 700)
for i, (h, s) in enumerate([('Epithelial', 'One flat layer:|gas passes quickly'), ('Connective', 'Strong fibres in rows:|a tendon can pull'), ('Muscle', 'Stripes that shorten:|the heart can pump'), ('Nervous', 'Long branches:|signals travel far')]): x = 12+i*196; b += B(x, 52, 188, 318, [SOFT, '#fff3c9', PINK, '#ece4ff'][i], 14) + T(x+94, 82, h, 19, 700) + T(x+94, 330, s, 14, 600)
b += T(106, 122, 'Air', 14, 600) + L(20, 178, 192, 178, w=9, c=SKY2) + ''.join(E(44+k*62, 176, 13, 7, NAVY) for k in range(3)) + L(20, 188, 192, 188, w=4, c=HOT) + T(106, 252, 'Blood', 14, 600) + ''.join(E(48+k*56, 222, 18, 12, HOT) for k in range(3)) + L(106, 136, 106, 206, w=4, arr=True)
for k in range(9): b += L(222+k*20, 112, 222+k*20, 290, w=8, c='#e0b13a')
for x, y in [(232, 150), (292, 205), (352, 140), (272, 262), (372, 240)]: b += E(x, y, 4, 15, NAVY)
for r in range(4):
    y = 112+r*46; b += B(414, y, 168, 36, '#ef8f72', 8) + ''.join(L(424+k*12, y+4, 424+k*12, y+32, w=2, c='#b64a2b') for k in range(13)) + E(455+(r % 2)*70, y+18, 11, 8, NAVY) + (L(500, y+36, 512, y+46, w=9, c='#ef8f72') if r < 3 else '')
b += Q('M690 135L664 112M690 135L655 140M690 135L668 165M690 135L716 108M690 135L726 138', 'none', VIO, 5) + O(690, 135, 19, VIO) + O(690, 135, 8, '#fff') + Q('M690 154Q702 200 688 242', 'none', VIO, 6) + Q('M688 242L660 268M688 242L690 278M688 242L718 266', 'none', VIO, 5)
save('bio10-tissues', 10, 'Shape fits work', 'Four panels: flat epithelium between air and blood, rows of fibres in a tendon, striped branched heart muscle, and a nerve cell with long branches.', b, 385)

# 11 sizes
b = T(400, 28, 'Each step is ten times larger', 22, 700) + L(40, 250, 770, 250, w=4)
for k, s in enumerate(['0.01 µm', '0.1 µm', '1 µm', '10 µm', '0.1 mm', '1 mm', '1 cm', '10 cm']): x = 50+k*101; b += L(x, 243, x, 257, w=3) + T(x, 276, s, 14, 600)
def pos(um): return 50+101*(_m.log10(um)+2)
for um, y, s, f, d in [(.1, 175, 'Influenza|virus', HOT, 'v'), (1.4, 175, 'Bacterium', SUN, 'b'), (7.5, 120, 'Red blood cell', HOT, 'r'), (25, 190, 'Amoeba', MINT, 'a'), (400, 175, 'Mite', '#c98d5e', 'm'), (6000, 175, 'Mosquito', NAVY, 'q'), (60000, 120, 'Roundworm', '#ffb08f', 'w')]:
    x = pos(um); b += L(x, 245, x, y+24, w=1.8, c='#47607c')
    if d == 'v': b += O(x, y, 13, f) + ''.join(L(x+13*_m.cos(a), y+13*_m.sin(a), x+21*_m.cos(a), y+21*_m.sin(a), w=3, c='#b3300d') for a in [q*_m.pi/4 for q in range(8)])
    if d == 'b': b += B(x-26, y-12, 52, 24, f, 12, '#c79a16')
    if d == 'r': b += O(x, y, 23, f) + O(x, y, 10, '#ff9a78')
    if d == 'a': b += Q(f'M{x-26} {y}q4 -22 18 -14q12 -14 20 0q20 2 12 18q-8 16 -24 8q-26 10 -26 -12Z', f, '#2f8f6d', 2) + O(x-2, y, 6, VIO)
    if d == 'm': b += E(x, y, 20, 14, f) + ''.join(L(x-14+q*9, y+(12 if z else -12), x-18+q*12, y+(23 if z else -23), w=2.5) for q in range(4) for z in (0, 1))
    if d == 'q': b += E(x+4, y, 20, 5, f, rot=20) + O(x-17, y-8, 6, f) + E(x+6, y-14, 20, 5, SKY2, SKY, 1, -20) + ''.join(L(x-6+q*8, y+2, x-12+q*14, y+20, w=2) for q in range(3)) + L(x-22, y-5, x-34, y+6, w=2)
    if d == 'w': b += Q(f'M{x-45} {y+6}q18 -34 34 -6t34 -6t24 6', 'none', f, 9)
    b += T(x, y-46 if d != 'w' else y-44, s, 14.5, 700)
for x1, x2, s, f in [(45, 150, 'Electron microscope|only', NAVY), (165, 415, 'Light microscope', SKY), (425, 768, 'Seen with the eye', '#2f8f6d')]: b += L(x1, 312, x2, 312, w=9, c=f) + T((x1+x2)/2 if x1 > 50 else 45, 338, s, 15, 700, a='middle' if x1 > 50 else 'start')
save('bio11-sizes', 11, 'Size of organisms', 'A scale from 0.01 micrometre to 10 centimetres with virus, bacterium, red blood cell, amoeba, mite, mosquito and roundworm, and how each can be seen.', b, 360)

# 12 embryo
b = Q('M470 150C520 95 590 80 640 108C680 128 706 170 690 215', 'none', '#f7b89c', 44) + Q('M470 150C520 95 590 80 640 108C680 128 706 170 690 215', 'none', '#fff4ee', 26)
b += Q('M250 130C300 100 420 100 475 135C500 190 440 320 405 360H325C290 320 225 190 250 130Z', '#f7b89c', '#d9705a', 3) + Q('M300 165C340 148 390 148 430 165C425 220 395 290 375 330H355C335 290 305 220 300 165Z', '#ffe3d6', '#d9705a', 2)
b += E(690, 262, 46, 32, '#fff3c9', '#c79a16', 3) + O(675, 258, 10, SUN) + O(702, 268, 8, SUN)
def ball(x, y, n, r):
    g = O(x, y, r, '#dcd2ff', VIO, 2)
    for q in range(n): a = 2*_m.pi*q/n; g += O(x+(r*.45*_m.cos(a) if n > 1 else 0), y+(r*.45*_m.sin(a) if n > 1 else 0), r*(.42 if n < 5 else .3), VIO)
    return g
b += ball(690, 200, 1, 12) + ball(668, 135, 1, 13) + ball(622, 104, 2, 13) + ball(572, 100, 4, 13) + ball(520, 118, 8, 14) + O(385, 200, 15, '#dcd2ff', VIO, 4) + O(379, 194, 6, VIO) + O(407, 258, 15, '#dcd2ff', VIO, 4) + O(413, 256, 6, VIO)
for x1, y1, x2, y2, s, a in [(690, 200, 748, 150, 'Egg', 'middle'), (672, 130, 705, 62, 'Day 1: fertilisation', 'middle'), (622, 100, 590, 32, 'Day 2: 2 cells', 'middle'), (572, 98, 445, 32, 'Day 3: 4 to 8 cells', 'middle'), (520, 116, 300, 60, 'Day 4: morula', 'middle'), (388, 202, 575, 205, 'Days 5 to 6:|blastocyst', 'start'), (407, 262, 575, 335, 'Days 6 to 10:|implantation', 'start')]:
    b += lead(x1, y1, x2, y2+(12 if a == 'middle' else 0)) + T(x2+(6 if a == 'start' else 0), y2, s, 15, 700, a=a)
b += T(735, 305, 'Ovary', 15, 700) + T(365, 385, 'Uterus', 16, 700) + T(120, 130, 'Fertilisation takes|place in the tube,|not in the uterus', 16, 700) + T(120, 260, 'If the ball settles|in the tube:|ectopic pregnancy,|an emergency', 15.5, 700, HOT.replace(HOT, '#a62c09'))
save('bio12-embryo', 12, 'From fertilisation to implantation', 'Path of the egg from the ovary through the uterine tube, where it is fertilised and divides, to the uterus, where the blastocyst settles on days 6 to 10.', b, 410)

# 13 one health
b = ''
for x, y, f in [(400, 145, '#3c9be8'), (300, 300, '#2f9a72'), (500, 300, '#f0a83a')]: b += f'<circle cx="{x}" cy="{y}" r="128" fill="{f}" fill-opacity=".28" stroke="{f}" stroke-width="4"/>'
b += T(400, 72, 'People', 21, 700) + T(400, 108, 'Work, food,|travel', 14.5) + T(248, 318, 'Animals', 21, 700) + T(248, 360, 'Herds,|dogs, wild|animals', 14.5) + T(552, 318, 'Nature', 21, 700) + T(552, 360, 'Water, soil,|climate,|insects', 14.5) + T(400, 248, 'One Health', 19, 700)
for x1, y1, x2, y2, s, a in [(312, 215, 200, 105, 'Raw milk: brucellosis|Dog bite: rabies', 'end'), (488, 215, 600, 105, 'Dirty wells: cholera|Pools: malaria', 'start')]: b += lab(x1, y1, x2, y2, s, 15, a)
b += T(400, 455, 'Rain and mosquitoes: Rift Valley fever', 15, 600) + L(400, 440, 400, 352, w=1.8, c='#47607c') + O(400, 350, 3.2, '#47607c')
save('bio13-onehealth', 13, 'One Health', 'Three overlapping circles: people, animals and nature. Examples of illness are written where the circles meet.', b, 475)
