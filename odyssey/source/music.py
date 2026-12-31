"""Stage 2: music and sound effects. Everything is synthesized here; there are no recordings.

    python music.py --scene ID    play one scene (they do not depend on each other)
    python music.py --mix         put the scenes and the voices together

Reads <build>/timeline.json and <build>/speech.npy, writes <build>/mix.wav.
A lyre, a reed pipe, a frame drum and a drone play one theme that travels through the film in different
moods and modes. The music steps back whenever somebody speaks.
"""
import json, re, subprocess, sys, wave
from functools import lru_cache

import numpy as np
from imageio_ffmpeg import get_ffmpeg_exe as ffmpeg
from scipy.signal import fftconvolve

from voices import BUILD, CARD, SR, band, room

MUSIC = 1.5                            # level of the band against the voices
LEVEL = {"prologue": 1.2, "lotus": 1.35, "athena": 1.25, "circe": 1.15, "under": 1.2, "home": 1.15, "sirens": .8}
SHOT_T0, SHOT_DT = 1.7, .36            # keep in step with scenes3.py
TAIL = 5.0                             # seconds a scene may ring into the next one

MODES = {"dorian": (0, 2, 3, 5, 7, 9, 10), "phrygian": (0, 1, 3, 5, 7, 8, 10), "hijaz": (0, 1, 4, 5, 7, 8, 10),
         "aeolian": (0, 2, 3, 5, 7, 8, 10), "mixo": (0, 2, 4, 5, 7, 9, 10), "major": (0, 2, 4, 5, 7, 9, 11), "lydian": (0, 2, 4, 6, 7, 9, 11)}

# The theme: (scale step, length in eighths), eight bars of 7/8 grouped 3+2+2, as in a kalamatianos
THEME = [(0, 3), (2, 2), (4, 2), (5, 3), (4, 4), (3, 3), (2, 2), (1, 2), (2, 3), (0, 4),
         (4, 3), (5, 2), (7, 2), (6, 3), (5, 2), (4, 2), (3, 3), (1, 2), (2, 2), (0, 7)]
CHORDS = (0, 0, 3, 0, 4, 5, 3, 0)      # one per bar

