"""One-bit contrasts, loading controls, row resampling and order sensitivities."""

import sys
import numpy as np
from clock_array import read_arrays, asvars
from fringe_evidence import design, tables, search


def coeff(y, r):
    # Cannot use a mean of row parities averaged with equal weight. Keep
    # the denominator for each setting and form one ratio within it.
    t = y.sum(-1)
    n = r.sum(-1)
    assert np.min(n) > 0
    u = t / n
    return u, u @ np.linalg.pinv(design()).T


def summary(y, r):
    u, b = coeff(y, r)
    a = np.linalg.norm(b[..., 1:3], axis=-1)
    v = np.linalg.pinv(design())[1:3]
    D = b[..., 1:3] / a[..., None] @ v
    f = (y - r * u[..., None]) / r.mean(-1, keepdims=True)
    var = f.var(-1, ddof=1) / y.shape[-1]
    return dict(
        coefficients=b,
        amplitudes=a,
        S=a.sum(),
        linear_se=np.sqrt((var * D**2).sum()),
        means=u,
        row_se=np.sqrt(var),
    )


def boot(y, r, seed=70121, B=20000):
    point = summary(y, r)
    g = np.random.Generator(np.random.PCG64(seed))
    more = []
    for i in range(0, B, 96):
        ids = g.integers(31, size=(min(B - i, 96), 3, 14, 31))
        a = np.arange(3)[None, :, None, None]
        b = np.arange(14)[None, None, :, None]
        new_y = y[a, b, ids]
        new_r = r[a, b, ids]
        _, c = coeff(new_y, new_r)
        A = np.linalg.norm(c[:, :, 1:3], axis=-1)
        more.append(np.column_stack((A, A.sum(1), A[:, 0] + A[:, 1])))
    v = np.concatenate(more)
    return dict(
        point=point,
        seed=seed,
        trials=len(v),
        order=["12", "01", "02", "S", "12+01"],
        sd=v.std(axis=0, ddof=1),
        mean=v.mean(0),
        percentile=np.quantile(v, [0.025, 0.5, 0.975], axis=0),
    )


def order_sensitivity(y, r):
    starts = []
    for s in (1, -1):
        for i in range(31):
            ix = (i + s * np.arange(31)) % 31
            t = search(y[:, :, ix] / 12, r[:, :, ix] / 12)
            starts.append([s, i, t["lower_log"], t["bound_05"], t["bound_3072"]])
    a = np.array(starts)
    assert np.isfinite(a).all()
    # Average of the log lower bounds is valid via Jensen under a hypothesis
    # supporting every order in this finite list. These replays share data.
    ans = dict(
        mean_log=a[:, 2].mean(),
        log_min_median_max=np.quantile(a[:, 2], [0, 0.5, 1]),
        endpoint_min_median_max=np.quantile(a[:, 3], [0, 0.5, 1]),
        cases=starts,
    )
    return ans


def controls(raw, loading):
    y, r = tables(raw, not loading)
    p = raw[:, :, 4, :]
    f = raw[:, :, 1, :]
    valid = (f[:, :, :12] & f[:, :, 12:]) if loading else np.ones_like(f[:, :, :12])
    z = (1 - 2 * (p[:, :, :12] != p[:, :, 12:])) * valid
    loaded = f[:, :, :12] & f[:, :, 12:]
    multi = raw[:, :, 2:, :].sum(axis=2)
    good = loaded & (multi[:, :, :12] == 1) & (multi[:, :, 12:] == 1)

    def f14(z):
        return z.reshape(15, 3, 31).transpose(1, 0, 2)[:, :14, :]

    jack = []
    for s in range(12):
        v = summary(y[:, :14] - f14(z[:, :, s]), r[:, :14] - f14(valid[:, :, s].astype(int)))
        jack.append(v["S"])

    def scan(y, r):
        return summary(y[:, :14], r[:, :14])["S"]

    def paired(offset):
        mu = y[:, offset : offset + 7].sum(2) / r[:, offset : offset + 7].sum(2)
        return mu @ np.exp(2j * np.pi * np.arange(7) / 7) * 2 / 7

    u = paired(0)
    v = paired(7)
    cross_ab = np.real(np.conj(u) / abs(u) * v)
    cross_ba = np.real(np.conj(v) / abs(v) * u)
    # Contributions on the same full-slot normalization. Component norms
    # do not add. A projection on the total direction does.
    A = coeff(y[:, :14], r[:, :14])[1][:, 1:3]
    A0 = coeff(f14((z * good).sum(2)), r[:, :14])[1][:, 1:3]
    proj = (A0 * A).sum(1) / np.linalg.norm(A, axis=1)
    out = dict(
        projection_total=np.linalg.norm(A, axis=1),
        projection_onehot=proj,
        projection_other=np.linalg.norm(A, axis=1) - proj,
        extra_count=int((valid & ~good)[:42].sum()),
        onehot_count=int(good[:42].sum()),
        halves=[scan(y[:, :, s], r[:, :, s]) for s in (slice(15), slice(15, None))],
        no_site=jack,
        matched_sevens=[abs(u), abs(v)],
        cross_projections=[cross_ab, cross_ba],
        alternate_image=[scan(*tables(raw, not loading, frame=k)) for k in (2, 3, 4)],
    )
    ua = y.sum(2) / r.sum(2)
    _, b = coeff(y[:, :14], r[:, :14])
    yfit = b @ design().T
    vrow = (y - r * ua[:, :, None]) / r.mean(2, keepdims=True)
    se = vrow.std(2, ddof=1) / np.sqrt(31)
    out["duplicate_z"] = (ua[:, 14] - ua[:, 0]) / np.hypot(se[:, 0], se[:, 14])
    out["lack_fit_std_max"] = (abs(yfit - ua[:, :14]) / se[:, :14]).max(axis=1)
    v15 = np.arange(15) * np.pi / 7
    X15 = np.column_stack(
        (v15 * 0 + 1, np.cos(2 * v15), np.sin(2 * v15), np.cos(v15), np.sin(v15))
    )
    out["S_all15"] = np.linalg.norm((ua @ np.linalg.pinv(X15).T)[:, 1:3], axis=1).sum()
    # Analyze the last bit even with no loading mask on pair labels.
    i, j = np.triu_indices(24, 1)
    x = 1 - 2 * (p[:42, :, i] != p[:42, :, j])
    mask = f[:42, :, i] & f[:42, :, j] if loading else np.ones_like(x, dtype=bool)
    t = (x * mask).sum(1) / mask.sum(1)
    w = np.abs(
        np.einsum(
            "k,koc->oc", np.exp(2j * np.pi * np.arange(14) / 7) / 7, t.reshape(14, 3, -1)
        )
    )
    test = j - i == 12
    out.update(
        min_actual=w[:, test].sum(0).min(),
        max_unpaired=w[:, ~test].sum(0).max(),
        individual=w[:, test],
        abs_phase_total=w.sum(0),
        edge_min=w[:, test].min(1),
        edge_false_max=w[:, ~test].max(1),
    )
    return out


def report(path=None):
    raw, _ = read_arrays(path)
    results = {}
    for key in ("loaded", "all"):
        y, r = tables(raw, key == "all")
        y = y[:, :14]
        r = r[:, :14]
        results[key] = dict(
            bootstrap=boot(y, r),
            sensitivity=controls(raw, key == "loaded"),
            replays=order_sensitivity(y, r),
        )
    return results


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    print(asvars(report(sys.argv[1] if len(sys.argv) > 1 else None)))
