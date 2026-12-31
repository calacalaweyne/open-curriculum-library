"""Builds the library: course Markdown, website JSON, Word files. Run: python3 build.py"""
try: import split      # author's working files, not in the public package
except ImportError: pass
import re, json, shutil, subprocess, pathlib, markdown
R = pathlib.Path(__file__).parent
S, REPO, SITE, WORD = R/'src', R/'repo', R/'site', R/'word'
for d in (REPO, SITE/'content', WORD):
    shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
CAT = {'G': 'General education', 'B': 'Basic medical sciences', 'N': 'Nursing'}
VER = 'First edition, December 2026. CC BY 4.0.'

import figures, dose
FIG = figures.FIG
shutil.rmtree(SITE/'img', ignore_errors=True); (SITE/'img').mkdir(); PNG = R/'png'; PNG.mkdir(exist_ok=True)
for f in (S/'figures').glob('*.svg'):
    shutil.copy(f, SITE/'img'/f.name)
    subprocess.run(['rsvg-convert', '-w', '1600', f, '-o', PNG/f'{f.stem}.png'], check=True)
from photos import PHOTO, credit, credits_page      # textbook pictures and photographs: src/photos.txt and src/photos/*.jpg
from PIL import Image
for k, p in PHOTO.items():
    FIG[k] = (p['ch'], p['title'], p['see'])
    for d in (SITE/'img', PNG): shutil.copy(S/'photos'/f'{k}.jpg', d/f'{k}.jpg')
def figs(t, base, ext='svg', tail=''):
    def one(m):
        k = m[1]; x, tl = ('jpg', tail and '{width=%.1fcm}' % min(15, 10.5*PHOTO[k]['w']/PHOTO[k]['h'])) if k in PHOTO else (ext, tail)
        return f'![{FIG[k][1]}. {FIG[k][2]}{". " + credit(k) if k in PHOTO else ""}]({base}{k}.{x}){tl}'
    return re.sub(r'\{\{fig:([\w-]+)\}\}', one, t)

# ---------- read courses ----------
C, EX = [], []      # C: nursing program. EX: courses of every other program, and library courses (src/courses/library.txt) that belong to no program
for f in sorted((S/'courses').glob('*.txt'), key=lambda f: (f.stem not in ('y1', 'y2', 'y34'), f.stem)):
    for block in f.read_text().split('\n@'):
        lines = block.lstrip('@').strip().split('\n')
        code, name, sem, tlc, cat, pre, plo = lines[0].split('|')
        lib = f.stem == 'library'                    # here the third field is the suggested semester, and there are no program outcomes
        c = dict(code=code, name=name, sem=int(sem), tlc=[int(x) for x in tlc.split('-')], cat=cat, pre=pre,
                 plo=dict(p.split(':') for p in plo.split(',') if p), lib=lib, O=[], W=[], R=[], I=[], D='', P='', C='', A='')
        for l in lines[1:]:
            k, v = l[0], l[3:].strip()
            if k in 'OWRI': c[k].append(v)
            elif k == 'L': c[k] = [int(x) for x in v.split(',')]          # chapters that need two weeks
            else: c[k] = v
        c['cr'] = sum(c['tlc']); (C if f.stem in ('y1', 'y2', 'y34') else EX).append(c)
C.sort(key=lambda c: c['sem'])
by = {c['code']: c for c in C}
assert len(by) == 49
import programs                                   # faculties, programs and study plans
PROG = programs.load(S, C, [c for c in EX if c['lib']]); CATG = PROG['courses']; by |= {c['code']: c for c in EX}; assert len(by) == 49+len(EX), 'a course code is used twice'

# ---------- checks ----------
for c in EX:                                      # a course of another program must match its place in the study plan
    p = CATG.get(c['code']); assert p, (c['code'], 'is not in src/programs'); assert (p['title'], p['tlc']) == (c['name'], '-'.join(map(str, c['tlc']))), (c['code'], 'title or hours differ from src/programs')
    if c['lib']: c['prog'], c['pre'] = '', c['pre'] or 'None'
    else: c['prog'], c['sem'] = programs.home(PROG, c['code']); c['pre'] = ', '.join(p['pre']) or 'None'
    assert (1 <= len(c['W']) <= 15 or c['I']) and len(c['O']) >= 4, c['code']
    if c['I']:                                    # an internship: weeks|area|content|hours
        rows = [x.split('|') for x in c['I']]; wk = [int(y) for r in rows for y in range(int(r[0].split('–')[0]), int(r[0].split('–')[-1])+1)]; hrs = sum(int(r[3]) for r in rows)
        assert wk == list(range(1, wk[-1]+1)) and hrs == c['tlc'][2]*45 and len({int(r[3])/(int(r[0].split('–')[-1])-int(r[0].split('–')[0])+1) for r in rows}) == 1, (c['code'], wk, hrs)
        assert sum(int(x) for x in re.findall(r'[a-z] (?:\w )?(\d+)(?=[, ]|$)', c['C'].split(':')[1])) == hrs, c['code']
    assert bool(c['tlc'][1]) == bool(c['P']) and bool(c['tlc'][2]) == bool(c['C']), (c['code'], 'laboratory or field line')
