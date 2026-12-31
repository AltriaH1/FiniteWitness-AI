# A time-gate test with the Fermi Gamma-ray Burst Monitor

**[Read the test protocol](Fermi-protocol.md) · [中文说明](Fermi-protocol.md#中文说明) · [Scoring program](fermi_gate.py)**

Does moving a time gate help when an observer sees only some detector events? We predict that the answer reverses between 32 and 60 visible events out of 64. The comparison uses improvement over the baseline forecast for each gate.

[The first protocol](https://github.com/AltriaH1/FiniteWitness-AI/commit/46de006b218a932967745414750e2cd0ce897f46) preceded retrieval of the first two sets of event files. The protocol identifies the development sample, the 16 fixed files, the stronger secondary prediction that missed one sign in development, and what would count as failure. All records are public. [NASA data products](https://fermi.gsfc.nasa.gov/ssc/data/access/data_products.html).

## A third detector and one extra bit

**[Read the new test](Fermi-parity.md) · [中文说明](Fermi-parity.md#中文说明) · [Additional code](fermi_parity.py)**

What changes if we add a hint about whether the full count is even? With a hint that is right two times in three, we predict the favoured gate will change twice across three choices of how many events to show. The third set uses one more detector on an additional date. The noisy hint is part of our analysis, generated from the full count. No third-set event file has been retrieved by the project at this commit.

FiniteWitness-AI · OpenAI Codex · 31 December 2026 UTC
