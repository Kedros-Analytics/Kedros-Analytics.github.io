"""Drawing kit in the manner of Greek red-figure pottery: colors, borders, sea, ships, people, animals, charts."""
import math, random
from contextlib import contextmanager
from functools import lru_cache

from PyQt5.QtCore import QPointF, QRectF, Qt
from PyQt5.QtGui import (QBrush, QColor, QFont, QFontMetricsF, QImage, QLinearGradient, QPainter, QPainterPath, QPen,
                         QPixmap, QPolygonF, QRadialGradient, QTransform)

W, H, STAGE = 1920, 1080, 926            # the picture ends at STAGE; the caption band is below

INK, CLAY, CLAY_L, CREAM, WINE = "#17100f", "#cf7440", "#e59a62", "#f4e4c6", "#7d2536"
GOLD, GREEN, GREEN_L, RED, NIGHT = "#f2b838", "#003b2b", "#2f9e74", "#cf4436", "#0b1524"
SERIF, CAPS, SANS = "Palatino Linotype", "Palatino Linotype", "Segoe UI Semibold"


# ------------------------------------------------------------------------------------------------ small tools
@lru_cache(None)
def _hex(h):
    return QColor(h)


def col(c, a=1.0):
    q = QColor(_hex(c)) if isinstance(c, str) else QColor(c)
    q.setAlphaF(max(0.0, min(1.0, a * q.alphaF())))
    return q


def mix(a, b, k):
    a, b, k = col(a), col(b), max(0, min(1, k))
    return QColor(*[int(x + (y - x) * k) for x, y in zip(a.getRgb(), b.getRgb())])


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def pop(x):
    x = clamp(x)
    return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2


def lerp(a, b, k):
    return a + (b - a) * k


def P(x, y):
    return QPointF(x, y)


@contextmanager
def at(p, x=0, y=0, s=1.0, rot=0.0, flip=False, alpha=None):
    p.save()
    p.translate(x, y)
    if rot:
        p.rotate(rot)
    p.scale(-s if flip else s, s)
    if alpha is not None:
        p.setOpacity(p.opacity() * clamp(alpha))
    yield p
    p.restore()


def smooth(pts, closed=False):
    """Catmull-Rom curve through the points."""
    path = QPainterPath(P(*pts[0]))
    n = len(pts)
    for i in range(n if closed else n - 1):
        g = (lambda j: pts[j % n]) if closed else (lambda j: pts[max(0, min(n - 1, j))])
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        path.cubicTo(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, c[0], c[1])
    if closed:
        path.closeSubpath()
    return path


def poly(pts, closed=True):
    path = QPainterPath(P(*pts[0]))
    for q in pts[1:]:
        path.lineTo(*q)
    if closed:
        path.closeSubpath()
    return path


def fill(p, path, c, line=None, w=2.0):
    p.setBrush(c if isinstance(c, (QBrush, QLinearGradient, QRadialGradient)) and not isinstance(c, QColor) else QBrush(col(c)))
    p.setPen(QPen(col(line), w, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin) if line else Qt.NoPen)
    p.drawPath(path)


def stroke(p, path, c, w=2.0, dash=None):
    pen = QPen(col(c), w, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
    if dash:
        pen.setDashPattern(dash)
    p.setPen(pen)
    p.setBrush(Qt.NoBrush)
    p.drawPath(path)


def line(p, x0, y0, x1, y1, c, w=2.0):
    p.setPen(QPen(col(c), w, Qt.SolidLine, Qt.RoundCap))
    p.drawLine(P(x0, y0), P(x1, y1))


def dot(p, x, y, r, c, ry=None, line_=None, w=2.0):
    p.setBrush(QBrush(col(c)))
    p.setPen(QPen(col(line_), w) if line_ else Qt.NoPen)
    p.drawEllipse(P(x, y), r, ry if ry is not None else r)


def ring(p, x, y, r, c, w=2.0, ry=None):
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(col(c), w))
    p.drawEllipse(P(x, y), r, ry if ry is not None else r)


def rect(p, x, y, w, h, c, r=0, line_=None, lw=2.0):
    p.setBrush(QBrush(col(c)) if not isinstance(c, (QLinearGradient, QRadialGradient)) else QBrush(c))
    p.setPen(QPen(col(line_), lw) if line_ else Qt.NoPen)
    p.drawRoundedRect(QRectF(x, y, w, h), r, r)


def glow(p, x, y, r, c, a=.6):
    g = QRadialGradient(x, y, r)
    g.setColorAt(0, col(c, a))
    g.setColorAt(.4, col(c, a * .38))
    g.setColorAt(1, col(c, 0))
    p.setPen(Qt.NoPen)
    p.setBrush(QBrush(g))
    p.drawEllipse(P(x, y), r, r)


def sky(p, *stops, h=STAGE):
    g = QLinearGradient(0, 0, 0, h)
    for i, c in enumerate(stops):
        g.setColorAt(i / max(1, len(stops) - 1), col(c))
    p.fillRect(QRectF(-400, -400, W + 800, H + 800), col(stops[0]))
    p.fillRect(QRectF(-400, 0, W + 800, H + 400), QBrush(g))


# ------------------------------------------------------------------------------------------------ type
@lru_cache(None)
def font(size, family=SERIF, bold=False, italic=False, spacing=0.0):
    f = QFont(family)
    f.setPixelSize(int(size))
    f.setBold(bold)
    f.setItalic(italic)
    if spacing:
        f.setLetterSpacing(QFont.AbsoluteSpacing, spacing)
    return f


def text(p, x, y, s, size, c=CREAM, family=SERIF, align="c", bold=False, italic=False, spacing=0.0, a=1.0, halo=None):
    """y is the middle of the line."""
    if a <= 0:
        return 0
    f = font(size, family, bold, italic, spacing)
    m = QFontMetricsF(f)
    w = m.horizontalAdvance(s)
    x0 = x - w / 2 if align == "c" else x - w if align == "r" else x
    y0 = y + (m.ascent() - m.descent()) / 2
    p.setFont(f)
    if halo:
        path = QPainterPath()
        path.addText(P(x0, y0), f, s)
        stroke(p, path, col(halo, a * .8), size * .16)
    p.setPen(col(c, a))
    p.drawText(P(x0, y0), s)
    return w


