"""Check a memory by two reported contrasts. Run without arguments first.

For a new balanced experiment use --counts counts.csv --squeeze z --B B
--c-z c --c-x c [--alpha .01 --occupation u --a a]. Choose all settings
on a separate pilot. Four CSV rows below a literal header

axis,sign,correct,wrong,lost

with axes Z,X, signs 1,-1 and nonnegative integers. Each axis must have
equally many trials of its two signs. Trials must be independent, on the
same device, with ideal trusted preparations and no leakage of labels.
Read the assumptions in the paper before interpreting the result.
The optional --archive reads the exact data_Figure_1.xlsx from Zenodo
8355671. It never fetches files or executes spreadsheet contents.
"""

import argparse, csv, hashlib
from math import sqrt, log, isfinite, fsum
from pathlib import Path
from fractions import Fraction as Q
from zipfile import ZipFile
from xml.etree import ElementTree as xt
import numpy as np
from replies_tangent import fisher, adj

if not __debug__:
    raise RuntimeError("enable assertions")
rng = np.random.default_rng(2027010218)
H, V = np.eye(2, dtype=complex)
D = (H + V) / sqrt(2)
X = np.array([[0, 1], [1, 0]], complex)
Z = np.diag([1.0, -1.0])
Y = 1j * X @ Z
axes = [Z, X, Y]
poles = [(H + 1j * j * V) / sqrt(2) for j in [1, -1]]


def vdraw(sz):
    return rng.normal(size=sz) + 1j * rng.normal(size=sz)


def evaluate(U, rho):
    return np.einsum("aei,ij,bej->ab", U, rho, U.conj())


def projector(v):
    return np.outer(v, v.conj())


def stats(U):
    # Success is the span of the first two output levels.
    Q = U[:2]
    t = np.linalg.norm(Q) ** 2 / 2
    contrasts = [np.trace(M @ evaluate(Q, M)).real / 2 for M in axes]
    err = []
    for v in [H, V, D]:
        out = evaluate(Q, projector(v))
        err.append((np.trace(out) - np.vdot(v, out @ v)).real)
    return t, np.array(contrasts), np.maximum(err, 0)


def three(t, e):
    a, b, c = e
    U = sqrt(a) + sqrt(b)
    return np.array([t - a - b, t - (U**2 + (U + 2 * sqrt(c)) ** 2) / 2])


def moments(U, pole):
    return fisher(U @ pole, U @ (Z @ pole))[0]


def finite(U, t, d):
    # Independent diagonalization at the output, including the failure branch.
    B = rng.uniform(1.05, 15)
    z = rng.uniform(1, B)
    wt = np.array([(B - 1 / z) / (B - 1 / B), (B - z) / (B - 1 / B)])
    u = rng.uniform(1e-3, 0.25)
    p = 1 / (1 + u)
    q = u / (1 + u) ** 2
    kz, kx = 2 * sqrt(p * q) * d[:2] / ((p + q) * t)
    var = 0
    for j, pole in zip([1, -1], poles):
        base = U @ pole
        exc = U @ (Z @ pole)
        rho = p * (base @ adj(base)) + q * (exc @ adj(exc))
        cross = sqrt(p * q) * (exc @ adj(base))
        # Four design directions with the required diagonal second moments.
        for e in [1, -1]:
            for f in [1, -1]:
                x, y = e * sqrt(wt[0]), f * sqrt(wt[1])
                obs = np.zeros_like(rho)
                obs[:2, :2] = x * kz * Z - j * y * kx * X
                lam, R = np.linalg.eigh(obs)
                cov = 2 * ((x - 1j * y) * np.diag(adj(R) @ cross @ R)).real
                second = np.diag(adj(R) @ rho @ R).real
                var += (2 * cov @ lam - second @ (lam**2)) / 8
    expected = 4 * u / ((1 + u) * (1 + 2 * u)) * np.dot(wt, d[:2] ** 2 / t)
    assert abs(var - expected) < 3e-11, (var, expected)


