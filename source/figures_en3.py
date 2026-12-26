"""Original diagrams for ENG201. Loaded by figures.py."""
VIO2 = '#8f1d4a'
# 1 chapter
b = B(30, 10, 330, 470, '#fff', 8, INK, 3)
_r3 = [(20, 44, SUN, 'Title and outcomes', 'What should I be able to do?'), (74, 34, SKY, 'Heading', 'What is the plan?'), (118, 74, SOFT, 'First sentence', 'What is the paragraph about?'), (202, 34, SKY, 'Heading', ''), (246, 84, MINT, 'Table or figure', 'Which facts are important?'), (340, 50, SOFT, 'Bold words', 'Which terms are new?'), (400, 70, HOT, 'Summary and questions', 'Read this first')]
for y, h, f, t, s in _r3:
    b += B(44, y, 302, h, f, 5)
    if s: b += L(352, y+h/2, 404, y+h/2, w=3) + T(416, y+h/2-(12 if s else 0), t, 21, 700, a='start') + T(416, y+h/2+13, s, 18, a='start')
b += ''.join(L(58, 142+k*18, 330-k*30, 142+k*18, w=2, c='#7d8fa3') for k in range(3)) + L(58, 130, 250, 130, w=6) + T(195, 42, 'Chapter 6. Waiting', 20, 700) + T(195, 91, '1. Types of queue', 17, 700, '#fff') + T(195, 219, '2. The feeling of time', 17, 700, '#fff')
b += ''.join(L(60, 262+k*17, 330, 262+k*17, w=2, c=INK) for k in range(4)) + ''.join(L(x, 262, x, 313, w=2, c=INK) for x in (60, 150, 240, 330)) + T(195, 365, 'a **queue** is ...'.replace('**', ''), 18, 700) + T(195, 435, 'Summary and questions', 19, 700)
save('en301-chapter', 1, 'The signs in a textbook chapter', 'A page of a chapter with seven parts. Title and outcomes: what should I be able to do? Heading: what is the plan? First sentence of a paragraph: what is it about? A second heading. Table or figure: which facts are important? Bold words: which terms are new? Summary and questions at the end: read this first.', b, 492)

# 2 claim on legs
b = B(60, 20, 680, 84, NAVY, 10) + T(400, 46, 'Claim', 18, 700, SUN) + T(400, 76, 'Songs with words make reading harder', 23, 700, '#fff')
for i, (h, s, f, w_) in enumerate([('One story', 'My friend|says so', HOT, 26), ('A survey', 'What many|people say', SUN, 60), ('A comparison', 'Two similar|groups', MINT, 100), ('Many studies', 'The same result|again and again', SKY, 140)]):
    x = 145+i*170; b += B(x-w_/2, 104, w_, 150, f, 0, INK, 2) + T(x, 280, h, 20, 700) + T(x, 318, s, 18)
b += L(60, 254, 740, 254, w=4) + T(145, 366, 'weak', 20, 700, VIO2) + T(655, 366, 'strong', 20, 700, VIO2) + L(190, 366, 600, 366, w=4, arr=True, c=VIO2)
b += T(400, 410, 'Ask: How many? Who? Compared with what? What else?', 21, 700)
save('en302-claim', 2, 'A claim stands on evidence', 'A table. The top is the claim: Songs with words make reading harder. It stands on four legs, from thin to thick: one story, a survey, a comparison of two similar groups, many studies with the same result. An arrow goes from weak to strong. Below: Ask, how many, who, compared with what, what else?', b, 434)

# 3 essay
b = ''
_p3 = [('Introduction', 'background, then the thesis', SUN, 62), ('Body 1', 'claim, evidence, explanation', SOFT, 62), ('Body 2', 'claim, evidence, explanation', SOFT, 62), ('Body 3', 'claim, evidence, explanation', SOFT, 62), ('The other side', 'show it fairly, then answer', MINT, 62), ('Conclusion', 'thesis in new words, what follows', SUN, 62), ('References', 'every source that you used', '#fff', 48)]
y = 12
for h, s, f, q in _p3:
    b += B(130, y, 480, q, f, 8, INK, 2) + T(150, y+q/2, h, 20, 700, a='start') + T(320, y+q/2, s, 18, a='start'); y += q+8
