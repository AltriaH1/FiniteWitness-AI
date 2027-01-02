"""Figures for Two optical memory modes attain the photon threshold for a reply in stellar interferometry.
Predictions, schematic optical paths and analytic coefficients. No observation files.
Use NumPy, SciPy and Matplotlib, Python 3.10+, beside replies_modes.py. Run in a writable copy of the package.
"""

import os

for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from math import sqrt, comb
from pathlib import Path
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
from matplotlib.ticker import PercentFormatter

D = Path(__file__).resolve().parent
O = D / "replies_art"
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
from scipy.special import gammaln, bdtrc, expit, ndtri
from scipy.stats import binom
from matplotlib.ticker import ScalarFormatter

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


def sub(w=10, h=3.5):
    return plt.subplots(1, 2, figsize=(w, h), gridspec_kw={"wspace": 0.29})


def chart(title, x, y, w=9.6, h=3.68):
    fig, a = plt.subplots(figsize=(w, h))
    grid(a, x, y)
    hdr(a, title)
    return fig, a


def node(a, x, y, w, h, note, small="", back=mint, edge=sea):
    box(a, x - w / 2, y - h / 2, w, h, back, edge, 0.12)
    label(a, x, y + (0.18 if small else 0), note, 12.3, edge, bold=True)
    if small:
        label(a, x, y - 0.21, small, 10.8, ink)


def paths(a, x, y, w, p, q, T=sea, U=rust, bg=paper, r=0.105, D=0.32, shade=grey):
    for v, n, col in [(y + 0.24, p, T), (y - 0.24, q, U)]:
        line(a, (x - w / 2, v), (x + w / 2, v), shade, 1.8)
        for j in range(n):
            dot(a, (x + D * (j - (n - 1) / 2), v), col, r, col)


def cover():
    f, a = pad(5.6, 13.5)
    f.patch.set_facecolor(ink)
    box(a, 0, 0, 13.5, 5.6, ink)
    label(
        a,
        0.34,
        5.15,
        "FINITEWITNESS-AI     /     83      •      QUANTUM OPTICS",
        11.8,
        lime,
        "left",
        True,
    )
    label(a, 0.31, 4.15, "Two optical modes.", 28, paper, "left", True)
    label(a, 0.31, 3.36, "How many photons?", 28, paper, "left", True)
    label(a, 0.33, 2.30, "A classical reply can improve a telescope.", 14.4, ice, "left")
    label(a, 0.33, 1.76, "The smallest win can be extraordinarily small.", 14.4, ice, "left")
    label(
        a,
        0.34,
        0.51,
        "THEORY     /     EXACT CUTOFFS     /     72 LEAN RESULTS",
        10.1,
        amber,
        "left",
        True,
    )
    x0 = 10.72
    t = np.linspace(0, 2 * np.pi, 300)
    a.fill(x0 + 2.34 * np.cos(t), 2.77 + 2.34 * np.sin(t), color="#123e55")
    label(a, x0, 4.44, "A FOUR-PHOTON CODE", 11.4, ice, bold=True)
    paths(a, x0, 3.5, 3.65, 2, 2, lime, amber, r=0.147, D=0.43, shade="#6f8a94")
    line(a, (x0 - 1.65, 2.8), (x0 + 1.65, 2.8), "#49657a", 1)
    for x, y in [(x0 - 0.99, 1), (x0 + 0.99, 0)]:
        paths(
            a,
            x,
            2.04,
            1.58,
            4 * y,
            4 * (1 - y),
            lime,
            amber,
            r=0.125,
            D=0.345,
            shade="#6f8a94",
        )
    label(a, x0, 2.04, "+", 17, paper, bold=True)
    label(a, x0, 1.19, "Equal superposition", 11.7, ice)
    finish(f, "cover")


