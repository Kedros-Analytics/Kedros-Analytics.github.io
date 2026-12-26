"""Draws every figure of the book as SVG (for the PDF) and PNG (for the EPUB)."""
import glob
import math
import os
import sys
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figures")
os.makedirs(OUT, exist_ok=True)

for path in glob.glob(r"C:\Windows\Fonts\LatoWeb-*.ttf"):
    if any(path.endswith(f"-{w}.ttf") for w in ("Regular", "Bold", "Italic")):
        font_manager.fontManager.addfont(path)
FAMILY = next((f.name for f in font_manager.fontManager.ttflist if f.name.startswith("Lato")), "Segoe UI")

DEEP, MID, SOFT, PALE = "#003B2B", "#407C62", "#A9CDBC", "#ECF2F0"
INK, GREY, LINE, NEUTRAL, BAD = "#2D2F31", "#5F646B", "#DDE1E4", "#C2C7CC", "#C8553D"

plt.rcParams.update({
    "font.family": FAMILY, "font.size": 8, "text.color": INK, "axes.labelcolor": GREY,
    "axes.edgecolor": NEUTRAL, "axes.linewidth": 0.6, "xtick.color": GREY, "ytick.color": INK,
    "xtick.major.size": 0, "ytick.major.size": 0, "xtick.labelsize": 7.5, "ytick.labelsize": 8,
    "axes.spines.top": False, "axes.spines.right": False, "svg.fonttype": "path",
    "axes.labelsize": 7.5, "figure.facecolor": "white", "axes.axisbelow": True,
})
W = 4.7  # inches, a little wider than the text column so it scales down slightly
REGISTRY = {}


def figure(name):
    def wrap(fn):
        REGISTRY[name] = fn
        return fn
    return wrap


# ---------------------------------------------------------------- helpers
def canvas(h, w=W):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, title="", body="", fill=PALE, ink=INK, size=8, body_size=7, wrap=None, r=0.05,
        edge="none", align="center"):
    ax.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r, boxstyle=f"round,pad={r}",
                                fc=fill, ec=edge, lw=0.8))
    if wrap:
        body = "\n".join(textwrap.fill(p, wrap) for p in body.split("\n"))
    tx = x + w / 2 if align == "center" else x + 0.1
    nt = title.count("\n") + 1 if title else 0
    nb = body.count("\n") + 1 if body else 0
    lt, lb = size * 1.22 / 72, body_size * 1.25 / 72
    gap = 0.04 if title and body else 0
    top = y + h / 2 + (nt * lt + nb * lb + gap) / 2
    if title:
        ax.text(tx, top - nt * lt / 2, title, ha=align, va="center", fontsize=size, weight="bold", color=ink,
                linespacing=1.1)
    if body:
        ax.text(tx, top - nt * lt - gap - nb * lb / 2, body, ha=align, va="center", fontsize=body_size,
                color=ink, linespacing=1.15)


def arrow(ax, a, b, color=MID, rad=0.0, lw=1.2, style="-|>"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=8, color=color, lw=lw,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0))


def hbars(labels, values, colors, texts, h, left=0.36, xmax=None, note=None, bar=0.56):
    fig = plt.figure(figsize=(W, h))
    bottom = 0.09 if note else 0.03
    ax = fig.add_axes([left, bottom, 0.97 - left, 0.96 - bottom])
    ys = range(len(labels))[::-1]
    ax.barh(list(ys), values, color=colors, height=bar)
    lim = xmax or max(values) * 1.22
    ax.set_xlim(min(0, min(values) * 1.3), lim)
    for y, v, t in zip(ys, values, texts):
        ax.text(max(v, 0) + lim * 0.012, y, t, va="center", fontsize=8)
    ax.set_yticks(list(ys), labels)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_ylim(-0.6, len(labels) - 0.4)
    if note:
        fig.text(0.02, 0.02, note, fontsize=7, color=GREY)
    return fig, ax


# ---------------------------------------------------------------- part one
@figure("opportunity")
def _():
    rows = [("5% more on 13 safe prices", 354, "€354k"), ("Better product mix", 350, "up to €350k"),
            ("Second suppliers", 260, "€260k"), ("Overdue invoices collected", 172, "€172k, once"),
            ("Reshaped roster", 95, "€95k"), ("Better van routes", 57, "€57k")]
    return hbars([r[0] for r in rows], [r[1] for r in rows], [DEEP if r[1] != 172 else SOFT for r in rows],
                 [r[2] for r in rows], 2.1, left=0.35, note="Light bar: a one-time release of cash. All others are per year.")[0]


@figure("decisions")
def _():
    fig, ax = canvas(2.55)
    # stacked trapezoids of a pyramid, text beside them
    levels = [("Strategic", "Informs the parts.\nPeople put them together.", DEEP, "white"),
              ("Tactical", "Supports the whole decision,\nfrom “what happened” to “what to do.”", MID, "white"),
              ("Operational", "Triggers, ranks and automates.\nPeople handle the exceptions.", SOFT, INK)]
    cx, top, hh = 1.15, 2.45, 0.78
    for i, (t, b, c, ink) in enumerate(levels):
        y1, y0 = top - i * (hh + 0.03), top - i * (hh + 0.03) - hh
        half = lambda y: (top + 0.32 - y) * 0.40
        ax.add_patch(Polygon([(cx - half(y1), y1), (cx + half(y1), y1), (cx + half(y0), y0), (cx - half(y0), y0)],
                             fc=c, ec="none"))
        ax.text(cx, (y0 + y1) / 2 - (0.1 if i == 0 else 0), t, ha="center", va="center", weight="bold", color=ink,
                fontsize=7.6 if i == 0 else 8.5)
        ax.plot([cx + half((y0 + y1) / 2) + 0.05, 2.42], [(y0 + y1) / 2] * 2, color=NEUTRAL, lw=0.6)
        ax.text(2.48, (y0 + y1) / 2, b, va="center", fontsize=7.6, linespacing=1.25)
    return fig