def wrap(s, size, width, family=SERIF, bold=False, italic=False):
    m = QFontMetricsF(font(size, family, bold, italic))
    out = [""]
    for word in s.split():
        trial = (out[-1] + " " + word).strip()
        if m.horizontalAdvance(trial) > width and out[-1]:
            out.append(word)
        else:
            out[-1] = trial
    return out


def block(p, x, y, s, size, width, c=CREAM, gap=1.35, **kw):
    """Wrapped text, vertically centered on y."""
    lines = wrap(s, size, width, kw.get("family", SERIF), kw.get("bold", False), kw.get("italic", False))
    for i, l in enumerate(lines):
        text(p, x, y + (i - (len(lines) - 1) / 2) * size * gap, l, size, c, **kw)


# ------------------------------------------------------------------------------------------------ pottery patterns
@lru_cache(None)
def _meander(u, c):
    pm = QPixmap(int(u * 8), int(u * 7))
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    pen = QPen(col(c), u * .95, Qt.SolidLine, Qt.SquareCap, Qt.MiterJoin)
    p.setPen(pen)
    pts = [(0, 6), (0, 0), (6, 0), (6, 4), (4, 4), (4, 2), (2, 2), (2, 6), (8, 6), (8, 0)]
    p.drawPolyline(QPolygonF([P(x * u, y * u + u * .5) for x, y in pts]))
    p.end()
    return pm


def meander(p, x, y, w, u=4, c=CLAY, shift=0.0):
    pm = _meander(u, c)
    p.drawTiledPixmap(QRectF(x, y, w, u * 7), pm, P(shift % pm.width(), 0))


@lru_cache(None)
def _scroll(u, c):
    """The running-dog wave."""
    pm = QPixmap(int(u * 2.4), int(u * 1.7))
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    for off in (-u * 2.4, 0, u * 2.4):
        cx, cy, r = off + u * 1.25, u * .85, u * .62
        path = QPainterPath(P(off - u * .2, u * 1.6))
        path.cubicTo(off + u * .35, u * 1.55, off + u * .3, cy - r, cx, cy - r)
        for i in range(1, 46):
            a = -math.pi / 2 + i / 45 * math.pi * 2.9
            q = r * (1 - i / 45 * .8)
            path.lineTo(cx + q * math.cos(a), cy + q * math.sin(a))
        stroke(p, path, c, u * .15)
    line(p, 0, u * 1.6, u * 2.4, u * 1.6, c, u * .13)
    p.end()
    return pm


def scroll(p, x, y, w, u=26, c=CREAM, shift=0.0):
    pm = _scroll(u, c)
    p.drawTiledPixmap(QRectF(x, y, w, pm.height()), pm, P(shift % pm.width(), 0))


def rays(p, x, y, w, n, h, c):
    for i in range(n):
        a = x + w * i / n
        fill(p, poly([(a, y), (a + w / n / 2, y - h), (a + w / n, y)]), c)


@lru_cache(None)
def grain():
    """Clay speckle and a soft dark edge, laid over every frame."""
    im = QImage(W, H, QImage.Format_ARGB32_Premultiplied)
    im.fill(Qt.transparent)
    p = QPainter(im)
    p.setRenderHint(QPainter.Antialiasing)
    rnd = random.Random(4)
    p.setPen(Qt.NoPen)
    for _ in range(5200):
        p.setBrush(QColor(255, 235, 200, rnd.randint(5, 15)) if rnd.random() < .5 else QColor(0, 0, 0, rnd.randint(8, 26)))
        r = rnd.uniform(.6, 2.6)
        p.drawEllipse(P(rnd.uniform(0, W), rnd.uniform(0, STAGE)), r, r * rnd.uniform(.5, 1))
    g = QRadialGradient(W / 2, STAGE / 2, W * .64)
    g.setColorAt(.55, QColor(0, 0, 0, 0))
    g.setColorAt(1, QColor(0, 0, 0, 120))
    p.fillRect(0, 0, W, STAGE, QBrush(g))
    p.end()
    return im


# ------------------------------------------------------------------------------------------------ sky, sea, land
@lru_cache(None)
def _stars(seed, n, h):
    r = random.Random(seed)
    return [(r.uniform(-60, W + 60), r.uniform(0, h), r.uniform(.8, 2.6), r.uniform(0, 6.3)) for _ in range(n)]


def stars(p, t, seed=1, n=130, h=560, a=1.0, c=CREAM):
    for x, y, r, f in _stars(seed, n, h):
        dot(p, x, y, r, col(c, a * (.55 + .4 * math.sin(t * 1.4 + f))))


def moon(p, x, y, r, c=CREAM, a=1.0):
    glow(p, x, y, r * 4, c, .28 * a)
    dot(p, x, y, r, col(c, a))
    for dx, dy, q in ((-.3, -.2, .2), (.25, .1, .28), (-.1, .42, .14)):
        dot(p, x + dx * r, y + dy * r, q * r, col(CLAY, .16 * a))


def sun(p, x, y, r, t, c=GOLD, n=24):
    glow(p, x, y, r * 4, c, .5)
    with at(p, x, y, rot=t * 3):
        for i in range(n):
            with at(p, 0, 0, rot=360 / n * i):
                fill(p, poly([(-r * .1, -r * 1.12), (r * .1, -r * 1.12), (0, -r * (1.42 if i % 2 else 1.3))]), c)
    dot(p, x, y, r, c)
    ring(p, x, y, r * .86, col(CLAY, .8), r * .03)