def route():
    f, a = pad(4.12, 10.85)
    for y, s in [(3.1, "A"), (0.86, "B")]:
        label(a, 0.27, y, s, 17, ink, bold=True)
        line(a, (0.62, y), (10.55, y), grey, 1.5, zorder=0.3)
    node(a, 1.73, 3.1, 1.94, 1.1, "Pilot", "tap the light")
    node(a, 5.44, 3.1, 3.13, 1.1, "Quantum memory", "all waiting modes", sky, blue)
    node(a, 9.28, 3.1, 2.28, 1.1, "Finish", "one observable")
    node(a, 5.44, 0.86, 3.13, 1.1, "Measure at B", "use the pilot", peach, rust)
    arrow(a, (2.75, 3.1), (3.8, 3.1), blue)
    arrow(a, (7.06, 3.1), (8.08, 3.1), blue)
    arrow(a, (2.33, 2.46), (4.07, 1.17), rust, 1.9, dashed=True)
    arrow(a, (6.96, 1.21), (8.79, 2.55), rust, 1.9, dashed=True)
    label(a, 1.87, 1.62, "First message", 11.5, rust, bold=True)
    label(a, 9.16, 1.55, "Reply", 11.5, rust, bold=True)
    finish(f, "route")


def orders():
    f, a = chart(
        "Minimum memory size at unit occupation",
        "Excess transmission above 50%  (percentage points)",
        "Photon cutoff",
        h=4.12,
    )
    x = np.array([0.5, 1, 2, 2.5, 5, 10, 15, 100 / 6, 25])
    base = np.array([35, 18, 9, 7, 4, 2, 2, 2, 1])
    twirl = np.array([1855, 464, 116, 74, 19, 5, 2, 2, 1])
    u = np.geomspace(0.46, 27, 400)
    for y, c, s, n in [
        (base, sea, np.log(2) * 25 / u, "Stable phase"),
        (twirl, rust, (ndtri(2 / 3) * 50 / u) ** 2, "Uniform common phase"),
    ]:
        a.plot(u, s, "--", color=c, alpha=0.77, lw=1.75)
        a.scatter(x, y, s=49, color=c, edgecolor=paper, zorder=4, label=n)
    a.set(xscale="log", yscale="log", xlim=(0.42, 30), ylim=(0.55, 3300))
    a.set_xticks([0.5, 1, 2, 5, 10, 20])
    a.set_yticks([1, 3, 10, 30, 100, 300, 1000])
    a.xaxis.set_major_formatter(ScalarFormatter())
    a.yaxis.set_major_formatter(ScalarFormatter())
    a.minorticks_off()
    a.legend(loc="upper right", fontsize=11.6)
    for y, col in [(464, rust), (18, sea)]:
        label(a, 1.15, y * 1.18, str(y), 12, col, "left", True)
    finish(f, "orders")


def resources():
    f, a = pad(4.12, 10.75)
    for x, s in [(7.05, "PHOTONS"), (9.41, "MODES")]:
        label(a, x, 3.78, s, 11.4, slate, bold=True)
    for i, (s, t, c, k, r) in enumerate(
        [
            ("Any win", "Stable phase", sea, r"$1/\varepsilon$", "1"),
            ("Any win", "Uniform phase", rust, r"$1/\varepsilon^2$", "2"),
            (
                "Fixed share",
                "Any common phase",
                blue,
                r"$1/\varepsilon^2$",
                r"$1/\varepsilon$",
            ),
        ]
    ):
        y = 3.04 - 1.19 * i
        box(a, 0.1, y - 0.47, 10.55, 0.95, [mint, peach, sky][i])
        label(a, 0.33, y, s, 13.1, c, "left", True)
        label(a, 2.79, y, t, 12.4, ink, "left")
        label(a, 7.05, y, k, 17.6, c, bold=True)
        label(a, 9.41, y, r, 17.6, c, bold=True)
    finish(f, "resources")