@figure("maturity")
def _():
    fig, ax = canvas(2.3)
    steps = [("Descriptive", "What has\nhappened?"), ("Diagnostic", "Why did it\nhappen?"),
             ("Predictive", "What might\nhappen?"), ("Prescriptive", "What should\nwe do?"),
             ("Agentic", "Decide\nand act")]
    cols = ["#C9DCD0", SOFT, "#7FB09A", MID, DEEP]
    w = 0.9
    for i, ((t, b), c) in enumerate(zip(steps, cols)):
        h = 0.72 + i * 0.32
        box(ax, 0.08 + i * (w + 0.02), 0.22, w, h, "", "", fill=c)
        ink = "white" if i > 2 else INK
        ax.text(0.08 + i * (w + 0.02) + w / 2, 0.22 + h - 0.13, t, ha="center", va="center", fontsize=7.6,
                weight="bold", color=ink)
        ax.text(0.08 + i * (w + 0.02) + w / 2, 0.22 + h - 0.4, b, ha="center", va="center", fontsize=7.2, color=ink)
    arrow(ax, (0.1, 0.1), (4.6, 0.1), color=GREY, lw=0.8)
    ax.text(0.1, 1.95, "Business value grows with each stage,\nand each one builds on the one before.", fontsize=7.6,
            color=GREY, va="center")
    return fig


@figure("barriers")
def _():
    rows = [("Reports without focus", "Start from a decision", "Ch. 6"),
            ("Data nobody manages", "Owners, definitions, checks", "Ch. 7"),
            ("Systems that do not talk", "One place for the data", "Ch. 18–19"),
            ("Tools bought, not used", "Training and small successes", "Ch. 23"),
            ("Knowing without doing", "Named owner, dates, a ledger", "Ch. 8, 24")]
    fig, ax = canvas(2.35)
    for i, (a, b, c) in enumerate(rows):
        y = 1.93 - i * 0.45
        box(ax, 0.05, y, 1.6, 0.38, a, fill="#F6E4DF", size=7.6)
        arrow(ax, (1.7, y + 0.19), (1.95, y + 0.19), color=GREY, lw=0.9)
        box(ax, 2.0, y, 1.9, 0.38, b, fill="#DCE9E2", size=7.6)
        ax.text(4.0, y + 0.19, c, va="center", fontsize=7.6, color=GREY)
    return fig


@figure("pillars")
def _():
    fig, ax = canvas(2.5)
    box(ax, 0.05, 1.35, 2.0, 1.05, "People and culture", "Evidence over instinct,\nskills in the house", size=8.4, body_size=7.4)
    box(ax, 2.65, 1.35, 2.0, 1.05, "Data management", "Owners, definitions,\nquality checks", size=8.4, body_size=7.4)
    box(ax, 0.05, 0.1, 2.0, 1.05, "Analytical\nsophistication", "From describing\nto prescribing", size=8.4, body_size=7.4)
    box(ax, 2.65, 0.1, 2.0, 1.05, "Systems and\ndata readiness", "Self-refreshing,\nreusable, AI-ready", size=8.4, body_size=7.4)
    ax.add_patch(Circle((2.35, 1.25), 0.56, fc=DEEP, ec="white", lw=3))
    ax.text(2.35, 1.25, "Business\nvalue", ha="center", va="center", color="white", weight="bold", fontsize=9)
    return fig


# ---------------------------------------------------------------- part two
@figure("loop")
def _():
    fig, ax = canvas(2.95)
    steps = ["1. Decide the\nbusiness goal", "2. Look at the\ndata, honestly", "3. Analyze and\nact", "4. Confirm the\ngain",
             "5. Turn it into\na system"]
    cx, cy, rx, ry = W / 2, 1.45, 1.62, 1.1
    pts = [(cx + rx * math.sin(2 * math.pi * i / 5), cy + ry * math.cos(2 * math.pi * i / 5)) for i in range(5)]
    from matplotlib.patches import Arc
    for i in range(5):
        a0 = 2 * math.pi * i / 5
        # place an arrow on the ellipse half way between two steps
        m = a0 + math.pi / 5
        d = 0.13
        p, q = [(cx + rx * math.sin(t), cy + ry * math.cos(t)) for t in (m - d, m + d)]
        arrow(ax, p, q, color=MID, lw=1.6)
    for i, (x, y) in enumerate(pts):
        box(ax, x - 0.63, y - 0.24, 1.26, 0.48, steps[i], fill=DEEP if i == 0 else PALE,
            ink="white" if i == 0 else INK, size=8)
    ax.text(cx, cy, "Each round leaves\ndata, definitions and trust\nfor the next one", ha="center", va="center",
            fontsize=8, color=GREY, linespacing=1.3)
    return fig


