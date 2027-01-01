"""Figures for When two time bins beat separate measurements in stellar intensity interferometry.
Predictions, schematic optical paths and analytic coefficients. No observation files.
Use NumPy and Matplotlib, Python 3.10+. Run in a writable copy of the package.
"""

import os

for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from math import sqrt
from pathlib import Path
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
from matplotlib.ticker import PercentFormatter

D = Path(__file__).resolve().parent
O = D / "timebins_art"
O.mkdir(exist_ok=True)
ink, slate, grey = "#102d48", "#48647b", "#d6e0e6"
sea, mint, grass = "#007469", "#e0f3ef", "#62c1ad"
rust, peach, yellow = "#b4471a", "#ffe8d9", "#f4b14a"
blue, sky, paper = "#2756a2", "#e7effe", "#ffffff"
mpl.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 12.5,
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
    fig.savefig(O / (name + ".png"), dpi=164, pad_inches=0.10, bbox_inches="tight")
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


from matplotlib.patches import FancyArrowPatch, Polygon
from itertools import combinations

violet = "#735393"
lime = "#a1eada"
amber = "#ffc16e"
ice = "#c7dbe7"


def arrow(a, p, q, c=slate, w=1.65, style="-|>", dashed=False):
    a.add_patch(
        FancyArrowPatch(
            p,
            q,
            arrowstyle=style,
            color=c,
            mutation_scale=15,
            linewidth=w,
            linestyle=(0, (3, 2)) if dashed else "solid",
            shrinkA=2,
            shrinkB=2,
        )
    )


def grid(a, xlabel="", ylabel="", axis="y"):
    a.set_axisbelow(True)
    a.grid(axis=axis, color=grey, lw=0.8, alpha=0.86)
    if xlabel:
        a.set_xlabel(xlabel, labelpad=6)
    if ylabel:
        a.set_ylabel(ylabel, labelpad=9)


def unit(a):
    a.set(xlim=(0, 1), xticks=np.arange(0, 1.01, 0.25))


def hdr(a, text):
    a.set_title(text, loc="left")


def uray(n):
    return [np.cos(np.arange(n) * 2 * np.pi / n), np.sin(np.arange(n) * 2 * np.pi / n)]


def tag(a, x, y, text, c=sea):
    label(a, x, y, text, 11, c, "left", True)


def binset(a, x, y, counts, colour=sea, bg=mint, edge=sea):
    for j, k in enumerate(counts):
        xx = x + 0.69 * j
        box(a, xx - 0.295, y - 0.265, 0.59, 0.53, bg, edge)
        for i in range(k):
            dot(a, (xx + 0.23 * (i - (k - 1) / 2), y), colour, 0.068, colour)


def cover():
    f, a = pad(5.30, 13.45)
    f.patch.set_facecolor(ink)
    box(a, 0, 0, 13.45, 5.30, ink)
    label(
        a,
        0.34,
        4.93,
        "FINITEWITNESS-AI     /     82      •      QUANTUM OPTICS",
        11.5,
        lime,
        "left",
        True,
    )
    label(a, 0.31, 4.04, "What can a third", 29, paper, "left", True)
    label(a, 0.31, 3.33, "photon tell us?", 29, paper, "left", True)
    label(a, 0.35, 2.30, "Two telescopes store different times locally.", 14, ice, "left")
    label(a, 0.35, 1.73, "Only a classical message travels between them.", 14, ice, "left")
    label(
        a,
        0.35,
        0.55,
        "THEORY      /      RECEIVER DESIGN      /      TESTABLE PREDICTION",
        10.5,
        amber,
        "left",
        True,
    )
    # orthographically project the regular tetrahedron with dim rear faces
    t = np.linspace(0, 2 * np.pi, 401)
    x0 = 10.64
    y0 = 2.68
    r = 2.01
    a.fill(x0 + r * np.cos(t), y0 + r * np.sin(t), color="#123c54")
    a.plot(x0 + r * np.cos(t), y0 + r * np.sin(t), color="#45728a", lw=1.25)
    for tilt in [-0.5, 0.57]:
        x, y = np.cos(t), np.sin(t) * 0.32
        a.plot(
            x0 + r * (np.cos(tilt) * x - np.sin(tilt) * y),
            y0 + r * (np.sin(tilt) * x + np.cos(tilt) * y),
            color="#316079",
            lw=0.93,
        )
    R = np.array([[1, 1, 1], [-1, -1, 1], [1, -1, -1], [-1, 1, -1]]) / sqrt(3)
    V = R @ rot3(0.42, 0.24, 0.31)
    pts = [(x0 + r * x, y0 + r * y) for x, y, z in V]
    for i, j in combinations(range(4), 2):
        front = V[i, 2] + V[j, 2] > 0
        line(
            a,
            pts[i],
            pts[j],
            lime if front else "#568aa0",
            2.6 if front else 1.5,
            ls="-" if front else "--",
        )
    for i, p in enumerate(pts):
        dot(a, p, amber, 0.105, amber)
        label(
            a,
            p[0] + (0.23 if p[0] > x0 else -0.23),
            p[1] + 0.11,
            str(i),
            12,
            paper,
            "center",
            True,
        )
    label(a, 10.7, 0.22, "FOUR OUTPUT DIRECTIONS", 10, lime, "center", True)
    finish(f, "cover")


