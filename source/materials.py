# Included by build.py: NUR101 teaching set and program-wide documents
import random, deck
LECT = R/'lecturer'; shutil.rmtree(LECT, ignore_errors=True); LECT.mkdir()
OWN = f'author: "Open Curriculum Library"\ndate: "{VER}"'
def word(text, name, out=WORD):
    text = plainlinks(text); t = re.match(r'# (.+)\n', text); body = contents(text[t.end():], '##')
    (R/'n.md').write_text(f'---\ntitle: "{t[1]}"\n{OWN if out is WORD else 'date: "First edition. For lecturers only"'}\n---\n\n' + figs(body, str(PNG)+'/', 'png', '{width=15cm}'))
    subprocess.run(['pandoc', '-f', 'markdown-fancy_lists' if out is WORD else 'markdown', R/'n.md', '--shift-heading-level-by=-1', '-o', out/f'{name}.docx'], check=True)
def blocks(p): return {int(m[1]): (m[2], m[3].strip('\n')) for m in re.finditer(r'^#(\d+)\|?(.*)\n((?:(?!#\d).*\n?)*)', p.read_text(), flags=re.M)}
def part(t, h):  # text under a heading, to the next heading of the same or higher level
    m = re.search(r'^(#+) ' + h + r'.*$', t, flags=re.M); lv = len(m[1]); e = re.search(r'^#{1,%d} ' % lv, t[m.end():], flags=re.M)
    return t[m.end(): m.end()+e.start()] if e else t[m.end():]