@figure("tree")
def _():
    fig, ax = canvas(3.45)
    branches = [("Cash comes in\nfaster", ["Overdue invoices  (Ch. 15)", "Payment terms  (Ch. 15)", "Fewer disputes  (Ch. 13)"]),
                ("Less cash\ntied up", ["Excess stock  (Ch. 12)", "Safety stock  (Ch. 12)", "Investments  (Ch. 16)"]),
                ("More profit\nper sale", ["Prices, discounts  (Ch. 11)", "Product mix  (Ch. 10)",
                                          "Capacity, routes  (Ch. 14)"])]
    box(ax, 0.03, 1.47, 0.85, 0.5, "More\ncash", fill=DEEP, ink="white", size=9)
    for i, (b, leaves) in enumerate(branches):
        cy = 2.87 - i * 1.15
        box(ax, 1.25, cy - 0.25, 1.12, 0.5, b, fill=SOFT, size=8)
        ax.plot([0.88, 1.06, 1.06, 1.25], [1.72, 1.72, cy, cy], color=NEUTRAL, lw=1, solid_joinstyle="round")
        for j, l in enumerate(leaves):
            y = cy + 0.35 - j * 0.35
            ax.plot([2.37, 2.55, 2.55, 2.75], [cy, cy, y, y], color=NEUTRAL, lw=1)
            box(ax, 2.75, y - 0.145, 1.9, 0.29, "", l, body_size=7.6)
    return fig


@figure("ranking")
def _():
    # value, data, freedom, speed (1-5): example scores
    c = [("Chase overdue invoices", 3, 5, 5, 5), ("Call customers going quiet", 4, 5, 5, 3), ("Shape the roster", 3, 4, 4, 4),
         ("Review unusual expenses", 2, 5, 5, 4), ("Raise prices on safe products", 5, 3, 3, 3),
         ("Recalculate reorder levels", 4, 3, 4, 2), ("Choose a new depot", 3, 3, 1, 1)]
    rows = sorted(((n, a * b * d * e, f"{a}×{b}×{d}×{e}") for n, a, b, d, e in c), key=lambda r: -r[1])
    return hbars([r[0] for r in rows], [r[1] for r in rows], [DEEP if i < 2 else SOFT for i in range(len(rows))],
                 [f"{r[1]}   ({r[2]})" for r in rows], 2.4, left=0.38, xmax=510,
                 note="Score = value × data × freedom to act × speed of proof, each from 1 to 5.")[0]


@figure("signal")
def _():
    v = [52, 47, 55, 50, 44, 53, 49, 56, 46, 51, 48, 66]
    x = list(range(1, 13))
    fig, axs = plt.subplots(1, 2, figsize=(W, 1.95), sharey=True)
    fig.subplots_adjust(left=0.03, right=0.985, top=0.86, bottom=0.12, wspace=0.07)
    for k, ax in enumerate(axs):
        ax.set_ylim(34, 72)
        ax.set_yticks([])
        ax.set_xticks([1, 12], ["Week 1", "Week 12"])
        for tick, ha in zip(ax.get_xticklabels(), ("left", "right")):
            tick.set_ha(ha)
        ax.spines["left"].set_visible(False)
        ax.set_xlim(0.4, 12.8)
        if k:
            ax.axhspan(38, 62, color=PALE, lw=0)
            ax.axhline(50, color=NEUTRAL, lw=0.8)
            ax.text(0.6, 62.7, "upper limit", fontsize=6.8, color=GREY)
            ax.text(0.6, 35.2, "lower limit", fontsize=6.8, color=GREY)
        ax.plot(x, v, color=MID, lw=1.4)
        ax.scatter(x[:-1], v[:-1], s=13, color=MID, zorder=3)
        ax.scatter([12], [66], s=30 if k else 13, color=BAD if k else MID, zorder=4)
    axs[0].set_title("Without limits: twelve explanations", fontsize=8, weight="bold", loc="left", color=INK)
    axs[1].set_title("With limits: one signal", fontsize=8, weight="bold", loc="left", color=INK)
    axs[1].text(11.5, 67.5, "Something changed", ha="right", fontsize=7.4, va="center")
    return fig


# ---------------------------------------------------------------- part three
@figure("segments")
def _():
    rows = [("Champions", 352.8), ("At Risk", 556.9), ("Need Attention", 421.2), ("Can’t Lose Them", 134.8)]
    return hbars([r[0] for r in rows], [r[1] for r in rows], [NEUTRAL, DEEP, DEEP, DEEP],
                 [f"${r[1]:.0f}k" for r in rows], 1.55, left=0.26, note="Dark bars: the 251 customers who have gone quiet.")[0]


@figure("churn")
def _():
    fig, ax = canvas(1.25)
    x0, w, y, h = 0.05, 4.6, 0.45, 0.36
    a, b = 0.23, 0.36
    ax.barh([y + h / 2], [w * a], left=x0, height=h, color=DEEP)
    ax.barh([y + h / 2], [w * (b - a) - 0.03], left=x0 + w * a + 0.03, height=h, color=MID)
    ax.barh([y + h / 2], [w * (1 - b) - 0.03], left=x0 + w * b + 0.03, height=h, color="#E3E6E8")
    ax.set_xlim(0, W)
    ax.set_ylim(0, 1.25)
    ax.text(x0, 1.0, "Top 10: 23%\n€430k", va="center", fontsize=8)
    ax.text(x0 + w * a + 0.03, 1.0, "Next 10: 13%\n€233k", va="center", fontsize=8)
    ax.text(x0 + w * b + 0.35, 1.0, "The other 265 customers: 64%\n€1.18m", va="center", fontsize=8)
    ax.text(x0, 0.24, "All revenue at risk: €1.84 million from 285 customers", fontsize=7.4, color=GREY, va="center")
    return fig