b += L(620, 43, 700, 43, 700, 393, 620, 393, w=4, c=VIO2) + T(716, 206, 'they|must|match', 18, 700, VIO2, a='start')
b += ''.join(L(120, 113+i*70, 84, 113+i*70, w=3) for i in range(4)) + L(84, 62, 84, 323, w=3) + L(84, 62, 122, 52, w=3, arr=True) + T(2, 206, 'all help|the|thesis', 17, 700, a='start')
save('en303-essay', 3, 'The parts of an academic essay', 'Seven boxes from top to bottom. Introduction: background, then the thesis. Body 1, body 2 and body 3: claim, evidence, explanation. The other side: show it fairly, then answer. Conclusion: thesis in new words, what follows. References: every source that you used. Lines on the left show that the four middle parts all help the thesis. A line on the right joins introduction and conclusion: they must match.', b, 500)

# 4a sources
b = T(400, 24, 'How many people checked it before you read it?', 21, 700)
for i, (h, s, n, f, c) in enumerate([('Research article', 'New results and numbers', 'other experts (peer review)', NAVY, '#fff'), ('Textbook', 'Basic knowledge and terms', 'publisher and experts', SKY, '#fff'), ('Report of an office', 'Statistics of a place', 'people in the office', MINT, INK), ('Newspaper', 'News and examples', 'an editor', SUN, INK), ('Website or blog', 'First ideas. Be careful', 'often nobody', HOT, INK)]):
    y = 48+i*72; b += B(20, y, 210, 58, f, 8) + T(125, y+29, h, 20, 700, c) + T(248, y+29, s, 19, a='start') + T(510, y+29, n, 19, 700, a='start')
b += L(20, 414, 780, 414, w=2, c='#b8c4d2') + T(400, 438, 'Your essay needs at least two sources from the first three rows', 19, 700)
save('en304-sources', 4, 'Five kinds of source', 'Five rows with the use of each source and who checks it. Research article: new results and numbers, checked by other experts, called peer review. Textbook: basic knowledge and terms, publisher and experts. Report of an office: statistics of a place, people in the office. Newspaper: news and examples, an editor. Website or blog: first ideas, be careful, often nobody. Below: Your essay needs at least two sources from the first three rows.', b, 456)

# 4b judge
b = B(290, 170, 220, 100, '#fff', 8, INK, 3) + T(400, 204, 'The source', 22, 700) + T(400, 236, 'Can I use it?', 19)
for x, y, h, s, f in [(20, 16, 'Who?', 'A name? A workplace?|Who pays?', SUN), (500, 16, 'When?', 'A year? New enough|for my question?', MINT), (20, 304, 'Why?', 'To inform, or to sell|and to win votes?', HOT), (500, 304, 'How?', 'Method, numbers,|a list of sources?', SOFT)]:
    b += B(x, y, 280, 118, f, 12, INK, 2) + T(x+140, y+28, h, 24, 700) + T(x+140, y+78, s, 19)
b += L(300, 128, 330, 164, w=4) + L(500, 128, 470, 164, w=4) + L(300, 312, 330, 276, w=4) + L(500, 312, 470, 276, w=4)
save('en304-judge', 4, 'Four questions for a source', 'A source in the middle with the words: Can I use it? Four boxes around it. Who? A name, a workplace, who pays? When? A year, new enough for my question? Why? To inform, or to sell and to win votes? How? Method, numbers, a list of sources?', b, 436)

