"""Figures for An exponential dimension gap in exact quantum simulation under partial independence.

Run with Python 3.10+, NumPy and Matplotlib in the source directory.
No network calls. All observations illustrated are theoretical.
"""

import os

for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"
import json
import numpy as np
from math import sqrt, log10, comb
from pathlib import Path
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
from matplotlib.ticker import PercentFormatter

D = Path(__file__).resolve().parent
O = D / "batch_art"
O.mkdir(exist_ok=True)
ink, slate, grey = "#102d48", "#48647b", "#d6e0e6"
sea, mint, grass = "#007469", "#e0f3ef", "#62c1ad"
rust, peach, yellow = "#b4471a", "#ffe8d9", "#f4b14a"
blue, sky, paper = "#2756a2", "#e7effe", "#ffffff"
mpl.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 11.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.edgecolor": grey,
        "text.color": ink,
        "axes.titlecolor": ink,
        "axes.titleweight": "bold",
        "axes.titlesize": 14,
        "axes.titlelocation": "left",
        "axes.titlepad": 10,
        "axes.labelcolor": slate,
        "xtick.color": slate,
        "ytick.color": slate,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "xtick.major.pad": 5,
        "ytick.major.pad": 6,
        "legend.frameon": False,
    }
)


def finish(fig, name):
    fig.savefig(O / (name + ".png"), dpi=184, pad_inches=0.10, bbox_inches="tight")
    plt.close(fig)


def pad(h=3, w=10):
    f, a = plt.subplots(figsize=(w, h))
    a.set(xlim=(0, w), ylim=(0, h))
    a.set_aspect("equal")
    a.axis("off")
    return f, a


def label(a, x, y, t, size=12, c=ink, ha="center", bold=False, **kwargs):
    a.text(
        x,
        y,
        t,
        fontsize=size,
        color=c,
        ha=ha,
        va="center",
        fontweight="bold" if bold else "normal",
        **kwargs,
    )


def dot(a, p, c=ink, r=0.103, face=paper):
    a.add_patch(Circle(p, r, facecolor=face, edgecolor=c, lw=2, zorder=4))


def line(a, p, q, c=ink, lw=1.8, **kw):
    a.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=lw, solid_capstyle="round", **kw)


def box(a, x, y, w, h, c, edge="none", radius=0.07):
    a.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0,rounding_size=" + str(radius),
            lw=1.1,
            facecolor=c,
            edgecolor=edge,
        )
    )


def data(stem):
    return json.loads((D / ("Batch-" + stem + ".json")).read_text(encoding="utf-8"))


