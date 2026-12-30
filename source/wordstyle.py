"""One design for every Word document: title block, contents with page numbers, headers, tables and lists."""
import re, copy, shutil, subprocess, tempfile, pathlib
from PIL import ImageFont
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.oxml import OxmlElement as el
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
NAVY, INK, WIDE = '0B2A4D', '1B2A3A', 9638   # 17 cm between 2 cm margins on A4
COL = {'All course outlines': '1D5FAE', 'Nursing curriculum': '1D5FAE', 'Lecturer handbook': '4338B8', 'Clinical handbook': '0A6F86', 'Dose workbook': '8F4A0B', 'NUR101 Course outline': '1D5FAE', 'ANA101 Course outline': '1D5FAE', 'BIO101 Course outline': '1D5FAE', 'NUR101 Lecture notes': 'B93A12', 'NUR101 Skills laboratory manual': '0F766E', 'NUR101 Lesson plans': '6A35C9',
       'NUR101 Assignments': 'B3175A', 'Student handbook': '15773A', 'Lecturer guide': '4338B8', 'Clinical logbook': '0B7285', 'Preceptor guide': '86298C',
       'Emergency practice scenarios': 'B42323', 'Dose calculation workbook': '8F4A0B', 'Glossary': '05715A', 'Forms': '3F5873', 'NUR101 Question bank with answers': '0B2A4D',
       'Graduate profile': '1F7A4D', 'Assessment map': '7A3FA0', 'Assessment and grading policy': 'A3293D', 'Clinical handbook': '0A6F86', 'Laboratory equipment list': '80560A', 'Library and learning resources': '2B5BB5', 'Guide to adapting local courses': '9A5B00', 'Basic life support before the first placement': 'C0341D'}
GROUP = ('Nursing curriculum', 'Student handbook', 'Lecturer handbook', 'Clinical handbook')      # books with several parts
BREAK = {'All course outlines': '.', **{g: '.' for g in GROUP}, 'Dose workbook': '^(Six|Answers)', 'NUR101 Lecture notes': '.', 'NUR101 Lesson plans': '.', 'NUR101 Question bank with answers': '^Chapter', 'NUR101 Skills laboratory manual': '^(Laboratory rules|Session)',
         'NUR101 Assignments': '^(Assignment|Patient)', 'Assessment map': '^(2|3)\\.', 'Forms': '^Form', 'Clinical logbook': '^Part [234]', 'Dose calculation workbook': '^(Six|Answers)'}
for _c, _n in (('ANA101', 'laboratory manual'), ('ANA102', 'laboratory manual'), ('PAT201', 'laboratory manual'), ('PHA201', 'laboratory manual'), ('PHA202', 'laboratory manual'), ('BIO101', 'laboratory manual'), ('CHM101', 'laboratory manual'), ('NUR102', 'skills laboratory manual'), ('ICT100', 'computer laboratory manual')):
    for _k, _v in {'Lecture notes': '1F6F8B', _n.capitalize(): '0F766E', 'Lesson plans': '6A35C9', 'Assignments': 'B3175A', 'Question bank with answers': '0B2A4D'}.items(): COL[f'{_c} {_k}'] = _v
    BREAK.update({f'{_c} Lecture notes': '.', f'{_c} Lesson plans': '.', f'{_c} Question bank with answers': '^Chapter', f'{_c} {_n.capitalize()}': '^(Laboratory rules|Session|Practice material)', f'{_c} Assignments': '^Assignment'})
KIND = {'Course outline': '1D5FAE', 'Lecture notes': '1F6F8B', 'Lesson plans': '6A35C9', 'Assignments': 'B3175A', 'Question bank with answers': '0B2A4D', 'program': '1D5FAE'}
def colour(stem):      # any course or program that has no colour of its own gets the colour of its kind of document
    return COL.get(stem) or next((v for k, v in KIND.items() if stem.endswith(k)), '0F766E')
def breaks(stem):
    return BREAK.get(stem) or next((v for k, v in {'Lecture notes': '.', 'Lesson plans': '.', 'Question bank with answers': '^Chapter', 'manual': '^(Laboratory rules|Session)', 'Assignments': '^Assignment'}.items() if stem.endswith(k)), None)
BIG = ('Lecture notes', 'laboratory manual', 'Lesson plans', 'Question bank with answers')
def mk(tag, *kids, **a):
    e = el('w:' + tag)
    for k, v in a.items(): e.set(qn('w:' + k), str(v))
    for k in kids: e.append(k)
    return e