for c in C:
    c['prog'] = 'nursing'
    assert 9 <= len(c['W']) <= 15, (c['code'], len(c['W']))
    assert len(c['O']) >= 5, c['code']
    assert bool(c['tlc'][1]) == bool(c['P']), c['code']
    assert bool(c['tlc'][2]) == bool(c['C']), c['code']
    if c['tlc'][2]: assert str(c['tlc'][2]*45) in c['C'], (c['code'], 'clinical hours')
    for p, w in re.findall(r'([A-Z]{3}\d{3})( \(same semester\))?', c['pre']): assert by[p]['sem'] == c['sem'] if w else by[p]['sem'] < c['sem'], (c['code'], p)
T = [sum(c['tlc'][i] for c in C) for i in range(3)]
total, gened = sum(T), sum(c['cr'] for c in C if c['cat'] == 'G')
for n in range(1, 11):
    lv = {c['plo'].get(f'PLO{n}') for c in C}
    assert {'I', 'M'} <= lv, (n, lv)
for d in S.rglob('*.md'):
    for code in re.findall(r'\b(?:NUR|ENG|PSY|EPI|MIC|NUT|PHA|STA|RES|ETH)\d{3}\b', d.read_text()):
        assert code in by, (d.name, code)

# ---------- generated tables ----------
def plan():
    out = []
    for s in range(1, 9):
        cs = [c for c in C if c['sem'] == s]
        out += [f'### Year {(s+1)//2}, semester {s}: {sum(c["cr"] for c in cs)} credits', '',
                '| Code | Course | Credits | Theory–Lab–Clinical | Before this course |', '|---|---|---|---|---|']
        out += [f'| {c["code"]} | {c["name"]} | {c["cr"]} | {"-".join(map(str, c["tlc"]))} | {c["pre"].replace(",", ", ")} |' for c in cs] + ['']
    return '\n'.join(out)
def cats():
    out = ['| Category | Courses | Credits | Share |', '|---|---|---|---|']
    for k, v in CAT.items():
        cs = [c for c in C if c['cat'] == k]; cr = sum(c['cr'] for c in cs)
        out.append(f'| {v} | {len(cs)} | {cr} | {cr/total:.0%} |')
    return '\n'.join(out + [f'| **Total** | **{len(C)}** | **{total}** | **100%** |'])
def cmap():
    out = ['| Course | ' + ' | '.join(map(str, range(1, 11))) + ' |', '|---' * 11 + '|']
    out += [f'| {c["code"]} | ' + ' | '.join(c['plo'].get(f'PLO{n}', '') for n in range(1, 11)) + ' |' for c in C]
    return 'Columns 1 to 10 are PLO1 to PLO10.\n\n' + '\n'.join(out)

def scheme(c):
    if c['code'] == 'NUR407' or c['I']: return [('Clinical evaluation at the midpoint and end', 50), ('Skills logbook', 15), ('Case presentation', 15), ('Final practical examination', 20)]
    if c['code'] == 'RES401': return [('Process and ethics record', 20), ('Written report', 60), ('Oral defence', 20)]
    if c['tlc'][2]: return [('Quizzes and participation', 5), ('Assignments and case studies', 10), ('Midterm examination', 20), ('Practical and clinical assessment' if c['prog'] == 'nursing' else 'Practical and field assessment', 25), ('Final examination', 40)]
    if c['tlc'][1]: return [('Quizzes and participation', 10), ('Assignments', 10), ('Midterm examination', 20), ('Laboratory and practical assessment', 20), ('Final examination', 40)]
    return [('Quizzes and participation', 15), ('Assignments and case studies', 25), ('Midterm examination', 20), ('Final examination', 40)]

PAIR = {'NUR102': (1, 10), 'NUT201': (11,), 'EPI304': (12,), 'NUR202': (6, 13), 'NUR203': (1, 12), 'ANA102': (8,), 'NUR301': (10,), 'NUR302': (12,), 'NUR305': (12,), 'NUR401': (11,), 'PAT201': (11,)}   # first chapter of a shared week, chosen by topic
def schedule(c):
    """Weeks for the chapters: midterm in week 8, presentations and quizzes in weeks 13 to 14, review in week 15."""
    W = [w.split('|') for w in c['W']]; n = len(W); nd = S/'notes'/c['code']
    size = [len((nd/f'{i:02d}.md').read_text().split()) if (nd/f'{i:02d}.md').exists() else len(re.split('[;,]', w[1])) for i, w in enumerate(W, 1)]
    before = 8 if n >= 14 else 7 if n > 10 else 6 if n > 8 else max(1, round(n*7/11)); last = 13 if n > 11 else 12
    def place(chs, weeks):
        g = [[x] for x in chs]
        while len(g) > len(weeks): i = min(range(len(g)-1), key=lambda i: (g[i][0] not in PAIR.get(c['code'], ()), len(g[i])+len(g[i+1]), size[g[i][0]-1]+size[g[i+1][0]-1])); g[i:i+2] = [g[i]+g[i+1]]
        need = [1]*len(g); out = []; k = 0                 # spare weeks go to the chapters in the L line, then to the longest ones
        for i, x in enumerate(g):
            if len(x) == 1 and x[0] in c.get('L', []) and sum(need) < len(weeks): need[i] += 1
        while sum(need) < len(weeks): i = max(range(len(g)), key=lambda i: size[g[i][0]-1]/need[i] if len(g[i]) == 1 else 0); need[i] += 1
        for x, d in zip(g, need): out.append((weeks[k:k+d], x)); k += d
        assert k == len(weeks); return out
    P = place(range(1, before+1), list(range(1, 8))); Q = place(range(before+1, n+1), list(range(9, last+1)))
    row = lambda ws, x: (f'{ws[0]}–{ws[-1]}' if len(ws) > 1 else str(ws[0]), ' and '.join(map(str, x)), '; '.join(W[i-1][0] if len(x) == 1 else f'{i}. {W[i-1][0]}' for i in x), '. '.join(W[i-1][1] if len(x) == 1 else f'{i}. {W[i-1][1]}' for i in x))
    pw = (c.get('X') or 'Student presentations; quiz on the chapters after the midterm; work returned with feedback')
    pw = pw if 'quiz' in pw else pw.split(': ', 1)[0] + ': ' + (lambda z: z[0].lower()+z[1:])(pw.split(': ', 1)[1]) + '; quiz on the chapters after the midterm'
    out = [row(*x) for x in P] + [('8', '–', 'Midterm', 'Review and midterm examination; feedback on progress')] + [row(*x) for x in Q] + [('14' if last == 13 else '13–14', '–', 'Presentations and quizzes', pw), ('15', '–', 'Review', 'Integrated review, course evaluation and preparation for the final examination')]
    assert [int(y) for r in out for y in ([*range(int(r[0].split('–')[0]), int(r[0].split('–')[-1])+1)])] == list(range(1, 16)), c['code']
    assert [int(y) for r in out if r[1] != '–' for y in r[1].split(' and ')] == list(range(1, n+1)), c['code']
    return out, any(len(x[1]) > 1 for x in P+Q)