def oneway():
    f, a = pad(4.08, 10.4)
    t = np.linspace(0, 2 * np.pi, 220)
    for x, n, tit in [
        (2.21, 1, "A   /   Report the mean"),
        (8.0, 0.22, "B   /   Measure along it"),
    ]:
        label(a, x, 3.78, tit, 13, ink, bold=True)
        for rad in [1, 0.67, 0.34]:
            X = rad * np.cos(t)
            Y = n * rad * np.sin(t)
            a.plot(
                x + 1.33 * (0.8 * X - 0.6 * Y),
                1.78 + 1.33 * (0.6 * X + 0.8 * Y),
                color=grass if n == 1 else "#d9986e",
                lw=1.3,
            )
        line(a, (x - 1.64, 1.78), (x + 1.64, 1.78), slate, 1)
        line(a, (x, 0.24), (x, 3.32), slate, 1)
        arrow(a, (x, 1.78), (x + 1.13, 2.63), sea if n == 1 else rust, 2.7)
        if n < 1:
            line(a, (x - 1.2, 0.88), (x + 1.2, 2.68), rust, 1.5, linestyle="--")
    arrow(a, (4.06, 1.79), (6.05, 1.79), slate, dashed=True)
    label(a, 5.05, 2.12, "Direction", 11.4, slate, bold=True)
    finish(f, "oneway")


def weights():
    f, (a, b) = sub(h=3.1)
    z = np.linspace(1, 3, 321)
    s = (3 - 1 / z) * 3 / 8
    r = (3 - z) * 3 / 8
    hdr(a, "Which direction matters?")
    a.plot(z, s, color=sea, lw=2.8)
    a.plot(z, r, color=rust, lw=2.8)
    label(a, 2.23, 0.80, "First axis", 11.7, sea, bold=True)
    label(a, 1.6, 0.21, "Second axis", 11.7, rust, bold=True)
    grid(a, "Squeeze parameter  $z$", "Weight")
    a.set(xlim=(1, 3), ylim=(0, 1.08), xticks=[1, 1.5, 2, 2.5, 3])
    hdr(b, "Excess weight over one")
    b.plot(z, s + r - 1, color=blue, lw=2.5)
    b.fill_between(z, 0, s + r - 1, color=sky)
    b.set(xlim=(1, 3), ylim=(0, 0.56), xticks=[1, 1.5, 2, 2.5, 3])
    grid(b, "Squeeze parameter  $z$", "$s+r-1$")
    finish(f, "weights")


def region():
    f, a = chart(
        "The pair matters, even at the same sum",
        "Larger fraction",
        "Smaller fraction",
        w=9.4,
        h=4.03,
    )
    z = np.linspace(0.45, 1, 700)
    a.fill_between(z, z, 1, color="#eef2f5")
    a.plot(z, z, color=slate, lw=1)
    for B, c, t in [(1.5, blue, r"$b=1/4$"), (3, sea, "$b=1$"), (11, rust, "$b=5$")]:
        l = np.linspace((1 + 1 / B) / 2, 1, 420)
        y = np.sin(np.pi / 2 + np.arcsin(1 / B) - np.arcsin(np.sqrt(l))) ** 2
        a.plot(l, y, color=c, lw=2.45, label=t)
        if B == 3:
            a.fill_between(l, y, l, color=mint, zorder=-1)
    a.plot([0.60, 1], [0.60, 0.2], ls="--", lw=1.5, color=ink)
    a.scatter([0.6, 1], [0.6, 0.2], s=40, color=ink, zorder=4, clip_on=False)
    a.set(xlim=(0.45, 1.008), ylim=(0, 1.01))
    label(a, 0.62, 0.86, "Axes reversed", 11.7, slate, bold=True)
    a.legend(loc="lower left", fontsize=11.1)
    finish(f, "region")


def gate():
    f, (a, b) = sub(h=3.43)
    t = np.linspace(0, 2 * np.pi, 300)
    a.set_aspect("equal")
    a.fill(np.cos(t), np.sin(t), color=mint)
    a.plot(np.cos(t), np.sin(t), color=sea, lw=2)
    a.set(xlim=(-1.56, 1.56), ylim=(-1.56, 1.56), xticks=[], yticks=[])
    label(a, 0, 0, "Wait", 16, sea, bold=True)
    label(a, 0, 1.32, "Complete now", 11.5, slate, bold=True)
    hdr(a, "Pilot amplitude")
    x = np.linspace(0, 2, 201)
    b.plot(x, 1 - x, color=rust, lw=2, ls="--")
    b.plot(x, np.maximum(1 - x, 0), color=sea, lw=3.1)
    b.fill_between(x, 0, np.maximum(1 - x, 0), color=mint)
    grid(b, r"Pilot intensity  $4|\alpha_0|^2/g$", "Surplus / $g$")
    hdr(b, "Choose the better branch")
    b.set(xlim=(0, 2), ylim=(-1.1, 1.1))
    label(b, 1.5, -0.82, "Always wait", 10.5, rust, bold=True)
    finish(f, "gate")


