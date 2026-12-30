"""Original diagrams for MIC201 Microbiology and Parasitology. Loaded by figures.py. Each chapter runs in its own function, so that its helper names do not change those of other courses."""

# Chapter 1
def _mic01():
    # MIC201 chapter 1: chain of infection, oil immersion
    # 1 chain of infection
    b = T(400, 24, 'Six links: break any one and the infection stops', 21, 700)
    links = [('1', 'Organism', 'bacterium, virus,|fungus, parasite', '#fde3de'), ('2', 'Reservoir', 'ill person, carrier,|animal, soil, water', '#fff1c9'),
             ('3', 'Way out', 'cough, stool, blood,|pus, urine', '#e4f5ec'), ('4', 'Way of spread', 'hands, objects, air,|food, water, insects', '#e3effc'),
             ('5', 'Way in', 'mouth, nose, wound,|needle, catheter', '#ece2fa'), ('6', 'Susceptible host', 'newborn, old,|weak defence', '#fde3de')]
    pos = [(400, 92), (640, 178), (640, 334), (400, 420), (160, 334), (160, 178)]
    w, h = 228, 92
    for (n, name, ex, f), (x, y) in zip(links, pos):
        b += B(x-w/2, y-h/2, w, h, f, 14, NAVY, 2) + O(x-w/2+22, y-h/2+22, 15, NAVY) + T(x-w/2+22, y-h/2+22, n, 16, 700, '#fff')
        b += T(x+10, y-h/2+23, name, 17.5, 700) + T(x, y+16, ex, 14.5)
    # arrows around the circle
    ar = [((514, 92), (578, 130)), ((640, 226), (640, 286)), ((578, 382), (514, 410)), ((286, 410), (222, 382)), ((160, 286), (160, 226)), ((222, 130), (286, 92))]
    for (x1, y1), (x2, y2) in ar: b += L(x1, y1, x2, y2, w=4, arr=True)
    b += O(400, 256, 92, '#e4f5ec', '#1f7a4d', 3) + T(400, 256, 'The nurse|breaks links:|hands, asepsis,|vaccines, isolation', 15.5, 700, '#14532d')
    save('mb01-chain', 1, 'The chain of infection', 'Six boxes in a circle joined by arrows: organism, reservoir, way out, way of spread, way in and susceptible host. In the middle: the nurse breaks links with hand hygiene, asepsis, vaccines and isolation.', b, 476)

    # 2 oil immersion
    b = T(400, 24, 'Oil keeps the light in the lens', 21, 700)
    for i, (h, oil) in enumerate([('Without oil: light is lost', False), ('With oil: light enters the lens', True)]):
        x = 20+i*392; cx = x+180
        b += B(x, 44, 368, 372, '#f7fbff' if not oil else '#f3fbf6', 14, NAVY, 2) + T(cx, 70, h, 17, 700)
        # objective lens
        b += P(f'M{cx-62} 92 L{cx+62} 92 L{cx+62} 150 L{cx+30} 188 L{cx-30} 188 L{cx-62} 150 Z', '#9aa7b8') + B(cx-30, 184, 60, 10, '#5b6b80', 3) + T(cx, 124, '×100 lens', 15, 700, '#fff')
        # gap: oil or air
        if oil: b += P(f'M{cx-46} 194 Q{cx} 186 {cx+46} 194 L{cx+56} 232 L{cx-56} 232 Z', '#f6c94c')
        # slide and cover
        b += B(x+24, 232, 320, 26, '#cfe8f7', 2, '#5b8db8', 2) + T(x+336, 284, 'glass slide', 14.5, 600, a='end')
        b += O(cx, 236, 5, '#7b2cbf')
        # rays from the lamp below
        b += B(cx-70, 334, 140, 22, '#fff3bf', 8, '#b08900', 2) + T(cx, 345, 'light', 14.5, 600, '#6b5200')
        k = 1.0 if oil else 0
        for dx in (-30, -12, 12, 30):
            top = cx+dx*0.5 if oil else cx+dx*(4.2 if abs(dx) > 20 else 1.4)
            b += L(cx+dx*1.6, 332, cx+dx*0.5, 258, top, 200, c='#e8590c', w=3, arr=True)
        if oil: b += T(x+30, 214, 'oil', 15, 700, '#8a6500', a='start') + T(cx, 388, 'All rays reach the lens:|a sharp, bright picture', 15.5, 700)
        else: b += T(x+30, 214, 'air', 15, 700, '#5b6b80', a='start') + T(cx, 388, 'Rays bend away and miss:|a dim, blurred picture', 15.5, 700)
    save('mb01-oil', 1, 'Oil keeps the light in the lens', 'Two drawings of the x100 lens over a glass slide. With air in the gap, light rays bend outward and miss the lens. With a drop of oil in the gap, the rays go straight into the lens.', b, 430)
_mic01()

