"""Original diagrams for NUR204 Community Health Nursing I. Loaded by figures.py. Each chapter runs in its own function, so that its helper names do not change those of other courses."""

# Chapter 1
def _cm01():
    # NUR204 chapter 1: primary health care
    def _cm01():
        def bx(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'): return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)

        # timeline from Alma-Ata to the operational framework
        b = T(400, 30, 'Primary health care: from Alma-Ata to Astana', 21, 700)
        b += L(40, 200, 770, 200, c=NAVY, w=5, arr=True)
        ev = [(1978, 'Alma-Ata|Health for All|by 2000', HOT), (1979, 'Selective PHC|GOBI: a few|cheap actions', SUN),
              (1987, 'Bamako|Initiative:|health committees', MINT), (2015, 'SDG target 3.8:|universal|health coverage', SKY),
              (2018, 'Astana:|PHC renewed,|3 components', HOT), (2020, 'Operational|framework:|14 levers', MINT)]
        for i, (yr, s, f) in enumerate(ev):
            x = 85 + i*125; up = i % 2 == 0
            b += O(x, 200, 13, f, INK, 2) + T(x, 200 + (-32 if up else 34), str(yr), 18, 700, NAVY)
            y = 58 if up else 250
            b += L(x, 187 if up else 213, x, y+92 if up else y, c='#9fb3c8', w=2)
            b += B(x-60, y, 120, 92, '#fff', 10, f, 3) + T(x, y+46, s, 15, 600)
        b += B(110, 366, 580, 40, SOFT, 10) + T(400, 386, 'Health for All was not reached by 2000, but the ideas live on', 16, 600)
        save('cm01-timeline', 1, 'Primary health care from Alma-Ata to Astana', 'A timeline: 1978 Alma-Ata, Health for All by 2000; 1979 selective primary health care and GOBI; 1987 Bamako Initiative with health committees; 2015 SDG target 3.8 on universal health coverage; 2018 Astana renews primary health care with three components; 2020 operational framework with 14 levers.', b, 420)

        # the three dimensions of universal health coverage, as a box inside a box
        b = T(400, 30, 'Three ways to move towards universal health coverage', 21, 700)
        X0, Y0, W, H, DX, DY = 120, 400, 300, 230, 120, -90  # front bottom-left corner, size and depth
        def face(pts, f, s=INK, sw=2, op=1):
            d = 'M' + 'L'.join(f'{a:.0f} {c:.0f}' for a, c in pts) + 'Z'
            return f'<path d="{d}" fill="{f}" fill-opacity="{op}" stroke="{s}" stroke-width="{sw}"/>'
        # outer box: all people, all services, all costs
        b += face([(X0+DX, Y0+DY-H), (X0+DX+W, Y0+DY-H), (X0+DX+W, Y0+DY), (X0+DX, Y0+DY)], '#f4f8fd', '#9fb3c8', 2)
        b += face([(X0, Y0-H), (X0+DX, Y0+DY-H), (X0+DX+W, Y0+DY-H), (X0+W, Y0-H)], '#f4f8fd', '#9fb3c8', 2)
        b += face([(X0+W, Y0), (X0+W+DX, Y0+DY), (X0+W+DX, Y0+DY-H), (X0+W, Y0-H)], '#f4f8fd', '#9fb3c8', 2)
        # inner box: what is covered now
        w, h, k = 170, 120, .55
        dx, dy = DX*k, DY*k
        b += face([(X0, Y0-h), (X0+dx, Y0+dy-h), (X0+dx+w, Y0+dy-h), (X0+w, Y0-h)], '#9bd3bd')
        b += face([(X0+w, Y0), (X0+w+dx, Y0+dy), (X0+w+dx, Y0+dy-h), (X0+w, Y0-h)], '#7cc3a8')
        b += face([(X0, Y0), (X0+w, Y0), (X0+w, Y0-h), (X0, Y0-h)], MINT)
        b += T(X0+w/2, Y0-h/2, 'Covered|now', 17, 700)
        b += face([(X0, Y0), (X0+W, Y0), (X0+W, Y0-H), (X0, Y0-H)], 'none', NAVY, 2)
        # arrows on the three dimensions
        b += L(X0+w+10, Y0+24, X0+W, Y0+24, c=HOT, w=4, arr=True) + T(X0+W/2+30, Y0+48, 'Who is covered?', 16, 700, '#b53c12')
        b += L(X0-22, Y0-h-6, X0-22, Y0-H, c=HOT, w=4, arr=True) + T(10, Y0-H+70, 'How much|of the|cost?', 16, 700, '#b53c12', 'start')
        b += L(X0+W+16, Y0-H-10, X0+W+DX-6, Y0+DY-H-10, c=HOT, w=4, arr=True) + T(X0+W+DX-30, Y0+DY-H-28, 'Which services?', 16, 700, '#b53c12')
        # meaning on the right
        rx = 590
        b += B(rx, 150, 200, 72, '#fff', 10, HOT, 2) + T(rx+100, 186, 'Who: add people|who are left out', 15, 600)
        b += B(rx, 236, 200, 72, '#fff', 10, HOT, 2) + T(rx+100, 272, 'Which: add services|to the package', 15, 600)
        b += B(rx, 322, 200, 72, '#fff', 10, HOT, 2) + T(rx+100, 358, 'Cost: families pay|less from their pocket', 15, 600)
        save('cm01-uhc', 1, 'The three dimensions of universal health coverage', 'A small green box inside a large box. The small box is what is covered now. Arrows show three ways to fill the large box: cover more people, cover more services, and cover more of the cost so that families pay less from their own pocket.', b, 470)

        # levels of care with referral up and counter-referral down
        b = T(400, 30, 'Referral goes up, counter-referral comes back', 21, 700)
        lv = [('Referral hospital', 'specialists, intensive care', 240, SKY), ('First-level hospital', 'surgery, caesarean, blood', 320, '#7fb3ea'),
              ('Health centre', 'nurses, midwives', 400, SOFT), ('Community', 'health workers, families', 480, MINT)]
        for i, (s, e, w, f) in enumerate(lv):
            y = 62 + i*82
            b += B(400-w/2, y, w, 64, f, 10, INK, 2) + T(400, y+22, s, 17, 700) + T(400, y+46, e, 15, 400)
        b += L(110, 360, 110, 80, c=HOT, w=6, arr=True) + T(30, 400, 'Referral:', 16, 700, '#b53c12', 'start') + T(30, 426, 'note, call, transport', 15, 600, INK, 'start')
        b += L(690, 80, 690, 360, c='#2fa36b', w=6, arr=True) + T(770, 400, 'Counter-referral:', 16, 700, '#1d7a4c', 'end') + T(770, 426, 'found, done, care at home', 15, 600, INK, 'end')
        b += T(400, 412, 'Most care is given close to home', 16, 700, NAVY)
        save('cm01-referral', 1, 'Referral and counter-referral', 'Four levels of care from the community at the bottom to the referral hospital at the top. An arrow up on the left is referral with a note, a call and transport. An arrow down on the right is counter-referral with what was found, what was done and the care needed at home. Most care is given close to home.', b, 450)

    _cm01()
_cm01()

# Chapter 2
def _cm02():
    # NUR204 chapter 2: community health nursing
    def _cm02():
        # three levels of action, for one problem: diarrhoea in one street
        b = T(400, 30, 'One problem, three levels of action', 21, 700)
        cx, cy = 230, 250
        b += O(cx, cy, 190, SOFT, NAVY, 2) + O(cx, cy, 128, MINT, NAVY, 2) + O(cx, cy, 64, SUN, NAVY, 2)
        b += T(cx, cy, 'Individual|and family', 15, 700)
        b += T(cx, cy-96, 'Community', 16, 700)
        b += T(cx, cy-158, 'Systems', 16, 700)
        rows = [(120, 'Systems', 'The health committee and the town|office repair the open drain', SOFT),
                (230, 'Community', 'A talk for everyone at the|landing place; a screening day', MINT),
                (340, 'Individual and family', 'Treat the child; teach the family|oral rehydration at home', SUN)]
        for y, h, s, f in rows:
            b += B(450, y-44, 330, 88, f, 10, NAVY, 2) + T(615, y-22, h, 16, 700) + T(615, y+12, s, 15, 400)
        b += L(cx+150, 122, 446, 120, c=NAVY, w=2) + L(cx+100, 205, 446, 228, c=NAVY, w=2) + L(cx+50, 280, 446, 338, c=NAVY, w=2)
        b += T(400, 470, 'Three children with diarrhoea in one street', 16, 600, NAVY)
        save('cm02-levels', 2, 'One problem, three levels of action', 'Three circles inside each other: individual and family in the middle, community around it, systems outside. For three children with diarrhoea in one street: treat the child and teach the family; give a talk for everyone at the landing place; the health committee and town office repair the open drain.', b, 490)

        # ethical entry: before, at the door, inside, after
        b = T(400, 30, 'Entering a community: the nurse is a guest', 21, 700)
        cols = [('Before', HOT, ['Read records,|ask the CHW', 'Tell your|supervisor', 'Meet leaders and|women\'s groups', 'Agree a time|that fits work']),
                ('At the door', SUN, ['Greet; say who|you are', 'Say what you can|and cannot do', 'Ask each person\'s|consent']),
                ('Inside', MINT, ['Listen first', 'Keep each family|private', 'No photographs|without consent', 'No promises,|no gifts']),
                ('After', SKY, ['Record what|was agreed', 'Report the|same day', 'Come back on|the promised day'])]
        for i, (h, f, items) in enumerate(cols):
            x = 18 + i*196
            b += B(x, 54, 172, 46, f, 10) + T(x+86, 77, h, 17, 700, '#fff' if f in (HOT, SKY) else INK)
            for j, s in enumerate(items):
                y = 114 + j*74
                b += B(x, y, 172, 62, '#fff', 10, f, 2) + T(x+86, y+31, s, 15, 600)
            if i < 3: b += L(x+176, 77, x+192, 77, c=NAVY, w=3, arr=True)
        b += B(110, 420, 580, 44, SOFT, 10) + T(400, 442, 'A leader\'s yes opens the door; each person still decides', 16, 700)
        save('cm02-entry', 2, 'Entering a community ethically', 'Four columns. Before: read records and ask the community health worker, tell your supervisor, meet leaders and women\'s groups, agree a time that fits work. At the door: greet and say who you are, say what you can and cannot do, ask each person\'s consent. Inside: listen first, keep each family private, no photographs without consent, no promises or gifts. After: record what was agreed, report the same day, come back on the promised day. A leader\'s yes opens the door; each person still decides.', b, 480)

    _cm02()
_cm02()

# Chapter 3
def _cm03():
    # NUR204 chapter 3: community assessment
    def _cm03():
        import math
        # eight areas of community life around the people
        b = T(400, 30, 'Eight areas of a community assessment', 21, 700)
        cx, cy, RX, RY = 400, 262, 290, 170
        areas = [('People', SUN), ('Place and|environment', MINT), ('Housing and|sanitation', SOFT), ('Livelihood|and money', SUN),
                 ('Health and|social services', MINT), ('Education and|communication', SOFT), ('Leadership|and safety', SUN), ('Beliefs and|practices', MINT)]
        for i, (s, f) in enumerate(areas):
            a = -math.pi/2 + i*2*math.pi/8
            x, y = cx + RX*math.cos(a), cy + RY*math.sin(a)
            b += L(cx + 70*math.cos(a), cy + 70*math.sin(a), x, y, c='#9fb3c8', w=3)
            b += B(x-76, y-32, 152, 64, f, 12, NAVY, 2) + T(x, y, s, 15, 700)
        b += O(cx, cy, 70, NAVY) + T(cx, cy, 'Strengths|and problems|in each', 15, 700, '#fff')
        b += T(400, 490, 'Ask the community about each area, and look for what works as well as what is missing', 15, 600, NAVY)
        save('cm03-areas', 3, 'Eight areas of a community assessment', 'Eight boxes around a circle: people; place and environment; housing and sanitation; livelihood and money; health and social services; education and communication; leadership and safety; beliefs and practices. In the middle: strengths and problems in each.', b, 512)

        # a transect walk drawn as zones along one line
        b = T(400, 30, 'A transect walk: one line, many zones', 21, 700)
        zones = [('Main road', '#d9d9d9'), ('Houses', SUN), ('Market', '#f6c39a'), ('Water kiosk', '#bfe0f7'), ('River path', MINT)]
        w = 150
        for i, (s, f) in enumerate(zones):
            x = 25 + i*w
            b += B(x, 60, w-6, 56, f, 8, NAVY, 2) + T(x+(w-6)/2, 88, s, 16, 700)
        b += L(30, 140, 770, 140, c=HOT, w=4, arr=True, dash='10 8') + T(30, 160, 'The walk, with two guides', 15, 600, '#b53c12', 'start')
        rows = [('Seen', ['Busy, no|footpath', 'Crowded;|few latrines', 'Food, phones,|pharmacy', 'Clean taps;|queue at 7', 'Floods in|rainy months']),
                ('Strength', ['Buses to|the town', 'Neighbours|help', 'Busy on|Fridays', 'Run by the|savings group', 'Fields and|fish']),
                ('Risk', ['Crashes|with children', 'Rubbish|in the lane', 'No|handwashing', 'Cost for the|poorest', 'Cut off from|health centre'])]
        cols = ['#fff', '#e5f5ee', '#fde3de']
        for r, (h, items) in enumerate(rows):
            y = 184 + r*86
            for i, s in enumerate(items):
                x = 25 + i*w
                b += B(x, y, w-6, 74, cols[r], 8, '#9fb3c8', 2) + T(x+(w-6)/2, y+37, s, 15, 600)
        b += B(25, 444, 244, 34, '#fff', 8, '#9fb3c8', 2) + T(147, 461, 'Row 1: what we saw', 15, 600)
        b += B(277, 444, 244, 34, '#e5f5ee', 8, '#9fb3c8', 2) + T(399, 461, 'Row 2: strengths', 15, 600)
        b += B(529, 444, 244, 34, '#fde3de', 8, '#9fb3c8', 2) + T(651, 461, 'Row 3: risks', 15, 600)
        save('cm03-transect', 3, 'A transect walk', 'Five zones along one walk with two guides: main road, houses, market, water kiosk and river path. For each zone three rows: what was seen, a strength and a risk. For example the water kiosk has clean taps and a queue at 7, is run by the savings group, and may cost too much for the poorest; the river path floods in the rainy months and cuts people off from the health centre.', b, 492)

    _cm03()
_cm03()

# Chapter 4
def _cm04():
    # NUR204 chapter 4: community diagnosis and planning
    def _cm04():
        import math
        def cm4box(x, y, w, h, s, f, z=16, k=700, c=INK):
            return B(x, y, w, h, f, 12) + T(x+w/2, y+h/2, s, z, k, c)

        # planning cycle with the community in the centre
        b = T(400, 28, 'From assessment to action, with the community', 21, 700)
        cx, cy, rx, ry = 400, 268, 292, 180
        steps = [('Assess|(chapter 3)', SOFT), ('Diagnose|problems and strengths', SOFT), ('Set priorities|together', SUN),
                 ('Write SMART|objectives', SOFT), ('Make the|action plan', SOFT), ('Act and|monitor', MINT), ('Evaluate|(chapter 6)', SOFT)]
        n = len(steps); w, h = 196, 58
        ang = lambda i: -math.pi/2 + i*2*math.pi/n
        pts = [(cx + rx*math.cos(ang(i)), cy + ry*math.sin(ang(i))) for i in range(n)]
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#7d93ad" stroke-width="3"/>'
        for i in range(n):
            m = ang(i) + math.pi/n
            p1 = (cx + rx*math.cos(m-0.05), cy + ry*math.sin(m-0.05)); p2 = (cx + rx*math.cos(m+0.05), cy + ry*math.sin(m+0.05))
            b += L(p1[0], p1[1], p2[0], p2[1], c='#7d93ad', w=4, arr=True)
        for (x, y), (s, f) in zip(pts, steps):
            b += cm4box(x-w/2, y-h/2, w, h, s, f, 15.5)
        b += O(cx, cy, 86, NAVY) + T(cx, cy, 'Community|members decide|at every step', 16, 700, '#fff')
        save('cm04-cycle', 4, 'From assessment to action, with the community', 'A cycle of seven steps around a centre that reads "community members decide at every step": assess (chapter 3), diagnose problems and strengths, set priorities together, write SMART objectives, make the action plan, act and monitor, and evaluate (chapter 6), which leads back to assessment.', b, 470)

        # Arnstein's ladder of participation
        b = T(400, 28, "Arnstein's ladder of participation (1969)", 21, 700)
        rungs = ['1  Manipulation', '2  Therapy', '3  Informing', '4  Consultation', '5  Placation', '6  Partnership', '7  Delegated power', '8  Citizen control']
        cols = ['#fde3de', '#fde3de', '#fff1c2', '#fff1c2', '#fff1c2', MINT, MINT, MINT]
        x0, yb, rh = 150, 452, 48
        b += L(x0-14, yb+6, x0-14, yb-8*rh-4, c='#8a5a35', w=8) + L(x0+314, yb+6, x0+314, yb-8*rh-4, c='#8a5a35', w=8)
        for i, (s, f) in enumerate(zip(rungs, cols)):
            y = yb - (i+1)*rh
            b += B(x0, y+5, 300, rh-10, f, 8, '#8a5a35', 2) + T(x0+18, y+rh/2, s, 16, 700, INK, 'start')
        groups = [(0, 2, 'Non-participation', 'Power holders decide;|people are "fixed"', '#8a1c0c'),
                  (2, 5, 'Tokenism', 'People are heard,|but cannot decide', '#7a5a00'),
                  (5, 8, 'Citizen power', 'People share or|hold the decision', '#14532d')]
        for lo, hi, g, s, c in groups:
            y1, y2 = yb - lo*rh - 4, yb - hi*rh + 4
            b += L(486, y1, 500, y1, 500, y2, 486, y2, c=c, w=3)
            b += T(516, (y1+y2)/2 - 16, g, 17, 700, c, 'start') + T(516, (y1+y2)/2 + 16, s, 15, 400, INK, 'start')
        b += L(112, yb-10, 112, yb-8*rh+10, c=NAVY, w=4, arr=True) + T(62, yb-4*rh, 'More|power', 15, 700, NAVY)
        save('cm04-ladder', 4, "Arnstein's ladder of participation", "A ladder with eight rungs from bottom to top: manipulation and therapy (non-participation, power holders decide), informing, consultation and placation (tokenism, people are heard but cannot decide), and partnership, delegated power and citizen control (citizen power, people share or hold the decision). An arrow shows power rising up the ladder.", b, 480)
    _cm04()
_cm04()

# Chapter 5
def _cm05():
    # NUR204 chapter 5: family health and home visits
    def _cm05():
        import math
        def cm5sq(x, y, s=44, dead=False, f='#fff'):
            g = B(x-s/2, y-s/2, s, s, f, 2, NAVY, 3)
            if dead: g += L(x-s/2, y-s/2, x+s/2, y+s/2, c=NAVY, w=3) + L(x+s/2, y-s/2, x-s/2, y+s/2, c=NAVY, w=3)
            return g
        def cm5ci(x, y, r=23, f='#fff'): return O(x, y, r, f, NAVY, 3)

        # genogram of the Odhiambo household
        b = T(400, 26, 'Genogram of the Odhiambo household', 21, 700)
        b += P('M430 52H660V352H210V262H430Z', 'none').replace('fill="none"', 'fill="none" stroke="#2b7fd9" stroke-width="3" stroke-dasharray="8 7"')
        b += L(322, 100, 478, 100) + L(400, 100, 400, 150, 330, 150, 330, 178)
        b += cm5sq(300, 100, dead=True) + T(300, 142, 'died 2019', 15, 600, INK)
        b += cm5ci(500, 100, f=SUN) + T(540, 92, 'Nasra, 68', 16, 700, INK, 'start') + T(540, 116, 'diabetes, foot wound', 15, 400, INK, 'start')
        b += L(352, 200, 478, 200)
        b += cm5sq(330, 200, dead=True) + T(330, 240, 'son, died 2023', 15, 600, INK)
        b += cm5ci(500, 200, f=SUN) + T(540, 200, 'Rehema, 31', 16, 700, INK, 'start')
        b += L(415, 200, 415, 262) + L(300, 262, 540, 262) + L(300, 262, 300, 282) + L(415, 262, 415, 282) + L(540, 262, 540, 282)
        b += cm5ci(300, 305, f=MINT) + T(300, 305, '12', 15, 700) + cm5sq(415, 305, f=MINT) + T(415, 305, '10', 15, 700)
        b += cm5ci(540, 305, f=MINT) + T(540, 305, '4|mo', 14.5, 700) + T(580, 305, 'missed|vaccine', 15, 600, '#8a1c0c', 'start')
        b += B(20, 370, 760, 48, SOFT, 10)
        b += cm5sq(52, 394, 26) + T(74, 394, 'male', 15, 600, INK, 'start') + cm5ci(150, 394, 13) + T(172, 394, 'female', 15, 600, INK, 'start')
        b += cm5sq(262, 394, 26, dead=True) + T(284, 394, 'died', 15, 600, INK, 'start') + L(350, 394, 400, 394) + T(408, 394, 'union', 15, 600, INK, 'start')
        b += L(480, 394, 530, 394, c=SKY, w=3, dash='8 7') + T(538, 394, 'lives in this household', 15, 600, INK, 'start')
        save('cm05-genogram', 5, 'Genogram of the Odhiambo household', 'Three generations. The grandfather (died 2019) and Nasra, 68, with diabetes and a foot wound. Their son (died 2023) and his wife Rehema, 31. Their three children: a girl of 12, a boy of 10 and a baby girl of 4 months who missed a vaccine. A dashed line surrounds the living members, who share one household. A key shows the symbols for male, female, died, union and household.', b, 432)

        # ecomap
        b = T(400, 26, 'Ecomap: the family and the world around it', 21, 700)
        cx, cy = 400, 246
        b += O(cx, cy, 78, NAVY) + T(cx, cy, 'Odhiambo|household|(5 people)', 16, 700, '#fff')
        sats = [('Health|centre', 'weak', 0), ('Place of|worship', 'strong', 52), ('Women\'s|group', 'strong', 102), ('School', 'strong', 154),
                ('Brother|in town', 'stress', 206), ('Neighbours', 'normal', 258), ('CHW', 'strong', 308)]
        for s, kind, a in sats:
            a = math.radians(a - 90 + 0.0)
            sx, sy = cx + 268*math.cos(a), cy + 164*math.sin(a)
            ux, uy = math.cos(a), math.sin(a)
            dx, dy = sx - cx, sy - cy; d = math.hypot(dx, dy); ux, uy = dx/d, dy/d
            x1, y1 = cx + ux*82, cy + uy*82; x2, y2 = sx - ux*62, sy - uy*44
            if kind == 'strong': b += L(x1, y1, x2, y2, c=INK, w=8)
            elif kind == 'weak': b += L(x1, y1, x2, y2, c=INK, w=3, dash='4 8')
            elif kind == 'normal': b += L(x1, y1, x2, y2, c=INK, w=3)
            else:
                n = 10; px, py = -uy, ux; pts = []
                for i in range(n+1):
                    t = i/n; o = (8 if i % 2 else -8) if 0 < i < n else 0
                    pts += [x1 + (x2-x1)*t + px*o, y1 + (y2-y1)*t + py*o]
                b += L(*pts, c=HOT, w=3)
            f = {'strong': MINT, 'weak': '#fde3de', 'stress': '#ffe2d2', 'normal': SOFT}[kind]
            b += B(sx-62, sy-34, 124, 68, f, 34) + T(sx, sy, s, 15.5, 700)
        b += T(414, 140, 'bus fare', 15, 600, '#8a1c0c', 'start')
        b += B(20, 432, 760, 44, SOFT, 10)
        b += L(40, 454, 90, 454, c=INK, w=8) + T(98, 454, 'strong', 15, 600, INK, 'start')
        b += L(186, 454, 236, 454, c=INK, w=3) + T(244, 454, 'ordinary', 15, 600, INK, 'start')
        b += L(338, 454, 388, 454, c=INK, w=3, dash='4 8') + T(396, 454, 'weak', 15, 600, INK, 'start')
        b += L(470, 454, 480, 446, 490, 462, 500, 446, 510, 462, 520, 454, c=HOT, w=3) + T(530, 454, 'stress or conflict', 15, 600, INK, 'start')
        save('cm05-ecomap', 5, 'Ecomap: the family and the world around it', 'The Odhiambo household in a central circle, with seven links. Strong thick lines to the women\'s group, the place of worship, the community health worker and the school; an ordinary line to the neighbours; a weak dotted line to the health centre, marked "bus fare"; and a zigzag line of stress to a brother in town. A key explains the four kinds of line.', b, 490)

        # five phases of a home visit
        b = T(400, 26, 'Five phases of a home visit', 21, 700)
        ph = [('Before', SOFT, 'Purpose|Records|Appointment|Bag check|Tell supervisor'),
              ('Entry', SUN, 'Greet|Ask to enter|Follow customs|Consent'),
              ('During', MINT, 'Their questions|Assess, care|Teach-back|Adult interpreter'),
              ('Closing', SUN, 'Summarise|Fix day and time|Danger signs'),
              ('After', SOFT, 'Clean hands, bag|Record same day|Refer, report|Follow up')]
        for i, (h, f, s) in enumerate(ph):
            x = 16 + i*156
            b += P(f'M{x} 56H{x+136}L{x+152} 84L{x+136} 112H{x}L{x+16} 84Z', NAVY if i != 2 else '#14532d') + T(x+76, 84, h, 18, 700, '#fff')
            b += B(x+4, 126, 140, 196, f, 10) + T(x+74, 224, s, 15, 600, INK, lh=1.5)
        b += B(16, 338, 768, 44, '#fde3de', 10) + T(400, 360, 'Any phase: if you feel unsafe, leave politely and tell your supervisor', 16, 700, '#8a1c0c')
        save('cm05-visit', 5, 'Five phases of a home visit', 'Five arrows in a row. Before: purpose, records, appointment, bag check, tell supervisor. Entry: greet, ask to enter, follow customs, consent. During: their questions, assess and care, teach-back, adult interpreter. Closing: summarise, fix a day and time, danger signs. After: clean hands and bag, record the same day, refer and report, follow up. In any phase, if you feel unsafe, leave politely and tell your supervisor.', b, 396)
    _cm05()
_cm05()

# Chapter 6
def _cm06():
    # NUR204 chapter 6: health education
    def _cm06():
        def cm6box(x, y, w, h, s, f, z=16, k=700, c=INK):
            return B(x, y, w, h, f, 12) + T(x+w/2, y+h/2, s, z, k, c)

        # pre-testing loop
        b = T(400, 28, 'Pre-test before you use a picture or message', 21, 700)
        b += cm6box(30, 64, 200, 84, 'Make a draft|picture, poster|or song', SOFT)
        b += cm6box(300, 64, 200, 84, 'Check the facts|with your|supervisor', SOFT)
        b += cm6box(570, 64, 200, 84, 'Show it to a few|people of the|audience', SUN)
        b += L(232, 106, 296, 106, w=3, arr=True) + L(502, 106, 566, 106, w=3, arr=True)
        b += L(670, 150, 670, 186, w=3, arr=True)
        b += B(430, 190, 350, 214, '#fff', 12, NAVY, 2) + T(605, 214, 'Ask, without explaining first', 16, 700, NAVY)
        qs = ['Attraction: would you look at it?', 'Understanding: what does it tell you?', 'Acceptance: anything wrong or rude?', 'Relevance: is it about people like you?', 'Call to action: what will you do?']
        for i, q in enumerate(qs): b += T(448, 248+i*34, q, 15, 600, INK, 'start')
        b += L(430, 300, 300, 300, w=3, arr=True)
        b += cm6box(70, 252, 226, 96, 'Most understood|as you meant?', '#fde3de')
        b += L(183, 250, 183, 196, 130, 196, 130, 152, w=3, arr=True) + T(196, 214, 'No: change it,|test again', 15, 700, '#8a1c0c', 'start')
        b += L(183, 350, 183, 392, w=3, arr=True) + T(196, 372, 'Yes', 15, 700, '#14532d', 'start')
        b += cm6box(70, 396, 226, 52, 'Use it, and talk about it', MINT)
        save('cm06-pretest', 6, 'Pre-test before you use a picture or message', 'Make a draft picture, poster or song; check the facts with your supervisor; show it to a few people of the audience and ask, without explaining first, about attraction, understanding, acceptance, relevance and call to action. If most did not understand it as you meant, change it and test again. If they did, use it and talk about it.', b, 464)

        # three levels of evaluation
        b = T(400, 28, 'Three levels of evaluating health education', 21, 700)
        lv = [('Process', 'Was it done as planned, and for whom?', 'Who came, by group; time; what people said', SOFT, 0),
              ('Short-term', 'Did people learn the skill?', 'Before-and-after questions; return demonstration', SUN, 1),
              ('Longer-term', 'Did people act, and did health change?', 'Home visit checks; clinic records over months', MINT, 2)]
        for t, q, m, f, i in lv:
            y = 330 - i*110; x = 30 + i*60
            b += B(x, y, 700 - i*60, 96, f, 12)
            b += T(x+18, y+26, t, 18, 700, NAVY, 'start') + T(x+18, y+56, q, 16, 600, INK, 'start') + T(x+18, y+80, m, 15, 400, INK, 'start')
        b += L(762, 420, 762, 120, c=NAVY, w=4, arr=True)
        b += T(780, 78, 'Harder to measure;|takes longer', 15, 700, NAVY, 'end')
        save('cm06-levels', 6, 'Three levels of evaluating health education', 'Three steps rising from bottom to top. Process: was it done as planned, and for whom; measured by who came, time and what people said. Short-term: did people learn the skill; measured by before-and-after questions and return demonstration. Longer-term: did people act and did health change; measured by home visit checks and clinic records over months. An arrow shows that higher levels are harder to measure and take longer.', b, 440)
    _cm06()
_cm06()

# Chapter 7
def _cm07():
    # NUR204 chapter 7: immunisation
    def _cm07():
        def bx(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'): return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)
        def vial(x, y, f, cap=NAVY):
            # small vaccine vial, (x, y) is the top left of the cap
            return B(x+6, y, 24, 10, cap, 3) + B(x+9, y+10, 18, 6, '#9fb3c8', 1) + B(x, y+16, 36, 50, '#fff', 6, INK, 2) + B(x+3, y+38, 30, 25, f, 4)

        # opened multi-dose vials: two rules
        b = T(400, 28, 'Opened vials: two different rules', 21, 700)
        # liquid vial
        b += B(20, 54, 760, 170, '#f4f8fd', 14, '#9fb3c8', 2)
        b += vial(68, 74, '#cfe4fb') + T(86, 162, 'Liquid', 15, 700) + T(86, 192, 'pentavalent,|PCV, IPV', 15, 400)
        x0, x1 = 190, 750
        b += L(x0, 110, x1, 110, c=NAVY, w=4)
        for d in (0, 7, 14, 21, 28):
            x = x0 + (x1-x0)*d/28
            b += L(x, 102, x, 118, c=NAVY, w=3) + T(x, 86, f'Day {d}', 15, 600)
        b += B(x0, 126, x1-x0, 30, MINT, 6) + T((x0+x1)/2, 141, 'May be kept up to 28 days, only if all conditions are met', 15, 700, '#14532d')
        b += T(x0, 182, 'Prequalified and approved • not expired • +2 to +8 °C, never frozen', 15, 600, INK, 'start')
        b += T(x0, 206, 'VVM before discard point • date and time written • opened cleanly, dry', 15, 600, INK, 'start')
        # mixed vial
        b += B(20, 240, 760, 170, '#fff8ec', 14, '#e8c98a', 2)
        b += vial(68, 256, '#fde3de', HOT) + T(86, 342, 'Mixed', 15, 700) + T(86, 380, 'measles-|rubella, BCG,|yellow fever', 15, 400)
        hx = lambda h: x0 + (x1-x0)*(h-9)/6  # 09:00 to 15:00
        b += L(x0, 296, x1, 296, c=NAVY, w=4)
        for h in range(9, 16):
            b += L(hx(h), 288, hx(h), 304, c=NAVY, w=3) + T(hx(h), 272, f'{h:02d}:00', 15, 600)
        b += B(hx(9), 312, hx(13)-hx(9), 30, '#ffe7a8', 6) + T((hx(9)+hx(13))/2, 327, 'Use until the session ends', 15, 700)
        b += B(hx(13), 312, hx(15)-hx(13), 30, '#fde3de', 6) + T((hx(13)+hx(15))/2, 327, 'Not allowed', 15, 700, '#8a1c0c')
        b += L(hx(13), 282, hx(13), 350, c=HOT, w=5)
        b += T(hx(9)+4, 372, 'Mixed at 09:00; session ends 13:00:', 15, 600, INK, 'start') + T(hx(9)+4, 396, 'discard at 13:00 (6 hours or end of session, whichever is first)', 15, 700, '#8a1c0c', 'start')
        b += T(400, 436, 'Follow your national policy for vials taken to outreach.', 15, 600, NAVY)
        save('cm07-vials', 7, 'Opened vials: two different rules', 'Two rules for opened vials. A liquid vaccine such as pentavalent, PCV or IPV may be kept up to 28 days only if it is prequalified and approved, not expired, kept at +2 to +8 °C and never frozen, with the VVM before its discard point, the opening date and time written, and opened cleanly. A freeze-dried vaccine mixed with diluent, such as measles-rubella, BCG or yellow fever, is discarded 6 hours after mixing or at the end of the session, whichever comes first: mixed at 09:00 with the session ending at 13:00, it is discarded at 13:00.', b, 456)

        # the session: one-way flow through six stations
        b = T(400, 28, 'One way through the session', 21, 700)
        st = [('1', 'Welcome|and card', SOFT), ('2', 'Screen:|three|questions', '#ffe7a8'), ('3', 'Vaccinate', MINT),
              ('4', 'Record|in card,|register,|tally', SOFT), ('5', 'Explain|four|things', '#ffe7a8'), ('6', 'Wait and|watch', MINT)]
        w, g, y = 112, 16, 112
        for i, (n, s, f) in enumerate(st):
            x = 24 + i*(w+g)
            b += B(x, y, w, 150, f, 12, NAVY, 2) + O(x+w/2, y, 20, NAVY, '#fff', 3) + T(x+w/2, y, n, 18, 700, '#fff') + T(x+w/2, y+82, s, 15, 700)
            if i < 5: b += L(x+w+2, y+75, x+w+g-2, y+75, w=3, arr=True)
        b += L(24, 80, 24, 100, c=SKY, w=4, arr=True) + T(30, 70, 'Families come in', 15, 600, '#1b5fae', 'start')
        b += L(24+5*(w+g)+w, 274, 24+5*(w+g)+w, 300, c=SKY, w=4, arr=True) + T(24+5*(w+g)+w, 316, 'Go home', 15, 600, '#1b5fae', 'end')
        # what sits at the vaccination table
        b += B(316, 300, 384, 116, '#f4f8fd', 12, '#9fb3c8', 2) + T(508, 322, 'At the vaccination table', 16, 700)
        b += T(336, 352, '• Carrier, foam pad, thermometer', 15, 600, INK, 'start') + T(336, 378, '• Auto-disable syringes, safety box', 15, 600, INK, 'start') + T(336, 404, '• Anaphylaxis kit within reach', 15, 600, INK, 'start')
        b += L(336, 262, 336, 300, c='#9fb3c8', w=3)
        b += B(60, 316, 200, 86, '#fde3de', 12) + T(160, 359, 'Very ill child:|refer, vaccinate|when better', 15, 700, '#8a1c0c')
        b += L(208, 264, 208, 310, c=HOT, w=3, arr=True, dash='6 6')
        save('cm07-session', 7, 'One way through the session', 'Six stations that families pass in one direction: 1 welcome and card, 2 screen with three questions, 3 vaccinate, 4 record in card, register and tally sheet, 5 explain four things, 6 wait and watch, then go home. At the vaccination table are the carrier with foam pad and thermometer, auto-disable syringes, the safety box and the anaphylaxis kit. A very ill child found at screening is referred and vaccinated when better.', b, 430)
    _cm07()
_cm07()

# Chapter 8
def _cm08():
    # NUR204 chapter 8: water, sanitation and hygiene
    def _cm08():
        def bx(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'): return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)

        # the five paths from stools to the mouth, and the barriers
        b = T(400, 26, 'Five paths from stools to the mouth, and the barriers', 21, 700)
        rows = [('Fingers', 'Handwashing|with soap'), ('Flies', 'Covered hole,|covered food'), ('Fields (soil)', 'Toilet use,|wash hands'),
                ('Fluids (water)', 'Safe water,|safe storage'), ('Food', 'Cook, cover,|wash hands')]
        ys = [90, 160, 230, 300, 370]
        b += bx(20, 196, 110, 68, 'Stools', '#c9a27e', 18, 700, '#fff')
        b += bx(680, 196, 100, 68, 'Mouth|of next|person', SKIN, 15, 700, '#fff')
        for (s, bar), y in zip(rows, ys):
            b += L(130, 230, 160, 230, 200, y, 250, y, c='#8a6a50', w=3)
            b += bx(250, y-24, 150, 48, s, SOFT, 16, 700)
            b += L(400, y, 470, y, c='#8a6a50', w=3) + L(600, y, 640, y, 660, 230, 676, 230, c='#8a6a50', w=3, arr=True)
            b += bx(470, y-26, 130, 52, bar, SUN, 15, 700)
        b += B(196, 52, 26, 352, NAVY, 8) + T(209, 228, 'T|O|I|L|E|T', 15, 700, '#fff', lh=1.2)
        b += T(209, 424, 'First barrier', 15, 700, NAVY) + T(535, 424, 'Barriers that remain', 15, 700, '#8a5a00')
        save('cm08-routes', 8, 'Five paths from stools to the mouth, and the barriers', 'Germs leave stools by five paths: fingers, flies, fields or soil, fluids or water, and food, and reach the mouth of the next person. A toilet is the first barrier and blocks all five paths at the start. Barriers that remain on each path: handwashing with soap for fingers; a covered latrine hole and covered food for flies; toilet use and handwashing for soil; safe water and safe storage for fluids; cooking, covering and handwashing for food.', b, 440)

        # the two JMP ladders side by side
        b = T(400, 26, 'Climb the ladder: drinking water and sanitation (JMP)', 21, 700)
        cols = ['#0b4f8a', '#2b7fd9', '#ffd967', '#ffb36b', '#ff7043']
        tc = ['#fff', '#fff', INK, INK, INK]
        water = [('Safely managed', 'on premises, when needed,|free from contamination'), ('Basic', 'improved source,|30 min or less round trip'),
                 ('Limited', 'improved source,|more than 30 min'), ('Unimproved', 'unprotected|well or spring'), ('Surface water', 'river, lake,|pond, canal')]
        san = [('Safely managed', 'not shared, stools|safely kept or treated'), ('Basic', 'improved toilet,|not shared'),
               ('Limited', 'improved toilet,|shared'), ('Unimproved', 'pit without slab,|hanging, bucket'), ('Open defecation', 'bush, fields,|open water')]
        for c, (x0, head, steps) in enumerate([(20, 'Drinking water', water), (410, 'Sanitation', san)]):
            b += T(x0+185, 62, head, 18, 700, NAVY)
            for i, (s, d) in enumerate(steps):
                y = 80 + i*70; ind = 0
                b += B(x0+ind, y, 370-2*ind, 60, cols[i], 8) + T(x0+ind+12, y+30, s, 16, 700, tc[i], 'start') + T(x0+370-ind-12, y+30, d, 15, 600, tc[i], 'end')
        b += T(400, 438, 'Each step up protects health: help families climb one step at a time', 15, 700)
        save('cm08-ladder', 8, 'Climb the ladder: drinking water and sanitation', 'Two ladders of five steps from the WHO/UNICEF Joint Monitoring Programme. Drinking water, from top: safely managed (on premises, available when needed, free from contamination); basic (improved source, 30 minutes or less round trip); limited (improved source, more than 30 minutes); unimproved (unprotected well or spring); surface water (river, lake, pond or canal). Sanitation, from top: safely managed (not shared, stools safely kept or treated); basic (improved toilet, not shared); limited (improved toilet, shared); unimproved (pit without slab, hanging or bucket latrine); open defecation.', b, 452)
    _cm08()
_cm08()

# Chapter 9
def _cm09():
    # NUR204 chapter 9: environment, housing and vectors
    def _cm09():
        def bx(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'): return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)
        def house(x, y, window=False):
            # simple house: wall from (x, y) 200 wide and 130 high, roof above
            h = P(f'M{x-12} {y}L{x+100} {y-60}L{x+212} {y}Z', '#b5835a') + B(x, y, 200, 130, '#fbf3e6', 0, '#8a6a50', 3)
            h += B(x+80, y+50, 40, 80, '#8a5a35', 3)
            if window: h += B(x+14, y+24, 44, 34, '#cfe4fb', 3, '#8a6a50', 2) + B(x+142, y+24, 44, 34, '#cfe4fb', 3, '#8a6a50', 2)
            return h
        def smoke(pts, op=0.85): return ''.join(f'<circle cx="{a}" cy="{c}" r="{r}" fill="#8f99a6" fill-opacity="{op}"/>' for a, c, r in pts)
        def fire(x, y):
            return O(x-16, y+6, 7, '#6b6b6b') + O(x+16, y+6, 7, '#6b6b6b') + O(x, y+10, 7, '#6b6b6b') + P(f'M{x-12} {y}Q{x-8} {y-30} {x} {y-38}Q{x+8} {y-30} {x+12} {y}Z', HOT) + P(f'M{x-6} {y}Q{x-2} {y-16} {x} {y-22}Q{x+2} {y-16} {x+6} {y}Z', SUN)

        # three kitchens
        b = T(400, 26, 'Less smoke in the home: from good to best', 21, 700)
        g = ''
        # 1 open fire indoors
        x = 40
        g += house(x, 120) + fire(x+46, 222)
        g += smoke([(x+40, 196, 14), (x+62, 180, 16), (x+90, 166, 18), (x+130, 160, 18), (x+160, 176, 16), (x+40, 160, 14), (x+110, 196, 14), (x+150, 206, 12), (x+70, 146, 13)])
        g += O(x+150, 226, 13, SKIN) + L(x+150, 240, x+150, 252, c=SKY, w=14)
        # 2 better stove with chimney and openings
        x = 300
        g += house(x, 120, True) + B(x+14, 206, 56, 38, '#555b63', 4) + P(f'M{x+24} 206Q{x+30} 190 {x+36} 186Q{x+42} 190 {x+48} 206Z', HOT)
        g += B(x+38, 50, 14, 156, '#555b63', 2) + smoke([(x+46, 40, 10), (x+64, 32, 12), (x+84, 28, 10)], 0.7)
        # 3 clean fuel
        x = 560
        g += house(x, 120, True) + B(x+28, 196, 30, 48, '#2b7fd9', 10) + B(x+64, 206, 60, 16, '#555b63', 3)
        g += P(f'M{x+80} 206Q{x+84} 194 {x+88} 190Q{x+92} 194 {x+96} 206Z', '#5aa9ff') + P(f'M{x+100} 206Q{x+104} 194 {x+108} 190Q{x+112} 194 {x+116} 206Z', '#5aa9ff')
        b += '<g transform="translate(0 40)">' + g + '</g>'
        lab = [(140, 'Open fire indoors,|no window', 'Most smoke', '#fde3de', '#8a1c0c'),
               (400, 'Better stove, chimney,|openings in the walls', 'Less smoke', '#ffe7a8', INK),
               (660, 'Clean fuel: gas,|electricity, biogas, solar', 'Least smoke', MINT, '#14532d')]
        for cx, s, r, f, c in lab:
            b += T(cx, 330, s, 15, 700) + B(cx-90, 364, 180, 36, f, 8) + T(cx, 382, r, 16, 700, c)
        b += L(150, 424, 650, 424, c=NAVY, w=4, arr=True)
        b += T(400, 450, 'At every step: keep children away from the fire, dry wood, a lid on the pot', 15, 600)
        save('cm09-smoke', 9, 'Less smoke in the home: from good to best', 'Three houses. First, an open fire inside a house without windows fills the room with smoke near a child: most smoke. Second, a better stove with a chimney through the roof and openings in the walls: less smoke. Third, a stove using clean fuel such as gas, electricity, biogas or solar: least smoke. At every step keep children away from the fire, use dry wood and put a lid on the pot.', b, 470)

        # two mosquitoes: when they bite and where they breed
        b = T(400, 26, 'Two mosquitoes, two habits', 21, 700)
        x0, x1 = 230, 770
        hx = lambda h: x0 + (x1-x0)*h/24
        for i, (name, dis, spans, f, breed, act) in enumerate([
                ('Anopheles', 'Malaria', [(0, 6), (18, 24)], NAVY, 'Breeds in: puddles, ponds,|rice fields, town water tanks', 'Net every night,|indoor spraying'),
                ('Aedes', 'Dengue, Zika,|chikungunya,|yellow fever', [(6, 18)], HOT, 'Breeds in: pots, tyres,|tins, drums, vases', 'Cover, empty and clean|containers every week')]):
            y = 64 + i*190
            b += B(20, y, 760, 170, '#f7fbff' if i == 0 else '#fff8ec', 14, '#9fb3c8', 2)
            b += T(40, y+30, name, 19, 700, NAVY, 'start') + T(40, y+80, dis, 15, 600, INK, 'start')
            b += B(x0, y+18, x1-x0, 34, '#e9eef4', 6)
            for a, c in spans: b += B(hx(a), y+18, hx(c)-hx(a), 34, f, 6)
            for h in (0, 6, 12, 18, 24): b += L(hx(h), y+52, hx(h), y+60, c=INK, w=2) + T(hx(h), y+74, f'{h:02d}:00', 15, 600)
            b += T(hx(3) if i == 0 else hx(12), y+35, 'bites' if i == 0 else 'bites by day', 15, 700, '#fff')
            if i == 0: b += T(hx(21), y+35, 'bites', 15, 700, '#fff')
            b += T(x0, y+116, breed, 15, 600, INK, 'start') + B(560, y+92, 200, 60, SUN, 10) + T(660, y+122, act, 15, 700)
        save('cm09-mosquito', 9, 'Two mosquitoes, two habits', 'Anopheles carries malaria, bites mainly from dusk to dawn, about 18:00 to 06:00, and breeds in puddles, ponds, rice fields and, for one species, town water tanks: sleep under a net every night and allow indoor spraying. Aedes carries dengue, Zika, chikungunya and yellow fever, bites by day, and breeds in pots, tyres, tins, drums and vases: cover, empty and clean water containers every week.', b, 450)
    _cm09()
_cm09()

# Chapter 10
def _cm10():
    # NUR204 chapter 10: community care of mothers and children
    def _cm10():
        def cm10box(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK): return B(x, y, w, h, f, 10) + T(x+w/2, y+h/2, s, z, k, c)

        # contacts from pregnancy to six weeks after birth
        b = T(400, 26, 'Contacts that protect mother and baby', 21, 700)
        wx = lambda w: 40 + w*11  # weeks of pregnancy: 0 at x 40, 40 at x 480
        b += B(30, 64, 462, 40, SOFT, 8) + T(261, 84, 'Pregnancy: at least 8 contacts (WHO, 2016)', 16, 700)
        b += B(504, 64, 280, 40, MINT, 8) + T(644, 84, 'After birth: 4 contacts (WHO, 2022)', 15, 700)
        b += L(40, 170, 784, 170, c='#9fb6cf', w=6)
        for i, w in enumerate([12, 20, 26, 30, 34, 36, 38, 40]):
            x = wx(w); b += O(x, 170, 11, SKY, '#fff', 3)
            b += T(x, 140 if i % 2 == 0 else 206, str(w), 16, 700)
        b += T(40, 140, 'Week', 15, 600, a='start')
        b += O(520, 170, 20, HOT, '#fff', 3) + T(520, 214, 'Birth', 16, 700, '#b53c12')
        for x, s in [(574, '24|hours'), (628, 'Day|3'), (690, 'Day|7–14'), (756, 'Week|6')]:
            b += O(x, 170, 11, '#2e9e6e', '#fff', 3) + T(x, 132, s, 15, 600)
        rows = [('Check', 'Danger signs, blood pressure, MUAC, growth of the baby, mood'), ('Teach', 'Danger signs to the woman and to the people who decide with her'), ('Plan', 'Review the birth and emergency plan at every contact'), ('Record', 'Write in the home-based record and the register')]
        for i, (h, s) in enumerate(rows):
            y = 246 + i*48
            b += B(30, y, 130, 40, NAVY, 8) + T(95, y+20, h, 17, 700, '#fff') + B(170, y, 614, 40, SOFT, 8) + T(186, y+20, s, 16, 400, a='start')
        save('cm10-contacts', 10, 'Contacts that protect mother and baby', 'Timeline of care: eight antenatal contacts at 12, 20, 26, 30, 34, 36, 38 and 40 weeks of pregnancy, the birth, and four postnatal contacts at 24 hours, day 3, day 7 to 14 and week 6. At each contact the nurse checks, teaches the danger signs, reviews the birth plan and records.', b, 450)

        # the three delays
        b = T(400, 26, 'Three delays: where the community can help', 21, 700)
        cols = [('1. Deciding', 'to seek care', HOT, INK, ['• Family knows the signs', '• Who decides is agreed', '• Respect, no blame']),
                ('2. Reaching', 'the facility', SUN, INK, ['• Night transport plan', '• Savings or a fund', "• Driver's phone number"]),
                ('3. Receiving', 'good care', SKY, '#fff', ['• Call ahead', '• Referral note', '• Report gaps'])]
        for i, (h, s, f, c, items) in enumerate(cols):
            x = 30 + i*262
            b += B(x, 54, 216, 86, f, 12) + T(x+108, 82, h, 20, 700, c) + T(x+108, 114, s, 16, 600, c)
            b += B(x, 154, 216, 170, SOFT, 12)
            b += T(x+108, 180, 'What helps', 15, 700, NAVY)
            for j, it in enumerate(items):
                b += T(x+18, 214 + j*36, it, 16, 400, a='start')
            if i < 2: b += L(x+222, 97, x+254, 97, w=4, arr=True)
        b += T(118, 356, 'Home', 16, 700) + T(400, 356, 'Road', 16, 700) + T(682, 356, 'Facility', 16, 700)
        b += B(30, 378, 740, 46, NAVY, 10) + T(400, 401, 'A birth plan made early shortens all three delays', 17, 700, '#fff')
        save('cm10-delays', 10, 'Three delays: where the community can help', 'Three boxes from home to facility: delay in deciding to seek care, delay in reaching the facility, and delay in receiving good care. Under each is what helps: teaching the family and agreeing who decides; a transport plan and savings; calling ahead, a referral note and reporting gaps.', b, 440)
    _cm10()
_cm10()

# Chapter 11
def _cm11():
    # NUR204 chapter 11: remote, mobile and displaced communities
    def _cm11():
        import math as cm11m

        # one complete outreach or mobile visit
        b = T(400, 26, 'One complete visit, planned with the community', 21, 700)
        cx, cy, rx, ry = 400, 258, 285, 160
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#c9d6e6" stroke-width="10"/>'
        steps = ['Agree with|elders and women', 'Send word|ahead', 'Bring the|complete package', 'Supplies and|cold box', 'Emergency|route', 'Women staff,|own language', 'Record, and return|on the promised day']
        cols = [HOT, SUN, SKY, '#1b5fae', NAVY, '#2e9e6e', HOT]
        tc = [INK, INK, '#fff', '#fff', '#fff', '#fff', INK]
        n = len(steps)
        for i in range(n):
            a = cm11m.radians(-90 + (i + .5)*360/n)
            x, y = cx + rx*cm11m.cos(a), cy + ry*cm11m.sin(a)
            dx, dy = -rx*cm11m.sin(a), ry*cm11m.cos(a); d = (dx*dx + dy*dy) ** .5
            b += L(x - dx/d*12, y - dy/d*12, x + dx/d*12, y + dy/d*12, c=INK, w=4, arr=True)
        for i, s in enumerate(steps):
            a = cm11m.radians(-90 + i*360/n)
            x, y = cx + rx*cm11m.cos(a), cy + ry*cm11m.sin(a)
            b += B(x-92, y-30, 184, 60, cols[i], 12, '#fff', 3) + T(x, y, s, 15, 700, tc[i])
        b += T(400, 248, 'One visit,|everything that is due', 20, 700)
        save('cm11-visit', 11, 'One complete visit, planned with the community', 'Cycle of seven steps for an outreach or mobile visit: agree with elders and women, send word ahead, bring the complete package, supplies and cold box, an emergency route, women staff who speak the language, and record and return on the promised day.', b, 470)

        # first weeks with displaced people
        b = T(400, 26, 'First weeks with displaced people: minimum standards', 21, 700)
        rows = [('Water', '15 litres per person a day; within 500 m; queue under 30 minutes', SKY, '#fff'),
                ('Toilets', '1 toilet for 20 people, within 50 m; safe and lit for women', '#1b5fae', '#fff'),
                ('Measles', 'Vaccinate 6 months to 15 years, target 95%, with vitamin A', HOT, INK),
                ('Nutrition', 'MUAC for children 6 to 59 months and pregnant women', SUN, INK),
                ('Reproductive health', 'Minimum Initial Service Package from the first days', '#2e9e6e', '#fff'),
                ('Long-term illness', 'Ask for the last dose; continue the treatment', NAVY, '#fff'),
                ('Count deaths', 'Emergency: 1 per 10,000 people a day; under 5: 2 per 10,000', '#8a1c0c', '#fff')]
        for i, (h, s, f, c) in enumerate(rows):
            y = 52 + i*54
            b += B(20, y, 196, 44, f, 8) + T(118, y+22, h, 16, 700, c) + B(226, y, 554, 44, SOFT, 8) + T(242, y+22, s, 16, 400, a='start')
        b += T(400, 452, 'Sources: Sphere Handbook 2018; IAWG 2018; IFRC reference values', 15, 600, '#3d5875')
        save('cm11-camp', 11, 'First weeks with displaced people: minimum standards', 'Seven priorities with their minimum standards: water of 15 litres per person a day within 500 m; one toilet for 20 people within 50 m; measles vaccine for 6 months to 15 years with a 95% target and vitamin A; MUAC screening; the Minimum Initial Service Package for reproductive health; continuing long-term treatment; and death rates of 1 per 10,000 people a day or 2 per 10,000 children under 5 as emergency levels.', b, 470)
    _cm11()
_cm11()