SUG = {k: f'Year {(c["sem"]+1)//2}' if not c['I'] else 'After all courses of the program' if k == 'NUR480' else 'The last semester' for k, c in ((c['code'], c) for c in EX if c['lib'])}
def versions(code):
    """The table 'Which version do you need?' for every group that holds this course."""
    out = []
    for g in PROG['groups']:
        if code not in [x[0] for x in g['items']]: continue
        nm = lambda k: (f'[{k} {CATG[k]["title"]}](#{k.lower()})' if k in by else f'{k} {CATG[k]["title"]}') if k != code else f'**{k} {CATG[k]["title"]}** (this course)'
        out += ['## Which version do you need?', '', g['advice'], '', '| Course | Credits | Choose it when |', '|---|---|---|'] + [f'| {nm(k)} | {programs.cr(CATG[k]["tlc"])} | {w} |' for k, w in g['items']] + ['']
        if g['ways']: out += ['| Way to teach | Courses | Note |', '|---|---|---|'] + [f'| {a} | {", ".join(b)} | {n} |' for a, b, n in g['ways']] + ['']
    return out
SHARED = []                                       # chapters that two courses share: src/shared.txt
for l in (S/'shared.txt').read_text().splitlines():
    if not l or l[0] == '#': continue
    x = l.split('|'); assert len(x) == 5, ('src/shared.txt', l)
    n = []
    for k, t in ((x[0], x[1]), (x[2], x[3])): ts = [w.split('|')[0] for w in by[k]['W']] if k in by else []; assert t in ts, ('src/shared.txt', k, t); n.append(ts.index(t)+1)
    SHARED.append(dict(to=x[0], n=n[0], title=x[1], src=x[2], m=n[1], stitle=x[3], add=x[4], done=(S/'notes'/x[2]).exists()))
assert len({(s['to'], s['n']) for s in SHARED}) == len(SHARED), 'src/shared.txt names a chapter twice'
def chain(k, seen=()):
    assert k not in seen, ('src/shared.txt goes in a circle', *seen, k)
    for q in {s['src'] for s in SHARED if s['to'] == k}: chain(q, (*seen, k))
for k in {s['to'] for s in SHARED}: chain(k)
def shared(code):
    """The table 'Chapters shared with another course'."""
    r = sorted((s for s in SHARED if s['to'] == code), key=lambda s: s['n'])
    if not r: return []
    return ['## Chapters shared with another course', '', 'Do not write these chapters from the beginning. Copy the chapter from the other course, and then add or change only what the last column says. If the other chapter is not written yet, write it there first.', '', '| Chapter here | Take it from | Add or change |', '|---|---|---|'] + [f'| {s["n"]}. {s["title"]} | [{s["src"]} {CATG[s["src"]]["title"]}](#{s["src"].lower()}), chapter {s["m"]}: {s["stitle"]}{" (ready)" if s["done"] else ""} | {s["add"]} |' for s in r] + ['']