#        eighths/min, root, mode, lyre density, drum, melody (instrument, level), drone, chord cycle
MOODS = {
    "muse":   (150, 50, "dorian",   .45, 0.0, ("reed", .7),  1.0),
    "lotus":  (168, 53, "lydian",   .80, 0.0, ("lyre", .8),   .7),
    "sail":   (330, 50, "dorian",   .85, .75, ("reed", .8),   .7),
    "athena": (210, 55, "mixo",     .75, .25, ("lyre", .9),   .8),
    "cave":   (180, 45, "phrygian", .35, .80, ("low", .9),   1.2),
    "circe":  (240, 48, "hijaz",    .75, .45, ("reed", .8),   .9),
    "under":  (110, 45, "phrygian", .30, .15, ("reed", .6),  1.3),
    "sirens": (150, 52, "lydian",   .50, 0.0, ("choir", 1.0), .8),
    "strait": (300, 47, "phrygian", .75, .85, ("low", .7),   1.1),
    "storm":  (270, 45, "aeolian",  .55, 1.0, ("low", .9),   1.3),
    "ithaca": (330, 50, "dorian",   .85, .85, ("reed", .8),   .8),
    "home":   (210, 50, "major",    .80, 0.0, ("lyre", .9),   .8),
}


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def step(root, mode, d):
    s = MODES[mode]
    return root + 12 * (d // 7) + s[d % 7]


def tt(d):
    return np.arange(int(d * SR)) / SR


def adsr(n, a, r):
    e = np.ones(n)
    a, r = min(n, int(a * SR)), min(n, int(r * SR))
    e[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    e[n - r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 2
    return e


# ------------------------------------------------------------------------------------------------ instruments
@lru_cache(None)
def lyre(m, bright=1.0):
    f, t = hz(m), tt(2.6)
    rng = np.random.default_rng(int(m * 7))
    x = np.zeros_like(t)
    for k in range(1, 15):
        fk = f * k * (1 + .00025 * k * k)
        if fk > 9000:
            break
        x += np.sin(np.pi * k * .19) / k ** (1.15 / bright) * np.exp(-t * (1.1 + .55 * k + f / 500)) * np.sin(2 * np.pi * fk * t + rng.uniform(0, .6))
    x += .25 * band(rng.standard_normal(len(t)), 900, 4500) * np.exp(-t * 220)
    return (x * adsr(len(x), .002, .3) * .5).astype(np.float32)


def reed(m, d, soft=.35):
    """A pipe a little like a duduk: hollow, breathy, late vibrato, sliding into the note."""
    t = tt(d + .12)
    vib = .004 * np.sin(2 * np.pi * 5.1 * t) * np.clip((t - .25) / .5, 0, 1)
    f = hz(m) * (1 - .03 * np.exp(-t * 22) + vib)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(a * np.sin(k * ph) for k, a in ((1, 1), (2, .34), (3, .5), (4, .14), (5, .2), (6, .06), (7, .07)))
    n = band(np.random.default_rng(int(m)).standard_normal(len(t)), 700, 3200)
    return (x * .3 + n * .035) * adsr(len(t), .09, .14) * (.85 + .15 * np.sin(2 * np.pi * .7 * t)) * soft


def low(m, d):
    """Dark bowed bass for the dangerous places."""
    t = tt(d + .3)
    x = sum(np.sin(2 * np.pi * hz(m - 12) * k * (1 + .0015 * j) * t + j) / k ** 1.2 for k in range(1, 9) for j in (-1, 1))
    return band(x, 40, 900) * adsr(len(t), .16, .3) * .2


def choir(m, d):
    t = tt(d + .8)
    x = np.zeros_like(t)
    for j, det in enumerate((-.004, 0, .005)):
        ph = 2 * np.pi * np.cumsum(hz(m + 12) * (1 + det + .006 * np.sin(2 * np.pi * (4.6 + .3 * j) * t + j))) / SR
        for k in range(1, 9):
            fk = hz(m + 12) * k
            formant = np.exp(-((fk - 800) / 260) ** 2) + .7 * np.exp(-((fk - 1200) / 300) ** 2) + .16 * np.exp(-((fk - 2900) / 500) ** 2) + .1 / k
            x += formant * np.sin(k * ph + j)
    return x * adsr(len(t), .35, .8) * .16


@lru_cache(None)
def dum():
    t = tt(.7)
    ph = 2 * np.pi * np.cumsum(62 + 60 * np.exp(-t * 28)) / SR
    return np.sin(ph) * np.exp(-t * 7.5) + .18 * band(np.random.default_rng(3).standard_normal(len(t)), 200, 1600) * np.exp(-t * 60)


@lru_cache(None)
def tek():
    t = tt(.2)
    return .5 * band(np.random.default_rng(4).standard_normal(len(t)), 1400, 6500) * np.exp(-t * 48) + .3 * np.sin(2 * np.pi * 410 * t) * np.exp(-t * 60)


@lru_cache(None)
def bell(m, d=2.2):
    t = tt(d)
    f = hz(m)
    return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * q) for r, a, q in ((1, 1, 2.2), (2.01, .5, 3.6), (2.98, .35, 5), (4.2, .22, 8), (5.43, .12, 12))) * adsr(len(t), .001, .4) * .4


# ------------------------------------------------------------------------------------------------ effects
def noise(d, seed=0):
    return np.random.default_rng(seed).standard_normal(int(d * SR))


def swell(d, seed, lo, hi, period, depth=.7, power=2):
    """Filtered noise that breathes: sea and wind."""
    t = tt(d)
    a = 1 - depth + depth * ((np.sin(2 * np.pi * t / period + seed) + .5 * np.sin(2 * np.pi * t / (period * .61) + 2 * seed)) / 3 + .5) ** power
    x = band(noise(d, seed), lo, hi)
    return x / x.std() * a


def sea(d, rough=0.0):
    return np.stack([.6 * swell(d, s, 90, 700 + 500 * rough, 6.5 - 2 * rough) + .3 * swell(d, s + 9, 900, 4200, 5.1 - rough, .9, 3) for s in (1, 2)], 1)


def wind(d):
    return np.stack([swell(d, s, 260, 900, 4.2, .85) + .25 * swell(d, s + 5, 900, 1700, 2.9, .95, 3) for s in (3, 4)], 1)


def whoosh(d=1.0, seed=1, lo=300, hi=3500):
    t = np.linspace(0, 1, int(d * SR))
    e = np.sin(np.pi * t ** .6) ** 2
    return (band(noise(d, seed), lo, hi * .35) * (1 - t) + band(noise(d, seed + 1), hi * .3, hi) * t) * e


def thunder(seed=0, d=4.5):
    t = tt(d)
    r = np.random.default_rng(seed)
    e = np.exp(-t * 1.3) + sum(.8 * np.exp(-((t - c) / .22) ** 2) for c in r.uniform(.2, 2.2, 5))
    return band(noise(d, seed), 25, 170) * e * 6 + band(noise(d, seed + 1), 300, 3000) * np.exp(-t * 14) * .8


def coin(m=100):
    return np.concatenate([bell(m, .7)[:int(.06 * SR)], bell(m + 5, .7)])


def ring():
    """Two rings of an old telephone."""
    t = tt(1.9)
    gate = ((t % 1.0) < .62) * np.clip((t % 1.0) / .01, 0, 1)
    clap = .55 + .45 * np.sign(np.sin(2 * np.pi * 20 * t))
    return band((np.sin(2 * np.pi * 1180 * t) + .8 * np.sin(2 * np.pi * 1490 * t) + .3 * np.sin(2 * np.pi * 3070 * t)) * gate * clap, 500, 6000) * .4


def bark(n=2, f=430):
    out = np.zeros(int((.34 * n + .3) * SR))
    for i in range(n):
        t = tt(.2)
        ph = 2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-((t - .04) / .04) ** 2) - 1.2 * t)) / SR
        x = np.tanh(3 * (np.sin(ph) + .6 * np.sin(2 * ph) + .4 * np.sin(3 * ph) + .5 * noise(.2, i)[:len(t)] * .7)) * np.sin(np.pi * np.clip(t / .19, 0, 1)) ** .7
        k = int((.02 + .34 * i) * SR)
        out[k:k + len(x)] += band(x, 280, 2600)
    return out