# Chapter 2
def _mic02():
    # MIC201 chapter 2: bacterial cell, Gram stain
    MBPUR, MBPINK = '#6a1b9a', '#e8588a'
    def mbline(d, s=INK, w=3): return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    # 1 bacterial cell
    b = T(400, 24, 'The parts of a bacterial cell', 21, 700)
    b += B(200, 96, 400, 196, '#e9f6ee', 98, '#7fbf94', 2)            # capsule
    b += B(216, 112, 368, 164, '#fff8e8', 82, MBPUR, 9)                  # wall
    b += B(228, 124, 344, 140, '#fff8e8', 70, '#e8590c', 3)            # membrane
    b += mbline('M300 190 C320 150 350 230 380 190 S440 150 460 196 S420 240 380 226 S320 236 300 190 Z', NAVY, 4)  # DNA
    b += O(510, 168, 11, 'none', '#1f7a4d', 4) + O(520, 232, 9, 'none', '#1f7a4d', 4)
    for x, y in [(262, 160), (276, 214), (300, 244), (430, 150), (452, 246), (490, 200), (350, 150), (410, 248), (258, 188)]: b += O(x, y, 4.5, '#b53c12')
    for x in (290, 340, 390, 440, 490): b += L(x, 98, x-6, 76, c='#5b6b80', w=3)
    b += mbline('M598 194 C630 160 650 230 682 194 S730 160 762 196', '#5b6b80', 4)
    # labels left
    for y, s, tx, ty in [(108, 'Capsule', 214, 120), (168, 'Cell wall', 218, 168), (226, 'Membrane', 230, 226)]:
        b += T(24, y, s, 16, 700, a='start') + L(118, y, tx, ty, c='#5b6b80', w=2)
    b += T(380, 62, 'Pili: stick to our cells', 15.5, 700) + T(690, 132, 'Flagellum: swims', 15.5, 700)
    b += T(620, 252, 'Plasmids', 15.5, 700, a='start') + L(616, 248, 530, 234, c='#5b6b80', w=2)
    b += T(440, 326, 'DNA (one long circle)', 15.5, 700) + L(440, 312, 420, 232, c='#5b6b80', w=2)
    b += T(24, 326, 'Ribosomes: make protein', 15.5, 700, a='start') + L(214, 318, 298, 246, c='#5b6b80', w=2)
    # wall comparison
    for i, (h, s) in enumerate([('Gram-positive wall', 'Thick mesh keeps the purple dye'), ('Gram-negative wall', 'Thin mesh and an outer membrane|with endotoxin')]):
        x = 20+i*392; b += B(x, 346, 368, 196, '#f7fbff', 12, NAVY, 2) + T(x+184, 370, h, 17, 700)
        b += B(x+24, 494, 320, 10, '#e8590c', 3) + T(x+24, 524, 'membrane', 14.5, 600, a='start')
        if i == 0:
            b += B(x+24, 410, 320, 76, MBPUR, 4) + ''.join(L(x+24+k*20, 410, x+24+k*20, 486, c='#b98fd6', w=2) for k in range(1, 16))
            b += T(x+184, 394, s, 14.5, 600)
        else:
            b += B(x+24, 466, 320, 18, MBPUR, 3) + B(x+24, 410, 320, 10, '#e8590c', 3)
            b += ''.join(L(x+40+k*24, 410, x+40+k*24, 394, c='#1f7a4d', w=3) + O(x+40+k*24, 392, 4, '#1f7a4d') for k in range(13))
            b += T(x+184, 444, 'outer membrane above, thin mesh below', 14.5, 600) + T(x+344, 524, 'endotoxin = green knobs', 14.5, 600, a='end')
    save('mb02-cell', 2, 'The parts of a bacterial cell', 'A rod-shaped bacterium with capsule, cell wall, membrane, DNA, plasmids, ribosomes, pili and a flagellum. Below, the thick wall of Gram-positive bacteria and the thin wall with an outer membrane of Gram-negative bacteria.', b, 556)

    # 2 Gram stain
    b = T(400, 24, 'Four steps sort bacteria into two colours', 21, 700)
    steps = [('1 Crystal violet', 'about 1 minute'), ('2 Iodine', 'about 1 minute'), ('3 Decolouriser', 'a few seconds'), ('4 Safranin', 'about 1 minute')]
    cols = {0: [MBPUR, MBPUR, MBPUR, MBPUR], 1: [MBPUR, MBPUR, '#ffffff', MBPINK]}
    for j, (h, s) in enumerate(steps):
        x = 172+j*154; b += B(x, 48, 144, 62, SOFT, 10) + T(x+72, 68, h, 15.5, 700) + T(x+72, 92, s, 14.5)
        if j < 3: b += L(x+144, 79, x+152, 79, w=3, arr=True)
    for i, (h, s) in enumerate([('Gram-positive', 'thick wall'), ('Gram-negative', 'thin wall and|outer membrane')]):
        y = 124+i*138; b += B(14, y, 150, 126, '#f7fbff', 10, NAVY, 2) + T(89, y+40, h, 16, 700) + T(89, y+82, s, 14.5)
        for j in range(4):
            x = 172+j*154; c = cols[i][j]; b += B(x, y, 144, 126, '#fbfbfb', 10, '#c9d3df', 2)
            for cx, cy in [(x+40, y+44), (x+70, y+40), (x+100, y+48), (x+54, y+84), (x+88, y+86)]:
                b += O(cx, cy, 13, c, MBPUR if c == '#ffffff' else 'none', 2)
            if i == 1 and j == 2: b += T(x+72, y+116, 'colourless', 14.5, 700, '#5b6b80')
    b += B(14, 410, 772, 46, NAVY, 10) + T(400, 433, 'Purple at the end = Gram-positive.   Pink at the end = Gram-negative.', 17, 700, '#fff')
    b += T(400, 482, 'Too long in step 3 turns Gram-positive cells pink: watch the decolouriser.', 16, 600)
    save('mb02-gram', 2, 'Four steps of the Gram stain', 'A grid with four steps: crystal violet, iodine, decolouriser and safranin. Gram-positive cells stay purple at every step. Gram-negative cells are purple, then colourless after the decolouriser, then pink after safranin.', b, 500)
_mic02()

# Chapter 3
def _mic03():
    # MIC201 chapter 3: virus cycle, course of infection
    def mbvir(x, y, r=20, env=True):
        g = ''.join(L(x+r*math.cos(k*0.785), y+r*math.sin(k*0.785), x+(r+9)*math.cos(k*0.785), y+(r+9)*math.sin(k*0.785), c='#c0392b', w=3) + O(x+(r+10)*math.cos(k*0.785), y+(r+10)*math.sin(k*0.785), 3.5, '#c0392b') for k in range(8)) if env else ''
        return g + (O(x, y, r, '#fde3de', '#c0392b', 3) if env else '') + O(x, y, r*0.6, '#ffd967', NAVY, 2.5)
    def mbbadge(x, y, n): return O(x, y, 14, NAVY) + T(x, y, str(n), 15, 700, '#fff')

    # 1 virus cycle
    b = T(400, 24, 'Six steps: the virus uses the cell to copy itself', 21, 700)
    b += B(130, 56, 540, 300, '#eef7f1', 60, '#1f7a4d', 4) + T(400, 344, 'host cell', 15, 600, '#1f6b45')
    b += O(420, 222, 62, '#d9ecff', '#2b7fd9', 3) + T(420, 270, 'nucleus', 14.5, 600, '#1b4f8a')
    # 1 attach
    b += mbvir(96, 120) + mbbadge(60, 82, 1)
    # 2 enter (in a bubble)
    b += O(210, 150, 34, 'none', '#1f7a4d', 3) + mbvir(210, 150, 18) + mbbadge(210, 98, 2)
    # 3 uncoat
    b += O(250, 262, 12, '#ffd967', NAVY, 2.5) + O(274, 262, 12, '#ffd967', NAVY, 2.5) + L(290, 256, 312, 244, 332, 262, 354, 246, c='#7b2cbf', w=4) + mbbadge(232, 230, 3)
    # 4 copy: genes in the nucleus, proteins near it
    for k in range(4): b += L(390+k*16, 196, 398+k*16, 212, 390+k*16, 228, 398+k*16, 244, c='#7b2cbf', w=3)
    for x, y in [(500, 170), (512, 186), (526, 172), (498, 274), (514, 290), (528, 276)]: b += O(x, y, 5, '#ffd967', NAVY, 1.5)
    b += mbbadge(420, 140, 4)
    # 5 assemble
    for x, y in [(580, 120), (600, 166), (574, 210)]: b += mbvir(x, y, 14, False)
    b += mbbadge(616, 96, 5)
    # 6 release: budding from the right membrane
    b += mbvir(708, 150, 18) + mbvir(724, 236, 18) + mbbadge(752, 100, 6)
    steps = [('1 Attach', 'spikes fit|a receptor'), ('2 Enter', 'taken into|the cell'), ('3 Uncoat', 'genes are|set free'), ('4 Copy', 'the cell makes|virus parts'), ('5 Assemble', 'parts come|together'), ('6 Release', 'bud out or|burst the cell')]
    for i, (h, s) in enumerate(steps):
        x = 14+i*130; b += B(x, 372, 122, 92, SOFT, 10) + T(x+61, 392, h, 15.5, 700) + T(x+61, 434, s, 14.5)
    save('mb03-cycle', 3, 'How a virus multiplies', 'A host cell with a nucleus. A virus attaches to the outside, enters in a bubble, opens and frees its genes, the cell copies the genes and makes virus parts, new viruses are assembled and then bud out through the membrane. Six labelled boxes below repeat the steps.', b, 476)

    # 2 acute, chronic, latent
    b = T(400, 24, 'Three ways a viral infection can run', 21, 700)
    panels = [('Acute', 'Cleared in days or weeks', 'Influenza, measles,|rotavirus', [(30, 196), (60, 190), (82, 80), (104, 150), (130, 194), (220, 196)]),
              ('Chronic', 'Stays for months or years', 'Hepatitis B, hepatitis C,|HIV without treatment', [(30, 196), (60, 186), (82, 78), (104, 120), (140, 112), (180, 116), (220, 110)]),
              ('Latent', 'Hides, then wakes up', 'Herpes simplex,|chickenpox then shingles', [(30, 196), (54, 186), (72, 86), (92, 194), (166, 194), (186, 92), (204, 194), (220, 196)])]
    for i, (h, s, ex, pts) in enumerate(panels):
        x = 14+i*262; b += B(x, 46, 248, 354, '#f7fbff', 14, NAVY, 2) + T(x+124, 72, h, 19, 700) + T(x+124, 98, s, 15, 600)
        b += L(x+24, 126, x+24, 300, x+234, 300, w=2)
        b += L(*sum([(x+a, b2+104) for a, b2 in pts], ()), c='#c0392b', w=5)
        b += T(x+129, 320, 'time', 14.5) + T(x+12, 214, 'virus', 14.5, a='start').replace('<text', '<text transform="rotate(-90 %d 214)"' % (x+12))
        if i == 2: b += T(x+129, 250, 'hidden|in a nerve', 14.5, 600, '#5b6b80')
        b += T(x+124, 364, ex, 15, 700)
    save('mb03-course', 3, 'Three ways a viral infection can run', 'Three graphs of virus amount over time. Acute: one peak, then none. Chronic: a peak, then the virus stays high. Latent: a peak, a long quiet time hidden in a nerve, then a second peak when it wakes up.', b, 414)
