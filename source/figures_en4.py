"""Original diagrams for ENG202. Loaded by figures.py."""
VIO3 = '#8f1d4a'
# 1 article
b = ''
for i, (h, q, f, c, w_) in enumerate([('Title and abstract', 'What is the whole story?', NAVY, '#fff', 440), ('Introduction', 'Why did they do it?', SKY, '#fff', 400), ('Methods', 'What did they do?', SOFT, INK, 260), ('Results', 'What did they find?', MINT, INK, 260), ('Discussion', 'What does it mean? Limits?', SUN, INK, 400), ('References', 'What else did they read?', '#fff', INK, 440)]):
    y = 14+i*72; b += B(290-w_/2, y, w_, 62, f, 8, INK, 2) + T(290, y+20, h, 21, 700, c) + T(290, y+44, q, 18, 400, c)
for y, n, s in [(45, '1', 'first'), (117, '2', 'the last lines: the aim'), (333, '3', 'first and last paragraph'), (261, '4', 'tables and figures'), (189, '5', 'if you must trust it')]:
    b += L(526, y, 552, y, w=3) + O(570, y, 17, VIO3) + T(570, y, n, 19, 700, '#fff') + T(596, y, s, 18, a='start')
b += T(290, 466, 'wide – narrow – wide', 18, 700, VIO3) + T(570, 466, 'order of reading', 18, 700, VIO3, a='start')
save('en401-article', 1, 'The parts of an article and the order of reading', 'Six boxes from top to bottom, wide at the top, narrow in the middle and wide at the end. Title and abstract: what is the whole story? Introduction: why did they do it? Methods: what did they do? Results: what did they find? Discussion: what does it mean, and what are the limits? References: what else did they read? Numbers show the order of reading: 1 title and abstract; 2 the last lines of the introduction with the aim; 3 first and last paragraph of the discussion; 4 tables and figures in the results; 5 methods, if you must trust it.', b, 486)

# 2 matrix
b = ''
_h4 = ['Source', 'Who?', 'How?', 'Finding', 'Limit']
_r4 = [('Ito & Mensah', '84 evening|students', 'test', 'a walk|helps', 'one|lecturer'), ('Varga', '260|students', 'survey', '71% want|a break', 'only|wishes'), ('Holm et al.', '120|pupils', 'test', 'phone: no|help', 'not|adults')]
for k, h in enumerate(_h4): b += B(20+k*140, 60, 134, 46, SKY if k != 3 else VIO3, 6) + T(87+k*140, 84, h, 20, 700, '#fff')
for r_, row in enumerate(_r4):
    for k, v in enumerate(row): b += B(20+k*140, 114+r_*78, 134, 70, SUN if k == 3 else (HOT if r_ == 0 else SOFT), 6) + T(87+k*140, 149+r_*78, v, 18 if k else 17, 700 if k == 0 else 400)
b += L(507, 22, 507, 52, w=5, c=VIO3, arr=True) + T(494, 30, 'down a column: one idea', 19, 700, VIO3, a='end')
b += L(786, 149, 728, 149, w=5, arr=True) + T(400, 384, 'Along a row: one source. Down a column: what all of them say.', 20, 700)
save('en402-matrix', 2, 'A table of sources', 'A table with three sources in rows and the columns source, who, how, finding and limit. Ito and Mensah: 84 evening students, test, a walk helps, one lecturer. Varga: 260 students, survey, 71 per cent want a break, only wishes. Holm et al.: 120 pupils, test, phone gives no help, not adults. The first row is marked: along a row you read one source. The column finding is marked: down a column you read one idea.', b, 408)

# 3 bridge
b = B(20, 150, 230, 230, SKY, 8) + B(550, 150, 230, 230, NAVY, 8) + T(135, 184, 'Evidence', 24, 700, '#fff') + T(135, 262, '38 of 100 students|miss a class|every month', 19, 400, '#fff')
b += T(665, 184, 'Claim', 24, 700, '#fff') + T(665, 262, 'The college should|record its|lectures', 19, 400, '#fff')
b += B(240, 128, 320, 26, SUN, 4, INK, 2) + ''.join(L(x, 154, x, 214, w=3, dash='7 6') for x in (300, 350, 400, 450, 500))
b += T(400, 30, 'Assumption', 24, 700, VIO3) + T(400, 72, 'These students would really|watch the recordings', 19) + L(400, 98, 400, 122, w=4, c=VIO3, arr=True)
b += P('M250 352 Q287 336 325 352 T400 352 T475 352 T550 352 V380 H250 Z', '#cfe4fb') + T(400, 296, 'Is this always true?|If not, the bridge falls', 19, 700)
save('en403-bridge', 3, 'The hidden bridge of an argument', 'Two river banks. On the left: evidence, 38 of 100 students miss a class every month. On the right: claim, the college should record its lectures. A thin bridge joins them. It is the assumption: these students would really watch the recordings. Under the bridge: Is this always true? If not, the bridge falls.', b, 396)

