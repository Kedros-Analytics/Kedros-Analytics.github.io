"""Scenes: prologue, the Lotus Eaters, the Bag of Winds, Athena on the beach."""
from kit import *


def amphora(p, x, y, s, t):
    body = smooth([(-64, -380), (-60, -300), (-120, -238), (-206, -120), (-206, 30), (-150, 190), (-72, 320), (-62, 352), (62, 352), (72, 320),
                   (150, 190), (206, 30), (206, -120), (120, -238), (60, -300), (64, -380)], True)
    with at(p, x, y, s):
        for f in (-1, 1):
            stroke(p, smooth([(f * 62, -350), (f * 150, -350), (f * 176, -260), (f * 150, -190)]), INK, 40)
            stroke(p, smooth([(f * 62, -350), (f * 150, -350), (f * 176, -260), (f * 150, -190)]), CLAY, 28)
        fill(p, body, CLAY, INK, 5)
        p.save()
        p.setClipPath(body, Qt.IntersectClip)
        rect(p, -230, -400, 460, 50, INK)
        meander(p, -230, -226, 460, 4.6, INK, t * 22)
        rect(p, -230, -190, 460, 8, INK)
        rect(p, -230, 118, 460, 8, INK)
        scroll(p, -230, 134, 460, 30, INK, t * 22)
        rays(p, -200, 356, 400, 13, 120, INK)
        for base in (0, 1040):                                  # the frieze turns past
            ox = base - (t * 34) % 1040
            ship(p, ox - 40, 92, .52, t, hull=INK, trimc=CLAY_L, sailc=INK, emblem=CLAY)
            person(p, ox + 260, 114, .8, "black", walk(t, 3), 1)
            person(p, ox + 350, 114, .8, "blackf", "talk", -1)
            dog(p, ox + 470, 114, .9, t, c=INK, line_=CLAY)
            person(p, ox + 620, 114, .8, "black", "arms", 1)
            van(p, ox + 800, 114, .72, INK)
        g = QLinearGradient(-210, 0, 210, 0)
        for k, a in ((0, .72), (.26, .0), (.6, .0), (1, .8)):
            g.setColorAt(k, col(INK, a))
        p.fillRect(QRectF(-230, -400, 460, 770), QBrush(g))
        p.restore()


def horse(p, x, y, s=1.0, c=CLAY, dark=INK):
    """A wooden horse made of pallets."""
    with at(p, x, y, s):
        for pts in ([(-110, -60), (-92, -60), (-84, -170), (-112, -170)], [(74, -60), (94, -60), (104, -170), (74, -170)]):
            fill(p, poly(pts), c, dark, 3)
        fill(p, poly([(-130, -164), (118, -164), (124, -250), (-126, -250)]), c, dark, 3)
        fill(p, poly([(66, -244), (124, -230), (176, -330), (204, -318), (212, -346), (150, -392), (120, -380)]), c, dark, 3)
        for i in range(6):
            line(p, -126, -238 + i * 13, 120, -238 + i * 13, col(dark, .5), 2)
        for i in range(5):
            line(p, 78 + i * 15, -256 - i * 26, 62 + i * 15, -270 - i * 26, dark, 7)
        line(p, -126, -244, -160, -170, dark, 9)
        rect(p, -150, -62, 290, 16, c, 2, dark, 3)
        for wx in (-104, 94):
            dot(p, wx, -24, 25, dark)
            ring(p, wx, -24, 15, c, 4)
        rect(p, -30, -226, 58, 46, dark, 3)
        dot(p, -10, -204, 4, CREAM); dot(p, 10, -204, 4, CREAM)
        dot(p, 164, -356, 5, dark)


def interior(p, x, y, w, h, lamp, k=1.0, wall="#3a2219"):
    """A room seen from the street: x, y is the lower left corner."""
    rect(p, x - 14, y - h - 14, w + 28, h + 14, INK, 4, CLAY, 4)
    rect(p, x, y - h, w, h, wall)
    p.save()
    p.setClipRect(QRectF(x, y - h, w, h), Qt.IntersectClip)
    glow(p, x + w * lamp, y - h * .78, h * 1.25, GOLD, .62 * k)
    p.restore()
    fill(p, poly([(x + w * lamp - 34, y - h * .78), (x + w * lamp + 34, y - h * .78), (x + w * lamp + 14, y - h * .9), (x + w * lamp - 14, y - h * .9)]), GOLD, INK, 2)
    line(p, x + w * lamp, y - h, x + w * lamp, y - h * .9, INK, 3)


def table(p, x, y, w, c="#6b3f25", h=84):
    rect(p, x, y - h, w, 13, c, 3, INK, 2.4)
    for lx in (x + 14, x + w - 26):
        rect(p, lx, y - h + 13, 12, h - 13, c, 0, INK, 2)


def plate(p, x, y, food=False, s=1.0):
    dot(p, x, y, 30 * s, CREAM, 6 * s, INK, 2)
    if food:
        fish(p, x, y - 8 * s, .5 * s)


def fish(p, x, y, s=1.0, c="#9fb8bd"):
    with at(p, x, y, s):
        fill(p, smooth([(-46, 0), (-10, -17), (34, -4), (36, 4), (-10, 15)], True), c, INK, 3)
        fill(p, poly([(30, 0), (58, -18), (52, 0), (58, 18)]), c, INK, 3)
        dot(p, -28, -3, 3.4, INK)