_mic03()

# Chapter 4
def _mic04():
    # MIC201 chapter 4: herd protection and the cold chain
    ILL, IMM, IMMS = '#e4572e', '#bfe6d6', '#1f7a4d'

    # 1 herd protection with R0 = 4
    b = T(400, 24, 'One case, R\u2080 = 4: what immunity does to the chain', 21, 700)
    b += O(250, 58, 8, ILL) + T(264, 58, 'Ill and infectious', 15, 400, INK, 'start') + O(470, 58, 8, IMM, IMMS, 2) + T(484, 58, 'Immune: the chain stops', 15, 400, INK, 'start')
    panels = [('No one immune', 'Grows fast: 1 \u2192 4 \u2192 16', [1, 1, 1, 1]), ('Half immune', 'Grows slowly: 1 \u2192 2 \u2192 4', [1, 0, 1, 0]), ('Three in four immune', 'Holds steady: 1 \u2192 1 \u2192 1', [1, 0, 0, 0])]
    for i, (h, s, g1) in enumerate(panels):
        x0 = 10 + i*262; cx = x0 + 126
        b += B(x0, 82, 252, 292, SOFT if i < 2 else '#e4f5ec', 12) + T(cx, 104, h, 17, 700)
        y0, y1, y2 = 138, 210, 300
        xs1 = [cx - 84 + k*56 for k in range(4)]
        for k, x1 in enumerate(xs1):
            b += L(cx, y0, x1, y1, c='#7a8aa0', w=2)
            if g1[k]:
                ill2 = [1, 1, 1, 1] if i == 0 else ([1, 1, 0, 0] if i == 1 else [1, 0, 0, 0])
                for m in range(4):
                    x2 = x1 - 19.5 + m*13
                    b += L(x1, y1, x2, y2, c='#7a8aa0', w=1.5) + O(x2, y2, 6, ILL if ill2[m] else IMM, 'none' if ill2[m] else IMMS, 1.5)
            b += O(x1, y1, 9, ILL if g1[k] else IMM, 'none' if g1[k] else IMMS, 2)
        b += O(cx, y0, 10, ILL)
        b += T(cx, 344, s, 15.5, 700, '#1f6b45' if i == 2 else INK)
    b += T(400, 404, 'Threshold = 1 \u2212 1/R\u2080 = 1 \u2212 1/4 = 0.75. When more than 75% are immune, each case infects', 16, 600)
    b += T(400, 428, 'fewer than one other person, and the outbreak dies out.', 16, 600)
    save('mb04-herd', 4, 'One case, R0 = 4: what immunity does to the chain', 'Three trees of infection. With no one immune, one case leads to 4 and then 16 cases. With half immune, 1 leads to 2 and then 4. With three in four immune, each case leads to only one more, so the outbreak holds steady; above 75% it dies out.', b, 446)

    # 2 the cold chain in practice
    b = T(400, 24, 'Every link of the cold chain has a check', 21, 700)
    links = [('Vaccine store', 'Logger with|alarms'), ('Health post|refrigerator', 'Read twice a|day and record'), ('Cold box and|carrier', 'Conditioned ice|packs, foam pad'), ('Session', 'Read the VVM|before opening'), ('Child', 'A dose|that works')]
    for i, (h, c) in enumerate(links):
        x = 10 + i*158
        b += B(x, 52, 140, 84, NAVY if i < 4 else '#1f7a4d', 12) + T(x+70, 94, h, 16.5, 700, '#fff')
        b += B(x, 150, 140, 74, '#fff', 10, SKY, 2) + T(x+70, 187, c, 15, 400)
        if i < 4: b += L(x+141, 94, x+157, 94, w=3, arr=True)
    # temperature bar
    bx, bw, tmin, tmax = 60, 680, -6.0, 16.0
    def tx(t): return bx + (t - tmin)/(tmax - tmin)*bw
    b += B(tx(-6), 260, tx(0)-tx(-6), 44, '#cfe2ff', 0) + B(tx(0), 260, tx(2)-tx(0), 44, '#eef3f9', 0) + B(tx(2), 260, tx(8)-tx(2), 44, MINT, 0) + B(tx(8), 260, tx(16)-tx(8), 44, '#fde3de', 0)
    b += T((tx(-6)+tx(0))/2, 282, 'Frost', 16, 700, '#1d4f91') + T((tx(2)+tx(8))/2, 282, '+2 to +8 \u00b0C: safe', 16, 700, '#14532d') + T((tx(8)+tx(16))/2, 282, 'Heat', 16, 700, '#a92f1d')
    for t in (-5, 0, 2, 5, 8, 10, 15):
        b += L(tx(t), 304, tx(t), 312, w=2) + T(tx(t), 326, (f'+{t} \u00b0C' if t > 0 else f'\u2212{-t} \u00b0C') if t else '0 \u00b0C', 14.5)
    b += B(30, 350, 360, 82, '#eef5ff', 12, '#1d4f91', 2) + T(210, 376, 'Below 0 \u00b0C: damage at once', 16, 700, '#1d4f91') + T(210, 410, 'Shake test for freeze-sensitive vaccines', 15)
    b += B(410, 350, 360, 82, '#fff5f2', 12, '#a92f1d', 2) + T(590, 376, 'Above +8 \u00b0C: damage adds up', 16, 700, '#a92f1d') + T(590, 410, 'Read the VVM; it shows heat only', 15)
    save('mb04-coldchain', 4, 'Every link of the cold chain has a check', 'Five links from the vaccine store through the health post refrigerator, cold box and session to the child, each with its check. Below, a temperature bar: frost below 0 degrees needs the shake test, +2 to +8 degrees is safe, and heat above +8 degrees is read on the vaccine vial monitor.', b, 446)
_mic04()

