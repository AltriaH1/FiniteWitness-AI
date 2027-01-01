"""Offline blinded scoring tool for the proposed test in Timebins-intensity, sections 60-64.
No arguments runs self-tests. Use 'score' before the key is revealed and 'compare'
afterward. Read Timebins-bench.md for the acquisition rules and limitations.
The program does not generate labels, toss coins, or select subsets of the input.
"""

import argparse
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path
from math import exp
import re

HEAD = ("id", "receiver", "a1", "a2", "axis", "output", "coin")
PRED = ("id", "receiver", "prediction")
KEY = ("id", "source")
CUTOFF = 270
N = 24000
TABLE = {
    "00": (0, 0),
    "11": (1, 0),
    "22": (2, 0),
    "33": (3, 0),
    "01": (4, 0),
    "02": (5, 0),
    "03": (6, 0),
    "23": (4, 1),
    "13": (5, 1),
    "12": (6, 1),
}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def bit(x):
    require(x in ("0", "1"), "A bit must be 0 or 1")
    return int(x)


def guess(receiver, i, j, axis, out, coin):
    b = bit(out)
    tie = bit(coin)
    if receiver == "count":
        a, r = bit(i), bit(j)
        require(axis == "time", "Expected the time basis")
        return tie if a != r else int(a == b)
    require(receiver == "tet", "Expected count or tet")
    require(i in list("0123") and j in list("0123"), "Invalid A port")
    wanted, positive_output = TABLE["".join(sorted([i, j]))]
    require(str(wanted) == axis, "Ineligible axis. Check the balancing and matching log")
    return int(positive_output == b)


def rows(path, header):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f, strict=True)
        require(tuple(next(reader, ())) == header, "Wrong header for " + str(path))
        seen = set()
        for row in reader:
            require(len(row) == len(header), "Malformed CSV row")
            code = row[0]
            require(re.fullmatch("[a-zA-Z0-9_-]{1,64}", code) is not None, "Invalid trial ID")
            require(code not in seen, "Repeated trial ID")
            seen.add(code)
            yield row


def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def score(records, out):
    seen = Counter()
    result = []
    for key, receiver, *args in rows(records, HEAD):
        result.append((key, receiver, guess(receiver, *args)))
        seen[receiver] += 1
    require(
        seen == {"count": N, "tet": N}, "Not exactly 24,000 accepted rows in each receiver"
    )
    with Path(out).open("x", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(PRED)
        writer.writerows(result)
    print("Frozen predictions", len(result))
    print("Input SHA256", sha(records))
    print("Predictions SHA256", sha(out))
    print("Record both digests before receiving the labels.")


def compare(file, key, digest):
    require(sha(file) == digest.lower(), "Predictions differ from the frozen file")
    truth = {k: bit(v) for k, v in rows(key, KEY)}
    total = Counter()
    hits = Counter()
    for k, r, p in rows(file, PRED):
        require(r in ("count", "tet") and k in truth, "Record mismatch")
        label = truth.pop(k)
        total[r, label] += 1
        hits[r] += int(label == bit(p))
    require(not truth, "Unused source labels")
    require(
        total == {(r, s): N // 2 for r in ("count", "tet") for s in (0, 1)},
        "Unbalanced labels",
    )
    delta = hits["tet"] - hits["count"]
    for r in ("count", "tet"):
        print(r, hits[r], "out of", N, "conditional accuracy", hits[r] / N)
    print(
        "Excess correct", delta, "fixed-rule result", "pass" if delta >= CUTOFF else "no pass"
    )
    print("Null bound for the fixed cutoff under the assumptions", exp(-(CUTOFF**2) / N))
    print(
        "Validate independent blocks, acquisition caps, calibration, eligibility and blinding separately."
    )
    return delta


def tests():
    from tempfile import TemporaryDirectory
    from io import StringIO
    from contextlib import redirect_stdout

    # Exhaust the 10 pairs, 7 axes and both output signs; check symmetry.
    eligible = 0
    for name, (axis, pos) in TABLE.items():
        for j in range(7):
            for s in (0, 1):
                try:
                    k = guess("tet", name[0], name[1], str(j), str(s), "0")
                except ValueError:
                    require(j != axis, "lost eligible event")
                    continue
                require(j == axis and k == int(s == pos), "Unexpected output")
                require(
                    k == guess("tet", name[1], name[0], str(j), str(s), "1"), "Order error"
                )
                eligible += 1
    require(eligible == 20, "Wrong match rate")
    for a in ("00", "01", "10", "11"):
        for i in (0, 1):
            for j in (0, 1):
                expect = j if a[0] != a[1] else int(str(i) == a[0])
                require(guess("count", *a, "time", str(i), str(j)) == expect, "Counting error")
    # Artificial deterministic data verify the exact quota and cutoff logic only.
    with TemporaryDirectory() as name:
        r, k, p = (Path(name) / s for s in ("records.csv", "key.csv", "pred.csv"))
        with r.open("x", newline="") as f, k.open("x", newline="") as g:
            a, b = csv.writer(f), csv.writer(g)
            a.writerow(HEAD)
            b.writerow(KEY)
            for row in range(N):
                label = row % 2
                a.writerow(("a" + str(row), "count", 0, 0, "time", 0, 0))
                a.writerow(
                    ("b" + str(row), "tet", 0, 0, 0, int(label == 0 and row < 2 * CUTOFF), 0)
                )
                b.writerow(("a" + str(row), label))
                b.writerow(("b" + str(row), label))
        with redirect_stdout(StringIO()):
            score(r, p)
            require(compare(p, k, sha(p)) == CUTOFF, "Cutoff logic")
            try:
                compare(p, k, "invalid")
            except ValueError:
                pass
            else:
                raise RuntimeError("Missed a mismatched digest")
    print("Decision table, matching rule, tie coins, frozen labels and cutoff tests passed.")
    print("No experiment was performed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd")
    a = sub.add_parser("score")
    a.add_argument("records")
    a.add_argument("out")
    b = sub.add_parser("compare")
    b.add_argument("predictions")
    b.add_argument("labels")
    b.add_argument("digest")
    args = parser.parse_args()
    if args.cmd == "score":
        score(args.records, args.out)
    elif args.cmd == "compare":
        compare(args.predictions, args.labels, args.digest)
    else:
        tests()