@figure("products")
def _():
    names = ["Backpack", "Chew toy", "Bird feeder", "Tent"]
    rev = [978, 759, 550, 394]
    prof = [35.2, -5.1, -30.7, -60.9]
    fig = plt.figure(figsize=(W, 1.95))
    a = fig.add_axes([0.17, 0.05, 0.36, 0.78])
    b = fig.add_axes([0.60, 0.05, 0.38, 0.78])
    ys = [3, 2, 1, 0]
    a.barh(ys, rev, color=NEUTRAL, height=0.56)
    for y, r in zip(ys, rev):
        a.text(r + 15, y, f"€{r}k", va="center")
    a.set_xlim(0, 1290)
    a.set_yticks(ys, names)
    b.barh(ys, prof, color=[DEEP if p > 0 else BAD for p in prof], height=0.56)
    b.axvline(0, color=GREY, lw=0.7)
    for y, p in zip(ys, prof):
        t = f"+€{p:.0f}k" if p > 0 else f"−€{abs(p):.0f}k"
        b.text(p + 2.5 if p > 0 else 2.5, y, t, va="center", ha="left")
    b.set_xlim(-66, 66)
    b.set_yticks([])
    for ax, t in ((a, "Revenue"), (b, "Profit after all costs")):
        ax.set_xticks([])
        ax.spines["bottom"].set_visible(False)
        ax.set_title(t, fontsize=8, weight="bold", loc="left")
    b.spines["left"].set_visible(False)
    return fig


@figure("breakeven")
def _():
    fig = plt.figure(figsize=(W, 2.5))
    ax = fig.add_axes([0.105, 0.16, 0.70, 0.78])
    for m, c in ((0.60, SOFT), (0.40, MID), (0.25, DEEP)):
        ds = [i / 1000 for i in range(0, 301)]
        pts = [(d * 100, (m / (m - d) - 1) * 100) for d in ds if m - d > 0.0001 and (m / (m - d) - 1) <= 4.0001]
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c, lw=2)
        for d in (0.10, 0.20):
            v = (m / (m - d) - 1) * 100
            if d == 0.20:
                ax.scatter([20], [v], color=c, s=22, zorder=4, clip_on=False)
                ax.text(20.8 if m != 0.25 else 20.8, v - (3 if m != .25 else 5), f"+{v:.0f}%", fontsize=8, va="center" if m == .25 else "top")
    ax.set_ylim(0, 400)
    ax.set_xlim(0, 30)
    ax.set_xticks([0, 10, 20, 30], ["0", "10%", "20%", "30%"])
    ax.set_yticks([0, 100, 200, 300, 400], ["0", "+100%", "+200%", "+300%", "+400%"], fontsize=7.5, color=GREY)
    ax.grid(axis="y", color=LINE, lw=0.6)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Discount")
    ax.text(30.6, (0.6 / 0.3 - 1) * 100, "60% margin", fontsize=8, va="center")
    ax.text(30.6, 300, "40% margin", fontsize=8, va="center")
    ax.text(18.6, 340, "25% margin", fontsize=8, va="center", ha="right")
    return fig


@figure("forecast")
def _():
    return hbars(["Moving average for all", "Holt-Winters for all", "Best method per product"], [36.8, 32.3, 26.3],
                 [NEUTRAL, NEUTRAL, DEEP], ["36.8%", "32.3%", "26.3%"], 1.15, left=0.34)[0]


@figure("abc")
def _():
    fig, ax = canvas(1.55)
    cols = [DEEP, MID, SOFT]
    for y, lab, vals in ((1.0, "Products", [49.5, 24.2, 26.3]), (0.42, "Value", [79.9, 15.1, 5.0])):
        ax.text(0.05, y + 0.18, lab, va="center", fontsize=8.4, weight="bold")
        x = 0.78
        for k, v in enumerate(vals):
            w = v / 100 * 3.8
            ax.barh([y + 0.18], [w - 0.025], left=x, height=0.36, color=cols[k])
            ink = "white" if k < 2 else INK
            lab2 = f"{'ABC'[k]}  {v:.0f}%" if w > 0.4 else ""
            ax.text(x + w / 2, y + 0.18, lab2, ha="center", va="center", color=ink, fontsize=8, weight="bold")
            if not lab2:
                ax.text(x + w / 2, y - 0.12, "C  5%", ha="center", va="center", fontsize=8)
            x += w
    ax.set_xlim(0, W)
    ax.set_ylim(0, 1.55)
    ax.text(0.78, 0.12, "A: tight control     B: normal     C: a simple rule", fontsize=7.4, color=GREY, va="center")
    return fig


@figure("workingcapital")
def _():
    fig = plt.figure(figsize=(W, 1.75))
    ax = fig.add_axes([0.32, 0.03, 0.66, 0.94])
    vals = [99.0, -89.4, 9.6]
    cols = [DEEP, BAD, NEUTRAL]
    ys = [2, 1, 0]
    ax.barh(ys, vals, color=cols, height=0.54)
    ax.axvline(0, color=GREY, lw=0.7)
    ax.set_xlim(-100, 178)
    ax.text(102, 2, "$99m too much", va="center")
    ax.text(3, 1, "$89m too little", va="center")
    ax.text(12.5, 0, "only $10m off", va="center")
    ax.set_yticks(ys, ["57 units hold\ntoo much", "63 units hold\ntoo little", "What the total\nshows"])
    ax.set_xticks([])
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.set_ylim(-0.5, 2.5)
    return fig