def rotate():
    f, a = pad(4.0, 10.8)
    for x, p, q, h, t in [
        (1.3, 0.95, 1.28, "Two pilots", "Before rotation"),
        (5.4, 1.594, 0, "One direction", "Same total power"),
    ]:
        label(a, x, 3.67, h, 12.6, ink, bold=True)
        for i, r in enumerate([p, q]):
            y = 2.7 - i * 1.22
            line(a, (x - 1.12, y), (x + 1.12, y), grey, zorder=0.3)
            if r:
                arrow(a, (x - 0.80, y), (x - 0.80 + r, y), sea, 3)
            else:
                dot(a, (x - 0.8, y), sea, 0.09)
        label(a, x, 0.46, t, 11.5, slate)
    arrow(a, (2.64, 2.09), (3.91, 2.09), ink)
    label(a, 3.3, 2.42, "Rotate", 10.6, slate, bold=True)
    for i, (note, small, c, bg) in enumerate(
        [("Finish now", "matched homodyne", sea, mint), ("Store", "await a reply", blue, sky)]
    ):
        y = 2.7 - i * 1.22
        arrow(a, (6.7, y), (7.52, y), c)
        node(a, 9.14, y, 2.99, 1, note, small, bg, c)
    finish(f, "rotate")


def counts():
    f, a = chart(
        "A sampling correction before comparing with one",
        "Attempted inputs on each axis",
        "Lower score bound",
        h=3.58,
    )
    N = np.geomspace(300, 50000, 401)
    cost = np.sqrt(8 * np.log(100) * 2 * 0.75**2 / N)
    for score, c in [(1.23, sea), (1.10, blue), (1.04, rust)]:
        a.plot(N, score - cost, color=c, lw=2.5, label=f"Observed {score:.2f}")
    a.axhline(1, color=ink, lw=1.55, ls="--")
    a.set_xscale("log")
    a.set(xlim=(300, 50000), ylim=(0.68, 1.27))
    a.set_xticks([300, 1000, 3000, 10000, 30000])
    a.xaxis.set_major_formatter(ScalarFormatter())
    a.legend(loc="lower right", ncol=2, fontsize=10.5)
    label(a, 390, 1.19, "99% one-sided", 11, slate, "left", True)
    finish(f, "counts")


def axes():
    f, a = chart(
        "How much additional loss can the certificate tolerate?",
        "Additional survival after the memory",
        "Equal-weight score",
        h=3.36,
    )
    t = np.linspace(0.6, 1, 200)
    for w, c, note in [
        (1.6546257956382633 * 0.75, sea, "Overlap assumption"),
        (1.5918550235361195 * 0.75, rust, "Squared entries"),
    ]:
        a.plot(t, w * t, color=c, lw=2.7, label=note)
        a.scatter([1 / w], [1], s=52, color=c, edgecolor=paper, zorder=4)
    a.axhline(1, color=ink, ls="--", lw=1.25)
    a.set(xlim=(0.6, 1), ylim=(0.68, 1.29))
    a.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    a.legend(loc="upper left", fontsize=11)
    label(a, 0.986, 0.95, "Threshold", 10.7, slate, "right", True)
    finish(f, "axes")