# ------------------------------------------------------------------------------------------------ prologue
def pro_vase(p, t, c):
    sky(p, "#120c0b", "#1f1210", "#2b1711")
    glow(p, 960, 470, 900, CLAY, .24)
    z = lerp(.98, 1.5, ease(t / 13))
    with at(p, 960, lerp(478, 520, ease(t / 13)), z, alpha=ease(t / 1.6)):
        amphora(p, 0, 0, 1.08, t)


def pro_firm(p, t, c):
    sky(p, "#d98a55", "#cf7440", "#c0632f")
    meander(p, -10, 36, W + 20, 5, INK, t * 6)
    rect(p, 0, 790, W, 160, INK)
    rays(p, 0, 926, W, 40, 46, "#3a1d14")
    k = c.k("assets", .5)
    temple(p, 960, 792, 620, 430, INK, "#e59a62", "ODYSSEUS & CO.", cols=8, size=30)
    w = c.k("war", .9)
    if w > 0:
        horse(p, lerp(-300, 330, w), 792, .86, "#3a1d14", "#e59a62")
    for i, vx in enumerate((90, 226, 362, 498, 1352, 1478, 1604)):
        q = pop(c.k("assets", .45, 1.0 + i * .12))
        if q > .02:
            van(p, vx, 792, .54 * q, INK, t=t)
    q = pop(c.k("assets", .6, 2.5))
    if q > .02:                                                   # the café
        with at(p, 1786, 792, q):
            rect(p, -120, -190, 240, 190, INK)
            for i in range(6):
                fill(p, poly([(-140 + i * 47, -190), (-140 + i * 47 + 47, -190), (-140 + i * 47 + 40, -150), (-140 + i * 47 + 7, -150)]), CREAM if i % 2 else INK, INK, 2)
            text(p, 0, -214, "CAFÉ", 34, INK, CAPS, bold=True, spacing=6)
            rect(p, -90, -124, 76, 124, "#cf7440")
            rect(p, 16, -124, 80, 66, "#e59a62")
    m = c.talk("O")
    person(p, 960, 794, .72 + .08 * c.k("name", .8), "odysseus", blend("stand", "arms", c.k("war", .6, 2.4)), 1, m, t, ink=True)
    if c.k("name") > 0:
        text(p, 960, 150, "Ο Δ Υ Σ Σ Ε Υ Σ", 64, INK, CAPS, bold=True, spacing=10, a=c.k("name", .8, .4))


def pro_bay(p, t, c):
    pan = lerp(0, -760, c.k("table", 2.6)) + 760 * c.k("start", 1.6)
    z = 1.0
    sky(p, "#081020", "#122238", "#27324a")
    stars(p, t, 3, 170, 520)
    moon(p, 1080 + pan * .15, 190, 52)
    with at(p, pan, 0, z):
        island(p, 2300, 720, 1300, 360, "#0f1826", 5)
        sea(p, 650, t, "#17304a", "#0a1420", 7, 5, .7)
        for i in range(14):
            rect(p, 1080 + pan * -.0 + math.sin(t + i) * 10 - 30 + (i % 3) * 8, 676 + i * 16, 60 - i * 2, 3, col(CREAM, .35 - i * .02), 1)
        # the office
        island(p, 330, 960, 1500, 210, "#0c1119", 2)
        interior(p, 90, 800, 620, 420, .68, wall="#33201a")
        for i in range(4):                                       # shelves of paper
            rect(p, 118, 440 + i * 74, 150, 8, INK)
            for j in range(9):
                rect(p, 122 + j * 16, 440 + i * 74 - 30 - (j * 7 + i * 5) % 22, 12, 30 + (j * 7 + i * 5) % 22, [CLAY, CREAM, WINE, CLAY_L][(i + j) % 4], 1)
        table(p, 420, 800, 250)
        for i in range(9):
            rect(p, 588 + (i % 3) * 2, 706 - i * 8, 62, 7, CREAM if i % 2 else CLAY_L, 1, INK, 1)
        hd = person(p, 400, 806, .92, "odysseus", "type", 1, c.talk("O"), t)
        laptop(p, 500, 716, 1.1)
        # home
        island(p, 2350, 970, 1500, 230, "#0c1119", 8)
        interior(p, 1960, 800, 640, 400, .42, wall="#4a281c")
        table(p, 2130, 800, 290)
        plate(p, 2190, 712, True); plate(p, 2350, 712, True)
        person(p, 2100, 806, .9, "penelope", "sit", 1, 0, t, 2)
        rect(p, 2436, 690, 12, 110, "#6b3f25", 0, INK, 2); rect(p, 2392, 744, 54, 11, "#6b3f25", 0, INK, 2)      # the empty chair
        rect(p, 2394, 752, 9, 48, "#6b3f25", 0, INK, 2)
        rect(p, 2512, 600, 76, 200, "#2a1712", 2, CLAY, 3); dot(p, 2526, 706, 5, GOLD)
        dog(p, 2470, 800, .62, t, 1, c="#1b1210")
    a = c.k("onemore", 1.4)
    if a:
        p.fillRect(QRectF(0, 0, W, STAGE), col(INK, .45 * a))


