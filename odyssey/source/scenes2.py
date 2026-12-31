"""Scenes: the Cyclops, Circe, the Land of the Dead, the Sirens."""
from kit import *
from scenes1 import cafe_front, clockface, interior, little_man, swirl, table


# ------------------------------------------------------------------------------------------------ the Cyclops
def cave(p, t, fire=1.0):
    sky(p, "#1a0f0c", "#2c1711", "#3a1f16")
    glow(p, 420, 760, 900, "#e0762f", .42 * fire * (.92 + .08 * math.sin(t * 9)))
    rnd = random.Random(8)
    for i in range(17):
        x = i * 124 - 20
        h = rnd.uniform(60, 230)
        fill(p, smooth([(x - 70, -20), (x - 26, h * .5), (x, h), (x + 24, h * .5), (x + 70, -20)]), "#120a08")
    path = smooth([(-60, 800), (400, 776), (1000, 800), (1500, 772), (2000, 800)])
    path.lineTo(2000, 960); path.lineTo(-60, 960); path.closeSubpath()
    fill(p, path, "#1c100c", CLAY, 3)


PRODUCTS = (("tent", "Tent", True), ("toy", "Chew toy", True), ("feeder", "Bird feeder", True), ("pack", "Backpack", False))


def product(p, kind, x, y, s=1.0):
    with at(p, x, y, s):
        if kind == "tent":
            fill(p, poly([(-70, 0), (0, -96), (70, 0)]), "#8f9a9c", INK, 4)
            fill(p, poly([(-20, 0), (0, -62), (20, 0)]), INK)
            line(p, 0, -96, 0, -110, INK, 4)
        elif kind == "toy":
            for dx in (-34, 34):
                dot(p, dx, -52, 19, "#d9806a", line_=INK, w=4); dot(p, dx, -26, 19, "#d9806a", line_=INK, w=4)
            rect(p, -36, -52, 72, 26, "#d9806a"); line(p, -28, -52, 28, -52, INK, 4); line(p, -28, -26, 28, -26, INK, 4)
        elif kind == "feeder":
            rect(p, -30, -70, 60, 54, CLAY_L, 3, INK, 4)
            fill(p, poly([(-50, -68), (0, -108), (50, -68)]), WINE, INK, 4); rect(p, -48, -18, 96, 12, WINE, 2, INK, 3)
            dot(p, 0, -44, 12, INK)
        else:
            stroke(p, smooth([(-16, -96), (0, -114), (16, -96)]), INK, 6)
            rect(p, -36, -98, 72, 96, GREEN_L, 20, INK, 4); rect(p, -26, -46, 52, 38, mix(GREEN_L, INK, .25), 8, INK, 3)
            line(p, -36, -62, 36, -62, INK, 3)


def sheep(p, x, y, s, kind, t, i, bad=0.0, tag=None, tag_k=0.0):
    """A best seller, in wool."""
    b = 4 * math.sin(t * 2 + i)
    with at(p, x, y + b * .3, s):
        for lx in (-50, -26, 28, 52):
            limb(p, [(lx, -34, 8), (lx + 3 * math.sin(t * 3 + lx), 0, 6)], INK, CLAY_L, 1.5)
        wool = mix("#efe0c4", RED, bad * .75)
        path = QPainterPath(); path.setFillRule(Qt.WindingFill)
        for a in range(12):
            an = a / 12 * 6.283
            path.addEllipse(P(math.cos(an) * 80, -90 + math.sin(an) * 50), 31, 29)
        path.addEllipse(P(0, -90), 86, 58)
        stroke(p, path, INK, 7); fill(p, path, wool)
        fill(p, smooth([(88, -150), (128, -146), (146, -112), (126, -90), (96, -104)], True), INK, CLAY_L, 2.4)
        dot(p, 122, -128, 5, CREAM); fill(p, poly([(92, -146), (72, -158), (90, -132)]), INK, CLAY_L, 2)
        product(p, kind, -4, -56, .72)
        if tag and tag_k > .02:
            with at(p, 8, -8, pop(tag_k)):
                line(p, 0, -56, 0, -20, GOLD, 4)
                rect(p, -92, -22, 184, 54, CREAM, 8, INK, 3)
                text(p, 0, 5, tag, 32, INK, CAPS, bold=True)


def giant(p, x, y, s, t, look, mouth, stroke_=0.0, admire=0.0):
    """Bust of the Cyclops, leaning into the picture from the right."""
    skin = "#b7613a"
    with at(p, x, y, s):
        fill(p, smooth([(-330, 40), (-300, -210), (-150, -300), (150, -300), (330, -190), (380, 40)], True), "#5a3a26", INK, 6)
        for i in range(12):
            line(p, -260 + i * 50, -200 + (i % 3) * 20, -272 + i * 50, -150 + (i % 3) * 20, col(INK, .5), 5)
        ang = 14 * math.sin(t * 1.6) * stroke_
        h1 = reach((-250, -160), -62 + ang, 210)
        limb(p, [(-250, -160, 62), (*h1, 46), (h1[0] - 80, h1[1] + 40 + ang, 40)], skin, INK, 5)
        with at(p, 0, -290, 1, rot=2 * math.sin(t * .9) - 4 * admire):
            j = mouth * 34
            fill(p, smooth([(-150, -40), (-176, -200), (-110, -330), (20, -366), (150, -310), (190, -170), (150, -20), (0, 40 + j)], True), skin, INK, 6)
            fill(p, smooth([(-150, -60), (-120, -76), (0, -60 + j * .3), (120, -76), (160, -40), (110, 70 + j), (0, 110 + j), (-110, 70 + j)], True), "#24130e", INK, 6)
            fill(p, smooth([(-62, -48), (0, -62), (62, -48), (40, -30 + j), (0, -24 + j), (-40, -30 + j)], True), "#5a1512", INK, 5)
            for d in (-34, 26):
                rect(p, d, -56, 16, 18, CREAM, 2, INK, 2)
            for i in range(9):
                with at(p, -130 + i * 34, -304 - 48 * math.sin(i / 8 * math.pi), 1, rot=-50 + i * 12):
                    fill(p, smooth([(-24, 20), (0, -58), (24, 20)], True), "#24130e", INK, 4)
            fill(p, smooth([(-8, -128), (-38, -86), (0, -74), (38, -86), (8, -128)], True), mix(skin, INK, .15), INK, 5)
            blink = (t % 4.6) < .12
            eye(p, 0, -190, 88, look, blink)
            if not blink:
                text(p, look * 44, -194, "€", 44, GOLD, SANS)
            stroke(p, smooth([(-96, -248), (0, -286 + 8 * math.sin(t)), (96, -248)]), "#24130e", 22)


