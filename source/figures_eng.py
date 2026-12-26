"""Original diagrams for ENG101. Loaded by figures.py."""
# 1 word card and notebook entry
def _num(x, y, n): return O(x, y, 17, INK) + T(x, y, str(n), 19, 700, '#fff')
b = T(180, 24, 'Word card: front', 21, 700) + T(620, 24, 'Word card: back', 21, 700)
b += B(30, 46, 300, 200, '#fff', 14, INK, 3) + _num(60, 76, 1) + T(180, 146, 'patient', 42, 700)
b += L(342, 146, 446, 146, w=5, arr=True) + T(395, 104, 'Say it,|then turn', 18, 700)
b += B(470, 46, 300, 200, SOFT, 14, INK, 3)
for n, y, s in [(2, 74, 'noun (also adjective)'), (3, 116, 'PA-tient'), (4, 158, 'your language: .........'), (5, 208, 'The patient sits|near the window.')]: b += _num(500, y, n) + T(530, y, s, 19, 700 if n == 3 else 400, a='start')
b += T(400, 278, 'The same five parts in your notebook', 21, 700) + B(30, 300, 740, 222, '#fff', 14, INK, 3) + L(292, 300, 292, 522, w=2)
for i, (h, s) in enumerate([('Word', 'patient'), ('Word class', 'noun (also adjective)'), ('Sound or stress', 'PA-tient'), ('Meaning', 'in your own language: ..................'), ('Your own sentence', 'The patient sits near the window.')]):
    y = 323+i*44; b += (L(30, y-22, 770, y-22, w=1.5) if i else '') + _num(60, y, i+1) + T(90, y, h, 20, 700, a='start') + T(310, y, s, 20, 400, a='start')
save('eng01-wordcard', 1, 'A word card and a notebook entry', 'Top: the front of a word card shows only the word patient. An arrow says: say it, then turn. The back shows four parts: class, noun, also adjective; stress, PA-tient; a space for the meaning in your language; and a sentence. Below: a notebook entry with the same five parts in five numbered rows: word, word class, sound or stress, meaning in your own language, and your own sentence, The patient sits near the window.', b, 536)

# 2 ladder
b = L(120, 20, 120, 500, w=9, c='#a9744f') + L(680, 20, 680, 500, w=9, c='#a9744f')
b += B(60, 34, 680, 88, NAVY, 12) + T(400, 60, 'Main idea', 22, 700, '#fff') + T(400, 95, 'What does the writer say about the topic?', 19, 400, '#fff')
for i, s in enumerate(['Point 1', 'Point 2', 'Point 3']):
    x = 60+i*233; b += B(x, 180, 214, 104, SUN, 12) + T(x+107, 212, s, 22, 700) + T(x+107, 250, 'How do we|know?', 18)
    b += L(x+107, 124, x+107, 172, w=4, arr=True) + L(x+107, 286, x+107, 334, w=4, arr=True) + B(x, 342, 214, 124, SOFT, 12, INK, 2) + T(x+107, 370, 'Detail', 21, 700) + T(x+107, 420, ['an example|or a fact', 'a number|or a name', 'a reason|or a step'][i], 18)
save('eng02-ladder', 2, 'The ladder of a text', 'A ladder with three levels. At the top is the main idea: what does the writer say about the topic? In the middle are three supporting points: how do we know? At the bottom are the details: an example or a fact, a number or a name, a reason or a step.', b, 516)