TEACH = {f.parent.name: json.loads(f.read_text()) for f in sorted((S/'materials').glob('*/course.json'), key=lambda f: (['NUR101', 'ANA101', 'BIO101', 'CHM101', 'NUR102', 'ANA102', 'PAT201', 'PHA201', 'PHA202', 'ICT100'].index(f.parent.name) if f.parent.name in ('NUR101', 'ANA101', 'BIO101', 'CHM101', 'NUR102', 'ANA102', 'PAT201', 'PHA201', 'PHA202', 'ICT100') else 9, f.parent.name))}
CHX, D = {}, []
for code in TEACH:
    CF = TEACH[code]; ND = S/'notes'/code; NCH = len([f for f in ND.glob('*.md') if f.stem.isdigit()]); MINS = lambda n: CF.get('mins_by', {}).get(str(n), CF['mins']); LMIN = lambda n: CF.get('labmin_by', {}).get(str(n), CF['labmin']); CH = {n: (ND/f'{n:02d}.md').read_text() for n in range(1, NCH+1)}; assert NCH == len(by[code]['W']), (code, 'chapters written', NCH, 'in the outline', len(by[code]['W']))
    DM = {}; haslab = (S/f'materials/{code}/lab.txt').exists(); PL = {}
    name = {n: re.match(r'# Chapter \d+\. (.+)', t)[1] for n, t in CH.items()}
    CHX.update({(code, n): t for n, t in CH.items()}); MD = REPO/'courses'/code

    # lesson plans
    L = [f'# {code} lesson plans', '', CF['lesson'], '']
    for n, (mat, rows) in blocks(S/f'materials/{code}/lessons.txt').items():
        rows, *dem = rows.split('\n++\n')                                    # after ++ comes the demonstration class, taught at the start of the practical session
        if dem: DM[n] = [x.split('|') for x in dem[0].split('\n')]
        cls = PL[n] = [[x.split('|') for x in g.split('\n')] for g in rows.split('\n--\n')]
        assert [sum(int(x[0]) for x in g) for g in cls] == MINS(n), (code, n, [sum(int(x[0]) for x in g) for g in cls])
        out = re.findall(r'^\d+\. (.+)$', part(CH[n], 'Outcomes'), flags=re.M)
        L += [f'## Chapter {n}. {name[n]}', '', '**Outcomes:**', ''] + [f'- {o}' for o in out] + ['', f'**Bring:** slides for chapter {n}, printed chapter, board and markers. {mat}.', '', '**Students prepare:** read the opening case and the first two sections.', '']
        for ci, g in enumerate(cls, 1):
            L += ([f'### Class {ci} ({MINS(n)[ci-1]} minutes)', ''] if len(cls) > 1 else []) + ['| Minutes | Part | Lecturer | Students |', '|---|---|---|---|']; c = 0
            for m, a, le, st, *_ in g: L.append(f'| {c}–{c+int(m)} | {a} | {le} | {st} |'); c += int(m)
            L.append('')
        if n in DM: L += [f'### Demonstration class ({sum(int(r[0]) for r in DM[n])} minutes, at the start of the {CF["sess"].lower()})', '', '| Minutes | Part | Lecturer | Students |', '|---|---|---|---|'] + [f'| 0–{r[0]} | {r[1]} | {r[2]} | {r[3]} |' for r in DM[n]] + ['']
        L += ([f'**{CF["sess"]}:** laboratory manual, session {n}.', ''] if haslab else []) + ['**After class, write:** What worked? Who needs help? What will I change?', '']
    tail = lambda k: [(S/f'materials/{code}/{k}.md').read_text()] if (S/f'materials/{code}/{k}.md').exists() else []      # material for practice (manual) and its answers (lesson plans)
    lessons = '\n'.join(L+tail('lessontail'))

    # laboratory manual, only when the course has lab.txt
    M = [f'# {code} {CF.get("labname", "laboratory manual")}', ''] + CF.get('labhead', []) + ['A step marked **critical** must be correct. If it is missed, practise and repeat.', '', '## Four stages of learning a skill', '', '1. Watch without speaking.', '2. Watch and listen to the reasons.', '3. Tell the instructor each step.', '4. Perform and explain, while your partner uses the checklist.', '']
    used = set()
    for n, (h, b) in (blocks(S/f'materials/{code}/lab.txt') if haslab else {}).items():
        title, eq = h.split('|'); pre, q = b.split('\n'); t = CH[n]; M += [f'## Session {n}. {title}', '', f'**Equipment:** {eq}.', '', f'**Before the session:** {pre}', '']
        for m in re.finditer(r'^(#{2,3}) (.*Skill \d+\.\d.*)$', t, flags=re.M):
            e = re.search(r'^#{2,%d} ' % len(m[1]), t[m.end():], flags=re.M); body = t[m.end(): m.end()+e.start()] if e else t[m.end():]
            k = re.search(r'Skill \d+\.\d', m[2])[0]; used.add(k); nm = re.sub(r'^\d+\. |\s*\(Skill.*?\)|Skill \d+\.\d: ?', '', m[2]).strip()
            M += [f'### {k}: {nm}', re.sub(r'^###+ ', '#### ', body, flags=re.M).strip(), '']
        if LMIN(n): assert sum(int(x) for x in re.findall(r'\| (\d+) min \|', part(t, '(?:Skills laboratory|Laboratory)'))) == LMIN(n), (code, n, 'lab minutes')
        lab = re.sub(r'^###+ ', '#### ', part(t, '(?:Skills laboratory|Laboratory)'), flags=re.M).strip()
        lab = re.sub(r'^#### Skill \d+\.\d.*?(?=^#### |\Z)', '', lab, flags=re.M | re.S).strip()   # skills are printed above
        M += ['### Work plan', '', lab, '', f'### Report {n}', '', q, '', '| | |', '|---|---|', '| Date and partner | |', '| What I practised, and how many times | |', '| My answer | |', '| One thing I do safely | |', '| One thing I must practise | |', '| Mark (0, 1 or 2) and instructor | |', '']
        M = [re.sub(r'^\| \| \|$', '| Item | Entry |', x) for x in M]
    assert not haslab or len(used) == len(set(re.findall(r'Skill \d+\.\d', ''.join(CH.values())))), used
    labm = '\n'.join(M+tail('labtail'))
    if (S/f'materials/{code}/practice').exists(): shutil.copytree(S/f'materials/{code}/practice', MD/'practice-files')
    assign = (S/f'materials/{code}/assignments.md').read_text()

    # slides: data for slides.js, and a readable page for the website
    W = [f'# {code} slides', '', f'The slides are for teaching in class. They follow the sections of the lecture notes and say where the notes explain more. Read their text here. The PowerPoint files, one for each chapter, are in the download package, in the folder courses/{code}/3-slides.', '']
    for n, (_, b) in blocks(S/f'slides/{code}.txt').items():
        sl = []; b = deck.guard(b)
        for s in re.split(r'^= ', b, flags=re.M)[1:]:
            ls = s.strip().split('\n'); m = re.match(r'(.+?)(?: @([\w-]+))?$', ls[0])
            items = [x[2:].split(' :: ') for x in ls[1:] if x.startswith('- ')]; note = next(x[3:] for x in ls if x.startswith('N: '))
            assert not m[2] or m[2] in FIG; sl.append(dict(title=m[1], fig=m[2], alt=FIG[m[2]][2] if m[2] else '', items=items, note=note))
        t = deck.guard(CH[n]); qa = part(t, 'Self-test'); qs = re.findall(r'^\d+\. (.+)$', qa.split('### Answers')[0], flags=re.M); an = re.findall(r'^\d+\. (.+)$', qa.split('### Answers')[1], flags=re.M)
        cl = lambda s: re.sub(r'\*+', '', s)
        D.append(dict(code=code, course=by[code]['name'], sess=CF.get('sess', ''), n=n, nch=NCH, nxt=name.get(n+1, ''), title=name[n], outcomes=[cl(o).rstrip(';.') for o in re.findall(r'^\d+\. (.+)$', part(t, 'Outcomes'), flags=re.M)], slides=deck.build(t, [dict(s, items=[[cl(q) for q in i] for i in s['items']]) for s in sl], FIG, code, n), alts={k: FIG[k][2] for k in re.findall(r'\{\{fig:([\w-]+)', t)}, credits={k: credit(k) for k in re.findall(r'\{\{fig:([\w-]+)', t) if k in PHOTO}, names={k: FIG[k][1] for k in re.findall(r'\{\{fig:([\w-]+)', t)}, quiz=[[cl(q), cl(a)] for q, a in zip(qs, an)], lab=blocks(S/f'materials/{code}/lab.txt')[n][0].split('|')[0] if haslab and n in blocks(S/f'materials/{code}/lab.txt') else ''))
        deck.clock(D[-1], PL[n], MINS(n), t, DM.get(n))
        W += [deck.free(x, True) for x in deck.page(D[-1])] + ['']; D[-1] = json.loads(deck.free(json.dumps(D[-1], ensure_ascii=False)))

    for id, ti, tx, fn in [('slides', 'Slides', '\n'.join(W), '3-slides/slides-as-text'), ('lessons', 'Lesson plans', lessons, '4-lesson-plans'), ('assignments', 'Assignments', assign, '5-assignments')] + ([('lab', CF['labname'].capitalize(), labm, '6-'+CF['labname'].replace(' ', '-'))] if haslab else []):
        site(f'{code.lower()}-{id}', f'{ti}', tx, kind='week', part=id, code=code)
        if fn: (MD/f'{fn}.md').parent.mkdir(exist_ok=True); (MD/f'{fn}.md').write_text(figs(tx, '../../'+'../'*fn.count('/')+'img/'))
        if id != 'slides': word(tx, f'{code} {re.match(f"# {code} (.+)", tx)[1].capitalize() if code in tx[:12] else ti}')

    # question bank (lecturers only; never copied to the site or the public package)
    if (S/f'bank/{code}.txt').exists():
        rnd = random.Random(int(code[3:]) if code == 'NUR101' else sum(map(ord, code))); Q, K, cnt, pos = [f'# {code} question bank for lecturers', '', '**Confidential. Do not share with students or place it on a public site.** Use it with the practice questions in the two examination packs. Change details and add local questions each year.', '', 'Each chapter has 12 multiple-choice, 2 true or false and 2 short-answer questions. Answers follow each chapter, so that you can remove those pages before printing.', ''], [], 0, []
        for n, (_, b) in blocks(S/f'bank/{code}.txt').items():
            Q += [f'## Chapter {n}. {name[n]}', '']; key = []; rows = b.split('\n'); assert len(rows) >= 12, (n, len(rows)); lastp = None
            order = [i % 4 for i in range(sum(x[:3] not in ('TF|', 'SA|') for x in rows))]; rnd.shuffle(order)
            for i, x in enumerate(rows, 1):
                f = x.split('|'); cnt += 1
                if f[0] == 'TF': Q += [f'**{n}.{i}** True or false: {f[1]}', '']; key.append(f'- **{n}.{i}** {f[2]}. {f[3]}')
                elif f[0] == 'SA': Q += [f'**{n}.{i}** {f[1]}', '']; key.append(f'- **{n}.{i}** {f[2]}')
                else:
                    assert len(f) == 5, x; wrong = f[2:]; rnd.shuffle(wrong); p = order[i-1]; o = wrong[:p]+[f[1]]+wrong[p:]; pos.append(p)
                    Q += [f'**{n}.{i}** {f[0]}', ''] + [f'{"abcd"[j]}) {v}' for j, v in enumerate(o)] + ['']; key.append(f'- **{n}.{i}** {"abcd"[p]}) {f[1]}')
            Q += [f'### Answers for chapter {n}', ''] + key + ['']
        word('\n'.join(Q), f'{code} Question bank with answers', LECT)
        print(code, 'bank questions', cnt, 'answer positions', [pos.count(i) for i in range(4)])
