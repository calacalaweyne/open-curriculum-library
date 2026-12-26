"""Original diagrams for NUR102. Loaded by figures.py."""
import math as _m
GRN, RED, BRN = '#2f8f6d', '#b3300d', '#8f4a0b'
def eyeb(x, y): return O(x, y, 4.5, INK)
def box(x, y, w, h, t, s='', f=SOFT, c=INK, z=17): return B(x, y, w, h, f, 12) + T(x+w/2, y+(30 if s else h/2+6), t, z, 700, c) + (T(x+w/2, y+h/2+16, s, 14, 400, c) if s else '')

# 2 journey
b = T(400, 32, 'The patient’s journey: danger lies at each border', 22, 700)
for i, (h, s, f, c) in enumerate([('Home', 'Family, work,|own medicines', SUN, INK), ('Admission', 'Look first|Two identifiers|Allergies', SKY2, INK), ('Ward', 'Care each day|Plan for home|begins now', MINT, INK), ('Transfer', 'SBAR at the bed|Notes and oxygen|go along', '#dcd2ff', INK), ('Discharge', 'Teach-back|Danger signs|Next visit', '#ffb08f', INK)]):
    x = 14+i*157; b += B(x, 90, 144, 170, f, 16) + T(x+72, 124, h, 19, 700, c) + T(x+72, 190, s, 15, 400, c, lh=1.35)
    if i < 4: b += L(x+96, 280, x+206, 280, w=4, c=RED, arr=True)
b += L(714, 330, 90, 330, w=4, c=NAVY, arr=True) + T(400, 356, 'and home again, with five answers', 17, 600) + T(400, 306, 'Handover', 15, 700, RED)
save('nu02-journey', 2, 'From home to hospital and back', 'Five boxes: home, admission, ward, transfer and discharge. At each border there is a handover. The patient goes home with five answers.', b, 374)

# 3 checks
b = T(400, 32, 'Read the label three times', 23, 700)
for i, (h, s, f) in enumerate([('1. Take', 'from the shelf', SKY2), ('2. Prepare', 'one patient at a time', SUN), ('3. At the bed', 'before it is given', MINT)]):
    x = 20+i*260; b += B(x, 56, 240, 200, f, 18) + T(x+120, 90, h, 21, 700) + T(x+120, 236, s, 16, 600)
b += ''.join(P(f'M{264+k*260} 142l24 14l-24 14z', RED) for k in range(2)) + B(80, 118, 120, 92, '#fff', 6, INK, 2.5) + B(92, 132, 96, 26, '#cfe4fb', 3) + T(140, 151, 'NAME 5 mg', 13, 700) + T(140, 184, 'EXP 06/2028', 13, 600)
b += P('M355 128h90l-12 78h-66z', '#fff') + Q('M355 128h90l-12 78h-66z', 'none', INK, 2.5) + E(385, 192, 13, 8, HOT, INK, 1.5) + E(415, 188, 13, 8, HOT, INK, 1.5)
b += B(568, 170, 180, 14, NAVY, 4) + B(568, 128, 10, 66, NAVY, 3) + O(604, 148, 16, SKIN) + eyeb(609, 146) + B(622, 146, 112, 24, SKY, 10) + B(700, 138, 26, 12, '#fff', 2, INK, 1.5)
for i, s in enumerate(['Patient', 'Medicine', 'Dose', 'Route', 'Time', 'Reason', 'Record', 'Response']): x = 22+i*95.5; b += B(x, 282, 89, 40, NAVY, 20) + T(x+44.5, 308, s, 14, 700, '#fff')
b += T(400, 354, 'The patient’s doubt is a check too: stop and look again', 17, 600, RED)
save('nu03-checks', 3, 'Three readings and eight rights', 'The label is read when the box is taken, when the dose is prepared, and at the bed. Below are eight rights: patient, medicine, dose, route, time, reason, record and response.', b, 372)