def pro_title(p, t, c):
    sky(p, "#1a0d1c", "#5b1f2e", "#cf7440", "#f2b838")
    sun(p, 960, 560, 150, t)
    sea(p, 600, t, "#5b1f2e", "#1a0d18", 11, 5, .9, start=0)
    ship(p, lerp(700, 900, t / 7), 742, .74, t, row=1, tilt=1.6 * math.sin(t * 1.1), crew=[("crew1", -130, "steer", 0), ("odysseus", 120, "point", 0)])
    a = ease((t - .5) / 1.2)
    text(p, 960, 190, "THE LONG WAY HOME", 122, CREAM, CAPS, bold=True, spacing=12, a=a, halo=INK)
    text(p, 960, 298, "a small-business Odyssey", 50, GOLD, CAPS, italic=True, a=ease((t - 1.5) / 1), halo=INK)


# ------------------------------------------------------------------------------------------------ the Lotus Eaters
def lotus_bg(p, t):
    sky(p, "#e8b27a", "#dd9156", "#c96a39")
    glow(p, 960, 300, 900, "#f7dca8", .5)
    rect(p, 0, 770, W, 200, "#7a3a20")
    for i in range(13):
        k = (i * 157) % W
        with at(p, k, 790 + (i % 3) * 30, 1.7 + .5 * (i % 3), rot=5 * math.sin(t * .7 + i)):
            flower(p, 0, 0)
    for i in range(24):                                      # petals in the air
        x = (i * 173 + t * (18 + i % 7 * 4)) % (W + 100) - 50
        y = (i * 97 + t * (24 + i % 5 * 6)) % 820
        with at(p, x, y, 1, rot=t * 40 + i * 50):
            fill(p, smooth([(0, 0), (8, -7), (0, -18), (-8, -7)], True), col("#fbe3dd", .8))


def couch(p, x, y, w=330, c="#5a1c20"):
    rect(p, x - w / 2, y - 62, w, 26, c, 10, INK, 3)
    rect(p, x - w / 2 - 6, y - 104, 60, 56, c, 18, INK, 3)
    for lx in (x - w / 2 + 14, x + w / 2 - 30):
        rect(p, lx, y - 38, 16, 38, INK)


def smoke(p, x, y, s, k, size=58, c=INK):
    """Words that rise like smoke."""
    if k <= 0 or k >= 1:
        return
    a = min(1, k * 6, (1 - k) * 4)
    with at(p, x + 24 * math.sin(k * 7), y - 130 * k, 1, rot=2.4 * math.sin(k * 5)):
        text(p, 0, 0, s, size, c, CAPS, italic=True, bold=True, a=a)


def lotus_wide(p, t, c):
    z = lerp(1, 1.1, ease(t / 22))
    with at(p, 960 * (1 - z), 700 * (1 - z), z):
        lotus_bg(p, t)
        for i, (x, who, f) in enumerate(((520, "lotus1", 1), (1030, "lotus2", 1), (1540, "lotus3", -1))):
            couch(p, x, 830, 350)
            spk = ("L1", "L2", "L3")[i]
            hd = person(p, x - 40 * f, 824, .98, who, "recline", f, c.talk(spk), t, i)
            flower(p, hd["a"][0], hd["a"][1] + 6, 1.1 + .1 * math.sin(t + i))
    smoke(p, 960, 470, "Cost plus forty percent.", c.since("cost") / 3.4)
    smoke(p, 1400, 480, "Twenty percent off always works.", c.since("off") / 3.6)
    smoke(p, 900, 420, "First come, first served.", c.since("first") / 4)
    person(p, lerp(-120, 170, ease((t - 5) / 4)), 850, 1.0, "odysseus", walk(t) if 5 < t < 9 else "stand", 1, 0, t, ink=True)


def lotus_talk(p, t, c):
    lotus_bg(p, t)
    couch(p, 1330, 860, 520)
    person(p, 1420, 852, 1.5, "lotus1", "recline", -1, c.talk("L1"), t, 1)
    nod = 12 * max(0, math.sin(c.since("nod") * 4)) if 0 < c.since("nod") < 1.6 else 0
    ps = list(POSES["talk"] if c.talk("O") > .05 else POSES["think"] if c.since("always") > 0 else POSES["stand"])
    ps[5] += nod
    person(p, 500, 900, 1.62, "odysseus", tuple(ps), 1, c.talk("O"), t, ink=True)
    k = c.k("three", .5)
    h = c.k("habit", .8)
    if k and h < 1:
        bignum(p, 930, 320 - 8 * math.sin(t * 2), "3", k * (1 - h), 300, INK, CLAY_L)
    if h:                                                      # the same Saturday, again and again
        with at(p, 960, 380, 1, alpha=h):
            for i in range(12):
                a = i / 12 * 360 + t * 16
                with at(p, 0, 0, rot=a):
                    with at(p, 0, -250, rot=-a):
                        rect(p, -44, -50, 88, 96, CREAM, 5, INK, 3)
                        rect(p, -44, -50, 88, 26, WINE, 5, INK, 3)
                        text(p, 0, -37, "SAT", 20, CREAM, CAPS, bold=True)
                        text(p, 0, 10, "3", 52, INK, CAPS, bold=True)
            text(p, 0, 0, "always", 68, INK, CAPS, italic=True, bold=True)


