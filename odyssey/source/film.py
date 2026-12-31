"""Stage 3: pictures. Draws the film from the timeline and joins it with the sound.

    python film.py --sheet DIR [scene ...]    contact sheets, one still per line of the script
    python film.py --scene ID                 render one scene (silent) into the build folder
    python film.py --join OUT.mp4             put the scenes and the sound together
"""
import json, subprocess, sys, time

from PyQt5.QtGui import QGuiApplication

from kit import *
from kit import _meander
from screenplay import SPEAKERS
from voices import BUILD, CARD, FPS

import scenes1, scenes2, scenes3
from scenes3 import axe

SHOTS = {**scenes1.SHOTS, **scenes2.SHOTS, **scenes3.SHOTS}

ICONS = {
    "lotus": lambda p, t: flower(p, 0, 62, 3.4),
    "winds": lambda p, t: scenes1.bag(p, 0, 44, 1.0, t),
    "athena": lambda p, t: owl(p, 0, 74, 2.3, t),
    "cyclops": lambda p, t: eye(p, 0, 0, 104, .6 * math.sin(t * 1.4), t % 3 < .12),
    "circe": lambda p, t: _big(p, cup, 3.2, 0, 14),
    "under": lambda p, t: phone_icon(p, t),
    "sirens": lambda p, t: siren_icon(p, t),
    "strait": lambda p, t: scenes1.swirl(p, 0, 0, 120, -t * 2, CREAM, 11, 3.4),
    "storm": lambda p, t: trident(p),
    "ithaca": lambda p, t: axe(p, 0, 96, 1.5),
}


def _big(p, f, s, x, y):
    with at(p, x, y, s):
        f(p, 0, 0)


def phone_icon(p, t):
    with at(p, 0, 0, 1, rot=10 * math.sin(t * 22) * (1 if t % 2 < 1 else 0)):
        path = smooth([(-92, 20), (-60, -52), (60, -52), (92, 20), (44, 30), (34, -4), (-34, -4), (-44, 30)], True)
        fill(p, path, CREAM, INK, 4)


def siren_icon(p, t):
    for i, x in enumerate((-60, 0, 60)):
        y = 10 * math.sin(t * 2 + i)
        dot(p, x - 10, 50 + y, 20, GOLD, 15)
        line(p, x + 8, 48 + y, x + 8, -54 + y, GOLD, 8)
        stroke(p, smooth([(x + 8, -54 + y), (x + 34, -38 + y), (x + 34, -10 + y)]), GOLD, 9)


def trident(p):
    line(p, 0, -100, 0, 120, GOLD, 13)
    stroke(p, smooth([(-56, -96), (-54, -30), (0, -14), (54, -30), (56, -96)]), GOLD, 13)
    for x in (-56, 0, 56):
        fill(p, poly([(x - 18, -84), (x, -130), (x + 18, -84)]), GOLD, INK, 3)


class Cue:
    """Answers 'how far are we into this line?' so that pictures follow the voice."""

    def __init__(self, scene):
        self.lines = {l["cue"]: l for l in scene["lines"]}
        self.order = scene["lines"]
        self.T = 0.0

    def since(self, cue):
        return self.T - self.lines[cue]["a"]

    def k(self, cue, dur=.7, delay=0.0):
        return ease((self.since(cue) - delay) / dur)

    def on(self, cue):
        l = self.lines[cue]
        return l["a"] <= self.T <= l["b"]

    def talk(self, who):
        for l in self.order:
            if l["who"] == who and l["a"] <= self.T < l["b"]:
                i = int((self.T - l["a"]) * FPS)
                return l["mouth"][i] if i < len(l["mouth"]) else 0.0
        return 0.0


def split(s, size, width):
    """Caption pages of at most two lines each, broken at the ends of sentences where possible."""
    pages, cur = [], ""
    for part in s.replace(". ", ".|").replace("? ", "?|").replace("! ", "!|").split("|"):
        trial = (cur + " " + part).strip()
        if cur and len(wrap(trial, size, width)) > 2:
            pages.append(cur)
            cur = part
        else:
            cur = trial
    return pages + [cur]


def caption(p, c):
    p.fillRect(QRectF(0, STAGE, W, H - STAGE), col("#0d0807"))
    p.fillRect(QRectF(0, STAGE, W, 26), col("#1c1311"))
    meander(p, 0, STAGE + 3, W, 3, CLAY)
    for i, l in enumerate(c.order):
        end = min(l["b"] + .35, c.order[i + 1]["a"] if i + 1 < len(c.order) else 1e9)
        if l["who"] and l["a"] - .05 <= c.T < end:
            size, width = 40, 1560
            pages = split(l["text"], size, width)
            total, at_ = sum(len(q) for q in pages), l["a"]
            for n, q in enumerate(pages):
                span = (l["b"] - l["a"]) * len(q) / total
                if c.T < at_ + span or n == len(pages) - 1:
                    break
                at_ += span
            name = SPEAKERS[l["who"]][0]
            rows = wrap(q, size, width)
            if len(rows) == 2:                                  # even line lengths, no lonely last word
                while width > 500 and len(wrap(q, size, width - 40)) == 2:
                    width -= 40
                rows = wrap(q, size, width)
            mid = 1024 if not name else 1036
            if name:
                text(p, W / 2, 976 if len(rows) == 1 else 967, name, 23, GOLD, CAPS, bold=True, spacing=5)
            if len(rows) == 1:
                text(p, W / 2, mid - 8, rows[0], size, CREAM, italic=not name)
            else:
                text(p, W / 2, mid - (32 if name else 26), rows[0], size - 3, CREAM, italic=not name)
                text(p, W / 2, mid + (10 if name else 18), rows[1], size - 3, CREAM, italic=not name)


