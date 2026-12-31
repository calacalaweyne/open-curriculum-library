"""Original diagrams for RES301 Research Methods in Nursing. Loaded by figures.py. All in one function, so that helper names stay inside."""
def _rm():
    G, R, Y, U, V, W = '#dff3e6', '#fde3de', '#fff4cc', '#e3effc', '#ece6fb', '#fff'
    GT, RT, YT, BT, VT, GR = '#1d6b3f', '#a3261a', '#7a5b00', '#1b5fae', '#6b3fa0', '#8fa3b8'
    C5 = [BT, GT, YT, VT, RT]
    def P(d, f='none', st=None, w=2): return f'<path d="{d}" fill="{f}"' + (f' stroke="{st}" stroke-width="{w}" stroke-linecap="round"' if st else '') + '/>'
    def ti(s): return T(400, 26, s, 21, 700)
    def bx(x, y, w, h, s, f=U, z=16, k=600, c=INK): return B(x, y, w, h, f, 12) + T(x+w/2, y+h/2, s, z, k, c)
    def cd(x, y, w, h, head, s, hf=NAVY, f='#f7fbff', z=15.5, hz=16.5): return B(x, y, w, h, f, 12) + B(x, y, w, 40, hf, 12) + B(x, y+26, w, 14, hf, 0) + T(x+w/2, y+20, head, hz, 700, '#fff') + T(x+w/2, y+40+(h-40)/2, s, z, 500)
    def ar(*p, c=INK, w=4): return L(*p, c=c, w=w, arr=True)
    def pn(x, y, f, s=1.0): return O(x, y, 15*s, f) + P(f'M{x-24*s:.1f} {y+52*s:.1f} Q{x-24*s:.1f} {y+19*s:.1f} {x} {y+19*s:.1f} Q{x+24*s:.1f} {y+19*s:.1f} {x+24*s:.1f} {y+52*s:.1f}Z', f)
    def dot(x, y, f, r=8): return O(x, y, r, f)

    # 1
    b = ti('Five ways of knowing')
    for i, (h, s, w) in enumerate([('Tradition', '"We always|did it so"', 'Old errors|stay'), ('Authority', '"The professor|says so"', 'One person|can be wrong'), ('Experience', '"It worked for|my patients"', 'Few cases'), ('Trying out', '"Let us try|this"', 'Nobody writes|it down'), ('Research', 'A plan that others|can check', 'Needs time|and money')]):
        x = 16+i*156; b += cd(x, 56, 144, 200, h, '', C5[i] if i < 4 else NAVY, G if i == 4 else '#f7fbff') + T(x+72, 130, s, 15, 600) + L(x+20, 168, x+124, 168, c=GR, w=2) + T(x+72, 186, 'Weak side', 13.5, 700, RT) + T(x+72, 222, w, 14.5, 500)
    b += T(400, 284, 'Experience asks the question. Research helps to answer it', 18, 700)
    save('rm01-know', 1, 'Five ways of knowing', 'Five cards with a weak side each. Tradition: old errors stay. Authority: one person can be wrong. Experience: few cases. Trying out: nobody writes it down. Research: a plan that others can check, but it needs time and money. Experience asks the question, research helps to answer it.', b, 302)

    b = ti('Evidence-based practice')
    for x, y, f, s, tx, ty in [(400, 134, '#9cc4f0', 'Best|evidence', 400, 100), (330, 244, '#a9dcb9', 'Skill and|experience', 292, 276), (470, 244, '#f7cf8d', "Patient's wishes|and situation", 512, 276)]: b += f'<circle cx="{x}" cy="{y}" r="98" fill="{f}" fill-opacity=".72"/>' + T(tx, ty, s, 16, 700)
    b += T(400, 212, 'Good|decision', 16, 700)
    b += T(110, 90, 'Five steps', 18, 700)
    for i, s in enumerate(['Ask', 'Acquire', 'Appraise', 'Apply', 'Assess']): b += O(48, 126+i*42, 15, NAVY) + T(48, 126+i*42, str(i+1), 15, 700, '#fff') + T(74, 126+i*42, s, 17, 600, INK, 'start')
    b += bx(630, 130, 154, 130, 'One part is|missing?|The decision|is weak', R, 16, 700, RT)
    save('rm01-ebp', 1, 'Three parts of a good decision', 'Three circles overlap: best evidence, skill and experience, and the patient\'s wishes and situation. In the middle lies the good decision. If one part is missing, the decision is weak. Five steps: ask, acquire, appraise, apply, assess.', b, 356)

    b = ti('The question decides the kind of study')
    for i, (q, a, e, f, c) in enumerate([('How many?', 'Numbers', 'Count and measure|in many people', U, BT), ('Why? What is it like?', 'Words', 'Long talks with|a few people', V, VT), ('Does it work?', 'A comparison', 'With and without|the action', G, GT), ('What do all|studies say?', 'A review', 'Search all studies|by a written plan', Y, YT)]):
        x = 16+i*195; b += bx(x, 56, 182, 62, q, f, 17, 700) + ar(x+91, 118, x+91, 146) + cd(x, 150, 182, 118, a, e, c)
    save('rm01-types', 1, 'Four questions and four kinds of study', 'How many? leads to numbers: count and measure in many people. Why, or what is it like? leads to words: long talks with a few people. Does it work? leads to a comparison with and without the action. What do all studies say? leads to a review that searches all studies by a written plan.', b, 284)

    b = ti('A ladder for the question "Does it work?"')
    for i, (s, f, c) in enumerate([('Systematic reviews of good trials', NAVY, W), ('Randomised trials', '#174a7c', W), ('Cohort studies', BT, W), ('Case-control studies', '#3b7cc4', W), ('Surveys, case reports', '#cfe0f4', INK), ('Opinion of experts', U, INK)]):
        w = 310+i*48; b += B(300-w/2, 52+i*50, w, 44, f, 7) + T(300, 74+i*50, s, 16.5, 700, c)
    b += ar(612, 340, 612, 62, c=HOT, w=6) + T(626, 200, 'better protection|against error', 15.5, 700, INK, 'start') + T(400, 378, 'For "What is it like?" a good study with interviews is the best evidence', 16.5, 700)
    save('rm01-ladder', 1, 'The ladder of evidence', 'Six steps from the top: systematic reviews of good trials, randomised trials, cohort studies, case-control studies, surveys and case reports, opinion of experts. Higher steps protect better against error for the question does it work. For the question what is it like, a good study with interviews is the best evidence.', b, 396)

    # 2
    b = ti('From a wide topic to one question')
    for i, (l, s) in enumerate([('Topic', 'Diarrhoea in children'), ('Narrower', 'Treatment at home'), ('One part', 'Preparing ORS'), ('Who, where', 'Caregivers here')]):
        w = 620-i*116; y = 50+i*62; b += P(f'M{400-w/2} {y} H{400+w/2} L{400+w/2-52} {y+54} H{400-w/2+52}Z', [U, '#cfe0f4', '#a9c8ec', '#7fb0e2'][i]) + T(400, y+18, l, 14, 700, '#33475f') + T(400, y+38, s, 17, 700)
    b += ar(400, 298, 400, 320) + bx(90, 324, 620, 58, 'How many caregivers prepare ORS correctly,|and does a demonstration make a difference?', NAVY, 17, 700, '#fff')
    save('rm02-funnel', 2, 'The funnel from topic to question', 'A funnel with four levels: diarrhoea in children, treatment at home, preparing oral rehydration salts, caregivers at Riverside. Below stands the question: how many caregivers prepare the salts correctly, and does a demonstration make a difference?', b, 398)

    b = ti('Three frames for a question')
    for i, (h, u, r, c, f) in enumerate([('PICO', 'Does an action help?', [('P', 'people'), ('I', 'intervention'), ('C', 'comparison'), ('O', 'outcome')], BT, U), ('PEO', 'Is there a link?', [('P', 'people'), ('E', 'exposure'), ('O', 'outcome')], GT, G), ('PICo', 'What is it like?', [('P', 'people'), ('I', 'interest'), ('Co', 'context')], VT, V)]):
        x = 20+i*262; b += cd(x, 54, 236, 262, h, '', c, f, hz=20) + T(x+118, 118, u, 17, 700)
        for k, (l, s) in enumerate(r): b += O(x+44, 160+k*40, 16, c) + T(x+44, 160+k*40, l, 15, 700, '#fff') + T(x+72, 160+k*40, s, 17, 600, INK, 'start')
    save('rm02-pico', 2, 'PICO, PEO and PICo', 'Three frames. PICO for does an action help: people, intervention, comparison, outcome. PEO for is there a link: people, exposure, outcome. PICo for what is it like: people, interest, context.', b, 332)

    b = ti('Four parts of a problem statement')
    for i, (h, s, c, f) in enumerate([('What should be', 'The ideal,|with a source', GT, G), ('What is', 'The problem,|with numbers', RT, R), ('The gap', 'What we do|not know', YT, Y), ('The use', 'Who will do what|with the answer', BT, U)]):
        x = 16+i*196; b += cd(x, 56, 172, 118, h, s, c, f, 16) + (ar(x+173, 116, x+194, 116) if i < 3 else '')
    b += T(400, 204, 'Half a page to one page. No numbers without a source', 17, 700)
    save('rm02-problem', 2, 'Four parts of a problem statement', 'Four cards in a row. What should be: the ideal, with a source. What is: the problem, with numbers. The gap: what we do not know. The use: who will do what with the answer.', b, 222)

    b = ti('The golden thread')
    b += P('M20 122 C120 60 160 180 260 122 S420 60 500 122 S680 180 780 122', 'none', '#d9a300', 7)
    for i, (h, s) in enumerate([('Question', 'Can they|mix it?'), ('Objective', 'Measure|the share'), ('Variable', 'Correct:|six steps'), ('Item', 'Check-|list'), ('Analysis', '% with|95% CI'), ('Table', 'Table 2'), ('Conclusion', 'About|half')]):
        x = 62+i*113; b += O(x, 122, 48, '#fff8e0', '#d9a300', 4) + T(x, 122, h, 14.5 if i < 6 else 13.5, 700) + T(x, 202, s, 15, 600)
    b += T(400, 250, 'If one bead is missing, the thread breaks', 18, 700)
    save('rm02-thread', 2, 'The golden thread from question to conclusion', 'Seven beads on one golden thread: question, can they mix it; objective, measure the share; variable, correct means six steps; item, checklist; analysis, percent with confidence interval; table 2; conclusion, about half. If one bead is missing, the thread breaks.', b, 268)

    b = ti('A third factor can mislead')
    b += bx(40, 210, 250, 62, 'Has seen a|demonstration', U, 17, 700) + bx(510, 210, 250, 62, 'Prepares ORS|correctly', G, 17, 700) + bx(275, 60, 250, 62, 'Years of schooling|(confounder)', Y, 17, 700)
    b += ar(275, 116, 180, 204, c=YT) + ar(525, 116, 620, 204, c=YT) + L(294, 241, 498, 241, c=RT, w=4, arr=True, dash='9 8') + T(398, 222, 'cause, or not?', 16, 700, RT)
    b += T(400, 304, 'What you do not measure, you cannot check later', 17, 700)
    save('rm02-confounder', 2, 'The confounder', 'Years of schooling points to both: having seen a demonstration and preparing ORS correctly. Between the demonstration and the correct preparation is a dashed arrow with the question: cause, or not? What you do not measure, you cannot check later.', b, 322)

    # 3
    b = ti('Where to look for studies')
    for i, (h, s, c) in enumerate([('PubMed', 'Health and biology.|Often only the summary', BT), ('PMC, DOAJ', 'Complete articles,|free', GT), ('Research4Life', 'Paid journals through|your library', VT), ('Cochrane', 'Systematic|reviews', RT), ('Google Scholar', 'Almost all, also weak.|"Cited by"', YT), ('Global Index Medicus', 'Journals of the|regions', BT)]):
        b += cd(20+(i % 3)*262, 54+(i//3)*126, 236, 108, h, s, c)
    b += T(400, 322, 'Use at least two, and ask the librarian', 18, 700)
    save('rm03-places', 3, 'Six places to look for studies', 'Six cards. PubMed: health and biology, often only the summary. PMC and DOAJ: complete free articles. Research4Life: paid journals through your library. Cochrane: systematic reviews. Google Scholar: almost all, also weak, with cited by. Global Index Medicus: journals of the regions. Use at least two.', b, 340)

    b = ti('Build the search from blocks')
    for i, (h, w, c, f) in enumerate([('People', ['mother*', 'caregiver*', 'parent*'], BT, U), ('ORS', ['"oral rehydration"', '"rehydration solution*"', 'ORS'], GT, G), ('Preparation', ['prepar*', 'mixing', 'practice*'], VT, V)]):
        x = 20+i*274; b += B(x, 54, 212, 226, f, 12) + T(x+106, 78, h, 18, 700, c)
        for k, s in enumerate(w): b += B(x+14, 98+k*62, 184, 38, '#fff', 8) + T(x+106, 117+k*62, s, 15.5, 700) + (T(x+106, 148+k*62, 'OR', 15, 700, c) if k < 2 else '')
        if i < 2: b += O(x+243, 168, 27, HOT) + T(x+243, 168, 'AND', 15.5, 700, '#fff')
    b += T(200, 310, 'OR makes the net wider', 17, 700, BT) + T(600, 310, 'AND makes it narrower', 17, 700, '#c2410c')
    save('rm03-blocks', 3, 'Three blocks with OR and AND', 'Three blocks of search words. People: mother, caregiver, parent. ORS: oral rehydration, rehydration solution, ORS. Preparation: prepare, mixing, practice. Inside a block the words are joined with OR, which makes the net wider. Between the blocks stands AND, which makes it narrower.', b, 328)

    b = ti('Show how you chose (invented numbers)')
    for i, (l, r) in enumerate([('401 found|in three databases', '96 were there twice'), ('305 titles and|summaries read', '281 did not fit the rules'), ('24 articles|read completely', '6 other people or theme|4 without complete text'), ('14 in the review', None)]):
        y = 54+i*84; b += bx(110, y, 250, 58, l, [U, U, U, G][i], 17, 700)
        if r: b += ar(235, y+58, 235, y+83) + ar(360, y+29, 446, y+29, c=RT) + bx(450, y, 270, 58, r, R, 15.5, 600)
    save('rm03-flow', 3, 'Flow of a literature search', 'A flow diagram with invented numbers. 401 found in three databases, 96 were there twice. 305 titles and summaries read, 281 did not fit the rules. 24 articles read completely, 6 had other people or another theme and 4 had no complete text. 14 are in the review.', b, 380)

    b = ti('A reference manager works for you')
    for i, (h, s, c) in enumerate([('Save', 'One click|on the page', BT), ('Check', 'Author, year,|title, pages', RT), ('Order', 'Tags and|one note', VT), ('Cite', 'In the text and|in the list', GT), ('Copy', 'A second place,|each week', YT)]):
        x = 14+i*158; b += cd(x, 56, 138, 112, h, s, c) + (ar(x+139, 112, x+157, 112, w=3) if i < 4 else '')
    b += bx(20, 190, 760, 46, 'The program makes the list. You are responsible for every line', NAVY, 17, 700, '#fff')
    save('rm03-zotero', 3, 'Five steps with a reference manager', 'Five steps: save with one click, check author, year, title and pages, order with tags and one note, cite in the text and in the list, copy to a second place each week. The program makes the list, but you are responsible for every line.', b, 252)

    # 4
    b = ti('The map of an article')
    for i, (h, s, c) in enumerate([('Summary', 'Is it for me?', BT), ('Introduction', 'Why? The question stands at the end', GT), ('Methods', 'What did they do? Can I trust it?', RT), ('Results', 'What did they find? Tables first', VT), ('Discussion', 'What do they think that it means?', YT), ('End', 'Who paid?', '#41536b')]):
        y = 50+i*46; b += B(150, y, 130, 40, c, 6) + T(215, y+20, h, 16, 700, '#fff') + B(284, y, 330, 40, '#f1f6fc', 6) + T(298, y+20, s, 15.5, 600, INK, 'start')
    b += T(72, 74, 'Round 1|5 minutes', 15.5, 700, BT) + ar(116, 78, 146, 72, c=BT, w=3) + ar(100, 98, 146, 116, c=BT, w=3) + T(704, 176, 'Round 2|30 minutes', 15.5, 700, RT) + ar(652, 170, 618, 162, c=RT, w=3) + ar(652, 184, 618, 206, c=RT, w=3) + T(704, 254, 'Round 3|later', 15.5, 700, YT) + ar(662, 254, 618, 254, c=YT, w=3)
    save('rm04-map', 4, 'The map of an article, in three rounds', 'Six parts: summary, introduction, methods, results, discussion, and the end with who paid. Round one, five minutes: summary and the question at the end of the introduction. Round two, thirty minutes: methods and results. Round three, later: discussion.', b, 338)

    b = ti('Three questions for every study')
    for i, (h, s, c, f) in enumerate([('1. Is it valid?', 'Fair plan?|Measured well?|Who is missing?', RT, R), ('2. What are the results?', 'How large?|How sure?', BT, U), ('3. Does it help here?', 'Similar people?|Possible? Wanted?', GT, G)]):
        x = 20+i*262; b += cd(x, 56, 236, 126, h, s, c, f, 17) + (ar(x+237, 118, x+261, 118) if i < 2 else '')
    b += ar(138, 184, 138, 212, c=RT) + bx(20, 216, 236, 46, 'No? You can stop here', '#fff4cc', 16, 700, YT)
    save('rm04-three', 4, 'Three questions for every study', 'Three cards. One, is it valid: fair plan, measured well, who is missing. If the answer is no, you can stop here. Two, what are the results: how large, how sure. Three, does it help here: similar people, possible, wanted.', b, 278)

    b = ti('Three other explanations')
    def tg(cx, pts): return O(cx, 128, 66, '#fff', RT, 3) + O(cx, 128, 42, '#fff', RT, 3) + O(cx, 128, 17, R, RT, 3) + ''.join(O(cx+x, 128+y, 6, NAVY) for x, y in pts)
    b += tg(138, [(-40, 10), (22, -44), (35, 30), (-14, 44), (4, -8), (-30, -34), (50, -10)]) + tg(400, [(34, -34), (42, -28), (36, -44), (46, -40), (40, -36), (30, -42), (48, -32)])
    b += bx(590, 62, 150, 40, 'Third factor', Y, 15.5, 700) + bx(552, 156, 90, 36, 'A', U, 17, 700) + bx(690, 156, 90, 36, 'B', G, 17, 700) + ar(630, 102, 600, 152, c=YT) + ar(700, 102, 732, 152, c=YT)
    for x, h, s in [(138, 'Chance', 'It was luck.|More people help'), (400, 'Bias', 'An error in the plan.|More people do not help'), (665, 'Confounding', 'Something else is behind it.|Compare equal with equal')]: b += T(x, 220, h, 19, 700) + T(x, 262, s, 15.5, 500)
    save('rm04-other', 4, 'Chance, bias and confounding', 'Three pictures. Chance: shots are spread around the middle of a target; it was luck, more people help. Bias: all shots are close together beside the middle; an error in the plan, more people do not help. Confounding: a third factor points to both A and B; compare equal with equal.', b, 298)

    # 5
    b = ti('The question chooses the design')
    b += bx(270, 48, 260, 46, 'Do I change something?', NAVY, 17, 700, '#fff') + ar(270, 71, 180, 112) + ar(530, 71, 620, 112) + T(206, 76, 'no', 16, 700) + T(594, 76, 'yes', 16, 700)
    b += bx(50, 116, 260, 44, 'I watch: when do I look?', U, 16.5, 700) + bx(490, 116, 260, 44, 'I test: are the groups random?', G, 16.5, 700)
    for x, l, h, f, x0 in [(16, 'once', 'Cross-|sectional', U, 120), (152, 'back', 'Case-|control', U, 180), (288, 'forward', 'Cohort', U, 240), (450, 'yes', 'Randomised|trial', G, 570), (622, 'no', 'Quasi-|experiment', G, 670)]:
        w = 124 if x < 400 else 156; b += ar(x0, 160, x+w/2, 212, w=3) + bx(x, 216, w, 60, h, f, 16.5, 700) + T(x+w/2, 292, l, 15.5, 700, HOT)
    save('rm05-tree', 5, 'A tree to choose the design', 'Do I change something? If no, I watch: looking once is a cross-sectional study, looking back is a case-control study, looking forward is a cohort study. If yes, I test: random groups make a randomised trial, groups that are not random make a quasi-experiment.', b, 310)

    b = ti('Photograph, looking back, film')
    for i, (h, s, c, f) in enumerate([('Cross-sectional', 'Everything at one time', BT, U), ('Case-control', 'Begin with ill and not ill, look back', RT, R), ('Cohort', 'Begin with exposed and not exposed, follow', GT, G)]):
        y = 52+i*92; b += B(20, y, 760, 80, f, 12) + T(36, y+24, h, 17.5, 700, c, 'start') + T(36, y+54, s, 15, 500, INK, 'start') + L(400, y+40, 760, y+40, c=GR, w=3)
        b += {0: O(580, y+40, 17, c) + T(580, y+68, 'now', 14.5, 700), 1: ar(700, y+40, 440, y+40, c=c, w=7) + O(716, y+40, 14, c) + T(716, y+68, 'start', 14.5, 700) + T(450, y+68, 'what came before', 14.5, 700, INK, 'start'), 2: ar(460, y+40, 730, y+40, c=c, w=7) + O(444, y+40, 14, c) + T(444, y+68, 'start', 14.5, 700) + T(740, y+68, 'what happens', 14.5, 700, INK, 'end')}[i]
    b += T(580, 342, 'time', 15.5, 700) + ar(430, 330, 740, 330, w=3)
    save('rm05-time', 5, 'Three designs on the arrow of time', 'Three lines on an arrow of time. Cross-sectional: everything at one time, now. Case-control: begin with ill and not ill people and look back at what came before. Cohort: begin with exposed and not exposed people and follow what happens.', b, 358)

    b = ti('A fair experiment')
    for k in range(12): b += pn(50+(k % 4)*42, 90+(k//4)*66, [BT, HOT, GT][k % 3], .62)
    b += O(270, 170, 40, Y, YT, 3) + T(270, 170, 'by|chance', 15.5, 700) + ar(212, 170, 228, 170) + ar(306, 150, 370, 110) + ar(306, 190, 370, 232)
    for y, h, f, c in [(64, 'New way', G, GT), (190, 'Usual way', U, BT)]:
        b += B(374, y, 190, 100, f, 12) + T(469, y+18, h, 16, 700, c)
        for k in range(6): b += pn(396+k*29, y+46, [BT, HOT, GT][k % 3], .55)
        b += ar(564, y+50, 610, y+50)
    b += bx(614, 64, 170, 226, 'Measured|in the same way,|at the same time.||Best: who measures|does not know|the groups', '#f1f6fc', 15.5, 600)
    b += T(400, 326, 'Chance shares out also what we do not know', 17.5, 700)
    save('rm05-rct', 5, 'Random groups and the same measurement', 'Twelve people are divided by chance into two similar groups. One gets the new way, one the usual way. Both are measured in the same way at the same time, best by somebody who does not know the groups. Chance shares out also what we do not know.', b, 344)

    b = ti('Why a comparison group is needed')
    X, Yy = (lambda v: 130+v*300), (lambda v: 60+(175-v)*13)
    for v in (160, 165, 170, 175): b += L(110, Yy(v), 450, Yy(v), c='#dbe4ee', w=1.5) + T(100, Yy(v), str(v), 15, 600, '#41536b', 'end')
    b += L(X(0), Yy(172), X(1), Yy(160), c=RT, w=5) + L(X(0), Yy(171), X(1), Yy(163), c=BT, w=5, dash='10 7')
    for x, v, c in [(0, 172, RT), (1, 160, RT), (0, 171, BT), (1, 163, BT)]: b += O(X(x), Yy(v), 7, c)
    b += T(130, 284, 'before', 16, 700) + T(430, 284, 'after 4 weeks', 16, 700) + T(446, Yy(160), '160', 15, 700, RT, 'start') + T(446, Yy(163), '163', 15, 700, BT, 'start')
    b += T(520, 76, 'With healthy week: 12 lower', 17, 700, RT, 'start') + T(520, 110, 'Without it: 8 lower', 17, 700, BT, 'start') + bx(520, 136, 260, 56, 'Probable effect:|12 − 8 = 4 mmHg', Y, 17.5, 700) + T(520, 236, 'Also change by themselves:|extreme values, time, season,|being watched', 15.5, 500, INK, 'start')
    save('rm05-before', 5, 'Before and after, with a comparison', 'A line chart of the mean blood pressure. With the healthy week it falls from 172 to 160, which is 12 lower. In similar patients without it, it falls from 171 to 163, which is 8 lower. The probable effect is 12 minus 8, which is 4. Extreme values, time, season and being watched also change results.', b, 304)

    # 6
    b = ti('Two ways to learn about home births')
    b += cd(20, 54, 370, 226, 'Numbers', '', BT, U) + cd(410, 54, 370, 226, 'Words', '', VT, V)
    for i, (l, v) in enumerate([('money', 55), ('distance', 30), ('other', 15)]): b += T(110, 124+i*38, l, 15.5, 600, INK, 'end') + B(120, 112+i*38, v*3.6, 24, BT, 4) + T(128+v*3.6, 124+i*38, f'{v}%', 15, 700, INK, 'start')
    b += T(205, 254, 'Many people, few details. Answers known before', 14.5, 600)
    b += B(440, 108, 310, 66, '#fff', 14) + P('M500 172 l-8 22 l30 -22Z', '#fff') + T(595, 141, '"They leave you alone in there,|and nobody may come in."', 16, 700) + T(595, 216, 'Few people, many details.', 14.5, 600) + T(595, 254, 'Finds answers that nobody had expected', 14.5, 600)
    b += T(400, 306, 'Numbers show how much. Words show why', 18, 700)
    save('rm06-two', 6, 'Numbers and words about the same question', 'Left, numbers: a bar chart of reasons for home birth, money 55 percent, distance 30, other 15. Many people, few details, answers known before. Right, words: a quotation, they leave you alone in there and nobody may come in. Few people, many details, finds answers that nobody had expected. The numbers are invented.', b, 324)

    b = ti('Three ways to collect words and actions')
    for i, (h, s, w, c, f) in enumerate([('Interview', 'Private stories|30 to 60 minutes', 'Takes time', BT, U), ('Focus group', 'Shared opinions|6 to 10 people', 'No secrets here', VT, V), ('Observation', 'What people do|with a plan', 'Does not show why', GT, G)]):
        x = 20+i*262; b += cd(x, 54, 236, 262, h, '', c, f) + T(x+118, 236, s, 16, 600) + T(x+118, 290, w, 15.5, 700, RT)
        if i == 0: b += pn(x+76, 128, c, 1.1) + pn(x+160, 128, HOT, 1.1)
        if i == 1: b += ''.join(pn(x+34+k*34, 128+(10 if k in (0, 5) else 0), HOT if k == 2 else c, .7) for k in range(6)) + O(x+118, 190, 14, '#d8ccf5')
        if i == 2: b += pn(x+60, 128, HOT, 1.1) + B(x+124, 116, 66, 76, '#fff', 6, c, 2.5) + ''.join(L(x+136, 134+k*18, x+178, 134+k*18, c=GR, w=3) for k in range(3))
    save('rm06-ways', 6, 'Interview, focus group and observation', 'Three cards. Interview: private stories, 30 to 60 minutes, takes time. Focus group: shared opinions, 6 to 10 people, no secrets here. Observation: what people do, with a plan, but it does not show why.', b, 332)

    b = ti('An interview guide is a funnel')
    for i, (h, s) in enumerate([('Open the door', '"Tell me about your children."'), ('Main question', '"Tell me about the last time ..."'), ('Go deeper', '"Can you give me an example?"'), ('Close', '"What did I not ask?"')]):
        w = 700-i*120; y = 52+i*62; b += P(f'M{400-w/2} {y} H{400+w/2} L{400+w/2-54} {y+54} H{400-w/2+54}Z', ['#ece6fb', '#d8ccf5', '#c1aeec', '#a88fe0'][i]) + T(400, y+17, h, 14.5, 700, '#3a2168') + T(400, y+38, s, 16, 700)
    b += T(400, 322, 'Speak 10%, listen 90%. Count to five in the silence', 17.5, 700)
    save('rm06-funnel', 6, 'From open to deep', 'A funnel with four levels. Open the door: tell me about your children. Main question: tell me about the last time. Go deeper: can you give me an example? Close: what did I not ask? Speak ten percent, listen ninety percent, count to five in the silence.', b, 340)

    b = ti('Four signs of trustworthiness')
    for i, (h, q, s, c, f) in enumerate([('Credibility', 'True for the people?', 'Enough time, two ways,|show them the findings', BT, U), ('Transferability', 'Could it hold elsewhere?', 'Describe place|and people', GT, G), ('Dependability', 'Can others follow?', 'A diary of|all decisions', YT, Y), ('Confirmability', 'From the data?', 'Quotations,|two coders', VT, V)]):
        x = 16+i*196; b += cd(x, 54, 180, 164, h, '', c, f) + T(x+90, 118, q, 14.8, 700) + T(x+90, 172, s, 15, 500)
    b += bx(16, 234, 768, 46, 'You are the instrument: what do you expect to hear?', NAVY, 17.5, 700, '#fff')
    save('rm06-trust', 6, 'Four signs of trustworthiness', 'Four cards. Credibility: is it true for the people; enough time, two ways, show them the findings. Transferability: could it hold elsewhere; describe place and people. Dependability: can others follow; a diary of all decisions. Confirmability: is it from the data; quotations and two coders. You are the instrument: what do you expect to hear?', b, 296)

    # 7
    b = ti('From everybody to the sample')
    for rx, ry, f in [(370, 150, U), (270, 116, '#cfe0f4'), (165, 78, '#a9c8ec')]: b += f'<ellipse cx="400" cy="{212}" rx="{rx}" ry="{ry}" fill="{f}"/>'
    b += O(400, 218, 48, NAVY) + T(400, 218, 'Sample|300', 17, 700, '#fff') + T(400, 80, 'Target: caregivers in the district', 16.5, 700) + T(400, 114, 'Accessible: registered at Riverside', 16, 700) + T(400, 152, 'List: 900 names', 16, 700)
    b += T(400, 384, 'Who is not on the list? Write it as a limit', 17.5, 700)
    save('rm07-pop', 7, 'Target population, list and sample', 'Four shapes, one inside the other. The target: caregivers in the district. The accessible population: registered at Riverside. The list with 900 names. The sample of 300. Who is not on the list? Write it as a limit.', b, 402)

    b = ti('Four ways to choose 6 of 24')
    pick = [{1, 5, 10, 14, 19, 21}, {2, 6, 10, 14, 18, 22}, {1, 4, 9, 14, 17, 22}, {0, 1, 6, 7, 12, 13}]
    for i, (h, s, c) in enumerate([('Simple random', 'by numbers|from a box', GT), ('Systematic', 'every 4th,|random start', GT), ('Stratified', 'by chance in|each group', GT), ('Convenience', 'who is|nearest', RT)]):
        x = 20+i*195; b += B(x, 54, 175, 262, G if i < 3 else R, 12) + T(x+87, 78, h, 17, 700, c)
        for k in range(24):
            r, q = divmod(k, 6); cx, cy = x+22+q*26, 112+r*30
            b += (B(cx-10, cy-10, 20, 20, 'none', 4, c, 2.5) if k in pick[i] else '') + dot(cx, cy, (BT if q < 3 else '#d97706') if i == 2 else (NAVY if k in pick[i] else GR), 7)
        b += T(x+87, 264, s, 15.5, 600)
    b += T(400, 344, 'Chance protects against choosing the easy ones', 17.5, 700)
    save('rm07-ways', 7, 'Four ways to choose', 'Four fields with 24 dots each, of which 6 are chosen. Simple random: by numbers from a box. Systematic: every fourth with a random start. Stratified: by chance in each of two groups. Convenience: who is nearest, all in one corner. Chance protects against choosing the easy ones.', b, 362)

    b = ti('How many? Three steps')
    for i, (h, s, n, c, f) in enumerate([('1. Formula', '1.96² × 0.5 × 0.5 ÷ 0.05²', '385', BT, U), ('2. Small population', '384.2 ÷ (1 + 383.2 ÷ 900)', '270', GT, G), ('3. Some say no', '270 ÷ 0.90', '300', '#c2410c', '#ffe9d6')]):
        x = 20+i*262; b += cd(x, 56, 236, 156, h, '', c, f) + T(x+118, 118, s, 16, 600) + T(x+118, 172, n, 38, 700, c) + (ar(x+237, 134, x+261, 134) if i < 2 else '')
    b += T(400, 242, 'Always round up, and show every step', 17.5, 700)
    save('rm07-size', 7, 'Sample size in three steps', 'Three steps. Formula: 1.96 squared times 0.5 times 0.5 divided by 0.05 squared gives 385. Small population of 900: 384.2 divided by 1 plus 383.2 over 900 gives 270. Some say no: 270 divided by 0.90 gives 300. Always round up and show every step.', b, 260)

    b = ti('Repair the question')
    b += T(196, 58, 'Weak', 18, 700, RT) + T(600, 58, 'Better', 18, 700, GT)
    for i, (w, g) in enumerate([('"Friendly and quick staff?"', 'Two questions'), ('"Do you often forget tablets?"', '"In the last 7 days, on how many days?"'), ('"As recommended, do you ...?"', '"What did you do yesterday?"'), ('0–5, 5–10, 15–20', '0–4, 5–9, 10–14, 15 or more')]):
        y = 78+i*54; b += bx(20, y, 350, 44, w, R, 16) + ar(374, y+22, 406, y+22) + bx(410, y, 370, 44, g, G, 16, 700)
    save('rm07-items', 7, 'Four weak questions and their repair', 'Four pairs. Friendly and quick staff becomes two questions. Do you often forget tablets becomes in the last 7 days, on how many days. As recommended, do you becomes what did you do yesterday. The boxes 0 to 5, 5 to 10, 15 to 20 become 0 to 4, 5 to 9, 10 to 14, 15 or more.', b, 304)

    b = ti('Into the local language and back')
    for i, (h, s, c) in enumerate([('Forward', 'Two people,|separately', BT), ('Compare', 'One version', VT), ('Back', 'A person who has|not seen the original', RT), ('Repair', 'Same meaning,|not same words', YT), ('Try out', '5 to 10 people:|"What does it mean?"', GT)]):
        x = 10+i*159; b += cd(x, 56, 143, 122, h, s, c, z=13.4) + (ar(x+143, 118, x+158, 118, w=3) if i < 4 else '')
    b += T(400, 208, '"Do you feel blue?" came back as "Is your skin blue?"', 17, 700)
    save('rm07-translate', 7, 'Five steps of translation', 'Five steps: forward by two people separately, compare to one version, back by a person who has not seen the original, repair to the same meaning and not the same words, try out with 5 to 10 people. Example: do you feel blue came back as is your skin blue.', b, 226)

    b = ti('Reliable is not yet valid')
    def t3(cx, pts): return ''.join(O(cx, 130, r, f, BT, 3) for r, f in [(70, '#fff'), (45, U), (19, '#9cc4f0')]) + ''.join(O(cx+x, 130+y, 6.5, RT) for x, y in pts)
    b += t3(138, [(-44, 12), (30, -44), (40, 34), (-10, 52), (8, -14), (-36, -36)]) + t3(400, [(36, -36), (44, -30), (38, -46), (48, -42), (30, -30), (42, -38)]) + t3(662, [(0, 0), (8, 6), (-8, 4), (4, -9), (-5, -8), (10, -4)])
    for x, h, s in [(138, 'Not reliable', 'Each time another result'), (400, 'Reliable, not valid', 'Always the same error'), (662, 'Reliable and valid', 'Right each time')]: b += T(x, 226, h, 17.5, 700) + T(x, 252, s, 15.5, 500)
    save('rm07-target', 7, 'Reliable and valid', 'Three targets. Not reliable: the shots are spread, each time another result. Reliable but not valid: the shots are close together beside the middle, always the same error. Reliable and valid: the shots are together in the middle, right each time.', b, 272)

    # 8
    b = ti('Harm came first, then the rules')
    b += L(40, 168, 760, 168, w=6, c=NAVY)
    for i, (yr, h, a, k) in enumerate([('1940s', 'Camp experiments', 'Nuremberg Code|1947', R), ('1932–72', 'Tuskegee', 'Belmont Report|1979', R), ('1950s–70s', 'Willowbrook', 'Rules for|children', R), ('1996', 'Kano', 'Stronger national|committees', R)]):
        x = 110+i*193; b += O(x, 168, 10, HOT) + bx(x-88, 62, 176, 72, f'{yr}|{h}', R, 16, 700, RT) + L(x, 134, x, 158, w=3, c=GR) + ar(x, 178, x, 202, c=GT) + bx(x-88, 206, 176, 62, a, G, 16, 700, GT)
    b += T(400, 298, 'Today: Declaration of Helsinki (1964, newest version 2024) and national laws', 16.5, 700)
    save('rm08-history', 8, 'Four harms and the rules that followed', 'A line with four events. Camp experiments in the 1940s led to the Nuremberg Code of 1947. Tuskegee, 1932 to 1972, led to the Belmont Report of 1979. Willowbrook in the 1950s to 1970s led to rules for children. Kano in 1996 led to stronger national committees. Today: the Declaration of Helsinki and national laws.', b, 316)

    b = ti('Three pillars of the Belmont Report')
    b += P('M400 44 L740 104 H60Z', NAVY) + T(400, 88, 'Protect the people', 18, 700, '#fff')
    for i, (h, s, u, c, f) in enumerate([('Respect', 'People decide.|Protect those|who cannot', 'Consent', BT, U), ('Beneficence', 'Little harm,|much benefit', 'Risk and benefit', GT, G), ('Justice', 'Share burden and|benefit fairly', 'Fair choice', YT, Y)]):
        x = 90+i*215; b += B(x, 112, 190, 190, f, 4) + T(x+95, 138, h, 18.5, 700, c) + T(x+95, 192, s, 15.5, 500) + B(x+14, 248, 162, 38, c, 8) + T(x+95, 267, u, 15.5, 700, '#fff')
    b += B(60, 306, 680, 20, NAVY, 3)
    save('rm08-belmont', 8, 'Respect, beneficence, justice', 'A house with three pillars that protect the people. Respect: people decide, protect those who cannot; it leads to consent. Beneficence: little harm and much benefit; it leads to weighing risk and benefit. Justice: share burden and benefit fairly; it leads to a fair choice of people.', b, 340)

    b = ti('Ten answers before a yes')
    for i, s in enumerate(['Who are we?', 'What do we want to find out?', 'Why you?', 'What happens, how long?', 'What can be unpleasant?', 'Who has the benefit?', 'Who sees the answers?', 'You may say no or stop', 'What do you get?', 'Whom can you ask?']):
        x, y = 20+(i//5)*390, 52+(i % 5)*46; hot = i == 7
        b += B(x, y, 370, 39, Y if hot else U, 8) + O(x+22, y+19, 14, HOT if hot else NAVY) + T(x+22, y+19, str(i+1), 14.5, 700, '#fff') + T(x+46, y+19, s, 16.5, 700 if hot else 600, INK, 'start')
    b += T(400, 304, 'Then ask: "Tell me in your own words what we will do."', 17.5, 700)
    save('rm08-sheet', 8, 'Ten answers on the information sheet', 'Ten points: who are we, what do we want to find out, why you, what happens and how long, what can be unpleasant, who has the benefit, who sees the answers, you may say no or stop, what do you get, whom can you ask. Then ask: tell me in your own words what we will do.', b, 322)

    b = ti('The way to approval')
    for i, (h, s, c) in enumerate([('Proposal', 'Supervisor|signs', BT), ('Committee', '4 to 12 weeks,|questions', RT), ('Study site', 'Written|permission', YT), ('Pilot test', 'and repair', VT), ('Collection', 'Report harm|at once', GT)]):
        x = 14+i*158; b += cd(x, 56, 138, 112, h, s, c) + (ar(x+139, 112, x+157, 112, w=3) if i < 4 else '')
    b += L(478, 44, 478, 184, c=RT, w=5, dash='9 7') + bx(14, 194, 450, 46, 'Before this line: no data, no participants', R, 16.5, 700, RT) + bx(492, 194, 294, 46, 'A change? Ask again first', Y, 16.5, 700, YT)
    save('rm08-path', 8, 'From proposal to collection', 'Five steps: proposal signed by the supervisor, committee with 4 to 12 weeks and questions, study site with written permission, pilot test and repair, collection with report of harm at once. A red line stands before the pilot test: before it no data and no participants. If something changes, ask the committee again first.', b, 256)

    b = ti('Dishonest and honest ways')
    for i, (h, s, g) in enumerate([('Fabrication', 'Inventing data', '"We got 212 and not 300."'), ('Falsification', 'Changing or hiding data', '"Five do not fit. Here is why."'), ('Plagiarism', "Others' words as my own", '"As Lee (2021) writes ..."')]):
        y = 54+i*76; b += B(20, y, 330, 64, R, 10) + T(185, y+20, h, 17.5, 700, RT) + T(185, y+45, s, 15.5, 500) + ar(354, y+32, 406, y+32, c=GT) + bx(410, y, 370, 64, g, G, 17, 700, GT)
    save('rm08-honest', 8, 'Three kinds of misconduct and the honest way', 'Three pairs. Fabrication, inventing data: the honest way is to write we got 212 and not 300. Falsification, changing or hiding data: five do not fit, here is why. Plagiarism, others\' words as my own: as Lee 2021 writes.', b, 290)

    # 9
    b = ti('The way of the data')
    for i, (h, s, c) in enumerate([('Collect', 'Number,|no name', BT), ('Check', 'Before the|person leaves', RT), ('Store', 'Locked,|with a copy', YT), ('Enter', 'With the|codebook', VT), ('Clean', 'Keep a log', BT), ('Analyse', 'By the plan,|on a copy', GT)]):
        x = 12+i*131; b += cd(x, 56, 118, 116, h, s, c, z=15) + (ar(x+118, 114, x+131, 114, w=3) if i < 5 else '')
    b += B(143, 184, 249, 8, HOT, 4) + T(267, 208, 'on the same day', 16, 700, '#c2410c') + bx(500, 186, 284, 42, 'Never work in the original file', R, 16, 700, RT)
    save('rm09-flow', 9, 'Six steps from paper to answer', 'Six steps: collect with a number and no name, check before the person leaves, store locked with a copy, enter with the codebook, clean and keep a log, analyse by the plan on a copy. Check and store happen on the same day. Never work in the original file.', b, 244)

    b = ti('Four things to look for')
    cols = [('id', 60), ('age', 90), ('children', 110), ('child\'s age', 130), ('school', 100)]
    rows = [['44', '29', '2', '3', '8'], ['45', '311', '1', '1', '6'], ['45', '35', '4', '2', '5'], ['46', '24', '0', '2', ''], ['47', '52', '6', '4', '3']]
    bad = {(1, 1): R, (2, 0): Y, (1, 0): Y, (3, 2): V, (3, 3): V, (3, 4): '#e9edf2'}
    y = 54; x = 20
    for h, w in cols: b += B(x, y, w-4, 34, NAVY, 4) + T(x+w/2-2, y+17, h, 15.5, 700, '#fff'); x += w
    for r, row in enumerate(rows):
        x = 20
        for c, ((h, w), v) in enumerate(zip(cols, row)): b += B(x, 92+r*38, w-4, 34, bad.get((r, c), '#f7fbff'), 4) + T(x+w/2-2, 109+r*38, v, 16.5, 700 if (r, c) in bad else 500); x += w
    for i, (f, h, s) in enumerate([(R, 'Impossible', 'age 311'), (Y, 'Double', 'id 45 twice'), (V, 'Contradiction', 'no child, but aged 2'), ('#e9edf2', 'Empty', 'write why')]): b += B(530, 56+i*50, 28, 34, f, 5) + T(570, 64+i*50, h, 16, 700, INK, 'start') + T(570, 84+i*50, s, 14.5, 500, INK, 'start')
    b += T(655, 268, 'A mother of 52 is rare.|She stays in', 15.5, 700, GT) + T(400, 312, 'Look at the paper. Do not guess. Write it down', 17.5, 700)
    save('rm09-clean', 9, 'Finding errors in a file', 'A small table with five lines. Marked are an impossible age of 311, the number 45 twice, a contradiction of no children but a child aged 2, and an empty cell. A mother of 52 is rare but stays in. Look at the paper, do not guess, write it down.', b, 330)

    b = ti('Draw the empty table before you collect')
    b += T(20, 58, 'Table 3. Correct preparation, with and without demonstration', 16.5, 700, a='start')
    for r in range(4):
        for c, (x, w) in enumerate([(20, 250), (274, 120), (398, 120), (522, 120), (646, 134)]):
            hd = r == 0; b += B(x, 76+r*46, w, 42, NAVY if hd else ('#f1f6fc' if c == 0 else '#fff'), 4, None if hd else '#c9d6e6', 2) if hd or c == 0 else B(x, 76+r*46, w, 42, '#fff', 4, '#c9d6e6', 2)
            t = [['', 'Correct', 'Not', 'Total', '% correct'], ['Has seen it'], ['Has not'], ['All']][r]
            if c < len(t): b += T(x+w/2, 97+r*46, t[c], 16, 700, '#fff' if hd else INK)
    b += bx(20, 276, 370, 46, 'One main outcome, named before', G, 17, 700, GT) + bx(410, 276, 370, 46, '20 tests by luck: about 1 "significant"', R, 16.5, 700, RT)
    save('rm09-plan', 9, 'A dummy table', 'An empty table with the title correct preparation with and without demonstration. Columns: correct, not, total, percent correct. Lines: has seen it, has not, all. Name one main outcome before. With 20 tests by luck, about one is significant.', b, 338)

    b = ti('Correct preparation of ORS (invented data)')
    for v in (0, 20, 40, 60, 80): b += L(230+v*5, 56, 230+v*5, 214, c='#dbe4ee', w=1.5) + T(230+v*5, 230, f'{v}%', 14.5, 600, '#41536b')
    for i, (l, v, n, c) in enumerate([('Has seen a|demonstration', 64.8, '105 of 162', GT), ('Has not', 40.4, '46 of 114', '#d97706')]): b += T(216, 94+i*76, l, 16.5, 700, INK, 'end') + B(230, 68+i*76, v*5, 52, c, 6) + T(230+v*5-12, 94+i*76, f'{v}%', 18, 700, '#fff', 'end') + T(240+v*5, 94+i*76, n, 15.5, 600, INK, 'start')
    b += bx(230, 250, 400, 48, 'Difference 24.4 points (95% CI 12.8 to 36.1)', Y, 16.5, 700)
    save('rm09-result', 9, 'The main result as a chart', 'A bar chart with invented data. Of caregivers who have seen a demonstration, 64.8 percent, 105 of 162, prepared ORS correctly. Of those who have not, 40.4 percent, 46 of 114. The difference is 24.4 points with a 95 percent confidence interval from 12.8 to 36.1.', b, 314)

    b = ti('From words to a theme')
    for x, s in [(130, 'Quotation'), (400, 'Code'), (660, 'Theme')]: b += T(x, 58, s, 18, 700)
    for i, (q, c) in enumerate([('"No bottle shows|one litre."', 'cannot measure'), ('"Water comes only|on Tuesday."', 'no clean water'), ('"She showed it so fast."', 'could not see'), ('"I nodded, because|the others nodded."', 'ashamed to ask')]):
        y = 78+i*64; b += bx(20, y, 230, 54, q, '#f1f6fc', 15, 500) + ar(252, y+27, 306, y+27, w=3) + bx(310, y+6, 180, 42, c, Y, 15.5, 700) + ar(492, y+27, 536, 132 if i < 2 else 260, w=3)
    b += bx(540, 90, 244, 84, 'I do not have the things|that I need', G, 17, 700, GT) + bx(540, 218, 244, 84, 'I was shown,|but I did not learn', V, 17, 700, VT)
    b += T(400, 358, '"Water" is a topic. A theme says something', 17.5, 700)
    save('rm09-themes', 9, 'From quotation to code to theme', 'Four quotations lead to four codes and two themes. No bottle shows one litre, code cannot measure, and water comes only on Tuesday, code no clean water, lead to the theme I do not have the things that I need. She showed it so fast, code could not see, and I nodded because the others nodded, code ashamed to ask, lead to the theme I was shown, but I did not learn.', b, 376)

    # 10
    b = ti('The parts of a proposal')
    for i, (h, w, n, c) in enumerate([('Problem', 500, '500', BT), ('Objectives', 125, '125', GT), ('Literature', 1250, '1,250', VT), ('Methods', 1150, '1,150', RT), ('Ethics', 350, '350', YT)]):
        y = 50+i*42; b += T(134, y+17, h, 16.5, 700, INK, 'end') + B(146, y, w*.36, 34, c, 5) + T(156+w*.36, y+17, n+' words', 15, 600, INK, 'start')
    b += bx(146, 266, 200, 40, 'Timetable, budget', U, 15.5, 700) + bx(356, 266, 160, 40, 'References', U, 15.5, 700) + bx(526, 266, 254, 40, 'Attachments: tool, forms', U, 15.5, 700) + T(400, 334, 'The summary comes first in the text, and you write it last', 17, 700)
    save('rm10-parts', 10, 'The parts of a proposal and their length', 'Bars show the length in words: problem about 500, objectives 125, literature 1,250, methods 1,150, ethics 350. Then come timetable and budget, references, and attachments with the tool and forms. The summary comes first in the text and is written last.', b, 352)

    b = ti('Begin at the end: a timetable')
    M = ['Oct', 'Nov', 'Dec', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']; cx = lambda m: 210+m*63
    for i, m in enumerate(M): b += T(cx(i)+31, 58, m, 15.5, 700) + L(cx(i), 70, cx(i), 330, c='#dbe4ee', w=1.5)
    for i, (h, a, z, c) in enumerate([('Proposal', 0, 2, BT), ('Approval', 2, 4.6, RT), ('Training, pilot test', 4.6, 5.2, VT), ('Collection', 5.2, 6.2, GT), ('Entry, analysis', 6.0, 7.0, YT), ('Report', 6.8, 8.0, BT), ('Defence', 8.2, 8.5, HOT)]):
        y = 76+i*36; b += T(198, y+14, h, 15.5, 600, INK, 'end') + B(cx(a), y, (z-a)*63, 28, c, 6)
    b += L(cx(4.6), 66, cx(4.6), 330, c=RT, w=4, dash='8 7') + T(cx(4.6), 346, 'no data before this line', 15.5, 700, RT)
    save('rm10-gantt', 10, 'A Gantt chart for a student project', 'A chart with bars from October to June: proposal in October and November, approval from December to the middle of February, training and pilot test, collection in March, entry and analysis in April, report in May, defence in June. A red line stands after the approval: no data before this line.', b, 364)

    b = ti('Find the empty cell')
    H = ['Objective', 'Variable', 'Item', 'Analysis', 'Table']; Rr = [['1. Share correct', 'correct', 'Checklist', '% with CI', 'Table 2'], ['2. Weak steps', 's1 to s6', 'Checklist', '% each step', 'Figure 1'], ['3. Reasons', '?', '?', '?', '?']]
    for c, h in enumerate(H): b += B(16+c*154, 54, 150, 40, NAVY, 5) + T(91+c*154, 74, h, 16.5, 700, '#fff')
    for r, row in enumerate(Rr):
        for c, v in enumerate(row): b += B(16+c*154, 98+r*48, 150, 44, R if v == '?' else '#f1f6fc', 5) + T(91+c*154, 120+r*48, v, 24 if v == '?' else 15.5, 700 if v == '?' or c == 0 else 500, RT if v == '?' else INK)
    b += bx(16, 256, 376, 50, 'Objective without a tool? Add one or delete it', Y, 16, 700) + bx(406, 256, 376, 50, 'Item without an objective? Delete it', Y, 16, 700)
    save('rm10-check', 10, 'The thread as a table', 'A table with five columns: objective, variable, item, analysis, table. The first two objectives have all cells filled. The third objective, reasons, has only question marks. An objective without a tool needs one or is deleted. An item without an objective is deleted.', b, 322)

    b = ti('Answer the panel in three steps')
    b += B(20, 220, 236, 22, '#b08d57', 5) + ''.join(pn(60+k*78, 150, [BT, VT, GT][k], 1.2) for k in range(3)) + T(138, 262, 'Lecturer, nurse, student', 15.5, 700)
    b += B(40, 60, 196, 56, '#fff', 12, GR, 2) + T(138, 88, '"Why this number?"', 16.5, 700)
    for i, (h, s) in enumerate([('Listen', 'to the end'), ('Answer', 'in one sentence'), ('Reason', 'one is enough')]): b += cd(290+i*166, 60, 150, 96, h, s, NAVY, U, 16) + (ar(290+i*166+150, 108, 290+i*166+166, 108, w=3) if i < 2 else '')
    b += bx(290, 178, 482, 80, '"I do not know. We will ask the statistician|and write it into the plan." This is a good answer', G, 16.5, 700, GT)
    save('rm10-panel', 10, 'Questions of the panel', 'A panel of a lecturer, a nurse and a student asks: why this number? Three steps: listen to the end, answer in one sentence, give one reason. I do not know, we will ask the statistician and write it into the plan, is a good answer.', b, 280)

    # 11
    b = ti('Research, audit, improvement')
    for i, (h, q, k, e, c, f) in enumerate([('Research', 'What is true?', 'Compares groups', 'Is a demonstration|better than a leaflet?', BT, U), ('Audit', 'Do we do what|we should?', 'Compares with a standard', 'Is the pain score|written every 4 hours?', YT, Y), ('Improvement', 'How do we get|better here?', 'Compares with last week', 'From 40% to 80%|in three months', GT, G)]):
        x = 20+i*262; b += cd(x, 54, 236, 216, h, '', c, f, hz=18) + T(x+118, 122, q, 17, 700) + T(x+118, 168, k, 15.5, 500) + L(x+30, 190, x+206, 190, c=GR, w=2) + T(x+118, 228, e, 15.5, 600)
    b += T(400, 298, 'More than usual care, or a plan to publish? Ask the ethics committee first', 16.5, 700)
    save('rm11-three', 11, 'Research, audit and improvement', 'Three cards. Research asks what is true and compares groups: is a demonstration better than a leaflet? Audit asks do we do what we should and compares with a standard: is the pain score written every 4 hours? Improvement asks how do we get better here and compares with last week: from 40 to 80 percent in three months. For more than usual care or a plan to publish, ask the ethics committee first.', b, 316)

    b = ti('A fishbone: why is ORS mixed wrongly?')
    b += L(60, 196, 600, 196, w=7, c=NAVY) + P('M600 150 L784 196 L600 242Z', RT) + T(664, 196, 'Wrong mixture', 16, 700, '#fff')
    for x, y, h, s, c in [(150, 70, 'People', 'one nurse for 25,|ashamed to ask', BT), (330, 70, 'Method', 'only shown,|4 minutes', VT), (510, 70, 'Material', 'no bottle|of one litre', YT), (240, 322, 'Place', 'hot corridor,|cannot see', GT), (420, 322, 'Rules', 'all teaching on|Monday morning', RT)]:
        up = y < 196; b += L(x, y+(56 if up else -56), x+50, 192 if up else 200, w=4, c=c) + bx(x-78, y-18 if up else y-14, 156, 30, h, c, 16, 700, '#fff') + T(x, y+38 if up else y-38, s, 14.5, 600)
        if up: pass
    b += T(664, 306, 'Look for the system,|not for a guilty person', 15.5, 700)
    save('rm11-fish', 11, 'A fishbone diagram', 'A fishbone with the problem wrong mixture at the head and five bones. People: one nurse for 25, ashamed to ask. Method: only shown, 4 minutes. Material: no bottle of one litre. Place: hot corridor, cannot see. Rules: all teaching on Monday morning. Look for the system, not for a guilty person.', b, 356)

    b = ti('Small steps up the hill')
    b += P('M20 330 L780 150 V330Z', '#eef4e6')
    for i, (x, y, s) in enumerate([(130, 210, '5 women'), (330, 164, '10 women'), (530, 116, 'another nurse')]):
        for k, (l, c) in enumerate([('P', BT), ('D', GT), ('S', YT), ('A', RT)]):
            sx, sy = [(-1, -1), (1, -1), (1, 1), (-1, 1)][k]; r = 56
            b += P(f'M{x} {y} L{x+sx*r if sx*sy > 0 else x} {y if sx*sy > 0 else y+sy*r} A{r} {r} 0 0 1 {x if sx*sy > 0 else x+sx*r} {y+sy*r if sx*sy > 0 else y}Z', c, '#fff', 3) + T(x+sx*24, y+sy*24, l, 20, 700, '#fff')
        b += T(x, y+74, s, 16, 700)
        if i < 2: b += ar(x+62, y-14, x+136, y-32)
    b += T(700, 96, '80%', 24, 700, GT) + T(700, 124, 'the aim', 15.5, 600)
    b += T(400, 316, 'Plan: write what you expect. Study: compare with it', 16.5, 700)
    save('rm11-pdsa', 11, 'Plan, do, study, act, and again', 'Three wheels go up a hill, each with plan, do, study, act. The first has 5 women, the second 10 women, the third another nurse. At the top stands the aim of 80 percent. In plan, write what you expect. In study, compare with it.', b, 346)

    b = ti('A run chart of ten Mondays (invented)')
    D = [40, 50, 40, 50, 40, 60, 70, 70, 80, 80]; X = lambda i: 100+i*66; Yy = lambda v: 310-v*2.5
    for v in (0, 20, 40, 60, 80, 100): b += L(80, Yy(v), 720, Yy(v), c='#e3eaf2', w=1.5) + T(70, Yy(v), f'{v}%', 14.5, 600, '#41536b', 'end')
    b += L(80, Yy(40), 720, Yy(40), c=GT, w=3.5, dash='10 6') + T(726, Yy(40), 'median', 14.5, 700, GT, 'start') + L(X(4)+33, 56, X(4)+33, 310, c=HOT, w=3, dash='6 6') + T(X(4)+42, 70, 'table and packets', 15.5, 700, '#c2410c', 'start')
    b += L(*[c for i, v in enumerate(D) for c in (X(i), Yy(v))], c=BT, w=4) + ''.join(O(X(i), Yy(v), 7, BT) + T(X(i), 328, str(i+1), 14.5, 600) for i, v in enumerate(D))
    b += T(400, 360, 'Five points above the median. A shift needs six: go on measuring', 17, 700)
    save('rm11-run', 11, 'A run chart with a median line', 'A line chart with the share of ten caregivers who were correct on ten Mondays: 40, 50, 40, 50, 40, then after the change with table and packets 60, 70, 70, 80, 80 percent. The median of the first five is 40 percent. Five points lie above it. A shift needs six, so go on measuring.', b, 378)
_rm()