def rot3(t, p, s):
    c = np.cos
    z = np.sin
    return (
        np.array([[1, 0, 0], [0, c(t), z(t)], [0, -z(t), c(t)]])
        @ np.array([[c(p), 0, z(p)], [0, 1, 0], [-z(p), 0, c(p)]])
        @ np.array([[c(s), z(s), 0], [-z(s), c(s), 0], [0, 0, 1]])
    )


def coeff(u):
    d = (1 + u) * (1 + 2 * u)
    return [
        4 / d,
        2 / d,
        (1 + 2 * u - u * u / 2) / (d * (1 + 2 * u + u * u / 4)),
        2 * (3 + 6 * u - u * u) / (d * (9 + 18 * u + u * u)),
    ]


def orders():
    f, (a, b) = plt.subplots(
        1, 2, figsize=(9.3, 3.15), gridspec_kw=dict(width_ratios=[1.6, 1])
    )
    x = np.linspace(0, 1, 401)
    for curve, name, color, st in zip(
        coeff(x),
        ["Two-way storage", "Fixed sender", "Tetrahedron", "Time + Hadamard"],
        [ink, blue, sea, rust],
        ["-", "--", "-", "-."],
    ):
        a.plot(x, curve, color=color, label=name, lw=2.55, ls=st)
    a.set_ylim(0, 4.23)
    unit(a)
    grid(a, "Squared visibility  $u$", "Cubic coefficient")
    a.legend(fontsize=11.3, loc="upper right", handlelength=2.4, labelspacing=0.32)
    hdr(a, "Extra information at order three")
    delta = np.logspace(-6, np.log10(0.0005), 201)
    b.loglog(delta, 2 * delta**2 / (1 + delta) ** 2, lw=2.6, c=ink)
    b.loglog(delta, delta**3, lw=2.6, c=sea)
    b.text(1.5e-6, 1.4e-9, "Counting", color=ink, weight="bold")
    b.text(
        1.55e-5,
        6e-18,
        "Tetrahedral gain\nleading term",
        color=sea,
        weight="bold",
        fontsize=11.1,
    )
    grid(b, "Occupation  $\\delta$", "", axis="both")
    b.set_ylim(1e-19, 3e-6)
    b.set_yticks([1e-18, 1e-15, 1e-12, 1e-9, 1e-6])
    hdr(b, "Scale at  $u=0$")
    f.subplots_adjust(wspace=0.33)
    finish(f, "orders")


def noise():
    f, a = plt.subplots(figsize=(8.8, 3.15))
    u = np.linspace(0, 1, 400)
    v = u / (1 + u)
    low = 1 / (4 - 3 * v * v)
    high = 1 / (4 - 4 * v * v)
    a.fill_between(u, 0.243, low, color="#eef1f4")
    a.fill_between(u, high, 0.346, color=mint)
    a.fill_between(u, low, high, color="#ffd299")
    a.plot(u, low, c=rust, lw=2.4)
    a.plot(u, high, c=sea, lw=2.4)
    a.scatter([0.96], [16 / 49], s=60, edgecolor=paper, lw=1.1, color=ink, zorder=4)
    a.annotate(
        "Finite example",
        xy=(0.96, 16 / 49),
        xytext=(0.64, 0.336),
        fontsize=11.5,
        color=ink,
        arrowprops=dict(arrowstyle="->", color=ink),
    )
    a.text(0.045, 0.314, "One-way and two-way gain", c=sea, weight="bold")
    a.text(
        0.575, 0.256, "Neither gains at order three", color=slate, ha="center", weight="bold"
    )
    a.text(
        0.735,
        0.296,
        "Reply only",
        color="#843211",
        weight="bold",
        rotation=18,
        va="center",
        ha="center",
        fontsize=10.7,
    )
    unit(a)
    a.set_ylim(0.243, 0.346)
    grid(a, "Squared visibility  $u$", "Phase memory  $\\eta^2$")
    finish(f, "noise")