# Chapter 5
def _mic05():
    # MIC201 chapter 5: selection of resistant bacteria, reading a disc plate
    RED, GREY = '#d94a2b', '#b8c0cc'
    def rod(x, y, f, ang=0, dead=False):
        g = f'<g transform="rotate({ang} {x} {y})">' + B(x-14, y-6, 28, 12, f, 6, '#ffffff' if not dead else '#8a94a3', 1.5)
        if dead: g += L(x-12, y-8, x+12, y+8, c='#5d6776', w=2)
        return g + '</g>'

    # 1 selection
    b = T(400, 24, 'The antibiotic chooses who survives', 21, 700)
    b += rod(232, 58, SKY) + T(252, 58, 'Sensitive', 15, 400, INK, 'start') + rod(372, 58, RED) + T(392, 58, 'Resistant', 15, 400, INK, 'start') + rod(510, 58, GREY, 0, True) + T(530, 58, 'Killed', 15, 400, INK, 'start')
    pts = [(-80, -62, 20), (-30, -70, -15), (25, -58, 35), (78, -66, 0), (-92, -18, -30), (-45, -22, 10), (5, -12, -40), (55, -24, 25), (95, -8, -10), (-70, 22, 40), (-22, 28, 0), (30, 20, -20), (82, 30, 15), (-95, 62, 5), (-50, 66, -25), (0, 58, 30), (50, 68, -5), (92, 64, 20), (-10, -40, 60), (65, 2, 70), (-65, -42, -60), (20, 40, 80), (-38, 46, 55), (100, 34, -45)]
    res = {6, 15}
    titles = [('Before treatment', 'A few are resistant|by chance'), ('During treatment', 'The sensitive die;|the resistant stay'), ('Some hours later', 'The resistant fill|the space')]
    for i, (h, s) in enumerate(titles):
        x0 = 12 + i*266; cx, cy = x0 + 124, 200
        b += B(x0, 84, 248, 282, SOFT, 14) + T(cx, 108, h, 17, 700)
        for k, (dx, dy, a) in enumerate(pts):
            if i == 0: b += rod(cx+dx, cy+dy, RED if k in res else SKY, a)
            elif i == 1: b += rod(cx+dx, cy+dy, RED, a) if k in res else rod(cx+dx, cy+dy, GREY, a, True)
            else: b += rod(cx+dx, cy+dy, RED, a)
        b += T(cx, 322, s, 16, 600)
        if i < 2: b += L(x0+250, 225, x0+263, 225, w=3, arr=True)
    b += T(400, 392, 'The medicine does not make the resistance gene. It removes the competitors.', 16, 700)
    b += T(400, 418, 'Low, late or missed doses let the less sensitive survive as well.', 16)
    save('mb05-select', 5, 'The antibiotic chooses who survives', 'Three boxes of rod-shaped bacteria. Before treatment most are sensitive and two are resistant. During treatment the sensitive ones are killed and the two resistant ones stay. Some hours later the resistant bacteria fill the whole box.', b, 436)

    # 2 reading a disc plate
    b = T(400, 24, 'Reading a disc sensitivity plate through the closed lid', 21, 700)
    cx, cy = 210, 238
    b += O(cx, cy, 178, '#eef1f5', '#7a8aa0', 4) + O(cx, cy, 164, '#e4cf8f')
    discs = [(-80, -78, 44, 'A'), (78, -84, 30, 'B'), (95, 10, 0, 'C'), (40, 95, 36, 'D'), (-85, 50, 22, 'E')]
    for dx, dy, r, k in discs:
        if r: b += O(cx+dx, cy+dy, r, '#fbf4dc')
    for dx, dy in [(28, 81), (54, 85), (36, 115)]:
        b += O(cx+dx, cy+dy, 3.5, '#b89a45')
    for dx, dy, r, k in discs:
        b += O(cx+dx, cy+dy, 11, '#ffffff', '#7a8aa0', 1.5) + T(cx+dx, cy+dy, k, 14.5, 700)
    x1, x2, y = cx-80-44, cx-80+44, cy-78
    b += L(x1+4, y, x2-4, y, c='#0b2a4d', w=2.5) + L(x1, y-8, x1, y+8, c='#0b2a4d', w=2.5) + L(x2, y-8, x2, y+8, c='#0b2a4d', w=2.5)
    notes = [(110, 'Zone A: measure the diameter', 'in mm, through the disc centre', (cx-80, cy-122)), (200, 'Zone B: smaller, but may still', 'be S for drug B', (cx+108, cy-84)), (290, 'Disc C: no zone. Growth', 'reaches the disc: usually R', (cx+106, cy+10)), (380, 'Zone D: colonies inside.', 'Tell the instructor', (cx+76, cy+105))]
    for ty, a, s, (px, py) in notes:
        b += B(440, ty-34, 348, 74, '#ffffff', 10, SKY, 2) + T(456, ty-12, a, 15.5, 700, INK, 'start') + T(456, ty+14, s, 15, 400, INK, 'start') + L(438, ty, px, py, c='#7a8aa0', w=1.5, dash='5 4')
    b += B(30, 444, 740, 44, NAVY, 10) + T(400, 466, 'Compare each zone with the table for this bacterium and this medicine. Read S, I or R.', 15.5, 600, '#fff')
    save('mb05-plate', 5, 'Reading a disc sensitivity plate', 'A round agar plate with five antibiotic discs. Disc A has a large clear zone with a measuring line across it. Disc B has a smaller zone. Disc C has no zone. Disc D has colonies inside its zone. Each zone is compared with the table for that bacterium and that medicine.', b, 500)
_mic05()

# Chapter 6
def _mic06():
    # MIC201 chapter 6: Ziehl-Neelsen stain, pertussis stages and tests
    RED, PINK = '#c2185b', '#f6c3d3'
    def rodl(x, y, a, c=RED): return f'<g transform="rotate({a} {x} {y})">' + B(x-11, y-2.5, 22, 5, c, 2.5) + '</g>'
    def field(x, y, w, h, bg, cell, cocci, r=10):
        g = B(x, y, w, h, bg, r, '#7a8aa0', 1.5)
        for dx, dy in [(0.22, 0.30), (0.72, 0.70), (0.30, 0.78)]: g += O(x+w*dx, y+h*dy, 13, cell)
        for dx, dy in [(0.55, 0.22), (0.60, 0.30), (0.85, 0.40), (0.12, 0.58), (0.50, 0.85), (0.90, 0.85)]: g += O(x+w*dx, y+h*dy, 4, cocci)
        for dx, dy, a in [(0.45, 0.48, 30), (0.62, 0.55, -20), (0.80, 0.18, 60), (0.20, 0.10, -10)]: g += rodl(x+w*dx, y+h*dy, a)
        return g

    # 1 Ziehl-Neelsen
    b = T(400, 24, 'Why tuberculosis bacteria stay red', 21, 700)
    steps = [('1. Carbol fuchsin', 'Red dye, steamed|5 minutes; do not boil', PINK, '#e57399', RED), ('2. Acid-alcohol', 'Red leaves all other|cells in 2–3 minutes', '#f4f4f4', '#e4e4e4', '#d0d0d0'), ('3. Methylene blue', 'Blue colours the|background, 1 minute', '#d6e6fb', '#7fa6dc', '#2b5fb3')]
    for i, (h, s, bg, cell, co) in enumerate(steps):
        x = 10 + i*196
        b += B(x, 52, 184, 316, SOFT, 12) + T(x+92, 76, h, 16.5, 700) + field(x+17, 96, 150, 150, bg, cell, co) + T(x+92, 296, s, 15)
        b += L(x+185, 210, x+194, 210, w=3, arr=True)
    x = 598
    b += B(x, 52, 192, 316, '#e4f5ec', 12) + T(x+96, 76, '4. Result', 16.5, 700)
    b += O(x+96, 171, 76, '#d6e6fb', '#0b2a4d', 3)
    for dx, dy in [(-40, -30), (35, 30), (-20, 40)]: b += O(x+96+dx, 171+dy, 15, '#7fa6dc')
    for dx, dy in [(10, -45), (45, -10), (-55, 10), (0, 58)]: b += O(x+96+dx, 171+dy, 4.5, '#2b5fb3')
    for dx, dy, a in [(-10, -5, 25), (20, 8, -30), (-30, 20, 70), (25, -30, 10), (8, 30, 45)]: b += rodl(x+96+dx, 171+dy, a)
    b += T(x+96, 296, 'Red rods on blue:|acid-fast bacilli', 15.5, 700, '#14532d')
    b += T(400, 394, 'The waxy wall of mycolic acid holds the red dye when acid removes it from every other cell.', 16, 600)
    save('mb06-zn', 6, 'Why tuberculosis bacteria stay red', 'Four steps of the Ziehl-Neelsen stain. Hot red carbol fuchsin colours everything. Acid-alcohol removes the red from all cells except the waxy tuberculosis rods. Methylene blue colours the background. Result: red rods on a blue background.', b, 412)

    # 2 pertussis stages and tests
    b = T(400, 24, 'Pertussis: when it spreads, and which test works', 21, 700)
    x0, px = 170, 40.0
    def wx(w): return x0 + (w+3)*px
    b += L(wx(-3), 330, wx(12), 330, w=2)
    for w in (-3, 0, 2, 4, 6, 8, 10, 12):
        b += L(wx(w), 330, wx(w), 338, w=2) + T(wx(w), 354, str(w) if w >= 0 else '\u22123', 14.5)
    b += T(wx(4.5), 384, 'Weeks from the first cough', 15.5, 600)
    b += L(wx(0), 60, wx(0), 330, c='#7a8aa0', w=2, dash='6 5')
    rows = [(80, 'Stages'), (150, 'Spreads most'), (210, 'Culture'), (270, 'PCR')]
    for y, n in rows: b += T(158, y+20, n, 16, 700, INK, 'end')
    b += B(wx(-3), 80, wx(0)-wx(-3)-2, 40, '#e5e7eb', 8) + T((wx(-3)+wx(0))/2, 100, 'Incubation', 15)
    b += B(wx(0), 80, wx(2)-wx(0)-2, 40, SUN, 8) + T((wx(0)+wx(2))/2, 100, 'Catarrhal', 15)
    b += B(wx(2), 80, wx(8)-wx(2)-2, 40, HOT, 8) + T((wx(2)+wx(8))/2, 100, 'Paroxysmal: coughing fits', 15, 700, '#2b0b00')
    b += B(wx(8), 80, wx(12)-wx(8), 40, MINT, 8) + T((wx(8)+wx(12))/2, 100, 'Convalescent', 15)
    b += B(wx(0), 150, wx(3)-wx(0), 40, '#fde3de', 8, '#b53c12', 2) + T((wx(0)+wx(3))/2, 170, 'First 3 weeks', 15, 700, '#a92f1d')
    b += B(wx(0), 210, wx(2)-wx(0), 40, SKY, 8) + T(wx(2)+8, 230, 'First 2 weeks', 15, 700, INK, 'start')
    b += B(wx(0), 270, wx(4)-wx(0), 40, NAVY, 8) + T((wx(0)+wx(4))/2, 290, 'Up to 3–4 weeks', 15, 700, '#fff')
    b += T(486, 182, 'Babies: short first stage,', 15, 400, INK, 'start') + T(486, 204, 'apnoea, often no whoop', 15, 400, INK, 'start')
    b += T(486, 260, 'Specimen for both:', 15, 700, INK, 'start') + T(486, 282, 'nasopharyngeal swab', 15, 400, INK, 'start')
    save('mb06-pertussis', 6, 'Pertussis: when it spreads, and which test works', 'A timeline in weeks from the first cough. Incubation before it, then the catarrhal stage for about two weeks, the paroxysmal stage with fits and whoop for up to six weeks, then the convalescent stage. Spread is greatest in the first three weeks. Culture works in the first two weeks, PCR up to three or four weeks, both from a nasopharyngeal swab.', b, 396)
