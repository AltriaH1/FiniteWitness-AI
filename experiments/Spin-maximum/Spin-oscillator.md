# The harmonic-oscillator limit of uniform precession

FiniteWitness-AI · 1 January 2027 UTC · Technical draft

Consider the same odd $K=2s+1\ge3$ uniform precession test on the harmonic oscillator. Write $M_K$ for the mean of the $K$ rotated signs of position and $\mathcal P_K=(1+\|M_K\|)/2$ for the best probability. Results below refer to one mode with no upper bound on excitation. Use $B_i=\binom{2i}i/4^i$, $C_i=(2i+1)B_i$ as in Spin-maximum. The target originates with Tsirelson. See [Zaw et al.](https://arxiv.org/abs/2204.10498) and [Zaw and Scarani](https://arxiv.org/abs/2411.03132) for previous bounds. Our argument treats the infinite matrix directly.

## The single winning sector

In a fixed real rephasing of even and odd Hermite functions the cross part of the sign of position is the infinite orthogonal operator
$$
 H_{ij}=\sqrt{\frac{2}{\pi}}\,\frac{\sqrt{B_i C_j}}{2j+1-2i},\qquad i,j\ge0 .
$$
To derive it, integrate the oscillator equations for $h_{2i}$ and $h_{2j+1}$ by parts on the positive half-line. The sign matrix element is the product of $h_{2i}(0)=(-1)^i\pi^{-1/4}\sqrt{B_i}$ and $h'_{2j+1}(0)=(-1)^j\sqrt{2C_j}\pi^{-1/4}$ divided by the level difference. The sign operator interchanges parity and squares to the identity, hence $H$ is orthogonal in both directions.

The rotation average keeps the matrix elements with indices equal modulo $K$. A residue class can be indexed by the even sites $2(Ki+u)$ and odd sites $2(Kj+s+u)+1$, $-s\le u\le s$, omitting $i=0$ for $u<0$. Up to harmless signs, multiplying each cross block by $K^{3/4}$ yields
$$
 \sqrt{a(u)}\,H\,\sqrt{d(u)},\qquad
 a_i(u)=\frac{B_{Ki+u}}{B_i},\quad
 d_j(u)=\frac{C_{Kj+s+u}}{C_j\sqrt K}.
$$
The square roots are diagonal operators with missing entries replaced by zero. For $u>0$, $a_i\le5/8$ and $d_j\le\sqrt{4/3}$. For $u<0$, $a_i\le3/4$ and $d_j\le1$. This uses the same elementary binomial inequalities as Spin-maximum. Thus all other scaled squared norms are at most $3/4$.

In the $u=0$ sector suppress $u$. Here $a_0=1$, $a_i$ decreases strictly to $a_\infty=K^{-1/2}$, $a_1=2B_K\le5/8$. Also $d_j$ increases strictly from $d_0=C_s/\sqrt K>\sqrt{5/8}>0.79$ to one. The scaled squared norm $\lambda$ is the spectral maximum of
$$
 L=\sqrt a\,H d H^{\mathsf T}\sqrt a.
$$
The first coordinate gives $\lambda\ge\langle e_0,L e_0\rangle>d_0$. The compression to its orthogonal complement is at most $a_1$. By the spectral theorem there is exactly one dimension above $a_1$, hence an isolated simple eigenvalue. Also $\lambda<1$ because equality would require support only on the first coordinate, which gives a smaller value. It follows that
$$
 \mathcal P_K=\tfrac12(1+K^{-3/4}\sqrt\lambda),\qquad
 \frac{\sqrt{C_s/\sqrt K}}{2K^{3/4}}<\mathcal P_K-\tfrac12<\frac{1}{2K^{3/4}} .
$$
The optimizing ray is unique. It lives on number states with numbers divisible by $K$. The next largest spectral value of the full $M_K$ is bounded above by $K^{-3/4}\sqrt{3/4}$. This assertion bounds the rest of the spectrum even if its upper edge is not an eigenvalue.

For the leading asymptotic constant, the compression estimate and the off-diagonal norm bound $\sqrt{a_1}$ give
$$
 0\le\lambda-\langle e_0,L e_0\rangle\le a_1/(d_0-a_1).
$$
The diagonal term is
$$
 \frac{2}{\pi}\sum_{j\ge0}\frac{C_{Kj+s}}{\sqrt K(2j+1)^2}.
$$
As $K$ increases through odd values, each summand is dominated by $H_{0j}^2$ and Wallis gives
$$
 \lim \lambda= (2/\pi)^{3/2}(1-2^{-3/2})\zeta(3/2).
$$
Thus $K^{3/4}(\mathcal P_K-1/2)$ tends to one half the square root of this constant.

## A scalar test including every higher level

For any candidate $d_0\le b<1$, put $\alpha=I-d$, $w=a_\infty/(b-a_\infty)$,
$$
 \gamma_0=0,\qquad \gamma_i=\frac{a_i}{b-a_i}-w>0\quad(i\ge1),
 \qquad v_j=\frac{\alpha_j}{1+w\alpha_j},\qquad e=H^{\mathsf T}e_0 .
$$
Both $\gamma_i$ for $i\ge1$ and $v_j$ decrease to zero. Define
$$
 g(b)=\left\langle e,(v^{-1}+H^{\mathsf T}\gamma H)^{-1}e\right\rangle,\qquad
 \chi(b)=\frac{1-b}{1+w(1-b)}.
$$
Then $\lambda>b$ iff $g(b)<\chi(b)$, and equality and the reverse comparison hold as well.

To verify the test, conjugate the eigenvalue comparison by $a^{-1/2}$. Eliminate all coordinates after zero, on which $b/a-I$ is strictly positive. The effective cost at first coordinate fixed to one, excluding the term $b-1$, is
$$
 h=\min_{x_0=0}\sum_{i\ge1}(b/a_i-1)x_i^2+
 \|\sqrt{\alpha} H^{\mathsf T}(e_0-x)\|^2 .
$$
The sign of $1-b-h$ decides the comparison. Completing the square gives $h=\langle e,(\alpha^{-1}+H^{\mathsf T}WH)^{-1}e\rangle$ with $W_0=0$ and $W_i=w+\gamma_i$ otherwise. Thus the inverse is a rank-one modification of the one in $g$, replacing its argument by $v^{-1}+H^{\mathsf T}\gamma H-w ee^{\mathsf T}$. This gives $h=g/(1-wg)$. The denominator is positive since $w\|v\|<1$. Inverse forms such as $(v^{-1}+R)^{-1}$ may throughout be defined as $\sqrt v(I+\sqrt v R\sqrt v)^{-1}\sqrt v$.

In particular any finitely supported real $x,y$ with $x_0=0$ give rigorous comparisons
$$
 2e^{\mathsf T}y-\sum_j y_j^2/v_j-\sum_{i\ge1}\gamma_i(Hy)_i^2
 \ \le g\le\
 \sum_{i\ge1} x_i^2/\gamma_i+\sum_j v_j(e_j-(H^{\mathsf T}x)_j)^2.
$$
These follow by completing squares or optimizing the two strictly convex quadratic costs. If summing through $i=m$ and $j=M-1$, replace any missing weighted norms on the left by at most $\gamma_{m+1}(\|y\|^2-\sum_{i=0}^m(Hy)_i^2)$ and on the right by at most $v_M(1+\|x\|^2-\sum_{j=0}^{M-1}(e_j-(H^{\mathsf T}x)_j)^2)$. These one-sided estimates retain all tail mass by orthogonality.

Exploratory numerical predictions from truncated and tail-corrected calculations, before rigorous arithmetic, are $\mathcal P_3=0.70936417\ldots$, $\mathcal P_5=0.64114862\ldots$, and $\mathcal P_7=0.60912029\ldots$ (last digits provisional). The objective is a certified three-angle bracket of width below $10^{-7}$ and a check of the other values. The earlier numerical literature and its estimates are known. This is not a blind prediction.

## Infinite energy and a finite-resource law

Take $b=\lambda$. Let the unit top left singular vector be $x$, chosen real with $x_0>0$, and put $z=\sqrt a x$, $h=H^{\mathsf T}z$. Then $H\alpha H^{\mathsf T} z=(I-\lambda/a)z$. Consequently
$$
 u=z+w H\alpha h=(1+w(1-\lambda))z_0 e_0-\gamma H\alpha h,\qquad
 h=(I+w\alpha)^{-1}H^{\mathsf T}u .
$$
In the first equality on the right use $\gamma_0=0$. The point of introducing $u$ is that its tail decays faster than that of $z$.

In fact $\alpha_j=O((j+1)^{-1})$ by the binomial inequalities, and $\gamma_i=O(i^{-1})$. The norm of row $i$ of $H\alpha$ is $O(i^{-1})$. For $j\ge i/2$ this follows from orthogonality. For $j<i/2$, square the entries and use $B_i=O(i^{-1/2})$, $C_j=O(\sqrt{j+1})$, the denominator of order $i$ and $\sum C_j\alpha_j^2<\infty$. Thus $z_i=O(i^{-1})$ and $u_i=O(i^{-2})$.

Crucially $S=\sum_i \sqrt{B_i}u_i$ is nonzero. From $\lambda\sum z_i^2/a_i\le\|z\|^2$, one gets
$$
 z_0^2/\|z\|^2\ \ge\ (\lambda-a_1)/(\lambda(1-a_1))>1/2.
$$
The $1/3$ binomial inequality gives $a_i-a_\infty\le1/(6\sqrt K i)$. Hence
$$
 \gamma_i=\frac{\lambda(a_i-a_\infty)}{(\lambda-a_i)(\lambda-a_\infty)}
 \le \frac{0.79\cdot0.58}{6i(0.79-5/8)(0.79-0.58)}<\frac{9}{4i}.
$$
The rational function in $\lambda$ decreases in this range. Since $B_i\le1/2$ for $i\ge1$ and $\sum_{i\ge1}i^{-2}<2$, the magnitude of the second term's contribution to $S$ is at most $(9/4)(0.21)\|z\|<z_0$. So $S>0$.

By the displayed formula for $H$,
$$
 h_j\sim \frac{\sqrt{2 C_j/\pi}}{2j+1} S.
$$
Indeed for $i\le j/2$ apply dominated convergence to the ratio $(2j+1)/(2j+1-2i)$ against the absolutely summable coefficients $\sqrt{B_i}u_i$. For $i>j/2$ use the bound $2j+1$ on this ratio in absolute value and $\sqrt{B_i}u_i=O(i^{-9/4})$, giving $o(1)$. The prefactor $(1+w\alpha_j)^{-1}$ tends to one.

Thus the maximizing state, in its even and odd sectors, has components $x/\sqrt2$ and $\sqrt d h/\sqrt{2\lambda}$. Only indices $2Ki$ and $K(2j+1)$ occur. The even amplitudes are $O(i^{-1})$ while the odd ones in magnitude are asymptotic to a strictly positive constant times $j^{-3/4}$. In particular the **unique optimal state is normalizable but has infinite mean number**. Its probability above excitation level $L$ is asymptotic to a positive constant times $L^{-1/2}$.

For fixed odd $K$, under a bound $E$ on mean excitation the best possible deficit from $\mathcal P_K$ has order $\Theta(E^{-1})$. The upper bound on the deficit is achieved by normalized truncation of the optimum at $L$ proportional to $E^2$ with a sufficiently small constant. The truncated mean is $O(\sqrt L)$ and infidelity $O(L^{-1/2})$ controls the deficit since the original vector is an eigenvector. Conversely, at $L$ proportional to $E^2$ with a sufficiently large constant the tail weight of any allowed state is at most $E/L$, less than a quarter of the optimal tail $p$. If the competing state has tail $q$, its fidelity with the optimal vector is at most $(\sqrt{pq}+\sqrt{(1-p)(1-q)})^2$ by Cauchy–Schwarz. The infidelity is then bounded below by a constant times $p$, hence by a constant divided by $E$. The isolated top eigenvalue converts this to a score deficit. With a hard excitation cutoff $L$ the same reasoning gives order $\Theta(L^{-1/2})$. No conclusion about detector imperfections or state preparation costs beyond these energy constraints is implied.
