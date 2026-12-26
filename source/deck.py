"""Turns one chapter and its short slide text into a full teaching deck (data for slides.js and for the website)."""
import re, pathlib
STOP = set('about after again all also and any are because been before being between both but can cannot could does each even every first for from has have how into its itself like many may more most much must never not often one only other our out over people person same should some such take than that the their them then there these they this those through too use used very was were what when where which while who why will with without would you your'.split())
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', re.sub(r'\*+', '', s))).strip()
def guard(t):
    """Protects `code`, for example a spreadsheet formula, while the text is cut into slides."""
    return re.sub(r'`([^`\n]+)`', lambda m: '\ue001'+m[1].replace('*', '\ue000')+'\ue002', t)
def free(t, web=False): return t.replace('\ue000', '*').replace('\ue001', '`' if web else '').replace('\ue002', '`' if web else '')
def stem(w): return re.sub(r'(ing|ies|es|ed|s|ly)$', '', w)
def words(s): return {stem(w) for w in re.findall(r"[a-z']{4,}", clean(s).lower()) if w not in STOP}
def tables(lines):
    """[(index, header, rows)] for each Markdown table."""
    out, i = [], 0
    while i < len(lines):
        if lines[i].startswith('|') and i+1 < len(lines) and re.match(r'^\|[\s:|-]+\|$', lines[i+1]):
            j = i+2
            while j < len(lines) and lines[j].startswith('|'): j += 1
            sp = lambda l: [clean(c) for c in l.strip().strip('|').split('|')]
            out.append((i, sp(lines[i]), [sp(l) for l in lines[i+2:j]])); i = j
        else: i += 1
    return out