def receive():
    f, a = pad(3.45, 10.1)
    tag(a, 0.15, 3.19, "INPUT BINS")
    tag(a, 2.64, 3.19, "LOCAL APPARATUS")
    tag(a, 6.1, 3.19, "RECORD")
    for y, lab, col, bg in [(2.44, "A", sea, mint), (0.69, "B", blue, sky)]:
        label(a, 0.26, y, lab, 16, col, "center", True)
        for n in range(2):
            x = 0.98 + n * 0.68
            box(a, x - 0.29, y - 0.29, 0.58, 0.58, bg, col)
            label(a, x, y, str(n + 1), 12, col, "center", True)
        arrow(a, (2.0, y), (2.54, y), col)
        box(a, 2.61, y - 0.37, 2.85, 0.74, bg)
        label(
            a,
            4.03,
            y,
            "Four-port sorter" if lab == "A" else "Delay and rotate",
            13,
            col,
            "center",
            True,
        )
        arrow(a, (5.49, y), (6.0, y), col)
        binset(a, 6.41, y, [0, 1, 0, 1] if lab == "A" else [0, 1], col, bg, col)
        label(
            a,
            9.02 if lab == "A" else 7.76,
            y,
            "two photons" if lab == "A" else "one photon",
            11.5,
            col,
            "left",
        )
    arrow(a, (6.8, 2.08), (4.53, 1.12), rust, 2)
    label(a, 6.4, 1.42, "port labels", 12, rust, "left", True)
    label(
        a,
        0.15,
        0.055,
        "One exposure     /     Example with two photons at A and one at B",
        11.6,
        slate,
        "left",
    )
    finish(f, "receive")


def cross():
    f, a = pad(3.45, 10.3)
    for j, (name, pairs) in enumerate(
        [
            ("Input matrix element", [(1, 0, 0, 1), (0, 1, 1, 0)]),
            ("Crossed minor", [(0, 0, 0, 0), (1, 1, 1, 1)]),
        ]
    ):
        x = 1 + 5.75 * j
        label(a, x + 1, 3.12, name, 14, ink, "center", True)
        for i, t in enumerate(["A1", "A2", "B1", "B2"]):
            label(a, x + i * 0.69, 2.54, t, 11, rust if i in [0, 3] else slate, "center", True)
        for k, bits in enumerate(pairs):
            y = 1.91 - 0.93 * k
            for i, b in enumerate(bits):
                xx = x + i * 0.69
                c, bg = (rust, peach) if i in [0, 3] else (sea, mint)
                box(a, xx - 0.29, y - 0.29, 0.58, 0.58, bg, c)
                if b:
                    dot(a, (xx, y), c, 0.083, c)
            label(a, x - 0.67, y, ["r", "s", "t", "w"][j * 2 + k], 15, ink, "center", True)
        label(
            a,
            x + 1,
            0.25,
            "two photons in each pattern" if not j else "vacuum and four photons",
            11.3,
            slate,
        )
    arrow(a, (3.97, 1.5), (5.65, 1.5), rust, 2)
    label(a, 4.8, 1.94, "transpose", 11.5, rust, "center", True)
    label(a, 4.8, 1.08, "A1 and B2", 11, rust)
    finish(f, "cross")


def tetra():
    f, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.4), gridspec_kw=dict(width_ratios=[1, 1.4]))
    t = np.linspace(0, 2 * np.pi, 300)
    a.fill(np.cos(t), np.sin(t), color="#f1f7f7")
    a.plot(np.cos(t), np.sin(t), c="#b6cdd8", lw=1)
    a.plot(np.cos(t), 0.29 * np.sin(t), c="#cad8df", lw=1)
    R = np.array([[1, 1, 1], [-1, -1, 1], [1, -1, -1], [-1, 1, -1]]) / sqrt(3)
    V = R @ rot3(0.42, 0.24, 0.31)
    for i, j in combinations(range(4), 2):
        line(a, V[i, :2], V[j, :2], sea, 1.85, ls="-" if V[i, 2] + V[j, 2] > 0 else "--")
    for i, p in enumerate(V[:, :2]):
        dot(a, p, ink, 0.042, ink)
        label(
            a,
            p[0] + (0.15 if p[0] > 0 else -0.15),
            p[1] + 0.09,
            str(i),
            12.8,
            ink,
            "center",
            True,
        )
    a.axis("off")
    a.set(aspect="equal", xlim=(-1.25, 1.25), ylim=(-1.2, 1.2))
    hdr(a, "Four rays on a sphere")
    for y, ps, col in [
        (1, [(0, 1 / 3), (-1, 1 / 3), (1, 1 / 3)], blue),
        (0, [(-1, 1 / 6), (-sqrt(3) / 2, 1 / 3), (sqrt(3) / 2, 1 / 3), (1, 1 / 6)], sea),
    ]:
        line(b, (-1.12, y), (1.13, y), grey, 1.0)
        for x, h in ps:
            line(b, (x, y), (x, y + 1.5 * h), col, 3.5)
            b.scatter([x], [y + 1.5 * h], color=col, s=49, zorder=5)
        b.text(
            -1.1,
            y + 0.65,
            "Counting" if y else "Tetrahedron",
            color=col,
            weight="bold",
            fontsize=11.8,
        )
    b.set(xlim=(-1.13, 1.13), ylim=(-0.1, 1.94), yticks=[], xticks=[-1, -0.5, 0, 0.5, 1])
    b.set_xlabel(r"Exchange score  $q=x_1-1$")
    b.spines["bottom"].set_visible(False)
    hdr(b, "Where the three-photon signals fall")
    f.subplots_adjust(wspace=0.13)
    finish(f, "tetra")