def split():
    f, (a, b) = sub(h=3.7)
    d = 0.67
    n = 5
    # The horizontal and vertical coordinates are photon counts at the two outputs.
    Q = np.zeros((n + 1, n + 1))
    for i in range(n + 1):
        for j in range(n - i + 1):
            Q[i, j] = sqrt(comb(i + j, i) * d**i * (1 - d) ** j / (n + 1))
    U = Q / ((d / (1 - d)) ** (np.arange(n + 1) / 2))[:, None]
    np.testing.assert_allclose(U, U.T)
    from matplotlib.colors import LinearSegmentedColormap

    cmap = LinearSegmentedColormap.from_list("amp", ["#f0f6f5", "#6dc6b5", sea, ink])
    for ax, M, s in [(a, Q, "Before filtering"), (b, U, "After row filtering")]:
        hdr(ax, s)
        ax.imshow(M, origin="lower", cmap=cmap, vmin=0, vmax=0.43)
        for i in range(n + 1):
            for j in range(n - i + 1):
                label(ax, j, i, f"{M[i,j]:.2f}", 10, paper if M[i, j] > 0.214 else ink)
        ax.set(xlabel="Lost photons", ylabel="Retained photons")
    finish(f, "split")


def stable():
    f, a = chart(
        "Stable phase and one stored mode", "Maximum input photons", "Channel score", h=3.37
    )
    n = np.arange(1, 33)
    for d, c, k in [(0.51, rust, 18), (0.53, sea, 6)]:
        y = np.tanh(n * np.log(d / (1 - d)) / 2)
        a.plot(n, y, color=c, lw=2.25, label=f"{d:.0%} transmission")
        a.scatter([k], [y[k - 1]], color=c, edgecolor=paper, s=95, zorder=4)
        a.vlines(k, 0, y[k - 1], ls=":", color=c, lw=1.4)
        label(a, k + 0.57, 0.236 if k == 6 else 0.113, str(k), 12, c, "left", True)
    a.axhline(1 / 3, color=slate, ls="--", lw=1.25)
    label(a, 31.2, 1 / 3 - 0.059, "Must exceed 1/3", 10.7, slate, "right", True)
    a.set(xlim=(1, 32), ylim=(0, 1.02))
    a.legend(loc="upper left", fontsize=11.2)
    finish(f, "stable")


def finite():
    f, a = chart(
        "A nonzero interval of useful occupations",
        "Residual occupation after the tap",
        "Relative gain (%)",
        h=3.49,
    )
    d = 0.65
    for n, c, u0 in [(2, sea, 1 / 50), (4, rust, 1 / 42)]:

        def gain(u):
            p = 1 / (1 + u)
            q = u / (1 + u) ** 2
            k = 4 * p * q * d**n / (p * (d**n + (1 - d) ** n) + q)
            return (0.75 * k - 2 * u) * 25

        u = np.linspace(0, 0.058, 450)
        a.plot(u, gain(u), color=c, lw=2.6, label=f"{n} photons")
        a.scatter([u0], [gain(u0)], s=56, color=c, edgecolor=paper, zorder=4)
        label(a, u0 + 0.001, gain(u0) + 0.032, f"{gain(u0):.3f}%", 10.8, c, bold=True)
    a.set(xlim=(0, 0.058), ylim=(-0.15, 0.29))
    a.axhline(0, color=slate, lw=1.2)
    a.legend(loc="upper right", fontsize=11)
    finish(f, "finite")


def twomode():
    f, a = pad(4.15, 10.7)
    for x, width, text, bg, c in [
        (1.68, 3.15, "Base state", mint, sea),
        (7.0, 7.07, "Transverse state", sky, blue),
    ]:
        box(a, x - width / 2, 0.45, width, 3.3, bg)
        label(a, x, 3.26, text, 14, c, bold=True)
    for x, p, q in [(1.68, 2, 2), (5.16, 4, 0), (8.83, 0, 4)]:
        paths(a, x, 2.15, 2.52, p, q, r=0.158, D=0.485, shade=slate)
        label(a, x, 1.02, f"{p}   /   {q}", 15, ink, bold=True)
    label(a, 7.0, 2.15, "+", 24, blue, bold=True)
    label(a, 7.0, 1.08, r"$1/\sqrt{2}$ each", 10.5, blue, bold=True)
    finish(f, "twomode")