def cafe_front(p, x, y, s=1.0, staff=3, t=0.0):
    with at(p, x, y, s):
        rect(p, -330, -400, 660, 400, "#5a2c1c", 0, INK, 4)
        rect(p, -270, -270, 380, 200, "#f0b86a", 4, INK, 4)
        p.save()
        p.setClipRect(QRectF(-270, -270, 380, 200), Qt.IntersectClip)
        for i in range(staff):
            person(p, -200 + i * 104, 10, .82, ("crew1", "crew2", "crew3", "crew1")[i], "hold" if (t * 1.3 + i) % 2 < 1 else "talk", 1 if i % 2 else -1, 0, t * 1.6, i)
        p.restore()
        rect(p, -290, -78, 420, 18, "#8a5a2c", 3, INK, 3)
        rect(p, 160, -290, 130, 290, "#2a1712", 0, INK, 4)
        for i in range(10):
            fill(p, poly([(-350 + i * 70, -400), (-280 + i * 70, -400), (-286 + i * 70, -320), (-344 + i * 70, -320)]), CREAM if i % 2 else WINE, INK, 2.5)
        text(p, 0, -440, "CAFÉ ITHACA", 50, CREAM, CAPS, bold=True, spacing=8)


def clockface(p, x, y, r, hh, mm, c=CREAM):
    dot(p, x, y, r, c, line_=INK, w=5)
    for i in range(12):
        a = i * math.pi / 6
        line(p, x + math.sin(a) * r * .82, y - math.cos(a) * r * .82, x + math.sin(a) * r * .92, y - math.cos(a) * r * .92, INK, 4)
    a = math.radians((hh % 12 + mm / 60) * 30)
    line(p, x, y, x + math.sin(a) * r * .5, y - math.cos(a) * r * .5, INK, 8)
    a = math.radians(mm * 6)
    line(p, x, y, x + math.sin(a) * r * .76, y - math.cos(a) * r * .76, WINE, 5)


def lotus_queue(p, t, c):
    sky(p, "#f0c58c", "#e39a5f", "#cf7440")
    sea(p, 610, t, "#b75d33", "#8a3f24", 5, 4, .5, deco=False)
    rect(p, 0, 800, W, 140, "#3a1d14")
    cafe_front(p, 400, 806, 1.0, 3, t)
    clockface(p, 830, 300, 74, 12, 30 + t * .35)
    for i in range(11):
        leave = i in (4, 6, 7, 9, 10)
        go = c.since("queue") - 2.6 - (i % 5) * .75
        x, f, ps, a = 830 + i * 100, -1, "stand", 1.0
        if leave and go > 0:
            x += go * 150
            f, ps, a = 1, walk(t + i), 1 - ease((go - 2.2) / 1.8)
        else:
            ps = "think" if (i + int(t / 1.4)) % 4 == 0 else "stand"
        if a > 0:
            person(p, x, 868 + (i % 2) * 10, .8, "black" if i % 3 else "blackf", ps, f, 0, t, i, alpha=a)
            if leave and go > 0:
                coin(p, x, 590 - go * 34, 24, a * .9)
    k = c.k("silent", .7, .8)
    if tablet(p, 1130, 130, 620, 300, k, "THE ACCOUNTS"):
        for i, (n, v) in enumerate((("Sales", "✓"), ("Wages", "✓"), ("Rent", "✓"), ("Customers who left", "—"))):
            text(p, 1180, 232 + i * 48, n, 34, CREAM if i < 3 else GOLD, align="l")
            text(p, 1700, 232 + i * 48, v, 34, CREAM if i < 3 else GOLD, SANS, align="r")


def lotus_leave(p, t, c):
    lotus_bg(p, t)
    sea(p, 700, t, "#a8502c", "#5a2415", 9, 5, .8)
    ship(p, 1050 + t * 34, 770, .95, t, row=1, tilt=1.5 * math.sin(t), crew=[("crew1", -130, "steer", 0), ("crew2", -40, "stand", 0)],
         draw_on_deck=lambda q: flower(q, 118, -140, .9))
    ship_x = 1050 + t * 34
    person(p, ship_x + 100, 742, .4, "odysseus", "hold", -1, 0, t)


# ------------------------------------------------------------------------------------------------ the Bag of Winds
def swirl(p, x, y, r, t, c, w=6, turns=2.6):
    path = QPainterPath()
    for i in range(70):
        a = i / 70 * turns * 6.283 + t
        q = r * (i / 70)
        (path.moveTo if i == 0 else path.lineTo)(x + q * math.cos(a), y + q * math.sin(a) * .8)
    stroke(p, path, c, w)


def bag(p, x, y, s=1.0, t=0.0, open_=0.0):
    with at(p, x, y, s):
        j = 4 * math.sin(t * 9)
        fill(p, smooth([(-40, -120), (-96 - j, -60), (-104 + j, 0), (-50, 44), (50, 44), (104 - j, 0), (96 + j, -60), (40, -120)], True), "#8a5a2c", INK, 4)
        if open_ < .5:
            fill(p, smooth([(-46, -122), (-60, -164), (-10, -150), (24, -172), (60, -156), (42, -122)], True), "#8a5a2c", INK, 4)
            line(p, -46, -122, 46, -122, CREAM, 9)
        else:
            dot(p, 0, -120, 46, INK, 14, "#8a5a2c", 4)
        text(p, 0, -28, "–20%", 60, CREAM, CAPS, bold=True)


