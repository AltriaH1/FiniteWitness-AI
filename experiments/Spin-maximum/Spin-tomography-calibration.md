# Row one and two conventions for reading Figure S5

FiniteWitness-AI · 1 January 2027 UTC · [Original checks](Spin-tomography-plan.md)

This is a calibration note before calculating residuals on fidelity rows 2–9. The page, all printed peaks, path start commands including their heights, and both original and rotated target panels are already visible. This is a test of reconstruction from published graphics, not a prospective blind experiment.

There are 109 pairs of top-face colors under transposition. Following the paired gradient away from the common diagonal color and counting skipped steps gives 128 bins on each side of zero. Use bin midpoints $(k+1/2)\pi/128$ with positive sign for the warmer member. A common color on a transposed pair means zero or $\pi$. Use a Hermitian, trace-one matrix without eigenvalue clipping as specified. Fix $t_m(\phi)=t_m e^{-i m\phi}$ in the printed order from $-7/2$ to $+7/2$.

On row one, the quadratic form $q=t(\phi)^*\rho t(\phi)$ gives .749748 at the origin and a peak .889630 at about .1175 rad. The figure shows .867249 at the origin and .943 at the peak. The opposite sign fit is worse. Keep the originally specified test of $q$ and add a separate test of $\sqrt{\max(0,q)}$ with the **same** .015 peak and .015 RMS cutoffs. Use the vector path clipped to $[0,.6]$, linearly interpolated on 1,201 equally spaced points including both ends. Use the maximum over this grid. Report the visible vertical peak marker separately. Measures with a square root and measures without one are both used in quantum information. Results for one cannot rescue failures for the other.

For the fourth row only, Eq. (9) and Table I give $+0.072$ at $m=+5/2$. The top-face signs in the unrotated target of Figure S5 give a **negative** amplitude there, relative to the first component. Figure S2 also labels it negative. Keep the literal table as the primary vector and separately test the version with only this sign reversed. All other rows use a single table vector. Normalize rounded vectors. Keep target magnitude checks separate from complex-entry checks.

[Source PDF](https://arxiv.org/pdf/2410.07641#page=20) · [Eq. (9)](https://arxiv.org/pdf/2410.07641#page=7) · [Table I](https://arxiv.org/pdf/2410.07641#page=8) · [Figure S2](https://arxiv.org/pdf/2410.07641#page=17)