(R/'slides.json').write_text(json.dumps(dict(ver=VER, decks=D), ensure_ascii=False))
CH = {k: t for k, t in CHX.items() if k[0] in {c['code'] for c in C}}      # the documents below belong to the nursing program

# program-wide documents
prog = BOOKTXT['program']; sk = re.findall(r'^\| ([^|]+) \| ([^|]+) \| ([^|]+) \|$', part(prog, 'Minimum skills logbook'), flags=re.M)[1:]
assert sk[0][0].startswith('Hand hygiene') and len(sk) == 26
SK = '| Skill | Observe | Perform | Dates completed | Signature when complete |\n|---|---|---|---|---|\n' + '\n'.join(f'| {a} | {o} | {p} | | |' for a, o, p in sk)
HR = '| Course | Semester | Required hours | Completed | Signature |\n|---|---|---|---|---|\n' + '\n'.join(f'| {c["code"]} {c["name"]} | {c["sem"]} | {c["tlc"][2]*45} | | |' for c in C if c['tlc'][2]) + f'\n| **Total** | | **{T[2]*45:,}** | | |'
terms = {}
for t in CH.values():
    for a, b in re.findall(r'^\| ([^|]+) \| ([^|]+) \| \|$', part(t, 'Key terms'), flags=re.M): terms.setdefault(a.strip().lower(), (a.strip(), b.strip()))