def design(m, x, u):
    v = u / (1 + u)
    d = 2 - 4 * v * v
    fun = lambda a: a * (1 + a) / (1 + d * a + a * a)
    e = (
        (fun(1) + (m * m - 1) * fun(1 / (m + 1))) / (m * m)
        if x == "sic"
        else (fun(1) + m * m * fun(1 / m)) / (m * (m + 1))
    )
    return (4 * m * m * e - 2 * m / (1 - v * v)) / (1 + u) ** 3


def ustar(m):
    v = np.sqrt(2 - (np.sqrt(2 * m * m - 1) - 1) / m) / 2
    return v / (1 - v)


def switch():
    f, (a, b, h) = plt.subplots(
        1, 3, figsize=(9.25, 3.04), gridspec_kw=dict(width_ratios=[1, 1, 1.8])
    )
    from matplotlib.colors import LinearSegmentedColormap

    cm = LinearSegmentedColormap.from_list("dots", [paper, "#72ccbd", sea, ink])
    for ax, title, n, v in [(a, "SIC", 9, 0.25), (b, "MUBs", 12, 1 / 3)]:
        X = np.full((n, n), v)
        if n == 12:
            for i in range(0, n, 3):
                X[i : i + 3, i : i + 3] = 0
        np.fill_diagonal(X, 1)
        ax.imshow(X, vmin=0, vmax=1, cmap=cm)
        for j in range(n):
            ax.axhline(j - 0.5, color=paper, lw=0.38)
            ax.axvline(j - 0.5, color=paper, lw=0.38)
        ax.set(xticks=[], yticks=[])
        hdr(ax, str(n) + " ports")
        ax.set_xlabel(title, labelpad=8, color=ink)
    u = np.linspace(0, 1, 500)
    s = 100 * (design(3, "sic", u) / design(3, "mub", u) - 1)
    h.plot(u, s, lw=2.4, c=ink)
    h.fill_between(u, 0, s, where=s >= 0, color=mint)
    h.fill_between(u, 0, s, where=s < 0, color="#ffc895")
    h.axhline(0, lw=1, c=slate)
    u0 = ustar(3)
    for v, c in [(0, sea), (u0, rust)]:
        h.scatter(
            [v],
            [100 * (design(3, "sic", v) / design(3, "mub", v) - 1)],
            s=50,
            color=c,
            zorder=5,
            clip_on=False,
        )
    h.text(0.58, 5.2, "SIC higher", color=sea, weight="bold", ha="center", fontsize=11.2)
    h.text(0.68, -1.33, "MUBs higher", color=rust, weight="bold", ha="center", fontsize=11.2)
    h.set(xlim=(0, 1), ylim=(-1.73, 7.3), xticks=[0, 0.5, 1], yticks=[0, 2, 4, 6])
    grid(h, "Squared visibility  $u$")
    hdr(h, "Coefficient difference (%)")
    f.subplots_adjust(wspace=0.30)
    finish(f, "switch")


def six():
    f, a = pad(2.52, 10.4)
    x0 = 0.83
    x1 = 9.6
    p = x0 + 0.11
    q = x1 - 0.24
    label(
        a,
        0.24,
        2.23,
        "Six modes    /    cubic coefficient at the complete-basis setting",
        13,
        ink,
        "left",
        True,
    )
    line(a, (x0 - 0.37, 1.23), (x1 + 0.31, 1.23), grey, 2)
    line(a, (p, 1.23), (q, 1.23), grass, 6)
    dot(a, (p, 1.23), sea, 0.092, sea)
    dot(a, (q, 1.23), rust, 0.094, paper)
    label(a, p, 1.66, "1.205180068", 12.7, sea, "left", True)
    label(a, q, 1.66, "1.205751001", 12.7, rust, "right", True)
    label(a, p, 0.78, "36-port design", 12, sea, "left")
    label(a, q, 0.78, "Upper bound", 12, rust, "right")
    label(a, (p + q) / 2, 0.29, "The unknown optimum lies in this narrow interval.", 12.5, ink)
    finish(f, "six")