# 3 scene
def _head(x, y, c=SKIN, h=INK): return O(x, y, 21, c) + P(f'M{x-22} {y-2}A22 22 0 0 1 {x+22} {y-2}L{x+17} {y-6}Q{x} {y-14} {x-17} {y-6}Z', h)
def _stand(x, y, f, p=NAVY): return L(x-9, y+116, x-9, y+178, w=13, c=p) + L(x+9, y+116, x+9, y+178, w=13, c=p) + B(x-25, y+24, 50, 100, f, 14)
def _sit(x, y, f, p=NAVY): return B(x-25, y+24, 50, 78, f, 14) + L(x-10, y+98, x+34, y+98, x+34, y+150, w=14, c=p) + L(x+4, y+100, x+48, y+100, x+48, y+150, w=14, c=p)
b = B(10, 10, 780, 340, '#fbf7ef', 12, INK, 2) + L(12, 318, 788, 318, w=3, c='#b9a88f')
b += B(620, 40, 120, 104, '#d6ecff', 4, INK, 4) + L(680, 40, 680, 144, w=3) + L(620, 92, 740, 92, w=3)                                  # window
b += B(26, 96, 96, 222, '#e9dcc6', 4, INK, 3) + O(108, 212, 5, INK)                                                                    # door
b += _stand(150, 138, MINT) + _head(150, 138) + L(134, 182, 112, 206, w=11, c=SKIN)                                                    # man holds door
b += B(218, 212, 100, 106, '#c9925f', 6) + T(268, 262, 'DESK', 17, 700, '#fff') + _stand(342, 138, HOT, INK) + _head(342, 138, '#8a5a3a', '#3a2418') + L(326, 180, 306, 206, w=11, c='#8a5a3a')   # woman at desk
b += B(402, 246, 60, 10, '#7a8ba0', 3) + L(408, 256, 408, 316, w=5, c='#7a8ba0') + _sit(430, 166, SKY) + _head(430, 166) + B(404, 140, 52, 9, INK, 3) + B(414, 122, 32, 20, INK, 5) + B(440, 196, 46, 36, '#fff', 2, INK, 2) + ''.join(L(446, 204+k*8, 480, 204+k*8, w=2) for k in range(4))   # man with hat, paper
b += B(514, 246, 60, 10, '#7a8ba0', 3) + L(520, 256, 520, 316, w=5, c='#7a8ba0') + _sit(542, 166, VIO) + _head(542, 166, SKIN, '#c9ced6') + B(562, 184, 16, 20, '#bfe3ff', 3, INK, 2) + L(552, 212, 568, 198, w=9, c=SKIN)   # old woman drinks
b += _stand(680, 160, SUN, INK) + O(680, 160, 21, '#3a2418') + L(672, 176, 666, 214, w=6, c='#3a2418')                                  # girl at window, from behind
b += B(236, 318, 60, 6, '#fff', 2, INK, 2) + L(196, 326, 226, 326, w=14, c=NAVY) + B(214, 292, 34, 36, MINT, 10) + O(240, 280, 15, SKIN) + L(246, 304, 262, 318, w=7, c=SKIN)   # child draws on the floor
b += B(10, 366, 780, 124, '#fff', 12, INK, 2) + B(30, 396, 180, 54, SKY, 8) + T(120, 423, 'one main part', 18, 700, '#fff') + T(120, 470, 'Simple sentence', 18, 700)
b += B(280, 396, 180, 54, SKY, 8) + T(370, 423, 'main part', 18, 700, '#fff') + O(508, 423, 38, SUN, INK, 3) + T(508, 423, ', and', 19, 700) + B(556, 396, 180, 54, SKY, 8) + T(646, 423, 'main part', 18, 700, '#fff') + T(508, 474, 'Compound sentence', 18, 700)
save('eng03-scene', 3, 'A waiting area, and two kinds of sentence', 'Top: a waiting area with six people. On the left a young man is holding the door open. Beside him a child is drawing on the floor in front of the desk. A woman is standing at the desk. In the middle a man with a hat is sitting and reading a newspaper. Next to him an old woman with grey hair is sitting and drinking. On the right a girl is standing at the window and looking out. Below: a simple sentence is one block. A compound sentence is two blocks joined by a comma and the word and.', b, 502)

# 4 time line
b = T(20, 30, 'Past simple: the time is finished', 22, 700, a='start') + L(40, 110, 740, 110, w=6, arr=True) + O(250, 110, 16, HOT, INK, 3) + T(250, 72, 'yesterday', 19, 700) + T(250, 150, 'She fell yesterday.', 20, 600) + L(660, 78, 660, 142, w=5, c=SKY) + T(660, 64, 'now', 20, 700)
b += L(20, 190, 780, 190, w=2, c='#b8c4d2') + T(20, 222, 'Present perfect: there is a link with now', 22, 700, a='start') + L(40, 306, 740, 306, w=6, arr=True)
b += L(180, 306, 648, 306, w=20, c=SUN) + O(180, 306, 13, INK) + T(180, 266, 'since 2019', 19, 700) + T(410, 346, 'He has lived here since 2019.', 20, 600) + L(660, 274, 660, 338, w=5, c=SKY) + T(660, 260, 'now', 20, 700)
b += T(410, 382, 'He still lives here.', 18)
save('eng04-timeline', 4, 'Past simple and present perfect', 'Two time lines. In the first, a closed point stands on yesterday, away from now: She fell yesterday. In the second, a thick band begins in 2019 and reaches now: He has lived here since 2019. He still lives here.', b, 408)

