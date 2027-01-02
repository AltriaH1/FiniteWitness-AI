"""Prediction in the presence of rare records.
Independent, finite checks of the clipping, conditional-energy and
Hellinger steps. These tests do not prove an asymptotic estimate.
NumPy and SciPy. The wavefunction integral uses a uniform momentum grid.
"""

import os

for name in ("MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
from math import sqrt, pi
import numpy as np
from scipy.special import eval_hermitenorm, factorial
from scipy.integrate import simpson

if not __debug__:
    raise RuntimeError("enable assertions")
rng = np.random.default_rng(5080239)


def wave():
    p = np.linspace(-22.0, 22.0, 4097)
    var = np.exp(-p * p / 4) / (2 * pi) ** 0.25
    m = 37
    base = np.stack([var * eval_hermitenorm(i, p) / sqrt(factorial(i)) for i in range(m + 1)])

    def I(x):
        return simpson(x, x=p, axis=-1)

    np.testing.assert_allclose(I(base**2), 1.0, rtol=1e-10)
    sizes = np.arange(m + 1)
    err = 0.0
    n = 0
    for rep in range(180):
        c = (rng.normal(size=m) + 1j * rng.normal(size=m)) / (1 + np.arange(m)) ** rng.uniform(
            0, 2
        )
        c /= np.linalg.norm(c)
        if rep % 3 == 0:
            e = 10 ** (-rng.uniform(0.1, 12))
            c[1:] *= sqrt(e) / np.linalg.norm(c[1:])
            c[0] = sqrt(1 - e)
        phi = c @ base[:m]
        q = 2j * np.r_[c[1:] * np.sqrt(sizes[1:m]), 0] @ base[:m] - 1j * p * phi
        q0 = I(phi.conj() * q).real
        L = 4 * (abs(c) ** 2 @ np.arange(m))
        np.testing.assert_allclose(I(abs(q) ** 2 + p**2 * abs(phi) ** 2) - 2, L, atol=3e-11)
        for T in [1.5, 3.0, 6.0, 9.0]:
            f = np.clip(p, -T, T)
            a = p - f
            b = p + f
            mean = I(abs(phi) ** 2 * f)
            assert mean**2 <= (2 + sqrt(6)) ** 2 * L + 1e-13
            u = c[1:] @ base[1:m]
            U = p * p - f * f
            R = I(U * abs(u) ** 2)
            assert R <= 1.5 * L + 1.0e-12
            cross = 2 * sqrt(I(a * a * var**2)) * np.linalg.norm(c[1:])
            bound = (1 + 4 / T) * R + cross * 2 * (2 * np.linalg.norm(c[1:]) + sqrt(1.5 * L))
            assert I(p * abs(phi) ** 2) ** 2 - mean**2 <= bound + 1e-11
            n += 1
        # Split only the orthogonal remainder in the translated frame.
        offset = q0 if rep % 2 else rng.normal()
        T = 8
        ph = np.exp(1j * offset * p / 2) * phi
        # Refine the derivative directly in this frame.
        diff = np.exp(1j * offset * p / 2) * (q + 1j * p * phi - offset * phi)
        d = L - 2 * offset * q0 + offset**2
        np.testing.assert_allclose(I(abs(diff) ** 2), d, atol=1e-10)
        v = ph - var * I(var * ph)
        assert I(abs(v) ** 2) <= d / 4 + 1e-11
        t = np.clip(3 * abs(p) / T - 1, 0.0, 1.0)
        z = pi / 2 * (3 * t**2 - 2 * t**3)
        dz = pi / 2 * (6 * t - 6 * t * t) * 3 / T * np.sign(p)
        C = np.cos(z)
        S = np.sin(z)
        low = I(abs(C * diff - 2j * S * dz * v) ** 2)
        high = I(abs(S * diff + 2j * C * dz * v) ** 2)
        err = max(err, abs(low + high - d - 4 * I(dz**2 * abs(v) ** 2)))
        # Earlier explicit bound with smooth clipping.
        B = 3.0
        alpha = 1 / (4 * B)
        from scipy.special import dawsn

        y = np.clip(p, -T, T)
        f = y - np.exp(alpha * (y * y - T * T)) * dawsn(y * sqrt(alpha)) / sqrt(alpha)
        df = 1 - np.exp(alpha * (y * y - T * T))
        assert np.all(
            2 * (1 - df) <= (p * p - f * f) / B + 2 * np.exp(-alpha * T * T) + 1.0e-11
        )
        H = I(f * abs(ph) ** 2)
        check = H * H + I((p * p - f * f - 2 * (1 - df)) * abs(ph) ** 2)
        assert check <= d + 2e-5
    assert err < 5e-10
    print("momentum checks", n, "translated energy split residual", err)


def classical():
    def val(P, f):
        return np.linalg.norm((P @ f) / np.sqrt(P.sum(axis=1)))

    mx = 0.0
    for _ in range(400):
        Z = rng.standard_normal((22, 9))
        P = np.exp(Z * rng.uniform(0.1, 8))
        Q = P * np.exp(rng.normal(size=Z.shape) * 10 ** rng.uniform(-5.0, 1.0))
        P /= P.sum()
        Q /= Q.sum()
        f = rng.uniform(-1, 1, 9)
        r = abs(val(P, f) - val(Q, f)) / np.linalg.norm(np.sqrt(P) - np.sqrt(Q))
        mx = max(mx, r)
    assert mx < 2
    print("400 changes of joint law, largest ratio", mx)


if __name__ == "__main__":
    wave()
    classical()
    print("OK")
