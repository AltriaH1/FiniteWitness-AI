"""Reconstruct the 12 simultaneous pairs of Fig. 2 of Lib et al. in NumPy.

CC BY 4.0 data: https://doi.org/10.5281/zenodo.21612351 (v1).
Only the two fixed numerical files are read, no third-party code or pickle.
See Clock-array-plan.md for the frozen statistics and their limitations.
"""

from pathlib import Path
import hashlib
import io
import json
import sys
import zipfile

import numpy as np

ROOT = Path(__file__).resolve().parent
LABELS = ("12", "01", "02")
SHA = {
    "parity_scan": "a0dc8a623b238e36aaac2aba61474e13c8e0c9e89e8c3f9cfad8e8c3be4d2c39",
    "population": "1760ff0948232bd008547a31784d5a484111a6e37955d1b260c90b9a6dfa532d",
}
ARCHIVE = "1fa681bcce17a8d1cece0bb174da59ab9b82ec964cae63405fb3fc4f44bc3269"


def read_arrays(path=None):
    if path is None:
        path = ROOT / "qutrit_lib_data_local.zip"
    path = Path(path)
    if not path.is_dir():
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != ARCHIVE:
            raise ValueError("unexpected archive")
    res = []
    for name, h in SHA.items():
        fn = name + "_data.npz"
        if path.is_dir():
            raw = (path / fn).read_bytes()
        else:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                raw = z.read("data availability/Fig2/data/" + fn)
        if hashlib.sha256(raw).hexdigest() != h:
            raise ValueError(fn)
        with np.load(io.BytesIO(raw), allow_pickle=False) as d:
            occ = d["occupation"]
            assert occ.dtype == np.bool_
            if name == "parity_scan":
                idx = d["iteration"]
                assert np.array_equal(np.sort(idx), np.arange(45))
                occ = occ[np.argsort(idx)]
                assert occ.shape == (45, 31, 5, 24)
            else:
                assert occ.shape == (1, 608, 5, 24)
            res.append(occ)
    return tuple(res)


def encode(frames):
    """Return 3*first+second, -1 after incomplete readout, -2 if not loaded."""
    ok = frames[:, :, 1, :]
    valid = np.sum(frames[:, :, 2:, :], axis=2) == 1
    digit = 2 * frames[:, :, 3, :] + frames[:, :, 4, :]
    first, second = np.split(digit, 2, axis=-1)

    def both(a):
        return np.all(a.reshape(*a.shape[:-1], 2, 12), axis=-2)

    return np.where(both(ok), np.where(both(valid), 3 * first + second, -1), -2)


def parity(q):
    # each row gives the value for joint outcomes 00,01,...,22
    m = np.array(
        [
            [0, 0, 0, 0, 1, -1, 0, -1, 1],
            [1, -1, 0, -1, 1, 0, 0, 0, 0],
            [1, -1, 0, -1, 1, 0, 0, 0, 0],
        ]
    )
    return m[np.arange(len(q))[:, None, None] % 3, q.clip(min=0)] * (q >= 0)


def avg(y, ok, axis):
    n = ok.sum(axis=axis)
    return y.sum(axis=axis) / np.maximum(n, 1)


def design(n=15, start=0):
    a = np.arange(start, start + n) * (2 * np.pi / 14)
    return np.column_stack([np.ones(n), np.cos(2 * a), np.sin(2 * a)])


def coefs(mean):
    n = len(mean) // 3
    return np.linalg.lstsq(design(n), mean.reshape(n, -1), rcond=None)[0].reshape(
        3, 3, *mean.shape[1:]
    )


def columns(x):
    return np.stack([x.mean(), *x.reshape(-1, 3).mean(axis=0)])


def paired_cov(ys):
    s = ys.sum(axis=-2)
    return ((s * s).sum(axis=-1) - (ys * ys).sum(axis=(-2, -1))) / (2 * 31 * 66)


def site_stat(y, ok):
    phases = []
    for i in (0, 21):
        a, b = (u[i : i + 21] for u in [y, ok])
        _, c, s = coefs(avg(a, b, 1))
        _, p, q = coefs(avg(a, b, (1, 2)))
        theta = np.arctan2(q, p)
        v = s * np.cos(theta[:, None]) - c * np.sin(theta[:, None])
        phases.append(v - v.mean(axis=-1, keepdims=True))
    return np.array(phases)


def primary(q, trials=19999):
    y = parity(q)
    ok = q >= 0
    mn = avg(y, ok, (1, 2))
    offset, c, s = coefs(mn)
    delta = np.arctan2(s, c)
    angle = 2 * np.pi * np.arange(15) / 14
    w = (-np.cos(4 * angle[:, None] - 2 * delta[None, :])).ravel()
    resid = (y - avg(y, ok, 1)[:, None, :]) * ok
    resid = np.ascontiguousarray(resid.transpose(0, 2, 1))
    C = paired_cov(resid)
    a, b = site_stat(y, ok)
    siteprod = (a * b).sum(axis=-1)
    obs = np.array([C.mean(), np.mean(C * w), siteprod.sum()])
    null = np.empty((trials, 3))
    # The residuals including structural zeros are permuted separately.
    rng = np.random.Generator(np.random.PCG64(70101))
    for i in range(0, trials, 48):
        k = min(48, trials - i)
        vals = rng.permuted(np.broadcast_to(resid, (k, *resid.shape)), axis=-1)
        cn = paired_cov(vals)
        null[i : i + k, 0] = cn.mean(axis=-1)
        null[i : i + k, 1] = (cn * w).mean(axis=-1)
    rng = np.random.Generator(np.random.PCG64(70102))
    perm = rng.permuted(np.broadcast_to(np.arange(12), (trials, 12)), axis=-1)
    null[:, 2] = np.sum(a[:, None, :] * b[:, perm], axis=(0, 2))
    # count floating ties conservatively
    extreme = (null >= obs - 2e-14).sum(axis=0)
    return dict(
        order=["combined", *LABELS],
        shots=q.shape[:2],
        loaded=int((q != -2).sum()),
        accepted=int(ok.sum()),
        cell_missing=int((ok.sum(axis=1) == 0).sum()),
        min_accepted=int(ok.sum(axis=1).min()),
        pooled_fit=[offset, c, s, np.hypot(c, s), delta],
        cov=columns(C),
        slope=columns(C * w),
        site=np.r_[siteprod.sum(), siteprod],
        halves=[
            dict(cov=columns(C[r]), slope=columns((C * w)[r]))
            for r in (slice(None, 21), slice(21, 42))
        ],
        series=C,
        weights=w,
        site_vectors=[a, b],
        primary=obs,
        null_sd=null.std(axis=0, ddof=1),
        trials=trials,
        extreme=extreme,
        p=(1 + extreme) / (trials + 1),
        family_p=np.minimum(1, 3 * (1 + extreme) / (trials + 1)),
    )


def asvars(results):
    return json.dumps(
        results, ensure_ascii=False, indent=2, allow_nan=False, default=lambda x: x.tolist()
    )


def main():
    if not __debug__:
        raise RuntimeError("run with assertions")
    parity_raw, pop = read_arrays(sys.argv[1] if len(sys.argv) > 1 else None)
    q = encode(parity_raw)
    r = encode(pop)
    res = primary(q)
    res.update(
        pop_valid=int((r >= 0).sum()),
        pop_loaded=int((r != -2).sum()),
        pop_counts=np.bincount(r[r >= 0], minlength=9),
    )
    print(asvars(res))


if __name__ == "__main__":
    main()