def tie():
    f, (a, b) = sub(h=3.37)
    x = np.arange(5)
    hdr(a, "Retained count")
    a.bar(x, binom.pmf(x, 4, 0.65), color=[grey, grey, yellow, grass, sea], width=0.68)
    a.set(xlabel="Photons received", ylabel="Probability", xticks=x, ylim=(0, 0.48))
    grid(a)
    hdr(b, "Surviving information")
    for j, t in enumerate(["First axis", "Second axis"]):
        for i in x:
            ok = i >= 2 + j
            box(b, i - 0.41, 1 - j - 0.32, 0.82, 0.64, sea if ok else "#edf2f4")
            label(b, i, 1 - j, "1" if ok else "0", 14, paper if ok else slate, bold=True)
    b.set(
        xlim=(-0.54, 4.54),
        ylim=(-0.62, 1.68),
        yticks=[0, 1],
        yticklabels=["Axis 2", "Axis 1"],
        xticks=x,
        xlabel="Photons received",
    )
    b.spines["left"].set_visible(False)
    label(b, 2, 1.53, "Tie", 10.5, rust, bold=True)
    finish(f, "tie")


def central():
    f, (a, b) = sub(h=3.15)
    for ax, n in [(a, 11), (b, 12)]:
        k = np.arange(1, n + 1)
        p = binom.sf(k - 1, n, 0.61)
        q = binom.sf(k - 1, n, 0.39)
        x = np.sqrt(p * (1 - q)) - np.sqrt((1 - p) * q)
        ax.plot(k, x, color=slate, lw=1.35, zorder=1)
        ax.scatter(
            k,
            x,
            s=56,
            c=[rust if abs(y - max(x)) < 1e-6 else sea for y in x],
            edgecolor=paper,
            zorder=3,
        )
        grid(ax, "First recovery threshold", "Channel score" if n == 11 else "")
        ax.set(xlim=(0.6, n + 0.4), ylim=(0, 0.64), xticks=[1, 3, 5, 6, 7, 9, 11])
        hdr(ax, f"{n} photons  /  " + ("odd" if n == 11 else "even"))
    finish(f, "central")


def pointer():
    f, (a, b) = sub(h=3.3)
    x = np.linspace(-5, 13, 601)
    for c, v in [(sea, 1), (blue, 4), (rust, 7)]:
        w = 1.36
        z = np.exp(-((x - v) ** 2) / (4 * w * w)) / (2 * np.pi * w * w) ** 0.25
        a.plot(x, z, color=c, lw=2.4, label=f"$N={v}$")
    a.legend(fontsize=10, ncol=3, loc="upper center", columnspacing=0.55, handlelength=1)
    a.set(xlim=(-5, 13), ylim=(0, 0.74))
    grid(a, "Pointer coordinate", "Amplitude")
    hdr(a, "Record in the environment")
    x = np.arange(0, 15)
    b.plot(x, np.exp(-x * x / (8 * w * w)), color=sea, lw=2, marker="o", ms=5)
    b.set(ylim=(-0.02, 1.07), xlim=(-0.3, 14.3))
    grid(b, "Separation in photon number", "Overlap")
    hdr(b, "Remaining coherence")
    finish(f, "pointer")


def directed():
    f, a = chart(
        "Opposite directions of one block",
        r"Scaled difference  $\gamma(i-j)$",
        "Optimal weight",
        h=3.3,
    )
    x = np.linspace(-2.5, 2.5, 701)
    for z, c, n in [(1, blue, r"$ij$ to $ji$"), (-1, sea, r"$ji$ to $ij$")]:
        y = np.exp(-abs(-z * x + 0.5 * np.log(3)))
        a.plot(x, y, color=c, lw=2.6, label=n)
    a.axvline(0, color=slate, ls=":", lw=1.45)
    a.set(xlim=(-2.5, 2.5), ylim=(0, 1.07))
    a.legend(loc="upper left")
    label(a, 2.33, 0.93, r"$s/r=3$", 12, slate, "right", True)
    finish(f, "directed")