# 4 formula
b = T(400, 32, 'One formula for tablets, liquids and injections', 22, 700)
b += box(30, 60, 190, 84, 'Want', 'the order', SUN) + T(247, 114, '÷', 34, 700) + box(274, 60, 190, 84, 'Have', 'one tablet or ampoule', SKY2) + T(491, 114, '×', 34, 700) + box(518, 60, 250, 84, 'Volume', 'mL or number that you have', MINT)
b += T(60, 190, 'Example', 18, 700, a='start') + T(60, 220, 'Want 160 mg.  Have 200 mg in 5 mL.', 17, 400, a='start') + T(60, 252, 'Estimate: a little less than 5 mL.', 17, 600, GRN, a='start')
b += T(60, 292, '160 ÷ 200 × 5 = 4 mL', 25, 700, a='start') + T(60, 330, 'Compare: 4 is a little less than 5. It fits.', 17, 600, GRN, a='start')
b += B(600, 180, 90, 160, '#fff', 10, INK, 3) + B(622, 164, 46, 18, NAVY, 4) + f'<path d="M602 236h86v92q0 10 -10 10h-66q-10 0 -10 -10z" fill="{HOT}" fill-opacity=".55"/>' + L(600, 216, 700, 216, w=2.5, dash='6 4') + T(708, 221, '5 mL', 15, 600, a='start') + L(600, 236, 700, 236, w=3, c=RED) + T(708, 246, '4 mL', 16, 700, RED, a='start')
save('nu04-formula', 4, 'Dose formula', 'Amount to give equals dose wanted, divided by dose in stock, times volume of stock. Example: 160 divided by 200 times 5 is 4 mL.', b, 360)

# 4 syringe
b = T(400, 32, 'Read the ring near the needle', 23, 700)
b += L(30, 170, 130, 170, w=4, c='#7a8aa0') + P('M130 156l34 -8v44l-34 -8z', SKY) + B(164, 120, 400, 100, '#fff', 8, INK, 3) + B(166, 122, 196, 96, '#cfe4fb', 4)
b += B(362, 122, 12, 96, INK, 2) + B(374, 130, 22, 80, '#5a6b80', 2) + B(396, 122, 12, 96, INK, 2) + B(408, 158, 250, 24, '#b9c8da', 4) + B(658, 116, 16, 108, '#b9c8da', 5) + B(556, 104, 12, 132, INK, 4)
for k in range(21):
    x = 184+k*17.8; b += L(x, 120, x, 120+(30 if k % 10 == 0 else 22 if k % 5 == 0 else 14), w=2)
for k in range(3): b += T(184+k*178, 112, f'{k} mL', 15, 700)
b += L(362, 278, 362, 226, w=4, c=GRN, arr=True) + T(362, 302, 'Read here: 1.0 mL', 18, 700, GRN) + L(470, 278, 404, 226, w=3, c=RED, arr=True) + T(560, 290, 'Not here', 16, 600, RED)
b += T(400, 344, '10 spaces between 1 and 2, so one small line is 0.1 mL', 17, 600)
save('nu04-syringe', 4, 'Reading a syringe', 'A 2 mL syringe. The ring of the plunger near the needle stands at 1.0 mL. The ring at the back is not read. One small line is 0.1 mL.', b, 362)

# 5 eye
b = T(400, 32, 'One drop into the pocket', 23, 700)
b += P('M110 230Q290 90 480 230Q290 330 110 230Z', '#fff') + Q('M110 230Q290 90 480 230', 'none', INK, 5) + O(270, 208, 44, '#7c5a3a') + O(270, 204, 20, INK) + O(278, 196, 6, '#fff')
b += P('M110 230Q290 330 480 230Q400 384 290 388Q180 380 110 230Z', '#d99c78') + P('M165 268Q290 332 425 268Q290 350 165 268Z', HOT) + O(480, 230, 9, HOT)
b += B(372, 54, 56, 50, '#fff', 10, INK, 3) + P('M388 104h24l-8 22h-8z', SKY) + L(400, 132, 400, 236, w=2.5, c=SKY, dash='4 7') + P('M400 238q-11 20 0 28q11 -8 0 -28z', SKY)
b += L(272, 366, 272, 412, w=6, c=NAVY, arr=True) + T(272, 440, 'Pull the lower lid down', 17, 600)
for x1, y1, y2, s in [(428, 80, 80, 'Bottle 1 to 2 cm away,|never touching'), (410, 254, 180, 'Drop into the pocket'), (486, 230, 270, 'Then press here for|one minute, eye closed'), (240, 160, 350, 'Patient looks up')]: b += (L(x1, y1, 560, y2, w=2, c='#7a8aa0') + T(570, y2+5, s, 16, 600, a='start')) if s != 'Patient looks up' else T(570, y2+5, s, 16, 600, a='start')
save('nu05-eye', 5, 'Eye drops', 'The lower lid is pulled down. One drop falls into the pocket from 1 to 2 cm above, without touching. Then the inner corner is pressed for one minute.', b, 458)