@figure("pareto")
def _():
    rows = [("Stockouts", 784), ("Carrier delays", 772), ("Customs", 374), ("Damage", 290), ("Six other causes", 560)]
    return hbars([r[0] for r in rows], [r[1] for r in rows], [DEEP] * 4 + [NEUTRAL],
                 [f"€{r[1]}k" for r in rows], 1.75, left=0.26, note="Four causes make up 80% of €2.78 million.")[0]


def erlang_wait(lam, s, c):
    """Average wait in seconds for lam arrivals per hour, service time s seconds, c servers."""
    a = lam * s / 3600
    rho = a / c
    top = a ** c / math.factorial(c) / (1 - rho)
    p = top / (sum(a ** k / math.factorial(k) for k in range(c)) + top)
    return p * s / (c - a), rho


@figure("queue")
def _():
    fig = plt.figure(figsize=(W, 2.35))
    ax = fig.add_axes([0.10, 0.18, 0.87, 0.76])
    S = 157.5  # the text rounds this to 157 seconds
    print("queue at 64.4/h:", erlang_wait(64.4, S, 3))
    pts = [erlang_wait(l / 10, S, 3) for l in range(200, 660)]
    pts = [(r * 100, w / 60) for w, r in pts if w / 60 < 16.5]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=MID, lw=2)
    for lam, dx, ha, lab in ((0.75 * 3 * 3600 / S, -1.5, "right", "75% busy"), (64.4, -1.5, "right", "Saturday noon: 94% busy")):
        w, r = erlang_wait(lam, S, 3)
        ax.scatter([r * 100], [w / 60], color=DEEP, s=28, zorder=4)
        ax.text(r * 100 + dx, w / 60 + (0.9 if lam < 60 else 0), f"{lab},\n{w / 60:.0f} minutes" if lam > 60 else f"{lab}, {w / 60:.1f} minutes",
                ha=ha, va="center", fontsize=8)
    ax.set_xlim(30, 98)
    ax.set_ylim(0, 16)
    ax.set_xticks([30, 50, 70, 90], ["30%", "50%", "70%", "90%"])
    ax.set_yticks([0, 5, 10, 15], ["0", "5", "10", "15"], color=GREY, fontsize=7.5)
    ax.grid(axis="y", color=LINE, lw=0.6)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Share of time the staff are busy")
    ax.text(30, 15.2, "Average wait, minutes", fontsize=7.5, color=GREY, va="center",
            bbox=dict(fc="white", ec="none", pad=1.5))
    return fig


@figure("staffing")
def _():
    names = ["Current roster", "70% served\nin 5 minutes", "80%", "90%", "95%"]
    wages, lost = [2618, 2744, 2884, 3206, 3444], [2405, 579, 308, 80, 32]
    fig = plt.figure(figsize=(W, 2.2))
    ax = fig.add_axes([0.25, 0.03, 0.73, 0.83])
    ys = [4, 3, 2, 1, 0]
    ax.barh(ys, wages, color=SOFT, height=0.58)
    ax.barh(ys, [max(l - 22, 8) for l in lost], left=[w + 22 for w in wages], color=BAD, height=0.58)
    for y, w, l in zip(ys, wages, lost):
        best = y == 2
        ax.text(w + l + 60, y, f"€{w + l:,}" + ("  lowest" if best else ""), va="center", weight="bold" if best else "normal")
    ax.set_xlim(0, 5800)
    ax.set_yticks(ys, names)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    fig.patches.extend([plt.Rectangle((0.25, 0.915), 0.022, 0.045, fc=SOFT, transform=fig.transFigure),
                        plt.Rectangle((0.42, 0.915), 0.022, 0.045, fc=BAD, transform=fig.transFigure)])
    fig.text(0.28, 0.937, "Wages", va="center", fontsize=7.6)
    fig.text(0.45, 0.937, "Lost contribution, per week", va="center", fontsize=7.6)
    return fig


@figure("cash")
def _():
    fig, ax = canvas(1.5)
    box(ax, 0.05, 0.1, 2.2, 1.3, "", "", fill=PALE)
    box(ax, 2.45, 0.1, 2.2, 1.3, "", "", fill="#F6E4DF")
    ax.text(1.15, 1.17, "The spreadsheet says", ha="center", va="center", fontsize=8, color=GREY)
    ax.text(1.15, 0.8, "€26,300", ha="center", va="center", fontsize=19, weight="bold", color=DEEP)
    ax.text(1.15, 0.38, "in the bank after 90 days", ha="center", va="center", fontsize=8)
    ax.text(3.55, 1.17, "The simulation adds", ha="center", va="center", fontsize=8, color=GREY)
    ax.text(3.55, 0.8, "1 in 4", ha="center", va="center", fontsize=19, weight="bold", color=BAD)
    ax.text(3.55, 0.38, "chance of going below zero\non the way there", ha="center", va="center", fontsize=8)
    return fig


@figure("receivables")
def _():
    v = [70.303, 27.400, 23.398]
    total = 172.403
    five = 0.84 * total
    rows = [("Largest late payer", v[0], DEEP), ("Second", v[1], DEEP), ("Third", v[2], DEEP),
            ("Fourth and fifth together", five - sum(v), SOFT), ("All others", total - five, NEUTRAL)]
    return hbars([r[0] for r in rows], [r[1] for r in rows], [r[2] for r in rows],
                 [f"€{r[1]:.0f}k   {r[1] / total * 100:.0f}%" for r in rows], 1.7, left=0.35, xmax=92)[0]