def checks():
    n = 650
    hits = 0
    for i in range(n):
        env = int(rng.integers(1, 7))
        A = vdraw((3 * env, 2))
        if i % 2:
            A *= rng.uniform(0.001, 0.35)
            A[0, 0] += 1
            A[env, 1] += 1
        U, R = np.linalg.qr(A)
        U = (U @ np.diag(np.sign(np.diag(R).real))).reshape(3, env, 2)
        t, d, e = stats(U)
        b = three(t, e)
        assert abs(d[0] - b[0]) < 5e-12 and d[1] >= b[1] - 5e-12
        assert (-1 / 3 - 1e-11) <= d.mean() / t <= 1 + 1e-11
        L = d**2 / t
        J = sum(moments(U, pole) for pole in poles) / 2
        assert np.all(np.diag(J) >= L[:2] - 1e-8)
        hits += int(L[:2].sum() > 4 / 3)
        finite(U, t, d)
    print(
        n,
        "qubit subchannels, three inputs, SLD and direct receiver OK",
        hits,
        "pass the equal-weight b=1 test",
    )
    for i in range(200):
        t = rng.uniform(0.03, 1)
        x, z = rng.uniform(-1, 1, 2)
        if i < 4:
            x, z = [(1.0, 1.0), (1.0, 0.0), (-1.0, 0.6), (0.0, -1.0)][i]
        # Random X and Z flips then independent loss.
        U = np.zeros((3, 6, 2), complex)
        for j, A in enumerate([np.eye(2), X]):
            for k, C in enumerate([np.eye(2), Z]):
                U[:2, 2 * j + k, :] = sqrt(
                    t * (1 + (-1) ** j * z) * (1 + (-1) ** k * x) / 4
                ) * (A @ C)
        U[2, 4:, :] = sqrt(1 - t) * np.eye(2)
        targets = np.sort([t * x * x, t * z * z])
        np.testing.assert_allclose(
            np.linalg.eigvalsh(moments(U, poles[0])), targets, atol=1e-8
        )
        for j in range(12):
            P = np.linalg.qr(vdraw((2, 2)))[0]
            J = fisher(U @ P[:, 0], U @ P[:, 1])[0]
            assert np.all(np.linalg.eigvalsh(J) <= targets + 2e-8)
    print("200 sharp Pauli examples, 2400 directions OK")


