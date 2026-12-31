"""Scenes: Scylla and Charybdis, Poseidon, the bow and the twelve axes, home."""
from pathlib import Path

from kit import *
from scenes1 import NEED, clockface, fish, interior, plate, storm_sky, swirl, table  # noqa: F401


def axe(p, x, y, s=1.0, c=CREAM, a=1.0, lit=0.0):
    """A double axe with a ring at the top of the handle. y is the foot."""
    with at(p, x, y, s, alpha=a):
        line(p, 0, 0, 0, -118, INK, 14)
        line(p, 0, 0, 0, -118, "#7a4a26", 9)
        for f in (-1, 1):
            fill(p, smooth([(f * 4, -96), (f * 46, -122), (f * 58, -84), (f * 46, -46), (f * 4, -72)], True), c, INK, 3)
        if lit:
            glow(p, 0, -138, 60, GOLD, .8 * lit)
        ring(p, 0, -138, 18, INK, 11)
        ring(p, 0, -138, 18, mix(c, GOLD, lit), 7)


# ------------------------------------------------------------------------------------------------ the strait
def scylla(p, t, k=1.0):
    path = smooth([(-60, 960), (-60, 120), (120, 90), (250, 210), (330, 420), (300, 620), (390, 800), (430, 960)])
    fill(p, path, "#10141f", CLAY, 4)
    for i in range(6):
        base = (190 + 18 * i, 300 + 78 * i)
        a = t * 1.1 + i * 1.3
        tip = (470 + 60 * math.sin(a) + (i % 2) * 110, 170 + i * 104 + 26 * math.cos(a * 1.2))
        mid = ((base[0] + tip[0]) / 2, (base[1] + tip[1]) / 2 - 60 - 24 * math.sin(a))
        neck = smooth([base, mid, tip])
        stroke(p, neck, INK, 38); stroke(p, neck, "#6f9a5a", 30); stroke(p, neck, col("#d8e0a8", .6), 5, [1, 2.4])
        with at(p, tip[0], tip[1], .95, rot=8 * math.sin(a)):
            jaw = 9 + 7 * math.sin(a * 2.4)
            fill(p, smooth([(-24, -20), (12, -28), (62, -8), (60, 2), (20, 6), (-24, 14)], True), "#6f9a5a", INK, 4)
            fill(p, smooth([(-14, 8), (20, 10 + jaw * .4), (54, 6 + jaw), (46, 16 + jaw), (6, 24 + jaw * .4)], True), "#5a8248", INK, 4)
            for x in (28, 42):
                fill(p, poly([(x, 2), (x + 8, 2), (x + 4, 14)]), CREAM)
            eye(p, 12, -11, 9, .5)
        with at(p, tip[0] + 70, tip[1] + 34, .8, rot=5 * math.sin(a)):       # an empty shelf
            line(p, -34, -12, 0, -34, CREAM, 3); line(p, 34, -12, 0, -34, CREAM, 3)
            rect(p, -40, -12, 80, 44, "#2a1712", 3, CREAM, 3)
            line(p, -38, 12, 38, 12, CREAM, 3)


def charybdis(p, x, y, t, k=1.0):
    for i in range(9, 0, -1):
        q = i / 9
        dot(p, x, y + (1 - q) * 70, 380 * q, mix("#050a14", "#2a5a78", q), 118 * q)
    with at(p, x, y):
        p.scale(1, .31)
        for j in range(4):
            path = QPainterPath()
            for i in range(80):
                a = i / 80 * 9 - t * 2.4 + j * 1.571
                r_ = 372 * (1 - i / 84)
                (path.moveTo if i == 0 else path.lineTo)(r_ * math.cos(a), r_ * math.sin(a) + (1 - r_ / 372) * 220)
            stroke(p, path, col(CREAM, .5), 8)
    for i in range(13):                                         # crates going down
        q = (t * .09 + i / 13) % 1
        a = i * 2.1 - t * (1.4 + 2 * q)
        r_ = 360 * (1 - q)
        with at(p, x + r_ * math.cos(a), y + r_ * .31 * math.sin(a) + q * 70, 1 - .7 * q, rot=40 * math.sin(a)):
            crate(p, 0, 16, 54, (CLAY_L, "#b5763f", CREAM)[i % 3], "€" if i % 3 == 0 else None)


def strait_wide(p, t, c, glowpath=0.0, shipx=None, y=742):
    sky(p, "#141428", "#33284a", "#7a4a5a")
    stars(p, t, 11, 80, 300)
    sea(p, 560, t, "#2a3a5a", "#101830", 11, 5, 1.2)
    if glowpath:
        path = smooth([(700, 960), (840, 820), (930, 700), (985, 580)])
        for w, a in ((150, .10), (90, .16), (36, .4)):
            stroke(p, path, col(GOLD, a * glowpath), w)
    charybdis(p, 1500, 720, t)
    scylla(p, t)


def strait_a(p, t, c):
    z = lerp(1.12, 1, ease(t / 5))
    with at(p, 960 * (1 - z), 600 * (1 - z), z):
        strait_wide(p, t, c)
        ship(p, 880 + 14 * math.sin(t * .8), 836, .82, t, row=1, tilt=3 * math.sin(t * 1.5), crew=[("crew2", -130, "steer", 0), ("odysseus", 110, "talk" if c.talk("O") > .04 else "stand", c.talk("O"))])
    for cue, d, x, s_ in (("ahead", 2.0, 560, "TOO LITTLE"), ("whirl", 1.0, 1500, "TOO MUCH")):
        k = c.k(cue, .6, d)
        if k:
            text(p, x, 96, s_, 62, CREAM, CAPS, bold=True, spacing=5, a=k, halo=INK)


UP = [38, -52, 66, -30, 80, -74, 24, -60, 90, -82, 46, -46]