# 5 paraphrase
b = ''
for i, (h, s, f, c) in enumerate([('1 Read', 'until you|understand', SOFT, INK), ('2 Close', 'the text', HOT, INK), ('3 Say', 'it to a|friend', MINT, INK), ('4 Write', 'it, with name|and year', SUN, INK), ('5 Compare', 'the meaning and|the structure', SKY, '#fff')]):
    x = 12+i*158; b += B(x, 14, 142, 122, f, 12, INK, 2) + T(x+71, 42, h, 21, 700, c) + T(x+71, 94, s, 17, 400, c) + (L(x+143, 75, x+156, 75, w=4) if i < 4 else '')
b += B(12, 160, 776, 66, '#fff', 8, INK, 2) + T(30, 178, 'Original', 17, 700, a='start') + T(30, 204, 'Students who could choose the size of their portion were more satisfied.', 20, a='start')
b += B(12, 240, 776, 66, HOT, 8) + T(30, 258, 'Too near', 17, 700, INK, a='start') + T(30, 284, 'Pupils who could select the size of their portion were more happy.', 20, a='start')
b += B(12, 320, 776, 92, MINT, 8) + T(30, 338, 'A real paraphrase', 17, 700, a='start') + T(30, 378, 'According to Tanaka et al. (2022), people liked their meal better|when they were allowed to decide how much was put on the plate.', 20, a='start')
save('en305-paraphrase', 5, 'Five steps to a paraphrase', 'Five steps: 1 Read until you understand. 2 Close the text. 3 Say it to a friend. 4 Write it, with name and year. 5 Compare the meaning and the structure. Below is an original sentence: Students who could choose the size of their portion were more satisfied. Too near: Pupils who could select the size of their portion were more happy. A real paraphrase: According to Tanaka et al. (2022), people liked their meal better when they were allowed to decide how much was put on the plate.', b, 424)

# 6 citation
b = B(20, 14, 760, 118, '#fff', 8, INK, 3) + T(40, 36, 'In your text', 17, 700, a='start') + T(40, 84, 'When the plates were smaller, the average waste fell|by a quarter', 21, a='start') + B(196, 82, 214, 36, SUN, 5) + T(303, 100, '(Berg & Osei, 2021)', 21, 700) + T(416, 100, '.', 21)
b += L(303, 124, 303, 190, w=5, c=VIO2, arr=True) + T(322, 162, 'one sign in the text, one address in the list', 18, 700, VIO2, a='start')
b += B(20, 200, 760, 214, '#fff', 8, INK, 3) + T(40, 222, 'References', 19, 700, a='start')
for x, y, w_, h, t, f in [(40, 244, 230, 'Who?', 'Berg, L., & Osei, K.', SUN), (282, 244, 110, 'When?', '(2021).', MINT), (404, 244, 360, 'What?', 'Smaller plates and food waste in ...', SOFT), (40, 330, 480, 'Where?', 'Journal of Everyday Food, 12(3), 44–52.', HOT)]:
    b += B(x, y, w_, 72, f, 6) + T(x+12, y+19, h, 17, 700, a='start') + T(x+12, y+49, t, 20, a='start')
save('en306-citation', 6, 'From the sign in the text to the list', 'Above, a sentence in your text: When the plates were smaller, the average waste fell by a quarter (Berg and Osei, 2021). An arrow goes from the citation to the reference list: one sign in the text, one address in the list. The entry has four parts. Who? Berg, L and Osei, K. When? (2021). What? Smaller plates and food waste in ... Where? Journal of Everyday Food, 12(3), 44–52.', b, 428)

# 7 strength
b = T(400, 24, 'How strong is your evidence?', 22, 700)
for i, (h, e, s, f, c, wd) in enumerate([('may, might, could', 'a small study, a new idea', 'Small plates may help.', SOFT, INK, 230), ('suggests, tends to', 'one good study', 'The study suggests that they help.', MINT, INK, 380), ('shows, probably', 'many good studies', 'These studies show that they help.', SKY, '#fff', 540), ('is, does, proves', 'everybody can check it', 'A plate of 23 cm is smaller than one of 28 cm.', NAVY, '#fff', 760)]):
    y = 46+i*92; b += B(20, y, wd, 46, f, 8) + T(36, y+23, h, 21, 700, c, a='start') + T(24, y+66, s, 19, a='start') + T(780, y+66, e, 18, 700, VIO2, a='end')
