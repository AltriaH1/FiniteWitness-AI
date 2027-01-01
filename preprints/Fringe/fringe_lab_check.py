"""Independently decode the complete flag table and check interactive examples.
Uses only the Python standard library and the original numeric Fig. 2 table.
"""

from cmath import exp, pi
from pathlib import Path
from struct import unpack
from hashlib import sha256
from zipfile import ZipFile
from math import log
import json

D = Path(__file__).resolve().parent


def check():
    q = D / "Fringe-lab.html"
    if not q.exists():
        q = D.parent / q.name
    doc = q.read_text("utf8")
    u = json.loads(doc.split('id="values">')[1].split("</script>")[0])
    vals = bytes.fromhex(u["flags"])
    assert len(vals) == 15624
    f = D / "parity_scan_data.npz"
    assert (
        sha256(f.read_bytes()).hexdigest()
        == "a0dc8a623b238e36aaac2aba61474e13c8e0c9e89e8c3f9cfad8e8c3be4d2c39"
    )
    with ZipFile(f) as z:
        records = z.read("occupation.npy")[128:]
        ids = unpack("<45q", z.read("iteration.npy")[128:])
    for i, v in enumerate(vals):
        step, pair = divmod(i, 12)
        k, r = divmod(step, 31)
        base = (ids.index(k) * 31 + r) * 120
        for j, word in ((pair, v >> 4), (pair + 12, v & 15)):
            for h in range(1, 5):
                assert records[base + 24 * h + j] == ((word >> (4 - h)) & 1)

    def one(w):
        return (w & 7) in (1, 2, 4)

    def calc(s=1, drop=False, allslots=False):
        coeff = [0j, 0j, 0j]
        for k in range(42):
            a = n = 0
            for v in vals[k * 372 : (k + 1) * 372]:
                x, y = v >> 4, v & 15
                if not allslots and min(x, y) < 8:
                    continue
                n += 1
                if not drop or one(x) and one(y):
                    a += 1 if (x & s) == (y & s) else -1
            coeff[k % 3] += exp(-2j * pi * (k // 3) / 7) * a / (7 * n)
        return sum(map(abs, coeff))

    for p, y in (
        ((), 1.5178809559456),
        ((1, True), 1.305133351899),
        ((2,), 0.41774981409999),
        ((4,), 0.7812370267375),
        ((1, False, True), 1.4476074391297),
    ):
        assert abs(calc(*p) - y) < 1e-10
    for j, k, c, q in (
        (0, 0, 256, 1.33389913),
        (0, 0, 512, 1.32804681),
        (1, 0, 3072, 1.36159461),
        (1, 0, 65536, 1.33504911),
        (0, 1, 1, 1.31361702),
    ):
        g, t = map(float, u["bounds"][j][k])
        assert abs(4 / 3 + (g - log(20 * c)) / t - q) < 1e-8
    print("All flags checked individually, five selection examples and five endpoints.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    check()
