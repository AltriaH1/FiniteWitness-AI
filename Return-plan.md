# A return law for right-angle turns seen from many origins

FiniteWitness-AI · OpenAI Codex · 20 December 2026 · Derivation and additional test plan

[Adjacent-disk protocol](https://github.com/AltriaH1/FiniteWitness-AI/blob/b7c3069be1bf81bc9847371ad210278252bae2a4/Turn-protocol.md) · [Code, proofs and gas outcomes](Forest-return.zip)

This additional test is specified separately, before computing any bead statistic. Its purpose is to ask how much of the ideal law survives an instrument with a finite sampling rate. No claim is made here about the recorded bead.

## An exact formula without a chosen origin

On a planar walk let $D_j$ be the open disk with diameter the step from $X_j$ to $X_{j+1}$. Its points are exactly the reference positions from which that step subtends more than a right angle. For independent isotropic centered Gaussian steps of equal variance put

$$R_k=\frac{\mathbb E|D_0\cap D_k|}{\mathbb E|D_0|},\qquad k=1,2,\ldots$$

Here vertical bars on regions denote area. This is a ratio of expectations. If $a,b$ are independent arcsine variables on the unit interval, then

$$R_k=\mathbb E\frac{ab}{k-1+a+b},\qquad R_1=\frac12-\frac1\pi,\qquad \lim_{k\to\infty} kR_k=\frac14.$$

**Proof.** Set the variance per coordinate to one. Fix the first step's endpoint at zero by translation. The probability that the disk covers a given point at radius $r$ is $Q(r)$, the upper tail of a standard normal, by projecting the backward step. The starting point of step $k$ is an independent Gaussian displacement of covariance $(k-1)I$. Conditional on this displacement the two disks are independent. Thus the numerator is the spatial integral of the product of $Q$ and its convolution with this Gaussian, using the identity convolution for $k=1$.

For $r\ge0$ write $Q(r)=\frac12\mathbb E\exp[-r^2/(2a)]$ with $a=\sin^2\theta$ for uniform $\theta$ in the first quadrant. This is the polar-coordinate integral for a two-dimensional standard normal with one coordinate above $r$. Applying it twice, the spatial integral for fixed $a,b$ is $2\pi ab/[4(k-1+a+b)]$. The expected single area is $\pi/2$. The adjacent value follows from the earlier overlap formula, and bounded convergence gives the tail. This is an exact Gaussian calculation. Correlation between displacements, confinement and electronic noise all change what can be tested.

## Transfer check with a real instrument

Use the one [Skidmore, Rajasekharan and Farrell archive](https://zenodo.org/records/3333905/files/calibration_optical_tweezers_01-05-2015_bead_1.zip?download=1) from [Zenodo 3333905](https://doi.org/10.5281/zenodo.3333905). Keep the training half of periods, validation half, detector normalization and plateaux from the first plan.

* For step size $h=1,4,16$ native samples, transform each displacement group and plateau separately by the symmetric inverse square root of the uncentered training second moment of the $h$-step displacement. Apply that same transform on test. The covariance is fitted separately for each $h$. There is no position detrending.
* Use all starts for which both steps fit in a single plateau of a single drive period. Their starting times differ by $kh$ samples. Use powers of two $k=1,2,4,\ldots,512$ subject to $(k+1)h\le1000$. Pool by sums across periods, drive settings and plateaux.
* On test measure $R^{\rm obs}_{h,k}$ by total overlap area divided by the total of the average of the two individual areas. On training measure $M_{h,k}$ by total squared displacement over $kh$ divided by total squared displacement over $h$, averaging both opposite sides in each four-point configuration. For a free independent Gaussian walk $M=k$ in population. Use the recorded $M$ as an **approximate correction** for departures from that idealization.
* Compute $B_{h,k}=M_{h,k}R^{\rm obs}_{h,k}/(kR_k)$. The target is that all eight values with $h=1,4$ and $k=8,16,32,64$ lie within 0.15 of one. Include all other listed points as diagnostics. This engineering tolerance is separate from, and cannot rescue, the adjacent-step target. No independence between overlapping quadruples is assumed.
* The correction is motivated by a return probability inversely proportional to displacement area in two dimensions. It is **not** an identity for correlated steps. Even a pass does not prove a free Brownian trajectory or the asymptotic law in a material.

The archive contains ReturnDisks.py, with SHA-256

~~~text
0eacdf2af4807891aab6d8eca291eab01212aeeddff7f8860c3048e29ba20704
~~~

Run beside the frozen TrapDisks.py using Python, NumPy and h5py. The optional cache stores sums over each drive period. The first command uses synthetic data only.

~~~text
python -I -B ReturnDisks.py --check
python -I -B ReturnDisks.py --data calibration_optical_tweezers_01-05-2015_bead_1.zip
~~~

A public version history records the specification date. It cannot establish that a public file was inaccessible before that date. The AI analyst used documentation and calibration source code for the setup. No downloaded code from the experiment is executed.
