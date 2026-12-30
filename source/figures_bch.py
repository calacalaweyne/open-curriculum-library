"""Own diagrams for BCH201 Biochemistry. Loaded by figures.py."""
import math as _m
BG, BR, BB, BY, BP = '#dff3e6', '#fde3de', '#e3effc', '#fff4cc', '#ece6fb'
def _bc(x, y, w, h, head, txt, f=BB, hf=NAVY, z=16, hz=17):
    """Card with a coloured head band."""
    return B(x, y, w, h, f, 12) + B(x, y, w, 38, hf, 12) + B(x, y+26, w, 12, hf, 0) + T(x+w/2, y+19, head, hz, 700, '#fff') + (T(x+w/2, y+38+(h-38)/2, txt, z) if txt else '')
def _ba(*p, c=INK, w=4, dash=''): return L(*p, c=c, w=w, arr=True, dash=dash)
def _bn(x, y, n, f=HOT): return O(x, y, 15, f, '#fff', 2) + T(x, y, str(n), 15, 700, '#fff')
def _bpill(x, y, w, s, f=BY, z=16, h=34): return B(x-w/2, y-h/2, w, h, f, h/2, INK, 1.5) + T(x, y, s, z, 700)

# ---------- 1 ----------
b = T(400, 26, 'Four families of biological molecules', 22, 700)
for i, (h, blk, food, en, f, k) in enumerate([
        ('Carbohydrates', 'glucose', 'bread, rice,|maize, fruit', '4 kcal per g', BY, 'hex'),
        ('Lipids', 'fatty acids|and glycerol', 'oil, butter,|ghee, nuts', '9 kcal per g', BR, 'tail'),
        ('Proteins', 'amino acids', 'beans, eggs,|milk, meat', '4 kcal per g', BG, 'bead'),
        ('Nucleic acids', 'nucleotides', 'DNA and RNA|in every cell', 'not a fuel', BP, 'ladder')]):
    x = 12+i*197; b += _bc(x, 48, 186, 290, h, '', f, NAVY, 16, 17)
    cx, cy = x+93, 128
    if k == 'hex':
        for j in range(3): b += '<polygon points="' + ' '.join(f'{cx-44+j*44+15*_m.cos(a*1.0472):.1f},{cy+15*_m.sin(a*1.0472):.1f}' for a in range(6)) + f'" fill="{SUN}" stroke="{INK}" stroke-width="2"/>'
        b += L(cx-29, cy, cx-15, cy, w=2) + L(cx+15, cy, cx+29, cy, w=2)
    if k == 'tail': b += B(cx-60, cy-14, 30, 28, HOT, 6, INK, 2) + ''.join(L(cx-30, cy-10+j*10, cx+60, cy-10+j*10, c=INK, w=3) for j in range(3))
    if k == 'bead': b += ''.join(O(cx-56+j*28, cy+(8 if j % 2 else -8), 11, [MINT, SKY, HOT, SUN, MINT][j], INK, 2) for j in range(5))
    if k == 'ladder': b += L(cx-40, cy-26, cx-40, cy+26, w=4) + L(cx+40, cy-26, cx+40, cy+26, w=4) + ''.join(L(cx-40, cy-18+j*12, cx+40, cy-18+j*12, c=[SKY, HOT, MINT, SUN][j], w=5) for j in range(4))
    b += T(x+93, 182, 'Building block', 14, 700, '#41536b') + T(x+93, 210, blk, 16) + T(x+93, 250, 'Found in', 14, 700, '#41536b') + T(x+93, 282, food, 15.5) + _bpill(x+93, 318, 150, en, '#fff', 15, 30)
b += T(400, 362, 'Alcohol gives about 7 kcal per g. Energy values: FAO, 2003.', 15, 400, '#41536b')
save('bc01-molecules', 1, 'The four families of molecules', 'Four cards. Carbohydrates are built from glucose and found in bread, rice, maize and fruit; they give 4 kcal per gram. Lipids are built from fatty acids and glycerol and found in oil, butter, ghee and nuts; 9 kcal per gram. Proteins are built from amino acids and found in beans, eggs, milk and meat; 4 kcal per gram. Nucleic acids are built from nucleotides and are DNA and RNA in every cell; not a fuel.', b, 380)

def _benz(x, y, f=SKY):
    return f'<path d="M{x-70} {y+40}Q{x-80} {y-30} {x-30} {y-40}L{x-30} {y-14}L{x+10} {y-14}L{x+10} {y-40}Q{x+80} {y-40} {x+70} {y+40}Q{x} {y+70} {x-70} {y+40}Z" fill="{f}" stroke="{INK}" stroke-width="3"/>'
b = T(400, 26, 'An enzyme holds its substrate, changes it, and is free again', 21, 700)
for i, (h, s) in enumerate([('1. Substrate arrives', 'It fits the|active site'), ('2. Enzyme holds it', 'The bond is|bent and weakened'), ('3. Products leave', 'The enzyme is|not used up')]):
    x = 12+i*263; b += B(x, 48, 250, 300, BB, 14) + T(x+125, 72, h, 18, 700); cx, cy = x+125, 200
    b += _benz(cx, cy)
    if i == 0: b += B(cx-26, cy-108, 32, 30, SUN, 6, INK, 2) + B(cx+6, cy-108, 32, 30, HOT, 6, INK, 2) + _ba(cx, cy-74, cx-10, cy-48, w=3)
    if i == 1: b += B(cx-28, cy-38, 20, 26, SUN, 4, INK, 2) + B(cx-8, cy-38, 20, 26, HOT, 4, INK, 2) + L(cx-8, cy-44, cx-8, cy-8, c='#a3261a', w=3, dash='4 4')
    if i == 2: b += B(cx-90, cy-112, 32, 30, SUN, 6, INK, 2) + B(cx+56, cy-112, 32, 30, HOT, 6, INK, 2) + _ba(cx-30, cy-50, cx-66, cy-80, w=3) + _ba(cx+10, cy-50, cx+62, cy-80, w=3)
    b += T(cx, 304, s, 16)
b += _ba(264, 200, 274, 200) + _ba(527, 200, 537, 200)
b += T(400, 372, 'Heat, the wrong pH and some poisons change the shape of the pocket.', 16, 700, '#a3261a')
save('bc01-enzyme', 1, 'How an enzyme works', 'Three steps. 1: the substrate arrives and fits the active site of the enzyme. 2: the enzyme holds it, and the bond is bent and weakened. 3: the products leave, and the enzyme is not used up. Heat, the wrong pH and some poisons change the shape of the pocket.', b, 392)

