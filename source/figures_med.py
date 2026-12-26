"""Original diagrams for ENG111. Loaded by figures.py."""
VEIN, PINK, GREY, RED = '#1b5fae', '#f4b6a6', '#b8c4d2', '#b3300d'
def _e(x, y, rx, ry, f=SKY, s=INK, sw=2, t=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{sw}"{f" transform={chr(34)}{t}{chr(34)}" if t else ""}/>'
def _p(d, f='none', s=INK, sw=3): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def _ld(x1, y1, x2, y2): return L(x1, y1, x2, y2, w=2) + O(x1, y1, 4, INK)
def _lab(x1, y1, x2, y2, h, s='', a='start', z=19):
    k = 8 if a == 'start' else -8
    return _ld(x1, y1, x2, y2) + (T(x2+k, y2-11, h, z, 700, a=a) + T(x2+k, y2+13, s, 17, a=a) if s else T(x2+k, y2, h, z, 700, a=a))

# 1 blocks
def _blk(x, y, w, s, sub, f, c=INK): return B(x, y, w, 70, f, 8, INK, 2) + T(x+w/2, y+36, s, 28, 700, c) + (T(x+w/2, y+96, sub, 18, 600) if sub else '')
b = T(400, 26, 'peri + card + itis = pericarditis', 22, 700) + _blk(110, 52, 170, 'peri-', 'Prefix|around', MINT) + _blk(300, 52, 170, 'card', 'Root|heart', SKY, '#fff') + _blk(490, 52, 200, '-itis', 'Suffix|inflammation', HOT)
b += L(20, 190, 780, 190, w=2, c=GREY) + T(400, 216, 'Keep the linking vowel before a consonant', 21, 700) + _blk(170, 240, 150, 'cardi', '', SKY, '#fff') + _blk(330, 240, 70, 'o', '', SUN) + _blk(410, 240, 170, '-logy', '', HOT) + T(400, 334, 'cardiology', 22, 700)
b += L(20, 360, 780, 360, w=2, c=GREY) + T(400, 386, 'Drop it before a vowel', 21, 700) + _blk(170, 410, 150, 'gastr', '', SKY, '#fff') + B(330, 410, 70, 70, '#fff', 8, INK, 2) + T(365, 446, 'o', 34, 700, INK) + L(336, 474, 394, 416, w=4, c=RED) + _blk(410, 410, 170, '-itis', '', HOT) + T(400, 504, 'gastritis', 22, 700)
save('mt01-blocks', 1, 'How a medical word is built', 'Three rows of blocks. Row 1: peri, prefix, around; card, root, heart; itis, suffix, inflammation; together pericarditis. Row 2: cardi, o and logy make cardiology: keep the linking vowel before a consonant. Row 3: gastr, a crossed-out o, and itis make gastritis: drop the linking vowel before a vowel.', b, 526)

# 2 amount
b = T(400, 26, 'Three words for one thing: breathing', 21, 700) + P('M60 330L740 330L740 60Z', SOFT) + L(60, 330, 740, 330, w=3)
b += B(90, 260, 170, 70, SKY, 6) + B(315, 190, 170, 140, MINT, 6, INK, 2) + B(540, 90, 170, 240, HOT, 6)
b += T(175, 295, 'hypo-|too little', 21, 700, '#fff') + T(400, 260, 'eu-|normal', 21, 700) + T(625, 210, 'hyper-|too much', 21, 700)
b += T(175, 358, 'slow: brady-', 20, 700) + T(400, 358, 'normal', 20) + T(625, 358, 'fast: tachy-', 20, 700)
b += T(400, 398, 'Say the end of hypo and hyper clearly. The two words sound almost the same.', 19)
b = b.replace('Three words for one thing: breathing', 'Too little, normal, too much')
save('mt02-amount', 2, 'Too little, normal, too much', 'Three blocks that become higher from left to right. Hypo means too little, eu means normal, hyper means too much. Below: brady means slow and tachy means fast. A note says: say the end of hypo and hyper clearly, because the two words sound almost the same.', b, 424)

# 2 place
b = B(270, 90, 260, 220, SOFT, 26, INK, 5) + O(400, 200, 40, HOT, INK, 2) + T(400, 200, 'endo-|intra-', 18, 700)
b += O(130, 200, 40, SUN, INK, 2) + T(130, 200, 'extra-', 18, 700) + T(130, 262, 'outside', 19) + T(400, 262, 'inside', 19)
b += O(400, 44, 34, SKY) + T(400, 44, 'supra-', 17, 700, '#fff') + T(448, 44, 'above', 19, a='start')
b += O(400, 358, 34, NAVY) + T(400, 358, 'sub-', 18, 700, '#fff') + T(448, 358, 'under', 19, a='start')
b += L(560, 200, 660, 200, w=4, arr=True) + T(612, 176, 'ab-', 20, 700) + T(676, 200, 'away from', 19, a='start') + L(660, 262, 560, 262, w=4, arr=True) + T(612, 240, 'ad-', 20, 700) + T(676, 262, 'toward', 19, a='start')
b += L(230, 130, 300, 130, w=4, arr=True) + ''
b += L(228, 130, 590, 130, w=4, arr=True, c=RED) + T(140, 112, 'trans-', 20, 700, RED) + T(140, 138, 'through, across', 18, 400, RED)
b = b.replace(L(230, 130, 300, 130, w=4, arr=True), '')
save('mt02-place', 2, 'Prefixes that say where', 'A box that stands for an organ. Inside it: endo and intra, inside. On the left, outside it: extra, outside. Above it: supra, above. Under it: sub, under. A red arrow goes through the box: trans, through or across. On the right, an arrow away from the box is ab, away from, and an arrow toward it is ad, toward.', b, 404)

# 3 surgery
b = ''
for i, (h, s, w1) in enumerate([('-ectomy', 'Take it OUT', 'gastrectomy'), ('-otomy', 'Cut INTO it', 'gastrotomy'), ('-ostomy', 'Make an OPENING', 'gastrostomy')]):
    x = 20+i*258; b += B(x, 14, 244, 372, SOFT, 14) + T(x+122, 44, h, 27, 700) + T(x+122, 78, s, 20, 700, RED) + T(x+122, 360, w1, 20, 600)
def _st(x, y, dash=''): return f'<path d="M{x-18} {y-88}C{x-14} {y-50} {x-58} {y-50} {x-58} {y}C{x-58} {y+62} {x+4} {y+70} {x+40} {y+40}C{x+62} {y+20} {x+66} {y-4} {x+88} {y-4}L{x+88} {y-26}C{x+44} {y-28} {x+42} {y+6} {x+16} {y+4}C{x-2} {y+2} {x+10} {y-52} {x+4} {y-88}Z" fill="{"#fff" if dash else PINK}" stroke="{INK}" stroke-width="3"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
_fl = lambda x, g: f'<g transform="translate({2*x} 0) scale(-1 1)">{g}</g>'
b += _fl(142, _st(132, 226, '8 7')) + L(150, 220, 150, 108, w=5, c=RED, arr=True)
b += _fl(400, _st(390, 226) + L(352, 206, 366, 262, w=5, c=RED) + P('M330 160L340 158L356 200L346 204Z', GREY) + L(330, 160, 316, 124, w=9, c=NAVY))
b += _fl(658, _st(648, 226) + O(612, 236, 12, '#fff', RED, 5) + L(600, 236, 556, 236, w=9, c=SKY) + L(546, 120, 546, 320, w=6, c=SKIN)) + T(748, 334, 'skin', 18, a='end')
save('mt03-surgery', 3, 'Three endings of operations', 'Three pictures of a stomach. Ectomy: the stomach is only a broken line and an arrow goes out: take it out, gastrectomy. Otomy: a knife makes a cut in the stomach: cut into it, gastrotomy. Ostomy: a tube joins the stomach with the skin: make an opening, gastrostomy.', b, 400)

# 4 directions
b = body(270, 26, 1.0) + L(270, 14, 270, 432, w=2, dash='8 7', c=RED) + T(270, 448, 'middle line', 18, 700, RED)
b += L(80, 250, 80, 60, w=5, arr=True, c=NAVY) + T(80, 34, 'superior', 20, 700) + L(80, 270, 80, 400, w=5, arr=True, c=NAVY) + T(80, 424, 'inferior', 20, 700)
b += L(300, 150, 410, 150, w=5, arr=True, c=VEIN) + T(420, 150, 'lateral', 20, 700, a='start') + L(410, 190, 300, 190, w=5, arr=True, c=RED) + T(420, 190, 'medial', 20, 700, a='start')
b += O(236, 236, 6, HOT, INK) + T(150, 124, 'proximal', 19, 700, a='middle') + T(140, 290, 'distal', 19, 700) + L(214, 100, 226, 110, w=1) + ''
b += L(186, 128, 210, 128, w=2) + L(168, 284, 192, 268, w=2)
b += T(190, 18, 'patient’s right', 17, 600, a='middle') + T(352, 18, 'patient’s left', 17, 600)
# side view
b += O(660, 70, 27, SKIN) + P('M686 66L698 78L684 82Z', SKIN) + B(650, 92, 20, 26, SKIN, 4) + B(630, 112, 60, 130, SKY, 22) + B(636, 226, 46, 90, NAVY, 12) + B(642, 300, 32, 112, SKIN, 12) + B(642, 400, 54, 18, SKIN, 8) + L(658, 132, 658, 236, w=18, c=SKIN)
b += L(706, 170, 768, 170, w=5, arr=True, c=VEIN) + T(740, 204, 'anterior', 19, 700) + L(614, 250, 556, 250, w=5, arr=True, c=RED) + T(572, 282, 'posterior', 19, 700) + T(660, 448, 'side view', 18)
b = b.replace(O(236, 236, 6, HOT, INK), '').replace(L(214, 100, 226, 110, w=1), '')
save('mt04-directions', 4, 'Direction words', 'Two bodies. The first one is seen from the front with a broken middle line. Arrows show superior, up to the head; inferior, down to the feet; lateral, away from the middle line; medial, toward the middle line. On the arm, proximal is near the shoulder and distal is near the hand. The patient’s right is on the left side of the picture. The second body is seen from the side: anterior is the front and posterior is the back.', b, 468)

# 4 regions
b = body(400, 20, 1.1, SKIN, '#cfe4fb')
for a in [(400, 40, 560, 34, 'head', 'cephal/o, skull: crani/o', 'start'), (400, 82, 240, 60, 'neck', 'cervic/o', 'end'), (418, 130, 560, 110, 'chest', 'thorac/o', 'start'), (400, 186, 240, 170, 'belly', 'abdomin/o', 'end'), (354, 116, 240, 116, 'armpit', 'axillary', 'end'), (466, 180, 560, 184, 'forearm', 'thumb side: radial', 'start'), (420, 222, 560, 254, 'groin', 'inguinal', 'start'), (374, 290, 240, 278, 'thigh', 'femoral', 'end'), (426, 348, 560, 336, 'back of the knee', 'popliteal', 'start'), (368, 452, 240, 440, 'sole of the foot', 'plantar', 'end')]: b += _lab(*a)
b += T(568, 410, 'On the back:', 19, 700, a='start') + T(568, 436, 'lower back: lumb/o', 18, a='start')
save('mt04-regions', 4, 'Regions of the body', 'The front of a body with labels. Head: cephal/o, skull: crani/o. Neck: cervic/o. Chest: thorac/o. Armpit: axillary. Belly: abdomin/o. Forearm: radial for the side of the thumb. Groin: inguinal. Thigh: femoral. Back of the knee: popliteal. Sole of the foot: plantar. On the back: lower back, lumb/o.', b, 478)

# 4 quadrants
b = _p('M250 20C250 90 268 130 262 190C256 250 236 290 236 370H564C564 290 544 250 538 190C532 130 550 90 550 20Z', '#e9c9b3') 
b += _p('M290 74C340 40 420 50 446 74C430 110 350 128 292 134Z', '#a5533a') + _e(352, 124, 13, 20, '#6fb07a') + _p('M430 90C470 78 500 90 494 124C488 154 440 158 426 138C450 132 446 110 430 90Z', PINK) + _e(516, 112, 13, 26, '#8a4a7a')
b += _p('M300 330V236Q300 214 322 214H484Q504 214 504 236V318Q504 342 470 346H430', 'none', '#d99a7c', 20) + _p('M302 334C300 350 312 352 316 362', 'none', RED, 8)
b += L(400, 24, 400, 366, w=3, dash='9 7', c=NAVY) + L(244, 206, 556, 206, w=3, dash='9 7', c=NAVY) + O(400, 206, 7, NAVY)
for x, y, h, s, a in [(222, 80, 'RUQ', 'right upper|liver, gallbladder', 'end'), (578, 80, 'LUQ', 'left upper|stomach, spleen', 'start'), (222, 280, 'RLQ', 'right lower|appendix', 'end'), (578, 280, 'LLQ', 'left lower|end of the large|intestine', 'start')]: b += T(x, y-26, h, 28, 700, VEIN, a) + T(x, y+18+(10 if s.count('|') > 1 else 0), s, 18, a=a)
b += T(400, 392, 'The person looks at you: the patient’s right is on the left of the picture', 18, 700)
save('mt04-quadrants', 4, 'Four quadrants of the abdomen', 'The front of an abdomen with one line down and one line across the navel. On the left of the picture, the patient’s right: RUQ, right upper, with liver and gallbladder; RLQ, right lower, with the appendix. On the right of the picture, the patient’s left: LUQ, left upper, with stomach and spleen; LLQ, left lower, with the end of the large intestine.', b, 414)

# 5 skin
b = B(40, 90, 420, 46, '#d9a07d', 0) + B(40, 136, 420, 120, '#f0c4b0', 0) + B(40, 256, 420, 90, '#ffe39a', 0) + B(40, 346, 420, 46, '#b8503f', 0)
b += _p('M130 60V256', 'none', INK, 5) + _p('M130 256q-10 22 0 24q10 -2 0 -24', INK) + _p('M40 238C140 216 250 250 460 226', 'none', RED, 6) + ''.join(O(80+k*56, 296+(k % 2)*18, 20, '#fff0c4', '#d9b45a') for k in range(7))
for x1, y1, x2, n in [(236, 14, 226, 'intradermal'), (306, 14, 300, 'subcutaneous'), (396, 14, 396, 'intramuscular')]: pass
b += L(240, 50, 250, 176, w=5, c=NAVY, arr=True) + L(320, 50, 320, 290, w=5, c=NAVY, arr=True) + L(404, 50, 404, 362, w=5, c=NAVY, arr=True)
b += O(240, 34, 15, NAVY) + T(240, 34, '1', 18, 700, '#fff') + O(320, 34, 15, NAVY) + T(320, 34, '2', 18, 700, '#fff') + O(404, 34, 15, NAVY) + T(404, 34, '3', 18, 700, '#fff')
for y, h, s in [(113, 'Epidermis', 'epi- = on'), (190, 'Dermis', 'derm/o = skin'), (300, 'Subcutaneous layer', 'sub- = under, fat'), (370, 'Muscle', 'my/o')]: b += L(462, y, 484, y, w=2) + T(492, y-11, h, 20, 700, a='start') + T(492, y+13, s, 18, a='start')
b += T(40, 420, '1 intradermal: into the skin', 17, 600, a='start') + T(400, 420, '2 subcutaneous: under the skin', 17, 600) + T(772, 420, '3 intramuscular: into muscle', 17, 600, a='end')
save('mt05-skin', 5, 'Layers of the skin and their names', 'A cut through the skin with four layers: epidermis on top, dermis under it, the subcutaneous layer with fat, and muscle. A hair and a vessel lie in the dermis. Three arrows go in from the top. 1, intradermal, ends in the dermis. 2, subcutaneous, ends in the fat. 3, intramuscular, ends in the muscle.', b, 442)

# 5 fractures
b = ''
def _bone(x): return f'<path d="M{x-13} 80C{x-34} 70 {x-30} 40 {x-8} 48C{x-2} 40 {x+2} 40 {x+8} 48C{x+30} 40 {x+34} 70 {x+13} 80V270C{x+34} 280 {x+30} 310 {x+8} 302C{x+2} 310 {x-2} 310 {x-8} 302C{x-30} 310 {x-34} 280 {x-13} 270Z" fill="#f7ecd2" stroke="{INK}" stroke-width="3"/>'
for i, (h, s) in enumerate([('Transverse', 'straight across'), ('Oblique', 'at an angle'), ('Spiral', 'turns around'), ('Comminuted', 'several pieces'), ('Greenstick', 'one side only')]):
    x = 86+i*157; b += B(x-73, 20, 146, 362, SOFT, 12) + _bone(x) + T(x, 334, h, 20, 700) + T(x, 360, s, 18)
    b += [L(x-20, 175, x-6, 171, x+4, 179, x+20, 174, w=6, c=RED), L(x-20, 200, x+20, 148, w=6, c=RED), _p(f'M{x-14} 130C{x+30} 140 {x+20} 160 {x-13} 170C{x-24} 180 {x+20} 200 {x+14} 214', 'none', RED, 6), L(x-20, 150, x+4, 172, x+20, 146, w=5, c=RED)+L(x+4, 172, x-20, 196, w=5, c=RED)+L(x+4, 172, x+20, 206, w=5, c=RED)+L(x-4, 128, x+4, 172, w=5, c=RED), L(x+20, 170, x+2, 174, x-2, 168, w=6, c=RED)][i]
b += T(180, 410, 'Closed: the skin is whole', 19, 700) + T(560, 410, 'Open: the skin is broken over the bone', 19, 700)
save('mt05-fractures', 5, 'Types of fracture', 'Five long bones with red lines. Transverse: straight across. Oblique: at an angle. Spiral: turns around the bone. Comminuted: several pieces. Greenstick: a break on one side only. Below: closed means that the skin is whole; open means that the skin is broken over the bone.', b, 430)

# 6 vessels
_hrt = lambda x, y, k: f'<g transform="translate({x} {y}) scale({k})"><path d="M0 100C-90 40 -92 -30 -46 -48C-20 -58 -4 -40 0 -26C4 -40 20 -58 46 -48C92 -30 90 40 0 100Z" fill="{HOT}" stroke="{INK}" stroke-width="3"/></g>'
b = _p('M140 120C200 40 560 30 640 130', 'none', RED, 20) + _p('M640 250C560 350 220 340 140 240', 'none', VEIN, 20) + ''.join(_p(f'M640 130C{612+k*28} 160 {612+k*28} 220 640 250', 'none', '#8a4a7a', 5) for k in range(3))
b += _hrt(140, 172, 1.05) + L(380, 57, 400, 57, w=5, arr=True, c='#fff') + L(420, 322, 396, 322, w=5, arr=True, c='#fff')
b += T(390, 98, 'ARTERIES: away from the heart', 21, 700, RED) + T(390, 126, 'arteri/o, largest: aort/o', 19) + T(390, 258, 'VEINS: back to the heart', 21, 700, VEIN) + T(390, 286, 'ven/o, phleb/o', 19) + T(690, 176, 'capillaries', 19, 700, a='start').replace('x="690"', 'x="692"') + T(692, 202, 'smallest', 18, a='start') + T(140, 170, 'cardi/o', 21, 700)
b += T(390, 192, 'all vessels: angi/o, vas/o', 19, 600) + T(400, 386, 'Artery = Away', 21, 700)
save('mt06-vessels', 6, 'Heart, arteries, capillaries and veins', 'A heart on the left. A red vessel goes from the heart to the right: arteries, away from the heart, arteri/o, the largest is the aorta, aort/o. On the right are capillaries, the smallest vessels. A blue vessel goes back to the heart: veins, ven/o and phleb/o. All vessels: angi/o and vas/o. Remember: artery is away.', b, 410)

# 6 clot
b = ''
for i, (h, s) in enumerate([('Thrombus', 'a clot that stays'), ('Embolus', 'a clot that travels'), ('Stenosis', 'a narrow vessel'), ('Aneurysm', 'a weak wall bulges out')]):
    x, y = 20+(i % 2)*390, 14+(i//2)*196; b += B(x, y, 370, 182, SOFT, 14) + T(x+185, y+28, h, 23, 700) + T(x+185, y+160, s, 19)
    v = f'M{x+20} {y+60}H{x+350}V{y+134}H{x+20}Z' if i < 2 else (f'M{x+20} {y+60}H{x+110}C{x+150} {y+60} {x+150} {y+86} {x+185} {y+86}S{x+220} {y+60} {x+260} {y+60}H{x+350}V{y+134}H{x+260}C{x+220} {y+134} {x+220} {y+108} {x+185} {y+108}S{x+150} {y+134} {x+110} {y+134}H{x+20}Z' if i == 2 else f'M{x+20} {y+76}H{x+120}C{x+130} {y+36} {x+240} {y+36} {x+250} {y+76}H{x+350}V{y+130}H{x+20}Z')
    b += _p(v, PINK, RED, 5)
    if i == 0: b += _p(f'M{x+150} {y+132}C{x+150} {y+86} {x+230} {y+80} {x+240} {y+132}Z', '#7a1f1f', INK, 2) + L(x+40, y+84, x+110, y+84, w=5, arr=True)
    if i == 1: b += _e(x+170, y+98, 28, 20, '#7a1f1f') + L(x+214, y+98, x+310, y+98, w=5, arr=True)
    if i > 1: b += L(x+40, y+98, x+100, y+98, w=5, arr=True)
save('mt06-clot', 6, 'Four problems of a vessel', 'Four pictures of a vessel. Thrombus: a clot sits on the wall and stays. Embolus: a clot travels with the blood. Stenosis: the vessel is narrow in the middle. Aneurysm: a weak part of the wall bulges out.', b, 400)

# 7 air
b = O(400, 74, 52, SKIN) + P('M348 70L330 88L350 92Z', SKIN) + B(382, 118, 36, 40, SKIN, 0) 
b = _p('M346 28C420 8 470 40 462 96C460 122 444 130 440 164H372C372 146 368 138 356 136C340 134 340 126 342 116L330 98C326 92 332 84 336 76C334 56 334 40 346 28Z', SKIN, INK, 2)
b += _p('M338 88C370 76 400 82 408 104V168', 'none', '#dff1ff', 13) + _p('M400 160V228', 'none', SKY, 24) + ''.join(L(389, y, 411, y, w=2, c='#fff') for y in range(170, 226, 10)) + _p('M400 226L340 272M400 226L460 272', 'none', SKY, 17)
b += _p('M366 204C300 190 262 290 270 400C310 396 350 392 374 372C384 330 384 260 366 204Z', PINK, INK, 3) + _p('M434 204C500 190 538 290 530 400C490 396 450 392 426 372C416 330 416 260 434 204Z', PINK, INK, 3) + _p('M400 226L336 276L310 330M336 276L346 340M400 226L464 276L490 330M464 276L454 340', 'none', SKY, 11) + _p('M264 414C330 386 470 386 536 414', 'none', RED, 6)
b += _p('M258 402C246 290 286 172 368 192', 'none', NAVY, 3)
for a in [(342, 92, 230, 50, 'nose', 'rhin/o, nas/o', 'end'), (408, 112, 560, 60, 'throat', 'pharyng/o', 'start'), (402, 152, 560, 124, 'voice box', 'laryng/o', 'start'), (408, 200, 560, 188, 'windpipe', 'trache/o', 'start'), (464, 278, 560, 252, 'airway', 'bronch/o', 'start'), (510, 340, 560, 322, 'lung', 'pulmon/o, pneum/o', 'start'), (254, 330, 210, 300, 'layer around', 'pleur/o', 'end'), (300, 402, 210, 396, 'diaphragm', 'breathing muscle', 'end')]: b += _lab(*a)
save('mt07-air', 7, 'The way of air', 'Head, neck and lungs. Labels from the top: nose, rhin/o or nas/o; throat, pharyng/o; voice box, laryng/o; windpipe, trache/o; airway, bronch/o; lung, pulmon/o or pneum/o; the layer around the lung, pleur/o; and the diaphragm, a breathing muscle.', b, 432)

# 7 food
b = _p('M352 22C418 6 462 36 456 88C454 110 442 118 440 142H376C376 128 372 122 362 120C350 118 348 110 350 102L340 88C336 82 342 76 344 68C342 50 342 34 352 22Z', SKIN, INK, 2) + _p('M348 100C376 90 398 96 404 116V218', 'none', '#e58f77', 13)
b += f'<g transform="translate(410 246) scale(-.72 .72)">{_st(8, 34)}</g>' + _p('M262 224C320 194 394 206 396 224C380 262 316 268 264 282Z', '#a5533a', INK, 3) + _e(340, 270, 11, 18, '#6fb07a') + _p('M386 326C420 318 450 326 474 318', 'none', '#d9b45a', 13)
b += _p('M286 446V368Q286 346 308 346H474Q496 346 496 368V444Q496 470 452 470H402V500', 'none', '#c97b5c', 21) + _p('M318 380H460Q470 380 470 392T458 404H326Q314 404 314 416T328 428H456Q468 428 466 440T440 446H330', 'none', '#eeb09c', 13) + _p('M288 452C284 470 296 474 298 484', 'none', RED, 7)
for a in [(352, 100, 226, 46, 'mouth, tongue', 'or/o, gloss/o', 'end'), (404, 170, 560, 116, 'food pipe', 'oesophag/o', 'start'), (450, 270, 560, 194, 'stomach', 'gastr/o', 'start'), (300, 246, 216, 160, 'liver', 'hepat/o', 'end'), (338, 272, 216, 246, 'gallbladder', 'cholecyst/o', 'end'), (456, 322, 560, 272, 'pancreas', 'pancreat/o', 'start'), (466, 404, 560, 348, 'small intestine', 'enter/o', 'start'), (496, 440, 560, 424, 'large intestine', 'col/o', 'start'), (402, 492, 560, 496, 'rectum', 'rect/o, proct/o', 'start'), (292, 474, 216, 440, 'appendix', 'append/o', 'end')]: b += _lab(*a)
save('mt07-food', 7, 'The way of food', 'Head and digestive organs. Labels: mouth and tongue, or/o and gloss/o; food pipe, oesophag/o; liver, hepat/o; gallbladder, cholecyst/o; stomach, gastr/o; pancreas, pancreat/o; small intestine, enter/o; large intestine, col/o; appendix, append/o; rectum, rect/o or proct/o.', b, 524)

# 8 urinary
b = _p('M300 70C244 60 232 170 288 182C318 184 316 150 304 136C296 122 330 80 300 70Z', '#a5533a', INK, 3) + _p('M500 70C556 60 568 170 512 182C482 184 484 150 496 136C504 122 470 80 500 70Z', '#a5533a', INK, 3)
b += _p('M306 128C350 138 340 220 374 306', 'none', SUN, 13) + _p('M494 128C450 138 460 220 426 306', 'none', SUN, 13) + _p('M344 316C350 288 450 288 456 316C460 366 420 384 408 388V436H392V388C380 384 340 366 344 316Z', '#ffe9a8', INK, 3)
b += T(400, 340, 'urine: ur/o', 18, 600)
for a in [(262, 110, 200, 84, 'kidney', 'ren/o, nephr/o', 'end'), (312, 128, 200, 176, 'collecting part', 'pyel/o', 'end'), (454, 200, 590, 176, 'ureter: two', 'ureter/o', 'start'), (450, 330, 590, 300, 'bladder', 'cyst/o', 'start'), (404, 420, 590, 410, 'urethra: one', 'urethr/o', 'start')]: b += _lab(*a)
b += T(400, 24, 'Two ureters go IN. One urethra leads thr-ough and OUT.', 20, 700).replace('thr-ough', 'through')
save('mt08-urinary', 8, 'The urinary tract', 'Two kidneys, ren/o or nephr/o, with the collecting part, pyel/o. From each kidney one tube goes down to the bladder: the ureters, two, ureter/o. Bladder: cyst/o. One tube leads from the bladder to the outside: the urethra, one, urethr/o.', b, 456)

# 8 time
b = L(40, 170, 770, 170, w=6, c=NAVY) 
for x, w_, f, h in [(40, 166, SOFT, 'trimester 1'), (206, 180, '#cfe4fb', 'trimester 2'), (386, 164, '#a9cff7', 'trimester 3')]: b += B(x, 120, w_, 44, f, 0, INK, 2) + T(x+w_/2, 142, h, 19, 700)
b += B(550, 120, 220, 44, SUN, 0, INK, 2) + T(660, 142, 'after birth', 19, 700)
for x, h in [(40, '0'), (206, 'week 13'), (386, 'week 27'), (512, '37'), (550, '40')]: b += L(x, 164, x, 182, w=3) + T(x+(0 if x != 550 else 4), 198, h, 18, 700)
b += O(550, 104, 12, HOT, INK) + T(550, 74, 'birth: nat/o', 19, 700)
b += B(40, 226, 472, 40, HOT, 8) + T(276, 246, 'born alive before 37 completed weeks: preterm', 18, 700)
b += L(40, 296, 546, 296, w=5, c=VEIN) + T(293, 318, 'antenatal, prenatal: before birth', 19, 700, VEIN) + L(554, 296, 770, 296, w=5, c=RED) + T(662, 318, 'postnatal, postpartum', 19, 700, RED)
b += L(480, 352, 640, 352, w=5, c=NAVY) + T(560, 374, 'perinatal: around birth', 19, 700) + T(276, 40, 'gestation: time in the womb', 20, 700)
save('mt08-time', 8, 'Words for the time before and after birth', 'A line of time. Three trimesters: to about week 13, to about week 27, and to birth at about 40 weeks. Then the time after birth. A baby that is born alive before 37 completed weeks is preterm. Antenatal and prenatal: before birth. Perinatal: around birth. Postnatal and postpartum: after birth.', b, 398)

# 9 brain
b = _p('M250 60C330 0 470 10 520 80C560 140 540 200 500 214C470 226 440 220 420 214L250 200C200 180 196 100 250 60Z', '#e3b7c4', RED, 10) + _p('M270 80C320 100 300 130 350 130M360 50C350 90 400 100 410 140M450 60C440 100 490 110 500 150M260 160C300 150 340 170 390 168', 'none', INK, 3) + _p('M440 204C520 200 530 250 490 262C450 268 420 240 440 204Z', '#c98aa0', INK, 3) + _p('M404 206C420 240 430 260 432 380', 'none', RED, 34) + _p('M404 206C420 240 430 260 432 380', 'none', '#f3d6a0', 20)
b += ''.join(L(424, y, 330-k*6, y+22, w=4, c='#c9912b')+L(438, y, 534+k*6, y+22, w=4, c='#c9912b') for k, y in enumerate((290, 325, 360)))
for a in [(330, 60, 180, 40, 'brain', 'encephal/o', 'end'), (250, 170, 180, 120, 'largest part', 'cerebr/o', 'end'), (546, 130, 590, 96, 'covering', 'mening/o', 'start'), (432, 318, 590, 250, 'spinal cord', 'myel/o', 'start'), (350, 340, 180, 330, 'nerves', 'neur/o', 'end')]: b += _lab(*a)
save('mt09-brain', 9, 'Brain, spinal cord and nerves', 'A brain with a red covering, the spinal cord and nerves. Labels: brain, encephal/o; its largest part, cerebr/o; the covering of brain and spinal cord, mening/o; spinal cord, myel/o; nerves, neur/o.', b, 406)

# 9 plegia
b = ''
for i, (h, s) in enumerate([('mono-', 'one limb'), ('hemi-', 'one side'), ('para-', 'both legs'), ('quadri-, tetra-', 'all four')]):
    x = 105+i*197; b += B(x-92, 12, 184, 366, SOFT, 12) + body(x, 26, .68, '#fff', '#dfe7f0').replace(SKIN, '#dcc3b0')
    k = .68; q = lambda *p: [v for j in range(0, len(p), 2) for v in (x+p[j]*k, 26+p[j+1]*k)]
    arm = {0: [], 1: [], 2: [], 3: []}
    A = lambda sg: L(*q(44*sg, 84, 62*sg, 152, 72*sg, 222), c=HOT, w=15); G = lambda sg: L(*q(21*sg, 205, 24*sg, 292, 24*sg, 378), c=HOT, w=20)
    b += {0: A(1), 1: A(1)+G(1), 2: G(1)+G(-1), 3: A(1)+A(-1)+G(1)+G(-1)}[i] + T(x, 322, h, 20, 700) + T(x, 350, s, 19)
b += T(210, 400, '-plegia: no movement', 21, 700) + T(590, 400, '-paresis: weak movement', 21, 700)
save('mt09-plegia', 9, 'Which limbs are affected?', 'Four bodies with coloured limbs. Mono: one limb, here one arm. Hemi: one side, the arm and leg of the same side. Para: both legs. Quadri or tetra: both arms and both legs. Below: plegia is no movement, and paresis is weak movement.', b, 422)

# 9 eye
b = O(210, 190, 130, '#fff', INK, 5) + f'<path d="M150 74A130 130 0 1 1 150 306" fill="none" stroke="{HOT}" stroke-width="9" transform="translate(4 0)"/>' + _p('M96 126C56 150 56 230 96 254', '#dff1ff', SKY, 6) + _e(120, 190, 17, 42, SUN) + _p('M334 200L384 212M330 224L380 238', 'none', '#c9912b', 9)
b += L(20, 190, 74, 190, w=4, arr=True, c=GREY) + T(30, 166, 'light', 18) + T(214, 24, 'eye: ophthalm/o, ocul/o', 21, 700)
b += _ld(72, 224, 60, 340) + T(64, 360, 'cornea: kerat/o', 19, 700) + _ld(122, 220, 170, 384) + T(180, 396, 'lens: cloudy in a cataract', 19, 700).replace('x="180"', 'x="190"') + _ld(332, 150, 352, 106) + T(362, 74, 'retina:|retin/o', 19, 700)
b = b.replace(T(64, 360, 'cornea: kerat/o', 19, 700), T(16, 356, 'cornea: kerat/o', 19, 700, a='start'))
b += L(424, 20, 424, 400, w=2, c=GREY)
b += T(610, 24, 'ear: ot/o', 21, 700) + _p('M500 100C450 90 440 170 470 210C480 240 500 268 520 246C530 226 516 214 536 200C560 170 550 104 500 100Z', SKIN, INK, 3) + _p('M530 176H630M530 204H630', 'none', INK, 3) + _p('M630 168L638 212', 'none', RED, 8) + _p('M638 190L660 176L672 196L690 186', 'none', INK, 5) + _p('M712 190A24 24 0 1 1 736 214A14 14 0 1 1 744 190M700 186H714', 'none', SKY, 9)
b += _ld(634, 206, 600, 290) + T(592, 310, 'eardrum: tympan/o', 19, 700) + _ld(666, 178, 660, 110) + T(652, 90, 'three small bones', 18) + _ld(736, 214, 724, 256) + T(716, 270, 'inner ear', 18) + T(610, 352, 'hearing: audi/o', 19, 700) + T(610, 380, 'otitis media: middle ear', 18)
save('mt09-eye', 9, 'Eye and ear', 'Left: an eye, ophthalm/o or ocul/o, with the cornea, kerat/o, in front, the lens, which is cloudy in a cataract, and the retina, retin/o, at the back. Right: an ear, ot/o, with the eardrum, tympan/o, three small bones and the inner ear. Hearing is audi/o. Otitis media is in the middle ear.', b, 418)

# 10 sugar
b = ''
for i, (h, s, n, f, t) in enumerate([('hypoglycaemia', 'too little sugar', 2, SKY, 'shaking, sweating,|confusion'), ('normal', '', 5, MINT, ''), ('hyperglycaemia', 'too much sugar', 13, HOT, 'much urine, much thirst,|much hunger')]):
    x = 20+i*258; b += B(x, 14, 244, 320, SOFT, 14) + T(x+122, 44, h, 23, 700) + B(x+22, 84, 200, 92, PINK, 0, RED, 4) + (T(x+122, 206, s, 20, 700) if s else '')
    b += ''.join(B(x+34+(j*53) % 170, 94+(j*31) % 62, 15, 15, '#fff', 2, INK, 2) for j in range(n)) + (T(x+122, 268, t, 19) if t else '')
b += B(120, 356, 15, 15, '#fff', 2, INK, 2) + T(146, 364, 'sugar in a blood vessel', 20, 700, a='start') + T(600, 364, 'hypO = lOw', 20, 700)
save('mt10-sugar', 10, 'Too little and too much sugar in the blood', 'Three blood vessels with small squares that stand for sugar. Hypoglycaemia: two squares, too little sugar; shaking, sweating, confusion. Normal: five squares. Hyperglycaemia: thirteen squares, too much sugar; much urine, much thirst, much hunger. Remember: hypo is low.', b, 388)

# 10 tumour
_c = lambda x, y, r, f: O(x, y, r, f, INK, 1.5) + O(x, y, r*.35, INK)
b = B(20, 14, 372, 330, SOFT, 14) + B(408, 14, 372, 330, SOFT, 14) + T(206, 42, 'Benign', 25, 700) + T(594, 42, 'Malignant', 25, 700)
import random as _r
_g = _r.Random(4)
b += _e(206, 170, 104, 84, '#fff', NAVY, 6) + ''.join(_c(206+dx*30+(15 if dy % 2 else 0), 170+dy*28, 13, MINT) for dy in range(-2, 3) for dx in range(-2, 3) if ((dx*30+(15 if dy % 2 else 0))/80)**2+(dy*28/64)**2 < 1)
b += ''.join(_c(540+dx*30+_g.randint(-7, 7), 160+dy*29+_g.randint(-7, 7), _g.choice([11, 14, 17]), HOT) for dy in range(-2, 3) for dx in range(-2, 3) if abs(dx)+abs(dy) < 4) + _p('M690 70C664 130 696 190 676 252', 'none', RED, 26) + ''.join(_c(x, y, 9, HOT) for x, y in [(626, 150), (650, 176), (682, 196), (680, 236)]) + L(718, 150, 714, 250, w=4, arr=True)
b += T(206, 292, 'stays in its place, with an edge|not cancer: lipoma, adenoma', 19) + T(560, 306, 'grows into tissue nearby|and can spread: metastasis', 19).replace('x="560"', 'x="556"')
b += T(400, 372, 'Do not decide from the ending: lymphoma and melanoma are cancers.', 19, 700, RED)
save('mt10-tumour', 10, 'Benign and malignant tumours', 'Two pictures of cells. Benign: equal cells inside a clear edge; the tumour stays in its place and is not cancer, for example lipoma and adenoma. Malignant: cells of different size without an edge; they grow into tissue nearby, enter a vessel and can spread, which is metastasis. Do not decide from the ending: lymphoma and melanoma are cancers.', b, 396)

# 11 routes
b = body(400, 14, 1.1, '#e3effc', '#cfe4fb').replace(SKIN, '#dcc3b0')
for a in [(400, 58, 236, 34, 'oral', 'swallowed', 'end'), (392, 62, 236, 96, 'sublingual', 'under the tongue', 'end'), (408, 52, 560, 34, 'inhaled', 'breathed in', 'start'), (346, 130, 236, 158, 'intramuscular, IM', 'into a muscle', 'end'), (464, 170, 560, 158, 'intravenous, IV', 'into a vein', 'start'), (424, 120, 560, 96, 'transdermal', 'patch on the skin', 'start'), (418, 196, 560, 220, 'subcutaneous', 'under the skin', 'start'), (400, 226, 236, 220, 'rectal', 'into the rectum', 'end'), (426, 330, 560, 330, 'topical', 'on the skin', 'start')]: b += _lab(*a)
b += B(412, 108, 24, 22, HOT, 4) + O(424, 119, 3, INK) + T(130, 330, 'enteral:|by way of the gut', 18, 600) + T(130, 384, 'parenteral:|not by the gut', 18, 600)
save('mt11-routes', 11, 'Routes of medicines', 'A body with labels. Oral: swallowed. Sublingual: under the tongue. Inhaled: breathed in. Transdermal: a patch on the skin. Intramuscular, IM: into a muscle. Intravenous, IV: into a vein. Subcutaneous: under the skin. Rectal: into the rectum. Topical: on the skin. Enteral means by way of the gut, and parenteral means not by the gut.', b, 462)

# 11 zero
b = ''
for i, (h, bad, read, good) in enumerate([('Zero BEFORE the point', '.5 mg', '5 mg', '0.5 mg'), ('NO zero AFTER the point', '1.0 mg', '10 mg', '1 mg')]):
    y = 14+i*166; b += B(20, y, 760, 152, SOFT, 14) + T(400, y+26, h, 21, 700) + B(50, y+50, 180, 64, '#fff', 8, RED, 4) + T(140, y+83, bad, 30, 700) + L(244, y+82, 292, y+82, w=4, arr=True) + T(400, y+82, 'can be read as|'+read, 21, 600, RED) + L(500, y+82, 548, y+82, w=4, arr=True) + B(566, y+50, 180, 64, '#fff', 8, '#2e7d5b', 4) + T(656, y+83, good, 30, 700) + T(140, y+132, 'do not write', 18, 600, RED) + T(656, y+132, 'write', 18, 600, '#2e7d5b')
b += T(400, 366, 'Whole numbers keep their zeros: 10 stays 10.', 21, 700)
save('mt11-zero', 11, 'Two rules for zeros', 'Two rows. Row 1: zero before the point. Do not write .5 mg, because it can be read as 5 mg; write 0.5 mg. Row 2: no zero after the point. Do not write 1.0 mg, because it can be read as 10 mg; write 1 mg. Below: whole numbers keep their zeros: 10 stays 10. The numbers are examples of writing and not doses.', b, 390)
