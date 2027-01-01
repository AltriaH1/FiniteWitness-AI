"""Figures for An exact parity law for quantum environments.

Run with Python 3.10+, NumPy and Matplotlib in the source directory.
No network calls. All observations illustrated are theoretical.
"""

import os

for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"
from icosa_certificate import C
import csv
from math import cos
import numpy as np
from math import pi, sin, sqrt, log
from pathlib import Path
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch
from matplotlib.ticker import FuncFormatter
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter, FixedLocator

D = Path(__file__).resolve().parent
O = D / "parity_art"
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


alpha = 0.5 - 1 / sqrt(5)


def poly(a, cx, cy, rad=1.35):
    phi = (1 + sqrt(5)) / 2
    Y = (
        np.array([np.roll([1, phi * u, 0], i) for i in range(3) for u in [1, -1]])
        * rad
        / np.sqrt(1 + phi**2)
    )
    E = np.vstack([Y, -Y])
    A = 0.38
    B = -0.25
    U = np.array([[cos(A), -sin(A), 0], [sin(A), cos(A), 0], [0, 0, 1.0]])
    V = np.array([[1, 0, 0], [0, cos(B), -sin(B)], [0, sin(B), cos(B)]])
    Y = E @ U @ V
    Y[:, 0] += cx
    Y[:, 1] += cy
    from itertools import combinations

    faces = []
    for i, j, k in combinations(range(12), 3):
        F = Y[[i, j, k]]
        if max(np.linalg.norm(u - v) for u, v in combinations(F, 2)) < 1.2 * rad:
            faces.append(F)
    assert len(faces) == 20
    for j, T in enumerate(sorted(faces, key=lambda T: T[:, 2].mean())):
        f = [mint, "#d0ecea", "#f2f8fa", "#e4f1f5", "#dfeef6"][j % 5]
        a.add_patch(
            Polygon(
                T[:, :2], closed=True, facecolor=f, edgecolor="#789aab", lw=1.15, alpha=0.85
            )
        )
    colors = [sea, blue, rust, "#605598", "#127ea0", "#a04f66"]
    for j, col in enumerate(colors):
        x, y, z = Y[j]
        line(a, (x, y), Y[j + 6], col, lw=1.5, ls="--", alpha=0.85, zorder=3)
        dot(a, Y[j + 6, :2], c=col, r=rad * 0.037)
        dot(a, (x, y), c=col, r=rad * 0.050, face=col)
        label(
            a,
            x + 0.17 * (x - cx),
            y + 0.17 * (y - cy),
            str(j + 1),
            11,
            col,
            bold=True,
            zorder=8,
        )


def axes():
    f, a = pad(4.05, 10)
    poly(a, 2.18, 1.93, 1.50)
    label(a, 2.18, 3.89, "Six pairs of vertices", 13, bold=True)
    x0, y0, d = 5.92, 0.39, 0.485
    for i, t in enumerate(C):
        for j, v in enumerate(t):
            col = {1: sea, -1: rust, 0: "#edf1f4"}[v]
            x = x0 + j * d
            y = y0 + (5 - i) * d
            a.add_patch(Rectangle((x, y), d - 0.02, d - 0.02, fc=col, ec="none"))
            label(
                a,
                x + d * 0.47,
                y + d * 0.47,
                ["0", "+", "−"][v],
                13,
                paper if v else slate,
                bold=True,
            )
        label(a, x0 - 0.20, y0 + (5.47 - i) * d, str(i + 1), 10, slate)
        label(a, x0 + (i + 0.47) * d, y0 + 6.38 * d, str(i + 1), 10, slate)
    label(a, x0 + 3 * d, 3.89, "Signs of the overlaps", 13, bold=True)
    label(a, x0 + 3 * d, 0.125, r"Nonzero overlaps are $\pm 1/\sqrt{5}$", 11, slate)
    finish(f, "axes")


def clean(a, ys):
    a.set_yticks(ys)
    a.grid(axis="y", color=grey, lw=0.85)
    a.set_axisbelow(True)