# 4 report
b = ''
for i, (h, s, f, c, q) in enumerate([('Title', 'topic, place, names, date', '#fff', INK, 40), ('Summary', 'main finding and advice', HOT, INK, 60), ('1  Introduction', 'why, and for whom?', SOFT, INK, 48), ('2  Method', 'what, when, how many?', SOFT, INK, 48), ('3  Findings', 'facts, with a table', MINT, INK, 74), ('4  Conclusion', 'what do they mean?', SUN, INK, 48), ('5  Recommendations', 'who does what by when?', HOT, INK, 60)]):
    y = [14, 62, 130, 186, 242, 324, 380][i]; b += B(40, y, 490, q, f, 6, INK, 2) + T(58, y+q/2, h, 20, 700, c, a='start') + T(276, y+q/2, s, 18, a='start')
b += L(560, 92, 545, 92, w=4, arr=True, c=VIO3) + T(572, 92, 'written last, read first', 18, 700, VIO3, a='start')
b += L(545, 279, 566, 279, 566, 410, 543, 410, w=4, c=VIO3, arr=True) + T(580, 344, 'each piece of|advice stands on|a finding', 18, 700, VIO3, a='start')
save('en404-report', 4, 'The parts of a short report', 'Seven boxes from top to bottom. Title: topic, place, names, date. Summary: main finding and advice; it is written last and read first. 1 Introduction: why, and for whom? 2 Method: what, when, how many? 3 Findings: facts, with a table. 4 Conclusion: what do they mean? 5 Recommendations: who does what by when? An arrow goes from the findings to the recommendations: each piece of advice stands on a finding.', b, 456)

# 5 abstract
b = ''; x = 20
for h, s, w_, f, c in [('1 Purpose', 'Why? What did|I want to know?', 170, SOFT, INK), ('2 Method', 'What did I do,|with how many?', 160, SKY, '#fff'), ('3 Result', 'What did I find?|The main number', 250, SUN, INK), ('4 Conclusion', 'What does it|mean?|What next?', 160, MINT, INK)]:
    b += B(x, 60, w_, 130, f, 8, INK, 2) + T(x+w_/2, 90, h, 21, 700, c) + T(x+w_/2, 142, s, 18, 400, c); x += w_+7
b += T(400, 28, 'One paragraph, 120 to 150 words', 22, 700)
b += T(105, 216, 'present, past', 18, 700, VIO3) + T(277, 216, 'past', 18, 700, VIO3) + T(489, 216, 'past', 18, 700, VIO3) + T(701, 216, 'suggests, may', 18, 700, VIO3)
b += T(489, 246, 'the longest part', 18)
b += B(20, 274, 760, 54, '#fff', 8, INK, 2) + T(40, 301, 'Key words:', 19, 700, a='start') + T(150, 301, 'waiting time, queue, student services, college', 19, a='start')
b += B(20, 344, 760, 54, HOT, 8) + T(400, 371, 'Not here: citations, tables, promises, new facts', 20, 700)
save('en405-abstract', 5, 'The four moves of an abstract', 'One paragraph of 120 to 150 words with four parts. 1 Purpose: why, what did I want to know? Present and past tense. 2 Method: what did I do, with how many? Past. 3 Result: what did I find, the main number; past; this is the longest part. 4 Conclusion: what does it mean, what next? Suggests, may. Below are key words: waiting time, queue, student services, college. Not here: citations, tables, promises, new facts.', b, 412)

# 6 complaint
b = B(20, 14, 760, 56, HOT, 10) + T(400, 42, '“The lamp that I bought does not work.”', 22, 700) + L(400, 74, 400, 96, w=5, arr=True)
for i, (h, s, f, c) in enumerate([('1 Thank', 'Thank you for telling us about the lamp.', SOFT, INK), ('2 Sorry that', 'I am sorry that it did not work.', SUN, INK), ('3 Explain', 'A box was damaged on the way.', SOFT, INK), ('4 Solve', 'You can exchange it on any day.', MINT, INK), ('5 Close', 'If there is still a problem, please write to me.', SOFT, INK)]):
    y = 102+i*60; b += B(20, y, 190, 50, SKY, 8) + T(115, y+25, h, 21, 700, '#fff') + B(218, y, 562, 50, f, 8) + T(238, y+25, s, 20, a='start')