def course_md(c):
    t, l, k = c['tlc']; h = [t*15, l*30, k*45]
    parts = [f'{h[0]} theory' if t else '', f'{h[1]} laboratory or practical' if l else '', f'{h[2]} clinical or field' if k else '']
    m = [f'# {c["code"]}. {c["name"]}', '', '| Item | Detail |', '|---|---|',
         f'| Other titles | {"; ".join(PROG["names"][c["code"]])} |', *([f'| Used in | Any program that needs it |', f'| Suggested time | {SUG[c["code"]]} |'] if c['lib'] else [f'| Example program | {PROG["programs"][c["prog"]]["award"]} |', f'| Year and semester in that program | Year {(c["sem"]+1)//2}, semester {c["sem"]} |']),
         f'| Credits | {c["cr"]} ({t}-{l}-{k}) |', f'| Contact hours | {sum(h)}: {", ".join(p for p in parts if p)} |',
         f'| Category | {CAT.get(c["cat"], "Main subject")} |', f'| Courses needed first | {c["pre"].replace(",", ", ")} |',
         '| Lecturer and contact | To be completed by the university |', '',
         '## Course description', '', c['D'], '', '## Learning outcomes', '', 'By the end of the course the student will be able to:', '']
    m += [f'{i}. {o[0].lower()+o[1:]};' for i, o in enumerate(c['O'][:-1], 1)] + [f'{len(c["O"])}. {c["O"][-1][0].lower()+c["O"][-1][1:]}.', '']
    lv = {'I': 'introduced', 'D': 'developed', 'M': 'mastered'}
    m += (['**Contribution to program outcomes:** ' + ', '.join(f'{p} ({lv[v]})' for p, v in c['plo'].items()) + '.', ''] if c['plo'] else ['**Program outcomes:** each university links these outcomes with its own program.', '']) + versions(c['code'])
    m += ['## Chapters and weekly schedule', '', f'The course has {len(c["W"])} chapters. The schedule fits a 15-week semester, with a midterm in week 8, time for presentations and quizzes, and a review in week 15. Keep the order of topics, and change the weeks to suit your own calendar.', '', '| Week | Chapter | Topic | Content |', '|---|---|---|---|']
    w8, w15 = ('Midterm', 'Review and midterm examination; feedback on progress'), ('Review', 'Integrated review, course evaluation and preparation for the final examination')
    if c['code'] == 'RES401': w8, w15 = ('Progress review', 'Meeting with supervisor and second reader; data quality check'), ('Completion', 'Corrections, final submission and safe storage or destruction of data')
    rows = [w.split('|') for w in c['W']]; rows.insert(7, w8); rows.append(w15)
    nochap = c['code'] in ('NUR407', 'RES401')
    if c['I']:
        rows = [x.split('|') for x in c['I']]; nw_ = int(rows[-1][0].split('–')[-1]); hr = c['tlc'][2]*45
        m[-6:] = ['## Schedule', '', f'Each week has {hr//nw_} hours, so the {nw_} weeks give {hr} hours.', '', '| Weeks | Rotation | Content | Hours |', '|---|---|---|---|'] + [f'| {" | ".join(r)} |' for r in rows] + [f'| **{nw_} weeks** | **Total** | | **{hr}** |', '']
    elif c['code'] == 'NUR407':
        rows = [w.split('|') for w in c['W']]; hrs = {}
        for r in rows:
            ps = re.findall(r'([A-Z][a-z ]+) (\d+)', r[2]); assert sum(int(n) for _, n in ps) == 30, r
            for a, n in ps: hrs[a.lower()] = hrs.get(a.lower(), 0) + int(n)
        assert hrs == {a.strip(): int(n) for a, n in re.findall(r'(?:: |, | and )([a-z ]+?) (\d+)(?=[, ]|$)', c['C'])}, (hrs, c['C'])
        m[-6:] = ['## Schedule', '', 'Each week has 30 clinical hours, so the 15 weeks give 450 hours.', '', '| Week | Rotation | Content | Hours |', '|---|---|---|---|'] + [f'| {i} | {a} | {b} | {h} |' for i, (a, b, h) in enumerate(rows, 1)] + ['']
    elif nochap:                                 # the project course: one chapter for each week, a progress review in place of the midterm
        k = 0; m[-6:] = ['## Chapters and weekly schedule', '', f'The course has {len(c["W"])} short chapters, one for each week of the project. Each week has one hour of class, four hours of project work and a meeting with the supervisor. There is no midterm and no written final.', '', '| Week | Chapter | Focus | Content |', '|---|---|---|---|']
        for i, (a, b) in enumerate(rows, 1): ch = '–' if i in (8, 15) else (k := k+1); m.append(f'| {i} | {ch} | {a} | {b} |')
        m.append('')
    else:
        sc, pair = schedule(c); m += [f'| {" | ".join(r)} |' for r in sc] + ['']
        if pair: m += ['In a week with two chapters, teach the case, the main activity and the check of each chapter in class. Students read the rest in the lecture notes.' + (' Hold one laboratory session that week and move the other to the next week. The last session is in week 14, so no practice is lost.' if l else ''), '']
    if c['P']: m += ['## Laboratory and practical work', ''] + [f'- {x.strip()[0].upper()+x.strip()[1:]}' for x in c['P'].split(';')] + ['']
    if c['C'] and c['prog'] != 'nursing': m += ['## Field practice', '', c['C'][0].upper()+c['C'][1:].rstrip('.') + '. Before the placement starts, agree the tasks, the hours, the safety rules and the evaluation form with the work place.', '']
    elif c['C']: m += ['## Clinical or field practice', '', c['C'][0].upper()+c['C'][1:] + '. Students must first complete the checklist in the [clinical handbook](#clinical). The objectives and evaluation form for this placement are in Part 1, section 19, of the handbook.', '']
    m += shared(c['code'])
    m += ['## Assessment', '']
    s = scheme(c)
    if s:
        assert sum(x for _, x in s) == 100 and (c['code'] in ('NUR407', 'RES401') or c['I'] or dict(s)['Midterm examination'] == 20 and dict(s)['Final examination'] == 40)
        m += ['| Component | Weight |', '|---|---|'] + [f'| {a} | {b}% |' for a, b in s] + ['| **Total** | **100%** |', '']
    task = c['A'] + ('' if 'quiz' in c['A'].lower() or c['code'] in ('NUR407', 'RES401') or c['I'] else '; short quizzes through the semester')
    m += ['**Main tasks:** ' + task + '.', '']
    m += [f'The pass mark is {50 if c["cat"] == "G" else 60}%.' + (' The practical or clinical part must be passed separately.' if l or k else '') + (' See the [assessment policy](#policy).' if c['prog'] == 'nursing' else ' Follow the assessment policy of your university. The [nursing policy](#policy) is an example.'), '']
    m += ['## Learning resources', ''] + [f'- {x}' for x in c['R']] + ['', 'Use the current edition or guideline, and check that free resources allow the use you plan.', '',
          f'---\n\n{VER}']
    return '\n'.join(m)