b = T(400, 26, 'Speed of an enzyme and amount of substrate', 21, 700)
ox, oy, W, H = 110, 330, 620, 250
b += L(ox, oy, ox+W, oy, w=3) + L(ox, oy, ox, oy-H-10, w=3) + T(ox+W/2, oy+34, 'Amount of substrate', 17, 700) + T(ox+8, oy-H-4, 'Speed of the reaction', 16, 700, INK, 'start')
vm, km = 210, 90
pts = []
for s in range(0, 601, 10): pts += [ox+s, oy - vm*s/(km+s)]
b += L(*pts, c=SKY, w=5)
pts2 = []
for s in range(0, 601, 10): pts2 += [ox+s, oy - vm*s/(3*km+s)]
b += L(*pts2, c=HOT, w=4, dash='9 7')
b += L(ox, oy-vm, ox+W, oy-vm, c=NAVY, w=2, dash='6 6') + T(ox+W-6, oy-vm-14, 'Vmax: all enzymes busy', 16, 700, NAVY, 'end')
b += L(ox, oy-vm/2, ox+km, oy-vm/2, c=NAVY, w=2, dash='4 5') + L(ox+km, oy-vm/2, ox+km, oy, c=NAVY, w=2, dash='4 5') + T(ox-8, oy-vm/2+5, '½ Vmax', 15, 700, NAVY, 'end') + T(ox+km, oy+16, 'Km', 16, 700, NAVY)
b += B(440, 244, 290, 74, '#fff', 10, INK, 1.5) + L(458, 264, 498, 264, c=SKY, w=5) + T(508, 265, 'no inhibitor', 15, 400, INK, 'start') + L(458, 296, 498, 296, c=HOT, w=4, dash='9 7') + T(508, 297, 'competitive inhibitor', 15, 400, INK, 'start')
b += T(400, 392, 'A competitive inhibitor raises Km; enough substrate still reaches Vmax.', 16, 700, '#41536b')
save('bc01-curve', 1, 'Enzyme speed and substrate', 'A graph. The speed of the reaction rises quickly with more substrate and then flattens at Vmax, when all enzymes are busy. Km is the amount of substrate that gives half of Vmax. A dashed second curve with a competitive inhibitor rises more slowly: Km is higher, but enough substrate still reaches Vmax.', b, 410)