def cyc_cave(p, t, c):
    cave(p, t)
    m = c.talk("C")
    st = c.k("herd", .8)
    giant(p, 1400, 880, 1.08, t, -.5, m, st)
    k = c.k("revenue", .3)
    if k:
        q = c.since("revenue")
        a = 1 if q < 1.4 else clamp(1 - (q - 1.4) / .8)
        with at(p, 640 + 5 * math.sin(t * 40) * max(0, 1 - q), 250, .6 + .4 * pop(q / .4), alpha=a):
            text(p, 0, 0, "REVENUE", 190, GOLD, CAPS, bold=True, spacing=10, halo=INK)
    for i, (kind, name, bad) in enumerate(PRODUCTS):
        q = c.k("herd", .7, i * .25)
        if q:
            sheep(p, lerp(-200, 250 + i * 235, q), 884, .92, kind, t, i)
    person(p, 170, 700 if st else 850, .62 if st else .8, "odysseus", "stand" if t > 4 else walk(t), 1, 0, t) if st < .1 else None
    if c.since("other") > -.2:                                     # she whispers from the dark
        a = c.k("other", .5, -.2)
        glow(p, 190, 480, 330, GOLD, .4 * a)
        person(p, 150, 690, .85, "athena", "talk", 1, c.talk("A"), t, 1, alpha=a)
        person(p, 420, 690, .78, "odysseus", "think", -1, 0, t, alpha=a)


def cyc_numbers(p, t, c):
    sky(p, "#1a0f0c", "#2c1711")
    meander(p, 0, 20, W, 4, "#8a4a2c")
    tf = c.k("threefour", .7)
    if tf < 1:
        with at(p, 0, 0, 1, alpha=1 - tf):
            product(p, "tent", 330, 640, 3.3)
            text(p, 330, 730, "The tent", 52, CREAM, CAPS, bold=True)
            b = c.k("tent", .6, 1.8)
            for i in range(8):                                 # one in eight comes back
                x = 160 + i * 50
                if b:
                    product(p, "tent", x, 850 - (14 * abs(math.sin(t * 3)) if i == 5 else 0), .34)
                    if i == 5:
                        stroke(p, smooth([(x + 22, 800), (x + 6, 776), (x - 18, 796)]), RED, 6)
                        fill(p, poly([(x - 28, 788), (x - 22, 808), (x - 6, 794)]), RED)
            # price, less what the sale really costs, per tent
            x0, y0, sc = 760, 700, 24.0
            steps = (("price", 21.59, 0, CLAY_L, "twice", 1.6), ("purchase", 14.80, 1, "#7a5a48", "twice", 3.0),
                     ("returns and handling", 4.01, 1, RED, "tent", 2.0), ("what is left", 2.78, 0, GREEN_L, "tent", 4.6))
            run = 0
            for i, (lab, v, down, cc, cue, d) in enumerate(steps):
                q = c.k(cue, .8, d)
                if not q:
                    continue
                top = 21.59 if i == 0 else run if down else v
                run = 21.59 if i == 0 else run - v if down else run
                x = x0 + i * 270
                rect(p, x, y0 - top * sc, 190, v * sc * q, cc, 4, INK, 3)
                text(p, x + 95, y0 - top * sc - 34, ("–" if down else "") + f"€{v:.2f}", 46, CREAM, CAPS, bold=True, a=q)
                block(p, x + 95, y0 + 48, lab, 32, 230, CREAM, a=q)
            line(p, x0 - 20, y0, x0 + 1020, y0, CREAM, 4)
            s = c.k("sixty", .7, 1.0)
            if s:
                bignum(p, 1590, 210, "–€60,927", s, 130, RED)
                text(p, 1590, 306, "a year, after rent and overhead", 38, CREAM, italic=True, a=s)
    if tf:
        with at(p, 0, 0, 1, alpha=tf):
            text(p, 960, 130, "THE FOUR BEST SELLERS", 50, CREAM, CAPS, bold=True, spacing=5)
            for i, (kind, name, bad) in enumerate(PRODUCTS):
                q = c.k("threefour", .4, .8 + i * .35) if bad else 0
                sheep(p, 330 + i * 420, 700, 1.5, kind, t, i, q)
                text(p, 330 + i * 420, 770, "loses money" if q > .5 else "" if bad else "earns money", 38, RED if bad else GREEN_L, CAPS, bold=True)


def cyc_nobody(p, t, c):
    cave(p, t)
    giant(p, 1450, 880, 1.0, t, -.6, c.talk("C"), 0)
    named = c.k("names", .6)
    gone = c.k("names", 1.4, 3.2)
    for i, (kind, name, bad) in enumerate(PRODUCTS):
        x = 430 + i * 215
        if i == 0:
            x -= 900 * gone
        sheep(p, x, 900, .84, kind, t, i, 0, ("Nobody", ("Maria", "Petros", "Eleni", "Maria")[i])[named > .5],
              c.k("nobody", .4, .5 + i * .12) if named <= .5 else c.k("names", .5, .5 + i * .3))
    person(p, 150, 896, 1.12, "odysseus", "talk" if c.talk("O") > .04 else "point" if named else "stand", 1, c.talk("O"), t)
    k = c.k("nobody", .35)
    if k and not named:
        with at(p, 560, 260, .7 + .3 * pop(k), alpha=k):
            text(p, 0, 0, "NOBODY", 170, CREAM, CAPS, bold=True, spacing=12, halo=INK)