def cover():
    f, a = pad(5.25, 13.4)
    f.patch.set_facecolor(ink)
    box(a, 0.02, 0.02, 13.36, 5.21, ink)
    # A 32 by 32 array of settings, grouped by how much is observable.
    k = np.arange(1024)
    xs = 0.51 + 0.127 * (k % 32)
    ys = 4.55 - 0.127 * (k // 32)
    for ids, c in [
        (k < 512, "#72dfcf"),
        ((k >= 512) & (k < 947), "#95bdee"),
        (k >= 947, "#4c667e"),
    ]:
        a.scatter(xs[ids], ys[ids], s=14, c=c, linewidths=0)
    a.scatter(
        [xs[947]],
        [ys[947]],
        s=61,
        marker="s",
        facecolors=yellow,
        edgecolors=ink,
        linewidths=0.8,
    )
    label(
        a,
        5.10,
        4.50,
        "FINITEWITNESS-AI     /     QUANTUM INFORMATION     /     80",
        10.2,
        "#94d8d2",
        "left",
        True,
    )
    label(a, 5.07, 3.80, "Matching any 947 bits", 25, paper, "left", True)
    label(a, 5.07, 3.18, "can hide a cost gap of", 25, paper, "left", True)
    label(a, 5.05, 2.36, r"$> 4.65\,\times\,10^{22}$", 38, "#ffca81", "left", True)
    label(
        a,
        5.10,
        1.55,
        "In each device any 512 of 1,024 bits are fair and independent.",
        11.7,
        paper,
        "left",
    )
    label(
        a,
        5.10,
        1.19,
        "The two laws first differ on a joint record of 948 bits.",
        11.7,
        paper,
        "left",
    )
    label(
        a,
        5.10,
        0.60,
        "EXACT DIMENSION    /    UNIFORM ENVIRONMENTS    /    THEORY",
        10.0,
        "#adbed0",
        "left",
        True,
    )
    finish(f, "cover")


def levels():
    f, a = pad(2.65, 10.6)
    for x, t in [
        (0.27, "Word"),
        (2.04, "Count"),
        (3.58, "Dimensions"),
        (6.1, "Uniform levels"),
    ]:
        label(a, x, 2.35, t, 13, slate, "left", True)
    for k, (words, sub, w, c) in enumerate(
        [("00", "3 × 3", 9, sea), ("01, 10", "3 × 2", 6, blue), ("11", "2 × 2", 4, rust)]
    ):
        y = 1.77 - 0.65 * k
        label(a, 0.27, y, words, 14, ink, "left", True)
        label(a, 2.38, y, str(k), 14, ink)
        label(a, 4.14, y, sub, 14, ink)
        for j in range(w):
            box(a, 6.11 + j * 0.41, y - 0.177, 0.34, 0.354, c, radius=0.022)
        label(a, 10.22, y, str(w), 15, c, bold=True)
    finish(f, "levels")


def law():
    f, axs = plt.subplots(1, 2, figsize=(10.1, 2.86), gridspec_kw={"width_ratios": [1.45, 1]})
    f.subplots_adjust(wspace=0.32)
    for a in axs:
        a.grid(axis="y", color=grey, linewidth=0.85)
        a.set_axisbelow(True)
    a, b = axs
    x = np.linspace(0, 1, 1600)
    y = (1 - np.sqrt(x * (2 - x))) / 2
    a.set_title("Excess bits per choice")
    a.set(
        xlim=(0, 1),
        ylim=(0, 0.515),
        yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
        xticks=[0, 0.25, 0.5, 0.75, 1],
        xlabel="Fraction checked   $t/n$",
    )
    a.xaxis.set_major_formatter(PercentFormatter(1, 0))
    a.plot(x, y, color=sea, lw=3)
    q = (1 - sqrt(0.75)) / 2
    a.plot([0.5, 0.5], [0, q], ls="--", color=rust, lw=1.3)
    a.scatter([0.5], [q], s=48, c=rust, zorder=4)
    a.text(0.48, 0.175, "Half checked\n0.06699 bits", color=rust, weight="bold", fontsize=12)
    a.spines["left"].set_visible(True)
    a.plot([0], [0.5], marker="o", mfc=paper, mec=sea, ms=6.8, clip_on=False)
    b.set_title("When few are hidden")
    z = np.linspace(0, 0.5, 150)
    b.plot(z, 1000 * (1 - np.sqrt(1 - z * z)) / 2, color=sea, lw=2.55)
    b.plot(z, 1000 * z * z / 4, ls=(0, (4, 2.1)), color=rust, lw=2.3)
    b.set(
        xlim=(0, 0.5),
        ylim=(0, 70),
        xticks=[0, 0.25, 0.5],
        yticks=[0, 20, 40, 60],
        xlabel="Fraction hidden   $h/n$",
    )
    b.xaxis.set_major_formatter(PercentFormatter(1, 0))
    b.text(0.02, 59, r"$1000\, K/n$", fontsize=13.5, color=sea)
    b.text(0.02, 46, r"$250\,(h/n)^2$", fontsize=13.5, color=rust)
    finish(f, "law")


def spin():
    f, a = plt.subplots(figsize=(9.65, 2.92))
    a.set(
        xlim=(0, 1),
        ylim=(0, 1.13),
        xticks=[0, 0.25, 0.5, 0.75, 1],
        yticks=[0, 0.25, 0.5, 0.75, 1],
        xlabel="Position in the count grid   $i/n$",
    )
    a.set_title("Two cutoffs meet at the same positions", pad=8)
    a.grid(axis="y", color=grey, linewidth=0.8)
    a.set_axisbelow(True)
    x = np.linspace(0, 1, 1025)
    y = 4 * x * (1 - x)
    k = (1 - sqrt(0.75)) / 2
    a.axvspan(0, k, color=peach)
    a.axvspan(1 - k, 1, color=peach)
    a.plot(x, y, color=blue, lw=2.6)
    a.plot(x, np.sqrt(y), color=sea, lw=2.6)
    a.axhline(0.5, lw=1.6, ls=":", color=sea)
    a.axhline(0.25, lw=1.6, ls=":", color=blue)
    for j in [k, 1 - k]:
        a.plot([j, j], [0, 0.5], lw=1.5, color=rust)
        a.scatter([j, j], [0.25, 0.5], s=44, facecolor=rust, edgecolor=paper, zorder=5)
    label(a, 0.5, 0.71, r"State scale  $2\sqrt{i(n-i)}/n$", 13, sea, bold=True)
    label(a, 0.5, 0.378, r"Operator scale  $4i(n-i)/n^2$", 12.5, blue, bold=True)
    label(a, k + 0.025, 0.115, r"$K/n$", 12, rust, "left", True)
    label(a, 1 - k - 0.025, 0.115, r"$1-K/n$", 12, rust, "right", True)
    finish(f, "spin")


def gap():
    v = data("128-9")
    c = v["coefficient"]
    n = 128
    vals = [
        1 + (-1) ** i * sum(comb(i, j) * z for j, z in enumerate(c)) / (1 << v["bits"])
        for i in range(n + 1)
    ]
    f, (a, b) = plt.subplots(1, 2, figsize=(10, 2.50), gridspec_kw={"width_ratios": [1, 1.23]})
    f.subplots_adjust(wspace=0.28)
    for u in (a, b):
        u.set(ylim=(-0.12, 1.32), yticks=[0, 0.5, 1])
        u.axhline(1, ls="--", color=slate, zorder=0, lw=1.2)
        u.yaxis.grid(True, color=grey, linewidth=0.9)
        u.set_axisbelow(True)
        u.set_xlabel("Count of two-level choices")
    a.set_title("Near the largest block")
    a.axvspan(0.5, 8.5, color=peach, zorder=-1)
    a.set(xlim=(-0.6, 15.5), xticks=[0, 4, 8, 12, 15])
    a.scatter(range(16), vals[:16], c=[sea] + 8 * [rust] + 7 * [sea], s=41)
    label(a, 4.5, 0.50, "Zero", 12.6, rust, bold=True)
    b.set_title("Across all 129 counts")
    b.plot(range(129), vals, color=sea, lw=1.3)
    b.set(xlim=(0, 128), xticks=[0, 32, 64, 96, 128])
    b.add_patch(Rectangle((0, -0.108), 15.7, 1.4, fill=False, lw=1.45, color=rust))
    label(b, 75, 0.44, "Ratio to fair probability", 12.5, slate)
    finish(f, "gap")


def jump():
    f, a = plt.subplots(figsize=(9.6, 2.57))
    G = 0.25280219491729605
    a.set(
        xlim=(-1.62, 0.38),
        ylim=(0.35, 1.125),
        yticks=[0.5, 2 / 3, 1],
        yticklabels=["1/2", "2/3", "1"],
    )
    a.set_xticks([-1.5, -4 * G, -G, 0, 0.3], ["−1.50", "−1.0112", "−0.2528", "0", "0.30"])
    a.set_title("A narrow transition in the maximum exact cost")
    a.grid(axis="y", color=grey, linewidth=0.9)
    a.set_axisbelow(True)
    a.axvspan(-4 * G, -G, color=peach, zorder=-2)
    for i, (x, y, u, c) in enumerate(
        [(-1.62, -4 * G, 0.5, sea), (-4 * G, -G, 2 / 3, rust), (-G, 0.38, 1, blue)]
    ):
        a.plot([x, y], [u, u], color=c, lw=3.5, solid_capstyle="butt")
        if i > 0:
            a.scatter([x], [u], s=62, edgecolor=c, facecolor=paper, zorder=4, linewidth=2)
        if i < 2:
            a.scatter([y], [u], s=62, color=c, zorder=4)
            a.plot([y, y], [0.35, u], lw=1.1, ls="--", color=c, zorder=1)
    label(a, -1.295, 0.685, "Lower band", 12.3, sea, bold=True)
    label(a, -0.63, 0.87, "Middle band", 12.3, rust, bold=True)
    label(a, 0.062, 0.78, "Upper band", 12.3, blue, bold=True)
    a.set_xlabel(r"Relative shift in the top probability   $2^{78}(\alpha/p-1)$")
    a.set_ylabel(r"Cost / $(2^{78}3^{1024})$")
    finish(f, "jump")


def route():
    f, a = pad(2.85, 11.8)
    levels = [
        (0.6, "Start", "0"),
        (3.1, "First interval", "24 – 78"),
        (5.3, "Next interval", "79 – 85"),
        (7.8, "First anchor", "352 – 358"),
        (10.6, "Last anchor", "709 – 715"),
    ]
    for x, title, t in levels:
        label(a, x, 2.53, title, 11.5, slate, bold=True)
        c = blue if x > 7 else sea
        bg = sky if x > 7 else mint
        box(a, x - 0.91, 1.30, 1.82, 0.72, bg, radius=0.14)
        label(a, x, 1.65, t, 13, c, bold=True)
    for k in range(len(levels) - 1):
        x, y = levels[k][0], levels[k + 1][0]
        line(a, (x + 0.92, 1.65), (y - 0.91, 1.65), slate, lw=1.8, ls="--" if k >= 2 else "-")
    label(a, 3.13, 0.68, "Round each jump in whole blocks", 12, sea, bold=True)
    label(a, 9.1, 0.68, "Fill the residual exactly", 12.5, blue, bold=True)
    label(
        a, 3.13, 0.20, "From the second interval onward the gaps are at most 13.", 10.5, slate
    )
    label(a, 9.10, 0.20, "All good sites between the anchors are used.", 10.5, slate)
    finish(f, "route")


def record():
    f, a = pad(2.90, 11.35)
    x0, x1 = 0.33, 10.98
    x = lambda k: x0 + (x1 - x0) * k / 1024
    label(a, x(0), 2.60, "All subsets through 512", 13, sea, "left", True)
    label(a, x(513) + 0.31, 2.60, "Through 947", 13, blue, "left", True)
    label(a, x(1024), 2.60, "948 +", 13, rust, "right", True)
    for i, u, c in [(0, 512, sea), (512, 947, blue), (947, 1024, rust)]:
        box(a, x(i) + 0.01, 1.60, x(u) - x(i) - 0.02, 0.49, c, radius=0.025)
    for i in (0, 512, 947, 1024):
        line(a, (x(i), 1.32), (x(i), 1.53), slate, lw=1.45)
        label(
            a,
            x(i),
            1.08,
            f"{i:,}",
            11.5,
            slate,
            ha="right" if i == 947 else ("left" if i == 1024 else "center"),
        )
    label(a, x(256), 1.845, "Both individually fair", 12.5, paper, bold=True)
    label(a, x((512 + 947) / 2), 1.845, "Both laws agree", 12.5, paper, bold=True)
    label(a, x(985), 1.841, "≠", 20, paper, bold=True)
    label(
        a,
        x(0),
        0.28,
        "The number of switches read jointly in a fresh batch",
        12,
        slate,
        "left",
    )
    label(a, x(1024), 0.28, "First difference at 948", 12.7, rust, "right", True)
    finish(f, "record")


def ladder():
    f, (a, b) = plt.subplots(
        1, 2, figsize=(10.3, 2.72), gridspec_kw={"width_ratios": [1.1, 1]}
    )
    f.subplots_adjust(wspace=0.27)
    F = 46575379131627673665959
    for u in (a, b):
        u.grid(axis="y", color=grey, linewidth=0.9)
        u.set_axisbelow(True)
        u.set(
            ylim=(49.2, 78),
            yticks=[52, 60, 68, 76],
            xlabel="Positions with identical marginals",
        )
    a.set_title("A long plateau")
    b.set_title("The next 24 positions")
    a.set(xlim=(766, 974), xticks=[768, 825, 885, 947, 971], ylabel="Log₂ dimension ratio")
    b.set(xlim=(946, 972), xticks=list(range(947, 972, 6)))
    cap = log10(F) / log10(2)
    a.plot([768, 947], [cap] * 2, color=sea, lw=3)
    label(a, 850, 69.3, "75.30 bits", 13, sea, bold=True)
    for u in (a, b):
        X = range(947, 972)
        Y = [log10(F // (1 << (i - 947))) / log10(2) for i in X]
        u.plot(X, Y, color=rust, lw=1.9)
        u.scatter(X, Y, s=10 if u == a else 19, color=rust, zorder=3)
    label(b, 968.4, 73.3, "One bit per step", 11.8, rust, "right", True)
    label(
        b, 948.3, 54.4, "New optimum\\nat each length".replace("\\n", "\n"), 11, slate, "left"
    )
    finish(f, "ladder")


def visibility():
    f, a = plt.subplots(figsize=(9.85, 2.85))
    m = 948
    tau = 5.568743104026821e-21
    x = np.arange(m, 1025)
    y = [log10(tau) + log10(comb(int(k), m)) - log10(comb(1024, m)) for k in x]
    a.set_title("How much can an extra record reveal?")
    a.set(
        xlim=(945, 1027),
        ylim=(-144, -6),
        xticks=[948, 960, 980, 1000, 1024],
        yticks=[-135, -110, -85, -60, -35, -10],
        xlabel="Uniformly chosen positions recorded",
        ylabel="Log₁₀ variation",
    )
    a.grid(axis="y", color=grey, lw=0.9)
    a.set_axisbelow(True)
    a.plot(x, y, lw=3, color=sea)
    a.scatter([948, 1000, 1024], [y[0], y[52], y[-1]], color=rust, s=43, zorder=3)
    label(a, 952, -137.5, r"$3.01\times10^{-137}$", 13, rust, "left", True)
    label(a, 1000.2, -70, r"$9.67\times10^{-50}$", 13, rust, "left", True)
    label(a, 1024, -12, r"$5.57\times10^{-21}$", 13, rust, "right", True)
    label(a, 948.5, -24, "Exactly zero through 947", 12.3, blue, "left", True)
    finish(f, "visibility")


def risks():
    f, a = plt.subplots(figsize=(9.6, 3.0))
    rows = data("calls") + data("filtered")
    labels = [
        f"{t['n']:,}  /  {t['k']}" + ("  filtered" if i >= 5 else "")
        for i, t in enumerate(rows)
    ]
    lo = [log10(t["at_least"]) for t in rows]
    hi = [log10(t["at_most"]) for t in rows]
    a.set(
        xlim=(0, 170),
        xticks=[0, 40, 80, 120, 160],
        yticks=np.arange(len(rows)),
        yticklabels=labels,
        xlabel="Log₁₀ fresh batches for 5% errors",
    )
    a.set_title("Batch size  /  initial length")
    a.grid(axis="x", color=grey, lw=1)
    a.set_axisbelow(True)
    a.invert_yaxis()
    for i, (u, v) in enumerate(zip(lo, hi)):
        c = rust if i >= 5 else sea
        a.barh(i, (u + v) / 2, height=0.56, color=c)
        label(a, v + 2.1, i, f"{(u+v)/2:.2f}", 11, c, "left", True)
    label(a, 160, 1, "Each pair has the same fair half-records", 11.7, ink, "right", True)
    label(a, 160, 2, "Two filters keep the dimension bounds.", 11.5, slate, "right")
    finish(f, "risk")


def noise():
    row = next(v for v in data("observations") if v["g"] == 64 and not v["filtered"])
    f, a = plt.subplots(figsize=(10, 3.0))
    a.set(
        xlim=(510, 1029),
        ylim=(-690, 40),
        xticks=[513, 640, 768, 896, 1024],
        yticks=[-600, -450, -300, -150, 0],
        xlabel="Number of recorded positions",
        ylabel="Log₁₀ chi-square",
    )
    a.set_title("Information after independent flips")
    a.grid(axis="y", color=grey, lw=0.9)
    a.set_axisbelow(True)
    for i, (e, c) in enumerate([(0, sea), (1, ink), (5, blue), (10, rust), (20, "#8a629c")]):
        y = [
            log10(float(s.split("e")[0])) + int(s.split("e")[1])
            for s in row["chi"][str(e)][1:]
        ]
        a.plot(
            range(513, 1025),
            y,
            lw=2.25 if i != 1 else 1.65,
            label=str(e) + "%",
            c=c,
            ls="--" if i == 1 else "-",
        )
    a.legend(
        loc="lower right",
        ncol=3,
        fontsize=11.3,
        title="Bit flip probability",
        title_fontsize=12,
    )
    finish(f, "noise")


def evidence():
    from batch_easiest import starts

    agrid = range(532, 569)
    nodes = {x for j in starts for x in (j, j + (2 if 510 <= j < 590 else 1))}
    f, a = plt.subplots(figsize=(9.70, 2.63))
    a.set(
        ylim=(-0.006, 0.084),
        xlim=(531, 569),
        xticks=[532, 538, 544, 550, 556, 562, 568],
        yticks=[],
        xlabel="Number of switches selecting two levels",
    )
    a.set_title("A one-sided signal in the central counts")
    for i in agrid:
        c = sea if i in nodes else rust
        u = 2 * comb(948, i - 76) / (1 << 948)
        a.vlines(i, 0, u, color=c, lw=1.6)
        a.scatter([i], [u], s=33, marker="o" if i in nodes else "D", color=c)
    label(a, 550, 0.075, "Even counts have shared support", 12.6, sea, bold=True)
    label(a, 550, 0.062, "Odd counts occur only under the second law.", 11.8, rust, bold=True)
    line(a, (531, 0), (569, 0), slate, lw=1)
    finish(f, "rare")


if __name__ == "__main__":
    for draw in (
        cover,
        levels,
        law,
        spin,
        gap,
        jump,
        route,
        record,
        ladder,
        visibility,
        risks,
        noise,
        evidence,
    ):
        draw()
        print(draw.__name__)
