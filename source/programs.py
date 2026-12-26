"""Faculties, programs and study plans. Reads src/programs/*.txt, checks every plan, and writes the program pages and lists."""
import re, json, pathlib
HEALTH = ('health', 'Health Sciences', '#1b62b5', 'Caring for people, preventing disease and saving lives')
LATER = ['Midwifery', 'Public Health', 'Medical Laboratory Science', 'Nutrition and Dietetics']
STAT = {'full': 'Complete', 'outline': 'Outline ready', 'plan': 'To be written'}
SUBJECTS = [('Nursing and midwifery', 'NUR'), ('Medical and basic health sciences', 'ANA BCH MIC PAT PHA'), ('Public health, nutrition and health practice', 'EPI NUT HSC'), ('Languages and communication', 'ENG EGL ARB LAN'), ('Mathematics and statistics', 'MAT STA'), ('Biology, chemistry and physics', 'BIO CHM PHY'), ('Psychology, sociology and social work', 'PSY SOC SWK SSC'), ('Computing and information technology', 'CSC INT SWE ICT'), ('Accounting and finance', 'ACC FIN'), ('Business and management', 'BUS MGT MKT HRM ENT MIS'), ('Economics', 'ECO'), ('Engineering', 'ENR CIV MEC EEE'), ('Education and teaching', 'EDU PRI SCE'), ('Law', 'LAW'), ('Politics and public administration', 'POL PAD'), ('Agriculture and animal science', 'AGR ANS'), ('Environment', 'ENV'), ('Faith, ethics, history and study skills', 'ETH ISL HIS CRT'), ('Research', 'RES')]
SPECIAL = {'BUS110': 'Languages and communication', 'ENV404': 'Public health, nutrition and health practice'}      # courses that people look for under another subject
cr = lambda tlc: sum(int(x) for x in tlc.split('-'))
def load(S, C, LIB=()):
    L = dict(faculties=[], programs={}, courses={})
    for c in LIB: L['courses'][c['code']] = dict(title=c['name'], tlc='-'.join(map(str, c['tlc'])), pre=re.findall(r'[A-Z]{3}\d{3}', c['pre']), covers=re.split(r'(?<=\.) ', c['D'])[0], status='full' if (S/'notes'/c['code']).exists() else 'outline', lib=1)
    for c in C: L['courses'][c['code']] = dict(title=c['name'], tlc='-'.join(map(str, c['tlc'])), pre=re.findall(r'[A-Z]{3}\d{3}', c['pre']), covers=re.split(r'(?<=\.) ', c['D'])[0].replace(', with attention to how its health system developed', ''), status='full' if (S/'notes'/c['code']).exists() else 'outline')
    L['faculties'].append(dict(id=HEALTH[0], name=HEALTH[1], color=HEALTH[2], about=HEALTH[3], programs=['nursing'], later=LATER))
    L['programs']['nursing'] = dict(name='Nursing', award='Bachelor of Science in Nursing', fac='health', purpose='Prepares general nurses who can work safely in a hospital ward, lead a small health centre and serve remote communities', careers='Hospital and health centre nurse, community nurse, ward manager, school nurse, humanitarian health worker', compare='', elect='', outcomes=[f'{a}: {b[0].lower()+b[1:].rstrip(".")}' for a, b in re.findall(r'^\| PLO\d+ \| \*\*(.+?)\.\*\* (.+?) \|$', (S/'docs/04-program.md').read_text(), flags=re.M)], sem=[[c['code'] for c in C if c['sem'] == s] for s in range(1, 9)])
    files = sorted((S/'programs').glob('*.txt'), key=lambda f: (f.stem != 'general', ['computing', 'business', 'engineering', 'education', 'agriculture', 'law-social-sciences'].index(f.stem) if f.stem in ('computing', 'business', 'engineering', 'education', 'agriculture', 'law-social-sciences') else 9, f.stem))
    for f in files:
        P = None
        for l in f.read_text().split('\n'):
            x = l.split('|')
            if l.startswith('@F|'): L['faculties'].append(dict(id=x[1], name=x[2], color=x[3], about=x[4], programs=[], later=[]))
            elif re.match(r'[A-Z]{3}\d{3}\|', l):
                assert len(x) == 5 and x[0] not in L['courses'], (f.name, 'course line', l)
                L['courses'][x[0]] = dict(title=x[1], tlc=x[2], pre=[p for p in x[3].split(',') if p], covers=x[4], status='plan')
            elif l.startswith('@P|'):
                assert len(x) == 8, (f.name, l); P = L['programs'][x[1]] = dict(name=x[2], award=x[3], fac=L['faculties'][-1]['id'], purpose=x[4], careers=x[5], compare=x[6], elect=x[7], outcomes=[], sem=[]); L['faculties'][-1]['programs'].append(x[1])
            elif l.startswith('O|'): P['outcomes'].append(x[1])
            elif re.match(r'\d\|', l): P['sem'].append(x[1].split()); assert int(x[0]) == len(P['sem']), (f.name, l)
    have = {m for f in (S/'courses').glob('*.txt') for m in re.findall(r'(?m)^@([A-Z]{3}\d{3})\|', f.read_text())}
    for k, c in L['courses'].items():
        if c['status'] == 'plan' and k in have: c['status'] = 'full' if (S/'notes'/k).exists() else 'outline'
    for i, p in L['programs'].items():
        place = {}
        for n, s in enumerate(p['sem'], 1):
            for c in s:
                if re.fullmatch(r'E\d', c): continue
                assert c in L['courses'], (i, c, 'is not defined'); assert c not in place, (i, c, 'twice'); place[c] = n
        if i != 'nursing':
            for c, n in place.items():
                for q in L['courses'][c]['pre']: assert place.get(q, 99) < n, (i, c, 'needs', q, 'in an earlier semester')
        p['load'] = [sum(int(c[1]) if re.fullmatch(r'E\d', c) else cr(L['courses'][c]['tlc']) for c in s) for s in p['sem']]; p['credits'] = sum(p['load'])
        assert all(12 <= x <= 21 for x in p['load']), (i, p['load'])
    # other titles, subjects and groups of versions
    L['names'] = {}
    for l in (S/'names.txt').read_text().splitlines():
        if l and l[0] != '#': k, v = l.split('|'); assert k not in L['names'], k; L['names'][k] = v.split('; ')
    assert set(L['names']) == set(L['courses']), ('src/names.txt', set(L['names']) ^ set(L['courses']))
    for k, v in L['names'].items(): assert len(set(v)) == len(v) and L['courses'][k]['title'] not in v, (k, 'repeats a title'); L['courses'][k]['also'] = v
    sb = {p: s for s, ps in SUBJECTS for p in ps.split()}; assert {k[:3] for k in L['courses']} <= set(sb), {k[:3] for k in L['courses']} - set(sb)
    for k in L['courses']: L['courses'][k]['sub'] = SPECIAL.get(k, sb[k[:3]])
    L['groups'] = []
    for l in (S/'versions.txt').read_text().splitlines():
        if not l or l[0] == '#': continue
        x = l.split('|')
        if l[0] == '@': L['groups'].append(dict(id=x[0][1:], title=x[1], advice=x[2], items=[], ways=[]))
        elif x[0] == 'W': L['groups'][-1]['ways'].append([x[1], x[2].split(), x[3]])
        else: L['groups'][-1]['items'].append([x[0], x[1]])
    for g in L['groups']:
        for k in [i[0] for i in g['items']] + [c for w in g['ways'] for c in w[1]]: assert k in L['courses'], (g['id'], k)
    return L