def sensitivity():
    # Wang et al., arXiv:2004.03123 Table I. Test two overlap conventions.
    # Rational upper bounds on each square root, no float assertions.
    from math import isqrt

    eff = [Q(n, 10000) for n in [8563, 8631, 8598]]
    F = [Q(n, 10000) for n in [9988, 9941, 9969]]

    def rootup(e):
        scale = 10**12
        a = isqrt(e.numerator * scale**2 // e.denominator)
        q = Q(a + 1, scale)
        assert q * q > e
        return q

    for power, target in [(1, 207), (2, 140)]:
        a, b, c = [eta * (1 - f**power) for f, eta in zip(F, eff)]
        t = (eff[0] + eff[1]) / 2
        U = rootup(a) + rootup(b)
        dz = t - a - b
        dx = t - (U**2 + (U + 2 * rootup(c)) ** 2) / 2
        assert min(dx, dz) > 0
        L = (dz**2 + dx**2) / t
        u = Q(1, 32)
        W = Q(3, 4) * L
        gain = (4 * u * W / ((1 + u) * (1 + 2 * u)) - 4 * u) / 8
        assert gain > Q(target, 100000)
        print(
            "conditional example",
            power,
            "t, Lz, Lx, gain %, extra survival for strict gain",
            *[round(float(g), 9) for g in (t, dz**2 / t, dx**2 / t, 100 * gain, 1 / W)]
        )


def archive(path):
    if (
        path.stat().st_size != 15670
        or hashlib.sha256(path.read_bytes()).hexdigest()
        != "95474777d8219f400a16c8751032134b83def735c5026dacfe579b01ce21c801"
    ):
        raise ValueError("expected Zenodo 8355671 data_Figure_1.xlsx v1")
    with ZipFile(path) as z:
        sheets = [
            s.get("name")
            for s in xt.fromstring(z.read("xl/workbook.xml")).findall(".//{*}sheet")
        ]
        assert sheets[:2] == ["E", "F"]
        tab = xt.fromstring(z.read("xl/worksheets/sheet2.xml"))
        a = [
            float(cell.findtext("{*}v"))
            for cell in tab.findall(".//{*}c")
            if cell.findtext("{*}v")
        ]
    assert len(a) == 144 and abs(fsum(a) / 144 - 0.05386118055555556) < 1e-13
    print("Zhang et al. 144 efficiencies, min/mean/max", min(a), fsum(a) / 144, max(a))


def score(rows, B, z, cz, cx, a, u, alpha):
    if not (
        all(isfinite(x) for x in (B, z, cz, cx, a, u, alpha))
        and 1 < B <= 1 + 2 * a
        and 1 <= z <= B
        and max(abs(cz), abs(cx)) <= 1
        and 0 < u < a
        and 0 < alpha < 1
    ):
        raise ValueError("check brightness, squeeze, scales and alpha")
    records = {}
    for axis, sign, C, E, N in rows:
        if axis not in ("Z", "X") or sign not in ("1", "-1") or (axis, sign) in records:
            raise ValueError("expected four distinct preparations")
        cnt = tuple(map(int, (C, E, N)))
        if min(cnt) < 0 or sum(cnt) == 0:
            raise ValueError("invalid counts")
        records[axis, sign] = cnt
    if len(records) != 4:
        raise ValueError("missing preparations")
    W, v = 0, 0
    for axis, c, w in [("Z", cz, (B - 1 / z) / (B - 1 / B)), ("X", cx, (B - z) / (B - 1 / B))]:
        plus, minus = [records[axis, s] for s in ("1", "-1")]
        if sum(plus) != sum(minus):
            raise ValueError("balance the two signs in advance")
        good, bad, lost = map(sum, zip(plus, minus))
        n = good + bad + lost
        d, t = (good - bad) / n, (good + bad) / n
        W += w * (2 * c * d - c * c * t)
        v += (w * c) ** 2 / n
    Wlow = W - sqrt(8 * log(1 / alpha) * v)
    return W, Wlow, (4 * u * Wlow / ((1 + u) * (1 + 2 * u)) - 4 * u) / (8 * a)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--counts", type=Path)
    p.add_argument("--archive", type=Path)
    for arg, default in [
        ("squeeze", 1.0),
        ("B", 3.0),
        ("a", 1.0),
        ("occupation", 1 / 32),
        ("c-z", 1.0),
        ("c-x", 1.0),
        ("alpha", 0.01),
    ]:
        p.add_argument("--" + arg, type=float, default=default)
    a = p.parse_args()
    if a.counts:
        with a.counts.open(encoding="utf-8-sig", newline="") as f:
            rows = csv.reader(f)
            if next(rows, None) != ["axis", "sign", "correct", "wrong", "lost"]:
                raise ValueError("check header")
            result = score(rows, a.B, a.squeeze, a.c_z, a.c_x, a.a, a.occupation, a.alpha)
        print("score, one-sided lower bound, signed relative gain lower bound", *result)
        print("Calibration and independent trials required. No automatic discovery claim.")
    else:
        checks()
        sensitivity()
        synth = [(ax, sg, 8500, 100, 1400) for ax in ["Z", "X"] for sg in ["1", "-1"]]
        ans = score(synth, 3, 1, 1, 1, 1, 1 / 32, 0.01)
        assert abs(ans[0] - 1.23) < 1e-14 and ans[1] > 1 and ans[2] > 0
        print("synthetic self-test only", ans)
    if a.archive:
        archive(a.archive)


if __name__ == "__main__":
    main()