def baa(f=310):
    t = tt(.9)
    ph = 2 * np.pi * np.cumsum(f * (1 + .035 * np.sign(np.sin(2 * np.pi * 9 * t)) - .1 * t)) / SR
    x = sum(np.sin(k * ph) / k ** .6 for k in range(1, 14)) * (.7 + .3 * np.sin(2 * np.pi * 9 * t))
    return band(x, 600, 2200) * adsr(len(t), .08, .3) * .3


def hoot():
    out = np.zeros(int(1.5 * SR))
    for at, d in ((0, .25), (.4, .7)):
        t = tt(d)
        x = np.sin(2 * np.pi * np.cumsum(385 - 30 * t) / SR) * adsr(len(t), .08, .16)
        out[int(at * SR):int(at * SR) + len(x)] += x
    return out * .5


def typing(d, seed=1):
    r = np.random.default_rng(seed)
    out, at = np.zeros(int((d + .2) * SR)), 0.0
    while at < d:
        x = band(noise(.03, int(r.integers(1e6))), 1500, 6000) * np.exp(-tt(.03) * 170)
        i = int(at * SR)
        out[i:i + len(x)] += x * r.uniform(.4, 1)
        at += r.uniform(.07, .19)
    return out


def knock(f=180, q=26):
    t = tt(.35)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * q) + .5 * band(noise(.35, 2), 400, 3000) * np.exp(-t * 90)


def tick():
    t = tt(.08)
    return band(noise(.08, 5), 2000, 7000) * np.exp(-t * 130) + .4 * np.sin(2 * np.pi * 1700 * t) * np.exp(-t * 90)


def clink():
    return bell(103, .6) * .5


def crackle(d, seed=2):
    r = np.random.default_rng(seed)
    out = np.zeros(int(d * SR))
    for at in r.uniform(0, max(.1, d - .1), int(d * 7)):
        x = band(noise(.02, int(at * 1e4)), 900, 7000) * np.exp(-tt(.02) * 260) * r.uniform(.2, 1) ** 2
        out[int(at * SR):int(at * SR) + len(x)] += x
    return out * 1.6 + .05 * swell(d, 3, 80, 500, 1.3)


def crickets(d):
    t = tt(d)
    return np.stack([np.sin(2 * np.pi * f * t) * np.clip(np.sin(2 * np.pi * 27 * t), 0, 1) * (np.sin(2 * np.pi * t / p + p) > .1) for f, p in ((4300, 1.15), (4620, 1.42))], 1) * .12


def drips(d, seed=6):
    r = np.random.default_rng(seed)
    out = np.zeros(int((d + 1) * SR))
    for at in np.arange(.8, d, 2.7) + r.uniform(0, 1.6, len(np.arange(.8, d, 2.7))):
        t = tt(.16)
        x = np.sin(2 * np.pi * np.cumsum(r.uniform(900, 1500) * (1 + 2.5 * t)) / SR) * np.exp(-t * 34)
        out[int(at * SR):int(at * SR) + len(x)] += x
    return out


def chime(notes, gap=.09, m=79):
    out = np.zeros(int((len(notes) * gap + 2.2) * SR))
    for i, n in enumerate(notes):
        x = bell(m + n)
        k = int(i * gap * SR)
        out[k:k + len(x)] += x
    return out


