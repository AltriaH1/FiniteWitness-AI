"""Whole-record bootstrap, parity and loss checks for figure 2.

Clock-array-plan covers contrast and survival checks. Offset, lack of fit and
phase-blind envelopes are exploratory. These summaries are conditional on
exchangeability within each setting, with settings sampled independently.
"""

import numpy as np
import sys
from clock_array import (
    read_arrays,
    encode,
    design,
    parity,
    coefs,
    avg,
    paired_cov,
    columns,
    asvars,
)

off_diagonals = np.array([[5, 7], [1, 3], [2, 6]])


def summary(phase_means, population):
    beta = np.einsum(
        "ak,...kj->...aj",
        np.linalg.pinv(design(15)),
        phase_means.reshape(*phase_means.shape[:-1], 15, 3),
    )
    amplitude = np.linalg.norm(beta[..., 1:, :], axis=-2)
    S = amplitude.sum(axis=-1)
    P = population[..., ::4].sum(axis=-1)
    upper = (S + P) / 3
    lower = np.where(
        S >= P, P / 2 + np.sqrt(np.maximum(0, (S * S - P * P) / 12)), (2 * P + S) / 6
    )
    ceiling = population[..., off_diagonals].sum(axis=-1)
    gap = beta[..., 0, :] - ceiling
    tight = beta[..., 0, :] - 2 * np.sqrt(population[..., off_diagonals].prod(axis=-1))
    return np.concatenate(
        [
            amplitude,
            np.stack((P, S, upper, lower, upper - lower), axis=-1),
            beta[..., 0, :],
            ceiling,
            gap,
            gap.sum(axis=-1, keepdims=True),
            tight,
        ],
        axis=-1,
    )


def diagnostics(q, z):
    valid = q >= 0
    ok = q != -2
    y = parity(q)
    mean = avg(y, valid, (1, 2))
    yrow = y.sum(axis=2)
    nrow = valid.sum(axis=2)
    sd = (yrow - mean[:, None] * nrow).std(1, ddof=1) / nrow.mean(1) / np.sqrt(31)
    # Trend residuals measured in whole-row standard errors. Descriptive, not a p-value.
    X = design(15)
    fits = []
    for j in range(3):
        m = mean[j::3]
        e = sd[j::3]
        b = np.linalg.lstsq(X / e[:, None], m / e, rcond=None)[0]
        residual = (m - X @ b) / e
        fits.append(
            dict(
                coefs=b,
                normsq=residual @ residual,
                df=len(e) - 3,
                max_std_abs=abs(residual).max(),
            )
        )
    off, c, s = coefs(mean)
    phi = np.arctan2(s, c)
    w = (-np.cos(4 * np.pi / 7 * np.arange(15)[:, None] - 2 * phi[None, :])).reshape(-1)

    def control(v, elig):
        a = v.astype(float)
        diff = (a - avg(a, elig, 1)[:, None, :]) * elig
        C = paired_cov(diff.swapaxes(1, 2))
        x = avg(a, elig, (1, 2))
        b = coefs(x)
        return dict(
            rates=columns(x),
            range=[x.min(), x.max()],
            double_freq=np.hypot(b[1], b[2]),
            cov=columns(C),
            slope=columns(C * w),
        )

    return dict(
        harmonic=fits,
        means=mean,
        se=sd,
        controls={
            "loaded": control(ok, np.ones_like(ok)),
            "resolved": control(valid, np.ones_like(valid)),
            "resolved_given_loaded": control(valid, ok),
            "parity": control(y, valid),
        },
        population_slots=int(z.size),
        population_accepted=int((z >= 0).sum()),
    )


def check(path=None, B=20000):
    raw, pop = read_arrays(path)
    q = encode(raw)
    z = encode(pop)[0]
    y = parity(q).sum(axis=2)
    v = (q >= 0).sum(axis=2)
    p = (z[:, :, None] == np.arange(9)).sum(axis=1)

    def calc(Y, V, P):
        return summary(Y / V, P / P.sum(-1, keepdims=True))

    obs = calc(y.sum(1), v.sum(1), p.sum(0))
    rng = np.random.Generator(np.random.PCG64(70111))
    # Resample complete rows within each setting and, separately, population.
    boots = []
    for start in range(0, B, 100):
        size = min(100, B - start)
        a = rng.integers(31, size=(size, 45, 31))
        j = np.arange(45)[None, :, None]
        newY = y[j, a].sum(2)
        newV = v[j, a].sum(2)
        newP = p[rng.integers(len(p), size=(size, len(p)))].sum(axis=1)
        boots.append(calc(newY, newV, newP))
    b = np.vstack(boots)
    assert np.isfinite(b).all()
    # Independent linearization for the sum of offsets minus populations.
    w = np.repeat(np.linalg.pinv(design(15))[0], 3)
    mu = y.sum(1) / v.sum(1)
    u = (y - mu[:, None] * v) / v.mean(1, keepdims=True)
    phi = p[:, off_diagonals].sum(axis=(1, 2))
    n = p.sum(1)
    risk = (phi - n * (phi.sum() / n.sum())) / n.mean()
    se = np.sqrt((w * w) @ (u.var(axis=1, ddof=1) / 31) + risk.var(ddof=1) / len(p))
    return dict(
        order="C12 C01 C02 P S U L U-L c12 c01 c02 pop12 pop01 pop02 gap12 gap01 gap02 sum_gap tight12 tight01 tight02".split(),
        observed=obs,
        boot_sd=b.std(axis=0, ddof=1),
        boot_025_975=np.quantile(b, [0.025, 0.975], axis=0),
        trials=B,
        offset_gap_linear_se=se,
        offset_gap_ratio=obs[17] / se,
        diagnostics=diagnostics(q, z),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    print(asvars(check(sys.argv[1] if len(sys.argv) > 1 else None)))