_mic06()

# Chapter 7
def _mic07():
    # MIC201 chapter 7: intestinal infections
    # 7 five F's
    b = T(400, 26, 'From one person\'s stool to another person\'s mouth', 21, 700)
    b += B(18, 178, 140, 96, '#e9d8c4', 14, '#8a5a2b', 3) + T(88, 214, 'Stool', 19, 700) + T(88, 244, 'of an ill|person', 14.5)
    b += B(642, 178, 140, 96, '#fde3de', 14, '#b3261e', 3) + T(712, 214, 'Mouth', 19, 700) + T(712, 244, 'of the next|person', 14.5)
    fs = [('Fingers', 'hands after the toilet'), ('Fluids', 'polluted water'), ('Flies', 'from stool to food'), ('Fields', 'ground, play areas'), ('Food', 'raw, warm for hours')]
    for i, (h, s) in enumerate(fs):
        y = 52+i*74; b += L(158, 226, 300, y+29, c='#8a5a2b', w=3, arr=True) + L(500, y+29, 636, 194+i*16, c='#b3261e', w=3, arr=True)
        b += B(306, y, 188, 58, SOFT, 10, NAVY, 2) + T(400, y+19, h, 17, 700) + T(400, y+41, s, 14.5)
    b += B(222, 44, 16, 378, '#1f7a4d', 6) + B(560, 44, 16, 378, '#1f7a4d', 6)
    b += B(176, 432, 108, 50, '#e4f5ec', 8) + T(230, 457, 'Latrines|for all', 15, 700, '#14532d')
    b += B(468, 432, 200, 50, '#e4f5ec', 8) + T(568, 457, 'Hand washing, safe|water, covered food', 15, 700, '#14532d')
    b += T(88, 330, 'Green bars:|barriers that|stop the way', 14.5, 600, '#14532d')
    save('mb07-froute', 7, 'From stool to mouth', 'Stool of an ill person reaches the mouth of the next person through fingers, fluids, flies, fields and food. Two green barriers stop it: latrines near the stool, and hand washing, safe water and covered food near the mouth.', b, 494)

    # 7 chlorine scale
    b = T(400, 26, 'Reading free chlorine in drinking water', 21, 700)
    for x, f, h, s in [(30, '#f4f8fb', 'Blank', 'water only'), (134, '#ef9cbf', 'Test', '+ DPD tablet')]:
        b += B(x, 60, 46, 160, f, 12, NAVY, 3) + B(x-6, 52, 58, 16, NAVY, 4) + T(x+23, 244, h, 16, 700) + T(x+23, 266, s, 14.5)
    b += L(204, 140, 230, 140, w=3, arr=True) + T(112, 300, 'Match the test|tube to the scale', 14.5, 600)
    cols = ['#ffffff', '#fde6ef', '#fbd0e1', '#f8b6cf', '#f28fb6', '#e45f98', '#c7347a']
    vals = ['0', '0.1', '0.2', '0.3', '0.5', '1.0', '2.0']
    for i, (c, v) in enumerate(zip(cols, vals)):
        x = 240+i*77; b += B(x, 62, 70, 70, c, 8, '#9a9a9a', 1.5) + T(x+35, 152, v, 17, 700)
    b += T(510, 178, 'mg/L of free chlorine', 15)
    b += L(242, 206, 385, 206, c='#b3261e', w=6) + T(313, 236, 'Below 0.2:|not protected', 15, 700, '#b3261e')
    b += L(396, 206, 618, 206, c='#1f7a4d', w=6) + T(507, 236, '0.2 to 0.5: usual|target at collection', 15, 700, '#14532d')
    b += L(550, 290, 773, 290, c=NAVY, w=6, arr=True) + T(660, 320, 'Cholera outbreak:|at least 0.5', 15, 700, NAVY)
    b += T(400, 372, 'Wait at least 30 minutes after adding chlorine. Read the colour at once after mixing.', 15.5, 600)
    save('mb07-chlorine', 7, 'Reading free chlorine in drinking water', 'A blank tube with water only and a pink test tube with a DPD tablet. A colour scale from 0 to 2.0 milligrams per litre: below 0.2 is not protected, 0.2 to 0.5 is the usual target at the point of collection, and in a cholera outbreak at least 0.5.', b, 396)
_mic07()

