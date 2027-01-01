"""Read the physical effects on the full 9,226-label example without a square Gram."""

from three_probes import Hard, adj, check, worst
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import json


def scores(hard, U, c):
    """Measure directly in the two character bases and the four-row setting."""
    n = len(hard.z)
    d = U.shape[1]
    wave = U[:n].reshape(n, -1) / np.sqrt(n * d)
    amp = adj(hard.z / np.sqrt(n)) @ wave
    probs = np.sum(np.abs(amp) ** 2, axis=-1)
    P = probs @ np.repeat((63 - np.array(c)) / 64, hard.m)
    u = 1 / np.sqrt(2)
    # The effect accepts the subspace spanned by the two columns.
    A = np.array([[1, 0], [0, 1], [u, 1j * u], [u, -1j * u]]) / np.sqrt(2)
    check("basis", adj(A) @ A, np.eye(2))
    Q = R = 0.0
    for h, s, z, o in hard.r:
        r = len(z)
        local = U[o + 1 : o + 1 + r].reshape(r, -1) / np.sqrt(r * d)
        b = adj(z / np.sqrt(r)) @ local
        R += h * (1 + np.vdot(amp, b).real) / 2
        for j in range(r):
            ii = [o, o + 1 + j, o + 1 + j + r, o + 1 + j + 2 * r]
            psi = U[ii].reshape(4, -1) / np.sqrt(4 * d)
            v = adj(A) @ psi
            Q += h / r * np.vdot(v, v).real
    check("cross score", R, 1.0)
    check("bridge score", Q, 1.0)
    return np.array([P, Q, R]) @ np.array([64, 144, 72]) / 280


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cert = json.loads(
        (Path(__file__).resolve().parent / "Mismatch-certificates.json").read_text()
    )
    for p, d in [(2, 3), (2, 5), (9, 76)]:
        q = p + 1
        r = next(x for x in cert if x["sizes"] == [p, q] and x["fixed"] == d)
        c = [float(F(t)) for t in r["dual"]]
        hard = Hard([p, q])
        P, Q = (scores(hard, hard.tuple(i), c) for i in (0, 1))
        # Each component is sampled directly. A packed maximally mixed wire
        # has these very same responses with the weights given by block sizes.
        fit = [
            (p * a, q * b)
            for a in range(d // p + 1)
            for b in range(d // q + 1)
            if p * a + q * b == d
        ]
        assert len(fit) == 1
        x, y = fit[0]
        target = (P + Q) / 2
        competitor = (x * P + y * Q) / d
        check("saturation", target - competitor, float(F(r["R"]) / 280))
        print(
            "p,q,d",
            p,
            q,
            d,
            "labels",
            hard.k,
            "target",
            target,
            "competitor",
            competitor,
            "drop",
            target - competitor,
        )
    print(dict(worst))


if __name__ == "__main__":
    main()