@figure("threshold")
def _():
    fig = plt.figure(figsize=(W, 1.95))
    ax = fig.add_axes([0.02, 0.24, 0.96, 0.72])
    v = [85, 72, 115, 53]
    ax.bar(range(4), v, color=[NEUTRAL, NEUTRAL, BAD, NEUTRAL], width=0.62)
    for i, t in enumerate(v):
        ax.text(i, t + 2.5, str(t), ha="center", weight="bold" if i == 2 else "normal")
    ax.axvline(2.5, color=INK, lw=0.9, ls=(0, (3, 2)), ymax=0.93)
    ax.text(2.56, 122, "Second signature\nneeded from here", fontsize=7.4, va="center")
    ax.set_xticks(range(4), ["€4,250–4,500", "€4,500–4,750", "€4,750–5,000", "€5,000–5,250"], fontsize=7.6)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_ylim(0, 136)
    ax.set_xlabel("Amount of the payment")
    return fig


@figure("capital")
def _():
    fig = plt.figure(figsize=(W, 1.5))
    ax = fig.add_axes([0.33, 0.03, 0.65, 0.94])
    v = [1.30, -2.31, -1.01]
    ys = [2, 1, 0]
    ax.barh(ys, v, color=[DEEP, BAD, NEUTRAL], height=0.54)
    ax.axvline(0, color=GREY, lw=0.7)
    ax.set_xlim(-2.4, 2.4)
    for y, x, t in zip(ys, (1.36, 0.06, 0.06), ("+$1.30m", "−$2.31m", "−$1.01m")):
        ax.text(x, y, t, va="center")
    ax.set_yticks(ys, ["The eleven that\nadd value", "The other nine", "All twenty\ntogether"])
    ax.set_xticks([])
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.set_ylim(-0.5, 2.5)
    return fig


@figure("chain")
def _():
    fig, ax = canvas(1.95)
    s = [("Supplier\nis late", DEEP), ("Product\nruns out", "#255A4A"), ("Order is\nincomplete", MID),
         ("Invoice is\ndisputed", "#7FB09A"), ("Payment\nis late", SOFT), ("Cash\nis low", BAD)]
    w = 1.36
    pos = [(0.05 + i * 1.62, 1.15) for i in range(3)] + [(0.05 + i * 1.62, 0.25) for i in range(3)]
    for i, ((t, c), (x, y)) in enumerate(zip(s, pos)):
        box(ax, x, y, w, 0.55, t, fill=c, ink=INK if i in (3, 4) else "white", size=8.2)
        if i in (0, 1, 3, 4):
            arrow(ax, (x + w + 0.02, y + 0.275), (x + 1.6, y + 0.275), color=GREY, lw=1.1)
    ax.plot([4.0, 4.0, 0.73, 0.73], [1.14, 0.97, 0.97, 0.91], color=GREY, lw=1.1)
    arrow(ax, (0.73, 0.93), (0.73, 0.81), color=GREY, lw=1.1)
    ax.text(0.05, 1.83, "Where it starts", fontsize=7.4, color=GREY, va="center")
    ax.text(4.65, 0.12, "Where you notice", fontsize=7.4, color=GREY, va="center", ha="right")
    return fig


# ---------------------------------------------------------------- part four
@figure("stages")
def _():
    fig, ax = canvas(2.3)
    st = [("1", "Orderly files", "Raw exports, one page\nof definitions"), ("2", "Scripted\npreparation", "Checks run the same\nway every time"),
          ("3", "Small\nwarehouse", "Data arrives and is\nchecked every night"), ("4", "Shared\ndefinitions", "One meaning for\nreports and AI"),
          ("5", "AI-powered\ndecisions", "Questions answered,\nsimple ones acted on")]
    cols = ["#C9DCD0", SOFT, "#7FB09A", MID, DEEP]
    for i, ((n, t, b), c) in enumerate(zip(st, cols)):
        y = 1.86 - i * 0.44
        x = 0.05 + i * 0.2
        ink = "white" if i > 2 else INK
        box(ax, x, y, 1.72, 0.4, t.replace("\n", " "), fill=c, ink=ink, size=8)
        ax.text(x + 1.84, y + 0.2, b.replace("\n", " "), va="center", fontsize=7.3)
    return fig


@figure("warehouse")
def _():
    fig, ax = canvas(2.55)
    for i, s in enumerate(["ERP and accounts", "Till or webshop", "Delivery portal", "Spreadsheets"]):
        box(ax, 0.03, 1.98 - i * 0.42, 1.08, 0.35, "", s, fill="#EEF0F1", body_size=7.4)
        ax.plot([1.11, 1.2], [2.155 - i * 0.42] * 2, color=NEUTRAL, lw=1)
    ax.plot([1.2, 1.2], [2.155, 0.895], color=NEUTRAL, lw=1)
    arrow(ax, (1.2, 1.525), (1.36, 1.525), color=GREY)
    rooms = [("As it\narrived", "bronze", "#C9DCD0", INK), ("Cleaned and\nconnected", "silver", "#7FB09A", INK),
             ("Arranged for\nquestions", "gold", DEEP, "white")]
    for i, (t, b, c, ink) in enumerate(rooms):
        x = 1.38 + i * 0.83
        box(ax, x, 0.72, 0.76, 1.61, t, b, fill=c, ink=ink, size=7, body_size=7)
    arrow(ax, (3.82, 1.525), (3.96, 1.525), color=GREY)
    for i, s in enumerate(["Reports", "Analyses", "AI"]):
        box(ax, 3.98, 1.86 - i * 0.5, 0.68, 0.42, "", s, fill="#EEF0F1", body_size=7.6)
    box(ax, 1.38, 0.12, 2.42, 0.42, "", "Checks every night. Rejected rows go to their owner.", fill="#F6E4DF", body_size=7)
    ax.text(2.59, 2.46, "The warehouse", ha="center", va="center", fontsize=8, weight="bold")
    return fig