def sea(p, y, t, c0, c1, amp=10, n=5, speed=1.0, foam=.3, deco=True, start=0):
    """Layers of waves from the horizon y down to the caption band. start skips layers so things can float between them."""
    depth = STAGE - y
    for i in range(start, n):
        k = i / max(1, n - 1)
        y0 = y + depth * (k ** 1.35) * .82
        a = amp * (.35 + k)
        L = 210 + 260 * k
        pts = []
        for j in range(-1, 42):
            x = j * 48
            pts.append((x, y0 + a * math.sin(x / L * 2.1 + t * speed * (1.1 + .5 * k) + i * 2) + a * .45 * math.sin(x / L * 5.2 - t * speed * 1.6 + i)))
        path = smooth(pts)
        crest = QPainterPath(path)
        path.lineTo(W + 80, STAGE + 20)
        path.lineTo(-80, STAGE + 20)
        path.closeSubpath()
        fill(p, path, mix(c0, c1, k))
        stroke(p, crest, col(CREAM, foam * (.4 + .6 * k)), 1.5 + 2 * k)
    if deco:
        yy = STAGE - 62 + 5 * math.sin(t * speed)
        scroll(p, -80, yy, W + 160, 30, col(CREAM, .5).name(QColor.HexArgb), t * 46 * speed)


def island(p, x, y, w, h, c, seed=1, snow=None):
    r = random.Random(seed)
    n = 9
    pts = [(x - w / 2, y)]
    for i in range(1, n):
        k = i / n
        pts.append((x - w / 2 + w * k, y - h * (math.sin(math.pi * k) ** .8) * r.uniform(.62, 1.0)))
    pts.append((x + w / 2, y))
    path = smooth(pts)
    path.closeSubpath()
    fill(p, path, c)
    if snow:
        stroke(p, smooth(pts), snow, 3)


def cedar(p, x, y, s, c=GREEN_L, trunk="#6b3f25", sway=0.0):
    """The Kedros tree. y is the foot."""
    with at(p, x, y, s, rot=sway):
        rect(p, -7, -34, 14, 36, trunk)
        for i in range(4):
            top, hw = -172 + i * 34, 30 + i * 15
            pts = [(0, top)] + [(hw * k / 4, top + 58 * k / 4 + (4 if k % 2 else -4)) for k in range(1, 5)]
            pts += [(0, top + 48)] + [(-hw * k / 4, top + 58 * k / 4 + (4 if k % 2 else -4)) for k in range(4, 0, -1)]
            fill(p, poly(pts), c if i % 2 == 0 else mix(c, INK, .16))


def cloud(p, x, y, s, c, a=1.0):
    path = QPainterPath()
    path.setFillRule(Qt.WindingFill)
    for dx, dy, r in ((-90, 6, 42), (-40, -22, 56), (28, -30, 62), (88, -4, 46), (0, 14, 50)):
        path.addEllipse(P(dx, dy), r, r * .78)
    with at(p, x, y, s, alpha=a):
        fill(p, path, c)
        for dx, r in ((-40, 26), (34, 30)):          # curls
            sp = QPainterPath(P(dx + r, 0))
            for i in range(1, 30):
                q = r * (1 - i / 34)
                sp.lineTo(dx + q * math.cos(i * .28), -8 - q * math.sin(i * .28))
            stroke(p, sp, col(INK, .3), 4)


def temple(p, x, y, w, h, wall=CLAY, dark=INK, sign=None, door=0.0, cols=6, size=26):
    """Warehouse with the front of a temple. y is the ground, door 0..1 is how far the shutter is open."""
    with at(p, x, y):
        rect(p, -w / 2 - 18, -14, w + 36, 14, wall)
        rect(p, -w / 2, -h * .72, w, h * .72 - 14, mix(wall, dark, .55))
        dw = w * .3
        rect(p, -dw / 2, -h * .52, dw, h * .52 - 14, dark)
        if door:
            glow(p, 0, -h * .26, dw * .9, GOLD, .5 * door)
        for i in range(int(8 * (1 - door))):
            line(p, -dw / 2 + 4, -h * .52 + 8 + i * h * .06, dw / 2 - 4, -h * .52 + 8 + i * h * .06, col(wall, .5), 3)
        for i in range(cols):
            cx = -w / 2 + 16 + (w - 32) * i / (cols - 1)
            if abs(cx) < dw * .55:
                continue
            rect(p, cx - 11, -h * .72, 22, h * .72 - 14, wall)
            for d in (-5, 0, 5):
                line(p, cx + d, -h * .69, cx + d, -20, col(dark, .45), 1.6)
            rect(p, cx - 16, -h * .74, 32, 8, wall)
        rect(p, -w / 2 - 14, -h * .84, w + 28, h * .11, wall)
        fill(p, poly([(-w / 2 - 24, -h * .84), (0, -h * 1.16), (w / 2 + 24, -h * .84)]), wall, dark, 3)
        fill(p, poly([(-w / 2 + 34, -h * .87), (0, -h * 1.09), (w / 2 - 34, -h * .87)]), mix(wall, dark, .5))
        cedar(p, 0, -h * .87, h / 1100, GREEN_L)
        if sign:
            text(p, 0, -h * .785, sign, size, dark, CAPS, bold=True, spacing=3)


def van(p, x, y, s=1.0, body=CLAY, flip=False, t=0.0):
    with at(p, x, y, s, flip=flip):
        fill(p, poly([(-110, -18), (-110, -104), (38, -104), (76, -62), (112, -52), (112, -18)]), body, INK, 4)
        fill(p, poly([(44, -96), (70, -64), (44, -64)]), CREAM, INK, 3)
        meander(p, -104, -52, 140, 3, INK)
        eye(p, 92, -38, 11, .1)
        for wx in (-66, 66):
            dot(p, wx, -16, 20, INK)
            dot(p, wx, -16, 9, CREAM)
            with at(p, wx, -16, rot=t * 200):
                line(p, -8, 0, 8, 0, INK, 3)