def contents(t, mark):
    """Clickable contents list, visible at once on phones and in every word processor."""
    k, out = 0, []
    def f(m):
        nonlocal k; k += 1; out.append(f'- [{re.sub("[*]", "", m[1])}](#c{k})'); return f'{mark} {m[1]} {{#c{k}}}'
    t = re.sub('^' + mark + r' (.+)$', f, t, flags=re.M)
    i = re.search('^' + mark + ' ', t, flags=re.M)
    return t[:i.start()] + '\n\n**Contents**\n\n' + '\n'.join(out) + '\n\n' + t[i.start():] if k > 2 else t
# ---------- write ----------
# six program documents: id, folder, title, who it is for, parts (site id, file, short name)
BOOKS = [
 ('curriculum', '1-nursing-curriculum', 'Nursing curriculum', 'The degree, its rules and what it needs', [('program', '01-nursing-program', 'Nursing program'), ('profile', '02-graduate-profile', 'Graduate profile'), ('map', '03-assessment-map', 'Assessment map'), ('policy', '04-assessment-policy', 'Assessment policy'), ('equipment', '05-laboratory-equipment', 'Laboratory equipment'), ('library', '06-library-resources', 'Library resources'), ('needs', '07-needs-assessment', 'Needs assessment'), ('process', '08-development-and-approval', 'Development and approval'), ('faculty', '09-faculty-framework', 'Faculty framework')]),
 ('student', '2-student-handbook', 'Student handbook', 'Rules, support and glossary for every student', [('handbook', '01-rules-and-support', 'Rules and support'), ('glossary', '02-glossary', 'Glossary')]),
 ('lecturer', '3-lecturer-handbook', 'Lecturer handbook', 'How to prepare, teach, mark and improve a course', [('lecturers', '01-teaching-guide', 'Teaching guide'), ('scenarios', '02-emergency-scenarios', 'Emergency scenarios'), ('forms', '03-teaching-forms', 'Teaching forms'), ('localcourses', '04-local-courses', 'Local courses'), ('contribute', '05-use-and-contribute', 'Use and contribute'), ('credits', '06-picture-credits', 'Picture credits')]),
 ('placements', '4-clinical-handbook', 'Clinical handbook', 'Rules, objectives and forms for learning with patients', [('clinical', '01-rules-and-objectives', 'Rules and objectives'), ('lifesupport', '02-basic-life-support', 'Basic life support'), ('preceptors', '03-preceptor-guide', 'Preceptor guide'), ('clinforms', '04-clinical-forms', 'Clinical forms')]),
 ('logbook', '5-clinical-logbook', 'Clinical logbook', "Each student's signed record of skills and hours", []),
 ('doses', '6-dose-workbook', 'Dose workbook', '45 practice questions with worked answers', [])]