def cyc_leave(p, t, c):
    sky(p, "#2a1420", "#8a3a34", "#e08a4a")
    glow(p, 1400, 420, 700, GOLD, .5)
    with at(p, 1420, 330, 1, rot=-2):
        text(p, 0, 0, "REVENUE", 170, GOLD, CAPS, bold=True, spacing=10, halo=INK)
    island(p, 1500, 720, 1000, 230, "#1c100c", 9)
    with at(p, 1500, 715, .42):
        giant(p, 0, 0, 1, t, 0, 0, 0, 3)
    sea(p, 700, t, "#5a2a3a", "#1d0f1c", 9, 5, .9)
    ship(p, 700 - t * 46, 790, .95, t, row=1, flip=True, tilt=1.5 * math.sin(t), crew=[("crew1", -130, "steer", 0), ("crew2", -50, "stand", 0), ("odysseus", 120, "point", 0)])


# ------------------------------------------------------------------------------------------------ Circe
def drape(p, y=0, c="#4a1c4e"):
    for i in range(12):
        x = i * 175
        fill(p, smooth([(x - 10, y), (x + 40, y + 120), (x + 88, y + 150), (x + 136, y + 120), (x + 186, y)]), c, col(GOLD, .5), 3)


def report(p, x, y, s, k):
    with at(p, x, y, s, alpha=min(1, k * 2)):
        h = 300 * k
        rect(p, -120, -150, 240, h, CREAM, 3, INK, 3)
        rect(p, -132, -164, 264, 22, "#8a5a2c", 10, INK, 3)
        if k > .7:
            for i, v in enumerate((60, 96, 74, 130)):
                rect(p, -88 + i * 46, 40 - v, 34, v, (CLAY, WINE, GOLD, GREEN_L)[i], 0, INK, 2)
            for i in range(4):
                line(p, -88, 66 + i * 18, 60 + (i * 37) % 40, 66 + i * 18, col(INK, .6), 4)
        rect(p, -132, -158 + h, 264, 22, "#8a5a2c", 10, INK, 3)


def circe_hall(p, t, c):
    sky(p, "#1d0d22", "#3a1a40", "#5a2850")
    drape(p)
    for x in (120, 1800):
        column(p, x, 850, 640, 80, "#6b3a6e")
    rect(p, 0, 846, W, 90, "#2a1230", 0, GOLD, 2)
    glow(p, 1250, 420, 520, GOLD, .3)
    raise_ = c.k("host", .8, 3.4)
    hd = person(p, 1360, 860, 1.35, "circe", blend("hold", ((112, 26), (10, 20), (6, 0), (-7, 0), 0, -4), raise_), -1, 0, t, 1)
    hx, hy = hd["a"]
    _cup = lambda: (p.save(), p.translate(hx, hy), p.scale(1.35, 1.35), __import__("kit").cup(p, 0, 0), p.restore())
    _cup()
    k = c.k("host", .8, 4.2)
    if k:
        for i in range(22):
            q = (t * .6 + i / 22) % 1
            dot(p, lerp(hx, 940, q) + 40 * math.sin(q * 9 + i), hy - 60 * math.sin(q * 3.14) + 40 * q, 5 * (1 - q) + 2, col(GOLD, .8 * (1 - q)))
        report(p, 860, 390 + 8 * math.sin(t * 1.6), 1.25, k)
    table(p, 520, 860, 260, "#5a2850")
    person(p, 430, 864, 1.25, "odysseus", "sit", 1, 0, t)
    if c.k("never"):
        text(p, 480, 330, "?", 130, col(CREAM, .5 * c.k("never")), CAPS, bold=True)


def plug(p, x, y, s=1.0, ang=0):
    with at(p, x, y, s, rot=ang):
        rect(p, -11, -10, 22, 24, CREAM, 4, INK, 2.5)
        for d in (-5, 5):
            rect(p, d - 2, 14, 4, 13, GOLD)