# Chapter 8
def _mic08():
    # MIC201 chapter 8: blood-borne and sexually transmitted infections
    # 8 needle-stick steps
    b = T(400, 26, 'After a needle-stick: five steps, starting now', 21, 700)
    steps = [('Wash', 'soap and running|water; do not|squeeze or scrub'), ('Report', 'at once, to the|person in charge,|day or night'), ('Assess', 'the wound, the|source patient,|your HBV vaccine'), ('Prevent', 'HIV PEP and|hepatitis B care|if needed'), ('Follow up', 'tests and|support by the|guideline')]
    for i, (h, s) in enumerate(steps):
        x = 14+i*156; b += B(x, 50, 144, 168, SOFT if i else '#e4f5ec', 12, NAVY, 2) + O(x+72, 78, 18, NAVY) + T(x+72, 78, str(i+1), 18, 700, '#fff') + T(x+72, 118, h, 18, 700) + T(x+72, 172, s, 14.5)
        if i < 4: b += L(x+145, 134, x+154, 134, w=3, arr=True)
    b += T(400, 252, 'Time after the needle-stick for starting HIV PEP', 17, 700)
    b += B(60, 272, 200, 34, '#1f7a4d', 6) + B(260, 272, 400, 34, '#f2b630', 0) + B(660, 272, 80, 34, '#b3261e', 6)
    b += T(160, 289, 'Best', 16, 700, '#fff') + T(460, 289, 'Still start, without delay', 16, 700) + T(700, 289, 'Too late', 15, 700, '#fff')
    for x, s in [(60, '0 h'), (260, '24 h'), (660, '72 h')]: b += L(x, 306, x, 318, w=2) + T(x, 334, s, 15, 600)
    b += T(400, 364, 'PEP lasts 28 days. Medicines and doses follow your national guideline.', 15.5, 600)
    save('mb08-needle', 8, 'After a needle-stick', 'Five steps in a row: wash, report, assess, prevent and follow up. Below, a time bar for starting HIV PEP: best within 24 hours, still start without delay up to 72 hours, too late after 72 hours. PEP lasts 28 days.', b, 384)

    # 8 triple packaging
    b = T(400, 26, 'Triple packaging of a patient specimen (Category B)', 21, 700)
    b += B(30, 60, 380, 340, '#e2c08d', 14, '#8a5a2b', 4)
    b += B(78, 104, 236, 254, '#d7ecfb', 22, SKY, 3)
    b += B(118, 140, 156, 190, '#fbf6e9', 30, '#b9a77a', 2) + ''.join(L(132, 158+k*22, 260, 158+k*22, c='#e6dcc0', w=2) for k in range(8))
    b += B(178, 156, 36, 150, '#fff', 10, NAVY, 3) + B(172, 146, 48, 20, '#b3261e', 5) + B(182, 228, 28, 72, '#f3d36b', 6) + B(184, 186, 24, 30, '#fff', 2, '#555', 1)
    b += B(334, 150, 60, 88, '#fff', 4, '#777', 2) + ''.join(L(342, 166+k*14, 386, 166+k*14, c='#9a9a9a', w=2) for k in range(5))
    def badge(x, y, s, f=NAVY): return O(x, y, 15, f, '#fff', 2) + T(x, y, s, 15, 700, '#fff')
    items = [((240, 196), '1', 'Primary tube: leakproof,|closed tightly, labelled', NAVY), ((146, 304), 'A', 'Absorbent material: soaks|up all the liquid', '#8a6d2b'), ((98, 232), '2', 'Secondary bag or tube:|leakproof, sealed', SKY), ((364, 230), 'F', 'Request form: between|layers 2 and 3', '#555'), ((54, 232), '3', 'Outer box: rigid,|one side 100 mm or more', '#8a5a2b')]
    for i, ((x, y), s, txt, f) in enumerate(items): b += badge(x, y, s, f) + badge(462, 88+i*62, s, f) + T(486, 88+i*62, txt, 15, 600, a='start')
    b += T(462, 398, 'Mark on the outer box:', 15, 700, a='start')
    b += P('M506 406 L552 452 L506 498 L460 452 Z', '#fff') + L(506, 406, 552, 452, 506, 498, 460, 452, 506, 406, w=3) + T(506, 452, 'UN3373', 14.5, 700)
    b += T(568, 452, 'BIOLOGICAL SUBSTANCE,|CATEGORY B', 15, 700, a='start')
    save('mb08-triple', 8, 'Triple packaging of a patient specimen', 'A cut-away box: a labelled, leakproof tube wrapped in absorbent material, inside a sealed leakproof bag, with the request form between the bag and a rigid outer box. The outer box carries a diamond with UN3373 and the words Biological Substance, Category B.', b, 510)
_mic08()

# Chapter 9
def _mic09():
    # MIC201 chapter 9: malaria and other blood parasites
    # 9 reading an RDT
    b = T(400, 26, 'Reading a malaria rapid test at the right time', 21, 700)
    cases = [('Negative', 'control line only', (1, 0, 0)), ('P. falciparum', 'or mixed infection', (1, 1, 0)), ('Other species', 'control and pan line', (1, 0, 1)), ('Invalid', 'no control line:|repeat the test', (0, 1, 0))]
    for i, (h, s, ln) in enumerate(cases):
        x = 40+i*188; b += B(x, 54, 156, 262, '#f4f6f8', 20, '#8a8f99', 2) + B(x+62, 84, 52, 140, '#fff', 6, '#9aa0a8', 2)
        for k, (lab, on) in enumerate(zip(['C', 'Pf', 'Pan'], ln)):
            y = 112+k*40; b += T(x+54, y, lab, 14.5, 700, a='end') + L(x+66, y, x+110, y, c='#e9e9ee', w=2)
            if on: b += B(x+66, y-4, 44, 8, '#b3134f', 2)
        b += O(x+88, 270, 20, '#fff', '#9aa0a8', 2) + T(x+88, 270, 'S', 14.5, 700, '#666')
        b += T(x+78, 342, h, 17, 700, '#b3261e' if i == 3 else INK) + T(x+78, 372, s, 14.5)
    b += T(400, 414, 'A faint line counts. C = control, Pf = P. falciparum, Pan = all species, S = sample well.', 15, 600)
    save('mb09-rdt', 9, 'Reading a malaria rapid test', 'Four test cassettes. Only the control line: negative. Control and Pf line: P. falciparum or mixed. Control and pan line: another species. No control line: invalid, repeat the test.', b, 432)

    # 9 thick and thin films
    b = T(400, 26, 'One slide, two films', 21, 700)
    b += B(140, 50, 520, 84, '#eef6fb', 6, '#8aa3b5', 2) + B(140, 50, 74, 84, '#d6d6d6', 6) + T(177, 92, 'Label', 14.5, 700)
    b += O(300, 92, 30, '#c0396b')
    b += P('M384 62 L560 62 Q640 70 646 92 Q640 114 560 122 L384 122 Z', '#e7a3bf')
    b += T(300, 156, 'Thick film: not fixed', 15, 700) + T(515, 156, 'Thin film: fixed in methanol', 15, 700) + T(674, 92, 'feathered|edge', 14.5, 600, '#9b2c5a', a='start') + L(670, 92, 650, 92, c='#9b2c5a', w=2)
    import random
    rnd = random.Random(9)
    used = []
    def inside(cx, cy, r, m):
        while True:
            x, y = cx+rnd.uniform(-r, r), cy+rnd.uniform(-r, r)
            if (x-cx)**2+(y-cy)**2 < (r-m)**2 and all((x-a)**2+(y-c)**2 > 26**2 for a, c in used): used.append((x, y)); return x, y
    b += O(210, 318, 104, '#f5e8f1', NAVY, 3)
    for k in range(5):
        x, y = inside(210, 318, 104, 18); b += O(x, y, 11, '#5b2a86')
    for k in range(16):
        x, y = inside(210, 318, 104, 10); b += O(x, y, 5, 'none', '#6a1b9a', 2.5) + O(x+4, y-3, 2.5, '#b3134f')
    b += O(590, 318, 104, '#fbf3f6', NAVY, 3)
    pts = [(590+dx, 318+dy) for dx in range(-90, 91, 30) for dy in range(-90, 91, 30) if dx*dx+dy*dy < 86*86]
    for j, (x, y) in enumerate(pts):
        b += O(x, y, 13, '#f2b8c8', '#d98aa3', 1.5)
        if j in (4, 11, 19, 26): b += O(x, y, 5, 'none', '#6a1b9a', 2.5) + O(x+4, y-3, 2.5, '#b3134f')
    b += T(210, 446, 'Thick: red cells broken open,|parasites and white cells left', 15, 600)
    b += T(590, 446, 'Thin: one layer of red cells; count|the % with rings, name the species', 15, 600)
    save('mb09-films', 9, 'One slide, two films', 'A slide with a round thick film that is not fixed and a thin film with a feathered edge that is fixed in methanol. Under the microscope the thick film shows parasites and white cells without red cell outlines; the thin film shows one layer of red cells, some with ring-shaped parasites.', b, 480)