# 5 blocks
def _blk(x, y, w, s, sub, f, c=INK): return B(x, y, w, 70, f, 8, INK, 2) + T(x+w/2, y+36, s, 28, 700, c) + (T(x+w/2, y+96, sub, 18, 600) if sub else '')
b = T(400, 26, 'un + help + ful = unhelpful', 22, 700) + _blk(110, 52, 170, 'un-', 'Prefix|not', MINT) + _blk(300, 52, 170, 'help', 'Base|main idea', SKY, '#fff') + _blk(490, 52, 200, '-ful', 'Suffix|makes an adjective', HOT)
b += L(20, 190, 780, 190, w=2, c='#b8c4d2') + T(400, 216, 'A prefix changes the meaning', 21, 700) + _blk(210, 240, 170, 're-', '', MINT) + _blk(390, 240, 200, 'write', '', SKY, '#fff') + T(400, 334, 'rewrite: write again', 22, 700)
b += L(20, 360, 780, 360, w=2, c='#b8c4d2') + T(400, 386, 'A suffix often changes the word class', 21, 700) + _blk(210, 410, 200, 'kind', '', SKY, '#fff') + _blk(420, 410, 170, '-ness', '', HOT) + T(400, 504, 'kind (adjective), kindness (noun)', 22, 700)
save('eng05-blocks', 5, 'How a word is built', 'Three rows of blocks. Row 1: un, prefix, not; help, base, main idea; ful, suffix, makes an adjective; together unhelpful. Row 2: re and write make rewrite, write again: a prefix changes the meaning. Row 3: kind and ness make kindness: a suffix often changes the word class, here from adjective to noun.', b, 526)

# 6 Cornell page
b = B(60, 10, 680, 500, '#fff', 8, INK, 3) + L(60, 62, 740, 62, w=3) + L(270, 62, 270, 392, w=3) + L(60, 392, 740, 392, w=3) + T(80, 36, '3 May: Walking in hot weather', 20, 700, a='start')
b += B(62, 64, 207, 326, '#fff6da', 0) + T(166, 88, '2. Cues', 21, 700) + T(166, 114, 'soon after the talk', 16) + T(80, 178, 'When is it best|to walk?', 19, a='start') + T(80, 300, 'What do I carry?', 19, a='start')
b += T(505, 88, '1. Notes', 21, 700) + T(505, 114, 'during the talk', 16) + T(292, 178, '1 time: midday = sun strong|   → early / evening', 19, a='start') + T(292, 300, '2 water: carry, also short walk|   * don’t wait for thirst', 19, a='start')
b += B(62, 394, 676, 114, SOFT, 0) + T(400, 418, '3. Summary, on the same day', 21, 700) + T(400, 464, 'In hot weather it is better to walk early or in the|evening, and to carry water.', 19)
save('eng06-cornell', 6, 'A Cornell page', 'A page with the date and title at the top and three areas. Area 1, Notes, the large area on the right, during the talk: time, midday sun strong, so early or evening; water, carry, do not wait for thirst. Area 2, Cues, the narrow area on the left, soon after the talk: When is it best to walk? What do I carry? Area 3, Summary, at the bottom, on the same day: In hot weather it is better to walk early or in the evening, and to carry water.', b, 520)

# 7 paragraph building
b = P('M400 14L760 150H40Z', NAVY) + T(400, 88, 'Topic sentence', 24, 700, '#fff') + T(400, 122, 'topic + one clear point', 19, 400, '#fff')
for i, (h, s) in enumerate([('Support 1', 'a reason'), ('Support 2', 'an example'), ('Support 3', 'a fact')]):
    x = 70+i*245; b += B(x, 160, 170, 220, SUN, 4, INK, 2) + T(x+85, 230, h, 21, 700) + T(x+85, 268, s, 19)
for i, s in enumerate(['also', 'for|example']):
    x = 244+i*245; b += B(x, 262, 67, 118, MINT, 4, INK, 2) + T(x+33, 318, s, 14, 700)