def card(p, t, sid, num, title):
    sky(p, "#0f0a09", "#1c1110", "#0f0a09")
    a = ease(t / .6)
    with at(p, 960, 390, .94 + .06 * ease(t / 2), alpha=a):
        dot(p, 0, 0, 268, CLAY, line_=INK, w=4)
        dot(p, 0, 0, 226, INK)
        n = 36
        for i in range(n):
            if i / n <= ease(t / 1.6):
                with at(p, 0, 0, rot=i * 360 / n + t * 3):
                    p.drawPixmap(QRectF(-18, -264, 37, 33), _meander(4.4, INK), QRectF(0, 0, 35.2, 30.8))
        ICONS[sid](p, t)
    text(p, 960, 726, num, 44, GOLD, CAPS, bold=True, spacing=8, a=ease((t - .5) / .7))
    text(p, 960, 806, title, 84, CREAM, CAPS, bold=True, spacing=5, a=ease((t - .8) / .8))


def frame(p, scene, c, T):
    c.T = T
    sid, dur = scene["id"], scene["dur"]
    p.setRenderHints(QPainter.Antialiasing | QPainter.TextAntialiasing | QPainter.SmoothPixmapTransform)
    p.setClipRect(QRectF(0, 0, W, STAGE))
    shots = [(c.lines[cue]["a"] - .3, f) for cue, f in SHOTS[sid]]
    shots[0] = (CARD if scene["card"] else 0.0, shots[0][1])
    if scene["card"] and T < CARD:
        p.save()
        card(p, T, sid, *scene["card"])
        p.restore()
        dip = min(T / .4, (CARD - T) / .35)
    else:
        i = max(j for j, (a, _) in enumerate(shots) if T >= a or j == 0)
        a, f = shots[i]
        b = shots[i + 1][0] if i + 1 < len(shots) else dur
        p.save()
        f(p, T - a, c)
        p.restore()
        dip = min((T - a) / .3 if i or scene["card"] else (T / 1.0), (b - T) / (.25 if i + 1 < len(shots) else .8))
    if dip < 1:
        p.fillRect(QRectF(0, 0, W, STAGE), col("#0d0807", 1 - ease(dip)))
    p.drawImage(0, 0, grain())
    p.setClipping(False)
    caption(p, c)


def load():
    return json.loads((BUILD / "timeline.json").read_text(encoding="utf-8"))


def ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def render(sid, crf="28"):
    scene = next(s for s in load()["scenes"] if s["id"] == sid)
    c, n = Cue(scene), int(round(scene["dur"] * FPS))
    out, part = BUILD / f"{sid}.mp4", BUILD / f"{sid}.part.mp4"
    im = QImage(W, H, QImage.Format_RGB32)
    proc = subprocess.Popen([ffmpeg(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-preset", "slow", "-crf", crf, "-tune", "animation", "-threads", "2", "-pix_fmt", "yuv420p",
                             "-g", "96", str(part)], stdin=subprocess.PIPE)
    t0 = time.time()
    try:
        for i in range(n):
            p = QPainter(im)
            frame(p, scene, c, i / FPS)
            p.end()
            ptr = im.constBits()
            ptr.setsize(im.byteCount())
            proc.stdin.write(ptr)
    finally:
        proc.stdin.close()
        code = proc.wait()
    if code:
        raise SystemExit(f"ffmpeg failed on {sid}")
    part.replace(out)
    print(f"{sid}: {n} frames, {(time.time() - t0) / n * 1000:.0f} ms each", flush=True)


def sheet(folder, ids):
    for scene in load()["scenes"]:
        if scene["id"] not in SHOTS or (ids and scene["id"] not in ids):
            continue
        c = Cue(scene)
        times = ([2.6] if scene["card"] else []) + [min(l["b"] - .1, l["a"] + 4.5) if l["who"] else (l["a"] + l["b"]) / 2 for l in scene["lines"]]
        tw, th, cols = 640, 360, 4
        rows = 4
        for page in range(0, len(times), cols * rows):
            part = times[page:page + cols * rows]
            out = QImage(tw * cols, th * math.ceil(len(part) / cols), QImage.Format_RGB32)
            out.fill(0)
            q = QPainter(out)
            for i, T in enumerate(part):
                im = QImage(W, H, QImage.Format_RGB32)
                p = QPainter(im)
                frame(p, scene, c, T)
                p.end()
                q.drawImage(i % cols * tw, i // cols * th, im.scaled(tw, th, Qt.IgnoreAspectRatio, Qt.SmoothTransformation))
            q.end()
            out.save(f"{folder}/{scene['id']}_{page // 16}.png")


def join(out):
    scenes = load()["scenes"]
    lst = BUILD / "list.txt"
    lst.write_text("".join(f"file '{(BUILD / (s['id'] + '.mp4')).as_posix()}'\n" for s in scenes), encoding="utf-8")
    subprocess.run([ffmpeg(), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(BUILD / "mix.wav"), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "144k", "-movflags", "+faststart", "-metadata", "title=The Long Way Home: a small-business Odyssey",
                    "-shortest", out], check=True)


if __name__ == "__main__":
    app = QGuiApplication([])
    mode, arg, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    if mode == "--sheet":
        sheet(arg, rest)
    elif mode == "--scene":
        render(arg, *rest)
    elif mode == "--join":
        join(arg)