def chunks(head, rows, width=12.1, height=4.9):
    """Column widths and groups of rows that fill a slide with the largest text that fits. No word is ever cut."""
    n = len(head); allr = [head]+rows; lw = [max(len(w) for r in allr for w in (r[c].split() or [''])) for c in range(n)]
    wt = [max((sum(len(r[c]) for r in allr)/len(allr))**.7, 1) for c in range(n)]
    def widths(fs):
        lo = [max(l*fs*.0084+.3, .7) for l in lw]
        return [a+(width-sum(lo))*b/sum(wt) for a, b in zip(lo, wt)] if sum(lo) <= width else None
    def h(r, fs, W, k=.0072): return max(-(-len(r[c])*fs*k // (W[c]-.28)) for c in range(n)) * fs*1.2/72 + .2
    k = 1
    while True:                                  # as few slides as possible, but never below 16 points unless one row needs it
        n_ = -(-len(rows)//k); parts = [rows[i:i+n_] for i in range(0, len(rows), n_)]
        for fs in range(24, 13, -1):
            W = widths(fs)
            if W and all(h(head, fs, W, .0078)+sum(h(r, fs, W) for r in p) <= height for p in parts):
                if fs >= 16 or n_ == 1 or not widths(16): return W, [(fs, p) for p in parts]
                break
        if n_ == 1: return widths(14) or [width/n]*n, [(14, p) for p in parts]
        k += 1
def listing(lines):
    """First list in the lines: (kind, items)."""
    it, kind = [], None
    for l in lines:
        m = re.match(r'^(\d+\.|-) (.+)$', l)
        if m:
            k = 'n' if m[1] != '-' else 'b'
            if kind and k != kind: break
            kind = k; it.append(clean(m[2]))
        elif it and l.strip() and not l.startswith('   '): break
    return kind, it
def sentences(t):
    out = []
    for l in t.split('\n'):
        if not l.strip() or re.match(r'^(\||#|-|\d+\.|\{\{|>|\s)', l): continue
        out += re.split(r'(?<=[.!?])\s+', clean(l))
    return out
BAD = re.compile(r"^(This|That|These|Those|They|It|He|She|His|Her|So|But|And|Then|Here|There|Both|Such|Example|Answer|Do you|If so|Many of|In practice|In the case|Remember|Say|Read|\W)|[:\"“?]|chapter|table|below|above|figure|case\b|mistake|session|laboratory|e\.g", re.I)
RAW = lambda s: re.sub(r'\s+', ' ', re.sub(r'(?<!\*)\*(?!\*)', '', re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s))).strip()      # keeps **bold**
def walk(bk, shown):
    """Slides for one block of the lecture notes: text, lists, tables and pictures in their order. Nothing is left out."""
    L, out, text, i, bt = bk['lines'], [], [], 0, bk['title']
    def flush():
        """Paragraphs become rows of one to three sentences."""
        rows = []
        for p in text:
            cur = ''
            for s in re.split(r'(?<=[.!?])\s+(?=[A-Z"“*0-9])', p):
                if cur and len(cur)+len(s) > 230: rows.append(cur); cur = s
                else: cur = (cur+' '+s).strip()
            rows.append(cur)
        for k, r in enumerate(rows):             # a bold phrase that was cut in two keeps its marks
            if r.count('**') % 2: rows[k] = r.replace('**', '')
        text.clear(); pg = []
        for r in rows:
            if pg and (len(pg[-1]) == 4 or sum(map(len, pg[-1]))+len(r) > 640): pg.append([r])
            elif pg: pg[-1].append(r)
            else: pg = [[r]]
        if len(pg) > 1 and len(pg[-1]) == 1 and len(pg[-2]) > 2: pg[-1].insert(0, pg[-2].pop())
        for g in pg: out.append(dict(kind='text', title=bt, items=g))
    def lead():
        """A short last paragraph introduces the next list or table on the same slide."""
        return clean(text.pop()) if text and (text[-1].rstrip('* ').endswith(':') and len(text[-1]) < 170 or len(text) == 1 and len(text[0]) < 165) else ''
    while i < len(L):
        l = L[i]; f = re.match(r'\{\{fig:([\w-]+)\}\}', l.strip())
        if not l.strip(): i += 1; continue
        if f:
            if f[1] not in shown: flush(); shown.add(f[1]); out.append(dict(kind='wide', title=bt, fig=f[1], tip='Explain the picture part by part. Then ask a student to explain it again.'))
            i += 1; continue
        if l.startswith('|') and i+1 < len(L) and re.match(r'^\|[\s:|-]+\|$', L[i+1]):
            j = i
            while j < len(L) and L[j].startswith('|'): j += 1
            _, h, r = tables(L[i:j])[0]; i = j; ld = lead()
            if all(len(x) == len(h) for x in r):          # columns to fill in by hand are not shown
                kp = [c for c in range(len(h)) if any(x[c] for x in r)]
                if len(kp) == 1 and len(r) > 2: flush(); out.append(dict(kind='list', title=bt, sub=ld, items=[x[kp[0]] for x in r], first=1, tip='Ask for examples from students\' own experience.')); continue
                if len(kp) > 1: h, r = [h[c] for c in kp], [[x[c] for c in kp] for x in r]
            if any(all(not x[c] for x in r) for c in range(1, len(h))) or any(len(x) != len(h) for x in r) or h[-1] in ('0', '1') and len(h) > 5 or len(h) > 8:
                flush(); continue                # blank forms and very wide score charts stay in the notes
            flush(); ttl = ld[:-1] if 12 < len(ld) < 62 and '.' not in ld and ld.endswith(':') else bt; sub = ld if ttl == bt else ''
            if len(r) == 1 and not sub and 2 <= len(h) <= 4 and all(r[0]): out.append(dict(kind='cards', title=ttl, fig=None, alt='', items=[list(z) for z in zip(h, r[0])], more=[], tip='Ask for one more example of each.')); continue
            W, ps = chunks(h, r, height=4.9-(.75 if len(sub) > 118 else .45 if sub else 0))
            for fs, rows in ps: out.append(dict(kind='table', title=ttl, sub=sub, head=h, rows=rows, fs=fs, w=W, tip='Cover the last column first and let students suggest what belongs there.'))
            continue
        m = re.match(r'^(\d+\.|-) ', l)
        if m:
            it = []; num = m[1] != '-'
            while i < len(L) and (not L[i].strip() and i+1 < len(L) and re.match(r'^(\d+\.|-) |^  +\S', L[i+1]) or L[i].strip() and (re.match(r'^(\d+\.|-) ', L[i]) or L[i].startswith('  '))):
                q = re.match(r'^(\d+\.|-) (.+)$', L[i])
                if q and (q[1] != '-') != num: break
                if q: it.append(RAW(q[2]))
                elif L[i].strip(): it[-1] += ' ' + RAW(re.sub(r'^\s*(-|\d+\.) ', '', L[i]))
                i += 1
            it = [re.sub(r'^(\**)(?!pH\b|ppm\b)(\w)', lambda q: q[1]+q[2].upper(), z).rstrip(';') for z in it]; ld = lead()
            if len(it) < 3 and not ld.endswith(':'): text.extend(([ld] if ld else [])+it); continue
            flush(); ttl = ld[:-1] if 12 < len(ld) < 62 and '.' not in ld and ld.endswith(':') else bt; sub = ld if ttl == bt else ''; pg = [[]]
            for z in it:
                if pg[-1] and (len(pg[-1]) == 8 or sum(map(len, pg[-1]))+len(z) > 800): pg.append([])
                pg[-1].append(z)
            if len(pg) > 1 and len(pg[-1]) < 3 and len(pg[-2]) > 4: k = (len(pg[-2])+len(pg[-1]))//2; q = pg[-2]+pg[-1]; pg[-2:] = [q[:len(q)-k], q[len(q)-k:]]
            k = 0
            for g in pg: out.append(dict(kind='steps' if num else 'list', title=ttl, sub=sub, items=g, first=k+1, tip='Show the whole skill once at normal speed. Then explain each step.' if bk['skill'] and num else 'Ask for examples from students\' own experience.')); k += len(g)
            continue
        p = [re.sub(r'^> ?', '', l)]; i += 1
        while i < len(L) and L[i].strip() and not re.match(r'^(\||\{\{|\d+\. |- )', L[i]): p.append(re.sub(r'^> ?', '', L[i])); i += 1
        q = RAW(re.sub(r'(?<!\*)\*(?!\*)', '', ' '.join(p)))
        if q: text.append(q)
    flush(); return out
URGENT = re.compile(r'\b(emergency|emergencies|danger|dangerous|urgent|urgently|at once|immediately|never|must|warning|call for help|report|life|death|die|dies|fatal|critical|stop|unsafe|harm|do not)\b', re.I)
FORMULA = re.compile(r'[=×÷]|\bper cent\b|\d ?%|\d+ ?(?:mmHg|°C|mL|kg|mg|breaths|beats)')
def number(out):
    for x in out: x.pop('of', 0); x.pop('k', 0)
    for x in out:
        if x['kind'] in ('table', 'text', 'list', 'steps', 'wide') and 'of' not in x:
            same = [y for y in out if y['kind'] in ('table', 'text', 'list', 'steps', 'wide') and y['title'] == x['title'] and y.get('sec') == x.get('sec')]
            for k, y in enumerate(same): y['k'], y['of'] = k, len(same)
def plainof(x): return clean('. '.join(' | '.join(map(str, r)) for r in x['rows']) if 'rows' in x else ' '.join(i if isinstance(i, str) else ': '.join(i) for i in x['items']))
def edits(code, n):
    """src/slides/<CODE>-edits.txt: a hand-made choice for a paragraph. 9|-|Start of the paragraph leaves it in the notes, 9|+|Start keeps it on the slide, 9|T|Title keeps every slide with this title, 9|H|Heading keeps every table whose first column has this heading."""
    f = pathlib.Path(__file__).parent/f'src/slides/{code}-edits.txt'; e = {}
    for l in (f.read_text().splitlines() if f.exists() else []):
        a, b, c = l.split('|', 2)
        if int(a) == n: e.setdefault(b, []).append(c)
    return e
def leave(out, x, text=None):
    """Takes a slide (or part of its text) out of the deck. The slide before it gets a hint, and its speaker notes keep the full text for the lecturer."""
    i = next(k for k, y in enumerate(out) if y is x); t = text or plainof(x)
    if text is None:
        out.pop(i); y = next(out[k] for k in range(i-1, -1, -1) if out[k].get('sec') == x.get('sec') and out[k]['kind'] not in ('turn', 'rest', 'break'))
    else: y = x
    h = y.setdefault('hint', []); h += [x['title']] if x['title'] not in h else []; y.setdefault('extra', []).append((x['title'], t))
def present(out, ed):
    """A slide is for teaching in front of a class. Long explanation stays in the lecture notes, and the slide gives a hint where to read it."""
    for x in out:
        if x['title'] in ed.get('T', []) or x['kind'] == 'table' and x['head'][0] in ed.get('H', []): x['must'] = 1
    for x in [x for x in out if x['kind'] == 'text' and x.get('part') != 'Practice']:
        rows, gone = [], []
        for p in x['items']:                      # a paragraph stays or goes as a whole, so that no sentence loses its meaning.
            if any(clean(p).startswith(z) for z in ed.get('-', [])): gone.append(p); continue
            S = re.split(r'(?<=[.!?])(?<!Mr\.)(?<!Mrs\.)(?<!Ms\.)(?<!Dr\.)(?<!example\.)\s+(?=[A-Z"“*0-9])', p); v = [3*('**' in s)+3*bool(URGENT.search(s))+2*bool(FORMULA.search(s)) for s in S]
            if any(clean(p).startswith(z) for z in ed.get('+', [])): rows.append(p); x['must'] = 1; continue
            if not any(v) and not (p is x['items'][0] and x.get('k', 0) == 0): gone.append(p); continue
            rows.append(p if p.count('**') % 2 == 0 else p.replace('**', ''))
        if not rows: leave(out, x)
        else:
            x['items'] = rows[:5]; gone += rows[5:]
            if gone: leave(out, x, clean(' '.join(gone)))
    for x in list(out):                           # short text slides on the same topic become one slide
        i = next((k for k, y in enumerate(out) if y is x), None); y = out[i+1] if i is not None and i+1 < len(out) else None
        while y and x['kind'] == y['kind'] == 'text' and x['title'] == y['title'] and x.get('sec') == y.get('sec') and len(x['items'])+len(y['items']) <= 5 and sum(map(len, x['items']+y['items'])) < 620:
            x['items'] += y['items']; x.setdefault('hint', []).extend(h for h in y.get('hint', []) if h not in x['hint']); x.setdefault('extra', []).extend(y.get('extra', [])); out.pop(i+1); y = out[i+1] if i+1 < len(out) else None
    for x in out:
        if x['kind'] == 'terms' and len(x['rows']) > 10: x['more'] = len(x['rows'])-10; x['rows'] = x['rows'][:10]
        if x['title'] == 'Read more': x['kind'] = 'home'; x['title'] = 'Read at home'; x['read'] = 0
    return out
SKIP = ('Food left on the plate', 'In positive feedback', 'Treatment that starts', 'Turn the person on the side', 'If you cannot measure', 'The history of nursing', 'I am a first-year', 'Cold hands, shock', 'Coughing or throat', 'The hypothalamus in the brain compares', 'Mucus stays', 'In an adult the lowest', 'No sodium enters', 'You need to see', 'Think of it', 'A thyroid storm', 'The thyroid also', 'When a person takes them', 'Without insulin, glucose stays', 'The distance becomes', 'Salted fish', 'Use little salt', 'After correction')
def build(text, authored, figs, code, n):
    secs = [s for s in re.split(r'(?m)^(?=## )', text) if re.match(r'## ', s)]; get = lambda k: next((s for s in secs if s.startswith('## '+k)), '')
    num = [s for s in secs if re.match(r'## \d+\. ', s)]
    # blocks: every section and subsection of the lecture notes, in order
    B = []
    for j, s in enumerate(num):
        H = clean(re.sub(r'^## \d+\. (?:Skill \d+\.\d: ?)?|\s*\(Skill.*?\)', '', s.split('\n')[0])); sk = 'Skill ' in s.split('\n')[0]; cur = dict(sec=j, part=H, title=H, skill=sk, lines=[]); B.append(cur)
        for l in s.split('\n')[1:]:
            if re.match(r'^#{3,5} ', l):
                h = clean(re.sub(r'^#+ ', '', l)); cur = dict(sec=j, part=H, title=re.sub(r'^(Checklist )?Skill \d+\.\d: ?|\s*\(Skill.*?\)', '', h), skill=sk or 'Skill ' in h, check=h.startswith('Checklist'), lines=[]); B.append(cur)
            else: cur['lines'].append(l)
    B = [b for b in B if any(l.strip() for l in b['lines'])]; ws = [words(b['title']+' '+'\n'.join(b['lines'])) for b in B]
    A = [words(a['title']+' '+' '.join(' '.join(i) for i in a['items'])+' '+a['note']) for a in authored]
    score = [[len(a & w)/(len(a)**.5+1)/(len(w)**.25+1) + (3 if authored[i]['fig'] and '{{fig:'+authored[i]['fig']+'}}' in '\n'.join(B[j]['lines']) else 0) for j, w in enumerate(ws)] for i, a in enumerate(A)]
    best = {}
    def go(i, j):
        if i == len(A): return 0, ()
        if (i, j) not in best: best[i, j] = max((score[i][k]+go(i+1, k)[0], (k,)+go(i+1, k)[1]) for k in range(j, len(B)))
        return best[i, j]
    place = go(0, 0)[1]; out = []; used = set(); shown = {a['fig'] for a in authored}
    case = get('Opening case').split('\n', 1)[1]; d = re.search(r'\*\*Discuss:\*\*\s*(.+)', case); body = case[:d.start()] if d else case; rest = case[d.end():].strip() if d else ''
    tb = tables(body.split('\n')); paras = [clean(re.sub(r'^- ', '', p)) for p in re.split(r'\n\n|\n(?=- )', '\n'.join(l for l in body.split('\n') if not l.startswith('|'))) if p.strip()]
    out.append(dict(kind='case', title='Opening case', paras=paras, ask=clean(d[1]) if d else '', note='Read the case aloud. Give students one minute alone and two minutes in pairs before anyone answers.' + ('\n\nAfter the discussion: ' + clean(rest) if rest else '')))
    for _, h, r in tb: W, ps = chunks(h, r); out.append(dict(kind='table', title='The case: look closely', head=h, rows=ps[0][1], fs=ps[0][0], w=W, note='Ask students what they notice.'))
    last = -1
    for j, bk in enumerate(B):
        H, bt, sec = bk['part'], bk['title'], bk['sec']; ref = f'Lecture notes, chapter {n}, section {sec+1}. '; prose = sentences('\n'.join(bk['lines'])); base = dict(part=H, sec=sec+1)
        if sec != last:
            subs = [b['title'] for b in B if b['sec'] == sec and b['title'] != H and not b.get('check')]
            out.append(dict(base, kind='section', title=H, of_=len(num), subs=subs[:7], note=ref+'Tell students what this part is about, and ask what they already know.')); last = sec
        for i in [i for i, q in enumerate(place) if q == j]:
            a = dict(authored[i], **base, kind='fig' if authored[i]['fig'] else 'cards' if all(len(x) > 1 for x in authored[i]['items']) else 'points'); a['note'] += f'\n\n{ref}This is a main idea of the section.'
            own = words(a['title']+' '+' '.join(' '.join(x) for x in a['items'])); c = []
            for t in prose:
                if t in used or not 45 <= len(t) <= 210 or BAD.search(t) or t.startswith(SKIP): continue
                ov = len(words(t) & own); new = len(words(t) - own)
                if ov >= 2 and new >= 3: c.append((ov/(len(words(t))**.4), t))
            a['more'] = [t for _, t in sorted(c, reverse=True)[:1]]; used.update(a['more']); out.append(a)
        if bk.get('check'): continue            # the checklist is printed in the laboratory manual
        for x in walk(bk, shown): out.append(dict(x, **base, skill=bool(bk['skill']), note=ref+x.pop('tip', 'Explain it in your own words. Then ask one student to say the main point again.')))
    er = listing(get('Common errors').split('\n'))[1]
    if er: out.append(dict(kind='errors', title='Common errors', items=er[:6], note='Ask why each error happens and how to prevent it.'))
    ac = get('Class activity'); mi = re.search(r'\((\d+) minutes\)', ac); b = ac.split('\n', 1)[1].strip() if ac else ''
    sp = re.search(r'(?m)^(\*{1,3}(?:Possible |Good |Example |Suggested )?(?:[Aa]nswers?|[Ii]deas)\b|\*Possible|### (?:Possible )?[Aa]nswer)', b); q, a = (b[:sp.start()], b[sp.start():]) if sp else (b, ''); qt = tables(q.split('\n')); ln = [clean(re.sub(r'^- ', '• ', l)) for l in q.split('\n') if l.strip() and not l.startswith('|')]
    if ac: out.append(dict(kind='activity', title='Class activity', mins=mi[1] if mi else '', paras=ln, table=[qt[0][1], qt[0][2]] if qt else None, note='Walk around and listen. Take two answers before you explain.' + ('\n\n'+clean(re.sub(r'\n+', '\n', a)) if a else '')))
    if ac and a.strip():
        bk = dict(title='Class activity: answers', skill=False, lines=re.sub(r'(?m)^#+ .*$', '', a).split('\n'))
        for x in walk(bk, set()): x['title'] = bk['title']; out.append(dict(x, note='Show this after the groups have answered. Accept other answers that are safe and have a good reason.', part='Practice', sec=0)); out[-1].pop('tip', 0)
    kt = tables(get('Key terms').split('\n'))
    if kt: out.append(dict(kind='terms', title='Key terms', rows=[r[:2] for r in kt[0][2]], note='Ask students to say each word in the language that patients use.'))
    rd = listing(get('Reading').split('\n'))[1] or [clean(l) for l in get('Reading').split('\n')[1:] if l.strip()]
    if rd: out.append(dict(kind='list', title='Read more', sub='', items=rd[:8], first=1, part='Practice', sec=0, note='Show where students can find each source. Ask them to choose one.'))
    number(out); out = present(out, edits(code, n))
    return out

def clock(d, classes, mins, text, demo=None):
    """Joins the slides with the lesson plan. Each part of the lesson plan becomes a "Your turn" slide after the section it belongs to,
    the break and the start of each class get a slide, and every slide gets its minutes, so that a deck fills exactly the class time."""
    S = d['slides']; n = lambda x: sum(len(str(i).split()) for i in x)
    words = lambda t: {w[:5] for w in re.findall(r'[a-z]{4,}', str(t).lower())} - {'this', 'that', 'with', 'from', 'what', 'have', 'they', 'when', 'stude', 'which'}
    case = next((int(r[0]) for g in classes for r in g if 'case' in r[1].lower()), 8)
    you = lambda t: re.sub(r'\btheir (own|nearest|breath|tradition)\b', r'your \1', re.sub(r'\bthey (would|feel|want|will|make|teach|see|have|can|wish)\b', r'you \1', t.replace('themselves', 'yourself')))      # a slide speaks to the students
    if demo:                                                                  # the steps of the skills are shown in the skills session
        names = [z.strip() for r in demo for z in (r[4].split(';') if len(r) > 4 else [])]
        moved = [x for x in S if x['title'] in names and x['kind'] in ('steps', 'table', 'list', 'cards', 'text')] if names else [x for x in S if x.get('skill') and x['kind'] in ('steps', 'table') and re.search(r'step|action', ' '.join(map(str, x.get('head', ['step']))), re.I)]
        moved += [dict(x) for x in S if '+'+x['title'] in names and x['kind'] in ('steps', 'table', 'list', 'cards')]; order = [z.lstrip('+') for z in names]; moved.sort(key=lambda x: order.index(x['title']) if x['title'] in order else 0)      # + shows a slide again
        for x in moved:
            if not any(y is x for y in S): continue
            i = next(k for k, y in enumerate(S) if y is x); y = next(S[k] for k in range(i-1, -1, -1) if S[k].get('sec') == x['sec']); S.pop(i); y['demo'] = 1
    # 1. which section does each row of the lesson plan belong to?
    sec = [i for i, x in enumerate(S) if x['kind'] == 'section']; end = {a: b for a, b in zip(sec, sec[1:]+[next((i for i in range(sec[-1], len(S)) if S[i].get('part') == 'Practice' or S[i]['kind'] in ('errors', 'activity', 'terms')), len(S))])}
    bag = {i: (words(S[i]['title']), words([{k: v for k, v in x.items() if k != 'note'} for x in S[i:end[i]]])) for i in sec}
    rows = [(q, r) for q, g in enumerate(classes) for r in g]; skip = lambda r: 'case' in r[1].lower() or r[1] == 'Break' or r[1].lower().startswith('check and') or r[4:] == ['Class activity']
    todo = [(q, r) for q, r in rows if not skip(r) and r[1] != 'Check']
    df = lambda w: 1/sum(w in t or w in b for t, b in bag.values())            # a word found in every section says little
    def score(r, i): a = words(r[1]); b = words(' '.join(r[2:4])); return 100*(len(r) > 4 and r[4] == S[i]['title'])+6*sum(map(df, a & bag[i][0]))+4*sum(map(df, a & bag[i][1]))/(len(a) or 1)+3*sum(map(df, b & bag[i][1]))/(len(b) or 1)
    best = {}                                                                 # best[row][section]: highest total when rows stay in order
    for j, (q, r) in enumerate(todo):
        for k, i in enumerate(sec):
            prev = [(best[j-1, m][0], m) for m in range(k+(todo[j-1][0] == q)) if (j-1, m) in best] if j else [(0, None)]
            if prev: p = max(prev, key=lambda z: z[0]); best[j, k] = (p[0]+score(r, i), p[1])
    k = max((k for k in range(len(sec)) if (len(todo)-1, k) in best), key=lambda k: best[len(todo)-1, k][0]); place = [0]*len(todo)
    for j in range(len(todo)-1, -1, -1): place[j] = k; k = best[j, k][1]
    d['match'] = [(r[1], S[sec[k]]['title']) for (q, r), k in zip(todo, place)]
    # 2. new slides, collected by the place where they go in
    add, j, at = {}, 0, end[sec[0]]; plan = lambda g: (lambda c: [[f'{c.append(c[-1]+int(r[0])) or c[-2]}–{c[-1]}', r[1], you(r[3]) or 'Rest'] for r in g])([0])
    for q, g in enumerate(classes):
        if q: at = sec[place[next(m for m, t in enumerate(todo) if t[0] == q)]]; add.setdefault(at, []).append(dict(kind='break', title=f'Class {q+1}', rows=plan(g), mins=mins[q], n=q+1, min=1.0, sec=0, note='End the last class before this slide with an exit note: one thing learned and one question. Start this class here. Ask two students what they remember from the last class.'))
        for r in g:
            if r[1] == 'Break': add.setdefault(at, []).append(dict(kind='rest', title=f'Break: {r[0]} minutes', items=['Stand up, drink water and stretch. We start again on time.'], fix=float(r[0]), sec=0, note='Write the time of return on the board.')); continue
            if skip(r): continue
            if r[1] != 'Check': at = end[sec[place[j]]]; j += 1
            m = float(r[0]) if r[1] == 'Check' else max(3, min(8, round(int(r[0])*.35*2)/2)); add.setdefault(at, []).append(dict(kind='turn', title='Quick check' if r[1] == 'Check' else r[1], items=[you(r[3]).rstrip('.')+('' if r[3].endswith('?') else '.')], fix=m, row=int(r[0]), sec=0, lecturer=r[2].rstrip('.'), note=f'What you do: {r[2].rstrip(".")}. What students do: {r[3].rstrip(".")}. Give them the time on the slide, walk around, then ask two students to share.'))
    out = []
    for i in range(len(S)+1):
        out += add.get(i, []); out += S[i:i+1]
    S[:] = out
    # 3. minutes, one class at a time
    def need(x):                                                              # (minutes, may be stretched)
        k = x['kind']
        if 'fix' in x: return x['fix'], 0
        if k == 'break': return 1, 0
        if k == 'case': return case, 0
        if k == 'activity': return float(x['mins'] or 12), 0
        if k in ('errors', 'terms'): return 2, 0
        if x['title'] in ('Class activity: answers', 'The case: look closely'): return 2, 0
        if k == 'home': return 1, 0
        if k == 'section': return .5, 0
        if k == 'table': return 1+.25*len(x['rows']), 1
        if k in ('steps', 'list'): return .7+.25*len(x['items']), 1
        if k == 'text': return .5+n(x['items'])/75, 1
        return (2.5 if k in ('fig', 'wide') else 2), 1
    quiz = .8*len(d['quiz']); cut = [0]+[i for i, x in enumerate(S) if x['kind'] == 'break']+[len(S)]; d['factor'] = []
    for q in range(len(cut)-1):
        a, b = cut[q], cut[q+1]
        base = mins[q]-(3 if q == 0 else 0)-(quiz+2 if b == len(S) else 0)
        def sums(): T = {i: need(S[i]) for i in range(a, b)}; return T, base-sum(t for t, s in T.values() if not s), sum(t for t, s in T.values() if s)
        T, free, want = sums()
        for x in [x for x in S[a:b] if x['kind'] == 'turn' and x['title'] != 'Quick check']*20:      # time to spare: students practise longer
            if free <= 1.7*want: break
            if x['fix'] < min(15, .7*x['row']): x['fix'] += .5; T, free, want = sums()
        def weight(x):                                                        # what must stay in class
            t = plainof(x) if x['kind'] in ('text', 'table', 'list', 'steps') else ''
            if x['kind'] not in ('text', 'table', 'list') or x.get('part') == 'Practice' or x.get('skill') or x.get('must') or x['kind'] != 'table' and URGENT.search(t) or re.search(r'emergency|danger|at once|call for help|never|fatal|critical', t, re.I): return 99
            return 4*bool(URGENT.search(x['title']+' '+t))+3*bool(re.search(r'warning|danger|emergency|normal|score|calculat|worked example|meaning', x['title']+' '+' '.join(x.get('head', [])), re.I))+2*bool(FORMULA.search(t))+2*(x['kind'] == 'table')+(x.get('k', 0) == 0)
        if mins[q] <= 60 and free < want:                                     # a short class: the class activity is done at home, with its answers in the notes
            for x in [x for x in S[a:b] if x['kind'] == 'activity' or x['title'] == 'Class activity: answers']: S.remove(x); b -= 1; cut[q+1:] = [c-1 for c in cut[q+1:]]; d['homework'] = 1
            T, free, want = sums()
        while free < want:                                                    # too full: the least important slide goes to home reading
            pick = [x for x in S[a:b] if weight(x) < 7]
            if not pick: break
            x = min(pick, key=lambda x: (weight(x), -need(x)[0])); leave(S, x); b -= 1; cut[q+1:] = [c-1 for c in cut[q+1:]]; T, free, want = sums()
        while mins[q] <= 60 and free < .9*want:                               # a short class keeps the main ideas; details stay in the notes, with a hint
            pick = [x for x in S[a:b] if x['kind'] in ('text', 'list', 'table', 'steps') and x.get('part') != 'Practice' and not x.get('must') and x['title'] not in ('Class activity: answers', 'The case: look closely')]
            if not pick: break
            x = min(pick, key=lambda x: (x['kind'] == 'steps', len(URGENT.findall(plainof(x))), -need(x)[0])); leave(S, x); b -= 1; cut[q+1:] = [c-1 for c in cut[q+1:]]; T, free, want = sums()
        f = free/want; d['factor'].append(round(f, 2)); assert f > .75, (d['code'], d['n'], 'class', q+1, 'has more slides than the time allows', f)
        M = {i: max(.5, round(t*(f if s else 1)*2)/2) for i, (t, s) in T.items()}; drift = round((free-sum(M[i] for i in T if T[i][1]))*2)/2; flex = sorted((i for i in T if T[i][1]), key=lambda i: -M[i])
        while flex and abs(drift) >= .5:                                      # rounding is given back to the longest slides
            for i in flex:
                if abs(drift) < .5: break
                if drift < 0 and M[i] <= .5: continue
                M[i] += .5 if drift > 0 else -.5; drift += -.5 if drift > 0 else .5
        for i in M: S[i]['min'] = M[i]
    number(S)
    home = {}
    for x in S:
        for h in x.get('hint', []): home.setdefault(x['sec'], []).append(h)
        if x.get('extra'): x['note'] += '\n\nOnly in the lecture notes:\n' + '\n'.join(f'{a}: {b}' for a, b in x['extra']) if x['kind'] != 'terms' else ''
        if x.get('demo'): x['note'] += '\n\nThe steps of this skill are shown in the demonstration class, at the start of the skills session.'
    sect = {x['sec']: x['title'] for x in S if x['kind'] == 'section'}
    for x in S:
        if x['kind'] == 'home':
            x['src'] = x['items']; x['items'] = [[f'Section {s}', sect[s] + (': ' + ', '.join(dict.fromkeys(q[0].lower()+q[1:] if q[1:2].islower() and "'s" not in q.split()[0] else q for q in hs if q != sect[s])) if any(q != sect[s] for q in hs) else '')] for s, hs in sorted(home.items())]
            if d.get('homework'): x['items'].append(['Class activity', 'solve it at home and compare with the answers in the notes'])
            x['note'] = 'Tell students to read these parts of the lecture notes before the next class, and the key terms.\n\nSources for this chapter:\n' + '\n'.join('- '+r for r in x['src'])
    if demo:
        t = 1; T = sum(1.5+.25*len(x.get('rows', x.get('items'))) for x in moved) or 1; tm = sum(int(r[0]) for r in demo); turn = max(4, round(tm*.3)); fr = tm-1-turn-1
        for x in moved: x['min'] = max(.5, round((1.5+.25*len(x.get('rows', x.get('items'))))/T*fr*2)/2)
        if moved: moved[-1]['min'] += fr-sum(x['min'] for x in moved)
        for x in moved: x['title'] = f'{x["part"]}: {x["title"].lower()}' if x['title'] in ('Procedure', 'Principles', 'Rules', 'Care', 'Action') else x['title']
        number(moved)
        d['demo'] = dict(rows=plan(demo), slides=moved, mins=tm, turn=turn, task=you(demo[-1][3]).rstrip('.')+'.', lecturer=demo[-1][2].rstrip('.')+'.'); assert moved and all(x['min'] >= .5 for x in moved), (d['code'], d['n'], 'demonstration', [(x['title'], x['min']) for x in moved])
    d['plan'] = plan(classes[0]); d['classes'] = len(classes); d['mins'] = mins; d['quizmin'] = quiz
def page(d):
    """The same deck as readable text for the website."""
    row = lambda r: '| ' + ' | '.join(r) + ' |'
    W = [f'## Chapter {d["n"]}. {d["title"]}', '', '#### Plan for this class', '', '| Minutes | Part | What you do |', '|---|---|---|'] + [row(r) for r in d['plan']] + ['']
    def tip(x): return [f'*More in your notes: section {x["sec"]}, {", ".join(x["hint"])}*', ''] if x.get('hint') and x.get('sec') else []
    dm = d.get('demo'); extra = [dict(kind='demo')]+dm['slides'] if dm else []
    for x in d['slides']+[None]+extra:
        if x is None: W += ['#### Check yourself', ''] + [y for i, (q, a) in enumerate(d['quiz'], 1) for y in (f'**{i}.** {q}', '', f'*Answer:* {a}', '')]; continue
        k = x['kind']
        if k == 'demo': W += [f'### Demonstration class: {dm["mins"]} minutes in the skills session', '', dm['lecturer'], '', '**Students:** '+dm['task'], '']; continue
        if k == 'turn': W += [f'### Your turn: {x["title"]}', '', x['items'][0], '', f'*{x["min"]:g} minutes*', '']; continue
        if k == 'rest': continue
        if k == 'break': W += [f'### {x["title"]}: plan for {x["mins"]} minutes', '', '| Minutes | Part | What you do |', '|---|---|---|'] + [row(r) for r in x['rows']] + ['']; continue
        if k == 'section': W += [f'### Section {x["sec"]}. {x["title"]}', '']; continue
        W += [f'#### {x["title"]}' + (f' ({x["k"]+1} of {x["of"]})' if x.get('of', 1) > 1 else ''), '']
        if k == 'case': W += [y for p in x['paras'] for y in (p, '')] + ([f'**Discuss:** {x["ask"]}', ''] if x['ask'] else [])
        elif k in ('points', 'fig', 'cards'): W += ([f'{{{{fig:{x["fig"]}}}}}', ''] if x['fig'] else []) + [f'- {"**"+i[0]+":** "+i[1] if len(i) > 1 else i[0]}' for i in x['items']] + [''] + [y for m in x['more'] for y in (f'> **Key point:** {m}', '')]
        elif k == 'wide': W += [f'{{{{fig:{x["fig"]}}}}}', '']
        elif k == 'text': W += [y for t in x['items'] for y in (t, '')]
        elif k == 'table': W += ([x['sub'], ''] if x.get('sub') else []) + [row(x['head']), row(['---']*len(x['head']))] + [row(r) for r in x['rows']] + ['']
        elif k == 'steps': W += ([x['sub'], ''] if x['sub'] else []) + [f'{i}. {t}' for i, t in enumerate(x['items'], x['first'])] + ['']
        elif k == 'list': W += ([x['sub'], ''] if x['sub'] else []) + [f'- {t}' for t in x['items']] + ['']
        elif k == 'errors': W += [f'- {t}' for t in x['items']] + ['']
        elif k == 'activity':
            W += ([f'**Time:** {x["mins"]} minutes', ''] if x['mins'] else []) + [t + '  ' for t in x['paras']] + ['']
            if x['table']: W += [row(x['table'][0]), row(['---']*len(x['table'][0]))] + [row(r) for r in x['table'][1]] + ['']
        elif k == 'home': W += [f'- **{a}:** {b}' for a, b in x['items']] + ['']
        elif k == 'terms': W += ['| Term | Meaning |', '|---|---|'] + [row(r) for r in x['rows']] + ['']
    return W