b += B(40, 390, 720, 76, SKY, 4) + T(400, 414, 'Conclusion', 23, 700, '#fff') + T(400, 444, 'the point again, in new words', 19, 400, '#fff')
save('eng07-paragraph', 7, 'A paragraph is like a building', 'A building. The roof is the topic sentence: topic and one clear point. Three walls are the support: a reason, an example and a fact. Doors between the walls are the linking words also and for example. The floor is the conclusion: the point again, in new words.', b, 478)

# 8 chart and label
b = T(250, 24, 'Ways to come to class', 20, 700) + T(250, 48, '40 students, one Monday', 16)
for k in range(5): y = 350-k*65; b += L(90, y, 440, y, w=1.5, c='#c9d3df') + T(76, y, str(k*5), 17, a='end')
b += L(90, 84, 90, 350, 440, 350, w=4) + ''.join(B(106+i*84, 350-v*13, 58, v*13, f, 2) + T(135+i*84, 350-v*13-14, str(v), 18, 700) + T(135+i*84, 372, s, 16) for i, (s, v, f) in enumerate([('foot', 18, NAVY), ('bus', 11, SKY), ('bicycle', 7, HOT), ('car', 4, '#2f8f6d')]))
b += f'<g transform="rotate(-90 32 217)">{T(32, 217, "Number of students", 16, 600)}</g>' + T(265, 402, 'Way of travel', 16, 600)
for x, y, n in [(120, 30, 1), (34, 96, 2), (54, 124, 3), (392, 402, 4), (172, 122, 5)]: b += O(x, y, 14, '#8f1d4a') + T(x, y, str(n), 16, 700, '#fff')
b += T(20, 446, '1 title, 2 vertical axis with unit, 3 scale from zero, 4 horizontal axis, 5 bar', 17, 600, a='start')
b += B(480, 14, 300, 396, '#fff', 14, INK, 3) + B(480, 14, 300, 54, '#8f1d4a', 14) + T(630, 41, 'PRACTICE LABEL', 19, 700, '#fff')
for i, (h, s) in enumerate([('Name', 'NAVOMEL tablets'), ('Use', 'dry, sore throat'), ('How and when', 'one, twice a day, with food'), ('Warnings', 'stop if you get a rash'), ('Storage', 'below 25 °C, not near children'), ('Date', 'not after 08/2028')]): b += T(496, 90+i*54, h, 17, 700, a='start', f='#8f1d4a') + T(496, 113+i*54, s, 17, a='start')
save('eng08-chart', 8, 'A bar chart and a practice label', 'Left: a bar chart, Ways to come to class, 40 students on one Monday. On foot 18, by bus 11, by bicycle 7, by car 4. Five numbered parts: 1 title, 2 vertical axis with unit, number of students, 3 scale from zero, 4 horizontal axis, way of travel, 5 bar. Right: a practice label, not a real medicine, with six parts: name, use, how and when, warnings, storage, date.', b, 466)

# 9 word family
b = ''
for x1, y1, h, w_, s, f, c in [(200, 92, 'Noun', 'decision', 'My decision was right.', MINT, INK), (600, 92, 'Verb', 'decide', 'We decide today.', SUN, INK), (200, 378, 'Adjective', 'decisive', 'She is a decisive person.', '#ffd0bf', INK), (600, 378, 'Adverb', 'decisively', 'She acted decisively.', SOFT, INK)]:
    b += L(400, 235, x1, y1, w=6, c='#9fb4c9') + B(x1-170, y1-72, 340, 144, f, 14, INK, 2) + T(x1, y1-46, h, 19, 600) + T(x1, y1-6, w_, 32, 700, c) + T(x1, y1+44, s, 19)
b += O(400, 235, 60, SKY, INK, 3) + T(400, 224, 'decid-', 25, 700, '#fff') + T(400, 252, 'decis-', 25, 700, '#fff')
save('eng09-family', 9, 'One word family with four members', 'A circle in the middle holds the shared part, decid or decis. Four boxes are joined to it. Noun: decision, My decision was right. Verb: decide, We decide today. Adjective: decisive, She is a decisive person. Adverb: decisively, She acted decisively.', b, 470)