def gap():
    f, a = plt.subplots(figsize=(8.9, 2.95))
    x = np.linspace(0, 1, 500)
    P = (1 - x) * (3 * x - 1) ** 2
    for D, c, st in [(1, rust, "-"), (1.25, blue, "--"), (2, sea, "-.")]:
        G = P * (9 * D * D + 6 * D - 16 + (10 * D + 12) * x) / (1 + D * x + x * x)
        a.plot(
            x, G / ((D + 2) * (3 * D + 10) ** 2) * 1000, c=c, lw=2.3, ls=st, label=f"D = {D:g}"
        )
    a.axhline(0, color=slate, lw=0.8)
    a.axvline(1 / 3, color=slate, lw=1, ls=":")
    a.text(0.335, 28, "  tetrahedral overlap", va="center", ha="left", c=ink, fontsize=11.8)
    a.set(
        xlim=(0, 1),
        xticks=[0, 1 / 3, 0.5, 0.75, 1],
        xticklabels=["0", "1/3", "0.50", "0.75", "1"],
    )
    grid(a, "Squared overlap  $x$", r"$(q-f_D)\times 10^3$")
    a.legend(loc="upper right", ncol=1, fontsize=11)
    finish(f, "gap")


def elliptic():
    f, (a, b) = plt.subplots(1, 2, figsize=(8.9, 3.2))
    v = 0.48
    eta = 0.69
    w0 = 1 - 2 * np.sqrt((1 - v * v * eta * eta) / (4 * eta * eta * (1 - v * v)))
    t = np.linspace(0, 2 * np.pi, 400)
    x = np.linspace(-1, 1, 100)
    for axis, sign, c in [(a, 1, sea), (b, -1, rust)]:
        axis.fill(np.cos(t), np.sin(t), color="#eff4f5")
        axis.plot(np.cos(t), np.sin(t), color=slate, lw=1)
        axis.axvline(0, color=grey, lw=1)
        axis.axhline(0, color=grey, lw=1)
        m = sign * eta * v * w0
        axis.plot(x, w0 + m * x, c=c, lw=2.4)
        points = np.roots([1 + m * m, 2 * w0 * m, w0 * w0 - 1])
        axis.scatter(points, w0 + m * points, s=66, edgecolor=c, color=c, zorder=4)
        axis.scatter([0], [w0], c=paper, s=60, edgecolor=ink, lw=2, zorder=5)
        axis.set(
            aspect="equal",
            xlim=(-1.07, 1.07),
            ylim=(-1.07, 1.07),
            xticks=[-1, 0, 1],
            yticks=[-1, 0, 1],
        )
        axis.set_xlabel("Transverse component")
        axis.set_ylabel("Population contrast")
        hdr(axis, "Reply   +" if sign > 0 else "Reply   −")
    f.subplots_adjust(wspace=0.17)
    finish(f, "ellipse")


def convo():
    f, a = pad(3.25, 10.2)
    tag(a, 0.22, 2.98, "TWO PHOTONS   /   A")
    tag(a, 7, 2.98, "ONE PHOTON   /   B")
    for y, s in [(2.25, "Select a branch"), (0.57, "Finish measurement")]:
        box(a, 0.22, y - 0.355, 3.5, 0.71, mint)
        label(a, 1.97, y, s, 13, sea, "center", True)
    box(a, 6.95, 1.06, 3.02, 0.71, sky)
    label(a, 8.46, 1.415, "Measure axis", 13, blue, "center", True)
    arrow(a, (3.8, 2.27), (6.9, 1.53), slate, 1.9)
    label(a, 5.32, 2.34, "X or Y", 12, slate, "center", True)
    arrow(a, (6.9, 1.29), (3.8, 0.53), rust, 1.9)
    label(a, 5.64, 0.50, "+ or −", 13, rust, "center", True)
    arrow(a, (1.94, 1.88), (1.94, 0.94), sea, 1.45, dashed=True)
    label(a, 1.74, 1.4, "store", 11.4, sea, "right")
    finish(f, "reply")


def critical(u):
    v = u / (1 + u)
    D = 2 - 4 * v * v
    den = D + 2
    discr = den * den + 2 * den * (4 - D * D - D)
    z = np.clip(np.sqrt(np.maximum(0, discr)) / 2 - den / 2, 0, 0.25)
    R = (D + 1) * (den + 2 * z) / (2 * (den + (D * D + D - 2) * z + z * z))
    return 4 * (1 + u) * R / ((1 + 2 * u) * (2 + u)), z