def home(L, code):
    for i, p in L['programs'].items():
        for n, s in enumerate(p['sem'], 1):
            if code in s: return i, n
    raise AssertionError((code, 'is in no program'))
def plan_md(L, i, by):
    p = L['programs'][i]; t = [0, 0, 0]
    for s in p['sem']:
        for c in s:
            if c in L['courses']: t = [a+int(b) for a, b in zip(t, L['courses'][c]['tlc'].split('-'))]
    f = next(f for f in L['faculties'] if f['id'] == p['fac']); el = p['credits']-sum(t)
    m = [f'# {p["award"]}', '', f'{p["purpose"]}.', '', '## Program at a glance', '', '| Item | Detail |', '|---|---|', f'| Faculty | {f["name"]} |', f'| Award | {p["award"]} |', '| Length | 4 years, 8 semesters of 15 weeks |', f'| Credits | {p["credits"]} |', f'| Theory, laboratory, field | {t[0]}, {t[1]} and {t[2]} credits; {el} credits of electives |', f'| Possible work | {p["careers"]} |', f'| Compare with | {p["compare"]} |', '',
         '## What graduates can do', ''] + [f'{n}. {o}' for n, o in enumerate(p['outcomes'], 1)] + ['', '## Study plan', '', 'One credit is 15 hours of theory, 30 hours of laboratory or practice, or 45 hours of field work. The three numbers show the credits of theory, laboratory and field work.', '']
    for n, s in enumerate(p['sem'], 1):
        m += [f'### Year {(n+1)//2}, semester {n}: {p["load"][n-1]} credits', '', '| Code | Course | Credits | What it covers | Before this course |', '|---|---|---|---|---|']
        for c in s:
            if c not in L['courses']: m.append(f'| – | Elective | {c[1]} | Chosen by the faculty | – |'); continue
            q = L['courses'][c]; m.append(f'| {c} | {q["title"]} | {cr(q["tlc"])} ({q["tlc"].replace("-", chr(0x2011))}) | {q["covers"].rstrip(".")} | {", ".join(q["pre"]) or "None"} |')
        m.append('')
    return '\n'.join(m + ['## Electives', '', f'The faculty chooses electives that suit local needs, for example {p["elect"]}.', '', '## Before a university uses this plan', '', '1. Compare it with the rules of your ministry, regulator or professional body. Their rules come first.', '2. Check that you have the staff, laboratories and work places it needs.', '3. Replace the language, faith and national history courses with your own required courses.', '4. Record every change and its reason.', ''])