def strait_average(p, t, c):
    sky(p, "#141428", "#33284a")
    meander(p, 0, 20, W, 4, "#6a5a7a")
    text(p, 960, 100, "STOCK, COMPARED WITH THE BEST LEVEL", 42, CREAM, CAPS, bold=True, spacing=4)
    y0 = 470
    see = c.k("cancel", .8)
    for i, v in enumerate(UP):
        x = 250 + i * 122
        q = c.k("average", .5, .3 + i * .05) * (.16 + .84 * see)
        hh = v * 3.4 * q
        cc = "#5aa0c8" if v > 0 else RED
        rect(p, x, y0 - max(hh, 0), 88, abs(hh), mix("#5a5068", cc, see), 4, INK, 3)
    line(p, 200, y0, 1720, y0, GOLD, 7)
    text(p, 1735, y0 - 34, "average", 36, GOLD, align="r", italic=True)
    if see:
        text(p, 250, 150 + 26, "too much here", 40, "#8ac4e4", align="l", italic=True, a=see)
        text(p, 250, 790, "too little there", 40, RED, align="l", italic=True, a=see)
        bignum(p, 1560, 800, "total: fine", c.k("cancel", .6, 2.2), 80, GOLD)
    person(p, 110, 905, .8, "crew2", "talk" if c.talk("M2") > .04 else "stand", 1, c.talk("M2"), t, 1)


def demand(i):
    return 150 + 62 * math.sin(i / 12 * 6.283 - 1.2) + 1.6 * i + 16 * math.sin(i * 2.3) + 10 * math.sin(i * 5.1)