def threshold():
    f, (a, b) = plt.subplots(
        1, 2, figsize=(8.9, 3.02), gridspec_kw=dict(width_ratios=[1.6, 1])
    )
    x = np.linspace(0, 1, 501)
    C, z = critical(x)
    a.fill_between(x, 0, C, color=mint)
    a.plot(x, C, color=sea, lw=2.7)
    a.set_ylim(0, 3.2)
    unit(a)
    grid(a, "Squared visibility  $u$", r"Loss scale  $\kappa$")
    a.text(0.08, 0.58, "Positive at order three", color=sea, weight="bold", fontsize=11)
    a.text(0.52, 2.41, "No cubic gain", color=slate, weight="bold", fontsize=11)
    hdr(a, "Passive first measurement")
    b.plot(x, np.sqrt(1 - 4 * z), c=rust, lw=2.5)
    unit(b)
    b.set(xticks=[0, 0.5, 1], ylim=(-0.08, 1.1), yticks=[0, 0.5, 1])
    grid(b, "Squared visibility  $u$", "Tilt cosine")
    hdr(b, "Best second axis")
    f.subplots_adjust(wspace=0.33)
    finish(f, "threshold")


def imbalance():
    f, (a, b) = plt.subplots(
        1, 2, figsize=(8.9, 3.18), gridspec_kw=dict(width_ratios=[1.65, 1])
    )
    x = np.logspace(-3, 2, 300)
    for m, c, ls in [(2, blue, "-."), (3, ink, "--"), (6, sea, "-")]:
        a.semilogx(x, 1 + (m - 1) * x / (1 + x), lw=2.4, ls=ls, color=c, label=f"{m} bins")
    a.set_ylim(0.65, 6.2)
    grid(a, "Occupation at the sender", "Information ratio")
    a.legend(loc="upper left", fontsize=11)
    hdr(a, "One-way relative to counting")
    d = np.arange(1, 8)
    gain = np.sign(d[None, :] - d[:, None])
    from matplotlib.colors import ListedColormap

    b.imshow(
        gain,
        origin="lower",
        extent=(0.5, 7.5, 0.5, 7.5),
        cmap=ListedColormap([sky, "#e6ebee", mint]),
        vmin=-1,
        vmax=1,
    )
    b.set(
        xticks=[1, 3, 5, 7], yticks=[1, 3, 5, 7], xlabel="Photons at A", ylabel="Photons at B"
    )
    b.text(5.7, 2, "A", fontsize=17, color=sea, weight="bold", ha="center")
    b.text(2.3, 5.7, "B", fontsize=17, color=blue, weight="bold", ha="center")
    hdr(b, "Better sender")
    f.subplots_adjust(wspace=0.26)
    finish(f, "imbalance")


def conditional():
    f, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.08))
    x = np.linspace(0, 1, 400)
    for d, c, ls in [(0.001, ink, "-."), (0.5, blue, "--"), (2, sea, "-")]:
        h = x / (1 + d * (1 - x)) ** 2
        a.plot(
            x,
            100 * (1 + 2 * h - h * h / 2) / (4 + 8 * h + h * h),
            color=c,
            lw=2.35,
            ls=ls,
            label=f"δ = {d:g}",
        )
    unit(a)
    a.set_ylim(19, 25.5)
    grid(a, "Squared visibility  $u$", "Conditional gain (%)")
    a.legend(fontsize=11, loc="lower left")
    hdr(a, "Information per accepted event")
    d = np.logspace(-4, 1, 500)
    for u, c in [(0, ink), (0.8, sea)]:
        p = d / (1 + d)
        z = p * (1 - p * u) / (1 - p * p * u)
        h = u / (1 + d * (1 - u)) ** 2
        P = 6 * (1 + h) * (1 - p) ** 4 * z**3 / (1 - p * p * u) ** 2
        b.loglog(d, P, c=c, lw=2.2, label=f"u = {u:g}", ls="-" if u == 0 else "--")
    b.set(ylim=(1e-12, 0.25), yticks=[1e-12, 1e-9, 1e-6, 1e-3, 1e-1])
    grid(b, "Occupation  $\\delta$", "Sector probability", axis="both")
    b.legend(loc="upper left", fontsize=11)
    hdr(b, "Chance of two here, one there")
    f.subplots_adjust(wspace=0.38)
    finish(f, "conditional")