def gaussian():
    f, a = chart(
        "Can the single-mode transition pass?",
        "Stored number in the upper codeword",
        "Tangent fraction",
        h=3.26,
    )
    x = np.arange(1, 121)
    for s, c in [(0, sea), (0.005, blue), (0.015, rust)]:
        a.plot(
            x,
            expit(x * np.log(51 / 49)) * np.exp(-((s * x) ** 2)),
            color=c,
            lw=2.55,
            label=rf"$\sigma={s:g}$",
        )
    a.axhline(2 / 3, color=slate, ls="--", lw=1.3)
    a.legend(ncol=3, loc="lower left", fontsize=10.5)
    a.set(xlim=(1, 120), ylim=(0, 1.05))
    label(a, 114, 0.58, "Need more than 2/3", 10.6, slate, "right", True)
    finish(f, "gaussian")


def ports():
    f, a = pad(4.0, 10.7)
    node(a, 1.46, 2.0, 2.65, 1.13, "One input", "mean cost held fixed")
    node(a, 4.53, 2.0, 1.79, 1.13, "Split", "pure loss", sky, blue)
    arrow(a, (2.83, 2), (3.58, 2), slate)
    for y, note, small, back, edge in [
        (3.0, "Retained port", "Predict position", mint, sea),
        (1.0, "Lost port", "Compare momentum", peach, rust),
    ]:
        arrow(a, (5.47, 2), (6.86, y), edge, 2.1)
        node(a, 8.68, y, 3.45, 1.33, note, small, back, edge)
    finish(f, "ports")


def clip():
    f, (a, b) = sub(h=3.06)
    x = np.linspace(-1.7, 1.7, 341)
    y = np.clip(x, -1, 1)
    hdr(a, "A bounded question")
    a.plot(x, x, ls="--", color=slate)
    a.plot(x, y, color=sea, lw=2.7)
    grid(a, "Momentum / cutoff", "Clipped value / cutoff")
    hdr(b, "Cost outside the interval")
    b.plot(x, x * x - y * y, color=rust, lw=2.4)
    b.fill_between(x, 0, x * x - y * y, color=peach)
    grid(b, "Momentum / cutoff", r"$U/T^2$")
    for ax in [a, b]:
        ax.set(xlim=(-1.7, 1.7), xticks=[-1, 0, 1])
    finish(f, "clip")


def mean():
    f, a = chart(
        "Two receivers with a recorded random choice",
        "Mean photons / cost of the coded branch",
        "Gain / gain on coded branch",
        h=3.5,
    )
    x = np.linspace(0, 2, 401)
    y = np.minimum(x, 1)
    a.plot(x, y, color=sea, lw=2.7)
    a.fill_between(x, 0, y, color=mint)
    a.set(xlim=(0, 2), ylim=(0, 1.22), xticks=[0, 0.5, 1, 1.5, 2])
    a.axvline(1, ls=":", lw=1.5, color=slate)
    label(a, 1.5, 0.61, "Always use the code", 12, sea, bold=True)
    label(a, 0.43, 0.86, "Randomize", 12, sea, bold=True)
    finish(f, "mean")


def rare():
    f, a = chart(
        "How little of the base state reaches the endpoints",
        "Retained fraction",
        "Base factor  " + r"$c_j$",
        h=3.68,
    )
    for n, c in [(16, sea), (96, blue), (464, rust)]:
        m = n // 2
        j = np.arange(m, n + 1)
        w = np.array([(2 if k < n else 1) * comb(m, n - k) / comb(n, n - k) for k in j])
        a.plot(j / n, w, color=c, lw=2.35, label=f"{n} photons")
        a.scatter([0.5], [w[0]], s=46, edgecolor=paper, color=c, zorder=4)
    a.set(yscale="log", xlim=(0.482, 1.01), ylim=(1.0e-147, 1e8))
    a.set_yticks([10.0 ** (-j) for j in [0, 35, 70, 105, 140]])
    a.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    a.legend(loc="lower right", fontsize=11.6)
    finish(f, "rare")


