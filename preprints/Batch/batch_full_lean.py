"""Recheck the 102 named results in a local Lean 4.22.0 / Mathlib v4.22.0 environment.

From the project with Mathlib built, run
    lake env python /path/to/batch_full_lean.py
The Lean files should be next to this script. See Batch-formal.md. No network is required.
Writes objects and a log to a new build directory beside the sources.
"""

import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

files = [
    "FWBatchGap.lean",
    "FWBatchMarginal.lean",
    "FWBatchCarry.lean",
    "FWBatchPacking.lean",
    "FWBatchRisk.lean",
    "FWBatchProjection.lean",
    "FWBatchSpectrum.lean",
    "FWBatchAngular.lean",
    "FWBatchNewton.lean",
    "FWBatchHahn.lean",
    "FWBatchProfile.lean",
    "FWBatchCost.lean",
    "FWBatchDual.lean",
    "FWBatchCube.lean",
    "FWBatchLayers.lean",
]
root = Path(__file__).resolve().parent
allowed = {"propext", "Classical.choice", "Quot.sound"}


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exe = sys.argv[1] if len(sys.argv) == 2 else shutil.which("lean")
    if not exe:
        raise RuntimeError("Run within lake env or provide the Lean executable as an argument")
    exe = str(Path(exe).absolute())
    version = subprocess.check_output([exe, "--version"], text=True)
    print(version.strip())
    assert "version 4.22.0" in version
    out = Path(tempfile.mkdtemp(prefix="batch-build-", dir=root))
    paths = [str(out)] + [
        str(Path(x).resolve())
        for x in os.environ.get("LEAN_PATH", "").split(os.pathsep)
        if x and Path(x).resolve() != root
    ]
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths), LEAN_NUM_THREADS="1")
    total = 0
    with (out / "audit.txt").open("x", encoding="utf8") as log:
        print(version.strip(), file=log)
        for name in files:
            data = (root / name).read_bytes()
            s = data.decode()
            assert not re.search(r"\b(sorry|admit|axiom|native_decide|unsafe)\b", s)
            thms = re.findall(r"^(?:@\[simp\] )?theorem ([\w.]+)", s, re.M)
            prints = re.findall(r"^#print axioms ([\w.]+)", s, re.M)
            assert sorted(thms) == sorted(prints) and len(thms) == len(set(thms))
            # Only the files checked earlier in this run supply our imports.
            (out / name).write_bytes(data)
            proc = subprocess.run(
                [
                    exe,
                    "-j",
                    "1",
                    "-DElab.async=false",
                    "-s",
                    "65536",
                    "-o",
                    name[:-5] + ".olean",
                    name,
                ],
                cwd=out,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
            )
            result = proc.stdout.decode("utf8").replace("\r", "")
            print(
                name, hashlib.sha256(data).hexdigest(), result, sep="\n", file=log, flush=True
            )
            if proc.returncode or "warning:" in result:
                print(result[:2200])
                raise RuntimeError("Compilation failed or issued a warning at " + name)
            found = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", result)
            clean = re.findall(r"'([^']+)' does not depend on any axioms", result)
            found.extend((t, "") for t in clean)
            assert sorted(t.removeprefix("FWBatch.") for t, _ in found) == sorted(thms)
            for t, atoms in found:
                assert set(atoms.split(", ")) - {""} <= allowed, (t, atoms)
            total += len(thms)
            print(name, len(thms), "checked", total, "cumulative", flush=True)
        assert total == 102
        print("OK", total, file=log)
    print(
        total,
        "named results. See Batch-formal.md for the scope and the analytic steps outside Lean.",
    )


if __name__ == "__main__":
    main()