b += T(400, 422, 'sorry that = it happened.   sorry if = perhaps it did not', 20, 700, VIO3)
save('en406-complaint', 6, 'Five steps to answer a complaint', 'A complaint at the top: The lamp that I bought does not work. Five steps follow. 1 Thank: Thank you for telling us about the lamp. 2 Sorry that: I am sorry that it did not work. 3 Explain: A box was damaged on the way. 4 Solve: You can exchange it on any day. 5 Close: If there is still a problem, please write to me. Below: sorry that means it happened; sorry if means perhaps it did not.', b, 444)

# 7 cv
b = B(30, 12, 420, 484, '#fff', 6, INK, 3) + T(240, 40, 'ELIF DEMIR', 24, 700) + T(240, 66, 'town · telephone · serious email', 17)
for y, h, ls in [(92, 'Education', ['2021 to today  Business, third year', '2018–2021  Secondary school']), (184, 'Work', ['2022 to today  Pharmacy, Saturdays', '– Serve about 60 customers a day', '– Keep the order list', '2021  Helper, summer camp']), (330, 'Skills', ['Languages with a level', 'Computer programs']), (420, 'Other · References', ['First aid course'])]:
    b += B(44, y, 392, 28, SOFT, 4) + T(56, y+14, h, 18, 700, a='start') + ''.join(T(56, y+44+i*25, l, 17, a='start') for i, l in enumerate(ls))
for y, s, f in [(38, 'your name, large', SOFT), (136, 'newest first', SUN), (246, 'begin with a verb,|add a number', MINT), (374, 'honest: not too big,|not too small', HOT)]:
    b += L(494, y, 456, y, w=4, c=VIO3, arr=True) + B(500, y-30, 280, 60, f, 8) + T(640, y, s, 19, 700)
b += T(640, 456, 'One page is enough', 21, 700, VIO3)
save('en407-cv', 7, 'A curriculum vitae on one page', 'A page with the name Elif Demir at the top and town, telephone and a serious email. Education: 2021 to today, Business, third year; 2018 to 2021, secondary school. Work: 2022 to today, pharmacy on Saturdays, serve about 60 customers a day, keep the order list; 2021, helper at a summer camp. Skills: languages with a level, computer programs. Other and references: first aid course. Notes at the side: your name, large; newest first; begin with a verb, add a number; honest, not too big, not too small. One page is enough.', b, 508)

# 8 star
b = ''; x = 20
for h, t_, s, w_, f, c in [('S', 'Situation', 'Where?|When?', 130, SOFT, INK), ('T', 'Task', 'What was|my job?', 130, SKY, '#fff'), ('A', 'Action', 'What did I do?|First, then, after that', 320, SUN, INK), ('R', 'Result', 'What happened?|What did I learn?', 162, MINT, INK)]:
    b += B(x, 46, w_, 170, f, 10, INK, 2) + T(x+w_/2, 86, h, 46, 700, c) + T(x+w_/2, 128, t_, 21, 700, c) + T(x+w_/2, 176, s, 18, 400, c); x += w_+6
b += T(400, 22, 'Tell us about a time when ...', 21, 700)
b += T(153, 240, 'two sentences', 18, 700, VIO3) + T(452, 240, 'the longest part: say “I”', 18, 700, VIO3) + T(698, 240, 'one or two', 18, 700, VIO3)
for i, (h, s) in enumerate([('S', 'The computer in our pharmacy stopped, and thirty people were waiting.'), ('T', 'I had to take the orders.'), ('A', 'I wrote them on paper and told people how long it would take.'), ('R', 'Everybody got their medicine. Now we keep paper lists.')]):
    y = 266+i*42; b += B(20, y, 40, 36, [SOFT, SKY, SUN, MINT][i], 6) + T(40, y+18, h, 20, 700, '#fff' if i == 1 else INK) + T(74, y+18, s, 19, a='start')
save('en408-star', 8, 'An example in four steps', 'The question: Tell us about a time when. Four boxes: S, situation, where and when; T, task, what was my job; A, action, what did I do, the longest part, say I; R, result, what happened, what did I learn. Example. S: The computer in our pharmacy stopped, and thirty people were waiting. T: I had to take the orders. A: I wrote them on paper and told people how long it would take. R: Everybody got their medicine. Now we keep paper lists.', b, 440)

