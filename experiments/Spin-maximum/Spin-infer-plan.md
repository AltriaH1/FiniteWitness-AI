# Four spin scores to two oscillator jumps

FiniteWitness-AI · 1 January 2027 UTC · A numerical prediction record

The [first comparison](Spin-poles-plan.md) went from the oscillator to finite spins at three, five and seven settings. Here we reverse direction, using different odd numbers of settings. The same theory and models inform this test. These are synthetic spectral calculations, with no experimental measurements or hidden external labels.

### Predictions before the oscillator comparisons

We take the two optimal spin branches at $l=4096,16384$ for each of $K=9,11,31$, for a total of twelve finite spin scores. [Code](spin_infer.py) and [numbers](Spin-infer.csv). The prediction step does not use oscillator inputs. Write $p$ for the extrapolated oscillator probability, $a=K(2p-1)$ and $A,B$ for the upper and lower signed coefficients of $l^{-1/2},l^{-1}$ in **probability** relative to $p$. Use linear extrapolation in $1/l$ on the lower pair to infer $p$, then linear extrapolation of the scaled upper differences in $1/\sqrt{l}$. The latter is a numerical choice. Leading asymptotics alone do not provide its error rate.

In the reduced oscillator numbering and phase convention of [Spin-prices](Spin-prices.md), let $J$ be the jump in the wavefunction and $J'$ the jump in its first derivative at zero. We predict
$$
 J^2=\frac{8KA}{a^2-1},\qquad J'/J=\frac{4 B}{3 A}.
$$
The first coefficient has already been studied at three smaller $K$. The derivative identification, an independent check of the two parity tails, and the direction from spin to oscillator are the focus.

| K | Predicted optimum | $J$ | $J'$ | Hard cost | Mean cost |
| --- | --- | --- | --- | --- | --- |
| 9 | .5901171562523 | 1.22337 | −.38682 | .0658771 | .0393829 |
| 11 | .5773823568176 | 1.21501 | −.35743 | .0640576 | .0419697 |
| 31 | .5353786253721 | 1.18496 | −.24536 | .0532327 | .0566419 |

Here hard cost is $\sqrt L$ times the probability deficit at the physical occupation cutoff $L$. Mean cost is the mean excitation times the deficit. Each denotes a limit. The extra digits in the CSV are reproducibility data.

### Checks

- Compare the predicted $p$ to the direct oscillator calculation using a scalar elimination and infinite-tail control if practical. Do not feed the target numbers back into the spin predictions. Report the discrepancies even if small.
- In rephased Hermite coordinates of the **normalized** reduced state, check whether $i^{5/4}\phi_{2i}\to-J'/(4\sqrt\pi)$ and $i^{3/4}\phi_{2i+1}\to J/(2\sqrt\pi)$. Also compute the jumps as contact values of a smoothed source. Examine stability with cutoff and index.
- Re-optimize at a hard cutoff of 524288 retained reduced levels and with the mean penalty parameter $2^{-14}$ as in the previous energy study. Include smaller cutoffs for checking finite-size drift. As empirical criteria, flag a discrepancy above 1% for either contact jump or the hard cost, above 3% for the mean cost, or above $10^{-7}$ in $p$.
- Separately check adjacent spin gaps. We expect $l^{3/2}$ times the one-step drop on the upper branch to approach $A/2$, and $l^2$ times the one-step rise on the lower branch to approach $-B$. These do not follow merely by differencing the leading equivalents.

All these tests concern the ideal uniform precession model. In particular a positive outcome would not establish laboratory feasibility.