SITEID = {p: f'programs/nursing/{fo}/{f}' for _, fo, _, _, ps in BOOKS for p, f, _ in ps} | {i: f'programs/nursing/{fo}/' + ('00-start-here' if ps else fo[2:]) for i, fo, _, _, ps in BOOKS}
def filelinks(t, up): t = re.sub(r'\]\(#([a-z]{3}\d{3})\)', lambda m: f']({up}courses/{m[1].upper()}/1-course-outline.md)', t); return re.sub(r'\]\(#([a-z]+)\)', lambda m: f']({up}{SITEID[m[1]]}.md)', t)      # links between files in the package
def plainlinks(t): return re.sub(r'\[([^\]]+)\]\(#[a-z0-9-]+\)', r'\1', t)                                      # Word files stand alone
def paper(t, code, kind):
    """Generic paper from src/exams/<CODE>-<kind>.json, .txt and -written.md. Checks marks, levels and answer positions."""
    import random
    c = json.loads((S/f'exams/{code}-{kind}.json').read_text()); q = [l.split('|') for l in (S/f'exams/{code}-{kind}.txt').read_text().splitlines() if l and l[0] != '#']; w = (S/f'exams/{code}-{kind}-written.md').read_text(); n = c['mc']
    assert len(q) == n and all(len(x) == 8 for x in q), [x for x in q if len(x) != 8]
    lev = {l: sum(x[1] == l for x in q) for l in 'RAN'}
    for k, (tp, ls) in c['wr'].items():
        assert re.search(rf'\*\*{k}\.\*\*[^*]*(?:\*[^*]+\*[^*]*)*\({sum(ls.values())} marks\)', w), k
        for l, m in ls.items(): lev[l] += m
    for k, ls in c['cases'].items():
        for l, m in ls.items(): lev[l] += m
    assert sum(int(x) for x in re.findall(r'^\([a-h]\) .*\((\d+) marks?\)', w, flags=re.M)) == c['case'], 'case marks'
    assert lev == c['levels'], (code, kind, lev)
    for l, _, _, mc, sa, _ in c['top']: assert sum(x[0] == l for x in q) == mc and sum(sum(ls.values()) for tp, ls in c['wr'].values() if tp == l) == sa, (l, sum(x[0] == l for x in q))
    assert sum(x[3] for x in c['top']) == n and sum(x[4] for x in c['top']) == c['short'] and sum(x[5] for x in c['top']) == c['case']
    r = random.Random(c['seed']); pos = [i % 4 for i in range(n)]; r.shuffle(pos); P, K = [f'### Section A. Choose the best answer ({n} marks, one for each)', ''], ['### Section A', '', '| Question | Answer | Reason |', '|---|---|---|']
    for i, x in enumerate(q, 1):
        wr = x[4:7]; r.shuffle(wr); p = pos[i-1]; o = wr[:p]+[x[3]]+wr[p:]; assert len(set(o)) == 4
        P += [f'**{i}.** {x[2]}  '] + [f'({"abcd"[j]}) {v}' + ('  ' if j < 3 else '') for j, v in enumerate(o)] + ['']; K.append(f'| {i} | {"abcd"[p]} | {x[7]} |')
    longest = sum(len(x[3]) > max(map(len, x[4:7])) for x in q); print(code, kind, 'correct answer longest', longest, 'of', n)
    z = lambda v: v or '–'
    B = ['| Topic | Chapters | Multiple choice | Short answer | Case | Marks |', '|---|---|---|---|---|---|'] + [f'| {nm} | {ch} | {z(a)} | {z(b_)} | {z(k)} | {a+b_+k} |' for _, nm, ch, a, b_, k in c['top']] + [f'| **Total** | | **{n}** | **{c["short"]}** | **{c["case"]}** | **{n+c["short"]+c["case"]}** |', '', c['note']]
    return t.replace('{{BLUEPRINT}}', '\n'.join(B)).replace('{{PAPER}}', '\n'.join(P) + '\n' + w.replace('{{KEY}}', '\n'.join(K)))
def exam(t, code):
    """Fills {{BLUEPRINT}} and {{PAPER}} from src/exams and checks marks, levels and answer positions."""
    if '{{PAPER}}' not in t: return t
    import random
    q = [l.split('|') for l in (S/f'exams/{code}-final.txt').read_text().splitlines() if l and l[0] != '#']; w = (S/f'exams/{code}-final-written.md').read_text()
    assert len(q) == 40 and all(len(x) == 8 for x in q)
    TOP = [('A', 'Profession, health system, ethics', '1–3', 8, 8, 0), ('B', 'Communication and nursing process', '4–5', 6, 6, 8), ('C', 'Infection prevention', '6–7', 8, 8, 0), ('D', 'Vital signs', '8–9', 6, 4, 10), ('E', 'Safety, mobility and hygiene', '10–12', 8, 6, 2), ('F', 'Nutrition, fluids and elimination', '13', 4, 8, 0)]
    WR = {41: ('A', 'R', 6), 42: ('A', 'R', 2), 43: ('B', 'A', 6), 44: ('C', 'RA', 5), 45: ('C', 'R', 3), 46: ('D', 'R', 4), 47: ('E', 'R', 6), 48: ('F', 'AR', 4), 49: ('F', 'N', 4)}
    for k, (_, _, n) in WR.items(): assert re.search(rf'\*\*{k}\.\*\*.*\({n} marks\)', w), k
    assert sum(int(x) for x in re.findall(r'^\([a-e]\) .*\((\d+) marks\)', w, flags=re.M)) == 20
    for a, _, _, mc, sa, _ in TOP: assert sum(x[0] == a for x in q) == mc and sum(n for tp, _, n in WR.values() if tp == a) == sa, a
    lev = {l: sum(x[1] == l for x in q) for l in 'RAN'}; lev['R'] += 6+2+2+3+4+6+1+2; lev['A'] += 6+3+3+6+2+2; lev['N'] += 4+4+4
    assert lev == {'R': 50, 'A': 35, 'N': 15}, lev
    r = random.Random(407); pos = [i % 4 for i in range(40)]; r.shuffle(pos); P, K = ['### Section A. Choose the best answer (40 marks, one for each)', ''], ['### Section A', '', '| Question | Answer | Reason |', '|---|---|---|']
    for i, x in enumerate(q, 1):
        wr = x[4:7]; r.shuffle(wr); p = pos[i-1]; o = wr[:p]+[x[3]]+wr[p:]; assert len(set(o)) == 4
        P += [f'**{i}.** {x[2]}  '] + [f'({"abcd"[j]}) {v}' + ('  ' if j < 3 else '') for j, v in enumerate(o)] + ['']; K.append(f'| {i} | {"abcd"[p]} | {x[7]} |')
    B = ['| Topic | Chapters | Multiple choice | Short answer | Case | Marks |', '|---|---|---|---|---|---|'] + [f'| {n} | {ch} | {a} | {b} | {c or "–"} | {a+b+c} |' for _, n, ch, a, b, c in TOP] + ['| **Total** | | **40** | **40** | **20** | **100** |', '', 'The paper follows the balance for Year 1: remember and explain 50 marks, apply 35 marks, analyse and decide 15 marks.']
    return t.replace('{{BLUEPRINT}}', '\n'.join(B)).replace('{{PAPER}}', '\n'.join(P) + '\n' + w.replace('{{KEY}}', '\n'.join(K)))