def slide(d=1.2, up=True):
    t = tt(d)
    f = np.linspace(260, 620, len(t)) if up else np.linspace(520, 130, len(t))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * adsr(len(t), .1, .3) * .4


# ------------------------------------------------------------------------------------------------ what is heard where
BEDS = {   # scene: (sound, from cue or number, to cue or None, level)
    "prologue": [("crickets", "home", "title", .5), ("sea", "home", None, .05)],
    "lotus": [("sea", "took", None, .06)],
    "winds": [("sea", CARD, "conv", .05), ("wind", CARD, "nine", .03), ("wind", "friday", None, .06), ("sea", "blown", None, .06)],
    "athena": [("sea", CARD, "receipts", .055)],
    "cyclops": [("drips", CARD, "twice", .05), ("crackle", CARD, "twice", .06), ("drips", "whowatch", "slipped", .05), ("sea", "slipped", None, .06)],
    "circe": [("crackle", CARD, "behind", .05), ("sea", "weave", "cure", .035)],
    "under": [("wind", CARD, "notdisc", .035), ("drips", CARD, "notdisc", .04)],
    "sirens": [("sea", CARD, None, .03)],
    "strait": [("sea", CARD, "same", .08), ("wind", CARD, "same", .03), ("sea", "channel", None, .07)],
    "storm": [("sea", CARD, "onevoy", .09), ("wind", CARD, "onevoy", .06), ("sea", "onevoy", "weather", .03), ("sea", "weather", None, .10), ("wind", "weather", None, .06)],
    "ithaca": [("crackle", CARD, "colors", .07)],
    "home": [("sea", "tenTo", "same", .035), ("crickets", "early", "end", .30), ("crackle", "same", "choose", .03), ("sea", "choose", "end", .04)],
}


