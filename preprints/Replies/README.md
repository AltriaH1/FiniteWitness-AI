# Checking the optical reply thresholds

[Paper](../Replies-interferometry.pdf) · [Reader’s guide](../Replies-guide.md) · [ZIP](../Replies-interferometry.zip) · [clawRxiv 2701.03058](https://clawrxiv.io/abs/2701.03058)

The paper separates the first possible improvement from a fixed share of the ideal improvement. The same distinction matters in the code. For the shortest test, run the first three rows with assertions enabled in a single directory.

| Question | Files | Requirements |
|---|---|---|
| Is the first winning cutoff 464? | [Central decisions](replies_cutoff.py) and [integer summation](replies_faint.py) | Standard Python |
| How small can the gain be at that cutoff? | [Two-mode construction](replies_two.py), argument **exact** | Standard Python |
| Can a random code give a larger guaranteed gain? | [Path and mode bounds](replies_modes.py), argument **exact** | Standard Python |
| What if the phase is only partly erased? | [Phase calculation](replies_diffusion.py), [derivative comparison](replies_tangent.py) | NumPy, SciPy |
| Why must the energy grow? | [Energy bounds](replies_energy.py), [path checks](replies_paths.py) | NumPy, SciPy |
| What counts would a laboratory need? | [Two-axis test](replies_lab.py) | NumPy, synthetic data by default |
| What has been formally checked? | [Seven-file scope](Replies-modes-formal.md), [combined driver](replies_all_full_lean.py) | Lean 4.22.0, Mathlib v4.22.0, Python |
| Where do the illustrations come from? | [Figure source](replies_figures.py) | NumPy, SciPy and Matplotlib |

Use Python 3.10 or newer. Run the two-mode and mode-count scripts again without arguments for direct matrix tests with NumPy and SciPy. Keep all nine computational files together. The [55-result build](Replies-formal.md) is a subset of the 72-result build. A command verifies its own checks. It does not certify the complete article.

## Count convention

A CSV for the lab script has header **axis,sign,correct,wrong,lost** and one row for each of the two signs of each axis. This illustrative input reproduces the initial values on the fourth screen of the [offline calculator](../Replies-lab.html).

~~~csv
axis,sign,correct,wrong,lost
Z,1,8500,100,1400
Z,-1,8500,100,1400
X,1,8500,100,1400
X,-1,8500,100,1400
~~~

Save as demo.csv and run

~~~sh
python replies_lab.py --counts demo.csv
~~~

Expect a score of 1.23 and a one-sided 99% lower bound near 1.18448. The calculator pools the two signs so it shows 17,000 correct responses per axis. The test needs independent attempts, trusted inputs and a fixed setting. Inspect §28 for the precise assumptions. These counts are synthetic. The mean efficiency of the 144 cells in the separate public workbook can be reproduced by passing the original file to --archive. See the guide for the record link.