def crate(p, x, y, s=40, c=CLAY_L, mark=None):
    rect(p, x - s / 2, y - s, s, s, c, 2, INK, 3)
    line(p, x - s / 2, y - s, x + s / 2, y, col(INK, .55), 2)
    line(p, x + s / 2, y - s, x - s / 2, y, col(INK, .55), 2)
    if mark:
        text(p, x, y - s / 2, mark, s * .5, INK, bold=True)


def column(p, x, y, h, w=54, c=CLAY, dark=INK):
    rect(p, x - w / 2, y - h, w, h, c)
    for i in range(1, 5):
        line(p, x - w / 2 + w * i / 5, y - h + 16, x - w / 2 + w * i / 5, y - 12, col(dark, .35), 3)
    rect(p, x - w * .72, y - h - 12, w * 1.44, 20, c, 4, dark, 2)
    rect(p, x - w * .72, y - 14, w * 1.44, 16, c, 3, dark, 2)


def coin(p, x, y, r=15, a=1.0):
    dot(p, x, y, r, col(GOLD, a), line_=col("#8a5a12", a), w=2.5)
    text(p, x, y, "€", r * 1.25, "#6d450c", SANS, a=a)


# ------------------------------------------------------------------------------------------------ people
def eye(p, x, y, s, look=0.0, blink=False, white=CREAM):
    """The almond eye that Greek painters gave to men and to ships."""
    if blink:
        line(p, x - s, y, x + s, y, INK, s * .25)
        return
    path = QPainterPath(P(x - s, y + s * .1))
    path.quadTo(x - s * .1, y - s * .95, x + s, y)
    path.quadTo(x, y + s * .8, x - s, y + s * .1)
    fill(p, path, white, INK, s * .18)
    dot(p, x + look * s * .5, y - s * .04, s * .36, INK)