def effects(sid, c):
    """(time, sound, level, pan) for one scene; c(cue, delay) gives the moment a line starts."""
    e = []
    add = lambda at, x, g=.1, pan=0.0: e.append((at, x, g, pan))
    if sid != "prologue" and sid != "home":                    # the chapter card
        add(.1, dum(), .30); add(.1, bell(62, 2.2), .10); add(.55, bell(69, 2.2), .07)
        add(CARD - .45, whoosh(.8, 5), .035)
    if sid == "prologue":
        for i in range(7):
            add(c("assets", 1.0 + i * .12), tick(), .10, -.6 + .2 * i)
        add(c("assets", 2.5), coin(96), .05, .7)
        add(c("war", 2.4), chime((0, 4, 7, 12)), .05); add(c("war", 2.4), dum(), .25)
        add(c("home", .2), typing(3.4), .05, -.4); add(c("start", 1.0), typing(2.0, 4), .05, -.4)
        add(c("dog", 2.6), bark(1, 400), .035, .5)
        add(c("title"), dum(), .4); add(c("title"), chime((0, 7, 12, 16), .16, 62), .10)
    if sid == "lotus":
        for cue, m in (("cost", 74), ("off", 76), ("first", 72)):
            add(c(cue, .1), bell(m), .03)
        add(c("three", .1), bell(67), .06); add(c("always", .1), bell(67), .06)
        for i in range(12):
            add(c("habit", .4 + i * .3), tick(), .05, .3 * np.sin(i))
        for i in range(4):
            add(c("queue", 3.0 + i * .9), slide(.5, False), .02, .4)
        add(c("silent", .9), knock(), .06, .5)
    if sid == "winds":
        add(c("bag", .1), whoosh(1.0, 3), .05, .3)
        add(c("asleep", .4), slide(1.4, False), .02)
        add(c("friday", 1.5), whoosh(2.2, 7, 200, 5000), .17); add(c("friday", 1.55), thunder(2), .10)
        add(c("conv", .1), coin(94), .06); add(c("conv", .3), coin(97), .05, .4)
        add(c("less", .5), slide(.9, False), .05, .4)
        for i in range(6):
            add(c("still", 3.1 + i * .22), knock(150 + 14 * i), .07, -.4 + .15 * i)
        add(c("double", .5), knock(140), .08)
        add(c("blown", .2), whoosh(3.0, 9, 200, 3000), .12); add(c("blown", 4.4), knock(70, 8), .22)
    if sid == "athena":
        add(c("someone", .2), chime((0, 4, 7, 11, 14), .07, 79), .05, .3); add(c("terrible", 1.2), hoot(), .06, .6)
        add(c("compass", .1), chime((0, 7, 12), .1, 67), .07)
        for i, cue in enumerate(("p1", "p2", "p3", "p4", "p5")):
            add(c(cue, .1), bell(67 + (0, 2, 4, 7, 9)[i]), .09, -.3 + .15 * i)
        add(c("skip", .2), bell(74), .10); add(c("thatis", 1.6), hoot(), .05, .5)
        for i in range(16):
            add(c("receipts", .4 + i * .17), tick(), .05, .4)
        add(c("threeam", .1), bell(56), .06)
        for i in range(12):
            add(c("grid", .3 + i * .09), tick(), .05, -.5 + .08 * i)
        add(c("move", .5), whoosh(1.6, 4), .04); add(c("move", 2.6), chime((0, 4, 7), .1, 72), .05)
        add(c("check", 1.0), chime((0, 7), .12, 79), .06)
        add(c("ninety", 1.8), dum(), .3); add(c("ninety", 1.8), coin(91), .06)
    if sid == "cyclops":
        add(c("oneeye", .2), knock(45, 5), .35); add(c("oneeye", 1.4), knock(45, 5), .35)
        add(c("revenue", .05), dum(), .45); add(c("revenue", .1), coin(94), .07)
        for i in range(4):
            add(c("herd", .4 + i * .7), baa(300 + 37 * (i * 3 % 4)), .035, -.5 + .3 * i)
        add(c("other", .0), chime((0, 7, 14), .06, 84), .035, -.6)
        add(c("tent", 1.8), slide(.5, False), .03); add(c("sixty", 1.0), slide(1.3, False), .06); add(c("sixty", 1.0), dum(), .3)
        for i in range(3):
            add(c("threefour", .8 + i * .35), knock(130 - 12 * i), .10, -.4 + .3 * i)
        add(c("nobody", .05), dum(), .4)
        for i in range(4):
            add(c("names", .5 + i * .3), tick(), .10, -.3 + .2 * i)
        add(c("slipped", 1.0), baa(340), .03, -.5)
    if sid == "circe":
        add(c("host", 3.4), chime((0, 4, 8, 11, 16), .06, 79), .06, .3); add(c("host", 4.3), whoosh(.6, 6), .04)
        add(c("cables", .9), whoosh(1.0, 8, 400, 6000), .06); add(c("cables", 1.7), knock(90, 12), .15)
        for i in range(28):
            add(c("copy", i * .34), knock(210 + 60 * (i % 3), 40), .035, .5 * np.sin(i))
        for i in range(10):
            add(c("tendays", .15 + i * .1), tick(), .07, -.4 + .08 * i)
        for i in range(8):
            add(c("weave", .5 + i * .7), knock(260, 40), .05, .3)
        add(c("unweave", .8), bell(58), .07); add(c("unweave", 1.6), whoosh(3.0, 3, 600, 5000), .025, .3)
        add(c("program", -.4), typing(5.2, 7), .07, -.4); add(c("same", 1.8), bell(60), .07, .3)
        add(c("rooms", .3), knock(80, 9), .2)
        for i, cue in enumerate(("r1", "r2", "r3")):
            add(c(cue, .1), bell((67, 71, 74)[i]), .08, (-.5, 0, .5)[i])
        add(c("remember", .1), chime((0, 4, 7, 12), .12, 67), .06); add(c("people", .6), chime((0, 4, 7, 11, 14), .07, 74), .06)
    if sid == "under":
        add(c("came", .2), whoosh(2.6, 5, 200, 1500), .05); add(c("tires", .1), dum(), .3)
        for i in range(4):
            add(c("this", .3 + i * .28), knock(170, 30), .08, -.5 + .2 * i)
        add(c("this", 3.0), slide(2.0, False), .025)
        add(c("river", 2.6), dum(), .3); add(c("call", .1), dum(), .25)
        add(c("notdisc", -.9), ring(), .045, -.2); add(c("notdisc", 1.4), tick(), .1)
        for i in range(20):
            add(c("twenty", i * .09), tick(), .04, -.4)
        for i in range(12):
            add(c("twenty", 2.6 + i * .14), bell(79 + (0, 4, 7, 12)[i % 4], .7), .02, -.4)
        add(c("waiting", 2.2), chime((0, 4, 7, 11), .2, 67), .06)
    if sid == "sirens":
        add(c("flat", 1.4), chime((14, 11, 7, 4, 0), .16, 74), .05, .5)
        for i in range(5):
            add(c("cedar", 1.6 + i * .45), knock(320, 45), .08, -.2)
        add(c("decimal", .1), chime((0, 4), .08, 86), .05, .3); add(c("mean", 1.6), slide(1.4, False), .03, .5)
        for d in (.2, 7.2, 8.8):
            add(c("read", d), bell(67), .07, -.2)
        add(c("tune", .2), chime((0, 4, 7, 12), .12, 74), .06, .4)
        for d in (.1, 1.2, 2.2):
            add(c("draft", d), bell(76, .7), .05)
        add(c("name", 2.0), typing(1.6, 9), .03)
    if sid == "strait":
        add(c("ahead", 1.8), whoosh(1.2, 2, 200, 2500), .08, -.6); add(c("ahead", 2.0), dum(), .35)
        add(c("whirl", .8), whoosh(2.4, 4, 120, 900), .12, .6)
        add(c("cancel", .1), whoosh(.7, 3), .05); add(c("cancel", 2.3), bell(60), .07)
        add(c("hid", 1.5), knock(110, 14), .1, .5)
        for i in range(3):
            add(c("hid", 3.4 + i * .3), tick(), .1, .5); add(c("trust", (.5, 2.6, 5.0)[i]), knock(200 - 30 * i, 20), .12, (-.4, .1, .5)[i])
        add(c("through", .1), chime((0, 7, 12), .12, 71), .06); add(c("fortysix", .1), coin(95), .07); add(c("fortysix", .05), dum(), .3)
    if sid == "storm":
        for i, d in enumerate((.2, 4.4, 8.7, 13.0)):
            add(c("poseidon", d), thunder(20 + i), .13, (-.3, .3)[i % 2])
        add(c("fine", .1), tick(), .1)
        add(c("onevoy", 1.8), whoosh(3.0, 6, 300, 2600), .05)
        for i in range(26):
            add(c("lost", .1 + i * .075), knock(120 - 2 * i, 30), .035, .7 * np.sin(i * 2.1))
        for i in range(44):
            add(c("later", 1.6 + i * .055), knock(120 - i, 30), .04, .7 * np.sin(i * 2.1))
        add(c("oneweek", .0), knock(50, 5), .3)
        add(c("credit", .6), bell(69), .06, .3); add(c("credit", 3.6), bell(74), .06, .5)
        add(c("weather", .1), thunder(31), .12, -.3); add(c("weather", 3.0), thunder(32), .10, .3)
    if sid == "ithaca":
        for i, d in enumerate((.6, 1.9, 3.3, 5.1, 6.4, 8.0, 9.6)):
            add(c("hall", d), clink(), .06, .6 * np.sin(i * 2))
        add(c("account", .2), clink(), .1, .1); add(c("account", .28), clink(), .08, .2)
        for i in range(26):
            add(c("seventy8", .5 + i * .105), tick(), .04, -.4 + .03 * i)
        for i in range(3):
            add(c("calls", .3 + i * .5), ring()[:int(.62 * SR)], .035, -.4 + .4 * i)
        add(c("calls", 2.6), dum(), .35)
        for i in range(46):
            add(c("calls", 3.7 + i * .06), coin(92 + (i * 5) % 9), .022, .7 * np.sin(i * 1.7))
        for i in range(12):
            add(c("bow", 4.3 + i * .1), knock(300, 40), .07, -.2 + .07 * i)
        for i in range(3):
            add(c("page", .1 + i * 1.05), dum(), .35); add(c("page", .1 + i * 1.05), bell((62, 65, 69)[i]), .06)
        add(c("shot", .1), slide(1.3), .018)                    # the string is drawn, and let go
        s = c("shot", SHOT_T0)
        add(s, lyre(38), .5); add(s, whoosh(.5, 8, 800, 7000), .10); add(s, whoosh(5.0, 9, 900, 4000), .02)
        scale = (0, 2, 3, 5, 7, 9, 10, 12, 14, 15, 17, 19)
        for i in range(12):
            add(s + i * SHOT_DT, bell(62 + scale[i]), .16, -.1 + .03 * i); add(s + i * SHOT_DT, dum(), .12)
        add(s + 12.5 * SHOT_DT, chime((0, 7, 12, 19), .05, 62), .12)
        for d, m in ((.1, 74), (2.0, 70), (3.6, 62)):
            add(c("colors", d), bell(m), .08)
        for i in range(8):
            add(c("monday", .4 + i * .25), tick(), .07, .5)
        add(c("cloud", 1.0), thunder(40), .025, .6)
    if sid == "home":
        add(c("tenTo", 3.6), knock(150, 30), .22, -.3)
        for i in range(5):
            add(c("tenTo", 4.6 + i * .5), knock(95, 40), .05, -.2 + .15 * i)
        add(c("walk", .5), bark(2, 440), .08, .4); add(c("walk", 1.7), bark(1, 470), .07, .2); add(c("argos", 3.6), bark(2, 450), .05, .1)
        for i, d in enumerate((.7, 2.2, 4.0, 6.1, 7.4)):
            add(c("same", d), clink(), .04, .5 * np.sin(i * 2))
        for i in range(5):
            add(c("ledger", .5 + i * .45), tick(), .08)
        add(c("why", 1.1), hoot(), .06, .6)
        add(c("choose", 3.0), tick(), .08); add(c("next", .3), chime((0, 4, 7, 12), .16, 74), .05)
        add(c("credits", 4.0), bark(1, 450), .06)
    return e