def parity():
    f, a = plt.subplots(figsize=(10, 3.8))
    d = np.arange(1, 16)
    t = alpha * (d % 2) / d
    clean(a, np.arange(0, 0.061, 0.01))
    a.vlines(d, 0, t, color=rust, lw=1.5)
    for k, v in zip(d, t):
        col = sea if v == 0 else rust
        a.scatter(k, v, facecolors=col, edgecolors=paper, s=82, zorder=4)
        if k in (1, 3, 5, 9, 15):
            a.text(
                k,
                v + 0.0045,
                f"{100*v:.3f}%",
                fontsize=11,
                ha="center",
                color=col,
                weight="bold",
            )
    a.yaxis.set_major_formatter(PercentFormatter(1, 0))
    a.set_xlim(0.3, 15.7)
    a.set_ylim(-0.003, 0.062)
    a.set_xticks(d)
    a.set_xlabel("Number of uniformly populated levels")
    a.text(
        0.98,
        0.9,
        "Even dimensions reproduce the target",
        transform=a.transAxes,
        ha="right",
        color=sea,
        weight="bold",
    )
    a.text(
        0.98,
        0.77,
        r"Odd dimensions lose with probability $\alpha/d$",
        transform=a.transAxes,
        ha="right",
        color=rust,
        weight="bold",
    )
    a.set_title("Least possible loss on one call", pad=12)
    finish(f, "parity")


def protocol():
    f, a = pad(3.36, 10)
    x, y = 1.38, 1.68
    label(a, x, 3.2, "Choose a phase", 13, bold=True)
    m = [0, 1, 3, 8, 12, 18]
    for j in range(31):
        t = pi / 2 - 2 * pi * j / 31
        d = np.array([cos(t), sin(t)])
        xy = np.array([x, y])
        p = xy + 1.0 * d
        if j in m:
            line(a, xy, p, sea, 1.3)
            dot(a, p, sea, 0.06, sea)
            label(a, *(xy + 1.24 * d), str(j), 10, ink, bold=True)
        else:
            dot(a, p, grey, 0.022, grey)

    def arrow(z, w):
        a.annotate(
            "", xy=(w, y), xytext=(z, y), arrowprops=dict(arrowstyle="->", color=slate, lw=1.4)
        )

    arrow(2.82, 3.46)
    arrow(5.95, 6.54)
    box(a, 3.52, 0.76, 2.35, 1.85, "#edf3f6", grey)
    for j in range(6):
        x1 = 3.73
        x2 = 5.67
        yy = 1.01 + 0.266 * j
        line(a, (x1, yy), (x2, yy), blue, 1.4)
        dot(a, (x1 + 0.18 + 0.30 * j, yy), blue, 0.047, paper)
    label(a, 4.68, 3.20, "Use the channel", 13, bold=True)
    label(a, 4.68, 0.33, "Six coherent paths", 11, slate)
    label(a, 8.14, 3.20, "Record one bit", 13, bold=True)
    for j, txt in enumerate(["Pass   ·   rank 3", "Loss   ·   rank 3"]):
        yy = 1.74 - j * 0.88
        box(a, 6.7, yy, 2.85, 0.77, [mint, peach][j])
        label(a, 8.12, yy + 0.385, txt, 12, [sea, rust][j], bold=True)
    label(a, 8.12, 0.33, "Undo the phase first", 11, slate)
    finish(f, "protocol")


def risk():
    f, (a, b) = plt.subplots(1, 2, figsize=(10, 3.95), gridspec_kw={"width_ratios": [1.4, 1]})
    f.subplots_adjust(wspace=0.32)
    for ax in [a, b]:
        ax.axhline(0.05, color=rust, ls="--", lw=1.4)
        ax.yaxis.set_major_formatter(PercentFormatter(1, 0 if ax is a else 1))
        ax.set_xlabel("Channel calls")
    n = np.arange(0, 341)
    s = (1 - alpha / 3) ** n
    y = s / (1 + s)
    clean(a, np.arange(0, 0.51, 0.1))
    a.plot(n, y, color=ink, lw=2.7)
    a.scatter(166, y[166], c=sea, edgecolors="white", zorder=3, s=65)
    a.set_xlim(0, 340)
    a.set_ylim(0, 0.52)
    a.set_xticks([0, 80, 166, 240, 320])
    a.set_title("Minimax error, three levels")
    a.text(326, 0.07, "5% limit", color=rust, ha="right", fontsize=11)
    clean(b, [0.047, 0.05, 0.053])
    for i in range(162, 171):
        b.scatter(i, y[i], color=sea if i >= 166 else rust, s=57)
    b.set_xticks([162, 164, 166, 168, 170])
    b.set_xlim(161.65, 170.45)
    b.set_ylim(0.0462, 0.054)
    b.set_title("Where the risk crosses 5%")
    b.annotate(
        "165 calls\n5.0734%",
        (165, y[165]),
        xytext=(166, 0.0525),
        fontsize=11,
        color=rust,
        arrowprops=dict(arrowstyle="-", color=rust),
    )
    b.annotate(
        "166 calls\n4.9886%",
        (166, y[166]),
        xytext=(162, 0.0472),
        fontsize=11,
        color=sea,
        arrowprops=dict(arrowstyle="-", color=sea),
    )
    finish(f, "risk")