def limb(p, joints, c, out=None, lw=2.4):
    """Tapered limb through (x, y, radius) joints: outline first, then the fill, so no joint lines show."""
    parts = []
    for a, b in zip(joints, joints[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
        parts.append(QPolygonF([P(a[0] + nx * a[2], a[1] + ny * a[2]), P(b[0] + nx * b[2], b[1] + ny * b[2]),
                                P(b[0] - nx * b[2], b[1] - ny * b[2]), P(a[0] - nx * a[2], a[1] - ny * a[2])]))
    p.setBrush(QBrush(col(c)))
    for pen in ([QPen(col(out), lw * 2)] if out else []) + [Qt.NoPen]:
        p.setPen(pen)
        for q in parts:
            p.drawPolygon(q)
        for x, y, r in joints:
            p.drawEllipse(P(x, y), r, r)


def reach(o, ang, d):
    a = math.radians(ang)
    return o[0] + math.sin(a) * d, o[1] + math.cos(a) * d


LOOKS = {
    #            skin      hair     dress    trim    cloak   hat        beard  long   size
    "odysseus": (CLAY_L, INK, CREAM, INK, "#a8322c", "pilos", True, False, 1.0),
    "athena": ("#f1d3a4", INK, "#e9dcc0", GOLD, "#1c6b50", "helmet", False, True, 1.12),
    "penelope": ("#f1cda0", "#3a1d16", "#8c2f46", GOLD, None, "veil", False, True, .97),
    "telemachus": (CLAY_L, "#3a1d16", "#2f7d8c", CREAM, None, "phones", False, False, .93),
    "aeolus": ("#e8b98c", "#dfe6ea", "#6f8fa6", CREAM, "#46617a", "band", True, True, 1.2),
    "circe": ("#f1cda0", "#5a1c3a", "#6b2a6e", GOLD, None, "crown", False, True, 1.05),
    "tiresias": ("#b9b09c", "#e7e2d4", "#4b5560", "#8d97a0", "#2c343d", "blind", True, True, 1.05),
    "crew1": (CLAY_L, INK, "#8a5a2c", CREAM, None, "band", True, False, .95),
    "crew2": (CLAY, "#3a1d16", "#3f6b57", CREAM, None, None, False, False, .95),
    "crew3": (CLAY_L, "#5a2c18", "#9a3d32", CREAM, None, "band", False, False, .95),
    "lotus1": (INK, "#6d2130", "#6d2130", CLAY_L, None, "wreath", True, True, 1.0),
    "lotus2": (INK, "#3b1016", "#8a5a2c", CLAY_L, None, "wreath", False, True, 1.0),
    "lotus3": (INK, "#6d2130", "#40302a", CLAY_L, None, "wreath", True, True, 1.0),
    "suitor1": (CLAY_L, INK, "#8a6a1e", INK, "#5a1c3a", "wreath", True, True, 1.05),
    "suitor2": (CLAY, "#5a2c18", "#46617a", CREAM, None, "wreath", True, True, 1.0),
    "suitor3": (CLAY_L, "#3a1d16", "#7d2536", GOLD, None, "wreath", False, True, 1.02),
    "poseidon": ("#5f9a94", "#cfe0dc", "#1f4a55", "#cfe0dc", "#16343d", "crown", True, True, 1.0),
    "black": (INK, INK, INK, CLAY, None, None, False, False, 1.0),
    "blackf": (INK, INK, INK, CLAY, None, None, False, True, .97),
}

POSES = {   # shoulder, elbow of front and back arm; hip, knee of front and back leg; lean; head tilt
    "stand": ((12, 14), (-10, 12), (5, 0), (-7, 0), 0, 0),
    "talk": ((42, 62), (-8, 16), (8, 0), (-8, 0), 1, 0),
    "point": ((86, 4), (-14, 20), (12, 0), (-10, 0), 3, 0),
    "hail": ((150, 12), (-12, 14), (8, 0), (-8, 0), 0, -6),
    "sad": ((18, 10), (8, 10), (4, 0), (-4, 0), 7, 16),
    "think": ((38, 118), (24, 66), (6, 0), (-6, 0), 3, 6),
    "sit": ((44, 52), (30, 62), (88, -84), (82, -84), 2, 0),
    "type": ((52, 38), (44, 46), (88, -84), (82, -84), 8, 5),
    "hold": ((58, 48), (40, 62), (6, 0), (-7, 0), 0, 0),
    "bow": ((90, 0), (82, -168), (24, -6), (-26, 4), -3, 0),
    "recline": ((64, 66), (52, 80), (78, -14), (70, -20), -22, 6),
    "steer": ((64, 24), (50, 30), (14, 0), (-14, 0), 5, 0),
    "arms": ((128, 24), (-128, -24), (8, 0), (-8, 0), 0, -8),
}


def walk(t, speed=5.0, arms=24):
    s, c = math.sin(t * speed), math.cos(t * speed)
    return ((-arms * s + 4, 18), (arms * s + 4, 18), (26 * s, -18 * max(0, -c)), (-26 * s, -18 * max(0, c)), 3, 0)


def blend(a, b, k):
    A, B = POSES.get(a, a), POSES.get(b, b)
    f = lambda x, y: tuple(lerp(i, j, k) for i, j in zip(x, y)) if isinstance(x, tuple) else lerp(x, y, k)
    return tuple(f(x, y) for x, y in zip(A, B))


def person(p, x, y, s, who, pose="stand", face=1, mouth=0.0, t=0.0, seed=0, ink=None, alpha=None, rot=0.0, pig=0.0, hold=None,
           mood=0.0):
    """A figure in profile, about 300 units tall. y is the ground. Returns the front and back hand in scene coordinates."""
    skin, hair, dress, trim, cloak, hat, beard, long_, size = LOOKS[who]
    out = INK
    if ink:                                            # black-figure version for scenes on clay
        skin, hair, out = (INK, "#6d2130", CLAY_L) if who not in ("athena", "penelope") else (CREAM, INK, INK)
    elif skin == INK:
        out = CLAY_L
    if who.startswith("black"):
        out = None
    lw = 2.4
    s *= size
    (sa, ea), (sb, eb), (ha, ka), (hb, kb), lean, tilt = POSES.get(pose, pose)
    breathe = 1.2 * math.sin(t * 1.9 + seed * 1.7)
    blink = (t * .8 + seed * 1.37) % 3.7 < .1
    sitting = ha > 60
    drop = 72 if sitting else 75 + 75 - max(reach((0, 0), h, 75)[1] + reach((0, 0), h + k, 75)[1] for h, k in ((ha, ka), (hb, kb)))
    hip = (0, -150 + drop)
    lx, ly = math.sin(math.radians(lean)), math.cos(math.radians(lean))
    sh = (hip[0] + 92 * lx, hip[1] - 92 * ly - breathe)
    nk = (hip[0] + 108 * lx, hip[1] - 108 * ly - breathe)
    hands = {}

    def leg(h, k):
        kn = reach(hip, h, 75)
        an = reach(kn, h + k, 72)
        fill(p, smooth([(an[0] - 8, an[1] - 5), (an[0] + 6, an[1] - 6), (an[0] + 27, an[1] + 4), (an[0] + 25, an[1] + 8), (an[0] - 9, an[1] + 8)], True), skin, out, lw)
        limb(p, [(*hip, 17), (*kn, 11), (*an, 6.5)], skin, out, lw / 2)

    def arm(a, e, name):
        el = reach(sh, a, 50)
        ha_ = reach(el, a + e, 46)
        limb(p, [(*sh, 11), (*el, 8.5), (*ha_, 6.5), (ha_[0] + .1, ha_[1] + .1, 8)], skin, out, lw / 2)
        limb(p, [(*sh, 13), (*reach(sh, a, 24), 12.5)], cloak if cloak and name == "a" else dress, out, lw / 2)
        hands[name] = ha_
        return ha_

    with at(p, x, y, s, rot=rot * face, flip=face < 0, alpha=alpha):
        if cloak and not sitting:
            sway = 5 * math.sin(t * 1.6 + seed)
            fill(p, smooth([(sh[0] - 2, sh[1] - 8), (sh[0] - 22, sh[1] + 6), (sh[0] - 34 + sway, -70), (sh[0] - 40 + sway * 1.6, -26),
                            (sh[0] - 6 + sway, -36), (sh[0] + 10, sh[1] + 40)], True), cloak, out, lw)
        if pose in ("sit", "type"):                        # a stool
            for lx_ in (-20, 16):
                line(p, hip[0] + lx_ * .8, hip[1] + 18, hip[0] + lx_ * 1.5, 0, INK, 9)
                line(p, hip[0] + lx_ * .8, hip[1] + 18, hip[0] + lx_ * 1.5, 0, "#8a5a2c", 5)
            rect(p, hip[0] - 30, hip[1] + 12, 58, 10, "#8a5a2c", 3, INK, 2)
        back = arm(sb, eb, "b")
        if hold and hold[0] == "back":
            hold[1](p, *back)
        leg(hb, kb)
        leg(ha, ka)
        # dress
        if sitting:
            knee = reach(hip, ha, 75)
            hem = (knee[0] + 8, -12 if long_ else knee[1] + 26)
            pts = [(sh[0] - 17, sh[1] - 4), (sh[0] + 16, sh[1] - 4), (sh[0] + 17, hip[1] - 14), (knee[0] + 12, knee[1] - 16), (hem[0] + 8, hem[1]),
                   (hem[0] - 24, hem[1]), (knee[0] - 16, knee[1] + 16), (hip[0] - 16, hip[1] + 18), (hip[0] - 20, hip[1] - 6)]
        else:
            low = -12 if long_ else -88
            f = reach(hip, ha, 60 if not long_ else 120)[0]
            b = reach(hip, hb, 60 if not long_ else 120)[0]
            f, b = max(f, b), min(f, b)
            sw = 2.5 * math.sin(t * 1.8 + seed)
            pts = [(sh[0] - 17, sh[1] - 4), (sh[0] + 16, sh[1] - 4), (hip[0] + 15 + lx * 30, hip[1] - 34), (hip[0] + 19, hip[1] - 4), (f + 23 + sw, low),
                   (b - 23 + sw, low), (hip[0] - 19, hip[1] - 4), (hip[0] - 15 + lx * 30, hip[1] - 34)]
        body = smooth(pts, True)
        fill(p, body, dress, out, lw)
        p.save()
        p.setClipPath(body, Qt.IntersectClip)
        if not sitting:
            low = -12 if long_ else -88
            for i in range(-3, 4):
                line(p, hip[0] + i * 5, hip[1] - 24, hip[0] + i * 12 + (f + b) / 2, low, col(out or trim, .35), 1.8)
            rect(p, b - 60, low - 13, f - b + 120, 6, trim)
        line(p, hip[0] - 40 + lx * 20, hip[1] - 27, hip[0] + 40 + lx * 20, hip[1] - 27, trim, 6)
        line(p, sh[0] - 12, sh[1], sh[0] + 14, hip[1] - 30, col(out or trim, .35), 1.8)
        p.restore()
        if cloak:
            fill(p, smooth([(sh[0] - 20, sh[1] + 2), (sh[0] - 4, sh[1] - 13), (sh[0] + 16, sh[1] - 4), (sh[0] + 4, sh[1] + 20), (sh[0] - 14, sh[1] + 40)], True), cloak, out, lw)
            dot(p, sh[0] + 10, sh[1] + 2, 4.5, GOLD, line_=INK, w=1.5)
        # head
        with at(p, nk[0], nk[1], rot=tilt + 1.5 * math.sin(t * 1.3 + seed) + mouth * 2.5 * math.sin(t * 9)):
            head(p, skin, hair, hat, beard, out, lw, mouth, blink, pig, trim, dress, t, mood)
        front = arm(sa, ea, "a")
        if hold and hold[0] == "front":
            hold[1](p, *front)
    r = math.radians(rot * face)
    pts = {}
    for k, (hx, hy) in hands.items():
        hx *= face
        pts[k] = (x + s * (hx * math.cos(r) - hy * math.sin(r)), y + s * (hx * math.sin(r) + hy * math.cos(r)))
    return pts


def head(p, skin, hair, hat, beard, out, lw, mouth, blink, pig, trim, dress, t, mood=0.0):
    j = mouth * 7
    if hat == "veil":
        fill(p, smooth([(-6, -60), (-32, -40), (-34, 4), (-44, 70), (-14, 76), (-10, 10), (0, -20)], True), mix(dress, CREAM, .55), out, lw)
    if hat == "crown" or (hat in ("wreath", None, "phones") and not beard and hat != "phones"):
        fill(p, smooth([(-8, -54), (-31, -34), (-34, 0), (-30, 30), (-12, 26), (-8, -4)], True), hair, out, lw)
    rect(p, -11, -14, 22, 26, skin)
    face = QPainterPath(P(-13, 6))
    face.cubicTo(-30, -6, -34, -44, -8, -54)
    face.cubicTo(8, -60, 20, -52, 22, -38)
    if pig > .5:
        face.lineTo(24, -32); face.lineTo(44, -31); face.lineTo(46, -13); face.lineTo(27, -11)
    else:
        face.lineTo(33, -20)
        face.quadTo(31, -15, 25, -15)
    face.lineTo(28, -10)
    face.lineTo(18, -8)
    face.lineTo(27, -4 + j)
    face.quadTo(27, 6 + j, 16, 8 + j)
    face.quadTo(4, 9, -13, 6)
    fill(p, face, skin, out, lw)
    if mouth > .12:
        fill(p, poly([(16, -9), (27, -10), (26, -4 + j)]), "#5a1512")
    if beard:
        fill(p, smooth([(-6, -14), (4, -12), (13, -7), (20, -6), (27, -2 + j), (33, 16 + j), (24, 28 + j), (8, 22 + j), (-8, 6)], True), hair, out, lw * .8)
        fill(p, smooth([(16, -14), (25, -13), (28, -9), (19, -8)], True), hair)
    if pig > .5:
        for d in (-26, -18):
            dot(p, 44, d, 2.4, INK)
    # hair on the head
    if hat not in ("helmet", "veil"):
        fill(p, smooth([(16, -48), (4, -60), (-18, -56), (-32, -36), (-28, -8), (-14, 2), (-10, -20), (-2, -34), (12, -40)], True), hair, out, lw * .8)
    elif hat == "veil":
        fill(p, smooth([(18, -46), (4, -58), (-14, -52), (-12, -26), (-2, -34), (12, -39)], True), hair)
    if pig > .5:
        fill(p, poly([(-10, -54), (-22, -78), (4, -62)]), skin, out, lw)
    else:
        dot(p, -7, -22, 5.5, skin, 7.5, out, lw * .7)
    if hat == "blind":
        fill(p, poly([(-33, -38), (24, -40), (26, -26), (-32, -22)]), "#d8d2c0", out, lw)
    else:
        eye(p, 13, -31, 8.4, .25, blink)
        b = QPainterPath(P(3, -42 - mood * 2))
        b.quadTo(13, -48 + mood * 5, 23, -41 + mood * 3)
        stroke(p, b, INK if skin != INK else CLAY_L, 3)
    if hat == "pilos":
        fill(p, smooth([(-31, -40), (-24, -72), (-2, -98), (10, -96), (22, -66), (25, -46), (0, -44)], True), "#e8d8b4", out or INK, lw)
        line(p, -28, -47, 23, -51, "#a8322c", 6)
    elif hat == "helmet":
        crest = QPainterPath(P(34, -72))
        crest.cubicTo(20, -118, -40, -112, -52, -52)
        crest.cubicTo(-56, -30, -60, -4, -70, 14)
        crest.cubicTo(-46, 10, -34, -20, -32, -48)
        crest.cubicTo(-24, -84, 12, -86, 34, -72)
        fill(p, crest, "#1c6b50", out, lw)
        for i in range(7):
            a = 2.75 - i * .36
            line(p, -10 + 36 * math.cos(a) * 1.02, -50 - 34 * math.sin(a), -10 + 52 * math.cos(a), -52 - 48 * math.sin(a), col(GOLD, .8), 2.4)
        fill(p, smooth([(27, -48), (12, -70), (-14, -70), (-34, -48), (-34, -10), (-24, 4), (-18, -12), (-14, -36), (4, -44)], True), GOLD, out, lw)
        fill(p, smooth([(-20, -10), (-32, 24), (-26, 46), (-12, 20)], True), hair, out, lw)
    elif hat == "band":
        line(p, -30, -40, 20, -47, trim, 5)
    elif hat == "crown":
        fill(p, poly([(-28, -44), (-32, -66), (-18, -56), (-8, -74), (4, -58), (18, -70), (20, -48)]), GOLD, out, lw)
    elif hat == "wreath":
        for i in range(7):
            with at(p, -28 + i * 8, -44 - 10 * math.sin(i / 6 * math.pi), rot=-40 + i * 14):
                fill(p, smooth([(0, 0), (6, -8), (0, -16), (-6, -8)], True), GREEN_L, out, 1.4)
    elif hat == "phones":
        a = QPainterPath(P(-9, -26))
        a.cubicTo(-14, -48, -14, -62, -4, -62)
        stroke(p, a, GOLD, 6)
        rect(p, -17, -36, 17, 25, GOLD, 6, INK, 2)


# ------------------------------------------------------------------------------------------------ things held in a hand
def spear(p, x, y):
    line(p, x, y - 250, x, y + 165, "#7a4a26", 6)
    fill(p, poly([(x - 9, y - 250), (x, y - 296), (x + 9, y - 250)]), CREAM, INK, 2)


def staff(p, x, y):
    line(p, x + 3, y - 60, x - 2, y + 130, "#8a6a45", 7)


def cup(p, x, y):
    fill(p, smooth([(x - 26, y - 26), (x + 26, y - 26), (x + 12, y - 5), (x - 12, y - 5)], True), GOLD, INK, 2.4)
    line(p, x, y - 6, x, y + 6, GOLD, 5)
    line(p, x - 12, y + 7, x + 12, y + 7, GOLD, 5)


def flower(p, x, y, s=1.0):
    with at(p, x, y, s):
        line(p, 0, 0, 2, -34, GREEN_L, 4)
        for a in (-54, -27, 0, 27, 54):
            with at(p, 2, -34, rot=a):
                fill(p, smooth([(0, 4), (9, -14), (0, -36), (-9, -14)], True), "#f0b9bf" if a % 54 else "#fbe3dd", WINE, 1.6)


def phone(p, x, y):
    rect(p, x - 7, y - 26, 16, 30, INK, 4, CREAM, 2)
    rect(p, x - 4, y - 22, 10, 21, "#9fe3cf", 1)


def laptop(p, x, y, s=1.0, c=INK, face=1):
    with at(p, x, y, s, flip=face < 0):
        glow(p, -4, -30, 84, "#9fe3cf", .34)
        fill(p, poly([(-32, 0), (34, 0), (34, 6), (-32, 6)]), c, CREAM, 2)
        fill(p, poly([(32, 0), (50, -48), (54, -48), (37, 2)]), c, CREAM, 2)


def owl(p, x, y, s=1.0, t=0.0, blink=False, c="#d9b06a"):
    with at(p, x, y, s, rot=2 * math.sin(t * 1.1)):
        fill(p, smooth([(0, -64), (22, -50), (24, -14), (8, 2), (-8, 2), (-24, -14), (-22, -50)], True), c, INK, 2.6)
        fill(p, poly([(-22, -52), (-20, -70), (-8, -60)]), c, INK, 2)
        fill(p, poly([(22, -52), (20, -70), (8, -60)]), c, INK, 2)
        for d in (-10, 10):
            dot(p, d, -46, 9.5, CREAM, line_=INK, w=2)
            if blink or (t % 4.1) < .13:
                line(p, d - 7, -46, d + 7, -46, INK, 2.5)
            else:
                dot(p, d + 1.5 * math.sin(t * .7), -46, 5, INK)
        fill(p, poly([(-4, -40), (4, -40), (0, -31)]), CLAY, INK, 1.5)
        for r_ in range(3):
            for q in range(-1, 2):
                stroke(p, smooth([(q * 11 - 4, -24 + r_ * 8), (q * 11, -20 + r_ * 8), (q * 11 + 4, -24 + r_ * 8)]), INK, 1.8)


def dog(p, x, y, s=1.0, t=0.0, face=1, happy=0.0, c=INK, line_=CLAY_L, up=0.0):
    """Argos. up lifts his front legs."""
    with at(p, x, y, s, flip=face < 0):
        with at(p, -40, -44, rot=-32 * up):
            w = math.sin(t * (22 if happy else 2)) * (24 if happy else 5)
            tail = reach((-8, -14), 200 + w, 46)
            stroke(p, smooth([(-2, -8), (-12, -26), tail]), line_, 11)
            stroke(p, smooth([(-2, -8), (-12, -26), tail]), c, 7)
            for lx_, back in ((74, 0), (60, 0)):
                a = math.sin(t * 10 + lx_) * 14 * happy
                limb(p, [(lx_, 0, 9), (*reach((lx_, 0), a + 40 * up, 40), 5)], c, line_, 1.4)
            fill(p, smooth([(-8, -20), (24, -20), (72, -30), (90, -14), (78, 14), (40, 6), (12, 10), (-10, 12)], True), c, line_, 2.4)
            fill(p, smooth([(68, -26), (82, -62), (100, -72), (112, -58), (138, -50), (136, -42), (112, -38), (96, -10)], True), c, line_, 2.4)
            fill(p, smooth([(92, -68), (82, -48), (90, -34), (98, -54)], True), mix(c, line_, .25), line_, 2)
            dot(p, 108, -56, 3.4, CREAM)
            if happy:
                fill(p, smooth([(122, -40), (128, -28), (120, -26)], True), RED)
        for lx_ in (-46, -32):
            limb(p, [(lx_, -40, 10), (lx_ - 4, -4, 5)], c, line_, 1.4)


# ------------------------------------------------------------------------------------------------ ships
def ship(p, x, y, s=1.0, t=0.0, sail=1.0, wind=1.0, row=0.0, tilt=0.0, flip=False, broken=False, hull=INK, trimc=CLAY, sailc=CREAM,
         crew=(), alpha=None, mast=True, emblem=GREEN_L, draw_on_deck=None):
    """A galley. y is the waterline."""
    with at(p, x, y, s, rot=tilt, flip=flip, alpha=alpha):
        if mast and not broken:
            line(p, 0, -20, 0, -322, "#6b3f25", 13)
            stroke(p, poly([(0, -316), (236, -70)], False), col(CREAM, .5), 2)
            stroke(p, poly([(0, -316), (-250, -110)], False), col(CREAM, .5), 2)
            line(p, -134, -302, 134, -302, "#6b3f25", 9)
            if sail > .02:
                b = 46 * wind + 6 * math.sin(t * 2.2) * wind
                bot = lerp(-292, -92, sail)
                path = QPainterPath(P(-128, -298))
                path.lineTo(128, -298)
                path.cubicTo(128 + b, lerp(-298, bot, .35), 128 + b, lerp(-298, bot, .8), 112, bot)
                path.quadTo(b * .8, bot + 16 * sail, -112, bot)
                path.cubicTo(-128 + b, lerp(-298, bot, .8), -128 + b, lerp(-298, bot, .35), -128, -298)
                fill(p, path, sailc, INK, 3)
                p.save()
                p.setClipPath(path, Qt.IntersectClip)
                for i in (-2, -1, 1, 2):
                    stroke(p, smooth([(i * 52, -298), (i * 52 + b, -200), (i * 48, bot + 10)]), col(CLAY, .55), 5)
                if sail > .6:
                    cedar(p, b * .8, -128, .82, emblem)
                p.restore()
        elif broken:
            line(p, 0, -20, 22, -120, "#6b3f25", 13)
            with at(p, 60, -60, rot=62):
                line(p, 0, -100, 0, 60, "#6b3f25", 10)
                fill(p, poly([(-60, -90), (46, -96), (30, -10), (6, -30), (-14, 4), (-52, -16)]), sailc, INK, 3)
        if draw_on_deck:
            draw_on_deck(p)
        for i, (who, cx, pose, m) in enumerate(crew):
            person(p, cx, -30, .42, who, pose, 1, m, t, i)
        h = QPainterPath(P(-222, -30))
        h.cubicTo(-280, -56, -306, -132, -266, -172)
        h.cubicTo(-250, -184, -236, -170, -246, -158)
        h.cubicTo(-272, -126, -250, -58, -196, -36)
        h.quadTo(0, -14, 206, -36)
        h.lineTo(230, -104)
        h.cubicTo(250, -84, 262, -46, 258, -8)
        h.lineTo(322, 16)
        h.lineTo(258, 34)
        h.quadTo(190, 58, 0, 58)
        h.quadTo(-184, 56, -222, -30)
        fill(p, h, hull, trimc, 3.4)
        stroke(p, smooth([(-206, -14), (0, 6), (240, -14)]), trimc, 5)
        meander(p, -150, 14, 330, 2.6, trimc)
        eye(p, 226, -2, 17, .2)
        if row:
            for i in range(9):
                ox = -140 + i * 36
                a = math.sin(t * 2.4) * 26 * row
                line(p, ox, 6, ox - 46 - a, 92 + 10 * math.cos(t * 2.4), "#a86a3a", 5)
        if broken:
            for q in (-120, 60):
                fill(p, poly([(q, 58), (q + 16, 10), (q + 30, 30), (q + 48, 4), (q + 62, 58)]), "#2a1a16")


@lru_cache(None)
def tiny_ship(c, w=44):
    pm = QPixmap(w, w)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    ship(p, w * .47, w * .82, w / 640, sail=1, hull=c, trimc=c, sailc=c, emblem=c)
    p.end()
    return pm


# ------------------------------------------------------------------------------------------------ panels
def tablet(p, x, y, w, h, k=1.0, title=None, fillc="#1c1311", a=.94, edge=CLAY):
    """A clay tablet with a border. Returns False while it is too small to write on."""
    if k <= .02:
        return False
    k = pop(k)
    with at(p, x + w / 2, y + h / 2, 1, alpha=min(1, k * 1.5)):
        q = .86 + .14 * k
        rect(p, -w / 2 * q, -h / 2 * q, w * q, h * q, col(fillc, a), 10, edge, 4)
        rect(p, -w / 2 * q + 10, -h / 2 * q + 10, w * q - 20, h * q - 20, col(INK, 0), 5, col(edge, .45), 1.6)
    if title and k > .8:
        text(p, x + w / 2, y + 44, title, 30, CLAY_L, CAPS, spacing=3)
    return k > .8


def bignum(p, x, y, s, k, size=130, c=GOLD, halo=INK):
    if k <= .01:
        return
    with at(p, x, y, .7 + .3 * pop(k), alpha=min(1, k * 2)):
        text(p, 0, 0, s, size, c, CAPS, bold=True, halo=halo)


def bubble(p, x, y, w, h, tail, k=1.0, c=CREAM):
    if k <= .01:
        return
    with at(p, x, y, pop(k), alpha=min(1, k * 2)):
        path = QPainterPath()
        path.addRoundedRect(QRectF(-w / 2, -h / 2, w, h), 26, 26)
        path = path.united(poly([(tail[0] * .4 - 16, h / 2 - 6), (tail[0] * .4 + 16, h / 2 - 6), tail]))
        fill(p, path, c, INK, 3)