def strait_forecast(p, t, c):
    sky(p, "#10202a", "#1d3a44", "#2f4a5a")
    tr = c.k("trust", .6)
    person(p, 180, 902, 1.3, "telemachus", "point" if c.talk("T") > .04 else "stand", 1, c.talk("T"), t, 3)
    if tr < 1:
        with at(p, 0, 0, 1, alpha=1 - tr):
            tablet(p, 400, 80, 1420, 740, 1, "ONE PRODUCT, THREE YEARS OF SALES")
            f = lambda i, d=0: (470 + i * 36, 740 - (demand(i) + d) * 1.7)
            n = clamp(c.since("hid") / 1.6) * 33
            stroke(p, smooth([f(i) for i in range(int(n) + 1)]) if n >= 1 else QPainterPath(), CREAM, 7)
            q = c.k("hid", .5, 1.5)
            if q:
                rect(p, f(32.4)[0], 150, 110, 610, col("#2f4a5a", .95 * q), 6, col(CREAM, .5), 2)
                text(p, f(32.4)[0] + 55, 190, "hidden", 28, CREAM, italic=True, a=q)
            g = c.k("hid", 1.4, 3.4)
            if g:
                for j, (cc, fn) in enumerate(((GOLD, lambda i: -22 * (i - 32)), (GREEN_L, lambda i: 7 * math.sin(i)), (RED, lambda i: 27 * (i - 32)))):
                    pts = [f(32)] + [f(i, fn(i)) for i in (33, 34, 35)]
                    m = 1 + int(g * 3)
                    stroke(p, smooth(pts[:m + 1] if m < 4 else pts), cc, 8, [1.6, 1.6])
                rv = c.k("hid", .8, 7.4)
                if rv:
                    stroke(p, smooth([f(i) for i in (32, 33, 34, 35)]), col(CREAM, rv), 7)
                    ring(p, *f(35, 3), 24, col(GREEN_L, rv), 7)
    if tr:
        with at(p, 0, 0, 1, alpha=tr):
            groups = ((3, "trust the forecast", "wrong by 9%", GREEN_L, .5), (18, "a sensible buffer", "wrong by 22%", GOLD, 2.6), (9, "ask Odysseus", "wrong by 40%", RED, 5.0))
            n = 0
            for g, (cnt, lab, err, cc, d) in enumerate(groups):
                q = c.k("trust", .8, d)
                x = 620 + g * 470
                rect(p, x - 200, 170, 400, 620, col(INK, .5 * q), 14, col(cc, q), 4)
                for i in range(cnt):
                    hx, hy = 420 + n * 49, 834                  # the row still waiting, below the cards
                    tx, ty = x - 110 + (i % 3) * 110, 262 + (i // 3) * 68
                    e = c.k("trust", .7, d + i * .03)
                    crate(p, lerp(hx, tx, e), lerp(hy, ty, e) + 24, 48, mix(CLAY_L, cc, e))
                    n += 1
                text(p, x, 690, lab, 38, cc, CAPS, bold=True, a=q)
                text(p, x, 744, err, 32, CREAM, italic=True, a=q)


def strait_pass(p, t, c):
    th = c.k("through", 1.2)
    s = 1.0
    strait_wide(p, t, c, 1)
    k = ease(t / 9)
    path = [(700, 900), (840, 850), (930, 740), (985, 630)]
    f = k * 2.999
    i = int(f)
    x, y = lerp(path[i][0], path[i + 1][0], f - i), lerp(path[i][1], path[i + 1][1], f - i)
    ship(p, x, y, lerp(.86, .34, k), t, tilt=2 * math.sin(t * 1.5), crew=[("odysseus", 110, "point", 0), ("telemachus", -60, "stand", 0), ("crew1", -140, "steer", 0)])
    q = c.k("fortysix", .6)
    if q or c.since("through") > 0:
        p.fillRect(QRectF(0, 0, W, STAGE), col("#0c1020", .55 * th))
        text(p, 1130, 220, "20% less safety stock, same service", 58, CREAM, CAPS, bold=True, a=th, halo=INK)
        bignum(p, 1130, 400, "€46,000", q, 220)
        text(p, 1130, 545, "of goods out of the whirlpool", 46, CREAM, italic=True, a=q, halo=INK)


# ------------------------------------------------------------------------------------------------ Poseidon
def poseidon(p, x, y, s, t):
    person(p, x, y, s, "poseidon", ((118, 20), (-30, 40), (6, 0), (-6, 0), 4, 6), -1, .25 + .2 * math.sin(t * 2), t, 1,
           hold=("front", lambda q, hx, hy: (line(q, hx, hy - 120, hx, hy + 190, GOLD, 7), stroke(q, smooth([(hx - 30, hy - 160), (hx - 28, hy - 126), (hx, hy - 116), (hx + 28, hy - 126), (hx + 30, hy - 160)]), GOLD, 7),
                                             line(q, hx, hy - 170, hx, hy - 116, GOLD, 7))))


def flash(p, t, every=4.3, x=900):
    q = t % every
    if q < .5:
        a = max(0, 1 - q * 2.4) * (1 if q < .1 or q > .16 else .3)
        p.fillRect(QRectF(0, 0, W, STAGE), col("#dfe8ff", .34 * a))
        rnd = random.Random(int(t / every))
        x += rnd.uniform(-600, 600)
        pts = [(x, -10)]
        for i in range(7):
            pts.append((pts[-1][0] + rnd.uniform(-70, 70), pts[-1][1] + 80))
        stroke(p, poly(pts, False), col("#f4f6ff", a), 7)


def storm_god(p, t, c):
    storm_sky(p, t, .7)
    flash(p, t)
    rise = ease(t / 3.4)
    poseidon(p, 1400, 1290 - 170 * rise, 3.0, t)
    sea(p, 640, t, "#22324a", "#0a101c", 26, 5, 1.7)
    k = c.k("fine", .7)
    ship(p, 430, 800 + 16 * math.sin(t * 1.8), .9, t, sail=.15, tilt=8 * math.sin(t * 1.7), row=.6, crew=[("crew1", -130, "steer", 0), ("odysseus", 100, "talk" if c.talk("O") > .04 else "stand", c.talk("O"))])
    if tablet(p, 330, 50, 760, 450, k, "THE PLAN: 90 DAYS"):
        q = c.k("fine", 3.4, 1.6)
        f = lambda v: 440 - v / 45 * 260
        line(p, 410, f(0), 1020, f(0), col(RED, .9), 4); text(p, 1026, f(0), "0", 30, RED, align="l")
        line(p, 420, f(45), 420 + 580 * q, lerp(f(45), f(26.3), q), CREAM, 9)
        dot(p, 420, f(45), 11, GOLD); text(p, 440, f(45) - 34, "€45,000", 40, GOLD, CAPS, bold=True, align="l")
        if q > .95:
            dot(p, 1000, f(26.3), 11, GOLD); text(p, 1020, f(26.3) - 40, "€26,300", 40, GOLD, CAPS, bold=True, align="r")


ORDER = random.Random(12).sample(range(1000), 1000)
RANK = [0] * 1000
for _r, _i in enumerate(ORDER):
    RANK[_i] = _r


def storm_fleet(p, t, c):
    sky(p, "#0c1424", "#16263c", "#0c1626")
    sail = c.k("onevoy", 2.6, 1.8)
    n1 = c.k("lost", 2.0, .1) * 240
    n2 = c.k("later", 2.4, 1.6) * 380
    sunk = n1 + n2
    good, bad = tiny_ship("#e9dcc0"), tiny_ship("#cf4436")
    for i in range(1000):
        cx, cy = i % 40, i // 40
        d = clamp(sail * 1.7 - (cx + cy * .5) / 75)
        if d <= 0:
            continue
        x = 104 + cx * 43.2 - (1 - ease(d)) * 700
        y = 168 + cy * 29.6 + 3 * math.sin(t * 2 + i * .7)
        k = clamp(sunk - RANK[i])
        if k > 0:
            p.setOpacity(1 - .25 * k)
            p.save(); p.translate(x + 16, y + 16 + 5 * k); p.rotate(150 * k); p.drawPixmap(QRectF(-18, -18, 36, 36), bad, QRectF(0, 0, 44, 44)); p.restore()
            p.setOpacity(1)
        elif d > .02:
            p.drawPixmap(QRectF(x - 2, y - 2, 36, 36), good, QRectF(0, 0, 44, 44))
    k = c.k("onevoy", .8, 2.0)
    text(p, 100, 84, "1,000 voyages, one plan", 50, CREAM, CAPS, bold=True, align="l", a=k)
    if sunk > .5:
        text(p, 1820, 84, f"{int(round(sunk))} run out of cash", 58, RED, CAPS, bold=True, align="r")
    q = c.k("later", .6, .2)
    if q:
        text(p, 960, 84, "+ 1 week", 50, GOLD, CAPS, bold=True, a=q)
    o = c.k("oneweek", .5)
    if o:
        p.fillRect(QRectF(0, 0, W, STAGE), col("#0c1020", .5 * o))
        person(p, 960, 900, 1.9, "odysseus", "think", 1, c.talk("O"), t, alpha=o)


def storm_calm(p, t, c):
    st = c.k("weather", 1.2, -.3)
    if st < 1:
        sky(p, mix("#1c4256", "#100c18", st), mix("#5a8a94", "#251a30", st), mix("#f2c98a", "#3a1f35", st))
        sun(p, 1500, 470, 80, t)
    if st:
        with at(p, 0, 0, 1, alpha=st):
            storm_sky(p, t)
    if st > .5:
        poseidon(p, 1560, 1240, 2.6, t)
        flash(p, t, 3.1)
    sea(p, 630, t, mix("#3a7080", "#22324a", st), mix("#1c4250", "#0a101c", st), 6 + 26 * st, 5, .8 + st)
    ship(p, 700 + 24 * t * st, 790 + 20 * st * math.sin(t * 2), 1.25, t, sail=1 - .5 * st, wind=1, row=1, tilt=(1.5 + 5 * st) * math.sin(t * 1.7),
         crew=[("crew1", -140, "steer", 0), ("crew2", -60, "stand", 0), ("telemachus", 40, "stand", 0), ("odysseus", 140, "point", 0)])
    for i, (cue, d, a_, b_) in enumerate((("credit", .6, "credit line", "arranged"), ("credit", 3.6, "large payment", "moved a week"))):
        k = c.k(cue, .5, d) * (1 - st)
        if k:
            with at(p, 1130 + i * 420, 200, pop(min(1, k)), alpha=min(1, k)):
                rect(p, -185, -80, 370, 160, col(INK, .88), 12, GREEN_L, 5)
                text(p, 0, -28, a_, 42, CREAM, CAPS, bold=True); text(p, 0, 32, b_, 36, GREEN_L, italic=True)
    if st > .3:
        for i in range(60):
            x = (i * 137 + t * 900) % (W + 300) - 150
            y = (i * 71 + t * 1500) % 960
            line(p, x, y, x + 14, y + 34, col("#c8d8f0", .3 * st), 2.5)


# ------------------------------------------------------------------------------------------------ Ithaca
def hall(p, t, warm=1.0):
    sky(p, "#2a120c", "#5a2a18", "#7a3a20")
    for x in range(120, 1900, 420):
        column(p, x, 800, 700, 64, "#a65a34")
    rect(p, 0, 70, W, 46, "#a65a34", 0, INK, 4)
    meander(p, 0, 78, W, 4, INK)
    for x in (330, 750, 1170, 1590):
        f = .8 + .2 * math.sin(t * 11 + x)
        glow(p, x, 300, 260, GOLD, .34 * f * warm)
        line(p, x, 380, x, 320, INK, 9)
        fill(p, smooth([(x - 14, 316), (x - 10, 282), (x + 4 * math.sin(t * 9 + x), 246), (x + 12, 284), (x + 14, 316)], True), GOLD, CLAY, 4)
    rect(p, 0, 796, W, 140, "#2a120c", 0, CLAY, 3)


def feast(p, x, y, s=1.0):
    with at(p, x, y, s):
        plate(p, 0, 0)
        for dx, dy, cc in ((-12, -10, WINE), (2, -12, "#5a1c3a"), (12, -9, WINE), (-4, -20, WINE), (8, -21, "#5a1c3a")):
            dot(p, dx, dy, 8, cc, line_=INK, w=1.5)


def ith_hall(p, t, c):
    hall(p, t)
    table(p, 330, 880, 1180, "#8a4f2a", 150)
    ps = (("suitor1", 430, 1), ("suitor2", 660, -1), ("suitor3", 860, 1), ("suitor1", 1080, -1), ("suitor2", 1290, 1))
    for i, (who, x, f) in enumerate(ps):
        m = c.talk("U") if i == 2 else 0
        up = c.since("account") > -.2 and i == 2
        q = (math.sin(t * 2.2 + i * 1.9) + 1) / 2
        person(p, x, 810, 1.05, who, "hail" if up else ((40 + 40 * q, 70 + 40 * q), (24, 40), (6, 0), (-6, 0), -2 - 4 * q, -8 * q), f, m, t, i, hold=("front", cup))
    rect(p, 330, 730, 1180, 16, "#8a4f2a", 3, INK, 3); rect(p, 342, 746, 1156, 90, "#6b3a1f", 0, INK, 3)
    meander(p, 350, 768, 1140, 5, GOLD)
    for i in range(6):
        feast(p, 420 + i * 200, 726, 1.35)
    k = c.k("eating", 6)
    for i in range(int(26 * k)):                                # bills nobody pays
        with at(p, 1610 + (i * 7) % 12, 880 - i * 11, 1, rot=(i * 37) % 11 - 5):
            rect(p, -62, -9, 124, 9, CREAM if i % 2 else "#e2cfa6", 1, INK, 1.6)
    if k > .5:
        text(p, 1612, 940 - 300 - 80 * k, "unpaid", 50, "#ff8a6a", CAPS, bold=True, a=k)
    x = lerp(-80, 130, ease(t / 2.6))
    person(p, x, 896, 1.2, "odysseus", walk(t) if t < 2.6 else "stand", 1, 0, t)


def ith_books(p, t, c):
    hall(p, t, .5)
    p.fillRect(QRectF(0, 0, W, STAGE), col("#1a0a08", .45))
    person(p, 210, 900, 1.5, "odysseus", "talk" if c.talk("O") > .04 else "stand", 1, c.talk("O"), t)
    person(p, 1720, 900, 1.5, "penelope", "point" if c.on("three") or c.on("seventy8") else "talk" if c.talk("P") > .04 else "stand", -1, c.talk("P"), t, 2)
    k = c.k("three", .6)
    call = c.k("calls", .6)
    if tablet(p, 420, 90, 1080, 560, k, "WHO OWES THE MONEY THAT IS OVERDUE"):
        q = c.k("three", 1.6, .8)
        x0, w, y = 480, 960, 200
        rect(p, x0, y, w, 96, "#4a3a34", 4, INK, 3)
        rect(p, x0, y, w * .70 * q, 96, CLAY, 4, INK, 3)
        rect(p, x0, y, w * .41 * q, 96, RED, 4, INK, 3)
        if q > .9:
            text(p, x0 + w * .205, y + 48, "one: 41%", 42, CREAM, CAPS, bold=True)
            text(p, x0 + w * .555, y + 48, "two more", 36, INK, CAPS, bold=True)
            text(p, x0 + w * .85, y + 48, "everyone else", 32, CREAM)
            stroke(p, poly([(x0, y + 112), (x0, y + 128), (x0 + w * .7, y + 128), (x0 + w * .7, y + 112)], False), GOLD, 4)
            text(p, x0 + w * .35, y + 158, "three customers: 70%", 40, GOLD, CAPS, bold=True)
        s = c.k("seventy8", .4)
        if s:
            for i in range(78):
                g = c.k("seventy8", .2, .5 + i * .035)
                if g:
                    rect(p, 492 + (i % 26) * 36, 430 + (i // 26) * 56, 28, 40, col(RED, g), 3, INK, 2)
                    line(p, 497 + (i % 26) * 36, 442 + (i // 26) * 56, 514 + (i % 26) * 36, 442 + (i // 26) * 56, col(CREAM, g), 2)
            text(p, 960, 618, "78 invoices, 78 late", 34, CREAM, italic=True, a=c.k("seventy8", .6, 2.6))
    if call:
        p.fillRect(QRectF(0, 0, W, STAGE), col("#1a0a08", .72 * call))
        for i in range(3):
            q = c.k("calls", .4, .3 + i * .5)
            if q:
                with at(p, 620 + i * 340, 250, pop(q), rot=9 * math.sin(t * 26 + i) * (1 - c.k("calls", .4, 2.4))):
                    dot(p, 0, 0, 92, INK, line_=GOLD, w=6)
                    fill(p, smooth([(-60, 14), (-40, -34), (40, -34), (60, 14), (28, 20), (22, -2), (-22, -2), (-28, 20)], True), CREAM, INK, 3)
        bignum(p, 960, 500, "€172,000", c.k("calls", .6, 2.6), 200)
        for i in range(46):
            q = (c.since("calls") - 2.4 - i * .06) / 1.5
            if 0 < q < 1.0:
                coin(p, 260 + (i * 317) % 1400, lerp(-40, 640 + (i * 53) % 220, q * q), 26)
            elif q >= 1:
                coin(p, 260 + (i * 317) % 1400, 640 + (i * 53) % 220, 26)


KPI = ("Sales", "Revenue at risk", "Sold at a discount", "Gross margin", "Forecast accuracy", "Days of stock", "Suppliers on time", "On time and in full",
       "Load ahead", "Overdue share", "Collection time", "Weeks of cash")
STATE = (1, 1, 1, 1, 0, 1, 2, 1, 1, 0, 1, 1)
STATE_C = ("#f2b838", "#2f9e74", "#cf4436")
SHOT_T0, SHOT_DT = 1.7, .36                                      # release of the arrow, seconds between axes (also used by the sound)


def bow_man(p, x, y, s, t, draw, gone):
    """Odysseus with the bow; draw 0..1."""
    ps = ((90, 0), (lerp(86, 82, draw), lerp(-20, -168, draw)), (24, -6), (-26, 4), -3 * draw, 0)
    hd = person(p, x, y, s, "odysseus", ps, 1, 0, t)
    (hx, hy), (bx, by) = hd["a"], hd["b"]
    r_ = 118 * s
    stroke(p, smooth([(hx - 30 * s, hy - r_), (hx + 10 * s, hy - r_ * .6), (hx + 4 * s, hy), (hx + 10 * s, hy + r_ * .6), (hx - 30 * s, hy + r_)]), INK, 15 * s)
    stroke(p, smooth([(hx - 30 * s, hy - r_), (hx + 10 * s, hy - r_ * .6), (hx + 4 * s, hy), (hx + 10 * s, hy + r_ * .6), (hx - 30 * s, hy + r_)]), "#a8672f", 9 * s)
    sx = bx if draw > .05 and not gone else hx - 30 * s
    line(p, hx - 30 * s, hy - r_, sx, hy, CREAM, 3); line(p, hx - 30 * s, hy + r_, sx, hy, CREAM, 3)
    if not gone:
        arrow(p, sx + 200 * s if draw > .05 else hx + 60, hy, s)
    return hx, hy


def arrow(p, x, y, s=1.0):
    """x is the point of the arrow."""
    line(p, x - 200 * s, y, x, y, "#d8b088", 6 * s)
    fill(p, poly([(x - 16 * s, y - 11 * s), (x + 16 * s, y), (x - 16 * s, y + 11 * s)]), GOLD, INK, 2)
    for i in range(3):
        fill(p, poly([(x - (200 - i * 15) * s, y), (x - (216 - i * 15) * s, y - 15 * s), (x - (202 - i * 15) * s, y - 15 * s), (x - (186 - i * 15) * s, y)]), CREAM, INK, 1.4)
        fill(p, poly([(x - (200 - i * 15) * s, y), (x - (216 - i * 15) * s, y + 15 * s), (x - (202 - i * 15) * s, y + 15 * s), (x - (186 - i * 15) * s, y)]), CREAM, INK, 1.4)


def ith_bow(p, t, c):
    hall(p, t)
    k = c.k("page", 1.0)
    for i in range(12):
        q = c.k("bow", .5, 4.2 + i * .1)
        if q:
            axe(p, 880 + i * 84, 850 + 40 * (1 - q), 1.75, CREAM, q)
    s = c.since("bow")
    if s < 4.2:
        person(p, lerp(620, 520, ease(s / 2)), 896, 1.4, "penelope", "hold", -1, 0, t, 2)
        with at(p, lerp(520, 420, ease(s / 2)), 640, 1, rot=12):
            stroke(p, smooth([(-34, -160), (12, -96), (4, 0), (12, 96), (-34, 160)]), "#a8672f", 14)
            line(p, -34, -160, -34, 160, CREAM, 3)
        person(p, 200, 896, 1.4, "odysseus", "stand", 1, 0, t)
    else:
        bow_man(p, 330, 896, 1.4, t, 0, False)
        person(p, 110, 896, 1.35, "penelope", "stand", 1, 0, t, 2)
    if k:
        rect(p, 1030, 136, 600, 316, col(INK, .78 * k), 12, col(CLAY, k), 4)
        for i, s_ in enumerate(("twelve axes", "twelve numbers", "one page")):
            text(p, 1330, 200 + i * 96, s_, 72, (CREAM, CLAY_L, GOLD)[i], CAPS, bold=True, a=c.k("page", .5, i * 1.05), halo=INK)


def ith_shot(p, t, c):
    s = c.since("shot")
    fly = s - SHOT_T0
    GAP_, X0 = 520, 1100
    n = fly / SHOT_DT                                            # axes passed so far
    ax = X0 + n * GAP_ if fly > 0 else 560
    cam = max(0, ax - 900) if fly > 0 else 0
    cam = min(cam, X0 + 12.3 * GAP_ - 900)
    sky(p, "#2a120c", "#5a2a18", "#7a3a20")
    for i in range(int(cam * .6 // 420) - 1, int(cam * .6 // 420) + 7):
        column(p, i * 420 - cam * .6, 800, 700, 60, "#8a4a2c")
    rect(p, 0, 796, W, 140, "#2a120c", 0, CLAY, 3)
    y = 522
    foot = 796
    sc = (foot - y) / 138
    for i in range(12):
        x = X0 + i * GAP_ - cam
        if -300 < x < W + 300:
            lit = clamp((n - i) * 3)
            axe(p, x, foot, sc, mix(CREAM, STATE_C[STATE[i]], lit * .85), 1, lit * clamp(1.6 - (n - i) * .25))
            if lit:
                text(p, x, 340 - 20 * pop(lit), KPI[i], 46, CREAM, CAPS, bold=True, a=lit, halo=INK)
                text(p, x, 256 - 20 * pop(lit), str(i + 1), 60, GOLD, CAPS, bold=True, a=lit, halo=INK)
    if cam < 900:
        with at(p, -cam, 0):
            bow_man(p, 330, 796 + 26, 1.43, t, ease(s / 1.2) if fly < 0 else 0, fly > 0)
    if fly > 0:
        xs = ax - cam if n < 12.4 else 900 + (n - 12.4) * 600
        arrow(p, xs, y, 1.5)
        for i in range(12):
            yy = 200 + (i * 97) % 640
            q = (i * 233 - s * 3300) % (W + 500) - 300
            line(p, q, yy, q + 240, yy, col(CREAM, .13), 3)


def spark(i, n=26):
    r_ = random.Random(i * 7 + 1)
    v, out = 0, []
    for j in range(n):
        v = v * .6 + r_.uniform(-1, 1)
        out.append(v * .6 + (.10 * (j - 13) * .4 if STATE[i] == 1 else 0) - (max(0, j - 19) * .55 if STATE[i] == 2 else 0) - (max(0, j - 21) * .2 if STATE[i] == 0 else 0))
    return out


def ith_page(p, t, c):
    sky(p, "#10211c", "#0f2a22", "#0b1f1a")
    g_, a_, r_ = c.k("colors", .4, .1), c.k("colors", .4, 2.0), c.k("colors", .4, 3.6)
    z = c.k("cloud", 1.0, .2)
    with at(p, 0, 0, 1):
        rect(p, 90, 40, 1240, 850, "#f1e6cf", 10, INK, 5)
        text(p, 130, 84, "MONDAY", 40, INK, CAPS, bold=True, spacing=6, align="l")
        text(p, 1290, 84, "one page", 32, "#7a5a48", italic=True, align="r")
        for i in range(12):
            x, y = 124 + (i % 4) * 298, 120 + (i // 4) * 252
            k = (a_, g_, r_)[STATE[i]]
            cc = STATE_C[STATE[i]]
            rect(p, x, y, 280, 236, mix("#e2d3b4", cc, .22 * k), 10, mix("#a8947a", cc, k), 5)
            text(p, x + 140, y + 34, KPI[i], 28, INK, CAPS, bold=True)
            pts = [(x + 22 + j * 9.4, y + 146 - v * 22) for j, v in enumerate(spark(i))]
            rect(p, x + 18, y + 108, 244, 76, col("#7a6a58", .18), 4)
            stroke(p, smooth(pts), INK, 4)
            dot(p, pts[-1][0], pts[-1][1], 9, mix("#7a6a58", cc, k), line_=INK, w=2)
            lab = ("watch", "leave it", "act")[STATE[i]]
            text(p, x + 140, y + 210, lab, 27, mix(cc, INK, .45), CAPS, bold=True, italic=True, a=k)
        if STATE.index(2) is not None and r_:
            i = STATE.index(2)
            x, y = 124 + (i % 4) * 298, 120 + (i // 4) * 252
            ring_ = 1 + .03 * math.sin(t * 6)
            p.setBrush(Qt.NoBrush); p.setPen(QPen(col(RED, r_), 8)); p.drawRoundedRect(QRectF(x - 8 * ring_, y - 8 * ring_, 280 + 16 * ring_, 236 + 16 * ring_), 14, 14)
    m = c.k("monday", .6)
    if m and z < 1:
        with at(p, 1620, 300, pop(m), alpha=1 - z):
            clockface(p, 0, 0, 150, 9, lerp(0, 15, c.k("monday", 2.0, .4)))
            text(p, 0, 210, "15 minutes", 54, CREAM, CAPS, bold=True)
    if z:                                                       # the storm, while it is small
        with at(p, 1620, 230, .9 + .1 * z, alpha=z):
            cloud(p, 0, 0, 1.0, "#6a6f8a")
            stroke(p, poly([(8, 44), (-14, 78), (10, 78), (-8, 116)], False), GOLD, 7)
            for i, s_ in enumerate(("supplier slips", "3 weeks", "customers notice")):
                k = c.k("cloud", .5, .8 + i * 1.3)
                text(p, 0, 176 + i * 58, s_, 42 if i != 1 else 48, ("#ff8a6a", GOLD, CREAM)[i], CAPS, bold=i == 1, italic=i != 1, a=k)
    person(p, 1500, 906, .98, "penelope", "point", -1, 0, t, 2)
    person(p, 1690, 906, .98, "odysseus", "stand", -1, 0, t)
    person(p, 1850, 906, .92, "telemachus", "think", -1, 0, t, 3)


# ------------------------------------------------------------------------------------------------ home
def home_office(p, t, c):
    s = c.since("tenTo")
    sky(p, "#3a2430", "#8a4a3a", "#e0905a")
    sun(p, 1500, 520, 90, t)
    sea(p, 640, t, "#7a4040", "#4a2430", 5, 3, .5, deco=False)
    shut = c.k("tenTo", .5, 3.6)
    up = c.k("tenTo", .8, 4.2)
    rect(p, 0, 0, 1180, 930, "#3a2219")                          # the wall, with a window onto the bay
    rect(p, 640, 130, 420, 330, "#8a4a3a", 4, INK, 8)
    p.save(); p.setClipRect(QRectF(644, 134, 412, 322), Qt.IntersectClip)
    sky(p, "#5a3040", "#e0905a", h=460); sun(p, 860, 370, 46, t); rect(p, 640, 380, 420, 90, "#7a4040")
    p.restore()
    line(p, 850, 130, 850, 460, INK, 6)
    clockface(p, 420, 230, 100, 17, 50 + s * .1)
    rect(p, 0, 850, 1180, 90, "#1c1110", 0, CLAY, 3)
    rect(p, 1172, 0, 16, 930, INK)
    table(p, 470, 860, 360, h=128)
    if up < .5:
        person(p, 420, 862, 1.4, "odysseus", "type", 1, 0, t)
    else:
        person(p, 420 + 90 * (s - 4.6) * (s > 4.6), 862, 1.4, "odysseus", walk(t, 6), 1, 0, t)
    if shut < .5:
        laptop(p, 600, 730, 1.7)
    else:
        rect(p, 545, 720, 120, 13, INK, 4, CREAM, 2.5)


def home_road(p, t, c):
    dog_on = c.k("walk", .01, .4)
    z = 1 + .42 * c.k("early", 1.2, -.6)
    with at(p, 1290 * (1 - z), 800 * (1 - z), z):
        sky(p, "#2a2440", "#8a4a5a", "#f0a868")
        stars(p, t, 14, 50, 240, .6)
        sun(p, 330, 640, 90, t)
        sea(p, 650, t, "#8a4a4a", "#5a2a3a", 5, 3, .5, deco=False)
        path = smooth([(-60, 800), (500, 770), (1100, 780), (2000, 760)])
        path.lineTo(2000, 960); path.lineTo(-60, 960); path.closeSubpath()
        fill(p, path, "#3a2a20", CLAY, 4)
        cedar(p, 760, 790, 1.7, "#1f7a58", sway=1.2 * math.sin(t))
        cedar(p, 905, 786, 1.0, GREEN_L, sway=1.4 * math.sin(t + 1))
        rect(p, 1430, 420, 520, 380, CREAM, 0, INK, 5)               # the house
        fill(p, poly([(1390, 424), (1690, 270), (1990, 424)]), CLAY, INK, 5)
        rect(p, 1480, 560, 130, 240, "#5a2c1c", 0, INK, 5); glow(p, 1545, 680, 200, GOLD, .6); rect(p, 1486, 566, 118, 234, "#f0b86a")
        rect(p, 1690, 540, 150, 120, "#f0b86a", 0, INK, 5); line(p, 1765, 540, 1765, 660, INK, 4); line(p, 1690, 600, 1840, 600, INK, 4)
        rect(p, 1800, 262, 40, 80, CLAY, 0, INK, 4)
        for i in range(8):
            q = (t * .25 + i / 8) % 1
            dot(p, 1820 + 50 * q + 8 * math.sin(q * 9), 256 - 150 * q, 7 + 16 * q, col(CREAM, .5 * (1 - q)))
        s = c.since("walk")
        ox = min(1010 + 0, 120 + max(0, t) * 190)
        moving = ox < 1010
        hug = c.since("argos")
        dx = max(1105, 1460 - max(0, s - .6) * 330)
        arrived = dx <= 1106
        up = .9 * abs(math.sin(t * 5)) if arrived and hug < 5.4 else 0
        person(p, ox, 870, 1.05, "odysseus", walk(t, 6) if moving else "talk" if c.talk("O") > .04 else ((44, 30), (12, 16), (6, 0), (-6, 0), 8, 10) if hug < 5.6 else "stand", 1, c.talk("O"), t)
        dog(p, dx, 874 - 26 * up, 1.05, t, -1, happy=1, up=up)
        pk = c.k("argos", .8, 1.2)
        if pk:
            person(p, 1545 - 190 * c.k("early", 1.0, -.8), 870 - 60 * (1 - c.k("early", 1.0, -.8)) + 0, 1.0, "penelope", "talk" if c.talk("P") > .04 else "stand", -1, c.talk("P"), t, 2, alpha=pk)


def home_dinner(p, t, c):
    why = c.k("why", .5)
    z = 1.0 + .05 * ease(t / 24) + .16 * c.k("fish", 1.4, 1.2)
    with at(p, 960 * (1 - z), 640 * (1 - z), z):
        rect(p, -200, -200, W + 400, H + 200, "#5a3020")
        glow(p, 960, 250, 1000, GOLD, .5)
        line(p, 960, -20, 960, 130, INK, 5); fill(p, poly([(870, 196), (1050, 196), (1000, 128), (920, 128)]), GOLD, INK, 4)
        rect(p, 1420, 190, 300, 270, "#1a2440", 0, INK, 10)
        p.save(); p.setClipRect(QRectF(1424, 194, 292, 262), Qt.IntersectClip); stars(p, t, 21, 260, 460); moon(p, 1650, 260, 26); p.restore()
        line(p, 1570, 190, 1570, 460, INK, 7)
        rect(p, 1400, 456, 340, 22, "#8a5a2c", 3, INK, 4)
        owl(p, 1500, 458, 1.35, t, blink=0 < c.since("why") - 1.2 < .25)
        for i, v in enumerate((3, 5, 4)):                            # a shelf with a small cedar
            rect(p, 330 + i * 46, 330 - v * 16, 34, v * 16, (CLAY, WINE, GREEN_L)[i], 6, INK, 3)
        rect(p, 290, 330, 260, 14, "#8a5a2c", 2, INK, 3); cedar(p, 505, 330, .5)
        rect(p, -200, 850, W + 400, 200, "#2a1510", 0, CLAY, 3)
        look = c.k("fish", .5, 2.0)
        people = (("odysseus", 480, 1, "O"), ("penelope", 1500, -1, "P"), ("telemachus", 1090, -1, "T"))
        for i, (who, x, f, spk) in enumerate(people):
            q = (math.sin(t * 1.5 + i * 2) + 1) / 2 * (1 - look)
            ps = ((58 + 14 * q, 40 + 40 * q), (44, 50), (88, -84), (82, -84), 3, 3 - 6 * look)
            if who == "telemachus":
                ps = ((58 + 14 * q, 40 + 40 * q), (44, 50), (5, 0), (-5, 0), 0, 0)
                person(p, 985, 836, 1.18, who, ps, -1 if t % 9 < 4.5 and not look else 1, c.talk(spk), t, i)
            else:
                person(p, x, 880, 1.42, who, ps, f, c.talk(spk), t, i, mood=look)
        table(p, 560, 880, 850, "#8a5a2c", 172)
        for x in (680, 985, 1290):
            plate(p, x, 700, True, 1.35)
        for x in (820, 1140):
            cup(p, x, 690)
        dog(p, 1010, 892, .95, t, 1, happy=.4)
        for x in (450, 1530):
            rect(p, x - 44, 768, 88, 14, "#8a5a2c", 3, INK, 3); rect(p, x - 38, 782, 10, 98, "#8a5a2c", 0, INK, 2); rect(p, x + 28, 782, 10, 98, "#8a5a2c", 0, INK, 2)
    k = c.k("ledger", .6) * (1 - c.k("fish", .5, -.5))
    if k and tablet(p, 520, 110, 880, 470, k, "THE LEDGER", "#f1e6cf", .97, "#8a5a2c"):
        for j, (h_, x) in enumerate((("decision", 570), ("expected", 1130), ("got", 1330))):
            text(p, x, 208, h_, 28, "#7a5a48", italic=True, align="l" if j == 0 else "r")
        rows = (("Saturday roster", "✓", "✓"), ("Drop the tent", "✓", "✓"), ("Three phone calls", "✓", "✓"), ("Raise two prices", "✓", "✓"), ("The spring campaign", "✓", "0"))
        for i, (a_, b_, d_) in enumerate(rows):
            q = c.k("ledger", .3, .5 + i * .45)
            y = 262 + i * 58
            line(p, 570, y + 29, 1350, y + 29, col("#8a5a2c", .4 * q), 2)
            text(p, 570, y, a_, 36, INK, align="l", a=q)
            text(p, 1100, y, b_, 36, INK, SANS, a=q)
            text(p, 1308, y, d_, 42 if d_ == "0" else 36, RED if d_ == "0" else "#1f7a58", SANS, a=q)


def home_choose(p, t, c):
    sky(p, "#081020", "#16304a", "#3a5a6a")
    stars(p, t, 3, 190, 620)
    moon(p, 330, 200, 54)
    sea(p, 660, t, "#1f4a5a", "#0c1c28", 7, 5, .6)
    path = smooth([(-60, 800), (240, 720), (560, 770), (760, 930)])
    path.lineTo(-60, 960); path.closeSubpath()
    fill(p, path, "#0c1514", CLAY, 3)
    g = .5 + 1.1 * ease(t / 9)
    cedar(p, 300, 742, 1.0 * g, GREEN_L, sway=1.1 * math.sin(t))
    ship(p, 1500, 812, .7, t, sail=.05, tilt=1.2 * math.sin(t))
    q = c.k("choose", 1.0)
    if tablet(p, 620, 210, 1100, 300, q, None, "#f1e6cf", .97, "#8a5a2c"):
        s_ = "“It's always been …”"
        n = int(clamp((c.since("choose") - .6) / 1.6) * len(s_))
        text(p, 690, 310, s_[:n], 72, INK, italic=True, align="l")
        k = c.k("choose", .5, 3.0)
        if k:
            text(p, 690, 430, "worth about", 48, "#7a5a48", align="l", a=k)
            text(p, 1010, 430, "€", 72, GREEN, CAPS, bold=True, align="l", a=k)
            line(p, 1070, 456, 1070 + 420 * k, 456, INK, 5)
            if t % 1 < .55:
                line(p, 1084, 400, 1084, 446, INK, 5)


@lru_cache(None)
def cover():
    return QImage(str(Path(__file__).resolve().parents[2] / "ebook" / "images" / "cover.jpg"))


def home_end(p, t, c):
    sky(p, "#00251b", GREEN, "#0f6b4d")
    meander(p, 0, 26, W, 5, GOLD, t * 10)
    k = ease(t / 1.0)
    with at(p, 420, 480, .94 + .06 * k, rot=-3, alpha=k):
        rect(p, -266, -390, 532, 790, col(INK, .5), 8)
        p.drawImage(QRectF(-260, -390, 520, 780), cover())
    a = ease((t - .8) / .8)
    text(p, 860, 200, "Every number in this story", 50, CREAM, align="l", a=a)
    text(p, 860, 264, "has a chapter behind it.", 50, CREAM, align="l", a=a)
    b = ease((t - 1.8) / .8)
    text(p, 860, 372, "Free e-book: From Gut Feel to Good Decisions", 40, GOLD, bold=True, align="l", a=b)
    text(p, 860, 430, "kedrosanalytics.com/ebook", 56, WHITE if False else "#ffffff", CAPS, bold=True, align="l", a=b)
    d = ease((t - 3.0) / .8)
    text(p, 860, 540, "The worked examples and free demos", 40, GOLD, bold=True, align="l", a=d)
    text(p, 860, 598, "mattprotopapas.github.io", 56, "#ffffff", CAPS, bold=True, align="l", a=d)
    e = ease((t - 4.2) / .8)
    text(p, 860, 708, "Talk through your first decision", 40, GOLD, bold=True, align="l", a=e)
    text(p, 860, 766, "kedrosanalytics.com", 56, "#ffffff", CAPS, bold=True, align="l", a=e)
    owl(p, 1720, 880, 1.7, t)


def home_credits(p, t, c):
    sky(p, "#120c0b", "#1f1210")
    meander(p, 0, 26, W, 5, CLAY)
    a = ease(t / .8)
    text(p, 960, 150, "THE LONG WAY HOME", 66, CREAM, CAPS, bold=True, spacing=8, a=a)
    text(p, 960, 226, "after Homer, and after the e-book and blog of Matt Protopapas · Kedros Analytics", 34, GOLD, italic=True, a=a)
    b = ease((t - 1) / .8)
    block(p, 960, 420, "The figures come from the published demonstrations behind the e-book. Each one uses synthetic data: a computer-generated company, not a client. "
                       "Several of them were woven into one story here, so the amounts do not add up to one company's result.", 38, 1500, CREAM, a=b)
    block(p, 960, 610, "They show how a method works. They are not a forecast of what you will find in your own company.", 38, 1100, CREAM, a=b)
    text(p, 960, 730, "Drawings, music and voices were made by computer.", 32, "#a8947a", a=ease((t - 2) / .8))
    text(p, 960, 784, "The dog is fine.", 38, GOLD, italic=True, a=ease((t - 4) / .8))
    dog(p, 940, 912, .8, t, 1, happy=1, c=INK, line_=CLAY_L)


SHOTS = {
    "strait": [("ahead", strait_a), ("same", strait_average), ("hid", strait_forecast), ("channel", strait_pass)],
    "storm": [("poseidon", storm_god), ("onevoy", storm_fleet), ("credit", storm_calm)],
    "ithaca": [("hall", ith_hall), ("slowones", ith_books), ("bow", ith_bow), ("shot", ith_shot), ("colors", ith_page)],
    "home": [("tenTo", home_office), ("walk", home_road), ("same", home_dinner), ("choose", home_choose), ("end", home_end), ("credits", home_credits)],
}
