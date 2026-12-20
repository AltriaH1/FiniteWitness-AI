"""Frozen sign-only analysis of Zenodo 15205139, scan 5722.

Use --check for inputs generated in memory. Supply a checked MAT file for data.
The default reads no data. Requires NumPy. Real data also require h5py.
"""
from __future__ import annotations
from pathlib import Path
import argparse
import hashlib
import json
import numpy as np

SHA = "6f891f503be8ab02e21da4187117267490d393a7840262c4fc6b2c284932cffd"
L = 49.0
T = np.arange(27) * 2.5
PITCH = 1.94650
JJ = np.arange(-8, 9)
CENTERS = JJ * PITCH
PAIR = np.column_stack(np.triu_indices(len(JJ), 7))
I, J = PAIR.T
DIFF, SUM = JJ[J] - JJ[I], JJ[I] + JJ[J]
D, R = DIFF * PITCH, SUM * PITCH + L
SPEED = np.arange(60, 301) / 100
SHIFT = np.arange(-6, 11) / 4
BETS = np.arange(100) / 100


def phase_bits(phi):
    if phi.shape != (27, 180, 33) or not np.isfinite(phi).all():
        raise ValueError("Unexpected shape or nonfinite phase. Stop.")
    s = np.sin(phi[:, :, 18 + JJ] - phi[:, :, 16 + JJ])
    return np.where(np.abs(s) > 1e-12, np.sign(s), 0.)


def load(path):
    import h5py
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != SHA:
        raise ValueError("Unexpected file digest")
    with h5py.File(path, "r") as m:
        if not np.allclose(m["times_si"][()].ravel()[1:] * 1000, T, atol=1e-6):
            raise ValueError("Unexpected times")
        if not np.allclose(m["z_si"][()].ravel() * 1e6, PITCH * np.arange(-17, 16),
                           atol=1e-5):
            raise ValueError("Unexpected positions")
        refs = m["phase_arr"][()].ravel()[1:]
        phases = np.array([m[x][()].T for x in refs])
    return phase_bits(phases)


def products(bits):
    return bits[:, :, I] * bits[:, :, J]


def kernel(x):
    d = (x + L) % (2 * L) - L
    return np.exp(-.5 * (d / 5.)**2)


def components(v, shift):
    # Inputs may be scalars or arrays of the same shape.
    q = 2 * np.asarray(v)[..., None, None] * (T[:, None] + np.asarray(shift)[..., None, None])
    return -(kernel(q - D) + kernel(q + D)), kernel(q - R) + kernel(q + R)


def centered(a):
    return a - a.mean(axis=-2, keepdims=True)


def choose(means):
    # Shape (time, pair), with no validation shots involved.
    a = centered(means)
    values = []
    for v in SPEED:
        direct, reflected = components(np.full_like(SHIFT, v), SHIFT)
        w = centered(direct + reflected)
        values.append(np.sum(w * a, axis=(-1, -2)) /
                      np.linalg.norm(w, axis=(-1, -2)))
    values = np.asarray(values)
    i, j = np.unravel_index(values.argmax(), values.shape)
    return float(SPEED[i]), float(SHIFT[j]), float(values[i, j])


def project(a, groups):
    out = centered(a)
    for group in np.unique(groups):
        idx = groups == group
        out[:, idx] -= out[:, idx].mean(axis=1, keepdims=True)
    assert np.max(abs(out.mean(axis=0))) < 1e-11
    assert max(np.max(abs(out[:, groups == g].mean(axis=1)))
               for g in np.unique(groups)) < 1e-11
    return out / np.max(np.sum(abs(out), axis=1))


def contrasts(v, shift):
    direct, reflected = components(v, shift)
    # Remove arbitrary dependence on the OTHER geometric coordinate.
    return dict(direct=project(direct, SUM), reflected=project(reflected, DIFF))


def scores(y, w):
    return np.sum(y * w[:, None, :], axis=-1)


def log_e(a, beta):
    if not np.max(np.abs(a)) <= 1 + 1e-12:
        raise ArithmeticError("score out of bounds")
    return float(np.log1p(beta * a).sum())


def fit(train):
    v, delta, val = choose(train.mean(axis=1))
    out = dict(speed=v, shift=delta, training_objective=val)
    for name, w in contrasts(v, delta).items():
        a = scores(train, w)
        bets = [log_e(a, b) for b in BETS]
        k = int(np.argmax(bets))
        out[name] = dict(bet=float(BETS[k]), training_log_e=bets[k],
                         training_mean=float(a.mean()))
    return out


def evaluate(y, fitted):
    out = {}
    for name, w in contrasts(fitted["speed"], fitted["shift"]).items():
        a = scores(y, w)
        b = fitted[name]["bet"]
        le = log_e(a, b)
        out[name] = dict(mean=float(a.mean()), log_e=le, passes=bool(le >= np.log(200)),
                         positive_times=int((a.mean(axis=1) > 0).sum()),
                         mean_by_time=a.mean(axis=1).tolist())
    out["both_pass"] = all(out[name]["passes"] for name in ("direct", "reflected"))
    return out


def run(bits):
    if bits.shape != (len(T), 180, 17) or not np.isin(bits, [-1, 0, 1]).all():
        raise ValueError("Unexpected input")
    train = products(bits[:, :90])
    fitted = fit(train)
    test = products(bits[:, 90:])
    evaluation = evaluate(test, fitted)
    v, offset, val = choose(test.mean(axis=1))
    return dict(n_ties=int((bits == 0).sum()), pairs=len(D), fitted=fitted,
                held_out=evaluation, descriptive_test_peak=[v, offset, val])


def check():
    assert len(D) == 55 and len(T) == 27
    rng = np.random.default_rng(20261220)
    phi = rng.uniform(-2, 2, (27, 180, 33))
    bits = phase_bits(phi)
    assert np.array_equal(bits, phase_bits(phi + 2 * np.pi * rng.integers(-4, 4, phi.shape)))
    v, delta = 1.63, .75
    direct, reflected = components(v, delta)
    assert choose(direct + reflected)[:2] == (v, delta)
    for w, group, other in [(contrasts(v, delta)["direct"], SUM, reflected),
                             (contrasts(v, delta)["reflected"], DIFF, direct)]:
        nuisance = rng.normal(size=(1, len(I))) + rng.normal(size=(27, 100))[:, group + 20]
        assert abs(np.sum(w * nuisance)) < 1e-10
        assert abs(np.sum(w * other)) < 1e-10
        assert abs(np.sum(w * (direct + reflected))) > .01
    noise = rng.choice([-1, 1], (27, 180, 17))
    result = run(noise)
    assert not result["held_out"]["both_pass"]
    mock = np.broadcast_to(.24 * (direct + reflected)[:, None, :], (27, 180, len(D)))
    pred = fit(mock[:, :90])
    assert evaluate(mock[:, 90:], pred)["both_pass"]
    print("Synthetic checks passed. No experimental phases read.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--check", action="store_true")
    choice.add_argument("--data", type=Path)
    args = parser.parse_args()
    if args.check:
        check()
    else:
        print(json.dumps(run(load(args.data)), indent=2, allow_nan=False))