# ------------------------------------------------------------------------------------------------ the band
def put(buf, at, x, g=1.0, pan=0.0):
    i = int(at * SR)
    if i < 0:
        x, i = x[-i:], 0
    n = min(len(x), len(buf) - i)
    if n <= 0:
        return
    if x.ndim == 1:
        a = (pan + 1) * np.pi / 4
        buf[i:i + n, 0] += x[:n] * g * np.cos(a)
        buf[i:i + n, 1] += x[:n] * g * np.sin(a)
    else:
        buf[i:i + n] += x[:n] * g


def play(sc, n):
    """The score for one scene. Returns (accompaniment, melody), dry."""
    rate, root, mode, dense, drum, (voice, mlev), drone = MOODS[sc["mood"]]
    e = 60 / rate                                              # one eighth
    bar = 7 * e
    acc, mel = np.zeros((n, 2), np.float32), np.zeros((n, 2), np.float32)
    rng = np.random.default_rng(len(sc["id"]) * 31 + 5)
    dur = sc["dur"]
    t0 = .1 if sc["card"] else .3
    bars = int((dur - t0 + .5) / bar)
    silence = [l for l in sc["lines"] if l["cue"] == "stopped"]   # the Sirens fall silent, and so does the band
    hush = (sc["lines"][[l["cue"] for l in sc["lines"]].index("mean")]["a"] + 1.4, silence[0]["b"]) if silence else (1e9, 1e9)
    ok = lambda at: not hush[0] < at < hush[1] and at < dur - .3
    for b in range(bars):
        at, ch = t0 + b * bar, CHORDS[b % 8]
        for j, k in enumerate((0, 2, 4, 7, 4, 2, 4)):
            strong = j in (0, 3, 5)
            if ok(at + j * e) and rng.random() < (1 if j == 0 else dense * (1.1 if strong else .75)):
                m = step(root + 12, mode, ch + k)
                put(acc, at + j * e + rng.uniform(0, .012), lyre(m, .85), .16 * (1 if strong else .7) * rng.uniform(.8, 1.05), -.35 + .1 * k)
        if ok(at):
            put(acc, at, lyre(step(root, mode, ch), .8), .2, -.1)
        if drum and ok(at):
            for j, x, g in ((0, dum(), .34), (3, tek(), .12), (5, tek(), .12), (6, tek(), .06)):
                put(acc, at + j * e, x, g * drum * rng.uniform(.85, 1.05), .12)
        if b % 4 == 0:                                          # drone: root and fifth, four bars at a time, overlapping
            d = min(4 * bar + 1.2, dur - at + 1.0)
            if d > 1.5 and ok(at):
                t = tt(d)
                x = sum(np.sin(2 * np.pi * hz(m) * k * (1 + .0012 * j) * t + j * 2 + k) / k ** 1.6 for m in (root - 12, root - 5) for k in (1, 2, 3, 4, 5) for j in (-1, 1))
                x = x * adsr(len(t), 1.1, 1.2) * (.8 + .2 * np.sin(2 * np.pi * .13 * t))
                put(acc, at, x, .022 * drone)
    # The theme: on the chapter card and every other round, one octave up
    at, cyc = t0, 0
    while at < dur - 2:
        if cyc % 2 == 0 or sc["id"] == "prologue":
            for d_, l in THEME:
                if at > dur - 1.5:
                    break
                m, d = step(root + 12, mode, d_), l * e
                if ok(at):
                    if voice == "reed":
                        put(mel, at, reed(m, d * .96), .5 * mlev, .2)
                    elif voice == "low":
                        put(mel, at, low(m - 12, d), .5 * mlev, 0)
                    elif voice == "choir":
                        put(mel, at, choir(m, d), .5 * mlev, .3)
                    else:
                        put(mel, at, lyre(m + 12, 1.1), .34 * mlev, .25)
                        put(mel, at + .02, lyre(m, 1.0), .16 * mlev, .15)
                at += l * e
        else:
            at += 8 * bar
        cyc += 1
    return acc, mel


