"""Own diagrams for CRT101 Critical Thinking and Study Skills. Loaded by figures.py."""
import math as _m
KG, KR, KB, KY, KP = '#dff3e6', '#fde3de', '#e3effc', '#fff4cc', '#ece6fb'
KRED, KGRN, KBRN = '#a3261a', '#1d6b3f', '#7a5b00'
def _kc(x, y, w, h, head, txt, f=KB, hf=NAVY, z=16, hz=17):
    return B(x, y, w, h, f, 12) + B(x, y, w, 38, hf, 12) + B(x, y+26, w, 12, hf, 0) + T(x+w/2, y+19, head, hz, 700, '#fff') + (T(x+w/2, y+38+(h-38)/2, txt, z) if txt else '')
def _ka(*p, c=INK, w=4, dash=''): return L(*p, c=c, w=w, arr=True, dash=dash)
def _kn(x, y, n, f=HOT, r=15): return O(x, y, r, f, '#fff', 2) + T(x, y, str(n), 15, 700, '#fff')
def _kp(x, y, w, s, f=KY, z=16, h=34): return B(x-w/2, y-h/2, w, h, f, h/2, INK, 1.5) + T(x, y, s, z, 700)

# ---------- 1 ----------
b = T(400, 26, 'Two kinds of thinking', 22, 700)
b += _kc(12, 50, 380, 250, 'Fast (System 1)', '', KY, KBRN) + _kc(408, 50, 380, 250, 'Slow (System 2)', '', KB, NAVY)
for i, (a1, a2) in enumerate([('automatic, no effort', 'careful, step by step'), ('reads a face, 2 + 2', 'checks a dose or an argument'), ('right in what we know well', 'finds errors, solves new problems'), ('jumps to conclusions', 'slow and tiring; we skip it')]):
    ky = 116+i*48; b += O(36, ky, 8, HOT) + T(54, ky, a1, 16.5, 400, INK, 'start') + O(432, ky, 8, SKY) + T(450, ky, a2, 16.5, 400, INK, 'start')
b += B(12, 314, 776, 78, KR, 12) + T(400, 336, 'Slow down when:', 17, 700, KRED) + T(400, 366, 'the situation is new  •  you are tired or rushed  •  a first idea stops you looking further', 15.5)
save('cr01-systems', 1, 'Fast and slow thinking', 'Two cards. Fast thinking, system 1, is automatic and needs no effort, like reading a face or 2 plus 2; it is right in what we know well, but jumps to conclusions. Slow thinking, system 2, is careful and step by step, like checking a dose or an argument; it finds errors and solves new problems, but it is slow and tiring, and we skip it. Slow down when the situation is new, when you are tired or rushed, or when a first idea stops you looking further.', b, 404)

b = T(400, 26, 'Nine standards of clear thinking', 22, 700)
stds = [('Clarity', 'Can you give|an example?', KB), ('Accuracy', 'Is it true?|How can we check?', KG), ('Precision', 'Can you be|more exact?', KY), ('Relevance', 'Does it help with|this problem?', KP), ('Depth', 'What makes it|hard?', KR),
        ('Breadth', 'Is there another|point of view?', KB), ('Logic', 'Does it follow|from the evidence?', KG), ('Significance', 'Is this the most|important thing?', KY), ('Fairness', 'Am I fair to|everyone involved?', KP)]