def winds_aeolus(p, t, c):
    sky(p, "#2a3b52", "#6f7f93", "#e0a06a")
    for i in range(7):
        cloud(p, (i * 330 + t * (14 + i * 3)) % (W + 500) - 250, 130 + (i * 83) % 330, .9 + (i % 3) * .35, mix("#6f8fa6", CREAM, .3 + .1 * (i % 3)), .75)
    sea(p, 760, t, "#33506a", "#16273a", 8, 4)
    for x, s_ in ((1260, 2.3), (1480, 2.0), (1060, 1.7)):
        cloud(p, x, 830, s_, "#c9d6dd")
    hd = person(p, 1300, 800, 1.75, "aeolus", blend("stand", "hold", c.k("bag", .6)), -1, c.talk("E"), t, 1)
    for i in range(3):
        swirl(p, 1560 + i * 90, 300 + i * 120, 90, t * 3 + i, col(CREAM, .5), 5)
    k = pop(c.k("bag", .7))
    if k > .02:
        bag(p, hd["a"][0] - 60, hd["a"][1] + 110, 1.25 * k, t)
    ship(p, 330, 838, .92, t, sail=.05, tilt=math.sin(t))
    person(p, 420, 812, 1.0, "odysseus", "talk" if t > 2 else "stand", 1, 0, t)


def winds_sail(p, t, c):
    sleep, storm = c.k("asleep", 1), c.k("friday", .5, 1.6)
    sky(p, mix("#3a2a4a", "#150f1d", storm), mix("#c9713d", "#3a1f35", storm), mix(GOLD, "#5a2f3a", storm))
    sun(p, 300, 560, 90, t) if storm < .5 else None
    near = c.k("nine", 5, 1.5)
    island(p, lerp(2150, 1610, near) + storm * 500, 636, 620, 260, mix("#5a2f3a", INK, .3), 4)
    if near > .3:
        hx = lerp(2150, 1610, near) + storm * 500
        rect(p, hx - 26, 356, 60, 46, CREAM, 0, INK, 3); fill(p, poly([(hx - 34, 356), (hx + 4, 326), (hx + 42, 356)]), CLAY, INK, 3)
        rect(p, hx + 14, 318, 12, 24, CLAY)
        rect(p, hx - 8, 372, 16, 18, GOLD)
        for i in range(9):                                      # the smoke of his own chimney
            q = (t * .28 + i / 9) % 1
            dot(p, hx + 20 + 60 * q + 8 * math.sin(q * 9), 316 - 150 * q, 6 + 16 * q, col(CREAM, .5 * (1 - q) * near))
    sea(p, 630, t, mix("#7a3a3a", "#241a30", storm), mix("#2c1430", "#0d0a14", storm), 9 + 22 * storm, 5, 1 + storm)
    x = 780 - storm * 60
    bob = 6 * math.sin(t * 1.4)
    opened = c.since("friday") > 1.5

    def deck(q):
        bag(q, 20, -62, .56, t, 1 if opened else 0)
        if sleep:
            person(q, 190, -34, .42, "odysseus", ((20, 10), (10, 10), (4, 0), (-2, 0), 0, 0), -1, 0, t * .4, alpha=1, rot=86 * sleep)
    crew = [("crew1", -140, "steer" if not sleep else "point", c.talk("M1")), ("crew2", -58, "point" if sleep else "stand", c.talk("M2"))]
    if not sleep:
        crew.append(("odysseus", 150, "point", 0))
    ship(p, x, 770 + bob, 1.25, t, row=1 - storm, tilt=2 * math.sin(t * 1.2) - 9 * storm, crew=crew, draw_on_deck=deck, wind=1 - 2 * storm)
    if sleep and not storm:
        for i in range(3):
            q = (t * .5 + i / 3) % 1
            text(p, x + 250 + 60 * q, 640 - 130 * q, "z", 30 + 26 * q, CREAM, CAPS, italic=True, a=1 - q)
    if opened:
        s = c.since("friday") - 1.5
        for i in range(70):
            a, v = i * 2.4, 260 + (i * 67) % 520
            q = s * v
            text(p, x + 20 + math.cos(a) * q, 560 - bob + math.sin(a) * q * .62 - s * 60, "–20%" if i % 3 else "%", 26 + (i * 7) % 44,
                 (GOLD, CREAM, CLAY_L)[i % 3], CAPS, bold=True, a=1 - ease((s - 1.4) / 1.6))
        p.fillRect(QRectF(0, 0, W, STAGE), col(CREAM, .8 * max(0, 1 - s * 2.4)))
    k = c.k("nine", .5)
    if k and not storm:
        day = min(10, 1 + int(c.since("nine") * 2.6))
        text(p, 170, 120, f"DAY {day}", 60, CREAM, CAPS, bold=True, spacing=6, align="l", a=k * (1 - sleep), halo=INK)


def storm_sky(p, t, dense=1.0):
    sky(p, "#100c18", "#251a30", "#3a1f35")
    for i in range(8):
        swirl(p, (i * 290 + t * 60) % (W + 400) - 200, 110 + (i * 131) % 380, 130 + (i % 3) * 50, t * 2.2 + i, col("#8a86a8", .22 * dense), 9)
    for i in range(26):
        x = (i * 211 + t * (260 + i * 9)) % (W + 200) - 100
        y = (i * 137 + t * 30) % 860
        text(p, W - x, y, "%", 24 + i % 5 * 9, col(CREAM, .16 * dense), CAPS, bold=True)


def little_man(p, x, y, s, c):
    dot(p, x, y - 26 * s, 8 * s, c)
    fill(p, smooth([(x - 10 * s, y), (x - 8 * s, y - 16 * s), (x + 8 * s, y - 16 * s), (x + 10 * s, y)], True), c)


