"""Keep the initial loading denominator while tracing ambiguous outcomes.

The incomplete subset is defined from outcomes and is not a state ensemble.
The projections are components of one score, never separate state claims.
"""

import numpy as np
import sys
from clock_array import read_arrays, asvars


def signed(raw):
    t = raw[:42]
    a, b = np.split(t, 2, axis=3)
    good = a[:, :, 1, :] & b[:, :, 1, :]
    v, w = a[:, :, 2:, :].sum(2), b[:, :, 2:, :].sum(2)
    qc = (v == 1) & (w == 1)
    categories = [
        qc,
        (v == 0) & (w == 1),
        (v == 1) & (w == 0),
        (v == 0) & (w == 0),
        (v > 1) | (w > 1),
    ]
    assert np.all(np.sum(categories, axis=0) == 1)
    sign = 1 - 2 * (a[:, :, 4, :] != b[:, :, 4, :])

    def re(z):
        return z.reshape(14, 3, 31).transpose(1, 0, 2)

    n = re(good.sum(2))
    vals = np.stack([re((sign * good * c).sum(2)) for c in categories])
    ns = np.stack([re((good * c).sum(2)) for c in categories])
    assert np.array_equal(ns.sum(0), n)
    return vals, n, ns


def modes(y, n):
    # y shape (..., 5, 3, 14) and n shape (..., 3, 14)
    ratio = y / n[..., None, :, :]
    return (ratio @ np.exp(2j * np.pi * np.arange(14) / 7)) / 7


def analy(y, n):
    g = modes(y, n)
    total = g.sum(-2)
    direction = total / abs(total)
    projs = (g * direction.conj()[..., None, :]).real
    return dict(
        total=abs(total),
        components=projs,
        individual_norms=abs(g),
        individual_complex=np.stack([g.real, g.imag], -1),
        direction=np.angle(direction),
        incomplete_norm_squared=(total - g[..., 0, :]).real ** 2
        + (total - g[..., 0, :]).imag ** 2,
    )


def metrics(y, n):
    g = modes(y, n)
    total = g.sum(-2)
    u = total / abs(total)
    proj = (g * u.conj()[..., None, :]).real.sum(-1)
    S = abs(total).sum(-1)
    A = abs(g[..., 0, :]).sum(-1)
    return np.concatenate([np.stack([S, A, S - A, S - proj[..., 0]], axis=-1), proj], axis=-1)


def check(path=None, trials=20000):
    y, n, ns = signed(read_arrays(path)[0])
    t = y.sum(-1)
    v = n.sum(-1)
    detail = analy(t, v)
    stat = metrics(t, v)
    depth = np.arange(31) < 15
    cross = []
    for s in (depth, ~depth):

        def parts(a):
            return modes(y[..., a].sum(-1), n[..., a].sum(-1))

        train = parts(s).sum(0)
        test = parts(~s)
        cross.append((test * (train / abs(train)).conj()).real.sum(-1))
    rng = np.random.Generator(np.random.PCG64(70122))
    y = y.transpose(1, 2, 3, 0)
    a = np.arange(3)[None, :, None, None]
    b = np.arange(14)[None, None, :, None]
    samples = []
    for start in range(0, trials, 64):
        ix = rng.integers(31, size=(min(64, trials - start), 3, 14, 31))
        yy = y[a, b, ix].sum(3).transpose(0, 3, 1, 2)
        nn = n[a, b, ix].sum(3)
        samples.append(metrics(yy, nn))
    scores = np.concatenate(samples)
    assert np.isfinite(scores).all()
    return dict(
        categories=[
            "one_hot",
            "left_dark_only",
            "right_dark_only",
            "both_dark",
            "any_multiple",
        ],
        counts_by_edge=ns.sum((2, 3)),
        counts=ns.sum((1, 2, 3)),
        by_edge=detail,
        order=[
            "all",
            "one_hot_norm",
            "difference",
            "incomplete_projection",
            "one_hot",
            "left_dark_only",
            "right_dark_only",
            "both_dark",
            "any_multiple",
        ],
        point=stat,
        held_out_projections=cross,
        replicates=trials,
        bootstrap_sd=scores.std(0, ddof=1),
        percentile=np.quantile(scores, [0.025, 0.975], axis=0),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    print(asvars(check(sys.argv[1] if len(sys.argv) > 1 else None)))