def write(L, S, SITE, REPO, WORD, SEARCH, index, md, VER, word, by, TEACH, plain):
    (SITE/'content'/'faculties.json').write_text(json.dumps(dict(faculties=L['faculties'], programs=L['programs'], courses=L['courses'], groups=L['groups'], subjects=[s for s, _ in SUBJECTS]), ensure_ascii=False, separators=(',', ':')).replace('"},"', '"},\n"'))
    done = set()
    for i, p in L['programs'].items():
        index.append(dict(id=f'p-{i}', title=p['name'], kind='plan', prog=i, fac=p['fac']))
        SEARCH.append([f'p-{i}', f'p-{i}', '', f'{p["award"]}. {p["purpose"]}. {" ".join(o+"." for o in p["outcomes"])} Possible work: {p["careers"]}.'])
        for s in p['sem']:
            for c in s:
                if c in done or c not in L['courses'] or c in by: continue
                done.add(c); q = L['courses'][c]; SEARCH.append([f'p-{i}-{c.lower()}', f'p-{i}', f'{c} {q["title"]}', q['covers']+'.'])
        if i == 'nursing': continue
        t = plan_md(L, i, by); d = REPO/'programs'/i; d.mkdir(parents=True); (d/'program-and-study-plan.md').write_text(t); word(t, f'{p["name"]} program'); done |= set()
    print('faculties', len(L['faculties']), 'programs', len(L['programs']), 'courses', len(L['courses']), {STAT[k]: sum(c['status'] == k for c in L['courses'].values()) for k in STAT})
def status(L):
    n = {k: sum(c['status'] == k for c in L['courses'].values()) for k in STAT}
    m = ['# Status of every course', '', 'This list is made by the build. Do not edit it by hand.', '', f'{n["full"]} courses are complete, {n["outline"]} have an outline, and {n["plan"]} are still to be written.', '', 'To build a course, follow `source/HOW-TO-BUILD.md`. Work in semester order, because later courses build on earlier ones.', '']
    seen = {}
    for f in L['faculties']:
        m += [f'## {f["name"]}', '']
        for i in f['programs']:
            p = L['programs'][i]; m += [f'### {p["award"]}', '', '| Semester | Code | Course | Credits | Status |', '|---|---|---|---|---|']
            for s, r in enumerate(p['sem'], 1):
                for c in r:
                    if c in L['courses']: q = L['courses'][c]; m.append(f'| {s} | {c} | {q["title"]} | {cr(q["tlc"])} ({q["tlc"]}) | {STAT[q["status"]]}{"" if c not in seen else ", shared with "+seen[c]} |'); seen.setdefault(c, p['name'])
            m.append('')
        if f['later']: m += ['Planned later: ' + ', '.join(f['later']) + '.', '']
    m += ['## Library courses', '', 'These courses belong to no example program. Any university can use them.', '', '| Code | Course | Credits | Status |', '|---|---|---|---|'] + [f'| {k} | {q["title"]} | {cr(q["tlc"])} ({q["tlc"]}) | {STAT[q["status"]]} |' for k, q in L['courses'].items() if q.get('lib')] + ['']
    return '\n'.join(m)
