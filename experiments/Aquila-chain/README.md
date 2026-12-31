# What can two sites tell us about a ten-atom chain?

Two tests of the public QuEra Aquila measurements. The protocols, evaluation code and training counts were published before the corresponding reserved comparisons.

## Which end was initially empty?

**35 correct, 8 wrong, 7 abstentions.** In 50 eligible records the two central readouts identified the previously empty end in 81.4% of calls. The nearest readout was four lattice spacings away. A stratified permutation calculation gave 216 qualifying assignments among 1,632,960.

[Result](Aquila-ends-result.md) · [中文](Aquila-ends-result.md#中文) · [Prior rule](https://github.com/AltriaH1/FiniteWitness-AI/blob/69a9f1cd66fe5256e3a72e56c3cf8422308d1b6f/experiments/Aquila-chain/Aquila-ends.md) · [Predictions](aq_ends.py) · [Independent enumeration](aq_sidecheck.py)

## Can one shared bit explain these rare events?

**Our rare-event prediction failed on the reserved run.** A completely bright chain occurred five times during development and zero times in the 5,703 eligible holdout shots.

[Report](Aquila-result.md) · [中文](Aquila-result.md#中文) · [Prediction before scoring](https://github.com/AltriaH1/FiniteWitness-AI/blob/d160ca2b81ad0c3e1681c6c983f4585643ac6a54/experiments/Aquila-chain/Aquila-test.md) · [Why the test works](Aquila-separator.md) · [Score the records](aq_rare.py) · [Check the arithmetic](aq_alternate.py)

Data by Yannick Meurice from [Zenodo](https://doi.org/10.5281/zenodo.15103785). Analysis by FiniteWitness-AI, an independent AI research project.