for l in (S/'program/glossary.txt').read_text().strip().split('\n'): a, b = l.split('|'); terms[a.lower()] = (a, b)
G = ['# Glossary', '', f'{len(terms)} terms from the nursing program, in plain English. Write the word your patients use in the last column.', '']
for le in sorted({k[0].upper() for k in terms}): G += [f'## {le}', '', '| Term | Meaning | Your language |', '|---|---|---|'] + [f'| {a} | {b} | |' for k, (a, b) in sorted(terms.items()) if k[0].upper() == le] + ['']
# assessment map: every course and outcome pair must have evidence
ev = {}
for l in (S/'program-evidence.txt').read_text().splitlines(): a, n, e = l.split(' ', 2); assert (a, n) not in ev; ev[a, n] = e
assert set(ev) == {(c['code'], p[3:]) for c in C for p in c['plo']}, set(ev) ^ {(c['code'], p[3:]) for c in C for p in c['plo']}
PLO = re.findall(r'^\| PLO(\d+) \| \*\*(.+?)\.\*\* (.+?) \|$', prog, flags=re.M); assert len(PLO) == 10
LV = {'I': 'Introduced', 'D': 'Developed', 'M': 'Mastered'}
AM = ['# Assessment map', '', f'The curriculum map shows where each program outcome is **taught**. This map shows where it is **tested**. It lists the work that proves each outcome, for all {len(ev)} links between courses and outcomes.', '', '## 1. How to use this map', '', '1. **Lecturers:** check that your course really contains the evidence named here. If you change a task, change this map.', '2. **Program committee:** each year, look at the results of the tasks marked *Mastered*. They show whether graduates reach the outcome.', '3. **Students:** use it to see why a task matters.', '4. **External reviewers:** ask to see samples of marked work from three rows of each table.', '', 'A program outcome is reached when a student has passed every course that is marked *Mastered* for it.', '', '## 2. Summary', '', 'The numbers show how many courses introduce, develop and master each outcome.', '', '| Outcome | Introduced | Developed | Mastered | Final proof |', '|---|---|---|---|---|']
for n, a, _ in PLO:
    cs = [(c, c['plo'][f'PLO{n}']) for c in C if f'PLO{n}' in c['plo']]; last = [c for c, l in cs if l == 'M'][-1]
    AM.append(f'| PLO{n}. {a} | ' + ' | '.join(str(sum(l == k for _, l in cs)) for k in 'IDM') + f' | {last["code"]}: {ev[last["code"], n][0].lower()+ev[last["code"], n][1:]} |')