def circe_yard(p, t, c):
    sky(p, "#160a1a", "#2a1230", "#43203e")
    stars(p, t, 5, 70, 300)
    rect(p, 0, 800, W, 140, "#1c0d20", 0, GOLD, 2)
    for x, lab in ((190, "SALES"), (1730, "SHEET")):
        rect(p, x - 150, 360, 300, 442, "#241018", 14, CLAY, 5)
        rect(p, x - 112, 400, 224, 120, "#9fe3cf", 6)
        text(p, x, 460, lab, 50, INK, SANS)
        for i in range(6):
            dot(p, x - 90 + i * 36, 560, 9, [GREEN_L, GOLD, RED][(i + int(t * 3)) % 3])
        for i in range(5):
            line(p, x - 100, 610 + i * 32, x + 100, 610 + i * 32, col(CLAY, .5), 4)
    curse = c.k("cables", 1.0, .9)
    n = 6
    for i in range(n):
        x = 440 + i * 208
        busy = 1.0 if c.since("copy") > -.4 else .3
        ph = t * 3.2 * busy + i * 1.1
        ps = ((60 + 34 * math.sin(ph), 26), (52 + 34 * math.cos(ph), 26), (10 * math.sin(ph), 0), (-10 * math.sin(ph), 0), 6 * math.sin(ph), 4)
        m = max(c.talk("M1") if i == 1 else 0, c.talk("M2") if i == 3 else 0)
        ax = x - 24                                               # the cord
        cab = [(ax, 690), (ax - 60, 660 + 20 * math.sin(ph)), (ax - 110, 740), (ax - 190, 700)]
        if curse:
            stroke(p, smooth(cab), INK, 15); stroke(p, smooth(cab), mix(CREAM, GOLD, .5 + .5 * math.sin(t * 6 - i)), 9)
            plug(p, ax - 190, 700, 1.2 * curse, 100)
        person(p, x, 836, 1.08, ("crew1", "crew2", "crew3")[i % 3], ps, 1, m, t, i, pig=1 if c.since("behind") > 3.1 else 0)
    for i in range(12):                                          # numbers carried from hand to hand
        q = (t * .11 + i / 12) % 1
        x, y = lerp(320, 1600, q), 672 - 26 * abs(math.sin(q * 18))
        rect(p, x - 30, y - 24, 60, 46, CLAY_L, 4, INK, 3)
        text(p, x, y, str((i * 37 + 11) % 90 + 10), 28, INK, CAPS, bold=True)
    d = c.k("tendays", .4)
    if d:
        for i in range(30):
            q = c.k("tendays", .25, .15 + i * .1)
            on = i < 10 and q > .5
            x, y = 560 + (i % 10) * 82, 90 + (i // 10) * 76
            rect(p, x, y, 70, 64, RED if on else col(CREAM, .16), 6, col(CREAM, .6), 2, )
            text(p, x + 35, y + 32, str(i + 1), 28, CREAM if on else col(CREAM, .6), CAPS, bold=True)


def loom(p, x, y, s, k, t, wrong=0.0):
    with at(p, x, y, s):
        for f in (-1, 1):
            rect(p, f * 250 - 13, -620, 26, 630, "#6b3f25", 4, INK, 4)
        rect(p, -290, -630, 580, 26, "#6b3f25", 8, INK, 4)
        for i in range(27):
            xx = -216 + i * 16.6
            line(p, xx, -604, xx, -40, col(CREAM, .5), 2)
            rect(p, xx - 4, -44, 9, 26, CLAY, 3, INK, 1.2)
        rows, h = 14, 34
        for r_ in range(rows):
            for q in range(9):
                f = clamp(k * rows * 9 - (r_ * 9 + (q if r_ % 2 == 0 else 8 - q)))
                if f <= 0:
                    continue
                bar = (q % 2 == 1) and r_ >= 13 - (3, 6, 5, 9)[q // 2]
                cc = (GOLD, CLAY, GREEN_L, WINE)[q // 2] if bar else ("#e9dcc0" if (q + r_) % 2 else "#d8c4a0")
                if wrong and (r_, q) in ((4, 3), (4, 7)):
                    cc = mix(cc, RED, wrong)
                xx = -218 + q * 48.5
                rect(p, xx, -600 + r_ * h, 48.5 * f, h - 1, cc)


def circe_loom(p, t, c):
    night = c.k("unweave", 1.0)
    sky(p, mix("#8ab0b8", "#0b1524", night), mix("#e0b07a", "#1a2440", night), mix("#c9713d", "#2a2440", night))
    if night > .3:
        stars(p, t, 6, 90, 460, night); moon(p, 300, 190, 56, a=night)
    else:
        sun(p, 300, 210, 70, t)
    sea(p, 640, t, mix("#4a8090", "#16304a", night), mix("#2a5060", "#0c1626", night), 5, 3, .5, deco=False)
    rect(p, 0, 800, W, 140, mix("#6b3a22", "#1a1418", night), 0, GOLD, 2)
    k = clamp(c.since("weave") / 6.2) if not night else clamp(1 - (c.since("unweave") - 1.6) / 3.4)
    loom(p, 1130, 850, 1.12, k, t, c.k("unweave", .4, .5))
    a = 40 + 26 * math.sin(t * 5)
    person(p, 740, 866, 1.35, "penelope", ((70 + a * .4, 20), (62 - a * .3, 24), (6, 0), (-6, 0), 2, 0), 1, 0, t, 2)
    if night > .5:
        glow(p, 640, 560, 280, GOLD, .4)
        text(p, 1680, 330, "4.31 ≠ 4.28", 74, RED, CAPS, bold=True, a=c.k("unweave", .5, .8) * clamp(5 - c.since("unweave")), halo=INK)


CODE = ("def check(rows):", "    for r in rows:", "        if not r.customer:", "            reject(r, 'no customer')", "        if r.paid < r.issued:",
        "            reject(r, 'paid too early')", "        if r.number in seen:", "            reject(r, 'paid twice')", "", "check(load('sales'))", "write('report.xlsx')")


def circe_code(p, t, c):
    sky(p, "#10202a", "#1d3a44", "#2f5a5a")
    rect(p, 0, 800, W, 140, "#12262c", 0, GOLD, 2)
    owl(p, 1780, 802, 1.2, t)
    table(p, 470, 860, 300)
    person(p, 440, 866, 1.35, "telemachus", "type", 1, c.talk("T"), t, 3)
    laptop(p, 570, 762, 1.7)
    on = c.k("cure", .7, 3.2)
    if tablet(p, 880, 80, 820, 690, on, "THE PROGRAM"):
        n = clamp((c.since("program") + .4) / 5.4) * sum(len(x) + 2 for x in CODE)
        for i, s_ in enumerate(CODE):
            m = int(clamp(n, 0, len(s_)))
            n -= len(s_) + 2
            text(p, 930, 172 + i * 34, s_[:m], 27, GOLD if "reject" in s_ else CREAM, "Consolas", align="l")
    r_ = c.k("same", .6, 1.8)
    if r_:
        with at(p, 1290, 654, 1, alpha=r_):
            rect(p, -360, -90, 720, 180, "#2a1210", 10, RED, 4)
            text(p, 0, -48, "rejected: 11 rows", 38, RED, CAPS, bold=True)
            for i, s_ in enumerate(("7  no customer", "3  paid before they were issued", "1  same invoice, twice")):
                text(p, -300, -4 + i * 36, s_, 29, CREAM, align="l")


ROOMS = (("r1", "AS IT ARRIVED", "#b0703a"), ("r2", "CLEANED, CONNECTED", "#c9d0d4"), ("r3", "READY FOR QUESTIONS", GOLD))


def circe_rooms(p, t, c):
    sky(p, "#14283a", "#3a5a6a", "#e0a06a")
    sea(p, 700, t, "#2f5a6a", "#16303c", 5, 4, .6)
    rect(p, 150, 800, 1620, 130, "#1c1311", 6, CLAY, 4)
    k = c.k("rooms", 1.2)
    with at(p, 0, 900 * (1 - k)):
        fill(p, poly([(170, 330), (960, 96), (1750, 330)]), CLAY, INK, 5)
        fill(p, poly([(330, 312), (960, 128), (1590, 312)]), "#6b3a22", INK, 3)
        cedar(p, 960, 310, .86, GREEN_L)
        rect(p, 190, 330, 1540, 40, CLAY, 0, INK, 4)
        for i, (cue, lab, cc) in enumerate(ROOMS):
            x = 230 + i * 490
            q = c.k(cue, .6)
            rect(p, x, 376, 474, 424, mix("#1c1311", cc, .2 * q), 0, INK, 4)
            glow(p, x + 237, 560, 300, cc, .35 * q)
            text(p, x + 237, 424, lab, 31, mix("#6a5a50", CREAM, q), CAPS, bold=True, spacing=2)
            p.save(); p.setClipRect(QRectF(x, 440, 474, 360), Qt.IntersectClip)
            if q:
                rnd = random.Random(i + 3)
                for j in range(24):
                    gx, gy = x + 74 + (j % 6) * 65, 510 + (j // 6) * 72
                    if i == 0:
                        gx += rnd.uniform(-34, 34); gy += rnd.uniform(-24, 24)
                    sh = (j * 5 + 1) % 3 if i < 2 else j // 6 % 3
                    cx_ = [(CLAY, CREAM, WINE)[(j * 7) % 3], (CLAY_L, CREAM, "#9fb8bd")[sh], (GOLD, CLAY_L, GREEN_L)[sh]][i]
                    with at(p, gx, gy + (1 - q) * -200, 1, rot=rnd.uniform(-60, 60) if i == 0 else 0):
                        if i == 1 and j % 6 < 5:
                            line(p, 0, 0, 65, 0, col(CREAM, .5), 3)
                        rect(p, -17, -17, 34, 34, cx_, 17 if sh == 0 else 3, INK, 3)
            p.restore()
        for x in (200, 690 + 4, 1184, 1706):
            column(p, x + 6, 800, 420, 34)
    a = c.k("remember", .6)
    if a:
        glow(p, 1840, 560, 300, GOLD, .4 * a)
        person(p, 1830, 922, .95, "athena", "talk", -1, c.talk("A"), t, 1, alpha=a)


def circe_people(p, t, c):
    sky(p, "#2a4a5a", "#7fa39a", "#f2c98a")
    sun(p, 1500, 300, 80, t)
    sea(p, 640, t, "#3a7080", "#1c4250", 8, 5, .9)

    def deck(q):
        for i in range(5):
            x = -170 + i * 72
            person(q, x, -30, .46, ("crew1", "crew2", "crew3")[i % 3], "hail" if (t * .9 + i * .7) % 2 < 1.3 else "talk", 1, 0, t, i)
            z = pop(clamp((t - 1.8 - i * .35) / .5))
            if z > .02:
                with at(q, x + 16, -206 - 6 * math.sin(t * 2 + i), z):
                    glow(q, 0, 0, 44, GOLD, .8)
                    dot(q, 0, 0, 14, GOLD, line_=INK, w=2.4); rect(q, -6, 11, 12, 9, CREAM, 2, INK, 2)
        person(q, 204, -34, .46, "telemachus", "point", 1, 0, t, 3)
    ship(p, 860 + t * 14, 780, 1.55, t, row=1, sail=.0, tilt=1.2 * math.sin(t), draw_on_deck=deck)


# ------------------------------------------------------------------------------------------------ the Land of the Dead
def shade(p, x, y, s, t, i, a=.6, life=0.0, mouth=0.0, face=-1):
    """A lost customer. life brings the color back."""
    if life > .02:
        person(p, x, y, s, ("crew3", "penelope", "crew2", "crew1")[i % 4], "stand", face, mouth, t, i, alpha=life)
    if life < .98:
        with at(p, x, y + 8 * math.sin(t * 1.3 + i), s, flip=face > 0, alpha=a * (1 - life)):
            w = 9 * math.sin(t * 1.6 + i)
            g = QLinearGradient(0, -300, 0, 0)
            g.setColorAt(0, col("#c3dcd6")); g.setColorAt(.7, col("#6f9a98", .8)); g.setColorAt(1, col("#3a5a60", 0))
            fill(p, smooth([(-6, -296), (26, -272), (30, -232), (52, -150), (46 + w, 0), (0, -26), (-50 + w, 0), (-52, -150), (-30, -232), (-32, -272)], True), g)
            line(p, -22, -262, -8, -260, INK, 5); line(p, 4, -260, 16, -262, INK, 5)
            dot(p, -5, -240, 5 + 6 * mouth, INK, 2 + 8 * mouth)


def underworld(p, t, k=1.0):
    sky(p, "#050b0d", "#0b1c20", "#12302f")
    rnd = random.Random(3)
    for i in range(14):
        x = i * 150 - 30
        h = rnd.uniform(90, 300)
        fill(p, smooth([(x - 90, -20), (x - 30, h * .5), (x, h), (x + 34, h * .5), (x + 90, -20)]), "#04080a")
    for i in range(7):
        y = 330 + i * 80
        x = (i * 400 + t * (14 + i * 3)) % (W + 1000) - 500
        g = QRadialGradient(0, 0, 1)
        with at(p, x, y, 1):
            p.scale(1, .16)
            glow(p, 0, 0, 520, "#7fb8b0", .15 * k)


def under_arrive(p, t, c):
    underworld(p, t)
    for i in range(15):
        k = c.k("came", 2.2, i * .16)
        if k:
            x = 640 + (i * 211) % 1240
            shade(p, x + (1 - k) * 260, 590 + (i % 4) * 46, .56 + (i % 4) * .08, t, i, .5 * k)
    for i, (cue, who, x) in enumerate((("weeks", "G1", 1050), ("called", "G2", 1420))):
        k = c.k(cue, .7, -.3)
        if k:
            shade(p, x, 890, 1.35, t, i, .95 * k, 0, c.talk(who))
    sea(p, 800, t, "#0d2a2c", "#06100f", 5, 3, .4, .25)
    glow(p, 440, 640, 380, GOLD, .5 + .04 * math.sin(t * 8))
    x = lerp(120, 380, ease(t / 5))
    person(p, x, 884, 1.15, "odysseus", walk(t, 3) if t < 5 else "hold", 1, 0, t)
    dot(p, x + 104, 700, 15, GOLD, 22, INK, 3); glow(p, x + 104, 700, 100, GOLD, .8)
    k = c.k("called", .5, .4)


def under_prophet(p, t, c):
    underworld(p, t)
    sea(p, 806, t, "#0d2a2c", "#06100f", 4, 3, .4, .25)
    k = c.k("this", .7)
    glow(p, 300, 560, 420, "#7fb8b0", .3)
    person(p, 300, 896, 1.35, "tiresias", "talk" if c.talk("R") > .04 else "stand", 1, c.talk("R"), t, 1, hold=("back", staff))
    person(p, 1700, 896, 1.2, "odysseus", "talk" if c.talk("O") > .04 else "think", -1, c.talk("O"), t)
    shade(p, 1000, 880, 1.1, t, 0, .95, 0, 0)
    if c.k("silent") and k < 1:
        with at(p, 960, 210, 1, alpha=c.k("silent") * (1 - k)):
            text(p, 0, -40, "silent for how long?", 48, "#9fc8c0", CAPS, italic=True)
            text(p, 0, 50, "compared with their own rhythm", 62, CREAM, CAPS, bold=True, a=c.k("silent", .8, 2.4))
    if k:                                                       # orders on a line of time
        x0, y, sc = 420, 260, 5.5
        line(p, x0, y, x0 + 197 * sc, y, col(CREAM, .5), 5)
        for i in range(6):
            q = pop(c.k("this", .3, .3 + i * .28))
            if q > .02:
                coin(p, x0 + i * 25 * sc, y, 24 * q)
                if i < 5:
                    text(p, x0 + (i + .5) * 25 * sc, y + 42, "23", 30, "#9fc8c0", CAPS, a=clamp(q))
        g = c.k("this", 2.0, 3.0)
        if g:
            xs = x0 + 125 * sc
            line(p, xs + 28, y, xs + 28 + (72 * sc - 28) * g, y, RED, 11)
            text(p, xs + 36 * sc, y - 56, f"{int(72 * g)} days", 64, RED, CAPS, bold=True, halo=INK)
    r_ = c.k("river", .6, 2.6)
    if r_:
        bignum(p, 1000, 420, "€70,000", r_, 110)
        text(p, 1000, 494, "at risk", 38, CREAM, italic=True, a=r_)
    l = c.k("loyal", .4, .6) * (1 - c.k("river", .4, 1.6))
    if l:
        with at(p, 1000, 440, pop(l), rot=-8):
            rect(p, -140, -44, 280, 88, col(GREEN_L, .25), 8, GREEN_L, 7)
            text(p, 0, 0, "LOYAL", 66, GREEN_L, CAPS, bold=True, spacing=8)


def under_call(p, t, c):
    life = c.k("waiting", 2.5, 1.4)
    underworld(p, t)
    sea(p, 806, t, "#0d2a2c", "#06100f", 4, 3, .4, .25)
    person(p, 250, 896, 1.3, "odysseus", ((64, 128), (10, 20), (6, 0), (-6, 0), 0, 0), 1, 0, t, hold=("front", phone))
    ringing = (t % 1.5) < .8
    for i in range(3):
        if ringing:
            stroke(p, smooth([(400 + i * 34, 520 - i * 18), (414 + i * 38, 560), (400 + i * 34, 600 + i * 18)]), col(GOLD, .9 - i * .25), 7)
    k = c.k("notdisc", .6, 1.4)
    if tablet(p, 560, 90, 560, 690, k, "CALL THIS WEEK"):
        for i in range(20):
            q = c.k("twenty", .3, i * .09)
            x, y = 600 + (i // 10) * 262, 182 + (i % 10) * 57
            w = (150 - i * 4.5) * q
            text(p, x, y, str(i + 1), 26, GOLD, CAPS, bold=True, align="l")
            rect(p, x + 40, y - 12, max(1, w), 24, mix(RED, CLAY_L, i / 20), 4)
            done = c.k("twenty", .3, 2.6 + i * .14)
            if done:
                stroke(p, poly([(x + 198, y), (x + 206, y + 10), (x + 222, y - 12)], False), col(GREEN_L, done), 6)
    for i in range(6):
        back = i in (0, 2, 3, 5)
        q = life if back else 0
        shade(p, 1270 + (i % 3) * 210 - 40 * q, 780 + (i // 3) * 112, .98, t, i, .55 if back else .55 * (1 - .75 * c.k("waiting", 1.6)), q)
        if back and q > .5:
            glow(p, 1230 + (i % 3) * 210, 620 + (i // 3) * 112, 200, GOLD, .22 * q)


# ------------------------------------------------------------------------------------------------ the Sirens
def siren(p, x, y, s, t, i, mouth, dim=0.0):
    """Woman's head, bird's body, as the vase painters drew them; the glow is new."""
    with at(p, x, y + 6 * math.sin(t * 1.7 + i), s, flip=True):
        glow(p, 0, -150, 250, "#8fd8ff", .5 * (1 - dim))
        for f, a in ((-1, 14), (1, 10)):
            with at(p, -20, -110, 1, rot=f * a * math.sin(t * 2.2 + i) - 20):
                fill(p, smooth([(0, 0), (-60, -60), (-150, -70), (-190, -20), (-130, 20), (-40, 40)], True), "#3f7f9a" if f < 0 else "#58a3bd", INK, 4)
                for j in range(4):
                    line(p, -40 - j * 32, -28 - j * 6, -64 - j * 30, 18 - j * 5, col(INK, .5), 3)
        for d in (-14, 16):
            limb(p, [(d, -50, 8), (d + 4, 0, 5)], GOLD, INK, 2)
            line(p, d - 10, 2, d + 20, 2, INK, 4)
        fill(p, smooth([(30, -170), (54, -120), (34, -60), (-20, -44), (-96, -36), (-60, -90), (-18, -150)], True), "#6fb8cc", INK, 4)
        for r_ in range(3):
            for q in range(3):
                stroke(p, smooth([(-22 + q * 20, -112 + r_ * 18), (-13 + q * 20, -104 + r_ * 18), (-4 + q * 20, -112 + r_ * 18)]), col(INK, .55), 3)
        with at(p, 12, -168, 1.25, flip=False, rot=4 * math.sin(t * 1.4 + i)):
            head(p, "#f5dcc0", ("#2a4a6a", "#5a2c4a", "#6b3a1c")[i % 3], "crown", False, INK, 2.4, mouth, (t + i) % 3.3 < .1, 0, GOLD, "#6fb8cc", t)


def notes(p, x, y, t, n, spread, a=1.0, c="#bfeaff"):
    for i in range(n):
        q = (t * .22 + i / n) % 1
        nx, ny = x - spread * q, y - 60 * math.sin(q * 8 + i) - 40 * q
        aa = a * math.sin(q * math.pi)
        dot(p, nx, ny, 12, col(c, aa), 9); line(p, nx + 10, ny - 2, nx + 10, ny - 48, col(c, aa), 5)
        if i % 2:
            line(p, nx + 10, ny - 48, nx + 28, ny - 36, col(c, aa), 6)


def flat_sea(p, t, mx=960, my=230, mr=70):
    sky(p, "#0b1a2c", "#1c4256", "#6fa8a4")
    stars(p, t, 9, 100, 360)
    moon(p, mx, my, mr, "#dff2ea")
    sea(p, 610, t * .35, "#2f7078", "#123844", 3, 5, .5)
    for i in range(12):
        rect(p, mx - (90 - i * 3) / 2 + math.sin(t + i) * 8, 628 + i * 20, 90 - i * 3, 3, col(CREAM, .4 - i * .028), 1)


def siren_wide(p, t, c):
    flat_sea(p, t)
    m = c.talk("S")
    sing = c.k("flat", 1, 2)
    for i, (x, y) in enumerate(((1310, 640), (1540, 580), (1770, 650))):
        fill(p, smooth([(x - 130, 930), (x - 74, y + 60), (x, y - 4), (x + 84, y + 50), (x + 140, 930)]), "#12262e", col(CREAM, .3), 3)
        siren(p, x, y, 1.0, t, i, max(m, .35 * abs(math.sin(t * 3 + i)) if c.since("song") < 0 and t > 2 else m))
    notes(p, 1300, 460, t, 12, 900, sing * (1 - .5 * c.k("ai")))
    x = lerp(220, 470, ease(t / 14))
    wax = c.k("wax", .5)

    def deck(q):
        for i in range(4):
            cx = -170 + i * 78
            secret = wax and c.since("wax") > 5 and i in (1, 3)
            person(q, cx, -30, .5, ("crew1", "crew2", "crew3", "crew1")[i], ((62, 100), (20, 60), (4, 0), (-4, 0), 6, 14) if secret else "stand", 1, 0, t, i,
                   hold=("front", phone) if secret else None)
            if wax:
                dot(q, cx - 3, -174, 7, GOLD, 9, INK, 2)
            if secret:
                glow(q, cx + 30, -130, 60, "#8fd8ff", .7)
        person(q, 150, -34, .5, "odysseus", "think", 1, 0, t)
    ship(p, x, 806, 1.2, t, sail=.0, wind=0, draw_on_deck=deck)


WORDS = (("ACTIVE CUSTOMER", "one paid order in the last 365 days"), ("ON TIME", "within two days of the promise"), ("MARGIN", "after returns and handling"),
         ("THE NORTH", "these four regions"), ("REVENUE", "after returns, before tax"))


def siren_mast(p, t, c):
    flat_sea(p, t, 1700, 130, 52)
    m = c.talk("S")
    lit = c.k("read", .6)
    quiet = c.k("stopped", .5, -.2) * (1 - c.k("tune", .5))
    for i, (x, y) in enumerate(((1400, 560), (1610, 510), (1810, 590))):
        fill(p, smooth([(x - 120, 930), (x - 70, y + 60), (x, y - 4), (x + 80, y + 50), (x + 130, 930)]), "#12262e", col(CREAM, .3), 3)
        siren(p, x, y, 1.05, t, i, m, quiet * .8)
    if c.since("tune") > 0:
        notes(p, 1340, 400, t, 9, 420, 1, GOLD)
    # the deck
    path = smooth([(-60, 850), (500, 826), (1000, 836), (1230, 790)])
    path.lineTo(1290, 960); path.lineTo(-60, 960); path.closeSubpath()
    fill(p, path, "#2a1712", CLAY, 5)
    # the mast of cedar, carved with words
    rect(p, 480, -20, 330, 862, "#7a4326", 0, INK, 6)
    for i in range(6):
        stroke(p, smooth([(500 + i * 58, -20), (508 + i * 58 + 8 * math.sin(i), 300), (498 + i * 58, 840)]), col("#4a2413", .55), 4)
    cedar(p, 645, 134, .6, GREEN_L)
    for i, (w1, w2) in enumerate(WORDS):
        k = c.k("cedar", .5, 1.6 + i * .45)
        hot = c.k("read", .5, .2 + (0, 7.2, 8.8, 99, 99)[i]) if i < 3 else 0
        y = 200 + i * 122
        if k:
            rect(p, 498, y - 46, 294, 106, col(INK, .3 * k + .3 * hot), 8, col(GOLD, hot), 4)
            text(p, 645, y - 18, w1, 25, mix("#e8c090", GOLD, hot), CAPS, bold=True, spacing=1, a=k)
            block(p, 645, y + 28, w2, 21, 274, mix("#d8b088", CREAM, hot), gap=1.1, a=k)
    person(p, 372, 868, 1.5, "odysseus", "talk" if c.talk("O") > .04 else ((14, 10), (30, 20), (4, 0), (-4, 0), 0, 0), 1, c.talk("O"), t)
    for i in range(4):                                          # the rope
        stroke(p, smooth([(318, 580 + i * 30), (380, 594 + i * 30), (490, 566 + i * 30), (640, 700 + i * 8)]) if False else smooth([(326, 582 + i * 30), (372, 594 + i * 30), (424, 582 + i * 30), (486, 562 + i * 30)]), "#e8d3a0", 9)
    d = c.k("decimal", .4)
    ans = c.k("tune", .4, .3)
    if d and not ans:
        a = 1 - .75 * c.k("stopped", .8)
        with at(p, 1060, 230, .7 + .3 * pop(d), alpha=a):
            text(p, 0, 0, "1,412.6", 130, "#bfeaff", CAPS, bold=True, halo=INK)
            text(p, 0, 84, "active customers", 34, CREAM, italic=True)
        q = c.k("mean", .4)
        if q:
            text(p, 1060, 400, "active = ?", 66, GOLD, CAPS, bold=True, a=q, halo=INK)
    if ans and c.since("draft") < 0:
        with at(p, 1060, 250, 1, alpha=ans):
            rect(p, -210, -110, 420, 220, col(INK, .8), 12, GOLD, 4)
            text(p, 0, -66, "how we counted", 34, GOLD, CAPS, italic=True)
            for i, s_ in enumerate(("paid orders only", "last 365 days", "returns excluded")):
                text(p, -160, -14 + i * 42, "✓", 30, GREEN_L, SANS, align="l"); text(p, -118, -14 + i * 42, s_, 31, CREAM, align="l")


def siren_name(p, t, c):
    flat_sea(p, t, 1290, 150, 56)
    p.fillRect(QRectF(0, 0, W, STAGE), col("#081018", .35))
    for i, (lab, d) in enumerate((("draft", .2), ("search", 1.5), ("remind", 2.8))):
        k = c.k("draft", .5, d)
        if k:
            x = 520 + i * 270
            with at(p, x, 300, pop(k)):
                dot(p, 0, 0, 104, "#12262e", line_="#8fd8ff", w=6)
                if i == 0:
                    rect(p, -40, -54, 80, 104, CREAM, 4)
                    for j in range(5):
                        line(p, -26, -32 + j * 18, 26 - (j % 2) * 14, -32 + j * 18, INK, 5)
                elif i == 1:
                    ring(p, -10, -10, 38, CREAM, 11); line(p, 20, 20, 52, 52, CREAM, 14)
                else:
                    fill(p, poly([(-54, -36), (54, -36), (54, 40), (-54, 40)]), CREAM); stroke(p, poly([(-54, -36), (0, 14), (54, -36)], False), INK, 6)
            text(p, x, 440, lab, 40, CREAM, CAPS, italic=True, a=k)
    n = c.k("name", .7, .6)
    if n:
        with at(p, 790, 640, 1, alpha=n):
            rect(p, -430, -90, 860, 180, CREAM, 6, INK, 4)
            text(p, -390, -44, "Decided by:", 40, INK, align="l", italic=True)
            line(p, -170, 40, 380, 40, INK, 3)
            s_ = "Odysseus"
            m = int(clamp((c.since("name") - 2.0) / 1.6) * len(s_))
            text(p, -140, 8, s_[:m], 84, "#1c3a6a", "Segoe Script", align="l")
    person(p, 1580, 902, 1.55, "athena", "talk" if c.talk("A") > .04 else "stand", -1, c.talk("A"), t, 1, hold=("back", spear))
    owl(p, 1340, 902, 1.2, t)
    person(p, 180, 902, 1.35, "odysseus", "stand" if not n else "point", 1, 0, t)


SHOTS = {
    "cyclops": [("oneeye", cyc_cave), ("twice", cyc_numbers), ("whowatch", cyc_nobody), ("slipped", cyc_leave)],
    "circe": [("host", circe_hall), ("behind", circe_yard), ("weave", circe_loom), ("cure", circe_code), ("rooms", circe_rooms), ("people", circe_people)],
    "under": [("down", under_arrive), ("tires", under_prophet), ("notdisc", under_call)],
    "sirens": [("flat", siren_wide), ("mast", siren_mast), ("draft", siren_name)],
}