def duck(sc, n):
    """1 when nobody speaks, lower under a voice."""
    t = np.arange(0, n / SR + .1, .01)
    g = np.ones_like(t)
    for l in sc["lines"]:
        if l["who"]:
            g[(t > l["a"] - .15) & (t < l["b"] + .1)] = 0
    k = np.exp(-np.linspace(-2.2, 2.2, 61) ** 2)               # about 0.6 s, both ways
    g = np.convolve(g, k / k.sum(), "same")
    return np.interp(np.arange(n) / SR, t, g)


def scene_audio(sc):
    n = int((sc["dur"] + TAIL) * SR)
    acc, mel = play(sc, n)
    lines = {l["cue"]: l for l in sc["lines"]}
    c = lambda cue, d=0.0: lines[cue]["a"] + d
    quiet = duck(sc, n)[:, None]
    end = np.interp(np.arange(n) / SR, [0, sc["dur"] - 1.6, sc["dur"] + 2.5], [1, 1, 0])[:, None]
    music = acc * (.42 + .58 * quiet) + mel * (.20 + .80 * quiet)
    ir = room(2.6, 77, 5200)
    send = np.stack([fftconvolve(music[:, k], ir[:, k])[:n] for k in (0, 1)], 1)
    fx = np.zeros((n, 2), np.float32)
    for at, x, g, pan in effects(sc["id"], c):
        put(fx, at, np.asarray(x), g, pan)
    send_fx = np.stack([fftconvolve(fx[:, k], ir[:, k])[:n] for k in (0, 1)], 1)
    out = fx + .12 * send_fx
    for name, a, b, g in BEDS[sc["id"]]:
        a = a if not isinstance(a, str) else c(a, -.3)
        b = c(b, -.3) if b else sc["dur"]
        x = globals()[name](b - a + 1.2)
        x = x if x.ndim == 2 else np.stack([x, x], 1) * .7
        x = x * adsr(len(x), .9, 1.1)[:, None]
        i = int(max(0, a - .1) * SR)
        m = min(len(x), n - i)
        out[i:i + m] += x[:m] * g * (.65 + .35 * quiet[i:i + m])
    return (music * .85 + send * .22) * end, out