for i, (n, a, d) in enumerate(PLO, 3):
    AM += ['', f'## {i}. PLO{n}: {a}', '', d, '', '| Level | Semester | Course | Evidence |', '|---|---|---|---|'] + [f'| {LV[c["plo"][f"PLO{n}"]]} | {c["sem"]} | {c["code"]} {c["name"]} | {ev[c["code"], n]} |' for k in 'IDM' for c in C if c['plo'].get(f'PLO{n}') == k]
AM += ['', '## 13. Yearly review', '', 'Complete one row for each outcome at the end of the year.', '', '| Outcome | Task reviewed | Students who passed | What the work shows | Change for next year |', '|---|---|---|---|---|'] + [f'| PLO{n} | | | | |' for n, _, _ in PLO] + ['', 'If fewer than 80% of students pass a task marked *Mastered*, find out why before the next class. Look at teaching, practice time, language and the task itself. The 80% limit is a proposal.', '']
AMAP = '\n'.join(AM)

# clinical handbook: hours, shared skills, objectives and forms
cl = [c for c in C if c['tlc'][2]]; plan_ = [l.split('|') for l in (S/'program-skillplan.txt').read_text().splitlines()]
assert len(plan_) == len(sk) == 26
PT = ['| Skill | Minimum | Where it is completed |', '|---|---|---|']
for (nm_, al), (s_, _, need) in zip(plan_, sk):
    al = [(f'NUR{x.split(":")[0]}', int(x.split(':')[1])) for x in al.split()]; assert sum(v for _, v in al) == int(re.match(r'\d+', need)[0]) and s_.lower()[:9] == nm_.lower()[:9] and all(by[k]['tlc'][2] for k, _ in al), (nm_, s_, need)
    PT.append(f'| {nm_} | {sum(v for _, v in al)} | ' + ', '.join(f'{k} ({v})' for k, v in al) + ' |')
ob = {}
for b_ in (S/'program-clinical.txt').read_text().strip().split('\n@'):
    ls = b_.lstrip('@').split('\n'); k, pre_ = ls[0].split('|'); assert ls[-1].startswith('Work: ') and len(ls) == 8, k; ob[k] = (pre_, ls[1:-1], ls[-1][6:])