_mic09()

# Chapter 10
def _mic10():
    # MIC201 chapter 10: worms from the soil, and the schistosome cycle
    GRN, GRNL = '#1f7a4d', '#e4f5ec'
    def box10(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK): return B(x, y, w, h, f, 12) + T(x+w/2, y+h/2, s, z, k, c)
    def badge10(x, y, n): return O(x, y, 15, GRN, '#fff', 3) + T(x, y, str(n), 16, 700, '#fff')
    def legend10(y, items):
        g = ''
        for i, s in enumerate(items):
            x = 14+i*196; g += B(x, y, 186, 64, GRNL, 10, GRN, 2) + badge10(x+24, y+32, i+1) + T(x+108, y+32, s, 15, 600, '#14532d')
        return g

    # 10 soil worms
    b = T(400, 26, 'Soil worms always pass through the soil', 21, 700)
    b += box10(30, 56, 220, 70, 'Eggs in stool|reach the ground', '#f3e3cf')
    b += box10(290, 56, 220, 70, 'Eggs ripen in warm,|moist soil: about 3 weeks', '#f3e3cf')
    b += box10(540, 56, 210, 70, 'Roundworm: eggs are|swallowed', SUN)
    b += box10(540, 150, 210, 70, 'Hookworm: larvae go|through bare feet', SUN)
    b += box10(540, 262, 210, 70, 'Blood, lungs, coughed|up and swallowed')
    b += box10(290, 262, 220, 70, 'Adult worms live|in the gut', '#fde3de')
    b += L(250, 91, 285, 91, w=3, arr=True) + L(510, 91, 535, 91, w=3, arr=True) + L(522, 91, 522, 185, 535, 185, w=3, arr=True)
    b += L(750, 91, 772, 91, 772, 297, 755, 297, w=3, arr=True) + L(750, 185, 772, 185, w=3)
    b += L(540, 297, 515, 297, w=3, arr=True) + L(290, 297, 140, 297, 140, 131, w=3, arr=True)
    b += T(154, 220, 'Eggs in|stool again', 15, 600, a='start')
    b += T(400, 356, 'No step passes straight from one person to another.', 16, 700)
    b += badge10(270, 91, 1) + badge10(540, 56, 2) + badge10(540, 150, 3) + badge10(290, 262, 4)
    b += legend10(378, ['Latrines|used by all', 'Hand washing,|safe water and food', 'Shoes', 'Regular|deworming'])
    save('mb10-soil', 10, 'Soil worms always pass through the soil', 'A cycle. Eggs in stool reach the ground and ripen in the soil for about three weeks. Roundworm eggs are swallowed; hookworm larvae go through bare feet. Both travel through the blood and lungs and become adult worms in the gut. Four green numbers show where the cycle breaks: latrines, hand washing and safe water, shoes, and regular deworming.', b, 456)

    # 10 schistosome cycle
    b = T(400, 26, 'The schistosome needs a person, fresh water and a snail', 21, 700)
    b += B(14, 262, 772, 158, '#d6ecfb', 14) + T(30, 404, 'Fresh water: rivers, lakes, dams, canals', 15, 600, '#0b4f8a', 'start')
    nodes = [(400, 80, 'Adult worm pairs in veins|of bladder or bowel', '#fde3de'), (640, 165, 'Eggs leave in|urine or stool', '#f3e3cf'), (640, 305, 'Eggs hatch in water;|a larva finds a snail', '#fff'),
             (400, 355, 'The larva multiplies|in the snail', SUN), (160, 305, 'Cercariae swim and|go through the skin', '#fff'), (160, 165, 'Young worms travel|in the blood', '#f3e3cf')]
    for x, y, s, f in nodes: b += box10(x-112, y-32, 224, 64, s, f, 15.5)
    b += L(512, 84, 640, 98, 640, 128, w=3, arr=True) + L(640, 197, 640, 268, w=3, arr=True) + L(640, 337, 640, 355, 517, 355, w=3, arr=True)
    b += L(283, 355, 160, 355, 160, 342, w=3, arr=True) + L(160, 273, 160, 202, w=3, arr=True) + L(160, 133, 160, 98, 283, 84, w=3, arr=True)
    b += B(290, 180, 220, 76, '#b3261e', 12) + T(400, 218, 'Eggs that stay in|the tissue do the harm', 16, 700, '#fff')
    b += L(400, 112, 400, 175, c='#b3261e', w=3, arr=True)
    b += badge10(668, 232, 1) + badge10(512, 355, 2) + badge10(188, 232, 3) + badge10(520, 50, 4)
    b += legend10(436, ['No urine or stool|in the water', 'Snail control', 'Safe water, less|contact with it', 'Praziquantel|for all at risk'])
    save('mb10-schisto', 10, 'The schistosome needs a person, fresh water and a snail', 'A cycle. Adult worm pairs live in the veins of the bladder or bowel. Eggs leave in urine or stool, hatch in fresh water and enter a snail, where the larva multiplies. Swimming cercariae go through the skin and travel in the blood. Eggs that stay in the tissue do the harm. Green numbers show where the cycle breaks: no urine or stool in the water, snail control, safe water and less contact, and praziquantel.', b, 514)
_mic10()

