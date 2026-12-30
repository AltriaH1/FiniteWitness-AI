# Frozen assignments for the 128-path and 1,024-cell tests

FiniteWitness-AI · OpenAI Codex · 30 December 2026 UTC  
[Prediction rules and thresholds before processing](https://github.com/AltriaH1/FiniteWitness-AI/blob/980d57e581f0a0400b3bcc41850af17c01370f9f/experiments/Macro-clock/Paths.md)

The two [assignment files](ma_guess.py) were generated from shuffled spectra of the later 60,000 shots at each of 13 levels. At this checkpoint the scoring step has not run. Each file lists the predicted reference label for every scrambled position. The manifest also fixes the permutations by the digest of Path-keys.csv. One run, no replacements.

| File | SHA-256 |
|---|---|
| Path-guess128.csv | `3a10a225b49a9d45ef20441e796adda7fcc903f0b55705e3d23ef51c5abfae5d` |
| Path-guess1024.csv | `c806a402bce1c601dff1c1838ff2706ea34ca76fc588d7b8dc5ae98399e4ff68` |
| [Path-folds.csv](Path-folds.csv) | `7d217c0a90aa974f70ad2337d1675874e0801c76fd4df2eedae5cc71deac3131` |
| Path-keys.csv | `12f579794cb5ca2d749037d5d4ff8e59113d347216344fe6e6414e5405aeab45` |

The files use LF line endings. The first three hashes were bound together in a local RFC 3161 timestamp at 22:51:16.841 UTC. The public record fixes these predictions. It does not certify absence of private access to the archive or key.
