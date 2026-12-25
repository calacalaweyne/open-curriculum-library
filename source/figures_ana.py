"""Original diagrams for ANA101. Loaded by figures.py."""
PINK, BONE, VIO, SKY2 = '#ffd9cc', '#fbf3df', '#6a4bc4', '#a9cff7'
def E(x, y, a, b_, f, s='none', sw=2, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b_}" fill="{f}" stroke="{s}" stroke-width="{sw}"' + (f' transform="rotate({rot} {x} {y})"' if rot else '') + '/>'
def Q(d, f='none', s=INK, w=3, dash=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def lead(x1, y1, x2, y2): return L(x1, y1, x2, y2, c='#47607c', w=1.6) + O(x1, y1, 3.2, '#47607c')
def lab(x1, y1, x2, y2, s, z=15, a='start', w=600): return lead(x1, y1, x2, y2) + T(x2 + (6 if a == 'start' else -6), y2, s, z, w, a=a)

# 1 directions
b = body(400, 38, 1.0)
b += L(400, 60, 400, 440, c=HOT, w=2, dash='6 6') + T(400, 26, 'Midline', 15, 700, HOT)
b += L(110, 230, 110, 80, w=4, arr=True) + L(110, 250, 110, 400, w=4, arr=True) + T(110, 56, 'Superior|toward the head', 15, 700) + T(110, 426, 'Inferior|toward the feet', 15, 700)
b += L(408, 165, 520, 165, c=NAVY, w=4, arr=True) + T(540, 165, 'Lateral: away from the midline', 15, 700, a='start')
b += L(520, 208, 410, 208, c=NAVY, w=4, arr=True) + T(540, 208, 'Medial: toward the midline', 15, 700, a='start')
b += lab(446, 128, 535, 118, 'Proximal: nearer the trunk') + lab(474, 272, 535, 282, 'Distal: further from the trunk')
b += T(262, 300, 'Patient’s|RIGHT', 17, 700, HOT) + T(262, 345, 'on your left', 14, 400) + T(600, 370, 'Patient’s LEFT', 17, 700, HOT) + T(600, 396, 'on your right', 14)
save('an01-directions', 1, 'Words for direction', 'Person facing you, with arrows for superior and inferior, medial and lateral, proximal and distal. The right side of the patient is on your left.', b, 460)

# 1 cavities
b = Q('M345 74a55 55 0 1 1 110 0Q455 118 428 128V150H505Q540 156 540 200V430H260V200Q260 156 295 150H372V128Q345 118 345 74Z', PINK, SKIN, 3)
b += E(400, 66, 42, 34, SKY2, SKY) + T(400, 66, 'Brain', 15, 700)
b += B(391, 122, 18, 296, SUN, 6, '#c79a16', 1.5)
b += Q('M300 168H500V262Q400 208 300 262Z', SKY2, SKY, 2) + E(342, 212, 27, 38, '#dcecff', SKY) + E(462, 208, 25, 36, '#dcecff', SKY) + E(410, 208, 19, 24, HOT) + T(342, 212, 'Lung', 13, 700) + T(462, 208, 'Lung', 13, 700) + T(410, 208, 'Heart', 11, 700)
b += Q('M296 274Q400 220 504 274', 'none', '#b3300d', 7)
b += Q('M300 286Q400 236 500 286V356H300Z', MINT, '#2f8f6d', 2) + E(345, 286, 38, 20, '#8f4a2b') + T(345, 286, 'Liver', 12, 700, '#fff') + E(452, 290, 27, 18, '#f7b89c') + T(452, 290, 'Stomach', 11, 700) + T(400, 332, 'Intestines', 14, 700)
b += Q('M300 362H500L468 418H332Z', SUN, '#c79a16', 2) + T(400, 388, 'Bladder, uterus|or prostate, rectum', 12, 700)
for x, y, y2, s in [(430, 60, 60, 'Cranial cavity'), (408, 140, 112, 'Vertebral cavity|(behind the organs)'), (490, 185, 176, 'Thoracic cavity'), (492, 268, 240, 'Diaphragm'), (490, 340, 320, 'Abdominal cavity'), (476, 388, 388, 'Pelvic cavity')]: b += lab(x, y, 570, y2, s, 15)
b += T(130, 250, 'No wall separates|the abdominal and|pelvic cavities', 15, 600) + L(205, 268, 296, 355, w=2.5, arr=True)
save('an01-cavities', 1, 'Body cavities', 'Front view of the head and trunk with the cranial, vertebral, thoracic, abdominal and pelvic cavities, and the diaphragm between chest and abdomen.', b, 450)

# 1 feedback
b = T(400, 32, 'Negative feedback: the body is too hot', 23, 700); pts = [(400, 100, 'Change', 'Blood becomes warmer', HOT, '#2b0b00'), (640, 195, 'Sensor', 'Skin and brain notice', SUN, INK), (560, 350, 'Control centre', 'Hypothalamus decides', SKY, '#fff'), (240, 350, 'Effectors', 'Sweat glands, skin vessels', NAVY, '#fff'), (160, 195, 'Response', 'Heat leaves the body', MINT, INK)]
for x, y, h, s, f, c in pts: b += B(x-112, y-38, 224, 76, f, 14) + T(x, y-13, h, 19, 700, c) + T(x, y+15, s, 15, 400, c)
b += L(514, 108, 600, 152, w=4, arr=True) + L(634, 235, 602, 305, w=4, arr=True) + L(446, 350, 358, 350, w=4, arr=True) + L(204, 310, 176, 240, w=4, arr=True) + L(200, 155, 284, 112, w=4, arr=True)
b += T(400, 215, 'The response is the|opposite of the change', 18, 700) + T(400, 272, 'so temperature returns to normal', 15)
save('an01-feedback', 1, 'Negative feedback', 'A circle of five steps: change, sensor, control centre, effectors and response. The response removes the change.', b, 420)

# 2 tissues
b = ''
for i, (h, s, f) in enumerate([('Epithelial', 'Covers and lines', SOFT), ('Connective', 'Supports and joins', '#fff3c9'), ('Muscle', 'Contracts', PINK), ('Nervous', 'Carries signals', '#ece4ff')]):
    x, y = 20 + (i % 2)*390, 15 + (i//2)*222; b += B(x, y, 370, 207, f, 14) + T(x+20, y+26, h, 21, 700, a='start') + T(x+350, y+26, s, 15, a='end')
for r in range(3):
    for k in range(8):
        x, y = 48+k*39+(r % 2)*12, 72+r*34; b += B(x, y, 37, 32, SKY2, 5, SKY, 2) + O(x+18, y+16, 6, NAVY)
b += L(44, 178, 372, 178, c=HOT, w=5) + T(205, 200, 'Close cells on a basement membrane', 14, 600)
for k in range(6): b += Q(f'M430 {72+k*21}Q520 {55+k*21} 600 {75+k*21}T762 {68+k*21}', 'none', '#d9a41c', 4)
for x, y in [(480, 92), (565, 128), (660, 88), (725, 145), (500, 165)]: b += E(x, y, 13, 8, NAVY)
b += T(595, 202, 'Few cells, many strong fibres', 14, 600)
for k in range(4):
    y = 290+k*28; b += B(40, y, 330, 22, '#ef8f72', 11)
    for q in range(26): b += L(52+q*12, y+3, 52+q*12, y+19, c='#b64a2b', w=2)
    b += E(90+k*60, y+3, 9, 3, NAVY)
b += T(205, 420, 'Long cells that shorten', 14, 600)
b += Q('M480 340L450 310M480 340L445 350M480 340L460 380M480 340L500 300M480 340L505 378', 'none', VIO, 6) + O(480, 340, 20, VIO) + O(480, 340, 8, '#fff') + Q('M500 340Q600 320 700 342', 'none', VIO, 6) + Q('M700 342L735 318M700 342L742 345M700 342L732 372', 'none', VIO, 5)
b += T(595, 420, 'Cells with long branches', 14, 600)
save('an02-tissues', 2, 'Four types of tissue', 'Epithelial cells packed closely, connective tissue with fibres, striped muscle cells, and a nerve cell with branches.', b, 450)

# 3 skin
b = Q('M20 78Q60 62 100 78T180 78T260 78T340 78T420 78T500 78V120Q460 142 420 120T340 120T260 120T180 120T100 120T20 120Z', '#8d5a3b', '#6e4128', 2)
b += Q('M20 118Q60 96 100 118T180 118T260 118T340 118T420 118T500 118V270H20Z', '#f3b79b', 'none', 0)
b += B(20, 270, 480, 95, '#ffe9a8', 0) + B(20, 365, 480, 60, '#d9705a', 0)
for r in range(3):
    for k in range(12): b += E(40+k*39.5+(r % 2)*12, 288+r*30, 17, 13, '#fff3c9', '#e0b945', 1.5)
for k in range(12): b += L(20+k*42, 367, 20+k*42, 423, c='#b64a2b', w=2)
b += Q('M150 30Q158 120 140 232', 'none', '#3a2417', 6) + E(139, 238, 13, 17, '#6e4128') + E(170, 165, 14, 20, SUN, '#c79a16') + Q('M125 215Q105 180 112 140', 'none', '#b64a2b', 5)
b += Q('M270 70Q276 130 268 190', 'none', SKY, 5) + Q('M268 190c-26 6 -22 26 0 22c24 -4 24 22 0 22c-26 0 -22 22 2 20', 'none', SKY, 6)
b += Q('M20 250Q120 232 210 252T500 246', 'none', '#d11f1f', 6) + Q('M20 260Q120 244 210 262T500 257', 'none', '#2b5fd0', 6) + Q('M340 250Q336 190 346 145', 'none', '#d11f1f', 4) + Q('M358 256Q362 190 350 145', 'none', '#2b5fd0', 4)
b += Q('M430 262Q424 200 440 150M430 215Q412 180 410 150', 'none', VIO, 5) + O(440, 150, 6, VIO) + O(410, 150, 6, VIO)
for y0, y1, s in [(66, 138, 'Epidermis: shield, no vessels'), (140, 270, 'Dermis: strong, with vessels,|nerves, glands and hair roots'), (272, 364, 'Fat layer (subcutaneous):|warmth and cushion'), (366, 425, 'Muscle')]:
    b += L(512, y0+4, 520, y0+4, 520, y1-4, 512, y1-4, w=2.5) + T(532, (y0+y1)/2, s, 16, 600, a='start')
b += T(168, 22, 'Hair', 14, 700, a='start') + T(272, 56, 'Sweat pore', 14, 700) + lab(178, 170, 212, 158, 'Oil|gland', 13) + lab(440, 150, 452, 176, 'Nerve', 13) + T(294, 226, 'Sweat|gland', 13, 700, a='start') + T(384, 200, 'Vessels', 13, 700)
save('an03-skin', 3, 'Section through the skin', 'Epidermis, dermis with hair, glands, vessels and nerves, a fat layer and muscle below.', b, 440)

# 4 long bone
b = Q('M150 175C120 120 60 120 48 165C40 200 50 215 48 235C40 290 110 305 150 262C250 248 550 248 650 262C690 305 760 290 752 235C750 215 760 200 752 165C740 120 680 120 650 175C550 190 250 190 150 175Z', BONE, '#b99a5b', 4)
b += Q('M205 204H595Q612 219 595 234H205Q188 219 205 204Z', SUN, '#c79a16', 2.5)
for x0 in (62, 668):
    for k in range(5):
        for j in range(5): b += O(x0+10+k*15+(j % 2)*6, 160+j*27, 5, '#f2a58c', '#d98468', 1)
b += L(150, 180, 150, 258, c=SKY, w=5) + L(650, 180, 650, 258, c=SKY, w=5)
b += Q('M56 150Q76 116 122 138', 'none', SKY2, 9) + Q('M744 150Q724 116 678 138', 'none', SKY2, 9)
b += T(400, 219, 'Marrow cavity with yellow marrow', 16, 700)
b += T(100, 335, 'Epiphysis (end)', 17, 700) + T(700, 335, 'Epiphysis (end)', 17, 700) + T(400, 335, 'Diaphysis (shaft)', 17, 700) + L(165, 312, 635, 312, w=2.5) + L(165, 304, 165, 320, w=2.5) + L(635, 304, 635, 320, w=2.5) + L(48, 312, 140, 312, w=2.5) + L(660, 312, 752, 312, w=2.5)
b += lab(90, 126, 90, 70, '', 15) + T(90, 48, 'Articular cartilage', 15, 600) + lab(150, 184, 235, 100, 'Growth plate (a line in adults)', 15) + lab(480, 197, 520, 100, 'Compact bone', 15) + lab(560, 250, 560, 285, 'Periosteum', 15) + lab(706, 190, 706, 70, '', 15) + T(690, 48, 'Spongy bone, red marrow', 15, 600)
save('an04-longbone', 4, 'A long bone', 'Long bone cut open, with ends, shaft, growth plates, compact and spongy bone, marrow cavity and periosteum.', b, 365)

# 4 spine
b = ''; reg = [(7, 'Cervical: 7', 'Neck. Turns and holds the head', SKY, 42), (12, 'Thoracic: 12', 'Each carries a pair of ribs', HOT, 54), (5, 'Lumbar: 5', 'Large. Carry most weight', '#2f8f6d', 68)]; y = 22; k = 0
for n, h, s, f, w in reg:
    hh = 13 if n == 7 else 14.5 if n == 12 else 19; y0 = y
    for i in range(n):
        dx = {7: -15, 12: 26, 5: -16}[n]*math.sin(math.pi*(i+.5)/n); x = 245+dx; b += B(x-w/2, y, w, hh-4, f, 4) + Q(f'M{x+w/2:.0f} {y+hh/2-2:.0f}l{18 if n!=12 else 26} {4 if n!=12 else 11}', 'none', f, 5); y += hh; k += 1
    b += L(345, y0+3, 355, y0+3, 355, y-6, 345, y-6, w=2.5) + T(372, (y0+y)/2-10, h, 19, 700, a='start') + T(372, (y0+y)/2+14, s, 15, a='start')
b += Q(f'M212 {y}H290L268 {y+58}H238Z', SUN, '#c79a16', 2) + T(372, y+22, 'Sacrum: 5 joined', 19, 700, a='start') + T(372, y+45, 'Back wall of the pelvis', 15, a='start') + Q(f'M242 {y+62}H265L256 {y+84}Z', VIO) + T(372, y+76, 'Coccyx: about 4 joined', 17, 700, a='start')
b += T(105, 70, 'Protect the neck|after a fall or crash', 15, 600) + T(140, 200, 'FRONT', 15, 700, SKY) + T(325, 200, '', 15) + T(105, 335, 'The spinal cord ends|near lumbar 1 or 2', 15, 600) + L(180, 325, 212, 300, w=2.5, arr=True) + T(660, 225, 'Remember the meals:|breakfast at 7,|lunch at 12,|dinner at 5', 16, 700)
save('an04-spine', 4, 'Regions of the spine', 'Side view with the front of the body on the left. The spine has 7 cervical, 12 thoracic and 5 lumbar vertebrae, the sacrum and the coccyx.', b, 485)

# 5 joints
b = ''; J = [('Ball and socket', 'Shoulder, hip', 'All directions'), ('Hinge', 'Elbow, knee', 'Bend and straighten'), ('Pivot', 'Neck, forearm', 'Turning'), ('Condyloid', 'Wrist', 'Two directions'), ('Saddle', 'Base of the thumb', 'Two directions, wide'), ('Gliding', 'Between wrist bones', 'Small slides')]
for i, (h, s, m_) in enumerate(J):
    x, y = 15+(i % 3)*260, 12+(i//3)*222; b += B(x, y, 250, 212, SOFT if i % 2 == 0 else '#fff3c9', 14) + T(x+125, y+24, h, 19, 700) + T(x+125, y+172, s, 15, 600) + T(x+125, y+194, m_, 14); cx, cy = x+125, y+95; ed = '#b99a5b'
    if i == 0: b += Q(f'M{cx-62} {cy-42}Q{cx-22} {cy-52} {cx-14} {cy-34}Q{cx-36} {cy} {cx-14} {cy+34}Q{cx-22} {cy+52} {cx-62} {cy+42}Z', BONE, ed) + Q(f'M{cx+18} {cy-10}H{cx+80}V{cy+10}H{cx+18}Z', BONE, ed) + O(cx+4, cy, 27, BONE, ed, 3)
    if i == 1: b += Q(f'M{cx-80} {cy-12}H{cx-20}Q{cx-12} {cy-32} {cx+8} {cy-24}Q{cx+28} {cy} {cx+8} {cy+24}Q{cx-12} {cy+32} {cx-20} {cy+12}H{cx-80}Z', BONE, ed) + Q(f'M{cx+8} {cy-44}Q{cx+50} {cy-36} {cx+48} {cy-10}H{cx+82}V{cy+10}H{cx+48}Q{cx+50} {cy+36} {cx+8} {cy+44}Q{cx+38} {cy} {cx+8} {cy-44}Z', BONE, ed) + O(cx, cy, 6, HOT)
    if i == 2: b += E(cx, cy+14, 52, 20, BONE, ed, 3) + E(cx, cy+12, 26, 10, SUN) + B(cx-15, cy-46, 30, 62, BONE, 10, ed, 3) + Q(f'M{cx-46} {cy-28}Q{cx} {cy-56} {cx+46} {cy-28}', 'none', HOT, 4) + L(cx+40, cy-32, cx+50, cy-24, c=HOT, w=4, arr=True)
    if i == 3: b += Q(f'M{cx-80} {cy-16}H{cx-20}Q{cx+4} {cy-34} {cx+4} {cy}Q{cx+4} {cy+34} {cx-20} {cy+16}H{cx-80}Z', BONE, ed) + Q(f'M{cx+2} {cy-34}Q{cx+30} {cy-30} {cx+38} {cy-16}H{cx+82}V{cy+16}H{cx+38}Q{cx+30} {cy+30} {cx+2} {cy+34}Q{cx+18} {cy} {cx+2} {cy-34}Z', BONE, ed)
    if i == 4: b += Q(f'M{cx-46} {cy+6}Q{cx} {cy+36} {cx+46} {cy+6}V{cy+44}H{cx-46}Z', BONE, ed) + Q(f'M{cx-22} {cy-48}H{cx+22}V{cy-16}Q{cx+30} {cy+14} {cx} {cy+18}Q{cx-30} {cy+14} {cx-22} {cy-16}Z', BONE, ed) + L(cx-58, cy-22, cx-40, cy-22, c=HOT, w=4) + L(cx+40, cy-22, cx+58, cy-22, c=HOT, w=4, arr=True)
    if i == 5: b += B(cx-52, cy-38, 104, 34, BONE, 12, ed, 3) + B(cx-40, cy+4, 104, 34, BONE, 12, ed, 3) + L(cx+66, cy-20, cx+90, cy-20, c=HOT, w=4, arr=True) + L(cx-54, cy+20, cx-78, cy+20, c=HOT, w=4, arr=True)
save('an05-joints', 5, 'Six types of synovial joint', 'Simple drawings of ball and socket, hinge, pivot, condyloid, saddle and gliding joints with an example and the movement of each.', b, 450)

# 6 contraction
b = ''
for y, h, half, s in [(120, 'Relaxed', 250, 'Calcium is stored. The heads are not attached.'), (330, 'Contracted', 175, 'Calcium is free. The heads pull, and the thin filaments slide in.')]:
    b += T(400, y-88, h, 21, 700); 
    for sx in (-1, 1):
        zx = 400+sx*half; b += L(zx, y-58, zx, y+58, c=NAVY, w=9)
        for q in (-42, -14, 14, 42): b += L(zx, y+q, zx-sx*165, y+q, c=SKY, w=7)
    for q in (-28, 0, 28):
        b += L(400-135, y+q, 400+135, y+q, c=HOT, w=11)
        for z_ in range(6):
            for sx in (-1, 1): X = 400+sx*(40+z_*17); b += L(X, y+q, X+sx*6, y+q-9, c=HOT, w=4) + L(X, y+q, X+sx*6, y+q+9, c=HOT, w=4)
    b += T(400, y+82, s, 16, 600)
b += lab(170, 78, 90, 60, '', 15) + T(78, 42, 'Thin filament|(actin)', 15, 700) + lab(520, 120, 700, 78, '', 15) + T(715, 60, 'Thick filament|(myosin)', 15, 700) + T(82, 330, 'The filaments keep|their length.|The unit becomes|shorter.', 15, 600)
save('an06-contraction', 6, 'How a muscle shortens', 'A relaxed and a contracted sarcomere. Thin filaments slide between thick filaments, and the end lines move closer.', b, 435)

# 6 injection sites
b = ''
for i, h in enumerate(['Deltoid', 'Vastus lateralis', 'Ventrogluteal']): b += B(10+i*262, 10, 254, 430, SOFT, 14) + T(137+i*262, 36, h, 20, 700)
b += Q('M40 110Q70 72 130 74Q190 78 200 140L196 330H118L112 208Q92 200 40 206Z', SKIN, 'none', 0) + Q('M112 98Q160 78 190 130Q196 180 160 236Q124 180 112 98Z', '#c98d66', '#7b4d2c', 2)
b += B(118, 76, 64, 13, BONE, 6, '#b99a5b', 2) + T(150, 60, 'Acromion', 14, 700) + E(156, 142, 22, 15, SUN, HOT, 4) + L(112, 204, 206, 204, c=NAVY, w=2.5, dash='7 6') + T(56, 230, 'Level of|the armpit', 13, 600)
b += T(137, 372, '2 to 3 finger widths|below the acromion', 15, 600) + T(137, 418, 'Avoid: shoulder joint, nerves', 13)
b += Q('M330 70Q400 56 462 74L446 330Q400 344 356 330Z', SKIN, 'none', 0) + L(334, 145, 462, 145, c=NAVY, w=2.5, dash='7 6') + L(342, 232, 456, 232, c=NAVY, w=2.5, dash='7 6') + E(432, 188, 18, 34, SUN, HOT, 4) + Q('M372 78Q364 180 380 320', 'none', '#d11f1f', 5) + T(400, 58, 'Hip', 14, 700) + T(400, 322, 'Knee', 14, 700, '#fff') + T(300, 190, 'Middle|third', 14, 700)
b += T(399, 372, 'Middle third,|outer front of the thigh', 15, 600) + T(399, 418, 'Avoid: vessels on the inner side', 13)
b += Q('M590 90Q650 60 734 82Q770 150 756 330H600Q574 200 590 90Z', SKIN, 'none', 0) + Q('M612 128Q664 82 738 122', 'none', BONE, 12) + O(672, 268, 15, BONE, '#b99a5b', 3) + O(618, 134, 9, BONE, '#b99a5b', 3)
b += L(672, 262, 622, 146, c=NAVY, w=9) + L(672, 262, 700, 128, c=NAVY, w=9) + E(664, 172, 17, 20, SUN, HOT, 4) + lab(618, 134, 604, 72, '', 13) + T(612, 62, 'Front of hip bone', 13, 700) + T(716, 92, 'Crest', 13, 700) + T(674, 302, 'Side hip point|(heel of hand here)', 13, 700, '#fff')
b += T(661, 372, 'In the V between index|and middle finger', 15, 600) + T(661, 418, 'Few large nerves or vessels', 13)
save('an06-injection', 6, 'Landmarks of three injection sites', 'Deltoid below the acromion and above the armpit line, middle third of the outer front thigh, and the ventrogluteal site in the V between two fingers.', b, 450)

# 7 neuron
b = ''
for d in ['M130 200Q90 150 45 140M90 160Q75 120 80 95', 'M130 215Q80 215 30 225M75 217Q50 245 38 265', 'M140 235Q105 280 75 320M108 275Q110 310 125 335', 'M145 180Q140 130 160 80M148 140Q175 115 200 105']: b += Q(d, 'none', VIO, 8)
b += O(160, 208, 48, VIO) + O(160, 208, 18, '#fff') + O(160, 208, 7, VIO) + L(205, 208, 660, 208, c=VIO, w=9)
for k in range(5): b += B(250+k*80, 188, 66, 40, SUN, 18, '#c79a16', 2)
for dy in (-62, -22, 22, 62): b += Q(f'M660 208Q700 {208+dy*.6:.0f} 728 {208+dy}', 'none', VIO, 6) + O(735, 208+dy, 10, HOT)
b += lab(48, 142, 60, 48, '', 16) + T(12, 30, 'Dendrites receive', 17, 700, a='start') + lab(172, 236, 220, 330, '', 16) + T(225, 350, 'Cell body with nucleus', 17, 700) + lab(363, 190, 363, 120, '', 16) + T(363, 100, 'Myelin sheath', 17, 700) + lab(483, 208, 483, 290, '', 16) + T(483, 310, 'Node (gap)', 17, 700) + lab(735, 262, 690, 345, '', 16) + T(680, 365, 'Terminals release|the message', 17, 700) + L(440, 150, 660, 150, c=HOT, w=5, arr=True) + T(545, 128, 'Direction of the signal', 16, 700, '#b3300d')
save('an07-neuron', 7, 'A neuron', 'Nerve cell with dendrites, cell body, axon with myelin and nodes, and terminals. The signal travels from the cell body to the terminals.', b, 400)

# 7 action potential
X = lambda t: 110+t*110; Y = lambda v: 330-(v+90)*2.05
b = L(110, 60, 110, 372, w=3) + L(110, 372, 700, 372, w=3) + T(405, 398, 'Time: a few thousandths of a second', 16, 600) + T(52, 40, 'Charge|inside (mV)', 14, 700)
for v in (30, 0, -55, -70): b += T(100, Y(v), f'{"+" if v > 0 else "−" if v < 0 else ""}{abs(v)}', 15, 600, a='end') + L(110, Y(v), 700, Y(v), c='#c9d6e4', w=1.5, dash='5 6' if v != -55 else '')
b += L(110, Y(-55), 700, Y(-55), c=HOT, w=2.5, dash='9 6') + T(695, Y(-55)-13, 'Threshold', 15, 700, '#b3300d', a='end')
b += Q(f'M{X(0)} {Y(-70)}H{X(1)}Q{X(1.25)} {Y(-68):.0f} {X(1.4):.0f} {Y(-55):.0f}C{X(1.62):.0f} {Y(-40):.0f} {X(1.72):.0f} {Y(30):.0f} {X(1.95):.0f} {Y(30):.0f}C{X(2.2):.0f} {Y(30):.0f} {X(2.35):.0f} {Y(-60):.0f} {X(2.7):.0f} {Y(-82):.0f}Q{X(3.0):.0f} {Y(-88):.0f} {X(3.6):.0f} {Y(-70):.0f}H{X(5.2):.0f}', 'none', SKY, 7)
b += T(X(.5), Y(-70)+20, '1. Rest', 16, 700) + T(X(1.12), Y(-5), '2. Sodium|goes in', 17, 700, a='middle') + T(X(2.95), Y(-5), '3. Potassium|goes out', 17, 700) + T(X(3.2), Y(-88)+18, '4. Short rest', 16, 700) + T(X(4.6), Y(-70)+20, '5. Pump keeps order', 16, 700)
save('an07-potential', 7, 'An action potential', 'Graph of the charge inside a nerve fibre: rest at minus 70 millivolts, a fast rise to plus 30 when sodium enters, a fall when potassium leaves, a short dip and return to rest.', b, 420)

# 8 brain
b = Q('M300 70C230 60 150 105 140 185C130 235 160 262 205 266C260 268 300 250 330 205C350 160 345 100 300 70Z', SKY, '#fff', 4)
b += Q('M300 70C345 100 350 160 330 205C370 220 430 220 470 200C490 150 470 95 420 74C380 58 335 58 300 70Z', SUN, '#fff', 4)
b += Q('M420 74C500 95 560 150 560 215C560 250 530 268 500 268C490 245 482 222 470 200C490 150 470 95 420 74Z', MINT, '#fff', 4)
b += Q('M205 266C260 268 300 250 330 205C370 220 430 220 470 200C482 222 490 245 500 268C450 300 380 318 310 318C250 318 205 300 205 266Z', HOT, '#fff', 4)
b += Q('M455 300C500 276 560 285 566 325C566 362 510 378 462 362C440 350 436 316 455 300Z', '#b9a5f0', VIO, 3)
for k in range(4): b += Q(f'M{462+k*3} {312+k*13}Q510 {298+k*15} 556 {318+k*10}', 'none', VIO, 2)
b += Q('M385 312Q440 306 446 330Q452 365 430 385L424 440H388Q394 390 380 360Q368 335 385 312Z', '#7fa8d6', NAVY, 3)
b += T(235, 170, 'Frontal lobe', 18, 700, '#fff') + T(403, 140, 'Parietal|lobe', 18, 700) + T(520, 195, 'Occipital|lobe', 16, 700) + T(340, 272, 'Temporal lobe', 18, 700)
b += O(205, 232, 9, '#fff', INK, 2) + lead(205, 232, 118, 300) + T(20, 322, 'Broca’s area:|forms speech', 15, 700, a='start') + O(425, 238, 9, '#fff', INK, 2) + lead(425, 238, 585, 252) + T(592, 262, 'Wernicke’s area:|understands speech', 15, 700, a='start')
b += T(20, 60, 'Movement,|planning,|behaviour', 15, a='start') + T(480, 46, 'Touch and position', 15, a='start') + T(592, 150, 'Sight', 15, a='start') + T(145, 385, 'Hearing and|memory', 15) + L(190, 365, 262, 318, c='#47607c', w=1.6)
b += lab(560, 335, 592, 335, 'Cerebellum: balance|and smooth movement') + lab(436, 405, 592, 405, 'Brainstem: breathing|and heart beat')
save('an08-brain', 8, 'The brain from the left side', 'Four lobes, the cerebellum and the brainstem, with the work of each and two speech areas. The front of the head is on the left.', b, 450)

# 8 reflex
b = Q('M560 95C500 60 470 120 480 190C470 270 500 330 560 300C590 285 610 285 640 300C700 330 730 270 720 190C730 120 700 60 640 95C610 110 590 110 560 95Z', SOFT, SKY, 4) + Q('M545 130Q575 150 600 175Q625 150 655 130Q680 125 678 150Q650 175 635 195Q650 225 685 250Q680 280 655 270Q620 240 600 218Q580 240 545 270Q520 280 515 250Q550 225 565 195Q550 175 522 150Q520 125 545 130Z', '#9db4cf', NAVY, 2)
b += T(600, 40, 'Spinal cord (section)', 18, 700) + T(600, 330, 'Front', 15, 600) + T(600, 75, 'Back', 15, 600)
b += Q('M60 330Q110 280 160 300L190 330', 'none', SKIN, 34) + T(95, 385, 'Hand on a hot pot', 16, 700) + Q('M35 360H150L140 410H45Z', '#6b7c90', 'none', 0) if False else ''
b += B(30, 300, 150, 62, '#b64a2b', 12) + T(105, 331, '1. Receptor|Hot pot, skin', 16, 700, '#fff')
b += Q('M180 315C300 290 330 130 430 118Q490 112 540 142', 'none', SKY, 7) + O(425, 118, 15, SKY) + T(270, 118, '2. Sensory neuron:|message in', 16, 700)
b += O(558, 160, 10, HOT) + Q('M558 160Q590 200 560 238', 'none', HOT, 6) + O(556, 244, 12, VIO) + lead(572, 200, 700, 358) + T(705, 378, '3. The cord|connects', 16, 700)
b += Q('M556 244C470 330 330 330 330 400', 'none', VIO, 7) + T(455, 385, '4. Motor neuron:|order out', 16, 700, a='start') + B(225, 385, 210, 58, NAVY, 12) + T(330, 414, '5. Effector|Muscle pulls hand away', 16, 700, '#fff')
save('an08-reflex', 8, 'A reflex arc', 'Five steps: receptor in the skin, sensory neuron into the back of the cord, connection in the cord, motor neuron out at the front, and muscle.', b, 460)

# 9 autonomic
b = B(10, 10, 375, 430, '#ffe6dd', 16) + B(415, 10, 375, 430, '#dff3ea', 16) + T(197, 42, 'Sympathetic', 24, 700) + T(197, 68, 'Fight or flight', 16) + T(603, 42, 'Parasympathetic', 24, 700) + T(603, 68, 'Rest and digest', 16)
rows = [('Pupil', 'Wider', 'Narrower'), ('Heart', 'Faster', 'Slower'), ('Airways', 'Wider', 'Narrower'), ('Gut', 'Slower', 'More active'), ('Bladder', 'Holds urine', 'Empties'), ('Sweat', 'More', 'No effect')]
for i, (o, s, p_) in enumerate(rows):
    y = 118+i*50; b += T(175, y, s, 18, 600) + T(630, y, p_, 18, 600) + B(325, y-19, 150, 38, NAVY, 19) + T(400, y, o, 17, 700, '#fff') + L(320, y, 250, y, c=HOT, w=3, arr=True) + L(480, y, 550, y, c='#2f8f6d', w=3, arr=True)
b += T(197, 415, 'From the cord: T1 to L2', 15, 600) + T(603, 415, 'From the brainstem and sacral cord', 15, 600)
save('an09-autonomic', 9, 'Two autonomic divisions', 'Table picture of six organs with the sympathetic effect on the left and the parasympathetic effect on the right.', b, 450)

# 10 eye
b = O(330, 225, 165, '#fff', '#8fa3b8', 9) + O(330, 225, 152, '#eaf4ff', HOT, 7)
b += Q('M192 135Q105 225 192 315', '#d8ecff', SKY, 6) + Q('M205 128L226 188', 'none', '#7b4d2c', 13) + Q('M205 322L226 262', 'none', '#7b4d2c', 13) + E(243, 225, 21, 46, SUN, '#c79a16', 3)
b += Q('M480 262L575 312L562 340L464 296Z', SUN, '#c79a16', 3) + O(482, 222, 8, HOT)
b += L(30, 160, 160, 190, 243, 208, 478, 224, c='#e08a00', w=3, dash='8 5') + L(30, 290, 160, 260, 243, 242, 478, 224, c='#e08a00', w=3, dash='8 5') + T(48, 225, 'Light', 17, 700)
for x, y, x2, y2, s in [(148, 200, 100, 70, 'Cornea'), (212, 145, 215, 32, 'Iris'), (243, 185, 345, 30, 'Lens')]: b += lead(x, y, x2, y2) + T(x2, y2-14, s, 16, 700)
b += lead(218, 225, 120, 390) + T(120, 408, 'Pupil', 16, 700) + T(355, 290, 'Vitreous body', 15, 600)
b += lab(452, 130, 560, 90, 'Retina: rods and cones', 16) + lab(490, 222, 560, 185, 'Macula: sharpest sight', 16) + lab(540, 312, 610, 300, 'Optic nerve', 16) + lab(330, 390, 430, 425, 'Sclera (white wall)', 16)
save('an10-eye', 10, 'The eye', 'Section of the eye: cornea, iris, pupil, lens, vitreous body, retina, macula, optic nerve and sclera. Light is focused on the retina.', b, 445)

# 10 ear
b = B(10, 48, 270, 330, PINK, 14) + B(285, 48, 185, 330, SOFT, 14) + B(475, 48, 315, 330, '#ece4ff', 14) + T(145, 28, 'Outer ear', 19, 700) + T(377, 28, 'Middle ear', 19, 700) + T(632, 28, 'Inner ear', 19, 700)
b += Q('M118 90C50 84 26 150 44 215C54 260 60 318 100 316C130 312 118 270 130 250', '#c98d66', '#7b4d2c', 4) + Q('M112 120C80 120 66 160 76 200', 'none', '#7b4d2c', 4) + Q('M118 208H285M118 246H285', 'none', '#7b4d2c', 6) + T(203, 227, 'Ear canal', 14, 700)
b += L(290, 198, 290, 258, c=HOT, w=9) + T(312, 290, 'Eardrum', 15, 700) + L(312, 278, 294, 256, c='#47607c', w=1.6)
b += Q('M294 226L322 178', 'none', '#b99a5b', 11) + O(326, 172, 12, '#b99a5b') + Q('M334 180L372 208', 'none', '#b99a5b', 11) + Q('M376 210L440 196V248L376 218Z', 'none', '#b99a5b', 7) + T(377, 130, 'Three small bones', 15, 700) + L(358, 142, 334, 164, c='#47607c', w=1.6)
b += Q('M392 262Q402 330 350 372', 'none', '#e79b7d', 16) + T(420, 322, 'Tube to|the throat', 14, 700)
b += E(500, 222, 28, 32, VIO) + O(520, 160, 34, 'none', VIO, 10) + O(560, 138, 30, 'none', VIO, 10) + E(566, 184, 34, 16, 'none', VIO, 10)
b += Q('M520 240Q560 268 610 252Q660 234 648 284Q632 326 584 312Q552 294 584 274Q612 266 616 286', 'none', HOT, 15)
b += T(690, 130, 'Semicircular|canals: balance', 15, 700) + T(700, 330, 'Cochlea: hearing', 15, 700) + Q('M600 196Q680 200 775 190M650 256Q700 236 775 206', 'none', SUN, 8) + T(735, 172, 'Nerve', 14, 700)
b += L(20, 402, 780, 402, c=NAVY, w=3, arr=True) + T(400, 424, 'Sound travels as air movement, then as bone movement, then as fluid movement and nerve signals', 14.5, 600)
save('an10-ear', 10, 'The ear', 'Outer ear with canal, middle ear with three small bones and a tube to the throat, inner ear with semicircular canals, cochlea and nerve.', b, 445)

# 11 axis
b = ''
for y, h, s, f, c in [(62, 'Hypothalamus', 'releases TRH', NAVY, '#fff'), (182, 'Anterior pituitary', 'releases TSH', SKY, '#fff'), (302, 'Thyroid', 'releases T4 and T3', HOT, '#2b0b00')]: b += B(250, y-38, 260, 76, f, 16) + T(380, y-12, h, 20, 700, c) + T(380, y+15, s, 16, 400, c)
b += L(380, 104, 380, 136, w=5, arr=True) + L(380, 224, 380, 256, w=5, arr=True) + L(380, 344, 380, 374, w=5, arr=True) + B(180, 384, 400, 52, MINT, 26) + T(380, 410, 'All body cells: energy, heat, growth, brain', 16, 700)
b += L(514, 302, 640, 302, 640, 62, 522, 62, c='#b3300d', w=4, arr=True, dash='10 6') + L(640, 182, 522, 182, c='#b3300d', w=4, arr=True, dash='10 6') + T(652, 160, 'Enough T4|and T3 tells|them to stop', 16, 700, '#b3300d', a='start')
b += B(12, 90, 205, 86, SOFT, 12) + T(114, 133, 'Weak thyroid|TSH high, T4 low', 16, 700) + B(12, 200, 205, 86, SOFT, 12) + T(114, 243, 'Overactive thyroid|TSH low, T4 high', 16, 700)
save('an11-axis', 11, 'Control of the thyroid', 'Hypothalamus, pituitary and thyroid release hormones in a chain. Enough thyroid hormone stops the first two steps.', b, 450)

# 12 glucose
b = B(280, 185, 240, 76, MINT, 38) + T(400, 210, 'Normal blood glucose', 18, 700) + T(400, 236, 'fasting, about 4 to 6 mmol/L', 14)
up = [(130, 70, 'After a meal', 'glucose rises', HOT, '#2b0b00'), (400, 70, 'Beta cells', 'release INSULIN', SKY, '#fff'), (665, 70, 'Muscle, fat, liver', 'take in and store glucose', SOFT, INK)]; dn = [(665, 375, 'Between meals', 'glucose falls', SUN, INK), (400, 375, 'Alpha cells', 'release GLUCAGON', NAVY, '#fff'), (130, 375, 'Liver', 'releases glucose', SOFT, INK)]
for g in (up, dn):
    for x, y, h, s, f, c in g: b += B(x-115, y-40, 230, 80, f, 14) + T(x, y-13, h, 19, 700, c) + T(x, y+15, s, 16, 400, c)
b += L(248, 70, 278, 70, w=4, arr=True) + L(518, 70, 543, 70, w=4, arr=True) + L(665, 112, 665, 222, 530, 222, w=4, arr=True) + T(690, 165, 'falls to|normal', 15, 700, a='start') + L(547, 375, 522, 375, w=4, arr=True) + L(282, 375, 252, 375, w=4, arr=True) + L(130, 333, 130, 224, 270, 224, w=4, arr=True) + T(108, 285, 'rises to|normal', 15, 700, a='end')
save('an12-glucose', 12, 'Control of blood glucose', 'After a meal insulin lowers glucose. Between meals glucagon makes the liver release glucose, so it rises again.', b, 445)

# 13 together
b = T(400, 30, 'After sudden blood loss', 23, 700) + L(60, 392, 770, 392, w=4, arr=True)
for i, s in enumerate(['Seconds', 'Minutes', 'Hours', 'Days']): b += L(75+i*172, 384, 75+i*172, 400, w=3) + T(161+i*172, 420, s, 17, 700)
for x, w_, y, h, s, f, c in [(75, 330, 62, 'Nerves: sympathetic division', 'Heart faster, skin vessels narrow', HOT, '#2b0b00'), (110, 330, 126, 'Adrenaline', 'Heart, breathing, glucose', SUN, INK), (235, 300, 190, 'Renin and angiotensin II', 'Vessels narrow', SKY, '#fff'), (300, 300, 254, 'ADH and aldosterone', 'Kidneys save water and salt', NAVY, '#fff'), (505, 260, 318, 'Erythropoietin', 'Marrow makes red cells', '#2f8f6d', '#fff')]: b += B(x, y, w_, 54, f, 12) + T(x+w_/2, y+17, h, 16, 700, c) + T(x+w_/2, y+38, s, 14.5, 400, c)
b += T(620, 95, 'Nerves act first.|Hormones keep the work going.', 17, 700)
save('an13-together', 13, 'Nerves and hormones over time', 'Timeline after blood loss: sympathetic nerves and adrenaline in seconds, renin and angiotensin in minutes, ADH and aldosterone in hours, erythropoietin over days.', b, 440)