# 9 tools
b = B(270, 176, 260, 92, VIO3, 12) + T(400, 206, 'inflation', 26, 700, '#fff') + T(400, 242, 'the term comes last', 18, 400, '#fff')
for x, y, h, s, f in [(20, 14, '1 Plain word', 'Prices in general go up', SOFT), (420, 14, '2 Example', 'Ten eggs: 20 last year,|22 this year', SUN), (20, 312, '3 Comparison', 'A ladder that grows|while you climb', MINT), (420, 312, '4 For you', 'If your pay is the same,|you can buy less', HOT)]:
    b += B(x, y, 360, 112, f, 12, INK, 2) + T(x+180, y+28, h, 22, 700) + T(x+180, y+74, s, 19)
b += L(230, 130, 290, 172, w=4) + L(570, 130, 510, 172, w=4) + L(230, 308, 290, 272, w=4) + L(570, 308, 510, 272, w=4)
save('en409-tools', 9, 'Four tools to explain a term', 'The term inflation stands in the middle, with the words: the term comes last. Four boxes around it. 1 Plain word: Prices in general go up. 2 Example: Ten eggs, 20 last year, 22 this year. 3 Comparison: A ladder that grows while you climb. 4 For you: If your pay is the same, you can buy less.', b, 438)

# 10 plan
b = ''; x = 20
for h, m, s, w_, f, c in [('Opening', '1 min', 'hook|message|way', 95, HOT, INK), ('Point 1', '2 min', 'one idea|one example', 186, SOFT, INK), ('Point 2', '2 min', 'one idea|one number', 186, SOFT, INK), ('Point 3', '2 min', 'one idea|one example', 186, SOFT, INK), ('Closing', '1 min', 'message|again', 95, HOT, INK)]:
    b += B(x, 70, w_, 170, f, 6, INK, 2) + T(x+w_/2, 98, h, 20, 700, c) + T(x+w_/2, 126, m, 18, 700, VIO3 if f == SOFT else INK) + T(x+w_/2, 186, s, 18); x += w_+3
b += T(400, 28, 'Eight minutes: 800 to 950 words, one message', 22, 700)
b += ''.join(L(x, 292, x, 250, w=4, c=VIO3, arr=True) for x in (118, 307, 496, 683)) + T(400, 316, 'signposts: “That was the bottle. Now, what about the price?”', 20, 700, VIO3)
b += B(20, 346, 760, 60, SUN, 8) + T(400, 376, 'Too long? Cut a point. Do not speak faster.', 22, 700)
save('en410-plan', 10, 'A plan for eight minutes', 'A line of time with five boxes. Opening, 1 minute: hook, message, way. Point 1, 2 minutes: one idea, one example. Point 2, 2 minutes: one idea, one number. Point 3, 2 minutes: one idea, one example. Closing, 1 minute: message again. Arrows between the boxes are signposts, for example: That was the bottle. Now, what about the price? Eight minutes are 800 to 950 words with one message. Too long? Cut a point. Do not speak faster.', b, 420)

# 11 questions
b = ''
for i, (h, s, f, c) in enumerate([('1 Listen', 'to the end', SOFT, INK), ('2 Say it again', 'So you are|asking if ...', SKY, '#fff'), ('3 Answer', 'first the answer,|then one reason', SUN, INK), ('4 Check', 'Does this answer|your question?', MINT, INK)]):
    x = 20+i*195; b += B(x, 14, 175, 124, f, 12, INK, 2) + T(x+87, 44, h, 21, 700, c) + T(x+87, 94, s, 18, 400, c) + (L(x+176, 76, x+192, 76, w=4) if i < 3 else '')
b += T(400, 170, 'And when it is difficult?', 21, 700, VIO3)
for i, (h, s) in enumerate([('I do not know', 'I will find out and write to you.'), ('Unclear', 'Do you mean the price or the time?'), ('Three in one', 'Let me take the last one.'), ('Off the topic', 'I would be happy to talk about it later.'), ('Unfriendly', 'Find the real question, and answer this one.')]):
    y = 192+i*50; b += B(20, y, 210, 42, HOT, 6) + T(125, y+21, h, 19, 700) + B(238, y, 542, 42, '#fff', 6, INK, 2) + T(256, y+21, s, 19, a='start')
save('en411-questions', 11, 'Steps for questions after a talk', 'Four steps. 1 Listen to the end. 2 Say it again: So you are asking if. 3 Answer: first the answer, then one reason. 4 Check: Does this answer your question? And when it is difficult? I do not know: I will find out and write to you. Unclear: Do you mean the price or the time? Three in one: Let me take the last one. Off the topic: I would be happy to talk about it later. Unfriendly: Find the real question, and answer this one.', b, 450)