def wiring():
    f, a = pad(3.25, 10.5)
    label(a, 0.18, 2.99, "A pair", 12.3, ink, "left", True)
    label(a, 0.18, 2.13, "B axis", 12.3, ink, "left", True)
    label(a, 0.18, 1.33, "Sign", 12.3, ink, "left", True)
    for j, (b, k, sg) in enumerate(
        [
            ("00", 0, 0),
            ("11", 1, 0),
            ("22", 2, 0),
            ("33", 3, 0),
            ("01", 4, 0),
            ("02", 5, 0),
            ("03", 6, 0),
            ("23", 4, 1),
            ("13", 5, 1),
            ("12", 6, 1),
        ]
    ):
        x = 1.74 + j * 0.87
        label(a, x, 2.97, b, 13.6, ink, "center", True)
        c, bg = (sea, mint) if k < 4 else (blue, sky)
        box(a, x - 0.34, 1.83, 0.68, 0.60, bg)
        label(a, x, 2.13, str(k), 13.5, c, "center", True)
        label(
            a, x, 1.31, "Flip" if sg else "Keep", 11.8, rust if sg else slate, "center", True
        )
    for x in [4.79, 7.40]:
        line(a, (x, 1.03), (x, 3.22), grey, 1)
    line(a, (0.17, 0.86), (10.12, 0.86), grey, 1)
    label(
        a,
        0.18,
        0.4,
        "For a negative sign guess the lower setting. For a positive sign guess the higher one.",
        12.2,
        ink,
        "left",
    )
    finish(f, "wiring")


def decision():
    f, (a, b) = plt.subplots(
        1, 2, figsize=(9.15, 2.65), gridspec_kw=dict(width_ratios=[1.35, 1])
    )
    x = np.linspace(0, 0.5, 201)
    for curve, name, c in [
        (0.5 + x / 6, "Counting", blue),
        (0.5 + x * (1 + sqrt(3)) / 12, "Tetrahedron", sea),
    ]:
        a.plot(x, curve * 100, c=c, lw=2.65, label=name)
        a.scatter([0.4], [curve[160] * 100], s=56, color=c, edgecolor=paper, zorder=4)
    a.axvline(0.4, color=slate, ls=":", lw=1)
    a.set(
        xlim=(0, 0.5), ylim=(49, 62), xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[50, 55, 60]
    )
    grid(a, r"Source separation  $v_+-v_-$", "Accuracy (%)")
    a.legend(loc="upper left", fontsize=10.6)
    hdr(a, "Equal-prior decisions")
    b.set(xlim=(0, 700), ylim=(0, 2), yticks=[], xticks=[0, 270, 586])
    b.barh([1.18, 0.5], [270, 24000 * (sqrt(3) - 1) / 30], color=[slate, sea], height=0.45)
    for y, w, name in [(1.18, 270, "Cutoff"), (0.50, 586, "Ideal mean")]:
        b.text(14, y, name, ha="left", va="center", weight="bold", color=paper, fontsize=11)
        b.text(w + 12, y, str(w), ha="left", va="center", weight="bold")
    grid(b, "Additional correct guesses", axis="x")
    hdr(b, "24,000 per receiver")
    f.subplots_adjust(wspace=0.17)
    finish(f, "decision")


def convex():
    f, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.05))
    x = np.linspace(0, 2, 300)
    h = 0.5
    for ax, y, title in [(a, 1, "One photon at each site"), (b, 2, "Two at A and one at B")]:
        x = np.linspace(0, y, 301)
        phi = x * x / (1 + h * x)
        upper = x * y / (1 + h * y)
        ax.fill_between(x, phi, upper, color=mint)
        ax.plot(x, phi, c=sea, lw=2.4)
        ax.plot(x, upper, c=blue, lw=1.9, ls="--")
        ax.scatter([0, y], [0, phi[-1]], s=55, c=blue, clip_on=False, zorder=5)
        if y == 2:
            ax.scatter([1], [1 / (1 + h)], c=rust, s=54, zorder=5)
            ax.text(0.36, 0.23, "Counting", color=rust, weight="bold", va="top", fontsize=11)
            ax.annotate(
                "",
                xy=(0.98, 0.64),
                xytext=(0.78, 0.25),
                arrowprops=dict(arrowstyle="->", color=rust),
            )
        ax.set_xlim(0, y)
        ax.set_xticks(np.linspace(0, y, 5))
        grid(ax, "Exchange expectation  $x_1$", r"$\phi_h(x_1)$")
        hdr(ax, title)
    f.subplots_adjust(wspace=0.30)
    finish(f, "convex")


