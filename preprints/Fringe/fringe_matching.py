"""Withhold pair labels from the ranking. All shots. No loading condition.

The acquisition design and other aggregate results were known. See
Fringe-matching.md. Strict separation is a diagnostic only.
"""

from fractions import Fraction
import hashlib, sys, io, zipfile
from pathlib import Path
import numpy as np
from clock_array import asvars, read_arrays, ROOT, ARCHIVE

tables = {
    "fixed_phase": "b1f44af7559150c94bfb2d95aab007ed014b7f3874ed2c0dbd613b8743b19042",
    "scan_01": "fd0d58a0b62662ac81590e07d5f9a2d1538ec4d1e03d6692fb5b4cc29bc5bfc2",
    "scan_12": "e10dd7c04216c27f5cc1a1d209a6602bceeca8196c3e815b904b76f8841fda40",
}


def ranking(raw):
    # Signed squared correlations are rational numbers, ordered as correlations.
    a = raw.reshape(-1, 24).astype(np.int64)
    n = len(a)
    count = a.sum(0)
    G = n * (a.T @ a) - np.outer(count, count)
    bad = list(map(int, np.flatnonzero(G.diagonal() == 0)))
    if bad:
        return dict(strict=False, constant_columns=bad)

    def key(i, j):
        g = int(G[i, j])
        return Fraction(g * abs(g), int(G[i, i]) * int(G[j, j]))

    pairs = sorted(
        [(key(i, j), i, j) for i in range(24) for j in range(i + 1, 24)], reverse=True
    )

    def convert(x):
        return np.sign(float(x)) * np.sqrt(float(abs(x)))

    # Compare with the declared labels only after the ranking.
    pos = min(z for z, i, j in pairs if j - i == 12)
    neg = max(z for z, i, j in pairs if j - i != 12)
    return dict(
        n=n,
        strict=pos > neg,
        min_true=convert(pos),
        max_false=convert(neg),
        gap=convert(pos) - convert(neg),
        within_top12=sum(j - i == 12 for z, i, j in pairs[:12]),
        top12=[[i, j] for z, i, j in pairs[:12]],
    )


def other(path, key):
    p = Path(path) if path else ROOT / "qutrit_lib_data_local.zip"
    f = key + "_data.npz"
    if p.is_dir():
        b = (p / f).read_bytes()
    else:
        data = p.read_bytes()
        assert hashlib.sha256(data).hexdigest() == ARCHIVE
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            b = z.read("data availability/Fig3Fig4/data/raw/" + f)
    assert hashlib.sha256(b).hexdigest() == tables[key]
    with np.load(io.BytesIO(b), allow_pickle=False) as z:
        return z["occupation_all"]


def report(path=None):
    scan, pop = read_arrays(path)
    data = dict(parity_scan=scan, population=pop)
    data.update({name: other(path, name) for name in tables})
    return {
        name: {str(i): ranking(raw[:, :, i, :]) for i in (2, 3, 4)}
        for name, raw in data.items()
    }


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    print(asvars(report(sys.argv[1] if len(sys.argv) > 1 else None)))