def noise():
    f, a = plt.subplots(figsize=(10, 3.45))
    rows = list(csv.reader((D / "Icosa-noise.csv").open(encoding="utf-8")))[1:7]
    from fractions import Fraction

    x = [float(Fraction(r[1])) for r in rows]
    y = [int(r[3]) for r in rows]
    clean(a, [100, 250, 500, 1000, 2500, 5000])
    a.set_yscale("log")
    a.set_ylim(95, 10300)
    a.set_xlim(-0.00047, 0.0131)
    a.set_xticks(x, [("%g%%" % (k * 100)) for k in x], fontsize=10)
    a.set_yticks(
        [100, 250, 500, 1000, 2500, 5000], ["100", "250", "500", "1,000", "2,500", "5,000"]
    )
    a.tick_params(axis="y", which="minor", left=False)
    a.set_title("Calls needed for 5% risk on each side")
    a.set_xlabel("Uncertainty around the target, half diamond norm")
    a.plot(x, y, color="#90a7b3", ls="--", lw=1.5)
    for j, (u, k) in enumerate(zip(x, y)):
        col = sea if j == 0 else rust
        a.scatter([u], [k], s=85, marker="o", edgecolors="white", color=col, zorder=4)
        a.text(u, k * 1.24, f"{k:,}", ha="center", weight="bold", fontsize=11, color=col)
    finish(f, "noise")


def spectrum():
    f, (a, b) = plt.subplots(1, 2, figsize=(10, 3.4))
    f.subplots_adjust(wspace=0.35)
    colors = [sea, blue, rust]
    for k, d in enumerate([3, 5, 9]):
        u = np.linspace(0, 1 / d, 301)
        yy = alpha * u * 2
        clean(a, [0, 0.01, 0.02, 0.03])
        a.plot(u, yy, lw=1.1, color=slate, zorder=2)
        a.scatter(u[-1], yy[-1], s=75, color=colors[k], zorder=3)
        a.text(
            u[-1] - 0.02,
            yy[-1] + 0.002,
            "d = " + str(d),
            fontsize=11,
            color=colors[k],
            ha="right",
            weight="bold",
        )
        x = u[1:]
        charge = x * np.log(d * x) + (1 - x) * np.log(d * (1 - x) / (d - 1))
        b.plot(
            yy,
            np.r_[np.log(d / (d - 1)), charge],
            color=colors[k],
            lw=2.35,
            label="d = " + str(d),
        )
    a.set_xlim(0, 0.36)
    a.set_ylim(0, 0.041)
    a.set_xticks([0, 0.1, 0.2, 0.3])
    a.set_xlabel("Smallest eigenvalue")
    a.set_title("Diamond distance")
    clean(b, [0, 0.1, 0.2, 0.3, 0.4])
    b.set_xticks([0, 0.01, 0.02, 0.03])
    b.set_xlim(0, 0.038)
    b.set_ylim(-0.017, 0.432)
    b.set_xlabel("Allowed diamond distance")
    b.legend(loc="upper right", fontsize=11)
    b.set_title("Minimum entropy deficit (nats)")
    finish(f, "spectrum")


def cover():
    f, a = pad(4.65, 11)
    poly(a, 2.35, 2.34, 1.93)
    label(
        a,
        5.0,
        4.1,
        "QUANTUM INFORMATION     /     FINITEWITNESS-AI",
        10.5,
        sea,
        ha="left",
        bold=True,
    )
    label(a, 5.0, 3.37, "A question of parity", 25, ink, "left", True)
    label(
        a,
        5.0,
        2.78,
        "Two levels suffice. Three uniform levels fall short.",
        11.7,
        slate,
        "left",
    )
    for i, (v, s, col) in enumerate(
        [("6", "paths", ink), ("31", "settings", blue), ("166", "calls", sea)]
    ):
        x = 5.67 + i * 1.88
        label(a, x, 1.77, v, 26, col, bold=True)
        label(a, x, 1.19, s, 12, slate)
        if i < 2:
            line(a, (x + 0.94, 1.14), (x + 0.94, 2.04), grey, 1.25)
    label(
        a, 5.0, 0.46, "Exact 5% threshold for uniform dimension three", 11, ink, "left", True
    )
    finish(f, "cover")


if __name__ == "__main__":
    axes()
    parity()
    protocol()
    risk()
    noise()
    spectrum()
    cover()
