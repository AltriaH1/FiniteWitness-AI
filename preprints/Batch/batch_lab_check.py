"""Direct count-space recheck of the extra noisy data in the first panel.

Compute every output coefficient at full length, then marginalize.
The lab generator marginalizes first and uses a low-degree Newton series.
This check uses no Newton expansion in the noise calculation.
"""

from pathlib import Path
from fractions import Fraction as F
from math import comb
import json
from batch_records import difference
from batch_visibility import tau


def transform(k, p, a):
    # For each input count j, the output count polynomial is
    # ((100-p)+p*z)^(k-j) (p+(100-p)*z)^j / 100^k.
    q = 100 - p
    base = [comb(k, i) * q ** (k - i) * p**i for i in range(k + 1)]
    total = [0] * (k + 1)
    for j in range(k + 1):
        mass = comb(k, j) * a[j]
        if mass:
            for i, x in enumerate(base):
                total[i] += x * mass
        if j == k:
            break
        prev, last = 0, 0
        for i, x in enumerate(base):
            res, r = divmod(p * x + q * prev - p * last, q)
            assert not r and res >= 0
            prev, last = x, res
            base[i] = res
        assert p * last == q * prev
    z = [divmod(x, comb(k, i)) for i, x in enumerate(total)]
    assert not any(r for x, r in z)
    return [x for x, r in z]


def compare(label, v):
    a, u = label.split("e")
    lo = F(a) * F(10) ** int(u)
    step = F(10) ** (int(u) - 10)
    assert lo <= v < lo + step


def verify(data):
    n = 1024
    tested = 0
    for p in [0, 1, 5, 10, 20]:
        a = difference()
        if p:
            a = transform(n, p, a)
        den = 100**n if p else 1
        for k in range(n, 947, -1):
            tv = sum(comb(k, i) * abs(x) for i, x in enumerate(a))
            first = F(tv * ((1 << 3072) - 1), den << 4609)
            slot = data["visibility"][str(p)][k - 948]
            share = F(comb(k, k - 948), comb(n, 76))
            bound = min(tau, F(543, 500) * tau * share * F(50 - p, 50) ** 948)
            compare(slot[0], first)
            compare(slot[1], bound)
            if p == 0:
                compare(slot[2], tau * share)
            a = [u + v for u, v in zip(a, a[1:])]
            tested += 1
        assert not any(a)
        print("Checked", p, "percent down to the common record.", flush=True)
    assert tested == 385
    print("385 noisy and noiseless records agree with the direct count calculation.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    root = Path(__file__).resolve().parent
    path = root / "Batch-lab.html"
    if not path.exists():
        path = root.parent / path.name
    if path.exists():
        source = path.read_text(encoding="utf8").split(
            '<script id="tables" type="application/json">'
        )
        assert len(source) == 2
        verify(json.loads(source[1].split("</script>", 1)[0]))
    else:
        import batch_lab_data

        verify(batch_lab_data.data())