# 10 question order
b = ''.join(B(20+i*192, 14, 180, 78, f, 10) + T(110+i*192, 53, s, 19, 700, c) for i, (s, f, c) in enumerate([('Question|word', NAVY, '#fff'), ('Helping|verb', HOT, INK), ('Subject', SUN, INK), ('Main verb|+ the rest', SKY, '#fff')]))
b += ''.join(L(202+i*192, 53, 208+i*192, 53, w=4, arr=True) for i in range(3))
for r, ws in enumerate([('Where', 'do', 'you', 'live?'), ('When', 'did', 'the rain', 'begin?'), ('–', 'Does', 'she', 'work here?')]):
    y = 112+r*66; b += ''.join(B(20+i*192, y, 180, 54, '#fff' if w == '–' else SOFT, 8, '#9db3c9', 2) + T(110+i*192, y+27, w, 21, 600) for i, w in enumerate(ws))
b += L(20, 322, 780, 322, w=2, c='#b8c4d2') + T(400, 346, 'With be as the main verb there is no helping verb', 20, 700)
b += ''.join(B(20+i*256, 366, 244, 54, f, 8) + T(142+i*256, 393, s, 21, 600, c) for i, (s, f, c) in enumerate([('Where', NAVY, '#fff'), ('were', SKY, '#fff'), ('you yesterday?', SUN, INK)]))
save('eng10-questions', 10, 'The order of words in a question', 'Four steps: question word, helping verb, subject, main verb and the rest. Examples: Where do you live? When did the rain begin? Does she work here? The last one has no question word. Below: with be as the main verb there is no helping verb. Example: Where were you yesterday?', b, 434)

# 11 cause and effect
b = T(200, 26, 'One cause, several effects', 20, 700) + T(600, 26, 'Several causes, one effect', 20, 700) + L(400, 10, 400, 290, w=2, c='#b8c4d2')
b += B(18, 126, 142, 76, NAVY, 10) + T(89, 164, 'Cause', 21, 700, '#fff') + B(640, 126, 142, 76, HOT, 10) + T(711, 164, 'Effect', 21, 700)
for i in range(3):
    y = 50+i*82; b += B(240, y, 142, 64, HOT, 10) + T(311, y+32, f'Effect {i+1}', 20, 700) + L(164, 164, 230, y+32, w=4, arr=True) + B(418, y, 142, 64, NAVY, 10) + T(489, y+32, f'Cause {i+1}', 20, 700, '#fff') + L(564, y+32, 630, 164, w=4, arr=True)
b += L(20, 306, 780, 306, w=2, c='#b8c4d2') + B(70, 330, 210, 72, SOFT, 10, INK, 2) + T(175, 366, 'Event A', 21, 700) + B(520, 330, 210, 72, SOFT, 10, INK, 2) + T(625, 366, 'Event B', 21, 700) + L(284, 366, 516, 366, w=4, dash='4 14') + T(400, 344, 'together,', 19, 700) + T(400, 390, 'not cause', 19, 700)
save('eng11-cause', 11, 'Cause and effect, or only together', 'Left: one cause with arrows to three effects. Right: three causes with arrows to one effect. Below: event A and event B are joined by a broken line with the words together, not cause.', b, 418)

# 12 three passes
b = ''
for i, (h, s, f, c) in enumerate([('1. Ideas', 'One point? Clear order? An ending?', NAVY, '#fff'), ('2. Sentences', 'Complete? Agreement, tense, comma?', SKY, '#fff'), ('3. Words', 'Right word, spelling, article?', SUN, INK)]):
    y = 40+i*138; w = 340-i*52
    b += P(f'M{400-w} {y}H{400+w}L{400+w-44} {y+92}H{400-w+44}Z', f) + T(400, y+32, h, 24, 700, c) + T(400, y+66, s, 19, 400, c)
    b += ''.join(O(400-w+66+k*(2*w-132)/(11-i*2), y+100, 4, INK) for k in range(12-i*2)) + L(400, y+110, 400, y+130, w=4, arr=True)
b += T(400, 18, 'Your draft', 20, 700) + T(400, 462, 'A text that is ready to share', 20, 700)
save('eng12-passes', 12, 'Edit in three passes', 'Three sieves, one under another. The draft goes in at the top. Sieve 1, ideas: one point, clear order, an ending? Sieve 2, sentences: complete, agreement, tense, comma? Sieve 3, words: right word, spelling, article? At the bottom comes a text that is ready to share.', b, 482)