def tint(c, p): return ''.join(f'{round(255 - (255 - int(c[i:i+2], 16)) * p):02X}' for i in (0, 2, 4))
try: FONT = {b: ImageFont.truetype(f'/usr/share/fonts/truetype/crosextra/Carlito-{"Bold" if b else "Regular"}.ttf', 200) for b in (0, 1)}
except OSError: FONT = None
def wid(s, pt, b=0): return (FONT[b].getlength(s) / 200 if FONT else len(s) * .52) * pt * 20   # twentieths of a point

def style(d, name, size, color=INK, bold=None, before=0, after=6, line=1.12, italic=None, keep=None, align=None):
    s = next((x for x in d.styles if x.name.lower() == name.lower()), None)
    if s is None: return
    rp = s.element.get_or_add_rPr()
    for t in ('rFonts', 'color', 'sz', 'szCs'):
        for x in rp.findall(qn('w:' + t)): rp.remove(x)
    f = s.font; f.name = 'Calibri'; rp.find(qn('w:rFonts')).set(qn('w:cs'), 'Calibri'); rp.find(qn('w:rFonts')).set(qn('w:eastAsia'), 'Calibri')
    f.size = Pt(size); f.color.rgb = RGBColor.from_string(color); f.bold = bold; f.italic = italic
    if not hasattr(s, 'paragraph_format'): return s
    p = s.paragraph_format; p.space_before, p.space_after, p.line_spacing = Pt(before), Pt(after), line
    if keep is not None: p.keep_with_next = keep
    if align is not None: p.alignment = align
    p.widow_control = True
    return s

def field(p, code, val, **fmt):
    for kind in ('begin', 'code', 'separate', 'val', 'end'):
        r = p.add_run(val if kind == 'val' else '')
        for k, v in fmt.items(): setattr(r.font, k, v)
        if kind == 'code': i = mk('instrText'); i.text = f' {code} '; i.set(qn('xml:space'), 'preserve'); r._r.append(i)
        elif kind != 'val': r._r.append(mk('fldChar', fldCharType=kind))