def shared(L, SH):
    """Every chapter that two courses share, in one list."""
    m = ['# Chapters that courses share', '', f'Many courses teach the same topic. The library writes such a chapter once. The other course copies it, and adds only what is different. This list has {len(SH)} chapters. "Ready" means that the chapter to copy is already written.', '', 'The list is made from `source/src/shared.txt`. The build checks every course code and every chapter title.', '']
    for k in dict.fromkeys(s['to'] for s in sorted(SH, key=lambda s: (s['to'], s['n']))):
        m += [f'## {k} {L["courses"][k]["title"]}', '', '| Chapter here | Take it from | Ready | Add or change |', '|---|---|---|---|'] + [f'| {s["n"]}. {s["title"]} | {s["src"]} {L["courses"][s["src"]]["title"]}, chapter {s["m"]}: {s["stitle"]} | {"Yes" if s["done"] else "Not yet"} | {s["add"]} |' for s in sorted(SH, key=lambda s: s['n']) if s['to'] == k] + ['']
    return '\n'.join(m)
def titles(L):
    """Every title in one alphabetical list: course titles and the other names universities use."""
    r = sorted([(q['title'], k) for k, q in L['courses'].items()] + [(a, k) for k, q in L['courses'].items() for a in q['also']], key=lambda x: (x[0].lower(), x[1]))
    return '\n'.join(['# Find a course by its title', '', f'Universities use different names for the same course. This list has {len(r)} titles for {len(L["courses"])} courses. Find your title, then open the course with that code.', '', '| Title | Course in this library | Status |', '|---|---|---|'] + [f'| {a} | {k} {L["courses"][k]["title"]} | {STAT[L["courses"][k]["status"]]} |' for a, k in r] + [''])
def readme(L, by, TEACH, BOOKS):
    nl = '\n'; full = [k for k, c in L['courses'].items() if c['status'] == 'full']
    return f'''# Open Curriculum Library

A free library of university courses for every faculty. **First edition, December 2026.**

It is not the curriculum of one university. Universities use different names for the same course, so every course here lists its other titles. Find yours in [TITLES.md](TITLES.md), or write it in the search box of the website.

Courses that teach the same topic share one chapter. See [SHARED.md](SHARED.md).

A lecturer gives students the lecture notes and teaches with the slides. Lesson plans, assignments and course manuals complete the set.

## Read it online

This folder is a complete website. When it is on GitHub Pages, open the site address in any browser. Nobody has to download anything. Every page has a button for its Word or PowerPoint file.

## Example programs

The programs show how courses can fit together. Take a whole plan, or only the courses you need.

| Faculty | Programs |
|---|---|
{nl.join(f"| {f['name']} | {', '.join(L['programs'][p]['name'] for p in f['programs'])}{'. Later: '+', '.join(f['later']) if f['later'] else ''} |" for f in L['faculties'])}

The library has {len(L['courses'])} courses with {sum(1+len(q['also']) for q in L['courses'].values()):,} titles, and {len(L['programs'])} example programs. Complete courses: {", ".join(full)}. See [STATUS.md](STATUS.md) for every course.

| Folder | Contents |
|---|---|
| `courses/` | One folder for each course that has an outline or full materials |
| `programs/` | The study plan of each program, and the six nursing documents |
| `source/` | The source text and the build tools |
| `index.html`, `content/`, `img/` | The website |

## The six parts of a complete course

| Part | File |
|---|---|
| 1. Course outline | `1-course-outline.md` and Word |
| 2. Lecture notes | `2-lecture-notes/`, one file for each chapter, and one Word file |
| 3. Slides | `3-slides/`, one PowerPoint file for each chapter, with a class plan and a time for every slide |
| 4. Lesson plans | `4-lesson-plans.md` and Word |
| 5. Assignments | `5-assignments.md` and Word |
| 6. Course specifics | `6-...`, for example a laboratory or skills manual |

## Before teaching

Health content must be checked against current national guidelines before it is used in teaching or care. Programs that lead to a licence, such as nursing, law, engineering and teaching, must follow the rules of the national regulator.

## Use it on a computer without internet

Open a terminal in this folder, run `python3 -m http.server 8000`, then open `http://localhost:8000`.

## Change it or add a course

Read `source/HOW-TO-BUILD.md`.

## Question bank

The question bank with answers is not in this package, so that examinations stay fair.

## Licence

Teaching content: Creative Commons Attribution 4.0 (`LICENSE-CONTENT.md`). Code: MIT (`LICENSE-CODE.txt`).
'''