# 5 spacer
b = T(400, 32, 'Shake, press once, breathe in slowly', 23, 700)
b += O(150, 200, 78, SKIN) + eyeb(178, 178) + Q('M200 226q14 4 22 0', 'none', INK, 3) + P('M224 190l16 12l-16 8z', SKIN) + P('M95 262q55 40 110 0l20 110h-150z', SKY)
b += P('M224 214l34 -8v36l-34 -8z', NAVY) + B(256, 176, 250, 96, '#eaf4ff', 34, INK, 3)
import random as _r; _q = _r.Random(3)
for k in range(60): b += O(_q.uniform(280, 490), _q.uniform(190, 258), _q.uniform(2, 4), SKY)
b += B(504, 196, 44, 56, SKY, 6) + B(540, 120, 44, 132, NAVY, 8) + B(546, 84, 32, 44, '#c9d3e0', 6, INK, 2) + L(562, 52, 562, 80, w=6, c=HOT, arr=True) + T(590, 66, 'Press once', 17, 700, a='start')
b += L(470, 296, 290, 296, w=5, c=GRN, arr=True) + T(380, 322, 'Slow breath in, hold 10 seconds', 16, 600, GRN) + T(380, 158, 'The spacer holds the spray', 16, 600)
b += T(694, 220, 'No spacer?|A clean 500 mL bottle|with a tight hole|can serve', 15, 600)
save('nu05-spacer', 5, 'Inhaler with a spacer', 'A person has the lips around a spacer. The inhaler is pressed once, the spray stays in the spacer, and the person breathes in slowly and holds for ten seconds.', b, 384)

# 6 angles
b = T(400, 30, 'The angle decides where the medicine goes', 22, 700)
b += B(20, 200, 760, 32, '#e8b897', 0) + B(20, 232, 760, 78, '#ffe9a8', 0) + B(20, 310, 760, 90, '#d98067', 0)
for y, s in [(221, 'Skin'), (276, 'Fat'), (360, 'Muscle')]: b += T(34, y, s, 16, 700, a='start')
def syr(tx, ty, a, l):   # tip at tx, ty; a = angle to the skin
    r = _m.radians(a); dx, dy = _m.cos(r), -_m.sin(r); p = lambda d: (tx+dx*d, ty+dy*d); (x1, y1), (x2, y2), (x3, y3) = p(l), p(l+72), p(l+104)
    return L(tx, ty, x1, y1, w=3.5, c='#55647a') + L(x1, y1, x2, y2, w=21, c=SKY) + L(x2, y2, x3, y3, w=8, c=NAVY) + O(tx, ty, 6, RED)
b += syr(180, 214, 12, 60) + syr(400, 270, 45, 105) + syr(590, 268, 90, 66) + syr(715, 356, 90, 150)
b += T(230, 98, 'Intradermal|5 to 15°', 17, 700) + T(425, 98, 'Subcutaneous|45°, or 90° with|a short needle', 17, 700) + T(700, 74, 'Intramuscular 90°', 17, 700)
b += E(176, 206, 22, 9, '#fff4ec', RED, 2) + T(110, 176, 'pale bubble', 14.5, 600, RED)
save('nu06-angles', 6, 'Three angles', 'Skin, fat and muscle in layers. The intradermal needle lies almost flat and ends in the skin, the subcutaneous needle ends in the fat, and the intramuscular needle stands upright and ends in the muscle.', b, 414)