for i, (hh, ss, ff) in enumerate(stds):
    kx, ky = 12+(i % 3)*263, 50+(i//3)*116; b += B(kx, ky, 250, 106, ff, 12) + T(kx+125, ky+24, hh, 18, 700) + T(kx+125, ky+68, ss, 15.5)
b += T(400, 412, 'Choose the two or three that fit the situation. (Paul and Elder)', 15.5, 700, '#41536b')
save('cr01-standards', 1, 'Standards of clear thinking', 'Nine cards, each a standard with its question. Clarity: can you give an example? Accuracy: is it true, how can we check? Precision: can you be more exact? Relevance: does it help with this problem? Depth: what makes it hard? Breadth: is there another point of view? Logic: does it follow from the evidence? Significance: is this the most important thing? Fairness: am I fair to everyone involved? Choose the two or three that fit the situation, after Paul and Elder.', b, 428)

b = T(400, 26, 'From a weak question to a better one', 22, 700)
rows = [('"Are you OK?"', 'closed and vague', '"How has your breathing been|since this morning?"'),
        ('"You took your tablets,|didn\'t you?"', 'leading', '"Which tablets did you take|yesterday, and when?"'),
        ('"Why didn\'t you|come earlier?"', 'sounds like blame', '"What made it hard|to come earlier?"')]
for i, (w1, pr, w2) in enumerate(rows):
    ky = 52+i*112; b += B(12, ky, 250, 96, KR, 12) + T(137, ky+48, w1, 16) + _kp(400, ky+30, 200, pr, '#fff', 14.5, 30) + _ka(280, ky+60, 520, ky+60) + B(538, ky, 250, 96, KG, 12) + T(663, ky+48, w2, 16)
b += T(400, 404, 'Who? What? When? Where? Why? How?', 18, 700, NAVY)
save('cr01-questions', 1, 'Better questions', 'Three weak questions changed into better ones. Are you OK, which is closed and vague, becomes: how has your breathing been since this morning? You took your tablets, did not you, which is leading, becomes: which tablets did you take yesterday, and when? Why did not you come earlier, which sounds like blame, becomes: what made it hard to come earlier? Below: who, what, when, where, why, how.', b, 420)

# ---------- 2 ----------
b = T(400, 26, 'We forget fast, unless we use the memory', 22, 700)
ox, oy, W, H = 90, 330, 660, 240
b += L(ox, oy, ox+W, oy, w=3) + L(ox, oy, ox, oy-H, w=3) + T(ox+W/2, oy+30, 'Days after learning', 16, 700) + T(ox-6, oy-H-22, 'How much we remember', 15, 700, INK, 'start')
for k in range(0, 31, 5): b += T(ox+k*22, oy+14, str(k), 13)
pts = []
for d in range(0, 31): pts += [ox+d*22, oy-H*(0.25+0.75*_m.exp(-d/2.2)) if True else 0]
b += L(*pts, c=HOT, w=4, dash='8 6')
pts2 = []; base = 1.0; t0 = 0
for d in range(0, 31):
    if d in (1, 3, 8, 18): base = 1.0; t0 = d
    tau = {0: 2.2, 1: 5, 3: 10, 8: 30, 18: 80}[max(k for k in (0, 1, 3, 8, 18) if k <= d)]
    pts2 += [ox+d*22, oy-H*(0.25+0.75*_m.exp(-(d-t0)/tau))]
b += L(*pts2, c=SKY, w=4)
for d in (1, 3, 8, 18): b += O(ox+d*22, oy-H, 7, SKY, '#fff', 2)
b += B(470, 150, 270, 70, '#fff', 10, INK, 1.5) + L(486, 172, 526, 172, c=HOT, w=4, dash='8 6') + T(536, 173, 'no practice', 15, 400, INK, 'start') + L(486, 200, 526, 200, c=SKY, w=4) + T(536, 201, 'recall on days 1, 3, 8, 18', 15, 400, INK, 'start')
b += T(400, 392, 'A drawing of the idea, not real data. After Ebbinghaus, 1885.', 14.5, 400, '#41536b')
save('cr02-forgetting', 2, 'The forgetting curve', 'A drawing of an idea, not real data. Without practice, memory falls fast in the first days and then more slowly. With recall practice on days 1, 3, 8 and 18, memory goes back up each time and falls more slowly after each practice. After Ebbinghaus, 1885.', b, 408)

b = T(400, 26, 'Study methods by usefulness (Dunlosky and colleagues, 2013)', 20, 700)
for i, (hh, items, ff, hf) in enumerate([('High', 'Practice testing|(recall)||Spacing over days', KG, KGRN), ('Moderate', 'Explaining why|Self-explanation|Interleaving', KY, KBRN), ('Low', 'Summarising|Highlighting|Rereading', KR, KRED)]):
    kx = 12+i*263; b += _kc(kx, 52, 250, 230, hh, items, ff, hf, 17, 19)
b += B(12, 298, 776, 70, KB, 12) + T(400, 318, 'Copying notes again is close to rereading.', 16, 700) + T(400, 346, 'Close the book, write what you remember, then check.', 16)
save('cr02-methods', 2, 'How useful study methods are', 'Three columns from the review by Dunlosky and colleagues, 2013. High usefulness: practice testing, also called recall, and spacing over days. Moderate: explaining why, self-explanation and interleaving. Low: summarising, highlighting and rereading. Copying notes again is close to rereading; close the book, write what you remember, then check.', b, 384)

b = T(400, 26, 'One topic, four short sessions', 22, 700)
b += L(60, 150, 760, 150, w=4)
for i, (kx, d, s, mn) in enumerate([(90, 'Day 0', 'Blank page,|then check', '15 min'), (260, 'Day 2 or 3', '5 questions|from memory', '10 min'), (450, 'Day 7', 'Explain it|or draw it', '10 min'), (700, 'Day 21 to 28', 'Mixed questions', '10 min')]):
    b += O(kx, 150, 14, [HOT, SUN, SKY, MINT][i], INK, 2) + T(kx, 112, d, 16, 700) + B(kx-74, 184, 148, 86, KB, 10) + T(kx, 214, s, 15.5) + T(kx, 256, mn, 14.5, 700, '#41536b')
b += B(12, 294, 776, 64, KY, 12) + T(400, 314, '45 minutes in all: less than one long night, and it lasts much longer.', 16, 700) + T(400, 340, 'Spacing: Cepeda and colleagues, 2006.', 14.5, 400, '#41536b')
save('cr02-spacing', 2, 'A spaced study plan', 'A timeline for one topic. Day 0: blank page then check, 15 minutes. Day 2 or 3: five questions from memory, 10 minutes. Day 7: explain it or draw it, 10 minutes. Day 21 to 28: mixed questions, 10 minutes. 45 minutes in all, less than one long night, and it lasts much longer. Source: Cepeda and colleagues, 2006.', b, 372)

# ---------- 3 ----------
b = T(400, 26, 'Four kinds of statements', 22, 700)
for i, (hh, ss, ex, ff, hf) in enumerate([('Fact', 'can be checked|and is true', '"Fever of 38.2 °C|the next day."', KG, KGRN), ('Opinion', 'what a person|thinks or prefers', '"Natural immunity|is always better."', KY, KBRN),
                                          ('Assumption', 'taken as true|without checking', 'The fever was|caused by the vaccine', KP, NAVY), ('Conclusion', 'what you are|asked to accept', '"No vaccine|before two."', KR, KRED)]):
    kx = 12+i*197; b += _kc(kx, 50, 186, 270, hh, '', ff, hf) + T(kx+93, 128, ss, 16, 700) + L(kx+20, 170, kx+166, 170, w=1) + T(kx+93, 236, ex, 15, 400, '#41536b')
b += T(400, 344, 'Ask: can it be checked? Who says it? What is not said?', 16, 700, NAVY)
save('cr03-kinds', 3, 'Facts, opinions, assumptions and conclusions', 'Four cards. A fact can be checked and is true, such as a fever of 38.2 degrees the next day. An opinion is what a person thinks or prefers, such as natural immunity is always better. An assumption is taken as true without checking, such as that the fever was caused by the vaccine. A conclusion is what you are asked to accept, such as no vaccine before two. Ask: can it be checked, who says it, and what is not said?', b, 362)

b = T(400, 26, 'The parts of an argument', 22, 700)
b += B(250, 50, 300, 60, NAVY, 12) + T(400, 80, 'CLAIM: what to believe or do', 17, 700, '#fff')
for i, (kx, s) in enumerate([(120, 'Reason 1'), (400, 'Reason 2'), (680, 'Reason 3')]):
    b += B(kx-100, 160, 200, 52, KB, 10, INK, 1.5) + T(kx, 186, s, 17, 700) + _ka(kx, 158, 400 + (kx-400)*0.4, 114) + B(kx-100, 250, 200, 52, KG, 10) + T(kx, 276, 'Evidence', 16, 700) + _ka(kx, 248, kx, 216)
b += B(20, 330, 360, 56, '#fff', 10, INK, 2) + f'<rect x="20" y="330" width="360" height="56" rx="10" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="7 6"/>' + T(200, 358, 'Hidden assumption: the link', 16, 700)
b += B(420, 330, 360, 56, KR, 10) + T(600, 358, 'Counter-argument', 16, 700, KRED)
save('cr03-parts', 3, 'Parts of an argument', 'A claim at the top: what to believe or do. Three reasons below it point up to the claim. Under each reason is its evidence. A dashed box shows the hidden assumption, the link that is not said. Another box shows the counter-argument. After Toulmin, 1958.', b, 400)

b = T(400, 26, 'Argument map of the vaccine message', 22, 700)
b += B(200, 50, 400, 56, KR, 12, KRED, 2) + T(400, 78, 'No measles vaccine before age two', 17, 700, KRED)
for i, (kx, rs, ev, ef) in enumerate([(140, 'A neighbour\'s baby|had a fever', 'one story', KY), (400, 'Natural immunity|is always better', 'no evidence', KR), (660, 'Doctors are paid|by companies', 'no evidence', KR)]):
    b += B(kx-118, 148, 236, 68, KB, 10, INK, 1.5) + T(kx, 182, rs, 15.5) + _ka(kx, 146, 400+(kx-400)*0.45, 110) + _kp(kx, 262, 170, ev, ef, 15, 32) + _ka(kx, 246, kx, 220)
b += f'<rect x="20" y="300" width="370" height="84" rx="10" fill="#fff" stroke="{INK}" stroke-width="2" stroke-dasharray="7 6"/>' + T(205, 342, 'Hidden: the vaccine caused the fever;|a short fever is worse than measles', 15)
b += B(410, 300, 370, 84, KG, 10) + T(595, 326, 'Objection', 16, 700, KGRN) + T(595, 358, 'Measles can kill; fever after|the vaccine is usually short', 15)
save('cr03-map', 3, 'An argument map', 'The claim at the top: no measles vaccine before age two. Three reasons: a neighbour baby had a fever, with one story as evidence; natural immunity is always better, with no evidence; doctors are paid by companies, with no evidence. Hidden assumptions: the vaccine caused the fever, and a short fever is worse than measles. Objection: measles can kill, and fever after the vaccine is usually short.', b, 400)

# ---------- 4 ----------
b = T(400, 26, 'Common thinking biases in care', 22, 700)
bias = [('Confirmation', 'sees only what fits|the first idea'), ('Anchoring', 'the first number|or label sticks'), ('Availability', 'the last case|seems common'), ('Premature closure', 'stops thinking|once there is an answer'),
        ('First impression', 'one feature colours|the whole person'), ('Stereotyping', 'judges a person|by a group'), ('Overconfidence', 'more sure than|the evidence allows'), ('Protect yourself', 'What else could it be?|Which fact does not fit?')]
for i, (hh, ss) in enumerate(bias):
    kx, ky = 12+(i % 4)*197, 50+(i//4)*170; ff = KG if i == 7 else [KR, KY, KB, KP][i % 4]
    b += _kc(kx, ky, 186, 156, hh, ss, ff, KGRN if i == 7 else NAVY, 15, 15.5)
b += T(400, 400, 'Everyone has biases, including experts. (Croskerry, 2003)', 15, 700, '#41536b')
save('cr04-bias', 4, 'Thinking biases in care', 'Seven biases. Confirmation: sees only what fits the first idea. Anchoring: the first number or label sticks. Availability: the last case seems common. Premature closure: stops thinking once there is an answer. First impression: one feature colours the whole person. Stereotyping: judges a person by a group. Overconfidence: more sure than the evidence allows. To protect yourself ask: what else could it be, and which fact does not fit? Everyone has biases, including experts, Croskerry 2003.', b, 416)

b = T(400, 26, 'Eight faulty arguments', 22, 700)
fal = [('False cause', '"After the gel,|infections rose."'), ('False choice', '"Close on Fridays|or burn out."'), ('Attack on the person', '"She failed her|examination."'), ('Appeal to popularity', '"Everyone uses|this herb."'),
       ('False authority', '"A footballer says|this tea cures."'), ('Straw man', '"So you think|we are all dirty!"'), ('Hasty generalisation', '"My uncle smoked|and lived to 90."'), ('Slippery slope', '"One relative tonight,|a full ward soon."')]
for i, (hh, ss) in enumerate(fal):
    kx, ky = 12+(i % 4)*197, 50+(i//4)*170; b += _kc(kx, ky, 186, 156, hh, ss, [KR, KY, KB, KP][(i+i//4) % 4], NAVY, 15, 14.5)
b += B(12, 386, 776, 44, KG, 10) + T(400, 408, 'Reply: show you heard  →  ask a question  →  offer a better way to find out', 16, 700, KGRN)
save('cr04-fallacies', 4, 'Faulty arguments', 'Eight cards with examples. False cause: after the gel, infections rose. False choice: close on Fridays or burn out. Attack on the person: she failed her examination. Appeal to popularity: everyone uses this herb. False authority: a footballer says this tea cures. Straw man: so you think we are all dirty. Hasty generalisation: my uncle smoked and lived to 90. Slippery slope: one relative tonight, a full ward soon. Reply: show you heard, ask a question, offer a better way to find out.', b, 444)

# ---------- 5 ----------
b = T(400, 26, 'SIFT: four moves before you believe or share', 21, 700)
for i, (ll, hh, ss, ff) in enumerate([('S', 'Stop', 'Afraid, angry,|very happy?|Wait.', KR), ('I', 'Investigate|the source', 'Who is behind it?|What do others|say about them?', KY), ('F', 'Find better|coverage', 'What do several|trusted sources|say?', KB), ('T', 'Trace', 'Go back to the|first place of the|claim or photo', KG)]):
    kx = 12+i*197; b += B(kx, 50, 186, 290, ff, 14) + O(kx+93, 100, 34, NAVY) + T(kx+93, 100, ll, 30, 700, '#fff') + T(kx+93, 172, hh, 18, 700) + T(kx+93, 266, ss, 15.5) + (_ka(kx+188, 100, kx+196, 100) if i < 3 else '')
b += T(400, 364, 'Leave the page: read what others say about the source. (Caulfield; Wineburg and McGrew, 2019)', 14.5, 700, '#41536b')
save('cr05-sift', 5, 'The four moves of SIFT', 'Four moves. S, stop: are you afraid, angry or very happy? Wait. I, investigate the source: who is behind it, and what do others say about them? F, find better coverage: what do several trusted sources say? T, trace: go back to the first place of the claim or photo. Leave the page and read what others say about the source. After Caulfield, and Wineburg and McGrew, 2019.', b, 380)

b = T(400, 26, 'Three questions about any source', 22, 700)
for i, (hh, ss, ex, ff, hf) in enumerate([('Expertise', 'Does this person|know this field?', 'An engineer on blood|pressure: no', KB, NAVY), ('Evidence', 'What is the claim|based on?', 'A story, or|a study you can find?', KG, KGRN), ('Interests', 'Who gains if|I believe it?', 'A page that sells|the product', KR, KRED)]):
    kx = 12+i*263; b += _kc(kx, 50, 250, 270, hh, '', ff, hf) + T(kx+125, 130, ss, 17, 700) + L(kx+24, 180, kx+226, 180, w=1) + T(kx+125, 246, ex, 15, 400, '#41536b')
b += T(400, 344, 'An interest does not make a claim false. Look for an independent source.', 16, 700, NAVY)
save('cr05-three', 5, 'Expertise, evidence and interests', 'Three cards. Expertise: does this person know this field? An engineer on blood pressure does not. Evidence: what is the claim based on, a story or a study you can find? Interests: who gains if I believe it, for example a page that sells the product. An interest does not make a claim false; look for an independent source.', b, 362)

b = T(400, 26, 'The ladder of evidence for treatments', 22, 700)
steps = [('Systematic review of good trials', KGRN), ('Randomised controlled trial', '#2f8f5b'), ('Cohort study', '#5f9f3a'), ('Case-control study', '#b58a12'), ('Case series or case report', '#c9671f'), ('Expert opinion; personal stories', KRED)]
for i, (s, c) in enumerate(steps):
    w = 330+i*60; kx = 420-w/2; ky = 50+i*56; b += B(kx, ky, w, 48, c, 10) + T(420, ky+24, s, 17, 700, '#fff')
b += _ka(48, 370, 48, 70, c=INK, w=4) + T(60, 64, 'stronger', 15, 700, INK, 'start')
b += T(400, 404, 'Adapted from the Oxford levels of evidence, 2011. A story is a reason to ask, not to answer.', 14.5, 700, '#41536b')
save('cr05-ladder', 5, 'The ladder of evidence', 'Six steps from strongest at the top to weakest at the bottom: systematic review of good trials; randomised controlled trial; cohort study; case-control study; case series or case report; expert opinion and personal stories. Adapted from the Oxford levels of evidence, 2011. A story is a reason to ask, not to answer.', b, 420)

# ---------- 6 ----------
def _people(kx0, ky0, n_bad, cols=10, rows=10, s=22):
    g = ''
    for k in range(cols*rows):
        cx, cy = kx0+(k % cols)*s, ky0+(k//cols)*s; g += O(cx, cy, 7.5, HOT if k < n_bad else '#c9d3df')
    return g
b = T(400, 26, 'Strokes in 100 people over 5 years', 22, 700)
b += T(180, 62, 'Old tablet: 2 in 100', 17, 700) + _people(80, 90, 2) + T(620, 62, 'New tablet: 1 in 100', 17, 700) + _people(520, 90, 1)
b += B(12, 318, 250, 92, KR, 12) + T(137, 340, 'Relative reduction', 15.5, 700) + T(137, 376, '(2 − 1) ÷ 2 = 50%', 18, 700, KRED)
b += B(275, 318, 250, 92, KB, 12) + T(400, 340, 'Absolute reduction', 15.5, 700) + T(400, 376, '2% − 1% = 1 point', 18, 700, NAVY)
b += B(538, 318, 250, 92, KG, 12) + T(663, 340, 'Number needed to treat', 15.5, 700) + T(663, 376, '100 ÷ 1 = 100', 18, 700, KGRN)
save('cr06-risk', 6, 'Relative and absolute risk', 'Two grids of 100 people each. With the old tablet, 2 in 100 have a stroke in 5 years; with the new tablet, 1 in 100. The relative reduction is 2 minus 1, divided by 2, which is 50 percent. The absolute reduction is 2 percent minus 1 percent, which is 1 percentage point. The number needed to treat is 100 divided by 1, which is 100.', b, 424)

b = T(400, 26, 'Small numbers jump around', 22, 700)
b += T(200, 62, 'Village clinic: 4 babies', 17, 700) + ''.join(O(110+k*60, 120, 22, HOT if k < 2 else '#c9d3df') for k in range(4)) + T(200, 172, '2 low birth weight = 50%', 17, 700, KRED)
b += T(600, 62, 'Town hospital: 400 babies', 17, 700) + ''.join(O(440+(k % 40)*8, 90+(k//40)*8, 3.2, HOT if k < 40 else '#c9d3df') for k in range(400)) + T(600, 192, '40 low birth weight = 10%', 17, 700, NAVY)
b += B(12, 220, 776, 110, KY, 12) + T(400, 246, 'One more or one fewer baby changes the village result by 25 points.', 16, 700) + T(400, 278, 'Ask: how many people stand behind this percentage?', 16) + T(400, 306, 'Add up several months before you judge.', 16)
save('cr06-sample', 6, 'Small samples', 'A village clinic had 4 babies, and 2 had low birth weight: 50 percent. A town hospital had 400 babies, and 40 had low birth weight: 10 percent. One more or one fewer baby changes the village result by 25 points. Ask how many people stand behind a percentage, and add up several months before you judge.', b, 344)

b = T(400, 26, 'The same numbers, two pictures', 22, 700)
for i, (title, ky0, ky1) in enumerate([('Axis starts at 90%: looks huge', 90, 96), ('Axis starts at 0%: honest', 0, 100)]):
    kx0 = 50+i*390; b += T(kx0+160, 64, title, 16, 700, KRED if i == 0 else KGRN)
    b += L(kx0+30, 330, kx0+320, 330, w=2) + L(kx0+30, 330, kx0+30, 90, w=2) + T(kx0+22, 334, f'{ky0}%', 13, 400, INK, 'end') + T(kx0+22, 94, f'{ky1}%', 13, 400, INK, 'end')
    for j, (lb, v, c) in enumerate([('Clinic A', 92, SKY), ('Clinic B', 95, HOT)]):
        hgt = (v-ky0)/(ky1-ky0)*240; bx = kx0+70+j*130; b += B(bx, 330-hgt, 80, hgt, c, 4) + T(bx+40, 322-hgt, f'{v}%', 15, 700) + T(bx+40, 350, lb, 14, 700)
b += T(400, 384, 'Always look where the axis starts.', 16, 700, NAVY)
save('cr06-axis', 6, 'A cut axis', 'Two bar graphs of the same numbers: clinic A 92 percent and clinic B 95 percent. When the axis starts at 90 percent, clinic B looks many times higher. When the axis starts at 0 percent, the bars look almost the same. Always look where the axis starts.', b, 400)

b = T(400, 26, 'A fair test of a treatment', 22, 700)
b += _kp(400, 74, 220, 'Similar patients', '#fff', 17, 40) + _ka(400, 96, 400, 124) + B(310, 128, 180, 44, SUN, 10, INK, 1.5) + T(400, 150, 'Chance decides', 16, 700)
b += _ka(340, 174, 210, 214) + _ka(460, 174, 590, 214)
b += _kc(70, 218, 280, 120, 'Treatment', 'same care and|measurements', KG, KGRN, 15.5) + _kc(450, 218, 280, 120, 'Comparison', 'placebo or usual care,|same measurements', KB, NAVY, 15.5)
b += B(12, 354, 776, 56, KY, 12) + T(400, 382, 'Blinding  •  enough people  •  all results reported', 17, 700)
save('cr06-fair', 6, 'A fair test', 'Similar patients are split into two groups by chance. One group gets the treatment, the other a placebo or usual care, with the same care and the same measurements. Blinding, enough people and reporting all results make the test fair.', b, 424)

# ---------- 7 ----------
b = T(400, 26, 'The clinical reasoning cycle', 22, 700)
cyc = ['Consider the|situation', 'Collect|cues', 'Process the|information', 'Identify the|problem', 'Set|goals', 'Take|action', 'Evaluate', 'Reflect']
cx, cy = 400, 236
b += f'<ellipse cx="{cx}" cy="{cy}" rx="290" ry="150" fill="none" stroke="#c9d3df" stroke-width="10"/>' + O(cx, cy, 66, KB) + T(cx, cy, 'The patient', 18, 700)
for i, s in enumerate(cyc):
    a = -_m.pi/2 + i*2*_m.pi/8; kx, ky = cx+290*_m.cos(a), cy+150*_m.sin(a)
    b += B(kx-78, ky-28, 156, 56, [KY, KG, KB, KP][i % 4], 12, INK, 1.5) + T(kx, ky, s, 14.5, 700) + _kn(kx-78, ky-28, i+1, HOT, 13)
b += T(400, 432, 'After Levett-Jones and colleagues, 2010', 14.5, 400, '#41536b')
save('cr07-cycle', 7, 'The clinical reasoning cycle', 'Eight steps in a circle around the patient: 1 consider the situation, 2 collect cues, 3 process the information, 4 identify the problem, 5 set goals, 6 take action, 7 evaluate, 8 reflect, then back to the start. After Levett-Jones and colleagues, 2010.', b, 446)

b = T(400, 26, 'Cues that fit together make a pattern', 22, 700)
cues = ['Fever 38.4', 'Pulse 112', 'Breathing 24', 'BP 98/60', 'Little urine', '"I feel strange"']
for i, s in enumerate(cues):
    kx, ky = 150, 62+i*44; b += _kp(kx, ky, 200, s, '#fff', 15, 36) + _ka(kx+102, ky, 494, 182, w=2, c='#41536b')
b += B(500, 130, 288, 104, KR, 14, KRED, 2.5) + T(644, 164, 'Possible sepsis', 20, 700, KRED) + T(644, 204, 'call for help now', 16, 700)
b += B(12, 316, 776, 74, KB, 12) + T(400, 338, 'Each number alone: "a little abnormal". Together: danger.', 16, 700) + T(400, 366, 'Then ask: what else could it be? Which cue does not fit?', 15.5)
save('cr07-pattern', 7, 'From cues to a pattern', 'Six cues: fever 38.4, pulse 112, breathing 24, blood pressure 98 over 60, little urine, and the patient saying she feels strange. Together they point to possible sepsis: call for help now. Each number alone looks a little abnormal; together they mean danger. Then ask what else it could be, and which cue does not fit.', b, 404)

b = T(400, 26, 'NEWS2 chart (Royal College of Physicians, 2017)', 20, 700)
hdr = ['', '3', '2', '1', '0', '1', '2', '3']
rowsN = [('Breathing', '≤8', '', '9–11', '12–20', '', '21–24', '≥25'), ('SpO₂ (scale 1)', '≤91', '92–93', '94–95', '≥96', '', '', ''), ('Air or oxygen', '', 'Oxygen', '', 'Air', '', '', ''),
         ('Systolic BP', '≤90', '91–100', '101–110', '111–219', '', '', '≥220'), ('Pulse', '≤40', '', '41–50', '51–90', '91–110', '111–130', '≥131'), ('Consciousness', '', '', '', 'Alert', '', '', 'New confusion|or less alert'), ('Temperature °C', '≤35.0', '', '35.1–36.0', '36.1–38.0', '38.1–39.0', '≥39.1', '')]
cw = [148, 88, 88, 88, 88, 88, 88, 100]; colc = ['#fff', '#f4a3a3', '#ffd29a', '#fff1a8', '#ffffff', '#fff1a8', '#ffd29a', '#f4a3a3']
xs = [12]
for w in cw[:-1]: xs.append(xs[-1]+w)
for j, h in enumerate(hdr): b += B(xs[j], 46, cw[j], 32, NAVY, 0, '#fff', 1) + T(xs[j]+cw[j]/2, 62, h if j else 'Parameter', 15, 700, '#fff')
for i, r in enumerate(rowsN):
    ky = 78+i*42
    for j, v in enumerate(r): b += B(xs[j], ky, cw[j], 42, (colc[j] if v else '#f4f6f9') if j else KB, 0, '#9aa7b8', 1) + T(xs[j]+cw[j]/2, ky+21, v, 13.5 if j else 14.5, 700 if j == 0 else 400)
b += T(400, 392, 'Total 5–6: urgent response   •   7 or more: emergency response   •   3 in one parameter: urgent ward review', 13.5, 700, KRED)
b += T(400, 414, 'For adults only, not in pregnancy or for children. Use the chart of your hospital.', 13.5, 400, '#41536b')
save('cr07-news', 7, 'The NEWS2 chart', 'The National Early Warning Score 2 chart of the Royal College of Physicians, 2017. Breathing: 8 or less scores 3, 9 to 11 scores 1, 12 to 20 scores 0, 21 to 24 scores 2, 25 or more scores 3. Oxygen saturation on scale 1: 91 or less scores 3, 92 to 93 scores 2, 94 to 95 scores 1, 96 or more scores 0. Oxygen scores 2, air 0. Systolic blood pressure: 90 or less scores 3, 91 to 100 scores 2, 101 to 110 scores 1, 111 to 219 scores 0, 220 or more scores 3. Pulse: 40 or less scores 3, 41 to 50 scores 1, 51 to 90 scores 0, 91 to 110 scores 1, 111 to 130 scores 2, 131 or more scores 3. Consciousness: alert 0, new confusion or less alert 3. Temperature: 35.0 or less scores 3, 35.1 to 36.0 scores 1, 36.1 to 38.0 scores 0, 38.1 to 39.0 scores 1, 39.1 or more scores 2. A total of 5 to 6 needs an urgent response, 7 or more an emergency response, and 3 in one parameter an urgent ward review. For adults only, not in pregnancy or for children.', b, 428)

# ---------- 8 ----------
b = T(400, 26, 'Six steps of a good decision', 22, 700)
for i, (hh, ss) in enumerate([('Define', 'What, by when,|who decides?'), ('Collect', 'What do we know|and not know?'), ('List options', 'At least three,|with "wait"'), ('Weigh', 'Benefits, risks,|costs, values'), ('Choose and act', 'The best|option now'), ('Check', 'Did it work?|What will change?')]):
    kx = 12+i*131; b += B(kx, 60, 122, 200, [KB, KG, KY, KP, KR, KB][i], 12) + _kn(kx+61, 86, i+1) + T(kx+61, 130, hh, 15.5, 700) + T(kx+61, 206, ss, 13.5)
b += _ka(720, 270, 720, 300, 80, 300, 80, 270, w=3, dash='7 6') + T(400, 318, 'and round again', 14.5, 700, '#41536b')
b += T(400, 352, 'A good decision can end badly by chance. Judge how it was made.', 16, 700, NAVY)
save('cr08-steps', 8, 'Steps of a good decision', 'Six steps: 1 define what must be decided, by when and who decides; 2 collect what we know and do not know; 3 list at least three options, including wait; 4 weigh benefits, risks, costs and values; 5 choose the best option now and act; 6 check whether it worked and what will change, then round again. A good decision can end badly by chance; judge how it was made.', b, 370)

b = T(400, 26, 'A decision table: score × weight', 22, 700)
cols = [('Option', 260), ('Safety (×3)', 130), ('Cost (×1)', 120), ('Ease (×2)', 120), ('Total', 120)]
xs2 = [24]
for _, w in cols[:-1]: xs2.append(xs2[-1]+w)
for j, (h, w) in enumerate(cols): b += B(xs2[j], 52, w, 40, NAVY, 0, '#fff', 1) + T(xs2[j]+w/2, 72, h, 15.5, 700, '#fff')
opts = [('A. Logbook at the laboratory', '3 → 9', '5 → 5', '4 → 8', '22'), ('B. Laboratory phones', '4 → 12', '4 → 4', '2 → 4', '20'), ('C. Named nurse collects and signs', '5 → 15', '2 → 2', '3 → 6', '23')]
for i, r in enumerate(opts):
    ky = 92+i*60
    for j, v in enumerate(r): b += B(xs2[j], ky, cols[j][1], 60, (KG if i == 2 else '#fff') if j == 4 else (KB if j == 0 else '#fff'), 0, '#9aa7b8', 1) + T(xs2[j]+cols[j][1]/2, ky+30, v, 15 if j == 0 else 16, 700 if j in (0, 4) else 400)
b += T(400, 300, 'The table does not decide for you: it shows why you prefer an option.', 16, 700, NAVY)
save('cr08-table', 8, 'A decision table', 'A table of three options scored on safety with weight 3, cost with weight 1 and ease with weight 2. A, a logbook at the laboratory: safety 3 gives 9, cost 5 gives 5, ease 4 gives 8, total 22. B, the laboratory phones: 12, 4 and 4, total 20. C, a named nurse collects and signs: 15, 2 and 6, total 23, the highest. The table does not decide for you; it shows why you prefer an option.', b, 320)

b = T(400, 26, 'Risk = likelihood × impact', 22, 700)
ox, oy, cs = 170, 60, 62
for r in range(5):
    for c in range(5):
        imp = 5-r; lik = c+1; sc = imp*lik; col = '#bfe6c9' if sc <= 4 else '#fff1a8' if sc <= 9 else '#ffc48a' if sc <= 16 else '#f4a3a3'
        b += B(ox+c*cs, oy+r*cs, cs, cs, col, 0, '#fff', 2) + T(ox+c*cs+cs/2, oy+r*cs+cs/2, str(sc), 16, 700)
b += T(ox+2.5*cs, oy+5*cs+24, 'Likelihood: 1 rare  →  5 almost certain', 15, 700) + T(ox-14, oy+2.5*cs, 'Impact:|5 death|→|1 no harm', 14, 700, INK, 'end')
b += B(500, 70, 288, 230, KB, 12) + T(644, 96, 'Example bands', 16, 700) + ''.join(B(520, 118+k*42, 28, 28, cc, 4) + T(560, 132+k*42, tt, 15, 400, INK, 'start') for k, (cc, tt) in enumerate([('#bfe6c9', '1–4 low'), ('#fff1a8', '5–9 moderate'), ('#ffc48a', '10–16 high'), ('#f4a3a3', '20–25 very high')]))
b += T(644, 290, 'Your hospital sets its own', 14, 700, '#41536b')
save('cr08-risk', 8, 'A risk matrix', 'A five by five grid. Impact goes from 1, no harm, to 5, death; likelihood from 1, rare, to 5, almost certain. Each cell is impact times likelihood, from 1 to 25. Example bands: 1 to 4 low, 5 to 9 moderate, 10 to 16 high, 20 to 25 very high. Your hospital sets its own bands.', b, 420)

b = T(400, 26, 'Fishbone: why are urgent results missed?', 21, 700)
b += L(60, 240, 640, 240, w=6) + f'<path d="M640 200L760 240L640 280Z" fill="{KR}" stroke="{KRED}" stroke-width="2"/>' + T(690, 240, 'Results|missed', 14, 700, KRED)
bones = [(140, 'People', 'new porter;|busy handover', True), (320, 'Methods', 'no check rule;|no phone call', True), (500, 'Equipment', 'unlabelled trays;|no computer link', True),
         (140, 'Materials', 'loose paper|results', False), (320, 'Environment', 'night: 2 nurses,|30 patients', False), (500, 'Communication', 'no agreed list of|critical results', False)]
for kx, hh, ss, up in bones:
    ky2 = 122 if up else 358; b += L(kx, ky2, kx+70, 240, w=4) + B(kx-80, (ky2-68) if up else ky2, 160, 68, KB if up else KY, 10, INK, 1.5) + T(kx, (ky2-50) if up else (ky2+18), hh, 15, 700) + T(kx, (ky2-22) if up else (ky2+46), ss, 12.5)
save('cr08-fishbone', 8, 'A fishbone diagram', 'A fishbone with the problem at the head: results missed. Six bones of causes. People: new porter, busy handover. Methods: no check rule, no phone call. Equipment: unlabelled trays, no computer link. Materials: loose paper results. Environment: at night 2 nurses for 30 patients. Communication: no agreed list of critical results.', b, 440)

b = T(400, 26, 'Plan, do, study, act', 22, 700)
for (hh, ss, ff, kx, ky) in [('Plan', 'What will we try,|where, for how long?', KB, 590, 120), ('Do', 'Try it small;|note problems', KG, 590, 300), ('Study', 'Measure and|compare with before', KY, 210, 300), ('Act', 'Keep, change|or stop it', KR, 210, 120)]:
    b += B(kx-120, ky-50, 240, 100, ff, 14, INK, 1.5) + T(kx, ky-22, hh, 19, 700) + T(kx, ky+20, ss, 14.5)
b += _ka(590, 172, 590, 246) + _ka(468, 300, 334, 300) + _ka(210, 248, 210, 174) + _ka(332, 120, 466, 120)
b += O(400, 210, 40, '#fff', INK, 2) + T(400, 210, 'PDSA', 15, 700)
b += T(400, 392, 'Model for Improvement: Langley and colleagues, 2009', 14.5, 400, '#41536b')
save('cr08-pdsa', 8, 'The PDSA cycle', 'Four steps in a cycle. Plan: what will we try, where and for how long? Do: try it small and note problems. Study: measure and compare with before. Act: keep, change or stop it. From the Model for Improvement, Langley and colleagues, 2009.', b, 408)

# ---------- 9 ----------
b = T(400, 26, 'Four rules of brainstorming (Osborn, 1953)', 21, 700)
for i, (hh, ss, ff) in enumerate([('No judging', 'Criticism stops|people sharing', KR), ('Many ideas', 'More ideas give|more good ones', KY), ('Wild ideas', 'They can lead to|practical ones', KP), ('Build on ideas', '"Yes, and..."', KG)]):
    kx = 12+i*197; b += _kc(kx, 50, 186, 170, hh, ss, ff, NAVY, 15.5)
b += B(12, 236, 383, 120, KB, 12) + T(203, 260, 'Brainwriting', 17, 700) + T(203, 312, 'write 3 ideas, pass the|paper on; nobody speaks first', 15)
b += B(405, 236, 383, 120, KB, 12) + T(596, 260, 'Nominal group technique', 17, 700) + T(596, 312, 'write alone, share in turn,|then vote in private', 15)
b += T(400, 380, 'Judge the ideas only after the brainstorm.', 16, 700, NAVY)
save('cr09-brainstorm', 9, 'Brainstorming', 'Four rules of brainstorming after Osborn, 1953: no judging, because criticism stops people sharing; many ideas, because more ideas give more good ones; wild ideas, because they can lead to practical ones; build on ideas with yes, and. Brainwriting: write three ideas, pass the paper on, nobody speaks first. Nominal group technique: write alone, share in turn, then vote in private. Judge the ideas only after the brainstorm.', b, 396)

b = T(400, 26, 'Groupthink and how to prevent it', 22, 700)
b += _kc(12, 50, 383, 300, 'Signs (Janis, 1972)', 'The group cannot fail|Warnings explained away|"We mean well"|Stereotypes of outsiders|Pressure on those who disagree|Self-censorship|Silence taken as agreement|Mind guards', KR, KRED, 15)
b += _kc(405, 50, 383, 300, 'Prevention', 'Leader speaks last|Ask: what could go wrong?|A devil\'s advocate|Invite outsiders|A second-chance meeting|Secret votes', KG, KGRN, 15.5)
b += T(400, 374, 'Psychological safety: raising a concern is welcome. (Edmondson, 1999)', 15, 700, NAVY)
save('cr09-groupthink', 9, 'Groupthink', 'Two cards. Signs of groupthink after Janis, 1972: the group cannot fail; warnings explained away; we mean well; stereotypes of outsiders; pressure on those who disagree; self-censorship; silence taken as agreement; mind guards. Prevention: the leader speaks last; ask what could go wrong; a devil advocate; invite outsiders; a second-chance meeting; secret votes. Psychological safety means raising a concern is welcome, Edmondson 1999.', b, 390)

b = T(400, 26, 'The debate in weeks 13 and 14', 22, 700)
parts = [('Opening for', 3, KG), ('Opening against', 3, KR), ('Second for', 2, KG), ('Second against', 2, KR), ('Questions from the floor', 4, KB), ('Closing for', 1, KG), ('Closing against', 1, KR), ('Vote and feedback', 2, KY)]
for i, (s, mn, ff) in enumerate(parts):
    ky = 66+i*32; b += T(280, ky, s, 15.5, 700, INK, 'end') + B(300, ky-12, mn*90, 24, ff, 6, INK, 1.5) + T(312+mn*90, ky, f'{mn} min', 14.5, 700, INK, 'start')
b += B(20, 316, 760, 80, KB, 12) + T(400, 338, '18 minutes for each debate', 16, 700) + T(400, 370, 'Claim, reasons, evidence  •  check every number  •  attack arguments, never people', 15)
save('cr09-debate', 9, 'The debate format', 'A timeline of 18 minutes: opening for the motion 3 minutes, opening against 3, second speaker for 2, second against 2, questions from the floor 4, closing for 1, closing against 1, vote and feedback 2. Use claim, reasons and evidence; check every number; attack arguments, never people.', b, 412)