save('en307-strength', 7, 'Words as strong as the evidence', 'Four bars from short to long. May, might, could: a small study or a new idea, Small plates may help. Suggests, tends to: one good study, The study suggests that they help. Shows, probably: many good studies, These studies show that they help. Is, does, proves: everybody can check it, A plate of 23 cm is smaller than one of 28 cm.', b, 422)

# 8 table reading
b = B(170, 44, 460, 280, '#fff', 4, INK, 3) + T(400, 22, 'Table 1. Food left on the plate, in grams for each meal', 18, 700)
_t3 = [('Canteen', 'Large', 'Small', 'Change'), ('North', '140', '90', '–50'), ('Harbour', '110', '70', '–40'), ('Hill Road', '110', '110', '0'), ('Average', '120', '90', '–30')]
for r, row in enumerate(_t3):
    y = 44+r*56
    if r == 0: b += B(172, 46, 456, 54, SKY, 0)
    if r == 3: b += B(172, y+2, 456, 52, HOT, 0)
    if r == 4: b += B(172, y+2, 456, 52, SUN, 0)
    b += (L(170, y, 630, y, w=2) if r else '') + ''.join(T([245, 370, 470, 570][k], y+28, v, 20, 700 if r in (0, 4) or k == 0 else 400, '#fff' if r == 0 else INK) for k, v in enumerate(row))
b += T(400, 344, 'Note. Two weeks with each kind of plate. Invented data.', 17)
for n, x, y in [('1', 152, 22), ('2', 650, 22), ('3', 146, 72), ('4', 146, 344)]: b += O(x, y, 15, VIO2) + T(x, y, n, 17, 700, '#fff')
b += T(642, 240, 'the exception', 19, 700, VIO2, a='start') + T(642, 296, 'the main result', 19, 700, VIO2, a='start')
for i, s in enumerate(['1 title', '2 unit', '3 rows and columns', '4 notes', 'then the numbers']): b += T([60, 165, 325, 495, 680][i], 390, s, 20, 700)
b += ''.join(L(x-8, 390, x+8, 390, w=4) for x in (114, 213, 440, 554))
save('en308-table', 8, 'How to read a table', 'Table 1: Food left on the plate, in grams for each meal. North: large plates 140, small plates 90, change minus 50. Harbour: 110, 70, minus 40. Hill Road: 110, 110, 0; this is the exception. Average: 120, 90, minus 30; this is the main result. Order of reading: 1 title, 2 unit, 3 rows and columns, 4 notes, then the numbers.', b, 414)

# 9 patterns
b = ''
for i, h in enumerate(['Cause and effect', 'Comparison', 'Problem and solution']): b += B(12+i*264, 12, 248, 416, '#fff', 12, INK, 2) + B(12+i*264, 12, 248, 52, [SKY, SUN, MINT][i], 12) + T(136+i*264, 38, h, 21, 700, '#fff' if i == 0 else INK)
for i, s in enumerate(['size of the portion', 'taste', 'time']): b += B(32, 84+i*58, 208, 46, SOFT, 8) + T(136, 107+i*58, s, 19) 
b += L(136, 256, 136, 300, w=4, arr=True) + B(32, 308, 208, 50, HOT, 8) + T(136, 333, 'food waste', 21, 700) + T(136, 396, 'What leads to what?', 19, 700)
b += T(336, 86, 'A', 20, 700) + T(470, 86, 'B', 20, 700)
for i, s in enumerate(['waste', 'cost', 'choice']): b += B(290, 104+i*70, 220, 56, SOFT, 8) + B(290, 104+i*70, 62, 56, HOT, 8) + B(448, 104+i*70, 62, 56, MINT, 8) + T(400, 132+i*70, s, 19, 700)
b += T(400, 336, 'same points for both', 19) + T(400, 396, 'What is different?', 19, 700)
for i, (s, f) in enumerate([('problem', HOT), ('cause', SOFT), ('solution', MINT), ('test and limit', SUN)]): b += B(560, 80+i*72, 208, 48, f, 8) + T(664, 104+i*72, s, 20, 700) + (L(664, 128+i*72, 664, 150+i*72, w=4, arr=True) if i < 3 else '')
b += T(664, 396, 'What helps?', 19, 700)
save('en309-patterns', 9, 'Three essay patterns', 'Three columns. Cause and effect: size of the portion, taste and time lead to food waste. What leads to what? Comparison: A and B are compared on the same points, waste, cost and choice. What is different? Problem and solution: problem, cause, solution, test and limit. What helps?', b, 442)