# 7 infusion set
b = L(250, 30, 250, 430, w=8, c='#9fb3c8') + L(200, 430, 300, 430, w=8, c='#9fb3c8') + L(250, 34, 330, 34, w=6, c='#9fb3c8')
b += B(292, 44, 84, 120, '#eaf4ff', 14, INK, 3) + B(295, 84, 78, 77, '#cfe4fb', 10) + P('M326 164h16l-4 26h-8z', NAVY)
b += B(316, 190, 36, 62, '#fff', 8, INK, 3) + B(318, 222, 32, 28, '#cfe4fb', 5) + P('M334 198q-6 10 0 14q6 -4 0 -14z', SKY)
b += Q('M334 252V300Q334 390 440 380Q520 372 560 330', 'none', SKY, 6) + B(318, 290, 32, 38, SUN, 6, INK, 2) + O(334, 308, 9, NAVY)
b += f'<g transform="rotate(-12 470 378)">' + P('M462 352h16l5 26h-26z', HOT) + '</g>' + P('M540 350q30 -44 90 -40q80 0 140 -10v64q-70 12 -130 6q-60 2 -100 -20z', SKIN) + B(566, 312, 40, 26, '#ffffff', 4, INK, 1.5)
for x1, y1, x2, y2, s, a in [(376, 90, 430, 70, 'Bag: name, expiry, clearness', 'start'), (342, 176, 430, 122, 'Spike: stays sterile', 'start'), (352, 222, 430, 176, 'Chamber: half full, count here', 'start'), (318, 308, 205, 300, 'Clamp:|for the nurse', 'end'), (472, 352, 500, 256, 'Port: clean for 15 seconds', 'start'), (590, 312, 640, 290, 'Cannula', 'start')]:
    b += L(x1, y1, x2, y2, w=2, c='#7a8aa0') + T(x2+(6 if a == 'start' else -6), y2+5, s, 16, 600, a=a)
b += B(20, 60, 170, 190, SOFT, 14) + T(105, 92, 'Each hour', 18, 700) + T(105, 168, '1. Patient|2. Place|3. Bag|4. Drops', 18, 600, lh=1.5)
save('nu07-set', 7, 'The infusion line', 'Bag, spike, drip chamber, roller clamp, port and cannula in the arm. Each hour look at the patient, the place, the bag and the drops.', b, 446)