def separation():
    f, a = chart(
        "Same photon cutoff at 51% transmission",
        "Base-10 logarithm of relative information gain",
        "",
        h=3.56,
    )
    a.set(xlim=(-158, 0), ylim=(0, 1), yticks=[], xticks=[-150, -125, -100, -75, -50, -25, 0])
    a.grid(axis="x", color=grey)
    a.spines["left"].set_visible(False)
    y = 0.41
    p = np.log10(5.94e-146)
    q = np.log10(4.48e-10)
    arrow(a, (p, y), (q, y), slate, 1.6, style="<->")
    for x, t, z, c, h in [
        (p, "2 modes", r"$(5.9$ to $6.0)\,\times 10^{-146}$", rust, "left"),
        (q, "237,568 modes", r"above $4.48\,\times 10^{-10}$", sea, "right"),
    ]:
        a.scatter([x], [y], s=85, color=c, zorder=5)
        label(a, x, 0.85, t, 13, c, h, True)
        label(a, x, 0.65, z, 12, c, h)
    label(a, (p + q) / 2, 0.21, "More than 135 orders of magnitude", 12, ink, bold=True)
    finish(f, "separation")


def amplifier():
    f, a = chart(
        "Mixture weight of the retained channel", "Number of paths", "Vacuum weight", h=3.46
    )
    n = np.geomspace(1, 600, 450)
    for d, c in [(0.501, sea), (0.51, blue), (0.55, rust)]:
        y = ((1 - d) / d) ** (2 * n)
        a.plot(n, y, lw=2.5, color=c, label=rf"$\delta={d:.3f}$")
    a.set_xscale("log")
    a.set_xticks([1, 3, 10, 30, 100, 300])
    a.xaxis.set_major_formatter(ScalarFormatter())
    a.set(xlim=(1, 600), ylim=(0, 1.025))
    a.legend(loc="upper right", fontsize=11)
    finish(f, "amplifier")


def dimensions():
    f, a = chart(
        "Dimension ratio at 2,001 input photons",
        "Retained photons",
        "Lost / retained dimension",
        h=3.49,
    )
    n = 2001
    x = np.arange(1001, 1082)
    for M, c in [(2, slate), (20, rust), (100, sea), (200, blue)]:
        L = lambda x: gammaln(x + M) - gammaln(x + 1)
        a.plot(x, np.exp(L(n - x) - L(x)), lw=2.35, color=c, label=f"{M} modes")
    a.legend(loc="center right", fontsize=10.3)
    a.set(xlim=(1001, 1081), ylim=(0, 1.05))
    finish(f, "dimensions")


def examples():
    from replies_modes import certificate

    f, a = chart(
        "Guaranteed gains for random subspaces", "Relative gain in percent", "", h=3.58
    )
    spec = [
        (5001, 200, 51, 100, 22),
        (2001, 100, 51, 100, 120),
        (101, 8, 13, 20, 18),
        (31, 8, 13, 20, 30),
    ]
    a.grid(False)
    a.grid(axis="x", color=grey)
    for j, (n, M, r, v, d) in enumerate(spec):
        t = float(certificate(n, M, r, v))
        u = 1 / d
        gain = u / 2 * (1.5 * t / (1 + u) / (1 + 2 * u) - 1) * 100
        c = sea if j >= 2 else blue
        a.barh([j], [gain], height=0.48, color=c)
        label(a, gain + 0.009, j, f"{np.floor(gain*10000)/10000:.4f}%", 11.5, c, "left", True)
    a.set(
        xlim=(0, 0.64),
        ylim=(-0.59, 3.59),
        yticks=range(4),
        yticklabels=[f"{r/v:.0%}     {n:,} photons   /   {m} modes" for n, m, r, v, d in spec],
    )
    finish(f, "examples")


def main():
    for task in [
        cover,
        route,
        orders,
        resources,
        oneway,
        weights,
        region,
        gate,
        rotate,
        counts,
        axes,
        split,
        stable,
        finite,
        twomode,
        tie,
        central,
        pointer,
        directed,
        gaussian,
        ports,
        clip,
        mean,
        rare,
        separation,
        amplifier,
        dimensions,
        examples,
    ]:
        task()
        print(task.__name__, flush=True)


if __name__ == "__main__":
    main()