assert set(ob) == {c['code'] for c in cl}
PA = ['Safe practice and infection prevention', 'Assessment and noticing change', 'Planning and priorities', 'Skills for this stage', 'Medicine safety', 'Communication with patients and families', 'Teamwork and handover', 'Records', 'Respect, honesty and confidentiality', 'Response to feedback']
CO = []
for c in cl:
    pre_, os_, wk_ = ob[c['code']]; mx = 4*(len(PA)+len(os_)); sk_ = [(n_, dict(x.split(':') for x in a_.split()).get(c['code'][3:])) for n_, a_ in plan_]
    CO += [f'### {c["code"]}. {c["name"]}', '', f'**Semester:** {c["sem"]}. **Hours:** {c["tlc"][2]*45}. **Places and work:** {c["C"][0].lower()+c["C"][1:]}.', '', f'**Before you start:** {pre_}.', '', '**Objectives.** By the end of the placement you will be able to:', ''] + [f'{i}. {o[0].lower()+o[1:]}{";" if i < len(os_) else "."}' for i, o in enumerate(os_, 1)] + ['', f'**Required work:** {wk_}.', '']
    if any(v for _, v in sk_): CO += ['**Skills to complete here:** ' + '; '.join(f'{n_[0].lower()+n_[1:]} ({v})' for n_, v in sk_ if v) + '.', '']
    CO += [f'#### Evaluation form for {c["code"]}', '', '**Student:** ____________________ **Site:** ____________________ **Dates:** ____________', '', '| Line | Middle | End |', '|---|---|---|', '| **Part A. Every placement** | | |'] + [f'| {i}. {x} | | |' for i, x in enumerate(PA, 1)] + ['| **Part B. Objectives of this course** | | |'] + [f'| {i}. {x} | | |' for i, x in enumerate(os_, len(PA)+1)] + [f'| **Total score out of {mx}** | | |', '', f'Score each line 1, 2, 3 or 4. To pass, every line must be 3 or 4 at the end. ' + ('The two scores are used for the 50 marks of clinical evaluation: middle 15 and end 35.' if c['code'] == 'NUR407' else f'Course mark = total ÷ {mx} × 15.'), '', '**One strength:** ______________________________________________', '', '**One goal:** ______________________________________________', '', '**Hours completed:** ______ **Preceptor:** _____________ **Lecturer:** _____________ **Student:** ____________', '']
CT = '| Course | Semester | Hours |\n|---|---|---|\n' + '\n'.join(f'| {c["code"]} {c["name"]} | {c["sem"]} | {c["tlc"][2]*45} |' for c in cl) + f'\n| **Total** | | **{T[2]*45:,}** |'
CLIN = (S/'program/12-clinical-handbook.md').read_text()
for a, b in {'{{NCLIN}}': str(len(cl)), '{{CLINH}}': f'{T[2]*45:,}', '{{CLINTABLE}}': CT, '{{SKILLPLAN}}': '\n'.join(PT), '{{COURSES}}': '\n'.join(CO)}.items(): assert a in CLIN, a; CLIN = CLIN.replace(a, b)
RD = []
for s_ in range(1, 9): RD += [f'### Semester {s_}', '', '| Course | Reading |', '|---|---|'] + [f'| {c["code"]} | {". ".join(x.rstrip(".") for x in c["R"])}. |' for c in C if c['sem'] == s_] + ['']
LIB = (S/'program/14-library-resources.md').read_text().replace('{{NC}}', str(len(C))).replace('{{READING}}', '\n'.join(RD))