b = T(400, 26, 'Enzymes in the blood show which cells are damaged', 21, 700)
for i, (h, e, s, f) in enumerate([('Liver cells', 'ALT, AST', 'hepatitis, alcohol,|medicines, shock', BG), ('Bile ducts', 'ALP, GGT', 'gallstones, tumour;|ALP also bone,|growth, pregnancy', BY), ('Pancreas', 'amylase, lipase', 'acute pancreatitis', BR),
                                  ('Heart muscle', 'troponin', 'heart attack', BR), ('Skeletal muscle', 'CK', 'crush injury, fits,|hard exercise', BP), ('Many tissues', 'LDH', 'haemolysis,|tissue damage', BB)]):
    x, y = 12+(i % 3)*263, 50+(i//3)*170; b += _bc(x, y, 250, 158, h, '', f) + _bpill(x+125, y+66, 200, e, '#fff', 17) + T(x+125, y+120, s, 15.5)
b += T(400, 404, 'A high enzyme shows damage, not how well the organ works.', 17, 700, '#a3261a')
save('bc01-organs', 1, 'Enzymes and the organs they come from', 'Six cards. Liver cells: ALT and AST, high in hepatitis, alcohol, medicines and shock. Bile ducts: ALP and GGT, high in gallstones and tumours; ALP is also high from bone, growth and pregnancy. Pancreas: amylase and lipase in acute pancreatitis. Heart muscle: troponin in a heart attack. Skeletal muscle: CK in crush injury, fits and hard exercise. Many tissues: LDH in haemolysis and tissue damage. A high enzyme shows damage, not how well the organ works.', b, 420)

# ---------- 2 ----------
b = T(400, 26, 'From glucose to energy', 22, 700)
b += B(12, 46, 776, 150, BY, 14) + T(30, 66, 'Cytoplasm', 16, 700, '#7a5b00', 'start')
b += _bpill(110, 120, 150, 'Glucose', '#fff', 18, 44) + _bpill(110, 176, 150, 'Glycogen', BB, 16, 30) + L(110, 142, 110, 160, w=3) + _ba(186, 120, 268, 120)
b += B(272, 92, 220, 56, SUN, 12, INK, 2) + T(382, 112, 'Glycolysis', 18, 700) + T(382, 134, '10 steps, gives 2 ATP', 15) + _ba(494, 120, 572, 120)
b += _bpill(660, 120, 150, 'Pyruvate', '#fff', 18, 44)
b += B(12, 210, 500, 230, BG, 14) + T(30, 230, 'Mitochondria: with oxygen', 16, 700, '#1d6b3f', 'start')
b += _ba(660, 144, 660, 220) + _ba(600, 140, 420, 254)
b += _bpill(330, 268, 170, 'Acetyl-CoA', '#fff', 17, 38) + _ba(270, 284, 206, 312)
b += O(170, 350, 52, MINT, INK, 2) + T(170, 342, 'Citric|acid cycle', 15, 700) + _ba(222, 350, 278, 350) + T(170, 418, 'CO₂ out', 15, 700)
b += B(282, 316, 216, 72, SKY, 12) + T(390, 338, 'Electron transport', 16, 700, '#fff') + T(390, 364, 'O₂ is used, water made', 14.5, 400, '#fff')
b += _bpill(390, 418, 190, 'about 30 to 32 ATP', SUN, 16, 34)
b += B(560, 236, 228, 204, BR, 14) + T(674, 258, 'Without oxygen', 16, 700, '#a3261a') + _bpill(674, 300, 140, 'Lactate', '#fff', 18, 40)
b += T(674, 368, 'Shock, sepsis,|hard exercise:|lactate rises', 15.5)
save('bc02-path', 2, 'The main pathway of glucose', 'Glucose, from food or from glycogen, goes through glycolysis in the cytoplasm, ten steps that give 2 ATP, and becomes pyruvate. With oxygen, pyruvate enters the mitochondria as acetyl-CoA, goes round the citric acid cycle, which releases CO2, and the electron transport chain uses oxygen and makes water, giving about 30 to 32 ATP in all. Without oxygen pyruvate becomes lactate; in shock, sepsis and hard exercise lactate rises.', b, 450)

b = T(400, 26, 'ATP from one glucose', 22, 700)
b += L(150, 260, 760, 260, w=3)
for y, lb, v, f in [(90, 'Without oxygen', 2, HOT), (180, 'With oxygen', 31, SKY)]:
    w = v*14 if v > 2 else 36; b += T(140, y, lb, 18, 700, INK, 'end') + B(150, y-28, w, 56, f, 8) + T(150+w+12, y+1, '2 ATP' if v == 2 else 'about 30 to 32 ATP', 19, 700, INK, 'start')
b += T(400, 302, 'With oxygen, a cell gets about 15 times more energy from the same glucose.', 17, 700, '#41536b')
b += T(400, 332, 'Older books give 36 or 38: some energy is lost moving molecules across membranes.', 15, 400, '#41536b')
save('bc02-yield', 2, 'Energy yield with and without oxygen', 'A bar chart. Without oxygen one glucose gives 2 ATP. With oxygen it gives about 30 to 32 ATP, about 15 times more. Older books give 36 or 38, because they did not count the energy lost in moving molecules across membranes.', b, 352)

# ---------- 3 ----------
b = T(400, 26, 'Hormones keep glucose in range', 22, 700)
b += _bc(12, 52, 250, 250, 'Lowers glucose', 'Insulin|after a meal|from beta cells|of the pancreas', BG, '#1d6b3f', 17)
b += _bc(538, 52, 250, 250, 'Raise glucose', 'Glucagon|Adrenaline|Cortisol|Growth hormone', BR, '#a3261a', 18)
b += O(400, 176, 92, '#fff', INK, 3) + T(400, 150, 'Fasting', 16, 700) + T(400, 180, '3.9 to 5.5', 24, 700, SKY) + T(400, 210, 'mmol/L', 15)
b += _ba(264, 140, 304, 160, c='#1d6b3f') + _ba(536, 140, 496, 160, c='#a3261a')
b += B(12, 318, 776, 66, BY, 12) + T(400, 338, 'Change units: mmol/L × 18 = mg/dL;  mg/dL ÷ 18 = mmol/L', 17, 700) + T(400, 366, 'Example: 5.5 mmol/L × 18 = 99 mg/dL. Always write the unit.', 16)
save('bc03-balance', 3, 'The hormones that control blood glucose', 'Insulin, from the beta cells of the pancreas after a meal, is the only hormone that lowers glucose. Glucagon, adrenaline, cortisol and growth hormone raise it. The usual fasting value is 3.9 to 5.5 mmol/L. To change units, multiply mmol/L by 18 to get mg/dL, or divide mg/dL by 18; for example 5.5 mmol/L is 99 mg/dL.', b, 400)

b = T(400, 26, 'From little insulin to ketoacidosis', 22, 700)
steps = [('Little insulin', BB), ('Fat cells release|fatty acids', BY), ('Liver makes|ketones', BG)]
for i, (s, f) in enumerate(steps): x = 12+i*200; b += B(x, 50, 180, 74, f, 12, INK, 1.5) + T(x+90, 87, s, 16, 700) + (_ba(x+182, 87, x+198, 87) if i < 2 else '')
b += _ba(502, 126, 137, 176) + _ba(502, 126, 400, 176) + _ba(502, 126, 663, 176)
for x, h, s, f in [(12, 'A fuel', 'brain and heart|can burn ketones', BG), (275, 'Acids', 'use up bicarbonate:|blood turns acid,|deep fast breathing', BR), (538, 'Acetone', 'breathed out:|smell of sweet fruit', BY)]: b += _bc(x, 180, 250, 130, h, s, f, NAVY, 15.5)
b += B(12, 324, 776, 74, '#fff', 12, '#a3261a', 2.5) + T(400, 344, 'DKA (consensus report, 2024): glucose high or known diabetes', 16, 700, '#a3261a') + T(400, 374, 'ketones 3.0 mmol/L or more  +  pH below 7.3 or bicarbonate below 18 mmol/L', 16, 700)
save('bc03-ketones', 3, 'Ketones and diabetic ketoacidosis', 'With little insulin, fat cells release fatty acids and the liver makes ketones. Ketones are a fuel for the brain and heart; they are acids that use up bicarbonate, so the blood turns acid and the person breathes deep and fast; and acetone is breathed out with a smell of sweet fruit. DKA, by the 2024 consensus report, is high glucose or known diabetes, ketones of 3.0 mmol/L or more, and a pH below 7.3 or bicarbonate below 18 mmol/L.', b, 412)

# ---------- 4 ----------
b = T(400, 26, 'Lipoproteins carry fat in the blood', 22, 700)
for i, (h, r, s, f) in enumerate([('Chylomicron', 62, 'fat from food,|gut to tissues', SUN), ('VLDL', 48, 'fat made|in the liver', '#ffb38a'), ('LDL', 36, 'cholesterol|to cells:|"bad"', HOT), ('HDL', 26, 'cholesterol|back to liver:|"good"', MINT)]):
    cx = 106+i*196; b += O(cx, 130, r, f, INK, 2) + ''.join(O(cx+r*.72*_m.cos(a), 130+r*.72*_m.sin(a), 4, NAVY) for a in [k*0.9 for k in range(7)]) + T(cx, 226, h, 19, 700) + T(cx, 276, s, 15.5)
b += _ba(80, 350, 720, 350, w=4) + T(400, 372, 'smaller and denser', 15, 700, '#41536b') + T(80, 334, 'more fat', 14, 400, '#41536b', 'start') + T(720, 334, 'more protein', 14, 400, '#41536b', 'end')
save('bc04-lipoproteins', 4, 'The four main lipoproteins', 'Four balls from large to small. Chylomicrons carry fat from food from the gut to the tissues. VLDL carries fat made in the liver. LDL brings cholesterol to cells and is called bad. HDL takes cholesterol back to the liver and is called good. From left to right they become smaller and denser, with less fat and more protein.', b, 392)

b = T(400, 26, 'Where cholesterol comes from and where it goes', 22, 700)
b += B(200, 52, 400, 220, BG, 18, INK, 2) + T(400, 76, 'Liver', 19, 700, '#1d6b3f')
b += _bpill(310, 112, 150, 'Acetyl-CoA', '#fff', 16) + _ba(310, 130, 310, 146)
b += B(226, 148, 168, 34, SUN, 8, INK, 1.5) + T(310, 165, 'HMG-CoA reductase', 14, 700) + T(402, 165, '← Statins block it', 14.5, 700, '#a3261a', 'start')
b += _ba(330, 184, 368, 200) + _bpill(400, 214, 160, 'Cholesterol', '#fff', 17)
b += _ba(400, 224, 400, 262) + _bpill(400, 288, 170, 'Bile acids', BY, 16) + _ba(400, 306, 400, 346) + _bpill(400, 366, 210, 'Stool: the way out', '#fff', 15)
b += _bc(12, 52, 170, 150, 'Food', 'adds the|smaller part', BY, NAVY, 15.5) + _ba(184, 176, 316, 212)
b += _bc(618, 52, 170, 170, 'Blood LDL', 'taken up by|LDL receptors|on the liver', BR, '#a3261a', 15.5) + _ba(616, 150, 486, 204)
b += _bc(618, 236, 170, 140, 'Fibre', 'binds bile acids,|so more|cholesterol is used', BG, '#1d6b3f', 14.5)
save('bc04-cholesterol', 4, 'Cholesterol in the liver', 'The liver makes cholesterol from acetyl-CoA; the rate-limiting enzyme is HMG-CoA reductase, which statins block. Food adds the smaller part. LDL in the blood is taken up by LDL receptors on the liver. Cholesterol leaves as bile acids in the stool; fibre binds bile acids, so the liver uses more cholesterol.', b, 392)

# ---------- 5 ----------
b = T(400, 26, 'The amino acid pool', 22, 700)
b += O(400, 210, 86, BG, INK, 3) + T(400, 196, 'Amino', 20, 700) + T(400, 222, 'acids', 20, 700) + ''.join(O(400+60*_m.cos(a), 210+60*_m.sin(a), 6, [SKY, HOT, SUN][k % 3]) for k, a in enumerate([j*0.785 for j in range(8)]))
for x, y, s, f in [(110, 90, 'From food', BY), (110, 330, 'From broken|body protein', BR)]: b += B(x-90, y-34, 180, 68, f, 12, INK, 1.5) + T(x, y, s, 16, 700)
b += _ba(200, 104, 322, 166) + _ba(200, 316, 322, 256)
for x, y, s, f in [(690, 70, 'Body proteins:|muscle, enzymes,|antibodies', BB), (690, 182, 'Hormones,|messengers, haem', BP), (690, 290, 'Glucose|in fasting', BY), (690, 392, 'Nitrogen →|urea in urine', BR)]: b += B(x-98, y-44, 196, 88, f, 12, INK, 1.5) + T(x, y, s, 15.5, 700)
b += _ba(482, 180, 588, 84) + _ba(486, 200, 588, 182) + _ba(482, 236, 588, 284) + _ba(468, 262, 588, 380)
b += T(170, 420, 'There is no protein store.', 17, 700, '#a3261a')
save('bc05-uses', 5, 'Where amino acids come from and go', 'Amino acids come into a pool from food and from broken body protein. From the pool they build body proteins such as muscle, enzymes and antibodies; hormones, messengers and haem; glucose in fasting; and their nitrogen leaves as urea in urine. There is no protein store.', b, 440)

b = T(400, 26, 'The liver turns ammonia into urea', 22, 700)
b += _bc(12, 56, 170, 120, 'Muscle, gut', 'amino acids|broken down', BB, NAVY, 15.5) + _ba(184, 116, 230, 116)
b += _bpill(300, 116, 130, 'Ammonia', BR, 17, 40) + _ba(368, 116, 410, 116)
b += O(500, 116, 72, BG, INK, 2.5) + T(500, 104, 'Liver:', 16, 700) + T(500, 128, 'urea cycle', 16, 700)
b += _ba(574, 116, 616, 116) + _bpill(680, 116, 110, 'Urea', '#fff', 18, 40) + _ba(680, 138, 680, 196) + _bc(600, 200, 188, 104, 'Kidney', 'urea leaves|in urine', BY, NAVY, 15.5)
b += _ba(300, 138, 300, 214, c='#a3261a', dash='8 6') + B(150, 218, 300, 108, BR, 12, '#a3261a', 2) + T(300, 246, 'Liver failure', 17, 700, '#a3261a') + T(300, 286, 'ammonia stays high:|confusion, sleepiness, coma', 15.5)
save('bc05-urea', 5, 'From ammonia to urea', 'Amino acids broken down in muscle and gut release ammonia. The liver changes it into urea in the urea cycle, and urea leaves through the kidney in urine. In liver failure, ammonia stays high and causes confusion, sleepiness and coma.', b, 346)

def _bvess(x, y, n, lab, fl):
    g = B(x, y, 360, 70, '#fde0e0', 30, '#a3261a', 3) + ''.join(O(x+40+j*(280/max(n-1, 1)), y+35, 10, SUN, INK, 1.5) for j in range(n))
    return g + T(x+180, y+182, lab, 16, 700) + ''.join(O(x+30+j*44, y+132+(j % 2)*14, 7, SKY) for j in range(fl))
b = T(400, 26, 'Albumin holds water in the vessels', 22, 700)
b += T(200, 60, 'Usual albumin (35 to 50 g/L)', 17, 700, '#1d6b3f') + _bvess(20, 80, 7, 'water held in the vessel', 3) + _ba(160, 206, 160, 156, c=SKY, w=3) + _ba(240, 206, 240, 156, c=SKY, w=3)
b += T(600, 60, 'Low albumin', 17, 700, '#a3261a') + _bvess(420, 80, 2, 'water leaks out: oedema', 8) + _ba(560, 156, 560, 202, c=SKY, w=3) + _ba(660, 156, 660, 202, c=SKY, w=3)
b += B(12, 286, 776, 74, BY, 12) + T(400, 306, 'Low in liver disease, kidney loss, malnutrition and any acute illness', 16, 700) + T(400, 336, 'Albumin lasts about 20 days: a poor test of recent food in a sick patient', 16)
save('bc05-albumin', 5, 'Albumin and oedema', 'Two blood vessels. With usual albumin, 35 to 50 g per litre, many albumin molecules pull water and hold it in the vessel. With low albumin, few molecules are left, and water leaks into the tissues: oedema. Albumin is low in liver disease, kidney loss, malnutrition and any acute illness. It lasts about 20 days, so it is a poor test of recent food in a sick patient.', b, 376)

# ---------- 6 ----------
b = T(400, 26, 'Two families of vitamins', 22, 700)
b += _bc(12, 50, 380, 280, 'Fat-soluble: A, D, E, K', '', BY, '#7a5b00') + _bc(408, 50, 380, 280, 'Water-soluble: B group, C', '', BB, NAVY)
for i, (a, c) in enumerate([('need fat and bile', 'go straight to blood'), ('stored for months', 'little store (B12 is stored)'), ('A and D toxic in excess', 'extra passes in urine'), ('lack comes slowly', 'lack can come in weeks')]):
    y = 118+i*54; b += O(40, y, 9, HOT) + T(60, y, a, 17, 400, INK, 'start') + O(436, y, 9, SKY) + T(456, y, c, 17, 400, INK, 'start')
b += T(400, 356, 'Fat not absorbed (liver, pancreas, bowel disease) means A, D, E and K are not absorbed either.', 15, 700, '#41536b')
save('bc06-vitamins', 6, 'Fat-soluble and water-soluble vitamins', 'Two columns. Fat-soluble vitamins A, D, E and K need fat and bile, are stored for months, can be toxic in excess (A and D), and their lack comes slowly. Water-soluble vitamins, the B group and C, go straight into the blood, have little store except B12, pass out in urine, and their lack can come in weeks. When fat is not absorbed, A, D, E and K are not absorbed either.', b, 372)

b = T(400, 26, 'The iron cycle: kept and used again', 22, 700)
b += _bc(12, 52, 200, 150, 'Food', 'meat, fish: well absorbed|beans, leaves: less', BY, NAVY, 14) + _ba(214, 126, 254, 126)
b += _bc(258, 52, 220, 150, 'Duodenum', 'vitamin C helps|tea, coffee block', BG, '#1d6b3f', 15) + _ba(480, 126, 520, 126)
b += _bc(524, 52, 264, 150, 'Blood: transferrin', 'carries iron|to the marrow|and the liver', BB, NAVY, 15)
b += _ba(600, 204, 560, 246) + _ba(720, 204, 720, 246)
b += _bc(430, 250, 190, 120, 'Marrow', 'haemoglobin in|new red cells', BR, '#a3261a', 15) + _bc(636, 250, 152, 120, 'Liver', 'store:|ferritin', BP, NAVY, 15)
b += _ba(428, 310, 330, 310) + _bc(160, 250, 168, 120, 'Spleen', 'old red cells:|iron back|to the blood', BB, NAVY, 15) + _ba(300, 248, 500, 226, 560, 206, dash='8 6')
b += B(12, 386, 776, 44, BR, 10) + T(400, 408, 'The body cannot actively remove iron. Bleeding is the main way it is lost.', 16, 700, '#a3261a')
save('bc06-iron', 6, 'Iron absorption, transport and reuse', 'Iron comes from food; iron from meat and fish is well absorbed, from beans and leaves less. It is absorbed in the duodenum, where vitamin C helps and tea and coffee block. Transferrin in the blood carries it to the marrow, which makes haemoglobin for new red cells, and to the liver, which stores it as ferritin. Old red cells are broken in the spleen and their iron is reused. The body cannot actively remove iron; bleeding is the main way it is lost.', b, 444)

# ---------- 7 ----------
b = T(400, 26, 'Haemoglobin: four chains, four irons, four oxygen', 21, 700)
for i, (cx, cy, nm, f) in enumerate([(170, 140, 'alpha', '#ffb38a'), (290, 140, 'beta', '#9fd0f5'), (170, 260, 'beta', '#9fd0f5'), (290, 260, 'alpha', '#ffb38a')]):
    b += O(cx, cy, 56, f, INK, 2) + B(cx-16, cy-16, 32, 32, HOT, 6, INK, 1.5) + T(cx, cy, 'Fe', 14, 700, '#fff') + T(cx, cy+38, nm, 14, 700) + O(cx+30, cy-30, 11, '#fff', SKY, 3) + T(cx+30, cy-30, 'O₂', 10, 700, SKY)
b += _bc(400, 56, 388, 130, 'In the lungs', 'much oxygen:|haemoglobin fills, bright red', BG, '#1d6b3f', 16)
b += _bc(400, 200, 388, 130, 'In the tissues', 'acid, CO₂ and heat|make it let oxygen go', BR, '#a3261a', 16)
b += B(12, 342, 776, 44, BY, 10) + T(400, 364, 'A pulse oximeter reads the colour, not the amount of haemoglobin.', 16, 700)
save('bc07-haem', 7, 'The structure of haemoglobin', 'Haemoglobin has four chains, two alpha and two beta, each with one haem and one iron that carries one oxygen. In the lungs, with much oxygen, haemoglobin fills and becomes bright red. In the tissues, acid, carbon dioxide and heat make it let oxygen go. A pulse oximeter reads the colour, not the amount of haemoglobin.', b, 400)

b = T(400, 26, 'From old red cells to brown stool', 22, 700)
st = [('Old red cell', '120 days', BR), ('Spleen', 'globin → amino acids|iron → reused|haem → bilirubin', BB), ('Blood', 'unconjugated|bilirubin on albumin', BY), ('Liver', 'UGT joins it:|conjugated', BG)]
for i, (h, s, f) in enumerate(st): x = 12+i*197; b += _bc(x, 52, 182, 156, h, s, f, NAVY, 14.5) + (_ba(x+184, 130, x+194, 130) if i < 3 else '')
b += _ba(694, 210, 694, 244)
st2 = [('Urine', 'a little|urobilinogen', BY), ('Blood', 'urobilinogen|absorbed', BB), ('Gut', 'bacteria make|stercobilin:|brown stool', SUN), ('Bile', 'conjugated|bilirubin|out to the gut', BG)]
for i, (h, s, f) in enumerate(st2): x = 12+i*197; b += _bc(x, 248, 182, 150, h, s, f, NAVY, 14.5) + (_ba(x+194, 322, x+184, 322) if i < 3 else '')
b += T(400, 422, 'Only conjugated bilirubin dissolves in water, so only it can make urine dark.', 16, 700, '#a3261a')
save('bc07-bilirubin', 7, 'The path of bilirubin', 'Old red cells live 120 days. In the spleen, globin becomes amino acids, iron is reused and haem becomes bilirubin. In the blood, unconjugated bilirubin is carried on albumin. The liver joins it with the enzyme UGT, making conjugated bilirubin, which goes out in bile to the gut. Bacteria make stercobilin, which makes stool brown. A little urobilinogen is absorbed into the blood and passes into urine. Only conjugated bilirubin dissolves in water, so only it can make urine dark.', b, 440)

b = T(400, 26, 'Three kinds of jaundice: look at the urine and the stool', 21, 700)
for i, (h, why, ur, uc, stl, sc, f) in enumerate([('Before the liver', 'red cells break|too fast', 'usual colour', '#f6e27a', 'usual or dark', '#7a4a22', BR),
                                                ('In the liver', 'liver cells|damaged', 'dark', '#9a5a12', 'usual or pale', '#b48a5c', BY),
                                                ('After the liver', 'bile cannot|leave', 'dark, like tea', '#7a3d0a', 'pale, like clay', '#e4dccb', BG)]):
    x = 12+i*263; b += _bc(x, 52, 250, 310, h, '', f) + T(x+125, 120, why, 16, 700)
    b += B(x+30, 168, 52, 80, uc, 12, INK, 2) + T(x+56, 266, 'Urine', 14, 700) + T(x+170, 208, ur, 15, 400, INK)
    b += O(x+56, 312, 24, sc, INK, 2) + T(x+56, 348, 'Stool', 14, 700) + T(x+170, 312, stl, 15, 400, INK)
b += T(400, 386, 'Pale stool with dark urine: the bile is blocked. In a baby, think of biliary atresia.', 16, 700, '#a3261a')
save('bc07-jaundice', 7, 'Urine and stool in three kinds of jaundice', 'Three cards. Before the liver, red cells break too fast: urine has its usual colour, stool usual or dark. In the liver, liver cells are damaged: urine dark, stool usual or pale. After the liver, bile cannot leave: urine dark like tea, stool pale like clay. Pale stool with dark urine means blocked bile; in a baby, think of biliary atresia.', b, 404)

# ---------- 8 ----------
b = T(400, 26, 'Water in the body: about 60% of the weight of an adult man', 20, 700)
b += B(20, 60, 500, 120, '#cfe4fb', 12, INK, 2) + T(270, 98, 'Inside cells: about two thirds', 18, 700) + T(270, 134, 'K⁺ about 140 to 150 mmol/L', 17, 700, '#a3261a')
b += B(524, 60, 256, 120, BG, 12, INK, 2) + T(620, 92, 'Outside cells:', 17, 700) + T(620, 116, 'about one third', 17, 700) + T(620, 150, 'Na⁺ about 140', 17, 700, '#1d6b3f')
b += B(716, 60, 64, 120, '#ffc9c0', 0, INK, 2) + T(748, 120, 'plasma', 13, 700)
b += O(520, 250, 40, SUN, INK, 2) + T(520, 244, 'Na⁺/K⁺', 14, 700) + T(520, 262, 'pump', 14, 700) + _ba(562, 236, 640, 210, c='#1d6b3f') + T(660, 232, '3 Na⁺ out', 15, 700, '#1d6b3f', 'start')
b += _ba(478, 264, 400, 290, c='#a3261a') + T(380, 300, '2 K⁺ in', 15, 700, '#a3261a', 'end') + T(520, 312, 'uses ATP', 14)
b += B(20, 336, 760, 72, BY, 12) + T(400, 356, 'Water follows salt by osmosis.', 17, 700) + T(400, 386, 'Osmolality ≈ 2 × Na + glucose + urea  (usual 275 to 295)', 17)
save('bc08-water', 8, 'Water and salts inside and outside cells', 'About 60% of the weight of an adult man is water. About two thirds is inside cells, rich in potassium, about 140 to 150 mmol per litre. About one third is outside cells, including the plasma, rich in sodium, about 140. The sodium-potassium pump uses ATP to move 3 sodium out and 2 potassium in. Water follows salt by osmosis. Osmolality is about 2 times sodium plus glucose plus urea, usually 275 to 295.', b, 420)

b = T(400, 26, 'Urea and creatinine: two tests, two stories', 22, 700)
b += _bc(12, 52, 380, 170, 'Urea', 'made in the liver from protein|also high in dehydration,|gut bleeding, steroids, fever', BY, NAVY, 15.5)
b += _bc(408, 52, 380, 170, 'Creatinine', 'made steadily by muscle|low in thin, old, small people|compare with the earlier value', BB, NAVY, 15.5)
b += B(12, 236, 776, 160, BR, 14, '#a3261a', 2) + T(400, 260, 'Acute kidney injury (KDIGO, 2012): any one of', 18, 700, '#a3261a')
for i, s in enumerate(['creatinine up 26.5 µmol/L|or more within 48 hours', 'creatinine 1.5 times|its baseline within 7 days', 'urine below 0.5 mL/kg/hour|for 6 hours']): x = 30+i*252; b += B(x, 284, 236, 96, '#fff', 12, INK, 1.5) + T(x+118, 332, s, 15.5, 700)
save('bc08-kidney', 8, 'Urea, creatinine and acute kidney injury', 'Urea is made in the liver from protein and is also high in dehydration, gut bleeding, steroids and fever. Creatinine is made steadily by muscle; it is low in thin, old and small people, so compare with the earlier value. Acute kidney injury by KDIGO 2012 is any one of: creatinine up 26.5 micromol per litre or more within 48 hours; creatinine 1.5 times its baseline within 7 days; urine below 0.5 mL per kg per hour for 6 hours.', b, 410)

b = T(400, 26, 'Liver tests in three groups', 22, 700)
for i, (h, t, s, f, hf) in enumerate([('Damage', 'ALT, AST', 'liver cell pattern:|ALT very high', BR, '#a3261a'), ('Flow of bile', 'ALP, GGT|and bilirubin', 'bile duct pattern:|ALP high, itching,|pale stool', BY, '#7a5b00'), ('Function', 'albumin, INR|and glucose', 'INR changes fast;|albumin slowly', BG, '#1d6b3f')]):
    x = 12+i*263; b += _bc(x, 52, 250, 250, h, '', f, hf) + _bpill(x+125, 136, 190, t.split('|')[0], '#fff', 17) + (T(x+125, 172, t.split('|')[1], 16, 700) if '|' in t else '') + T(x+125, 240, s, 15.5)
b += T(400, 326, 'A rising INR with a falling ALT in acute liver failure: few cells left. Call for help.', 16, 700, '#a3261a')
save('bc08-liver', 8, 'Three groups of liver tests', 'Damage: ALT and AST; in the liver cell pattern ALT is very high. Flow of bile: ALP, GGT and bilirubin; in the bile duct pattern ALP is high, with itching and pale stool. Function: albumin, INR and glucose; INR changes fast, albumin slowly. A rising INR with a falling ALT in acute liver failure means few cells are left.', b, 344)

b = T(400, 26, 'Three questions for a blood gas', 22, 700)
for i, (qq, s) in enumerate([('pH', 'below 7.35: acidosis|above 7.45: alkalosis'), ('CO₂', '35 to 45 mmHg|controlled by the lungs'), ('HCO₃⁻', '22 to 26 mmol/L|controlled by the kidneys')]):
    x = 12+i*263; b += B(x, 52, 250, 110, BB, 12) + _bn(x+28, 80, i+1) + T(x+140, 80, qq, 20, 700) + T(x+125, 128, s, 15)
b += B(12, 176, 383, 96, BR, 12) + T(203, 200, 'Respiratory acidosis', 17, 700) + T(203, 236, 'CO₂ high: too little breathing|(opioids, weak lungs)', 14.5)
b += B(405, 176, 383, 96, BB, 12) + T(596, 200, 'Respiratory alkalosis', 17, 700) + T(596, 236, 'CO₂ low: too much breathing|(fear, high altitude)', 14.5)
b += B(12, 282, 383, 96, BR, 12) + T(203, 306, 'Metabolic acidosis', 17, 700) + T(203, 342, 'HCO₃⁻ low: DKA, lactate,|diarrhoea, kidney failure', 14.5)
b += B(405, 282, 383, 96, BB, 12) + T(596, 306, 'Metabolic alkalosis', 17, 700) + T(596, 342, 'HCO₃⁻ high: long vomiting,|some diuretics', 14.5)
b += B(12, 390, 776, 44, BY, 10) + T(400, 412, 'Metabolic acidosis? Anion gap = Na − (Cl + HCO₃). High gap: an acid was added.', 16, 700)
save('bc08-gas', 8, 'Reading a blood gas', 'Three questions: is the pH below 7.35, acidosis, or above 7.45, alkalosis? Is the CO2, usual 35 to 45 mmHg and controlled by the lungs, out of range in the direction that explains it? Is the bicarbonate, usual 22 to 26 mmol per litre and controlled by the kidneys? Four boxes: respiratory acidosis, CO2 high from too little breathing; respiratory alkalosis, CO2 low from too much breathing; metabolic acidosis, bicarbonate low in DKA, lactate, diarrhoea and kidney failure; metabolic alkalosis, bicarbonate high in long vomiting and with some diuretics. In metabolic acidosis, the anion gap is sodium minus chloride plus bicarbonate; a high gap means an acid was added.', b, 448)

b = T(400, 26, 'Three common pictures', 22, 700)
for i, (h, lost, ph, k, f, hf) in enumerate([('Diarrhoea', 'loses water, Na⁺,|K⁺ and HCO₃⁻', 'acidosis,|normal anion gap', 'K⁺ low', BY, '#7a5b00'),
                                          ('Long vomiting', 'loses water,|acid and Cl⁻', 'alkalosis,|Cl⁻ very low', 'K⁺ low', BB, NAVY),
                                          ('Kidney failure', 'keeps acid, K⁺,|phosphate, urea', 'acidosis,|high anion gap', 'K⁺ HIGH', BR, '#a3261a')]):
    x = 12+i*263; b += _bc(x, 52, 250, 290, h, '', f, hf) + T(x+125, 124, lost, 16) + _ba(x+125, 160, x+125, 188) + T(x+125, 222, ph, 17, 700) + _bpill(x+125, 296, 140, k, '#fff' if 'HIGH' not in k else '#ffc9c0', 17)
b += T(400, 366, 'Stool contains bicarbonate; vomit contains acid.', 17, 700, '#41536b')
save('bc08-losses', 8, 'Diarrhoea, vomiting and kidney failure', 'Diarrhoea loses water, sodium, potassium and bicarbonate, giving acidosis with a normal anion gap and low potassium. Long vomiting loses water, acid and chloride, giving alkalosis with very low chloride and low potassium. Kidney failure keeps acid, potassium, phosphate and urea, giving acidosis with a high anion gap and high potassium. Stool contains bicarbonate; vomit contains acid.', b, 384)

b = T(400, 26, 'How oral rehydration solution works', 22, 700)
b += B(12, 52, 230, 250, BY, 12) + T(127, 74, 'Inside the gut', 16, 700) + B(250, 52, 120, 250, '#ffd2c2', 12, INK, 2) + T(310, 74, 'Gut cell', 16, 700) + B(378, 52, 150, 250, '#fde0e0', 12) + T(453, 74, 'Blood', 16, 700)
b += O(80, 140, 16, SUN, INK, 1.5) + T(80, 140, 'G', 13, 700) + O(130, 124, 12, SKY) + T(130, 124, 'Na', 10, 700, '#fff') + O(130, 156, 12, SKY) + T(130, 156, 'Na', 10, 700, '#fff')
b += B(232, 112, 36, 56, MINT, 8, INK, 2) + T(250, 100, 'SGLT1', 13, 700) + _ba(156, 140, 228, 140) + _ba(272, 140, 400, 140)
b += T(127, 196, '1 glucose|with 2 sodium', 15, 700) + O(80, 250, 10, '#9fd0f5') + O(110, 262, 10, '#9fd0f5') + T(160, 256, 'water', 15, 700, SKY, 'start') + _ba(150, 280, 420, 280, c=SKY, dash='8 6') + T(453, 250, 'water follows|by osmosis', 14.5, 700, SKY)
b += T(270, 330, 'It still works in cholera.', 16, 700, '#1d6b3f')
b += B(548, 52, 240, 300, BB, 12) + T(668, 74, 'Low-osmolarity ORS', 16, 700) + T(668, 96, 'mmol/L (WHO and UNICEF)', 13.5, 400, '#41536b')
for i, (nm, v, f) in enumerate([('Sodium', 75, SKY), ('Chloride', 65, MINT), ('Glucose', 75, SUN), ('Potassium', 20, HOT), ('Citrate', 10, '#b7a6ea')]):
    y = 124+i*38; b += T(640, y, nm, 15, 700, INK, 'end') + B(648, y-12, v*1.4, 24, f, 4) + T(652+v*1.4, y, str(v), 14, 700, INK, 'start')
b += T(668, 326, 'Total 245 mOsm/L', 16, 700)
b += B(12, 366, 776, 44, BR, 10) + T(400, 388, 'Mix with exactly the water on the packet. Too much sugar draws water into the gut.', 15.5, 700, '#a3261a')
save('bc08-ors', 8, 'Glucose-sodium transport and ORS', 'Inside the gut, the transporter SGLT1 carries one glucose with two sodium into the gut cell, and on into the blood. Water follows by osmosis. It still works in cholera. Low-osmolarity ORS of WHO and UNICEF has, in mmol per litre, sodium 75, chloride 65, glucose 75, potassium 20 and citrate 10, a total of 245 mOsm per litre. Mix it with exactly the water on the packet; too much sugar draws water into the gut.', b, 424)

# ---------- 9 ----------
b = T(400, 26, 'The body changes its fuel, step by step', 22, 700)
cols = [('Fed', '0 to 4 hours', 'glucose|from food', SUN), ('Early fast', '4 to 24 hours', 'liver|glycogen', '#ffb38a'), ('Fasting', '1 to 3 days', 'new glucose|from muscle|protein', HOT), ('Starvation', 'days to weeks', 'ketones|from fat', MINT), ('Late', 'weeks', 'organ protein:|danger', '#d6c8f5')]
for i, (h, t, s, f) in enumerate(cols):
    x = 12+i*156; b += B(x, 52, 148, 230, f, 12, INK, 1.5) + T(x+74, 78, h, 17, 700) + T(x+74, 102, t, 13.5, 400, '#41536b') + T(x+74, 186, s, 16, 700)
b += _ba(30, 304, 770, 304, w=4) + T(400, 326, 'time without food', 15, 700, '#41536b')
b += B(12, 346, 776, 64, BB, 12) + T(400, 366, 'Red cells always need glucose. Ketones spare muscle protein.', 16, 700) + T(400, 392, 'Children have small stores and become hypoglycaemic sooner.', 16)
save('bc09-phases', 9, 'Fuels from the fed state to starvation', 'Five stages over time without food. Fed, 0 to 4 hours: glucose from food. Early fast, 4 to 24 hours: liver glycogen. Fasting, 1 to 3 days: new glucose from muscle protein. Starvation, days to weeks: ketones from fat. Late, weeks: organ protein, which is dangerous. Red cells always need glucose; ketones spare muscle protein. Children have small stores and become hypoglycaemic sooner.', b, 424)

b = T(400, 26, 'Severe acute malnutrition: a body that has slowed down', 21, 700)
for i, (h, s, c, f) in enumerate([('Less heat', 'keep warm,|feed at night', 'hypothermia', BB), ('Tiny stores', 'feed every|2 to 3 hours', 'hypoglycaemia', BY), ('Slow Na⁺/K⁺ pump', 'low-sodium fluid,|extra potassium', 'Na⁺ in, K⁺ out', BR),
                                  ('Thin heart', 'no fast drips,|little salt', 'heart failure', BR), ('Weak gut and liver', 'F-75 first,|then F-100 or RUTF', 'poor absorption', BG), ('Weak immunity', 'antibiotics by|the protocol', 'infection without fever', BP)]):
    x, y = 12+(i % 3)*263, 52+(i//3)*170; b += _bc(x, y, 250, 158, h, '', f) + _bpill(x+125, y+66, 210, c, '#fff', 15) + T(x+125, y+120, s, 15.5)
b += T(400, 404, 'WHO, 2013 and 2023: rehydrate and feed slowly.', 17, 700, '#a3261a')
save('bc09-adapt', 9, 'Reductive adaptation in severe acute malnutrition', 'Six cards. Less heat: hypothermia, so keep warm and feed at night. Tiny stores: hypoglycaemia, so feed every 2 to 3 hours. Slow sodium-potassium pump: sodium moves into cells and potassium out, so give low-sodium fluid and extra potassium. Thin heart: heart failure, so no fast drips and little salt. Weak gut and liver: poor absorption, so F-75 first, then F-100 or RUTF. Weak immunity: infection without fever, so antibiotics by the protocol. WHO 2013 and 2023: rehydrate and feed slowly.', b, 420)

b = T(400, 26, 'Refeeding: insulin pulls salts into cells', 22, 700)
b += _bc(12, 52, 200, 120, 'Food again', 'after starvation:|insulin rises', BY, NAVY, 16) + _ba(214, 112, 262, 160)
b += B(270, 52, 300, 250, '#fde0e0', 16, '#a3261a', 2) + T(420, 74, 'Blood: levels fall', 16, 700, '#a3261a')
b += O(420, 210, 74, BG, INK, 2.5) + T(420, 200, 'Cell', 17, 700) + T(420, 226, 'builds, uses ATP', 13.5)
for i, (s, x, y) in enumerate([('phosphate', 300, 108), ('potassium', 470, 108), ('magnesium', 300, 274), ('thiamine used', 494, 274)]): b += _bpill(x, y, 124, s, SUN if i < 3 else '#d6c8f5', 14, 28) + _ba(x+(30 if x < 420 else -30), y+(18 if y < 200 else -18), 420+(-30 if x < 420 else 30), 210+(-46 if y < 200 else 46), w=3)
b += _bc(588, 52, 200, 150, 'Kidney', 'keeps sodium|and water:|oedema', BB, NAVY, 15.5)
b += B(12, 316, 776, 96, BR, 12, '#a3261a', 2) + T(400, 338, 'Days 2 to 5: weakness, failing breathing, heart failure, confusion, fits', 16, 700, '#a3261a')
b += T(400, 372, 'Prevent: know the risk, check salts before and daily, thiamine,|start feeding slowly, watch weight and fluid', 15.5)
save('bc09-refeed', 9, 'Refeeding syndrome', 'Food after starvation makes insulin rise. Cells take phosphate, potassium and magnesium from the blood and use up thiamine, so blood levels fall. The kidney keeps sodium and water, causing oedema. In days 2 to 5 this causes weakness, failing breathing, heart failure, confusion and fits. To prevent it: know the risk, check salts before and daily, give thiamine, start feeding slowly, and watch weight and fluid.', b, 426)
