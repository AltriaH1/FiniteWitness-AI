"""A compact, standard-library-only check of the point estimate.

Use the unchanged parity_scan_data.npz from Lib and Liu, Zenodo 21612351.
The hash fixes the numeric format, including 128-byte NumPy headers.
"""

from cmath import exp, pi
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import struct, sys, zipfile


def quick(file):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    data = Path(file).read_bytes()
    assert (
        sha256(data).hexdigest()
        == "a0dc8a623b238e36aaac2aba61474e13c8e0c9e89e8c3f9cfad8e8c3be4d2c39"
    )
    with zipfile.ZipFile(BytesIO(data)) as f:
        occ = f.read("occupation.npy")
        order = f.read("iteration.npy")
    assert occ[:10] == order[:10] == b"\x93NUMPY\x01\x00v\x00"
    assert b"(45, 31, 5, 24)" in occ[:128] and b"False" in occ[:128]
    assert len(occ) == 128 + 45 * 31 * 5 * 24 and set(occ[128:]) == {0, 1}
    labels = struct.unpack("<45q", order[128:])
    assert sorted(labels) == list(range(45))
    total = complete = 0
    coeff = [0j, 0j, 0j]
    full = [0j, 0j, 0j]
    for record, label in enumerate(labels):
        phase, option = divmod(label, 3)
        if phase == 14:
            continue
        accepted = score = resolved = 0
        for j in range(31):
            base = 128 + (31 * record + j) * 120

            def level(m, i):
                return occ[base + 24 * m + i]

            def read(i):
                return sum(level(m, i) for m in (2, 3, 4))

            for k in range(12):
                if level(1, k) * level(1, k + 12):
                    accepted += 1
                    q = 1 if level(4, k) == level(4, k + 12) else -1
                    score += q
                    if read(k) == read(k + 12) == 1:
                        resolved += q
                        complete += 1
        total += accepted
        z = exp(-2j * pi * phase / 7) / (7 * accepted)
        coeff[option] += z * score
        full[option] += z * resolved
    print("Loaded", total, "complete", complete, "other", total - complete)
    print("12, 01, 02", *map(abs, coeff))
    print("One bit", sum(map(abs, coeff)), "others zeroed", sum(map(abs, full)))
    assert (total, complete) == (14856, 12020)
    assert abs(sum(map(abs, full)) - 1.305133351899) < 1.0e-11
    assert abs(sum(map(abs, coeff)) - 1.517880955946) < 1.0e-11


if __name__ == "__main__":
    quick(
        sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("parity_scan_data.npz")
    )
