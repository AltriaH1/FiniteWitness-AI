"""Data and theory figures for One fluorescence bit per atom can witness qutrit entanglement.

Raw numeric flags: O. Lib and S. Liu, Zenodo 21612351 v1, CC BY 4.0.
Our derived illustrations and reanalysis. See Fringe-data.md for attribution.
Run in the supplied directory using Python >=3.10, NumPy, SciPy and Matplotlib.
The graphs are schematic. No external graphical assets are required.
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
O = D / "fringe_art"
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


from clock_array import read_arrays, encode, parity, site_stat
from fringe_records import summary
from fringe_evidence import tables
from fringe_incomplete import signed, modes
from fringe_matching import other
from fringe_design import triangle

raw, pop = read_arrays(D)
y, r = tables(raw)
basic = summary(y[:, :14], r[:, :14])
swatches = (sea, blue, rust)
titles = ("12", "01", "02")
S = basic["S"]


def cover():
    f, a = pad(5.35, 13.4)
    f.patch.set_facecolor(ink)
    box(a, 0, 0, 13.4, 5.35, ink)
    label(
        a,
        0.40,
        4.86,
        "FINITEWITNESS-AI      /      RESEARCH   81",
        11.2,
        "#8be4d3",
        "left",
        True,
    )
    label(a, 0.38, 4.05, "What survives", 27, paper, "left", True)
    label(a, 0.38, 3.40, "a failed readout?", 27, paper, "left", True)
    label(a, 0.4, 2.42, "14,856 pairs    ·    one binary flag per atom", 13, "#cfe2ea", "left")
    label(a, 0.4, 1.81, "Compare how unresolved pairs are scored.", 13, "#cfe2ea", "left")
    label(
        a,
        0.4,
        0.65,
        "DATA     O. LIB & S. LIU     /     ZENODO 21612351",
        9.3,
        "#9ebbd1",
        "left",
        True,
    )
    xlo, xhi = 7.32, 12.80

    def x(v):
        return xlo + (xhi - xlo) * (v - 1.15) / 0.45

    for v in (1.2, 1.3, 1.4, 1.5, 1.6):
        line(a, (x(v), 1.18), (x(v), 4.22), "#36546f", lw=0.9)
        label(a, x(v), 0.85, "%.1f" % v, 11, "#cfdeee")
    line(a, (x(4 / 3), 1.10), (x(4 / 3), 4.27), "#ffca81", 1.9, ls="--")
    label(a, x(4 / 3), 4.7, "Schmidt number ≤ 2     ·     4/3", 12, "#ffca81", bold=True)
    for value, y0, c, t in [
        (1.30513335, 3.62, "#bbd4ff", "Zeroed"),
        (S, 1.89, "#76e3c9", "Included"),
    ]:
        label(a, xlo - 0.11, y0, t, 12, paper, "right", True)
        line(a, (xlo + 0.03, y0), (x(value), y0), c, 3.0)
        dot(a, (x(value), y0), ink, 0.124, c)
        label(
            a,
            x(value) - (0.21 if value < 1.4 else 0),
            y0 - 0.43,
            "%.3f" % value,
            16,
            c,
            bold=True,
        )
    finish(f, "cover")


def flags():
    a, b = np.split(raw[0, :12], 2, axis=-1)
    ok = a[:, 1] & b[:, 1]
    eq = a[:, 4] == b[:, 4]
    one = (a[:, 2:].sum(1) == 1) & (b[:, 2:].sum(1) == 1)
    f, p = pad(3.96, 10.5)
    for i, j in product2(12, 12):
        cx = 0.38 + 0.412 * j
        cy = 3.51 - 0.29 * i
        if i == 0:
            label(p, cx, 3.88, str(j + 1), 9.6, slate)
        if j == 0:
            label(p, 0.02, cy, str(i + 1), 9.6, slate, "right")
        fill = (sea if eq[i, j] else rust) if ok[i, j] else grey
        box(p, cx - 0.18, cy - 0.12, 0.36, 0.24, fill, radius=0.042)
        if ok[i, j] and not one[i, j]:
            p.scatter([cx], [cy], s=14, c="white")
    label(p, 5.86, 3.56, "One score per pair", 16, ink, "left", True)
    for j, (c, t) in enumerate(
        [
            (sea, "Same final bit     +1"),
            (rust, "Different bits      −1"),
            (grey, "Incomplete loading"),
        ]
    ):
        h = 2.87 - 0.54 * j
        box(p, 5.87, h - 0.125, 0.38, 0.25, c, radius=0.04)
        label(p, 6.47, h, t, 12.2, ink, "left")
    box(p, 5.87, 0.93, 0.38, 0.25, sea, radius=0.04)
    p.scatter([6.06], [1.055], s=14, c=paper)
    label(p, 6.47, 1.055, "Unresolved, still scored", 12.2, ink, "left")
    label(p, 5.88, 0.39, "Rows are arrays. Columns are pairs.", 10.2, slate, "left")
    finish(f, "flags")


def product2(m, n):
    return ((i, j) for i in range(m) for j in range(n))


def curves():
    f, axs = plt.subplots(
        1, 3, figsize=(10.6, 2.88), sharey=True, gridspec_kw={"wspace": 0.13}
    )
    v = np.arange(14) / 7
    for o, (a, col, t) in enumerate(zip(axs, swatches, titles)):
        a.set(
            xlim=(-0.08, 2.04),
            ylim=(-0.42, 1.09),
            xticks=[0, 0.5, 1, 1.5, 2],
            xticklabels=["0", "½", "1", "1½", "2"],
            yticks=[-0.25, 0, 0.25, 0.50, 0.75, 1],
        )
        a.set_title(t + ("   ·   direct" if o < 2 else "   ·   with swap"), fontsize=13.2)
        a.axhline(0, c=slate, lw=0.9)
        a.grid(axis="y", color=grey, lw=0.65)
        c = basic["coefficients"][o]
        x = np.linspace(0, 2, 200)
        a.plot(
            x, c[0] + c[1] * np.cos(2 * np.pi * x) + c[2] * np.sin(2 * np.pi * x), lw=2, c=col
        )
        a.errorbar(
            v,
            basic["means"][o],
            yerr=basic["row_se"][o],
            ls="",
            marker="o",
            ms=5,
            c=ink,
            capsize=2,
            zorder=4,
        )
        a.text(
            0.03,
            0.945,
            "C = %.3f" % basic["amplitudes"][o],
            c=col,
            fontweight="bold",
            transform=a.transAxes,
        )
        if o == 0:
            a.set_ylabel("Signed mean")
        if o == 1:
            a.set_xlabel("Phase in units of π")
    finish(f, "curves")


def extras():
    Y, R, N = signed(raw)
    g = modes(Y.sum(-1), R.sum(-1))
    d = g.sum(0)
    c = (g * (d / abs(d)).conj()).real
    return Y, R, N, g, c


def gain():
    _, _, N, g, c = extras()
    vals = c.sum(1)[1:]
    ns = N.sum((1, 2, 3))[1:]
    f, a = pad(3.24, 10.85)
    label(a, 0.1, 3.0, "Readout pattern", 11, slate, "left", True)
    label(a, 4.20, 3.0, "Pairs", 11, slate, "right", True)
    label(a, 4.94, 3.0, "Projected contribution", 11, slate, "left", True)
    for i, (name, n, v) in enumerate(
        zip(
            [
                "Left dark, right unique",
                "Left unique, right dark",
                "Both dark",
                "Any multiple detection",
            ],
            ns,
            vals,
        )
    ):
        y0 = 2.40 - 0.58 * i
        label(a, 0.1, y0, name, 11.8, ink, "left")
        label(a, 4.2, y0, f"{n:,}", 12, ink, "right", True)
        box(a, 4.98, y0 - 0.105, v * 45, 0.21, sea if i < 2 else blue, radius=0.018)
        label(a, 9.16, y0, "+%.5f" % v, 12, ink, "left", True)
    finish(f, "gain")


def split():
    Y, R, _, _, _ = extras()
    f, a = plt.subplots(figsize=(9.8, 2.18))
    for j, subset in enumerate((np.arange(31) < 15, np.arange(31) >= 15)):

        def part(v):
            return modes(Y[..., v].sum(-1), R[..., v].sum(-1))

        train = part(subset).sum(0)
        test = part(~subset)[1:].sum(0)
        v = (test * (train / np.abs(train)).conj()).real
        a.scatter(
            v,
            np.arange(3)[::-1] + 0.095 * (1 - 2 * j),
            s=87,
            marker="o" if j == 0 else "D",
            fc=paper if j == 0 else blue,
            ec=sea if j == 0 else blue,
            lw=2.2,
            label="Score last 16" if j == 0 else "Score first 15",
            zorder=4,
        )
    a.set(
        xlim=(-0.005, 0.151),
        ylim=(-0.5, 2.5),
        yticks=[0, 1, 2],
        yticklabels=["02", "01", "12"],
        xlabel="Held-out contribution to the score",
        xticks=np.arange(0, 0.126, 0.025),
    )
    a.axvline(0, color=slate, lw=1.35)
    a.grid(axis="x", c=grey)
    a.legend(loc="center right", fontsize=11)
    finish(f, "split")


def pairs():
    a, b = np.triu_indices(24, 1)
    eq = 1 - 2 * (raw[:42, :, 4, a] != raw[:42, :, 4, b])
    ok = raw[:42, :, 1, a] & raw[:42, :, 1, b]
    u = (eq * ok).sum(1) / ok.sum(1)
    scores = np.abs(
        np.einsum(
            "j,jok->ok", np.exp(2j * np.pi * np.arange(14) / 7) / 7, u.reshape(14, 3, -1)
        )
    ).sum(0)
    rank = np.sort(scores)[::-1]
    assert rank[11] > 1.39 and rank[12] < 0.51
    f, p = plt.subplots(figsize=(9.2, 2.5))
    p.scatter(np.arange(1, 13), rank[:12], s=29, color=sea, zorder=4)
    p.scatter(np.arange(13, 277), rank[12:], s=11, color=slate)
    p.set(
        xlim=(-6, 283),
        ylim=(0, 2),
        xticks=[1, 50, 100, 150, 200, 250, 276],
        xlabel="Rank among all 276 position pairs",
        ylabel="One-bit score",
    )
    p.axhspan(rank[12], rank[11], color=mint)
    p.text(24, 1.56, "All 12 designated pairs", c=sea, fontweight="bold")
    p.text(
        136,
        0.91,
        "Gap  %.3f" % (rank[11] - rank[12]),
        ha="center",
        fontsize=14,
        color=ink,
        fontweight="bold",
    )
    p.text(200, 0.38, "264 other combinations", ha="center", c=slate)
    finish(f, "pairs")


def budget():
    m = np.arange(18)
    f, a = plt.subplots(figsize=(9.28, 2.72))
    for l, t, c, s in [
        (14.283889078519, 115.28399838, sea, "Loaded · §14"),
        (8.607922844803, 118.439593988, blue, "Loaded · §18"),
        (6.151606813281, 119.971194, rust, "All slots · §14"),
    ]:
        a.plot(
            m,
            4 / 3 + (l - np.log(20) - m * np.log(2)) / t,
            lw=2.4,
            marker="o",
            ms=4.0,
            color=c,
            label=s,
        )
    a.axhline(4 / 3, ls="--", color=ink, lw=1.4)
    a.set(
        xlim=(-0.25, 17.25),
        ylim=(1.25, 1.465),
        xticks=[0, 4, 8, 9, 12, 16],
        xticklabels=["1", "16", "256", "512", "4,096", "65,536"],
        yticks=[1.25, 1.30, 4 / 3, 1.38, 1.43],
        yticklabels=["1.25", "1.30", "4/3", "1.38", "1.43"],
        xlabel="Tests charged   ·   logarithmic scale",
        ylabel="Lower endpoint",
    )
    a.legend(loc="upper right", ncols=3, fontsize=10.5)
    finish(f, "budget")


def tilt():
    f, a = plt.subplots(figsize=(9.2, 2.76))
    t = np.linspace(0, 0.2, 301)
    H = (4 + (4 - t + np.sqrt(4 + t * t)) * t * t) / (3 - t - t * t / 4)
    L = 4 / 3 + 4 * t * np.sqrt(1 - t * t) / 9
    a.fill_between(t, L, H, color=mint)
    a.plot(t, H, c=sea, lw=2.7, label="Upper bound H")
    a.plot(t, L, c=blue, lw=2.4, label="Attained score")
    a.axhline(1.43124941, ls="--", c=rust, lw=1.6, label="Endpoint   1.43125")
    a.set(
        xlim=(0, 0.205),
        ylim=(1.318, 1.548),
        xticks=[0, 0.05, 0.1, 0.13, 0.15, 0.2],
        yticks=[4 / 3, 1.38, 1.43, 1.48, 1.53],
        yticklabels=["4/3", "1.38", "1.43", "1.48", "1.53"],
        xlabel="Residual amplitude t",
        ylabel="Score at number ≤ 2",
    )
    a.legend(loc="upper left", fontsize=10.2, ncols=2)
    a.scatter([0.13], [1.430424345], s=50, c=sea, edgecolors=paper, zorder=4)
    finish(f, "tilt")


def match():
    f, a = plt.subplots(figsize=(9.3, 2.68))
    i, j = np.triu_indices(24, k=1)
    ok = j - i == 12
    for u, arr in enumerate(
        [raw, pop] + [other(D, l) for l in ("fixed_phase", "scan_01", "scan_12")]
    ):
        r = np.corrcoef(arr[:, :, 4, :].reshape(-1, 24).T)[i, j]
        for sign, g, c, l in (
            (1, ok, sea, "Designated pairs"),
            (-1, ~ok, slate, "Other positions"),
        ):
            v = 4 - u + sign * 0.102
            lo, hi = r[g].min(), r[g].max()
            a.plot([lo, hi], [v, v], lw=3, c=c, label=l if u == 0 else None)
            a.scatter([lo, hi], [v, v], s=24, c=c)
        if u == 3:
            a.axhspan(0.63, 1.37, color=peach, zorder=-3)
            a.text(
                0.315,
                1,
                "Overlap    ·    10 of 12 recovered",
                va="center",
                c=rust,
                fontsize=11.2,
                fontweight="bold",
            )
    a.set(
        yticks=list(range(5)),
        yticklabels=["Scan 12", "Scan 01", "Fixed phase", "Population", "Parity"],
        ylim=(-0.45, 4.5),
        xlim=(-0.255, 1),
        xlabel="Correlation across rows",
    )
    a.axvline(0, c=grey, lw=1, zorder=-2)
    a.legend(loc="lower right", fontsize=10.2)
    finish(f, "match")


def site():
    data = encode(raw)
    z = site_stat(parity(data), data >= 0)
    f, a = plt.subplots(figsize=(10.4, 2.96))
    g = mpl.colors.LinearSegmentedColormap.from_list(
        "cm", [rust, "#f6e4dc", "#f6f9fb", mint, sea]
    )
    im = a.imshow(
        z.transpose(1, 0, 2).reshape(6, 12), aspect="auto", vmin=-0.31, vmax=0.31, cmap=g
    )
    a.set(
        xticks=np.arange(12),
        xticklabels=np.arange(1, 13),
        yticks=np.arange(6),
        yticklabels=["12   A", "12   B", "01   A", "01   B", "02   A", "02   B"],
        xlabel="Pair position",
    )
    for u in (1.5, 3.5):
        a.axhline(u, lw=4, color=paper)
    for v in np.arange(0.5, 11.8, 1):
        a.axvline(v, lw=0.8, c=paper)
    f.colorbar(im, ax=a, shrink=0.9, ticks=[-0.3, 0, 0.3], pad=0.028)
    finish(f, "site")


def lower(P, u):
    return np.where(u > P, P / 2 + np.sqrt(np.maximum(u * u - P * P, 0) / 12), (2 * P + u) / 6)


def phase():
    f, a = plt.subplots(figsize=(9.3, 2.70))
    P = 5672 / 5865
    u = np.linspace(0, 2 * P, 601)
    top = (P + u) / 3
    L = lower(P, u)
    a.fill_between(u, L, top, facecolor=mint)
    a.plot(u, top, color=blue, lw=2.4, label="Upper")
    a.plot(u, L, color=sea, lw=2.7, label="Lower")
    s = 1.5928551495930412
    a.scatter([s], [lower(P, s)], s=80, c=rust, ec=paper, zorder=4)
    a.set(
        ylim=(0.26, 1.015),
        xlim=(0, 1.98),
        xlabel="Resolved contrast sum S",
        ylabel="Optimized fidelity",
        xticks=[0, 0.5, P, 1.5, 2 * P],
        xticklabels=["0", "0.5", "P", "1.5", "2P"],
    )
    a.annotate(
        "0.84891 to 0.85332",
        xy=(s, 0.8489),
        xytext=(0.79, 0.922),
        fontsize=11,
        c=rust,
        fontweight="bold",
        arrowprops=dict(arrowstyle="-", lw=1.35, color=rust),
    )
    a.legend(loc="lower right", fontsize=11)
    finish(f, "phase")


def coherence():
    f, a = plt.subplots(figsize=(9.22, 2.97))
    s = np.linspace(0, 2, 501)
    L = 3 * lower(1, s) - 1
    a.fill_between(s, L, s, color=mint)
    a.plot(s, L, lw=2.65, c=sea, label="Sharp lower bound")
    a.plot(s, s, lw=2.5, c=blue, label="Upper bound")
    a.plot(s, s * s / 2, ls="--", c=rust, lw=1.8, label="Quadratic bound")
    a.set(
        xlim=(0, 2.03),
        ylim=(0, 2.06),
        xticks=[0, 0.5, 1, 1.5, 2],
        yticks=[0, 0.5, 1, 1.5, 2],
        xlabel="Sum of off-diagonal moduli s",
        ylabel="Robustness r",
    )
    a.legend(loc="upper left", fontsize=10.7)
    a.scatter([1, 2], [0.5, 2], s=48, c=ink, ec=paper, zorder=4, clip_on=False)
    finish(f, "coherence")


def polygon():
    f, p = pad(3.58, 10.7)
    A = [(0.74, 0.62), (0.74, 1.95)]
    B = [(4.22, 0.62), (4.22, 1.95)]
    C = [(2.48, 2.73)]
    for i in range(2):
        for j in range(2):
            line(p, A[i], B[j], slate, 1.6)
        for q in (A, B):
            line(p, q[i], C[0], rust, 1.6)
    for pts, c in zip([A, B, C], (sea, blue, rust)):
        for x in pts:
            dot(p, x, c, 0.145, c)
    label(p, 2.48, 3.29, "Eight scanned transitions", 13.25, ink, bold=True)
    label(p, 2.48, 0.10, "Missing pairs stay within groups", 11, slate)
    line(p, (5.35, 0.14), (5.35, 3.4), grey, 1)
    # Equal sides 2,2 and base 1, scaled by 1.13.
    pts = np.array([[7.36, 0.48], [8.49, 0.48], [7.925, 0.48 + 1.13 * sqrt(15) / 2]])
    for j, c in enumerate((rust, blue, sea)):
        q = pts[j]
        t = pts[(j + 1) % 3]
        n = 1 if j == 0 else 2
        for v in range(n):
            s = q + (t - q) * v / n
            e = q + (t - q) * (v + 1) / n
            p.annotate(
                "",
                xy=e,
                xytext=s,
                arrowprops=dict(
                    color=c, arrowstyle="-|>", lw=2, mutation_scale=14, shrinkA=0.1, shrinkB=0
                ),
            )
    label(p, 7.93, 3.29, "Five unit directions", 13.25, ink, bold=True)
    label(p, 6.91, 1.56, "2", 13, sea, bold=True)
    label(p, 8.95, 1.56, "2", 13, blue, bold=True)
    label(p, 7.93, 0.13, "1", 13, rust, bold=True)
    finish(f, "polygon")


def cut():
    f, a = pad(3.29, 10.4)
    for j in range(2):
        dx = j * 5.4
        label(a, 2.5 + dx, 3.03, ["Direct scans", "Swap 1 and 2 first"][j], 14, ink, bold=True)
        box(a, 0.32 + dx, 0.22, 1.63, 2.32, mint)
        box(a, 2.83 + dx, 0.22, 1.63, 2.32, sky)
        c = np.array([1.13 + dx, 1.37])
        q = np.array([3.64 + dx, 1.93])
        u = np.array([3.64 + dx, 0.82])
        line(a, c, q, sea if j == 0 else rust, 2.4)
        if j == 0:
            line(a, c, u, sea, 2.4)
        for loc, k, col in [
            (c, 1 if j == 0 else 2, sea),
            (q, 0, blue),
            (u, 2 if j == 0 else 1, blue),
        ]:
            dot(a, loc, col, 0.245)
            label(a, *loc, str(k), 13, ink, bold=True, zorder=5)
        label(
            a, 2.37 + dx, 2.1, "01" if j == 0 else "02", 12, sea if j == 0 else rust, bold=True
        )
        if j == 0:
            label(a, 2.37, 0.62, "12", 12, sea, bold=True)
    finish(f, "cut")


def leaf():
    f, a = pad(3.08, 10.6)
    pts = [(3.4, 1.54), (0.44, 2.45), (0.44, 0.63), (6.37, 1.54), (9.56, 1.54)]
    for j in (1, 2, 3):
        line(a, pts[0], pts[j], slate if j < 3 else rust, 2.3)
    line(a, pts[3], pts[4], slate, 2.3)
    for j, t in enumerate(pts):
        c = sea if j in (0, 3) else blue
        dot(a, t, c, 0.13, c)
    label(a, 3.42, 2.54, "Root", 13.3, sea, bold=True)
    label(a, 3.43, 2.08, "(¼, ¼, ½)", 13.3, ink)
    label(a, 0.93, 2.93, "(0, ⅓, ⅔)", 13, blue)
    label(a, 0.93, 0.14, "(⅓, 0, ⅔)", 13, blue)
    label(a, 6.36, 2.08, "(⅜, ⅜, ¼)", 13.3, ink)
    label(a, 9.54, 2.08, "(½, ½, 0)", 13, blue)
    label(a, 4.92, 1.06, "Internal edge", 11.2, rust, bold=True)
    label(a, 6.82, 0.37, "Each step transfers ¼ of the squared mass.", 11.7, slate)
    finish(f, "leaf")


def cost():
    f, a = plt.subplots(figsize=(9.1, 2.7))
    d = np.arange(3, 21)
    a.plot(
        d, np.sqrt((d - 2) / (d - 1)), color=rust, lw=2, marker="s", ms=5, label="Best tree"
    )
    a.plot(d, (d - 1) / d, color=sea, lw=2.35, marker="o", ms=5, label="Full optimum")
    a.grid(axis="y", color=grey, lw=0.7)
    a.set(
        xticks=[3, 4, 6, 8, 10, 12, 14, 16, 18, 20],
        xlim=(2.7, 20.3),
        ylim=(0.63, 1.0),
        xlabel="Levels d",
        ylabel="Required visibility",
    )
    a.legend(loc="lower right", ncols=2, fontsize=11.4)
    a.text(8.6, 0.797, "Lower tolerates more attenuation", color=slate, fontsize=11.5)
    finish(f, "cost")


def triple():
    fixed = float(basic["amplitudes"][0])
    b, c = np.meshgrid(np.linspace(0, 1, 490), np.linspace(0, 1, 320))
    v = np.stack([np.full_like(b, fixed), b, c])
    x, y, z = np.sort(v, axis=0)
    prod = x * y * z
    K = np.where(
        x * (y + z) <= y * z,
        2 * (y + z),
        (x * y + y * z + x * z) ** 2 / np.maximum(2 * prod, 1e-30),
    )
    score = np.where(
        x * x * (y * y + z * z) <= y * y * z * z,
        np.hypot(y, z),
        ((y * z) ** 2 + (x * y) ** 2 + (x * z) ** 2) / np.maximum(2 * prod, 1e-30),
    )
    f, a = plt.subplots(figsize=(8.8, 3.16))
    a.contourf(
        b,
        c,
        np.where(score > 1, 3, np.where(K > 2, 2, 1)),
        levels=[0.5, 1.5, 2.5, 3.5],
        colors=[sky, mint, "#f0f3f5"],
    )
    a.contour(b, c, score, levels=[1], colors=[slate], linewidths=1.3)
    a.contour(b, c, K, levels=[2], colors=[sea], linewidths=2.05)
    a.scatter(
        [basic["amplitudes"][1]],
        [basic["amplitudes"][2]],
        color=rust,
        ec=paper,
        s=89,
        zorder=4,
    )
    a.text(0.1, 0.19, "Number ≤ 2 fits", fontsize=12, c=blue, fontweight="bold")
    a.text(0.067, 0.662, "Schmidt number 3 required", fontsize=12, c=sea, fontweight="bold")
    a.text(0.636, 0.87, "Infeasible", fontsize=12, c=slate, fontweight="bold")
    a.annotate(
        "Observed",
        xy=(0.477, 0.478),
        xytext=(0.618, 0.545),
        fontsize=11.4,
        fontweight="bold",
        c=rust,
        arrowprops=dict(arrowstyle="-", color=rust),
    )
    a.set(
        xlabel="01 amplitude   ·   fixed 12 amplitude 0.56234",
        ylabel="02 amplitude",
        xlim=(0, 1),
        ylim=(0, 1),
    )
    finish(f, "triple")


if __name__ == "__main__":
    for draw in (
        cover,
        flags,
        curves,
        gain,
        split,
        pairs,
        budget,
        tilt,
        match,
        site,
        phase,
        coherence,
        polygon,
        cut,
        leaf,
        cost,
        triple,
    ):
        draw()
        print(draw.__name__, flush=True)
