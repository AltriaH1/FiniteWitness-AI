"""Disk overlap prediction for a fixed optical-tweezers recording.

--check uses synthetic displacements. --data accepts the single ZIP named in
the protocol. It checks the archive before reading an HDF5 member into a
temporary file. No code from the data source is run. Inputs are never edited.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import zipfile
import numpy as np

MD5 = "8d2cd9f526021f8aaafd7d3a858a7945"
SIZE = 336923610
PERIOD = 16000
LAGS = (1, 2, 5, 10, 20, 40, 80, 160, 320)
WINDOWS = ((1000, 3000), (6500, 9500))


def theory(c):
    c = np.clip(c, -1., 1.)
    return .5 + (np.arcsin(c) - np.sqrt(np.maximum(0., 1 - c*c))) / np.pi


def length2(x):
    return np.sum(x*x, axis=-1)


def lens(u, v):
    # Disks with diameters (0,u) and (0,v). Return four times the area.
    # Equivalently use circles with centers u,v and radii |u|,|v|.
    r2, s2 = length2(u), length2(v)
    r, s = np.sqrt(r2), np.sqrt(s2)
    dist = np.sqrt(length2(u - v))
    contain = dist <= np.abs(r - s)
    inside = (dist < r + s) & ~contain & (r*s > 0)
    den = np.where(inside, dist, 1.)
    a = np.divide(r2 - s2 + dist**2, 2*den*np.where(inside, r, 1.))
    b = np.divide(s2 - r2 + dist**2, 2*den*np.where(inside, s, 1.))
    cross = np.abs(u[..., 0]*v[..., 1] - u[..., 1]*v[..., 0])
    seg = (r2*np.arccos(np.clip(a, -1., 1.))
           + s2*np.arccos(np.clip(b, -1., 1.)) - cross)
    whole = np.pi * np.minimum(r2, s2)
    return np.where(contain, whole, np.where(inside, np.clip(seg, 0., whole), 0.))


def totals(x, h):
    # Columns are left/right squared norms, inner product and 4*area/pi.
    middle = x[:, h:-h]
    u, v = x[:, :-2*h] - middle, x[:, 2*h:] - middle
    return np.stack([length2(u).sum(1), length2(v).sum(1),
                     (u*v).sum((1, 2)), lens(u, v).sum(1)/np.pi], axis=-1)


def ratio(sums):
    xx, yy, xy, a = np.moveaxis(sums, -1, 0)
    denom = .5 * (xx + yy)
    if np.any(denom <= 0):
        raise ValueError("Zero total displacement")
    return xy/denom, a/denom


def compare(train, test):
    c, _ = ratio(train)
    ch, obs = ratio(test)
    pred = theory(c)
    diff = obs - pred
    return dict(c_train=c.tolist(), c_test=ch.tolist(), predicted=pred.tolist(),
                observed=obs.tolist(), error=diff.tolist(),
                max_abs_error=float(abs(diff).max()),
                passes=bool(abs(diff).max() <= .010),
                max_abs_iid_error=float(abs(obs - theory(0.)).max()))


def raw_groups(hdf):
    root = hdf["measurement_datum/planned_displacement_of_trapped_bead"]
    names = sorted(root.keys())
    if not names:
        raise ValueError("No displacements")
    for name in names:
        group = root[name]
        obs = [group[x] for x in ("displacement_x", "displacement_y", "sum_signal_in_light")]
        n = obs[0].size
        if n < PERIOD * 2 or not all(x.size == n and x.ndim in (1, 2)
                                      and max(x.shape) == n for x in obs):
            raise ValueError("Unexpected raw shapes. Stop.")
        yield name, obs, n // PERIOD


def segment(dataset, start, stop):
    if dataset.ndim == 2 and dataset.shape[0] == 1:
        result = dataset[0, start:stop]
    else:
        result = dataset[start:stop]
    return np.asarray(result, dtype=float).ravel()


def aggregate(obs, lo, hi):
    out = np.zeros((len(WINDOWS), len(LAGS), hi-lo, 4))
    for a in range(lo, hi, 20):
        b = min(hi, a+20)
        block = np.stack([segment(x, a*PERIOD, b*PERIOD).reshape(-1, PERIOD)
                          for x in obs], axis=-1)
        for w, (left, right) in enumerate(WINDOWS):
            z = block[:, left:right]
            if not np.isfinite(z).all() or (z[..., 2] == 0).any():
                raise ValueError("Nonfinite data or zero normalizer. Stop.")
            x = z[..., :2] / z[..., 2, None]
            for j, h in enumerate(LAGS):
                out[w, j, a-lo:b-lo] = totals(x, h)
    if not np.isfinite(out).all():
        raise ValueError("Nonfinite totals")
    return out


def run(hdf, cache=None):
    selected = list(raw_groups(hdf))
    count = {name: n for name, obs, n in selected}
    by_group = {}
    train = np.zeros((len(LAGS), 4))
    test = np.zeros_like(train)
    for name, obs, n in selected:
        a = aggregate(obs, 0, n//2)
        train += a.sum((0, 2))
        by_group[name] = a
    for name, obs, n in selected:
        b = aggregate(obs, n//2, n)
        test += b.sum((0, 2))
        if cache is not None:
            np.savez_compressed(cache / ("sums_" + str(list(count).index(name)) + ".npz"),
                                name=name, train=by_group[name], test=b)
    return dict(periods=count, lags=list(LAGS), **compare(train, test))


def from_archive(path, cache=None):
    import h5py
    if path.stat().st_size != SIZE:
        raise ValueError("Unexpected file size")
    digest = hashlib.md5()
    with path.open("rb") as src:
        for block in iter(lambda: src.read(2**20), b""):
            digest.update(block)
    if digest.hexdigest() != MD5:
        raise ValueError("Unexpected file digest")
    if cache is not None:
        cache.mkdir(exist_ok=True, parents=True)
    with zipfile.ZipFile(path) as z:
        members = [i for i in z.infolist() if i.filename.lower().endswith((".hdf5", ".h5"))
                   and not i.filename.startswith(("__MACOSX/", "."))]
        if len(members) != 1 or members[0].file_size > 2_000_000_000:
            raise ValueError("Unexpected HDF5 member list. Stop.")
        with tempfile.TemporaryFile() as tmp:
            with z.open(members[0]) as src:
                shutil.copyfileobj(src, tmp, length=2**20)
            tmp.seek(0)
            with h5py.File(tmp, "r") as f:
                return run(f, cache)


def check():
    x = np.array([[1., 0.], [0., 0.], [1., 0.], [1., 0.], [1., 0.]])
    y = np.array([[0., 1.], [1., 0.], [-1., 0.], [1., 0.], [.5, 0.]])
    assert np.allclose(lens(x, y), [np.pi/2-1, 0., 0., np.pi, np.pi/4])
    rng = np.random.default_rng(271828)
    for c in (-.8, -.25, 0., .3, .9):
        u = rng.standard_normal((160000, 2))
        v = c*u + np.sqrt(1-c*c)*rng.standard_normal(u.shape)
        for a in (u, v):
            a[:, 0] *= 2.5
        area = lens(u, v).mean() / (np.pi * (.5*(length2(u) + length2(v))).mean())
        assert abs(area - theory(c)) < .004
    # Fast small mock test of both period windows and holdout order.
    group = dict(displacement_x=rng.normal(size=(PERIOD*6, 1)),
                 displacement_y=rng.normal(size=(1, PERIOD*6)),
                 sum_signal_in_light=np.ones(PERIOD*6))
    out = run({"measurement_datum/planned_displacement_of_trapped_bead": {"demo": group}})
    assert out["periods"]["demo"] == 6 and len(out["observed"]) == 9
    assert abs(theory(0.) - (.5-1/np.pi)) < 1e-14
    print("Synthetic checks passed. No experimental displacements read.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--check", action="store_true")
    choice.add_argument("--data", type=Path)
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    if args.check:
        check()
    else:
        print(json.dumps(from_archive(args.data, args.cache), indent=2, allow_nan=False))