def split():
    f, a = plt.subplots(figsize=(8.9, 2.95))
    x = np.linspace(0, 1, 401)
    rad = 2 * np.sqrt(x) / (1 + x)
    a.fill_between(x, 1 - rad, 1 + rad, color=sky)
    for i in [-1, 1]:
        a.plot(x, 1 + i * rad, c=blue, lw=2.4)
    for t, q, c in [(1 / 3, "Tetrahedral", sea), (0.5, "Hadamard", rust)]:
        r = 2 * np.sqrt(t) / (1 + t)
        a.plot([t, t], [1 - r, 1 + r], c=c, ls="--", lw=1.3)
        a.scatter([t, t], [1 - r, 1 + r], color=c, s=50, zorder=5)
        a.text(
            t + (0.015 if t > 0.4 else -0.015),
            1,
            q,
            fontsize=11.1,
            color=c,
            ha="left" if t > 0.4 else "right",
            va="center",
            weight="bold",
        )
    a.set(
        xlim=(0, 1),
        ylim=(-0.05, 2.05),
        xticks=[0, 1 / 3, 0.5, 0.75, 1],
        xticklabels=["0", "1/3", "0.50", "0.75", "1"],
        yticks=[0, 0.5, 1, 1.5, 2],
    )
    grid(a, "Squared overlap of the two reported rays", "Eigenvalue")
    finish(f, "split")


def energy():
    f, a = plt.subplots(figsize=(8.8, 3))
    x = np.linspace(0, 1, 301)
    for D, c, ls in [(1, sea, "-"), (1.5, blue, "--"), (2, rust, "-.")]:
        gap = x * (1 - x) * (D + 2 * x) / ((1 + D * x + x * x) * (D + 2))
        a.plot(x, gap, color=c, lw=2.5, ls=ls, label=f"D = {D:g}")
    unit(a)
    a.set_ylim(0, 0.125)
    grid(a, "Squared overlap of two port rays  $x$", r"$f_D(x)-x f_D(1)$")
    a.legend(ncol=3, fontsize=11.5, loc="upper center")
    finish(f, "energy")


def splitbound():
    f, a = plt.subplots(figsize=(8.9, 2.63))
    x = np.linspace(0, 1, 300)
    for k, c, ls in [(2, slate, "-."), (6, blue, "--"), (20, sea, "-")]:
        m = 2
        q = k * x
        ratio = (q / (m + q) + (k - q) / (m + k - q)) / (k / (m + k))
        a.plot(x, ratio, lw=2.4, ls=ls, color=c, label=f"k = {k}")
        r = np.arange(k + 1)
        a.scatter(r / k, (r / (m + r) + (k - r) / (m + k - r)) / (k / (m + k)), s=17, c=c)
    unit(a)
    a.set_ylim(0.97, 1.91)
    grid(a, "Fraction in the first path", "Lower bound ratio")
    a.legend(ncol=3, loc="upper center", fontsize=11.3)
    finish(f, "splitbound")


def major():
    f, a = plt.subplots(figsize=(8.7, 2.92))
    c = 1 / np.sqrt(3)
    t = np.linspace(0, 1, 600)
    M = (c * c * (1 + 2 * c) + (1 + 2 * c + 3 * c * c) * t - t * t) / (2 * c * (1 + c) ** 2)
    a.plot(t, M - np.sqrt(t), color=blue, lw=2.3)
    a.fill_between(t, M - np.sqrt(t), 0, color=sky)
    for x in [1 / 3, 1]:
        a.scatter(x, 0, s=61, c=sea, zorder=4, clip_on=False)
    a.text(0.10, 0.18, "Gap to the quadratic bound", color=blue, weight="bold")
    a.text(0.684, 0.077, "Distinct ports", color=sea, ha="right", weight="bold")
    a.text(0.965, 0.060, "Same port", color=sea, ha="right", weight="bold")
    for p, q in [((1 / 3, 0.004), (0.47, 0.075)), ((1, 0.004), (0.88, 0.055))]:
        arrow(a, q, p, sea, 1.25)
    a.set(
        xlim=(0, 1),
        ylim=(-0.004, 0.282),
        xticks=[0, 1 / 3, 0.5, 0.75, 1],
        xticklabels=["0", "1/3", "0.50", "0.75", "1"],
    )
    grid(a, "Squared overlap  $x$", "Majorant minus root")
    finish(f, "major")


def main():
    for task in [
        cover,
        orders,
        noise,
        receive,
        cross,
        tetra,
        switch,
        six,
        gap,
        elliptic,
        convo,
        threshold,
        imbalance,
        conditional,
        wiring,
        decision,
        convex,
        split,
        energy,
        splitbound,
        major,
    ]:
        task()
        print(task.__name__, flush=True)


if __name__ == "__main__":
    main()