@figure("reuse")
def _():
    tables = ["Customers", "Products", "Suppliers", "Orders", "Deliveries", "Invoices", "Payments", "Stock"]
    use = [("Delivery scorecard", "Products Customers Orders Deliveries"), ("Collections list", "Customers Invoices Payments"),
           ("Customers leaving", "Customers Orders"), ("Reorder levels", "Products Suppliers Orders Stock"),
           ("Late deliveries and\nlost customers", "Customers Orders Deliveries")]
    fig, ax = canvas(2.55)
    x0, dx, y0, dy = 1.72, 0.39, 1.72, 0.33
    seen = set()
    for j, t in enumerate(tables):
        ax.text(x0 + j * dx - 0.05, 1.93, t, rotation=45, ha="left", va="bottom", fontsize=7.4)
    for i, (n, u) in enumerate(use):
        y = y0 - i * dy
        ax.text(0.05, y, n, va="center", fontsize=7.8)
        ax.plot([x0 - 0.14, x0 + 7 * dx + 0.14], [y - dy / 2] * 2, color=LINE, lw=0.6)
        for j, t in enumerate(tables):
            if t in u.split():
                new = t not in seen
                ax.add_patch(Circle((x0 + j * dx, y), 0.08, fc=DEEP if new else "white", ec=DEEP, lw=1.3))
        seen |= set(u.split())
    ax.add_patch(Circle((0.13, 0.08), 0.055, fc=DEEP, ec=DEEP, lw=1))
    ax.text(0.24, 0.09, "table added for this decision", fontsize=7.4, va="center")
    ax.add_patch(Circle((2.03, 0.09), 0.055, fc="white", ec=DEEP, lw=1))
    ax.text(2.14, 0.09, "table already there", fontsize=7.4, va="center")
    return fig


@figure("semantic")
def _():
    fig, ax = canvas(2.7)
    box(ax, 0.75, 2.2, 3.2, 0.42, "“How many active customers do we have?”", fill=DEEP, ink="white", size=8.2)
    ax.text(1.12, 2.04, "Without a semantic layer", ha="center", va="center", fontsize=7.8, weight="bold")
    ax.text(3.58, 2.04, "With one", ha="center", va="center", fontsize=7.8, weight="bold")
    L = [("Sees a column STAT\nwith 1, 3 and 7", "#EEF0F1", INK), ("Picks the most plausible\nmeaning", "#EEF0F1", INK),
         ("A fluent answer.\nPerhaps a wrong one.", "#F6E4DF", INK)]
    R = [("Looks up “active customer”", "#DCE9E2", INK), ("Paid order in 365 days,\nreturns excluded", "#DCE9E2", INK),
         ("The same answer as\nthe monthly report", SOFT, INK)]
    for k, (x, col) in enumerate(((0.05, L), (2.5, R))):
        for i, (t, c, ink) in enumerate(col):
            y = 1.4 - i * 0.65
            box(ax, x, y, 2.15, 0.48, "", t, fill=c, ink=ink, body_size=7.8)
            if i < 2:
                arrow(ax, (x + 1.075, y - 0.01), (x + 1.075, y - 0.16), color=GREY, lw=1)
    return fig


@figure("engine")
def _():
    fig, ax = canvas(2.75)
    parts = [("Memory", "The warehouse"), ("Language", "Shared definitions"), ("Reasoning", "Forecasts, limits,\nrankings")]
    for i, (t, b) in enumerate(parts):
        box(ax, 0.05 + i * 1.62, 1.95, 1.36, 0.66, t, b, fill=[DEEP, "#255A4A", MID][i], ink="white", size=8.6, body_size=7.4)
    arrow(ax, (1.43, 2.28), (1.65, 2.28), color=GREY)
    arrow(ax, (3.05, 2.28), (3.27, 2.28), color=GREY)
    box(ax, 3.29, 1.0, 1.36, 0.66, "Conversation", "Questions in\nplain words", fill=SOFT, size=8.6, body_size=7.4)
    box(ax, 1.67, 1.0, 1.36, 0.66, "Action", "Lists, alerts, agents", fill=SOFT, size=8.6, body_size=7.4)
    box(ax, 0.05, 1.0, 1.36, 0.66, "Feedback", "What was done,\nwhat happened", fill="#F6E4DF", size=8.6, body_size=7.4)
    arrow(ax, (3.97, 1.94), (3.97, 1.68), color=GREY)
    arrow(ax, (3.27, 1.33), (3.05, 1.33), color=GREY)
    arrow(ax, (1.65, 1.33), (1.43, 1.33), color=GREY)
    arrow(ax, (0.73, 1.68), (0.73, 1.93), color=BAD, lw=1.8)
    box(ax, 0.05, 0.12, 4.6, 0.6, "People", "set the goals and limits, decide what matters, handle the exceptions", fill=PALE,
        size=8.6, body_size=7.6)
    return fig