def cells(t): return [[c.text.strip() for c in r.cells] for r in t.rows]
def table(t, acc, like):
    n = len(t.columns); mine = cells(t); rows = like; body = rows[1:]   # like: rows of all tables with this header, so their columns match
    pt = 10 if n < 7 else 9 if n < 10 else 8.5; pad = 170 if n < 7 else 120 if n < 10 else 90
    blank = [all(not r[j] for r in body) for j in range(n)]
    write = [blank[j] and bool(re.search('signat|comment|entry|example|working|language|action|facts|telephone|person|gap|date|completed|find|note|provision', rows[0][j], re.I)) for j in range(n)]
    while True:
        lo = [max(wid(w, pt, i == 0 or j == 0) for i, r in enumerate(rows) for w in (r[j].split() or [''])) + 2 * pad + 40 for j in range(n)]
        lo = [max(x, 620) for x in lo]
        if sum(lo) <= WIDE or pt <= 7.5: break
        pt -= .5
    pref = [max(lo[j], {'w': 2500 if re.search('working|language|entry|comment|facts', rows[0][j], re.I) else 1500}['w'] if write[j] else 0, max((lambda z: min(z, 5600) + max(0, z - 5600) * .6)(wid(r[j], pt, i == 0) + 2 * pad + 40) for i, r in enumerate(rows))) for j in range(n)]
    allblank = all(blank)
    if sum(lo) >= WIDE: w = [x * WIDE / sum(lo) for x in lo]
    elif sum(pref) >= WIDE: k = (WIDE - sum(lo)) / (sum(pref) - sum(lo)); w = [a + (b - a) * k for a, b in zip(lo, pref)]
    else:
        grow = [pref[j] if (pref[j] > 1900 or write[j]) else 0 for j in range(n)]
        big = [write[j] and bool(re.search('working|entry|facts|action|example|comment|language', rows[0][j], re.I)) for j in range(n)]
        if any(big): grow = [pref[j] if big[j] else 0 for j in range(n)]
        if allblank: grow = [pref[j] * (4 if re.search('comment|problem|site|improvement|goal|next|reason|topic', rows[0][j], re.I) else 1) for j in range(n)]
        if not any(grow): grow = pref
        w = [pref[j] + (WIDE - sum(pref)) * grow[j] / sum(grow) for j in range(n)]
    w = [int(x) for x in w]; w[-1] += WIDE - sum(w)
    rows = mine; body = rows[1:]
    old = t._tbl.tblPr; new = mk('tblPr'); st = old.find(qn('w:tblStyle'))
    if st is not None: new.append(copy.deepcopy(st))
    line = tint(acc, .32)
    new.append(mk('tblW', w=WIDE, type='dxa')); new.append(mk('tblInd', w=0, type='dxa'))
    new.append(mk('tblBorders', *[mk(s, val='single', sz=4, space=0, color=line) for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV')]))
    new.append(mk('tblLayout', type='fixed')); new.append(mk('tblCellMar', mk('top', w=55, type='dxa'), mk('left', w=pad, type='dxa'), mk('bottom', w=55, type='dxa'), mk('right', w=pad, type='dxa')))
    new.append(mk('tblLook', val='0020', firstRow=1, lastRow=0, firstColumn=0, lastColumn=0, noHBand=0, noVBand=1))
    t._tbl.replace(old, new); g = t._tbl.tblGrid
    for x in list(g): g.remove(x)
    for x in w: g.append(mk('gridCol', w=x))
    first = body and max(len(r[0]) for r in body) <= 44 and sum(len(r[0]) for r in body) / len(body) <= 26 and n > 1
    for i, r in enumerate(t.rows):
        tp = r._tr.get_or_add_trPr()
        for x in list(tp):
            if x.tag in (qn('w:cantSplit'), qn('w:tblHeader'), qn('w:trHeight')): tp.remove(x)
        tp.append(mk('cantSplit'))
        if i == 0: tp.append(mk('tblHeader'))
        else:
            h = 960 if re.search('working', ' '.join(rows[0]), re.I) else 440 if len(rows) > 20 else 500 if (any(write) or not any(rows[i])) else 420 if any(blank) else 0
            if h: tp.append(mk('trHeight', val=h, hRule='atLeast'))
        tot = i == len(rows) - 1 and rows[i][0].lower().startswith('total')
        fill = acc if i == 0 else tint(acc, .20) if tot else tint(acc, .06) if i % 2 == 0 else None
        for j, c in enumerate(r.cells):
            cp = c._tc.get_or_add_tcPr()
            for x in list(cp):
                if x.tag in (qn('w:tcW'), qn('w:shd'), qn('w:vAlign'), qn('w:tcBorders')): cp.remove(x)
            cp.insert(0, mk('tcW', w=w[j], type='dxa')); 
            if fill: cp.append(mk('shd', val='clear', color='auto', fill=fill))
            cp.append(mk('vAlign', val='top' if max(map(len, rows[i])) > 110 else 'center'))
            for p in c.paragraphs:
                f = p.paragraph_format; f.space_before = f.space_after = Pt(0); f.line_spacing = 1.05
                f.keep_with_next = True if i == 0 or (i < len(rows) - 1 and (len(rows) <= 8 or i == 1 or i == len(rows) - 2)) else None
                f.alignment = AL.CENTER if j and all(len(r2[j]) <= 6 for r2 in rows) else AL.LEFT
                for u in p.runs:
                    u.font.size = Pt(pt)
                    if i == 0: u.font.bold = True; u.font.color.rgb = RGBColor(255, 255, 255)
                    elif first and j == 0: u.font.bold = True; u.font.color.rgb = RGBColor.from_string(NAVY)
    nx = t._tbl.getnext()
    while nx is not None and nx.tag in (qn('w:bookmarkStart'), qn('w:bookmarkEnd')): nx = nx.getnext()
    if nx is not None and nx.tag == qn('w:p'):
        from docx.text.paragraph import Paragraph
        p = Paragraph(nx, t._parent)
        if not p.style.name.startswith('Heading'): p.paragraph_format.space_before = Pt(9)

def art(acc, out, h):
    """A shelf of books in the library colours. Original drawing."""
    import random; r = random.Random(acc); x, s = 0, ''
    pal = [acc, acc, 'FFD967', '2B7FD9', NAVY, 'FF7043', 'CFE6FF', tint(acc, .45)]; last = ''
    while x < 1700:
        c = r.choice([p for p in pal if p != last]); last = c; bw = r.choice([26, 34, 42, 54, 66]); bh = round(h * r.uniform(.52, .97)); bw = min(bw, 1700 - x)
        if bw < 14: break
        s += f'<rect x="{x}" y="{h-bh}" width="{bw-4}" height="{bh}" rx="3" fill="#{c}"/>'
        lt = '#fff' if c in (acc, NAVY, '2B7FD9') else f'#{NAVY}'
        if bw > 30:
            k = r.randrange(3)
            if k == 0: s += f'<rect x="{x}" y="{h-bh+18}" width="{bw-4}" height="6" fill="{lt}" opacity=".7"/><rect x="{x}" y="{h-30}" width="{bw-4}" height="6" fill="{lt}" opacity=".7"/>'
            if k == 1: s += f'<circle cx="{x+(bw-4)/2}" cy="{h-bh+28}" r="{(bw-4)/5}" fill="{lt}" opacity=".8"/>'
            if k == 2: s += f'<rect x="{x+(bw-4)/2-3}" y="{h-bh*.75}" width="6" height="{bh*.45}" rx="3" fill="{lt}" opacity=".7"/>'
        x += bw
    v = out.with_suffix('.svg'); v.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1700" height="{h+12}">{s}<rect y="{h}" width="1700" height="12" fill="#{NAVY}"/></svg>')
    subprocess.run(['rsvg-convert', v, '-o', out], check=True)

def dress(f, ver, pages=None):
    d = Document(f); stem = pathlib.Path(f).stem; acc = colour(stem); big = stem in GROUP or stem == 'All course outlines' or stem.endswith(BIG) or stem.endswith('Laboratory manual')
    lect = 'Question bank' in stem; body = d.element.body
    for n in ('Normal', 'Body Text', 'First Paragraph'): style(d, n, 11)
    style(d, 'Compact', 11, after=3); style(d, 'Image Caption', 9.5, '47607C', after=12, italic=True, align=AL.CENTER)
    style(d, 'Verbatim Char', 11, 'A3350B')            # formulas and web addresses: same letters as the text, so that table columns fit
    style(d, 'Heading 1', 21, acc, True, 20, 8, 1.0, keep=True); style(d, 'Heading 2', 15, NAVY, True, 16, 5, 1.0, keep=True)
    style(d, 'Heading 3', 12.5, acc, True, 12, 4, 1.0, keep=True); style(d, 'Heading 4', 11, NAVY, True, 10, 3, 1.0, keep=True)
    if (cf := style(d, 'Captioned Figure', 11, after=4, keep=True, align=AL.CENTER)) is not None: pass
    for bs in list(body.iter(qn('w:bookmarkStart'))):   # keep contents links inside their headings
        if not re.fullmatch(r'c\d+', bs.get(qn('w:name'))): continue
        be = next(x for x in body.iter(qn('w:bookmarkEnd')) if x.get(qn('w:id')) == bs.get(qn('w:id'))); h = bs.getnext()
        while h is not None and h.tag != qn('w:p'): h = h.getnext()
        if bs.getparent().tag == qn('w:p'): h = bs.getparent()
        (h.pPr.addnext(bs) if h.pPr is not None else h.insert(0, bs)); h.append(be)
    b = style(d, 'Block Text', 11, after=6)
    if b is not None:
        pp = b.element.get_or_add_pPr()
        for t in ('pBdr', 'shd', 'ind'):
            for x in pp.findall(qn('w:' + t)): pp.remove(x)
        b.paragraph_format.left_indent = b.paragraph_format.right_indent = Cm(.5)
        sp = pp.find(qn('w:spacing')); sp.addprevious(mk('pBdr', *[mk(s, val='single', sz=4, space=6, color=tint(acc, .1)) for s in ('top', 'left', 'bottom', 'right')])); sp.addprevious(mk('shd', val='clear', color='auto', fill=tint(acc, .1)))
    # page, header, footer
    s = d.sections[0]; s.page_width, s.page_height = Cm(21), Cm(29.7); s.left_margin = s.right_margin = Cm(2); s.top_margin, s.bottom_margin = Cm(2.3), Cm(2); s.header_distance = s.footer_distance = Cm(1)
    s.different_first_page_header_footer = True
    ps = d.paragraphs; get = lambda n: next((p for p in ps if p.style.name == n), None)
    title = get('Title').text; sub = get('Subtitle'); sub = sub.text if sub is not None else ''
    grey = RGBColor.from_string('47607C')
    def tabs(p): p.paragraph_format.tab_stops.add_tab_stop(Emu(WIDE * 635), 2)
    s.header.is_linked_to_previous = False; p = s.header.paragraphs[0]; tabs(p)
    r = p.add_run(title); r.font.size = Pt(9); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(acc)
    pp = p._p.get_or_add_pPr(); pp.insert(1 if pp.find(qn('w:pStyle')) is not None else 0, mk('pBdr', mk('bottom', val='single', sz=6, space=4, color=tint(acc, .4))))
    for ft in (s.footer, s.first_page_footer):
        ft.is_linked_to_previous = False; p = ft.paragraphs[0]; tabs(p)
        a = p.add_run(('Confidential. For lecturers only' if lect else 'Open Curriculum Library. ' + ver) + '\t'); p.add_run('Page ')
        field(p, 'PAGE', '1'); p.add_run(' of '); field(p, 'NUMPAGES', '1')
        for r in p.runs: r.font.size = Pt(9); r.font.color.rgb = grey
    # title block
    for n in ('Title', 'Subtitle', 'Author', 'Date'):
        for p in ps:
            if p.style.name == n: p._p.getparent().remove(p._p)
    top = d.add_table(1, 1); top.autofit = False; c = top.rows[0].cells[0]; tb = top._tbl; body.remove(tb); body.insert(0, tb)
    tp = tb.tblPr
    for x in list(tp): tp.remove(x)
    m = 420; tp.append(mk('tblW', w=WIDE, type='dxa')); tp.append(mk('tblInd', w=0, type='dxa')); tp.append(mk('tblLayout', type='fixed')); tp.append(mk('tblCellMar', mk('top', w=520 if big else 300, type='dxa'), mk('left', w=m, type='dxa'), mk('bottom', w=440 if big else 260, type='dxa'), mk('right', w=m, type='dxa')))
    tb.tblGrid[0].set(qn('w:w'), str(WIDE)); cp = c._tc.get_or_add_tcPr()
    for x in list(cp): cp.remove(x)
    cp.append(mk('tcW', w=WIDE, type='dxa')); cp.append(mk('shd', val='clear', color='auto', fill=acc))
    def ln(p, t, z, col, bold=False, after=4):
        p.style = d.styles['Normal']; r = p.add_run(t); r.font.size = Pt(z); r.font.bold = bold; r.font.color.rgb = RGBColor.from_string(col); p.paragraph_format.space_after = Pt(after); p.paragraph_format.line_spacing = 1.0; return p
    ln(c.paragraphs[0], 'Open Curriculum Library', 11, 'FFFFFF', True, 10 if big else 5)
    p = ln(c.add_paragraph(), title, 34 if big and len(title) < 25 else 27, 'FFFFFF', True, 6)
    if sub: ln(c.add_paragraph(), sub, 15, 'FFFFFF', after=6)
    ln(c.add_paragraph(), 'For lecturers only. ' + ver.split(' (')[0] if lect else ver, 10, 'FFFFFF', after=0)
    png = pathlib.Path(tempfile.mkdtemp()) / 'a.png'; art(acc, png, 300 if big else 130); ap = d.add_paragraph(); ap.add_run().add_picture(str(png), width=Cm(17))
    ap.paragraph_format.space_after = Pt(16); ap.paragraph_format.line_spacing = 1.0; ap.paragraph_format.space_before = Pt(6)
    dp = ap._p.find('.//' + qn('wp:docPr')); dp.set('descr', 'Decorative drawing of a shelf of books'); dp.set('id', '9001'); [dp.getparent().set(k, '0') for k in ('distT', 'distB', 'distL', 'distR')]; tb.addnext(ap._p)
    # contents
    entries = [p for p in d.paragraphs if p._p.find(qn('w:hyperlink')) is not None and re.fullmatch(r'c\d+', p._p.find(qn('w:hyperlink')).get(qn('w:anchor')) or '') and p.style.name != 'x']
    if entries:
        h = next(p for p in d.paragraphs if p.text == 'Contents'); h.paragraph_format.keep_with_next = True; h.paragraph_format.space_before = Pt(6)
        if stem in GROUP or stem == 'All course outlines': h.paragraph_format.page_break_before = True
        for r in h.runs: r.font.size = Pt(16); r.font.color.rgb = RGBColor.from_string(NAVY)
        short = all(len(p._p.find(qn('w:hyperlink')).findall('.//' + qn('w:t'))) and len(''.join(x.text for x in p._p.iter(qn('w:t')))) <= 2 for p in entries)
        if short:
            one = entries[0]
            pp = one._p.pPr; pp.remove(pp.numPr) if pp.numPr is not None else None
            for p in entries[1:]:
                one.add_run('   '); one._p.append(p._p.find(qn('w:hyperlink'))); p._p.getparent().remove(p._p)
        else:
            heads = []
            for k, p in enumerate(entries):
                pp = p._p.get_or_add_pPr()
                if pp.numPr is not None: pp.remove(pp.numPr)
                q = p.paragraph_format; q.left_indent = Cm(0); q.first_line_indent = Cm(0); q.space_after = Pt(0 if len(entries) > 30 else 4); q.line_spacing = 1.0
                q.tab_stops.add_tab_stop(Emu(WIDE * 635), 2, 1)
                if stem in GROUP:
                    if re.match(r'Start here|Part \d', p.text): q.space_before = Pt(7); heads.append(p)
                    else: q.left_indent = Cm(.6)
                a = p._p.find(qn('w:hyperlink')).get(qn('w:anchor')); p.add_run('\t'); field(p, f'PAGEREF {a} \\h', str(pages[k]) if pages else '1')
            entries[-1].paragraph_format.space_after = Pt(16)
        for p in entries[:1] if short else entries:
            for r in p._p.find(qn('w:hyperlink')).iter(qn('w:r')):
                rp = r.get_or_add_rPr()
                for x in list(rp): rp.remove(x)
                if not short and stem in GROUP and p in heads: rp.append(mk('b'))
                rp.append(mk('color', val=acc if not short and stem in GROUP and p in heads else NAVY))
            if short:
                for r in p._p.iter(qn('w:r')):
                    rp = r.get_or_add_rPr(); [rp.remove(x) for x in list(rp)]; rp.append(mk('b')); rp.append(mk('color', val=acc)); rp.append(mk('sz', val=26))
    # lists, checkboxes, keeping things together
    num = d.part.numbering_part.element
    for a in num.findall(qn('w:abstractNum')):
        for i, l in enumerate(a.findall(qn('w:lvl'))):
            fmt = l.find(qn('w:numFmt')).get(qn('w:val')); pp = l.find(qn('w:pPr'))
            if pp is None: continue
            for x in list(pp): pp.remove(x)
            left = 400 + 380 * i; pp.append(mk('ind', left=left, hanging=360))
            rp = l.find(qn('w:rPr')); rp = rp if rp is not None else mk('rPr')
            for x in list(rp): rp.remove(x)
            if fmt == 'bullet': l.find(qn('w:lvlText')).set(qn('w:val'), '•' if i % 2 == 0 else '–'); rp.append(mk('rFonts', ascii='Calibri', hAnsi='Calibri', cs='Calibri'))
            rp.append(mk('b')); rp.append(mk('color', val=acc)); l.append(rp)
    inlist = lambda p: p is not None and p.tag == qn('w:p') and p.pPr is not None and p.pPr.numPr is not None
    rx = re.compile(breaks(stem)) if breaks(stem) else None; first = True
    for p in d.paragraphs:
        n = p._p.getnext(); t = p.text
        if p._p.find('.//' + qn('w:br')) is not None and len(t) < 700: p.paragraph_format.keep_together = True
        if p.style.name == 'Heading 1' and rx and rx.search(t): p.paragraph_format.page_break_before = True
        if stem in GROUP and p.style.name == 'Heading 2' and re.match(r'(Form|Scenario) \d', t): p.paragraph_format.page_break_before = True
        if stem == 'Clinical handbook' and (p.style.name == 'Heading 3' and re.match(r'NUR\d{3}\. ', t) and 'NUR102' not in t or t.startswith('Evaluation form for')): p.paragraph_format.page_break_before = True
        if t[:1] in '☐☒' and t:
            pp = p._p.pPr
            if pp.numPr is not None: pp.remove(pp.numPr)
            p.paragraph_format.left_indent = Cm(.75); p.paragraph_format.first_line_indent = Cm(-.65); p.paragraph_format.space_after = Pt(4)
        elif not inlist(p._p) and n is not None and (inlist(n) or n.tag == qn('w:tbl') or (n.tag == qn('w:p') and n.style == 'BlockText')) and len(t) < 400 and not p.style.name.startswith('Heading') and p._p is not ap._p: p.paragraph_format.keep_with_next = True
        if lect and inlist(p._p) and inlist(n) and re.search(r'^[^:]{0,400}$', t) and p._p.pPr.numPr.numId.val == n.pPr.numPr.numId.val: p.paragraph_format.keep_with_next = True
        pv = p._p.getprevious(); nn = n.getnext() if n is not None else None
        if n is not None and n.tag == qn('w:p') and nn is not None and nn.tag == qn('w:tbl') and len(t) < 400: p.paragraph_format.keep_with_next = True
        if inlist(p._p) and inlist(n) and not inlist(pv): p.paragraph_format.keep_with_next = True
        if inlist(p._p) and not inlist(n) and p.style.name == 'Compact': p.paragraph_format.space_after = Pt(9)
    groups = {}
    for t in d.tables:
        if t._tbl is not tb: x = cells(t); groups.setdefault(tuple(x[0]), [x[0]]).extend(x[1:])
    for t in d.tables:
        if t._tbl is not tb: table(t, acc, groups[tuple(c.text.strip() for c in t.rows[0].cells)])
    # valid styles: replace the converter's table style and fix element order
    for st in d.styles.element.findall(qn('w:style')):
        if st.get(qn('w:type')) == 'table' and st.get(qn('w:styleId')) == 'Table':
            for x in list(st):
                if x.tag in (qn('w:tblStylePr'), qn('w:tcPr'), qn('w:trPr')): st.remove(x)
        for t in ('pPr', 'rPr', 'tblPr'):
            x = st.find(qn('w:' + t))
            if x is not None: st.remove(x); x.text = None; st.append(x)
        for x in st.iter(qn('w:rPr')): x.text = None
    # current Word mode, proofing language, file details
    for a in num.iter(qn('w:nsid')): a.set(qn('w:val'), a.get(qn('w:val')).zfill(8)[-8:])
    order = ['pStyle', 'keepNext', 'keepLines', 'pageBreakBefore', 'framePr', 'widowControl', 'numPr', 'suppressLineNumbers', 'pBdr', 'shd', 'tabs', 'suppressAutoHyphens', 'wordWrap', 'spacing', 'ind', 'contextualSpacing', 'jc', 'textAlignment', 'outlineLvl', 'rPr']
    for x in d.styles.element.iter():
        x.tail = None
        if len(x): x.text = None
        if x.tag == qn('w:pPr'): x[:] = sorted(x, key=lambda e: order.index(e.tag.split('}')[1]) if e.tag.split('}')[1] in order else 14)
    for x in body.iter(qn('w:pPr')): x[:] = sorted(x, key=lambda e: order.index(e.tag.split('}')[1]) if e.tag.split('}')[1] in order else 19)
    s.gutter = 0
    st = d.settings.element; keep = {x.tag.split('}')[1]: x for x in st}
    for x in list(st): st.remove(x)
    keep['compat'] = mk('compat', mk('compatSetting', name='compatibilityMode', uri='http://schemas.microsoft.com/office/word', val=15))
    for t in ('zoom', 'evenAndOddHeaders', 'defaultTabStop', 'characterSpacingControl', 'footnotePr', 'compat', 'themeFontLang', 'clrSchemeMapping', 'decimalSymbol', 'listSeparator'):
        if t in keep: st.append(keep[t])
    d.core_properties.title = title; d.core_properties.author = 'Open Curriculum Library'
    d.save(f); return len(entries) if entries and not short else 0

def dress_all(files, ver, soffice=None):
    """Two passes: LibreOffice gives the page numbers for the contents list."""
    out = {}
    for f in files:
        raw = pathlib.Path(f).read_bytes(); n = dress(f, ver)
        if not (n and soffice): continue
        tmp = tempfile.mkdtemp(); subprocess.run([*soffice, '--headless', '--convert-to', 'pdf', '--outdir', tmp, str(f)], check=True, capture_output=True)
        t = subprocess.run(['pdftotext', '-layout', f'{tmp}/{pathlib.Path(f).stem}.pdf', '-'], capture_output=True, text=True).stdout
        pg = [int(x) for x in re.findall(r'\.{4,}\s*(\d+)\s*$', t, flags=re.M)][:n]
        assert len(pg) == n and pg == sorted(pg), (f, n, pg)
        pathlib.Path(f).write_bytes(raw); dress(f, ver, pg); out[pathlib.Path(f).stem] = pg
        shutil.rmtree(tmp)
    return out