md = lambda s: markdown.markdown(s, extensions=['tables', 'sane_lists'])
index, SEARCH = [], []
import html as H
plain = lambda h: re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()
def site(id, title, text, **x):
    text = figs(text, 'img/')
    html = md(text)
    html = re.sub(r'(<table>.*?</table>)', r'<div class="scroll">\1</div>', html, flags=re.S)
    html = re.sub(r'<h1>.*?</h1>', '', html, count=1, flags=re.S)
    html = html.replace('<th>', '<th scope="col">').replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
    (SITE/'content'/f'{id}.json').write_text(json.dumps({'title': title, 'html': html}, ensure_ascii=False))
    # one search record for each section: link, page, heading, text. Slides repeat the lecture notes, so they are found by chapter
    ch = []
    for i, s in enumerate(re.split(r'(?=<h2>)', html)):
        h = re.match(r'<h2>(.*?)</h2>', s, flags=re.S); hd = plain(h[1]) if h else ''; m = re.match(r'(?:Chapter|Session) (\d+)\. (.+)', hd) if x.get('part') in ('slides', 'lessons', 'lab') else None
        if m: ch.append([int(m[1]), m[2]])
        body = plain(s[h.end():] if h else s)
        if x.get('part') != 'slides' and id != 'glossary' and hd != 'Which version do you need?' and (hd or body): SEARCH.append([f'{id}-c{m[1]}' if m else f'{id}-s{i}' if i else id, id, hd, body])
    index.append(dict(id=id, title=title, **x, **({'ch': ch} if ch else {})))

DOCS = [('process', '01-development-process'), ('needs', '02-needs-assessment'), ('faculty', '03-faculty-framework'), ('program', '04-program'), ('contribute', '05-contribute'), ('credits', '06-picture-credits')]
rep = {'{{TOTAL}}': str(total), '{{GENED}}': str(gened), '{{TLC}}': f'{T[0]}, {T[1]} and {T[2]} credits', '{{CLINH}}': f'{T[2]*45:,}',
       '{{PLAN}}': plan(), '{{CATS}}': cats(), '{{MAP}}': cmap()}
(REPO/'courses').mkdir()
USED = {}
for f in sorted((S/'notes').glob('*/*.md')):
    for k in re.findall(r'\{\{fig:([\w-]+)', f.read_text()): USED.setdefault(k, []).append(f'{f.parent.name}, chapter {int(f.stem[:2])}')
by_code = lambda k: '; '.join(dict.fromkeys(USED.get(k, ['–'])))
allmd, BOOKTXT = [], {}
for id, f in DOCS:
    t = (S/'docs'/f'{f}.md').read_text().replace('{{PHOTOS}}', credits_page(by_code))
    for a, b in rep.items(): t = t.replace(a, b)
    assert '{{' not in t
    BOOKTXT[id] = t
for c in C + EX:
    t = course_md(c); d = REPO/'courses'/c['code']; d.mkdir(); (d/'1-course-outline.md').write_text(filelinks(t, '../../')); allmd.extend([plainlinks(t)] if c in C else [])
    nd = S/'notes'/c['code']; weeks = sorted(nd.glob('*.md'), key=lambda p: (int(p.stem[:2]), len(p.stem))) if nd.exists() else []
    site(c['code'].lower(), c['name'], t, kind='course', code=c['code'], sem=c['sem'], cr=c['cr'], cat=c['cat'], prog=c['prog'], weeks=len(weeks))
    index[-1]['n'] = 0 if c['code'] == 'NUR407' or c['I'] else len(c['W']); index[-1]['about'] = c['D']
    notes = []
    for w in weeks:
        kd = w.stem.split('-')[-1]; t = paper(w.read_text(), c['code'], kd) if (S/f'exams/{c["code"]}-{kd}.json').exists() else exam(w.read_text(), c['code']); n = w.stem.split('-')[1] if '-' in w.stem else str(int(w.stem)); (d/'2-lecture-notes').mkdir(exist_ok=True); (d/'2-lecture-notes'/(w.name if '-' in w.stem else f'chapter-{w.name}')).write_text(figs(t, '../../../img/')); notes.append(t)
        site(f'{c["code"].lower()}-{n}', re.match(r'# (.+)', t)[1], t, kind='week', part='notes', code=c['code'])
    if notes:
        (R/'n.md').write_text(f'---\ntitle: "{c["code"]}. {c["name"]}"\nsubtitle: "Lecture notes, skills checklists and examinations"\nauthor: "Open Curriculum Library"\ndate: "{VER}"\n---\n\n' + contents(figs('\n\n'.join(notes), str(PNG)+'/', 'png', '{width=15cm}'), '#'))
        subprocess.run(['pandoc', '-f', 'markdown-fancy_lists', R/'n.md', '-o', WORD/f'{c["code"]} Lecture notes.docx'], check=True)