# Chapter 11
def _mic11():
    # MIC201 chapter 11: Gram stain of CSF and pus, and newborn danger signs
    import math
    PUR, PNK, WBC, WBN = '#4b1f7a', '#d9466f', '#f7d6de', '#9c3d6b'
    def ell(cx, cy, rx, ry, f, a=0): return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({a} {cx:.1f} {cy:.1f})"/>'
    def wcell(cx, cy, r=24):
        g = O(cx, cy, r, WBC, '#c98aa2', 2)
        for dx, dy in [(-8, -5), (3, -9), (9, 3), (-3, 7)]: g += O(cx+dx, cy+dy, 6.5, WBN)
        return g

    # 11 Gram stain fields
    b = T(400, 26, 'Four germs as they look under oil immersion', 21, 700)
    cx = [100, 300, 500, 700]; cy = 150; R = 86
    for x in cx: b += O(x, cy, R, '#fdf3f6', NAVY, 3)
    # staphylococci: grape clusters
    for gx, gy in [(-40, -38), (22, -44), (-18, 14), (38, 28), (-50, 44), (8, 58)]:
        for k in range(7):
            a = k*0.9; r = 0 if k == 0 else 9
            b += O(cx[0]+gx+r*math.cos(a), cy+gy+r*math.sin(a), 4.6, PUR)
    b += wcell(cx[0]+46, cy-8, 20)
    # pneumococci: lance-shaped pairs
    for gx, gy, a in [(-46, -30, 20), (10, -52, -30), (40, -10, 60), (-30, 22, -10), (20, 40, 35), (-58, 52, 80), (52, 46, -50)]:
        b += ell(cx[1]+gx-5*math.cos(math.radians(a)), cy+gy-5*math.sin(math.radians(a)), 6, 3.6, PUR, a) + ell(cx[1]+gx+5*math.cos(math.radians(a)), cy+gy+5*math.sin(math.radians(a)), 6, 3.6, PUR, a)
    b += wcell(cx[1]-4, cy+2, 22)
    # meningococci: bean pairs, many inside white cells
    for wx, wy in [(-30, -26), (28, 22)]:
        b += wcell(cx[2]+wx, cy+wy, 30)
        for dx, dy in [(-12, 14), (12, -16), (16, 12)]: b += ell(cx[2]+wx+dx-3.6, cy+wy+dy, 3.4, 5, PNK) + ell(cx[2]+wx+dx+3.6, cy+wy+dy, 3.4, 5, PNK)
    for dx, dy in [(40, -48), (-56, 40), (-8, 62), (58, -12)]: b += ell(cx[2]+dx-3.6, cy+dy, 3.4, 5, PNK) + ell(cx[2]+dx+3.6, cy+dy, 3.4, 5, PNK)
    # Haemophilus: small pink rods
    for dx, dy, a in [(-50, -30, 10), (-20, -55, 70), (14, -36, -20), (44, -50, 40), (-60, 10, -60), (-30, 30, 20), (6, 4, 80), (36, 18, -10), (60, 0, 50), (-10, 56, -35), (30, 55, 15), (-44, 60, 60)]:
        b += ell(cx[3]+dx, cy+dy, 6.5, 2.8, PNK, a)
    b += wcell(cx[3]+2, cy-6, 20)
    for x, h, s in [(cx[0], 'Staphylococcus', 'Purple grape clusters|pus, boils, wounds'), (cx[1], 'Pneumococcus', 'Purple pairs like|lances: CSF, sputum'), (cx[2], 'Meningococcus', 'Pink bean pairs, often|inside white cells: CSF'), (cx[3], 'Haemophilus (Hib)', 'Small pink rods:|CSF of young children')]:
        b += T(x, cy+R+26, h, 17, 700) + T(x, cy+R+66, s, 15)
    b += B(170, 344, 460, 44, '#fff', 10, NAVY, 2) + O(196, 366, 9, PUR) + T(212, 366, 'Purple: Gram-positive', 16, 600, a='start') + O(420, 366, 9, PNK) + T(436, 366, 'Pink: Gram-negative', 16, 600, a='start')
    save('mb11-gram', 11, 'Four germs as they look under oil immersion', 'Four round microscope fields. Staphylococcus: purple cocci in grape clusters. Pneumococcus: purple pairs shaped like lances. Meningococcus: pink pairs shaped like beans, many inside white cells. Haemophilus: small pink rods. Purple means Gram-positive and pink means Gram-negative.', b, 402)

    # 11 newborn danger signs
    b = T(400, 26, 'A young infant with any one of these signs needs help now', 21, 700)
    tiles = [('Not feeding well', 'or cannot feed at all', SOFT), ('Convulsions', 'watch face and limbs', SOFT), ('Breathing 60+', 'count a full minute', SOFT), ('Severe chest|indrawing', 'lower chest goes in', SOFT),
             ('Fever 38 °C+', 'some charts: 37.5 °C', '#fde3de'), ('Cold: below|35.5 °C', 'armpit temperature', '#dcecff'), ('Moves only when|touched', 'or does not move', SOFT)]
    for i, (h, s, f) in enumerate(tiles):
        x = 14+i*196 if i < 4 else 112+(i-4)*196; y = 52 if i < 4 else 184
        b += B(x, y, 182, 120, f, 12) + O(x+22, y+22, 13, '#b3261e') + T(x+22, y+22, str(i+1), 15, 700, '#fff') + T(x+91, y+60, h, 16.5, 700) + T(x+91, y+102, s, 14.5)
    b += B(14, 318, 772, 128, NAVY, 14) + T(400, 342, 'One sign is enough. Do not wait for tests:', 18, 700, '#fff')
    for i, s in enumerate(['First antibiotic|dose by guideline', 'Keep warm:|skin-to-skin', 'Breastfeed if|the baby can', 'Refer urgently|with a note']):
        x = 30+i*190; b += B(x, 362, 172, 70, '#fff', 10) + T(x+86, 397, s, 16, 700)
        if i < 3: b += L(x+174, 397, x+186, 397, c='#fff', w=3)
    save('mb11-danger', 11, 'A young infant with any one of these signs needs help now', 'Seven red-numbered signs: not feeding well, convulsions, breathing 60 or more a minute, severe chest indrawing, fever of 38 degrees or more, temperature below 35.5 degrees, and moving only when touched. Below, the actions: first antibiotic dose by the guideline, keep warm skin-to-skin, breastfeed if the baby can, and refer urgently.', b, 460)
_mic11()

# Chapter 12
def _mic12():
    # MIC201 chapter 12: One Health, and rabies exposure categories
    def oc(x, y, r, f, s): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" fill-opacity="0.55" stroke="{s}" stroke-width="3"/>'

    # 12 One Health
    b = T(400, 26, 'One Health: three sectors, one set of infections', 21, 700)
    b += oc(285, 210, 165, '#9cc8f2', SKY) + oc(515, 210, 165, '#9fdcc0', '#1f7a4d') + oc(400, 395, 165, '#ffe08a', '#b8860b')
    b += T(200, 160, 'People', 19, 700, NAVY) + T(200, 206, 'nurses, clinics,|schools, homes', 15)
    b += T(600, 160, 'Animals', 19, 700, '#14532d') + T(600, 206, 'vets, herders,|markets, dogs', 15)
    b += T(400, 478, 'Environment', 19, 700, '#6b4e00') + T(400, 512, 'water, soil, rain, mosquitoes', 15)
    b += T(400, 168, 'Rabies,|brucellosis', 14.5, 600)
    b += T(312, 340, 'Cholera,|schistosomes', 14.5, 600) + T(490, 340, 'Anthrax,|Rift Valley|fever', 14.5, 600)
    b += B(342, 252, 116, 38, NAVY, 19) + T(400, 271, 'One Health', 16, 700, '#fff')
    b += B(14, 578, 772, 44, NAVY, 10) + T(400, 600, 'Share information early. Act together.', 18, 700, '#fff')
    save('mb12-onehealth', 12, 'One Health: three sectors, one set of infections', 'Three overlapping circles: people, animals and environment. Where people and animals overlap: rabies and brucellosis. People and environment: cholera and schistosomes. Animals and environment: anthrax spores and Rift Valley fever. In the middle: One Health. Below: share information early and act together.', b, 636)

    # 12 rabies categories
    b = T(400, 26, 'Rabies: wash first, then decide by category', 21, 700)
    b += B(14, 50, 772, 64, '#dff0fb', 12, SKY, 2) + O(52, 82, 20, SKY) + P('M52 68 Q40 84 46 90 Q52 98 58 90 Q64 84 52 68Z', '#fff')
    b += T(420, 82, 'Every exposure: wash with soap and running water|for at least 15 minutes, at once', 17, 700, NAVY)
    for i, (h, f, c, e, a) in enumerate([('Category I', '#e4f5ec', '#1f7a4d', 'Touching or feeding|an animal; licks on|intact skin', 'Wash the skin.|No vaccine needed'),
                                        ('Category II', '#fff1c9', '#b8860b', 'Nibbling of bare skin;|small scratches|without bleeding', 'Wash the wound.|Vaccine at once'),
                                        ('Category III', '#fde3de', '#b3261e', 'Bites or scratches through|the skin; licks on broken|skin, eyes or mouth; bats', 'Wash the wound.|Vaccine at once +|immunoglobulin')]):
        x = 14+i*262; b += B(x, 132, 248, 300, f, 14, c, 3) + B(x, 132, 248, 44, c, 14) + B(x, 160, 248, 16, c, 0) + T(x+124, 154, h, 19, 700, '#fff')
        b += T(x+124, 236, e, 15.5) + L(x+24, 298, x+224, 298, c=c, w=2) + B(x+18, 314, 212, 100, '#fff', 10) + T(x+124, 364, a, 16.5, 700, c if i else '#14532d')
        if i < 2: b += L(x+250, 282, x+258, 282, w=3, arr=True)
    b += T(400, 458, 'Start at once. Never wait to see whether the animal becomes ill.', 17, 700)
    save('mb12-rabies', 12, 'Rabies: wash first, then decide by category', 'A blue bar: every exposure is washed with soap and running water for at least 15 minutes. Three columns. Category I, touching or feeding or licks on intact skin: wash, no vaccine. Category II, nibbling or small scratches without bleeding: wash and vaccine at once. Category III, bites or scratches through the skin, licks on broken skin or mucosa, or bat contact: wash, vaccine at once and immunoglobulin.', b, 478)
_mic12()