@figure("autonomy")
def _():
    fig, ax = canvas(2.2)
    lv = [("1", "Inform", "Shows the facts", "Investments, hiring"), ("2", "Recommend", "Proposes, with a reason", "Win-back calls, prices"),
          ("3", "Act after approval", "Prepares; a person confirms", "Reorder of A products"),
          ("4", "Act and report", "Acts within limits, can be undone", "Reorder of C products"),
          ("5", "Act alone", "Reviewed from time to time", "Payment reminders")]
    cols = ["#C9DCD0", SOFT, "#7FB09A", MID, DEEP]
    ax.text(1.62, 2.11, "What it does", fontsize=7.4, color=GREY, va="center")
    ax.text(3.45, 2.11, "Example", fontsize=7.4, color=GREY, va="center")
    for i, (n, t, b, e) in enumerate(lv):
        y = 1.64 - i * 0.4
        box(ax, 0.05, y, 1.45, 0.35, f"{n}. {t}", fill=cols[i], ink="white" if i > 2 else INK, size=7.8)
        ax.text(1.62, y + 0.175, b, fontsize=7.5, va="center")
        ax.text(3.45, y + 0.175, e, fontsize=7.5, va="center")
    return fig


def economics():
    """Cumulative days of work after each month: by hand, and with a shared system."""
    hand, system, th, ts = [], [], 0.0, 30.0
    for m in range(1, 37):
        n = (m - 1) // 3 + 1
        if (m - 1) % 3 == 0:
            th += 10
            ts += 5
        th += 1.5 * n
        ts += 3 + 0.1 * n
        hand.append(th)
        system.append(ts)
    return hand, system


@figure("economics")
def _():
    hand, system = economics()
    assert next(i + 1 for i in range(36) if hand[i] > system[i]) == 13, "text says month 13"
    assert round(hand[-1]) == 471 and round(system[-1]) == 221, (hand[-1], system[-1])
    fig = plt.figure(figsize=(W, 2.4))
    ax = fig.add_axes([0.085, 0.15, 0.70, 0.79])
    m = list(range(0, 37))
    ax.plot(m, [0] + hand, color=BAD, lw=2)
    ax.plot(m, [30] + system, color=DEEP, lw=2)
    ax.scatter([36, 36], [hand[-1], system[-1]], color=[BAD, DEEP], s=22, zorder=4)
    ax.text(37, hand[-1], "By hand:\n471 days", va="center")
    ax.text(37, system[-1], "Shared system:\n221 days", va="center")
    ax.annotate("Lines cross\nafter 13 months", (13, 98), (4.2, 205), fontsize=7.6, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.7))
    ax.set_xlim(0, 36.4)
    ax.set_ylim(0, 500)
    ax.set_xticks([0, 12, 24, 36], ["Start", "1 year", "2 years", "3 years"])
    ax.set_yticks([0, 100, 200, 300, 400, 500], ["0", "100", "200", "300", "400", "500"], color=GREY, fontsize=7.5)
    ax.grid(axis="y", color=LINE, lw=0.6)
    ax.spines["left"].set_visible(False)
    return fig


# ---------------------------------------------------------------- part five
@figure("rhythm")
def _():
    fig, ax = canvas(2.2)
    rows = [("Daily", "Exceptions only", "Calls, orders, fixes"), ("Weekly", "One page, fifteen minutes", "Who does what by when"),
            ("Monthly", "Forecast, roster, cash, budget", "A few decisions, each on a page"),
            ("Quarterly", "The ledger and the settings", "The next one or two decisions")]
    cols = [SOFT, "#7FB09A", MID, DEEP]
    ax.text(1.2, 2.1, "What it looks at", fontsize=7.4, color=GREY, va="center")
    ax.text(3.02, 2.1, "What must come out", fontsize=7.4, color=GREY, va="center")
    for i, (a, b, c) in enumerate(rows):
        y = 1.55 - i * 0.49
        box(ax, 0.05, y, 1.02, 0.43, a, fill=cols[i], ink="white" if i > 1 else INK, size=8.4)
        ax.text(1.2, y + 0.215, b, fontsize=7.5, va="center")
        ax.text(3.02, y + 0.215, c, fontsize=7.5, va="center")
    return fig


@figure("hundred")
def _():
    fig, ax = canvas(1.75)
    ph = [("Choose", 0, 15, "One page with\na decision"), ("Look", 15, 35, "A clean file and\na process to fix"),
          ("Analyze", 35, 50, "“I should do\nthis first”"), ("Act", 50, 80, "Four weeks\nof change"),
          ("Confirm", 80, 100, "A number in\nthe ledger")]
    cols = ["#C9DCD0", SOFT, "#7FB09A", MID, DEEP]
    s = 4.6 / 100
    for i, (t, a, b, o) in enumerate(ph):
        x = 0.05 + a * s
        w = (b - a) * s
        box(ax, x, 0.95, w - 0.03, 0.5, t, fill=cols[i], ink="white" if i > 2 else INK, size=8)
        ax.text(x + w - 0.03, 1.58, f"day {b}", ha="right", va="center", fontsize=7, color=GREY)
        yy = 0.68 if i % 2 == 0 else 0.28
        cx = x + w / 2
        ax.plot([cx, cx], [0.93, yy + 0.15], color=NEUTRAL, lw=0.8)
        ax.text(cx if i not in (0,) else 0.05, yy, o, ha="center" if i else "left", va="center", fontsize=7.4, linespacing=1.15)
    return fig


if __name__ == "__main__":
    only = sys.argv[1:]
    for name, fn in REGISTRY.items():
        if only and name not in only:
            continue
        fig = fn()
        fig.savefig(os.path.join(OUT, f"{name}.svg"))
        fig.savefig(os.path.join(OUT, f"{name}.png"), dpi=230)
        plt.close(fig)
    print(len(REGISTRY), "figures; font:", FAMILY)