def winds_numbers(p, t, c):
    storm_sky(p, t)
    st = c.k("still", .6)
    if st < 1:
        with at(p, 0, 0, 1, alpha=1 - st):
            k = c.k("conv", .5)
            bignum(p, 500, 180, "+26%", k, 150)
            text(p, 500, 290, "more people bought", 40, CREAM, a=k)
            q = c.k("true", 1.6, 1.0)
            for i in range(200):
                x, y = 170 + (i % 25) * 27, 400 + (i // 25) * 52
                n = 32 + 8 * q
                if i < 40:
                    c_ = GOLD if i < 32 else mix("#4a4258", GOLD, clamp((n - i) * 1.5))
                else:
                    c_ = col("#6a6280", .55)
                little_man(p, x, y, .82, col(c_, 1 if q or i < 32 else .8))
            if q:
                text(p, 500, 850, "of 1,000 people:  32  →  40", 38, CREAM, a=q)
            l = c.k("less", .6)
            if l:
                text(p, 1420, 180, "average order", 40, CREAM, a=l)
                for j, (v, lab, cc) in enumerate(((63.07, "€63", CLAY_L), (54.19, "€54", RED))):
                    q2 = c.k("less", .9, .3 + j * .6)
                    hh = v * 7.6 * q2
                    rect(p, 1230 + j * 210, 800 - hh, 150, hh, cc, 4, INK, 3)
                    if q2 > .6:
                        text(p, 1305 + j * 210, 760 - hh, lab, 62, CREAM, CAPS, bold=True)
                line(p, 1190, 800, 1640, 800, CREAM, 4)
                text(p, 1305, 838, "usual email", 28, CREAM, a=l); text(p, 1515, 838, "discount email", 28, CREAM, a=l)
    if st:
        with at(p, 0, 0, 1, alpha=st):
            text(p, 960, 130, "a product with a 24% margin, sold at 20% off", 44, CREAM)
            for j, (lab, v, cue, d, cc) in enumerate((("sales before", 1, "still", .2, CLAY_L), ("sales needed to stand still", 6.09, "still", 2.6, GOLD),
                                                      ("sales they could hope for", 1.99, "double", .1, RED))):
                q = c.k(cue, 1.4, d)
                y = 270 + j * 180
                text(p, 210, y - 40, lab, 36, CREAM, align="l", a=min(1, q * 3))
                for b in range(int(math.ceil(v))):
                    f = clamp(min(1, v - b) * clamp(q * v - b + (q >= 1)))
                    if f > .02:
                        rect(p, 210 + b * 205, y, 196 * f, 74, cc, 4, INK, 3)
                if q > .8:
                    text(p, 210 + v * 205 + 26, y + 38, f"×{round(v)}", 72, cc, CAPS, bold=True, align="l")


def winds_wreck(p, t, c):
    s = c.since("blown")
    land = c.k("money", .8, -1)
    storm_sky(p, t, 1 - .7 * land)
    sea(p, 640, t, "#241a30", "#0d0a14", 30 - 18 * land, 5, 1.8 - land)
    x = lerp(1500, 520, ease(s / 6))
    ship(p, x, 780 + 18 * math.sin(t * 2), 1.2, t, sail=.8, wind=-1.4, tilt=-12 - 8 * math.sin(t * 2), broken=land > .5, flip=False,
         draw_on_deck=(lambda q: person(q, -60, -34, .5, "odysseus", "sad", 1, c.talk("O"), t)) if land > .5 else None)
    k = c.k("money", .6)
    if k:
        with at(p, 1300, 400, 1, alpha=k):                    # the empty purse
            fill(p, smooth([(-60, -70), (-120, 40), (-80, 110), (80, 110), (120, 40), (60, -70)], True), "#6b3f25", CREAM, 4)
            line(p, -60, -70, 60, -70, CREAM, 8)
            text(p, 0, 30, "€ ?", 80, GOLD, CAPS, bold=True)
    if s < 6.5:
        for i in range(30):
            y = (i * 71) % 840
            x2 = W - ((i * 193 + t * 1500) % (W + 500))
            line(p, x2, y, x2 + 150 + i % 4 * 50, y - 6, col(CREAM, .22), 3)


# ------------------------------------------------------------------------------------------------ Athena on the beach
def beach(p, t, day=0.0):
    sky(p, mix("#14283a", "#2f5a6a", day), mix("#5a4a5a", "#7fa39a", day), mix("#e0905a", "#f2c98a", day))
    glow(p, 1500, 560, 760, GOLD, .5)
    sea(p, 560, t, "#3a6a78", "#1d4250", 5, 4, .6, deco=False)
    path = smooth([(-60, 760), (300, 716), (820, 742), (1400, 700), (2000, 742)])
    path.lineTo(2000, 960); path.lineTo(-60, 960); path.closeSubpath()
    fill(p, path, "#d9a066", CREAM, 5)


def beach_talk(p, t, c):
    z = 1 + .22 * c.k("terrible", 1.2)
    with at(p, 960 * (1 - z), 800 * (1 - z), z):
        beach(p, t, .3)
        ship(p, 330, 760, .85, t, broken=True, tilt=-10)
        up = c.k("terrible", .9)
        if up < .5:
            person(p, 800, 850 - 26 * (1 - up), .95, "odysseus", ((40, 20), (150, 10), (10, 0), (-4, 0), 0, 0), 1, 0, t, rot=-86 * (1 - up * 2))
        else:
            ps = "talk" if c.talk("O") > .04 else "stand"
            person(p, 830, 852, .95, "odysseus", ps, 1, c.talk("O"), t)
        if up < .3:
            phone(p, 960, 850)
            text(p, 990, 800, "4%", 34, RED, SANS, a=clamp(c.since("beach") - 2))
        a = c.k("someone", 1.2)
        if a:
            glow(p, 1250, 640, 420, GOLD, .45 * a)
            ps = "point" if c.on("steer") else "talk" if c.talk("A") > .04 else "stand"
            hd = person(p, 1250, 852, 1.0, "athena", ps, -1, c.talk("A"), t, 1, alpha=a, hold=("back", spear))
            owl(p, 1420, 850, .95, t)


STEPS = (("p1", "GOAL"), ("p2", "DATA"), ("p3", "CHANGE"), ("p4", "CHECK"), ("p5", "REPEAT"))


def compass(p, x, y, r, t, lit, needle, labels=True):
    glow(p, x, y, r * 1.7, GOLD, .22)
    dot(p, x, y, r, "#1c1311", line_=GOLD, w=6)
    ring(p, x, y, r * .8, GOLD, 3)
    for i in range(40):
        with at(p, x, y, rot=i * 9 + t * 2):
            rect(p, -5, -r * .95, 10, r * .09, CLAY if i % 2 else GOLD)
    for i in range(5):
        a = math.radians(i * 72)
        k = lit[i]
        with at(p, x, y, rot=i * 72):
            fill(p, poly([(0, -r * .74), (r * .13, -r * .16), (0, 0), (-r * .13, -r * .16)]), mix("#4a3a2a", GOLD, k), INK, 3)
            fill(p, poly([(0, -r * .74), (r * .13, -r * .16), (0, 0)]), mix("#3a2c20", CLAY_L, k), INK, 2)
        if labels:
            lx, ly = x + math.sin(a) * r * 1.42, y - math.cos(a) * r * 1.17
            text(p, lx, ly, STEPS[i][1], 46, mix("#8a7a68", CREAM, k), CAPS, bold=True, spacing=4, halo=INK)
    with at(p, x, y, rot=needle):
        fill(p, poly([(0, -r * .6), (12, 0), (-12, 0)]), RED, INK, 2)
        fill(p, poly([(0, r * .34), (12, 0), (-12, 0)]), CREAM, INK, 2)
    dot(p, x, y, 15, CREAM, line_=INK, w=3)


def beach_compass(p, t, c):
    beach(p, t, .45)
    p.fillRect(QRectF(-10, -10, W + 20, STAGE + 20), col("#0f1a20", .62))
    lit = [c.k(cue, .5) for cue, _ in STEPS]
    needle = sum(72 * l for l in lit[1:]) + 72 * c.k("thatsall", 1.0) + 4 * math.sin(t * 3)
    if c.since("skip") > 0:
        lit = [l * (.35 if i != 3 else 1) for i, l in enumerate(lit)]
        needle = lerp(360, 576, c.k("skip", .9)) + 4 * math.sin(t * 3)
    k = pop(c.k("compass", .8))
    with at(p, 960, 470, max(.02, k)):
        compass(p, 0, 0, 300, t, lit, needle)
    person(p, 250, 905, 1.25, "odysseus", "talk" if c.talk("O") > .04 else "think", 1, c.talk("O"), t)
    person(p, 1670, 905, 1.25, "athena", "point" if c.talk("A") > .04 else "stand", -1, c.talk("A"), t, 1, hold=("back", spear))


def cafe_till(p, t, c):
    night = c.k("threeam", .8) * (1 - c.k("rest", .8))
    sky(p, mix("#5a2c1c", "#0b1020", night), mix("#8a4a2c", "#161a30", night))
    rect(p, 0, 800, W, 140, "#2a1712")
    rect(p, 0, 640, 760, 170, "#6b3f25", 4, INK, 4)
    rect(p, 90, 480, 230, 160, INK, 12, CLAY, 4); rect(p, 118, 506, 174, 52, "#9fe3cf", 4)
    text(p, 205, 532, "03:00" if night > .5 else "12:30", 38, INK, SANS)
    clockface(p, 420, 190, 86, 3 if night > .5 else 12, 0 if night > .5 else 30)
    q = clamp((t - .4) / 3)                                     # the long receipt
    n = 24
    rest = c.k("rest", 1.6)
    with at(p, 1330, 60):
        rect(p, -190, 0, 380, 60 + 760 * q, CREAM, 3, INK, 3)
        for i in range(n):
            if 60 + 760 * q < 70 + i * 31:
                break
            bad = i in (5, 6, 13, 20)
            a = 1 - rest if bad else 1
            y = 52 + i * 31
            dx = 260 * rest if bad else 0
            tm = "03:%02d" % (11 + i) if bad else "%02d:%02d" % (8 + i // 2, (i * 17) % 60)
            cc = RED if bad and c.since("threeam") > 0 else INK
            text(p, -160 + dx, y, tm, 24, cc, SANS, align="l", a=a)
            text(p, -40 + dx, y, ("coffee", "sandwich", "juice", "cake")[i % 4], 24, cc, align="l", a=a)
            text(p, 160 + dx, y, "€%.2f" % (2.4 + (i * 37) % 60 / 10), 24, cc, SANS, align="r", a=a)
    if night > .05:
        for i in range(3):
            person(p, 640 + i * 110 + 10 * math.sin(t + i), 800 - 14 * abs(math.sin(t * 1.3 + i)), .82, "blackf", "hold", -1, 0, t, i, alpha=.0)
            with at(p, 660 + i * 120, 770 + 10 * math.sin(t * 2 + i), 1, alpha=.7 * night):       # customers at 3 a.m.
                fill(p, smooth([(-40, 0), (-44, -120), (0, -178), (44, -120), (40, 0), (20, -16), (0, 0), (-20, -16)], True), "#c8d4e0", INK, 3)
                dot(p, -14, -118, 7, INK); dot(p, 14, -118, 7, INK)
    m = c.talk("O")
    person(p, 900, 908, 1.2, "odysseus", "talk" if m > .04 else "think", 1, m, t)
    person(p, 1700, 908, 1.2, "athena", "talk" if c.talk("A") > .04 else "stand", -1, c.talk("A"), t, 1)


NEED = [2, 2, 3, 4, 4, 4, 4, 3, 3, 3, 2, 2]              # Saturday, 8:00 to 20:00: 36 hours before and after


def cafe_grid(p, t, c):
    sky(p, "#2a1712", "#4a281c", "#6b3a22")
    meander(p, 0, 20, W, 4, col(CLAY, .7).name(QColor.HexArgb))
    x0, y0, bw, bh = 330, 780, 104, 118
    text(p, 330, 100, "SATURDAY AT THE CAFÉ", 44, CREAM, CAPS, bold=True, spacing=4, align="l")
    mv = c.k("move", 2.2, .5)
    src = [0, 1, 10, 11]
    for i in range(12):
        x = x0 + i * bw
        base = 3
        for j in range(3):
            if i in src and j == 2:
                k = src.index(i)
                tx = x0 + (3 + k) * bw
                xx, yy = lerp(x, tx, mv), y0 - 3 * bh + (-1 * bh) * mv - 90 * math.sin(math.pi * mv)
                cc = mix(CLAY, GOLD, mv)
                extra = c.k("grid", .5, 1.6)
                rect(p, xx + 5, yy + 5, bw - 10, bh - 10, cc, 8, mix(INK, GOLD, extra), 3)
                little_man(p, xx + bw / 2, yy + bh - 24, 1.7, INK)
            else:
                rect(p, x + 5, y0 - (j + 1) * bh + 5, bw - 10, bh - 10, CLAY, 8, INK, 3)
                little_man(p, x + bw / 2, y0 - j * bh - 24, 1.7, INK)
        text(p, x + bw / 2, y0 + 30, f"{8 + i}:00", 26, CREAM)
        d = c.k("grid", .5, .3 + i * .09)
        if d:
            line(p, x + 2, y0 - NEED[i] * bh, x + 2 + (bw - 4) * d, y0 - NEED[i] * bh, GREEN_L if NEED[i] != 4 or mv > .9 else RED, 11)
    text(p, 1640, 210, "people needed", 34, GREEN_L, align="l", a=c.k("grid", .6, 1), italic=True)
    line(p, 1590, 212, 1626, 212, col(GREEN_L, c.k("grid", .6, 1)), 11)
    w = c.k("grid", .6, 5.0) * (1 - c.k("check", .6))
    if w:
        wait = lerp(13, 1, mv)
        text(p, 1750, 420, "wait at noon", 34, CREAM, a=w)
        text(p, 1750, 500, f"{wait:.0f} min" if wait > 1.4 else "almost none", 74 if wait > 1.4 else 44, mix(GREEN_L, RED, 1 - mv), CAPS, bold=True, a=w)
    ch = c.k("check", .7, .9)
    if ch:
        with at(p, 1740, 470, pop(ch)):
            ring(p, 0, 0, 100, GREEN_L, 12)
            stroke(p, poly([(-46, 4), (-12, 40), (52, -38)], False), GREEN_L, 18)


def cafe_cost(p, t, c):
    beach(p, t, .9)
    k = c.k("ninety", .8, 1.8)
    bignum(p, 960, 230, "€95,000", k, 210, GOLD)
    text(p, 890, 380, "a year, for a sentence nobody questioned", 54, INK, bold=True, italic=True, a=c.k("ninety", .8, 2.6))
    ship(p, 330, 770, .8, t, sail=.7)
    person(p, 1010, 880, 1.15, "odysseus", "talk" if c.talk("O") > .04 else "sad", 1, c.talk("O"), t)
    person(p, 1450, 880, 1.15, "athena", "talk" if c.talk("A") > .04 else "stand", -1, c.talk("A"), t, 1, hold=("back", spear))
    owl(p, 1630, 880, 1, t)


SHOTS = {
    "prologue": [("greek", pro_vase), ("notking", pro_firm), ("home", pro_bay), ("title", pro_title)],
    "lotus": [("island", lotus_wide), ("howmany", lotus_talk), ("queue", lotus_queue), ("took", lotus_leave)],
    "winds": [("slow", winds_aeolus), ("nine", winds_sail), ("conv", winds_numbers), ("blown", winds_wreck)],
    "athena": [("beach", beach_talk), ("compass", beach_compass), ("receipts", cafe_till), ("grid", cafe_grid), ("ninety", cafe_cost)],
}