# 8 healing
b = T(400, 32, 'Four phases of healing', 23, 700)
for i, (h, s, w, f) in enumerate([('Bleeding stops', 'Minutes to hours', 'Clot', '#ffb08f'), ('Inflammation', 'Days 1 to 4', 'A little red and warm:|this is normal', HOT), ('Building', 'Day 4 to 3 weeks', 'Red, moist grains', MINT), ('Strengthening', 'Weeks to 2 years', 'Firm, pale scar', '#cfe4fb')]):
    x = 14+i*196; b += P(f'M{x} 56h176l18 40l-18 40h-176l18 -40z', f) + T(x+98, 90, h, 17, 700) + T(x+98, 114, s, 14, 600)
    y = 190; b += B(x+8, y, 172, 30, '#e8b897', 0) + B(x+8, y+30, 172, 70, '#ffe0c8', 0)
    b += [P(f'M{x+64} {y}h60l-14 66q-16 14 -32 0z', RED), P(f'M{x+64} {y}h60l-14 66q-16 14 -32 0z', '#ffd0bd') + ''.join(O(x+82+(k % 3)*13, y+18+(k//3)*16, 5, '#fff', NAVY, 2) for k in range(8)), P(f'M{x+70} {y+6}h48l-12 58q-12 12 -24 0z', HOT) + ''.join(Q(f'M{x+82+k*12} {y+66}q-6 -26 0 -46', 'none', RED, 3) for k in range(3)), P(f'M{x+88} {y}h12l-4 62h-4z', '#fff4ec')][i]
    b += T(x+94, 322, w, 15, 600)
b += T(400, 372, 'Slower with: infection, pressure, smoking, diabetes, poor food, a dry wound', 16, 600, RED)
save('nu08-healing', 8, 'How a wound heals', 'Four arrows: bleeding stops, inflammation, building and strengthening, with their times. Below each a drawing of the wound: clot, white cells, new vessels and scar.', b, 390)

# 9 devices
b = T(400, 32, 'Flow in litres each minute', 22, 700); X = lambda v: 262+v*32
for k in range(0, 16, 5): b += L(X(k), 56, X(k), 330, w=1.5, c='#c4d2e2') + T(X(k), 352, str(k), 16, 700)
for i, (n, a, z, p, f) in enumerate([('Nasal prongs', 1, 5, '24 to 40%', SKY), ('Simple mask', 5, 10, '35 to 60%', '#f0a400'), ('Mask with bag', 10, 15, '60 to 85%', HOT)]):
    y = 72+i*86; b += T(232, y+38, n, 18, 700, a='end') + B(X(a), y+8, X(z)-X(a), 46, f, 8) + T((X(a)+X(z))/2, y+38, f'{a} to {z}', 18, 700, '#fff' if i == 0 else INK) + (T(X(z)+14, y+38, p, 17, 600, a='start') if i < 2 else T(X(a)-14, y+38, p, 17, 600, a='end'))
b += L(X(0), 172+22, X(5)-8, 172+22, w=4, c=RED, dash='9 6') + T(X(2.5), 184, 'never below 5', 15, 700, RED) + T(400, 388, 'Give what the order says, and look again after 5 minutes: is the target reached?', 16, 600)
save('nu09-devices', 9, 'Three oxygen devices', 'Nasal prongs 1 to 5 litres a minute give about 24 to 40% oxygen. A simple mask needs 5 to 10 and never less. A mask with a bag needs 10 to 15 and gives about 60 to 85%.', b, 404)

# 10 catheter system
b = T(400, 32, 'Closed, low and off the floor', 23, 700)
b += B(60, 176, 430, 18, '#cfe4fb', 6) + B(60, 194, 430, 14, '#9fb3c8', 3) + L(80, 208, 80, 372, w=9, c='#9fb3c8') + L(470, 208, 470, 372, w=9, c='#9fb3c8') + L(20, 380, 780, 380, w=4, c=INK)
b += O(98, 144, 24, SKIN) + eyeb(100, 134) + L(130, 154, 270, 154, c=SKY, w=42) + L(280, 158, 455, 158, c=SKIN, w=28) + O(268, 150, 17, SUN, BRN, 3)
b += Q('M284 154Q350 146 392 150Q520 150 540 226', 'none', '#e0a800', 6) + B(372, 140, 30, 20, '#fff', 3, INK, 1.5) + B(505, 226, 76, 104, '#fffbe6', 8, INK, 3) + B(508, 282, 70, 45, SUN, 6) + L(543, 330, 543, 346, w=5, c=NAVY) + L(520, 226, 505, 200, w=3)
b += Q('M600 338v36M594 344l6 -8l6 8M594 368l6 8l6 -8', 'none', RED, 3)
for x1, y1, x2, y2, s in [(268, 134, 300, 86, 'Bladder: the bag stays below it'), (388, 140, 440, 112, 'Fixed to the thigh'), (520, 176, 610, 160, 'No bends, no open join'), (580, 250, 620, 234, 'Never higher|than the bladder')]: b += L(x1, y1, x2, y2, w=2, c='#7a8aa0') + T(x2+6, y2+3, s, 16, 600, a='start')
b += T(618, 350, 'Off the floor', 16, 700, RED, a='start') + B(150, 254, 250, 66, SOFT, 14) + T(275, 283, 'Ask each day:|Can it come out today?', 17, 700)
save('nu10-system', 10, 'A closed urinary drainage system', 'A patient in bed with a catheter fixed to the thigh. The bag hangs below the bladder and does not touch the floor. Ask each day whether the catheter can come out.', b, 398)

# 11 ng tube
b = P('M120 60q90 -50 170 10q40 40 34 90l24 34q4 12 -18 12l-4 34q-4 18 -52 12v52q80 20 110 60v100h-300v-100q20 -40 90 -60v-70q-90 -80 -54 -174z', '#f0c9a8')
b += eyeb(296, 118) + Q('M206 128q-16 -20 -30 0q-4 24 14 38', 'none', BRN, 5) + E(290, 404, 62, 40, HOT, RED, 3, -18)
b += Q('M346 176Q290 158 262 190Q240 230 240 300Q242 372 282 398', 'none', NAVY, 6) + O(282, 398, 6, NAVY) + Q('M264 250Q272 300 270 330', 'none', '#7fb2e8', 14) + T(292, 290, 'Windpipe', 13, 600, a='start') + T(282, 450, 'Stomach', 14, 700)
b += O(346, 178, 9, RED) + O(186, 164, 9, RED) + O(300, 356, 9, RED) + L(340, 170, 196, 160, w=3, c=RED, dash='7 5') + L(186, 172, 294, 350, w=3, c=RED, dash='7 5')
b += T(364, 184, '1 Nose', 16, 700, RED, a='start') + T(100, 196, '2 Earlobe', 16, 700, RED, a='middle') + T(318, 334, '3 Lower end of|the breastbone', 14.5, 700, RED, a='start')
b += B(490, 52, 290, 176, '#e2f4ea', 14) + T(635, 84, 'Proof', 20, 700, GRN) + T(635, 124, 'pH 5.5 or lower', 21, 700) + T(635, 158, 'or', 15) + T(635, 190, 'X-ray, read by a trained person', 16, 700)
b += B(490, 244, 290, 176, '#ffe4db', 14) + T(635, 276, 'No proof', 20, 700, RED) + T(635, 342, 'Air and a bubble sound|Bubbles in water|Colour alone|No cough', 17, 600, lh=1.45)
save('nu11-tube', 11, 'Path, length and proof of a nasogastric tube', 'The length goes from nose to earlobe to the lower end of the breastbone. A pH of 5.5 or lower or an X-ray proves the position. Air sound, bubbles, colour or no cough are no proof.', b, 470)

# 12 label
b = T(400, 32, 'Label at the bed, straight after the collection', 22, 700)
b += B(60, 86, 90, 230, '#fff', 40, INK, 3) + B(54, 62, 102, 34, VIO, 6) + B(63, 210, 84, 102, '#c94a3b', 38) + B(56, 122, 98, 74, '#fff', 3, INK, 2) + ''.join(L(66, 138+k*14, 144, 138+k*14, w=2.5, c='#7a8aa0') for k in range(4))
b += L(156, 156, 206, 156, w=3, dash='6 5') + B(210, 62, 330, 252, '#fffdf2', 10, INK, 3)
for i, (k, v) in enumerate([('Name', 'Full name'), ('Number or birth date', 'Second identifier'), ('Date and time', '14 March, 07:40'), ('What it is', 'Blood / swab, left heel'), ('Collected by', 'Name')]): y = 90+i*46; b += T(228, y, k, 13.5, 600, BRN, a='start') + T(228, y+20, v, 17, 700, a='start')
for i, (s, f, c) in enumerate([('Before: never', '#ffe4db', RED), ('At the bed, after', '#e2f4ea', GRN), ('At the desk: never', '#ffe4db', RED)]): b += B(562, 74+i*84, 220, 66, f, 12) + T(672, 114+i*84, s, 18, 700, c)
b += T(400, 350, 'No label, or only a bed number: the laboratory throws it away', 16.5, 600)
save('nu12-label', 12, 'A complete specimen label', 'A tube with a label that has name, second identifier, date and time, kind of specimen and collector. It is written at the bed after the collection, never before and never at the desk.', b, 368)

# 12 finger
b = T(400, 32, 'Prick the side, not the middle', 23, 700)
b += P('M150 400V180Q150 76 240 76Q330 76 330 180V400Z', SKIN) + P('M186 176Q186 104 240 104Q294 104 294 176V214Q240 232 186 214Z', '#f7dcc8') + T(240, 176, 'nail side', 14, 600) + O(168, 144, 13, RED) + O(312, 144, 13, RED) + T(86, 150, 'Side: good', 17, 700, GRN) + T(394, 150, 'Side: good', 17, 700, GRN)
b += P('M500 400V200Q500 90 590 90Q680 90 680 200V400Z', '#c88a66') + ''.join(Q(f'M{560-k*13} {170+k*7}Q590 {128-k*9} {620+k*13} {170+k*7}', 'none', '#8a5637', 2.5) for k in range(4)) + L(574, 142, 606, 174, w=7, c=RED) + L(606, 142, 574, 174, w=7, c=RED) + T(590, 236, 'pad side', 14, 600, '#fff') + T(590, 74, 'Middle: many nerves', 16, 700, RED)
b += T(400, 430, 'Warm water and soap, dry, new lancet, second drop', 17, 600)
save('nu12-finger', 12, 'Where to prick the finger', 'The fingertip from the nail side with two marked places on the left and right side, and from the pad side with a cross in the middle, because many nerves are there.', b, 446)

# 13 pauses
b = T(400, 32, 'Three pauses of the surgical safety checklist', 22, 700)
for i, (h, w, s, f) in enumerate([('Sign in', 'Before the anaesthetic', 'Right patient, side, operation|Consent signed|Allergy? Difficult airway?|Risk of heavy bleeding?', SKY2), ('Time out', 'Before the cut', 'All say name and role|Patient, side, operation again|Antibiotic given?|What could go wrong?', SUN), ('Sign out', 'Before leaving the theatre', 'Tools and swabs counted|Specimen labelled|Equipment problems?|Plan for recovery', MINT)]):
    x = 16+i*262; b += B(x, 58, 244, 262, f, 18) + T(x+122, 96, h, 23, 700) + T(x+122, 124, w, 15, 600) + L(x+30, 140, x+214, 140, w=2) + T(x+122, 232, s, 15.5, 400, lh=1.75)
b += ''.join(P(f'M{258+k*262} 94l24 14l-24 14z', RED) for k in range(2)) + T(400, 352, 'Everybody may say "Stop". Also a student.', 18, 700, RED)
save('nu13-pauses', 13, 'Three pauses in the theatre', 'Sign in before the anaesthetic, time out before the cut, and sign out before leaving the theatre, each with its main questions, based on the WHO Surgical Safety Checklist of 2009.', b, 370)

# 14 comfort
b = ''
for i, (h, s, f, ang) in enumerate([('Body', 'Pain, breath,|mouth, skin, sleep', '#ffb08f', 225), ('Mind', 'Fear, sadness,|questions, wishes', SKY2, 315), ('Family', 'Who cares? Money,|children, rest', MINT, 135), ('Faith and meaning', 'Prayer, forgiveness,|what gives strength', '#dcd2ff', 45)]):
    x, y = (20 if ang in (225, 135) else 415), (14 if ang in (225, 315) else 214); b += B(x, y, 365, 190, f, 20) + T(x+(125 if x < 100 else 240), y+(64 if y < 100 else 108), h, 21, 700) + T(x+(125 if x < 100 else 240), y+(118 if y < 100 else 154), s, 16, 400)
b += O(400, 209, 88, '#fff', INK, 3) + O(400, 178, 21, SKIN) + eyeb(394, 176) + eyeb(406, 176) + Q('M393 186q7 6 14 0', 'none', INK, 2.5) + P('M362 246q0 -42 38 -42t38 42z', SKY) + T(400, 274, 'One person', 16, 700)
save('nu14-comfort', 14, 'Care for the whole person', 'One person in the middle of four fields: body, mind, family, and faith and meaning, each with examples of needs.', b, 418)