(R/'n.md').write_text(f'---\ntitle: "Course outlines"\nsubtitle: "Bachelor of Science in Nursing: all 49 courses"\nauthor: "Open Curriculum Library"\ndate: "{VER}"\n---\n\n' + contents('\n\n'.join(allmd).replace(f'---\n\n{VER}', ''), '#'))
subprocess.run(['pandoc', '-f', 'markdown-fancy_lists', R/'n.md', '-o', WORD/'All course outlines.docx'], check=True)
LO = [c for c in EX if c['lib']]
(R/'n.md').write_text(f'---\ntitle: "Library course outlines"\nsubtitle: "{len(LO)} courses that any university can use"\nauthor: "Open Curriculum Library"\ndate: "{VER}"\n---\n\n' + contents('\n\n'.join(plainlinks(course_md(c)) for c in LO).replace(f'---\n\n{VER}', ''), '#'))
subprocess.run(['pandoc', '-f', 'markdown-fancy_lists', R/'n.md', '-o', WORD/'Library course outlines.docx'], check=True)
exec((R/'materials.py').read_text())
programs.write(PROG, S, SITE, REPO, WORD, SEARCH, index, md, VER, word, by, TEACH, plain)
GWORDS, seen = [], {k for k in terms}      # words explained at the start of each program document
for f in ('curriculum', 'student', 'lecturer', 'placements'):
    for a, b in re.findall(r'^\| ([^|]+) \| ([^|]+) \|', re.split(r'(?m)^## Words.*$', (S/f'guides/{f}.md').read_text())[-1].split('\n## ')[0] if '## Words' in (S/f'guides/{f}.md').read_text() else '', flags=re.M):
        if a not in ('Word', '---') and a.lower() not in seen: seen.add(a.lower()); GWORDS.append([f, 'term', a.strip(), b.strip().rstrip('.')])
print('explained words', len(GWORDS), [g[2] for g in GWORDS])
(SITE/'content'/'search.json').write_text('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in SEARCH + [['glossary', 'term', a, b] for a, b in terms.values()] + GWORDS) + '\n]')
(SITE/'content'/'index.json').write_text('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in index) + '\n]')
nw = lambda g: sum(len(p.read_text().split()) for p in REPO.glob(g))
print('courses', len(C), 'credits', total, 'gen ed', gened, 'TLC', T, 'clinical h', T[2]*45)
print('per semester', [sum(c['cr'] for c in C if c['sem'] == s) for s in range(1, 9)])
print('words: docs', nw('programs/*/*.md'), 'outlines', nw('courses/*/1-course-outline.md'), 'notes', nw('courses/*/2-lecture-notes/*.md'))

# ---------- Word formatting: see wordstyle.py ----------
import wordstyle, os
SO = ['python3', '/mnt/skills/public/docx/scripts/office/soffice.py'] if os.path.exists('/mnt/skills/public/docx/scripts/office/soffice.py') else [shutil.which('soffice')] if shutil.which('soffice') else None
wordstyle.dress_all([*WORD.glob('*.docx'), *LECT.glob('*.docx')], VER, SO)
shutil.copy(R/'index.html', SITE/'index.html')
# ---------- open source package ----------
src = REPO/'source'; shutil.copytree(S, src/'src', ignore=shutil.ignore_patterns('bank'))
for x in ('build.py', 'index.html', 'materials.py', 'programs.py', 'deck.py', 'split.py', 'dose.py', 'photos.py', 'ict_files.py', 'wordstyle.py', 'slides.js', 'HOW-TO-BUILD.md', *[f.name for f in R.glob('figures*.py')]): shutil.copy(R/x, src/x)
shutil.copytree(SITE, REPO, dirs_exist_ok=True); w = REPO/'index.html'; w.write_text(w.read_text().replace('<html lang="en">', '<html lang="en" data-files="./">'))      # the package is the website, with the Word and PowerPoint files beside it
(REPO/'.nojekyll').write_text('')
 
NO = {'Course outline': 1, 'Lecture notes': 2, 'Lesson plans': 4, 'Assignments': 5}      # Word and PowerPoint files sit beside the text they belong to
for f in WORD.glob('*.docx'):
    m = re.match(r'([A-Z]{3}\d{3}) (.+)', f.stem); bk = next((b for b in BOOKS if b[2] == f.stem), None); pr = next((i for i, p in PROG['programs'].items() if f.stem == p['name']+' program'), None)
    shutil.copy(f, REPO/'courses'/m[1]/f'{NO.get(m[2], 6)} {m[2]}.docx' if m else REPO/'programs/nursing'/bk[1]/f.name if bk else REPO/'programs'/pr/f.name if pr else REPO/'courses'/f.name)
for f in (R/'slides').glob('*.pptx'): q = REPO/'courses'/f.stem[:6]/'3-slides'; q.mkdir(exist_ok=True); shutil.copy(f, q/f.name)
(REPO/'README.md').write_text(programs.readme(PROG, by, TEACH, BOOKS)); (REPO/'STATUS.md').write_text(programs.status(PROG)); (REPO/'TITLES.md').write_text(programs.titles(PROG)); (REPO/'SHARED.md').write_text(programs.shared(PROG, SHARED))
shutil.copy(S/'CHANGELOG.md', REPO/'CHANGELOG.md')
(REPO/'LICENSE-CONTENT.md').write_text('# Content licence\n\nThe teaching content is licensed under the Creative Commons Attribution 4.0 International licence.\n\nFull text: https://creativecommons.org/licenses/by/4.0/legalcode\n\nCredit: Open Curriculum Library, first edition, 2026. State any changes you make.\n\nPhotographs and textbook pictures are the work of other people and keep their own licence. See programs/nursing/3-lecturer-handbook/06-picture-credits.md.\n')
(REPO/'LICENSE-CODE.txt').write_text('''MIT License

Copyright (c) 2026 Open Curriculum Library contributors

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
''')