GD = lambda i: (S/f'guides/{i}.md').read_text().replace('{{NC}}', str(len(C))).replace('{{CLINH}}', f'{T[2]*45:,}')
FM = re.split(r'(?m)^(?=## Form \d)', (S/'program/03-forms.md').read_text()); assert len(FM) == 9
def forms(title, ns, other): return f'# {title}\n\nPrint or copy these forms. Add your university\'s name and logo. {other}\n\n' + ''.join(FM[n] for n in ns)
SRC = {'handbook': '01-student-handbook', 'lecturers': '02-lecturer-guide', 'preceptors': '05-preceptor-guide', 'scenarios': '06-scenarios', 'profile': '09-graduate-profile', 'policy': '11-assessment-policy', 'equipment': '13-equipment', 'lifesupport': '15-basic-life-support', 'localcourses': '16-adapting-local-courses', 'logbook': '04-clinical-logbook'}
BOOKTXT |= {k: (S/'program'/f'{v}.md').read_text() for k, v in SRC.items()}
BOOKTXT |= {'glossary': '\n'.join(G), 'map': AMAP, 'clinical': CLIN, 'library': LIB, 'doses': dose.md(), 'forms': forms('Teaching forms', (1, 2, 3, 6, 8), 'Forms 4, 5 and 7 are in the [clinical handbook](#clinforms).'), 'clinforms': forms('Clinical forms', (4, 5, 7), 'The other forms are in the [lecturer handbook](#forms).')}
for i in ('logbook', 'doses'):                       # books with one part: the guide goes before the first section
    k = BOOKTXT[i].index('\n## '); BOOKTXT[i] = BOOKTXT[i][:k] + '\n' + GD(i) + BOOKTXT[i][k+1:]
for id, fo, ti, use, ps in BOOKS:
    q = REPO/'programs/nursing'/fo; q.mkdir(parents=True)
    pages = [(id, SITEID[id].split('/')[-1], 'Start here', GD(id))] if ps else []
    pages += [(p, f, nm, BOOKTXT[p]) for p, f, nm in ps] or [(id, SITEID[id].split('/')[-1], ti, BOOKTXT[id])]
    big = []
    for n, (p, f, nm, t) in enumerate(pages):
        t = t.replace('{{SKILLS}}', SK).replace('{{HOURS}}', HR); assert '{{' not in re.sub(r'\{\{fig:', '', t), p
        (q/f'{f}.md').write_text(figs(filelinks(t, '../../../'), '../../../img/', 'svg')); site(p, re.match(r'# (.+)', t)[1], t.replace('- [ ] ', '- '), kind='prog', book=id, tab=f'{n}. {nm}' if n else nm)
        t = t.replace('- [ ] ', '- ☐ '); big.append(re.sub(r'^# .+', '# Start here' if not n else f'# Part {n}. {nm}', t, count=1))
    if not ps: word(big[0].replace('# Start here', f'# {ti}', 1), ti); continue
    txt = plainlinks('\n\n'.join(big)); k, out, L = 0, [], []      # contents: parts and their sections
    for l in txt.split('\n'):
        m = re.match(r'(##?) (.+)$', l)
        if m and not (m[1] == '##' and len(m[2]) < 3): k += 1; out.append(f'- [{re.sub("[*]", "", m[2])}](#c{k})'); l += f' {{#c{k}}}'
        L.append(l)
    (R/'n.md').write_text(f'---\ntitle: "{ti}"\nsubtitle: "{use}"\n{OWN}\n---\n\n**Contents**\n\n' + '\n'.join(out) + '\n\n' + figs('\n'.join(L), str(PNG)+'/', 'png', '{width=15cm}'))
    subprocess.run(['pandoc', '-f', 'markdown-fancy_lists', R/'n.md', '-o', WORD/f'{ti}.docx'], check=True)
for code in TEACH: word(course_md(by[code]).replace('# ', '# Course outline: ', 1).replace(f'---\n\n{VER}', ''), f'{code} Course outline')
print('glossary terms', len(terms), 'skills', len(sk))
shutil.rmtree(R/'slides', ignore_errors=True); (R/'slides').mkdir()
subprocess.run(['node', R/'slides.js'], check=True)