# 10 reduce
b = ''
for i, (h, a1, a2, a3, c2, f) in enumerate([('active: -ing', 'students', 'who live', 'near the college', 'living', MINT), ('passive: past participle', 'the food', 'that was left', 'on the plates', 'left', SUN), ('be + place: only the place', 'the numbers', 'that are', 'in Table 1', '', SOFT)]):
    y = 12+i*144; b += T(20, y+14, h, 19, 700, VIO2, a='start')
    b += B(20, y+32, 150, 44, SKY, 6) + T(95, y+54, a1, 20, 700, '#fff') + B(176, y+32, 150, 44, HOT, 6) + T(251, y+54, a2, 20, 700) + B(332, y+32, 190, 44, '#fff', 6, INK, 2) + T(427, y+54, a3, 20)
    b += L(542, y+54, 572, y+54, 572, y+104, 542, y+104, w=4) + T(586, y+79, 'shorter,|same meaning', 18, 700, a='start')
    x = 176
    b += B(20, y+82, 150, 44, SKY, 6) + T(95, y+104, a1, 20, 700, '#fff')
    if c2: b += B(176, y+82, 90, 44, f, 6) + T(221, y+104, c2, 20, 700); x = 272
    b += B(x, y+82, 190, 44, '#fff', 6, INK, 2) + T(x+95, y+104, a3, 20)
save('en310-reduce', 10, 'Shorter relative clauses', 'Three pairs. Active, with ing: students who live near the college becomes students living near the college. Passive, with the past participle: the food that was left on the plates becomes the food left on the plates. Be and a place, only the place stays: the numbers that are in Table 1 becomes the numbers in Table 1. The meaning is the same.', b, 446)

# 11 revise
b = ''
for i, (h, s, q, f, c, w_) in enumerate([('1 Revise', 'thesis, order, claims, evidence', 'move, add or take out paragraphs', NAVY, '#fff', 760), ('2 Edit', 'sentences, links, citations', 'change sentences', SKY, '#fff', 600), ('3 Proofread', 'spelling, commas, names', 'repair small errors', SUN, INK, 440)]):
    y = 40+i*104; x = 400-w_/2; b += B(x, y, w_, 88, f, 12) + T(400, y+22, h, 23, 700, c) + T(400, y+48, s, 19, 400, c) + T(400, y+71, q, 18, 700, c) + (L(400, y+89, 400, y+103, w=5) if i < 2 else '')
b += T(400, 20, 'First draft, then one night of sleep', 19, 700) + L(400, 338, 400, 358, w=5, arr=True) + B(290, 366, 220, 46, MINT, 10) + T(400, 389, 'final copy', 21, 700)
save('en311-revise', 11, 'From the first draft to the final copy', 'A funnel. After the first draft and one night of sleep come three jobs. 1 Revise: thesis, order, claims, evidence; move, add or take out paragraphs. 2 Edit: sentences, links, citations; change sentences. 3 Proofread: spelling, commas, names; repair small errors. At the end is the final copy.', b, 426)