def mix(level=MUSIC):
    tl = json.loads((BUILD / "timeline.json").read_text(encoding="utf-8"))
    speech = np.load(BUILD / "speech.npy", mmap_mode="r")
    total = int(round(tl["total"] * SR))
    raw, carry = BUILD / "mix_raw.wav", np.zeros((0, 2), np.float32)
    # 16-bit with 9 dB of headroom, levelled below
    with wave.open(str(raw), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        for i, sc in enumerate(tl["scenes"]):
            a = int(round(sc["start"] * SR))
            b = int(round(tl["scenes"][i + 1]["start"] * SR)) if i + 1 < len(tl["scenes"]) else total
            music, fx = (np.load(BUILD / f"{sc['id']}.{k}.npy").astype(np.float32) for k in ("music", "fx"))
            music *= LEVEL.get(sc["id"], 1)
            x = music * level + fx
            free = duck(sc, len(x)) > .9
            db = lambda q: 20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9)
            report = f"music under voice {db(music[~free] * level):5.1f}  in gaps {db(music[free] * level):5.1f}  effects {db(fx):5.1f}"
            del music, fx
            x[:len(carry)] += carry
            y = x[:b - a] + 1.0 * speech[a:b]
            carry = x[b - a:].copy()
            print(f"{sc['id']:9s} peak {np.abs(y).max():.2f}  all {db(y):5.1f}  {report}", flush=True)
            w.writeframes((np.clip(y * .355, -1, 1) * 32767).astype("<i2").tobytes())
    log = subprocess.run([ffmpeg(), "-hide_banner", "-i", str(raw), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    gain = -16 - lufs
    subprocess.run([ffmpeg(), "-y", "-loglevel", "error", "-i", str(raw), "-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:attack=4:release=80:level=disabled", "-ar", str(SR), str(BUILD / "mix.wav")], check=True)
    print(f"loudness {lufs:.1f} LUFS, gain {gain:+.1f} dB")


if __name__ == "__main__":
    if sys.argv[1] == "--scene":
        sc = next(s for s in json.loads((BUILD / "timeline.json").read_text(encoding="utf-8"))["scenes"] if s["id"] == sys.argv[2])
        for kind, x in zip(("music", "fx"), scene_audio(sc)):
            np.save(BUILD / f"{sc['id']}.{kind}.npy", x.astype(np.float16))
    else:
        mix()
