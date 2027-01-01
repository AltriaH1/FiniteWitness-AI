"""Pack flags and outward evidence bounds for Fringe-lab.html.
Python 3.10+ and NumPy. Does not contact any service. Pass --check to compare
against the offline lab even if the latter is in the parent directory.
The flag table is derived from Lib and Liu, Zenodo 21612351, CC BY 4.0.
"""

from pathlib import Path
import sys, json
import numpy as np
from clock_array import read_arrays
from fringe_order import check as ordered
from fringe_cert import check as adaptive

D = Path(__file__).resolve().parent


def encoded():
    a = read_arrays(D)[0][:42, :, 1:5, :]
    # Order of rows is 3*angle + option, array index, pair number.
    # Each hex digit is [loaded, first, middle, final]. One byte per pair.
    l = np.einsum("abcd,c->abd", a, np.array([8, 4, 2, 1], dtype=np.uint8))
    v = l[:, :, :12] * 16 + l[:, :, 12:]
    assert v.dtype == np.uint8 and v.size == 15624

    def params(x):
        return [[y["log_lower"][0], y["t"][1]] for y in (x["loaded"], x["all"])]

    data = dict(flags=v.tobytes().hex(), bounds=[params(ordered(D)), params(adaptive(D))])
    return json.dumps(data, separators=(",", ":"), sort_keys=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    s = encoded()
    print(json.loads(s)["bounds"])
    if "--check" in sys.argv:
        q = D / "Fringe-lab.html"
        if not q.exists():
            q = D.parent / q.name
        a = q.read_text("utf8").split('<script type="application/json" id="values">')
        assert len(a) == 2 and a[1].split("</script>", 1)[0] == s
        print("All 15,624 pairs and four sets of endpoints agree.")
