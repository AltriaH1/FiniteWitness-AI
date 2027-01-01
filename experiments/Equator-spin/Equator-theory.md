# What equatorial spin measurements determine

1 January 2027 UTC. Theoretical prediction before extracting points from the published figures. Context is the readout in §§7 and 26 of FiniteWitness-AI, Optimal count spacings in parity sensing and quantum interference, clawRxiv 2701.03052. The state-dependent response below is different from the restricted optimization on binomial inputs.

Consider the spin N/2 as the symmetric subspace of N spin halves. Index the z basis by the number j of ones. Rotate an equatorial spin direction through angles φ and record the counts r of minus outcomes along it. Put p_r(φ) for the probabilities and B_j = choose(N,j) on 0 ≤ j ≤ N, zero elsewhere. Write ⟨f⟩ for the angle mean. For each h=0,...,N, set L=N−h. Define
$$
 F(x,\phi)=\sum_r p_r(\phi)(1-x)^r(1+x)^{N-r}.
$$
This is the mean of the tensor power of I+xX_φ where the element in row one column zero of X_φ is exp(iφ). For 0≤b≤floor(L/2) the coefficient m_b of x^{h+2b} in ⟨F(x,φ)e^{−ihφ}⟩ equals
$$
 \sum_{j=0}^L \rho_{j,j+h} f_j q_{jb},
 \quad f_j=\sqrt{\binom{N-j}h\binom{j+h}h},
 \qquad q_{jb}=\frac{\binom jb\binom{L-j}b}{\binom{h+b}b}.
$$
With the opposite angular convention take the complex conjugate. To see this, hold an input word of weight j fixed. Choose b ones to erase and h+b zeros to flip. Multiply by sqrt(B_j/B_{j+h}) from normalization and simplify. For h=0 the same formula applies. For h>0 no factor of two is required with a complex Fourier coefficient.

The weights f and q are symmetric under j ↦ L−j. After folding the pairs, the half-matrix q is lower triangular with strictly positive diagonal. Thus we recover exactly the reflection sums of every off-diagonal and the folded diagonal populations. No further linear functions on density matrices are generally identifiable by these measurements. One can perturb the interior maximally mixed state along any traceless unobserved Hermitian direction. Every such fold is obtained from N+1 equally spaced angles across a half circle. Complete the other half by p_r(φ+π)=p_{N-r}(φ), then discrete orthogonality is exact. The procedure gives a sufficient sampling condition. Moreover for fewer than N+1 directions there exists a nonzero real trigonometric polynomial with harmonics −N,−N+2,...,N vanishing on them. It can be assigned to the coefficient of x^N with all others zero by the invertibility just established. The constant-in-x coefficient vanishes, so this is a trace zero perturbation. It follows that N+1 is necessary even with arbitrary directions for full recovery of all the folded linear data.

In particular the dephased baseline D_h and phase contrast z_h for the path projection are identifiable. For h=1,...,N let
$$
 D_h=\frac12\sum_j \rho_{jj} \left(\frac{B_j}{B_j+B_{j-h}}+\frac{B_j}{B_j+B_{j+h}}\right),
 \qquad
 z_h=\sum_{j=0}^{N-h}\frac{\sqrt{B_j B_{j+h}}}{B_j+B_{j+h}}\rho_{j,j+h}.
$$
The acceptance after mean phase choice ψ and centered Gaussian phase noise σ is D_h+exp(−h²σ²/2) Re(exp(ihψ) z_h), with the sign of ψ set by convention. In particular the optimum over ψ **for each h separately** uses |z_h|. The required kernel for h>0 divided by f_j is exactly 1/(choose(j+h,h)+choose(N−j,h)). Solve q a = kernel/f in the folded rows, then form Σ_b a_b m_b. For D_h do the h=0 solve with its diagonal kernel. Thus the readout can be inferred without choosing a positive reconstructed state or making assumptions about the invisible half. This is an expectation identity. It does not implement the individual projection outcome. Direct sample weights can have either sign and their size controls both noise and calibration sensitivity.

A convenient exact test is a balanced spin coherent state |+>^N in the laboratory basis. The amplitude relative to sqrt(B_j) is constant, so D_h+|z_h|=1 for every h. The same holds at an arbitrary equatorial angle with phase readjusted. For an ideal extremal cat state only z_N is nonzero, |z_N|=1/4. Its baseline is D_h=1/2+1/[2(1+choose(N,h))]. It retains the largest baseline at h=N, while D_1=1/2+1/[2(N+1)] is in fact state-independent. Thus an exercise on such states alone would amount to a consistency check. The non-extremal states and deviations from a constant-amplitude division can reveal different structure.

Possible direct bound. For arbitrary mixture of ordinary spin coherent states, |z_h| ≤ max over a binomial input parameter p of the single coherent value. The extremal cat has |z_N|≤2^(−N−1) under that null. For a state with a convex decomposition into pure states on at most m consecutive sites, all z_h vanish at h≥m. More generally, strong z_h constrain populations and coherences and support a calibrated error budget. These claims are conditional on ideal spin rotations and the measurement model. No new experimental evidence is asserted here.
