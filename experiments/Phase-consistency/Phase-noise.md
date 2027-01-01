# The exact leading cost of white noise for the phase example

FiniteWitness-AI · January 2027 · [Family and notation](Phase-consistency.md) · [Numerical checks](spin_phase_noise.py)

Keep $m\ge2$ and set

$$
a=\frac25,\quad c=\frac35,\quad d=\frac{37}{50},\qquad
\beta_m=\frac{41}{50}-\frac{1}{25m^2},\quad
r_m=\frac{m\beta_m-1}{m-1}.
$$

Write $C_m$ for the correlation matrix on $A,B,T,V,U_1,\ldots,U_m$ in the main note and $\eta_m$ for the least $\epsilon$ in $[0,1]$ making $(1-\epsilon)C_m+\epsilon I$ a phase mixture. Compactness gives attainment, and convexity gives the entire interval above it.

**Theorem.** For this family the exact leading order is

$$
\lim_{m\to\infty}m^4\eta_m=\frac{81}{6400}.
$$

The distance of the parameter $\beta_m$ from its zero-noise compatibility threshold was chosen to be of order $m^{-2}$. The additional square in this theorem comes from how an angular deviation enters a nearly saturated correlation. The theorem concerns a particular sequence, with no claim about a universal dependence on the number of levels. Only the coarser finite-size exclusion in the main note has Lean support.

## 1. A necessary bound

Suppose a representation exists, let $s=1-\epsilon$ and $U=m^{-1}\sum U_j$. Multiply every label in each outcome by a common phase, making $A=q+ip$, $B=q-ip$ for real $q,p$ with $q^2+p^2=1$. This is possible by taking a square root of $AB$. Write $t=e^{-i\pi/4}T$, $R=t-q-p$ and

$$
 H=V-\tfrac34 U,\qquad L=H-\tfrac45 q.
$$

Write $\|X\|_2^2=\mathbb E |X|^2$. The target moments give

$$
\begin{gathered}
 \mathbb E q^2=\mathbb E p^2=1/2,\qquad \mathbb E pq=0,\\
 \mathbb E[tq]=\mathbb E[tp]=s/2,\qquad
 \mathbb E[Vq]=as,\qquad\mathbb E[Vp]=\mathbb E[Uq]=\mathbb E[Up]=0,\\
 \mathbb E[t\bar V]=as,\quad \mathbb E[t\bar U]=0,\quad
 \mathbb E[U\bar V]=ds,\quad \|U\|_2^2=B_m:=s\beta_m+\epsilon/m .
\end{gathered}
$$

In particular $\|R\|_2^2=2\epsilon$, $\mathbb E[R\bar H]=0$ and $\mathbb E[Rq]=-\epsilon/2$. We have $|H|\le7/4$ and

$$
 2|pq|=\big||q+p|^2-|t|^2\big|\le(1+\sqrt2)|R|,
 \qquad \|pq\|_2\le\tfrac74\sqrt\epsilon.
$$

Define a nonnegative slack

$$
 S=\mathbb E\left[p^2|U-V|^2+\tfrac43 q^2|L|^2+
        \tfrac{64}{75}p^2q^2+\tfrac14 p^2(1-|U|^2)\right].
$$

An exact square completion gives

$$
 G=2ds-\tfrac34 B_m-\tfrac58-\tfrac{82}{75}+\tfrac{32}{15}as
   =\tfrac{32}{15}\mathbb E[p^2q\,\Re H]-S.
 \tag{1}
$$

Indeed split $2\Re(U\bar V)$ using the weights $2p^2$ and $2q^2$. In the first part use $2\Re(U\bar V)=1+|U|^2-|U-V|^2$. In the second use

$$
 \Re(U\bar V)=\tfrac38|U|^2+\tfrac23|V-\tfrac45q|^2+
     \tfrac45 q\,\Re U-\tfrac23|L|^2 .
$$

The constant in the limit depends on a cancellation that the bound in the main note discards. Since $|t|=1$,

$$
 p^2q=-p^2\Re R-pq\Re R-\tfrac12p|R|^2.
$$

Put $D=\mathbb E[p^2q\Re H]$. Using $2\Re R\Re H=\Re(RH+R\bar H)$ and Cauchy–Schwarz,

$$
 D\le \tfrac12\|R\|_2\|p^2 H\|_2+
 \tfrac12\big|\mathbb E[p^2 R\bar H]\big|+
 \tfrac74\|pq\|_2\|R\|_2+\tfrac74\epsilon.
$$

On one side use $H=V/4+3(V-U)/4$ to obtain
$\|p^2 H\|_2\le1/(4\sqrt2)+(3/4)\sqrt S$. On the other side use the orthogonality of $R$ and $H$ to switch the weight from $p^2$ to $q^2$. This gives

$$
\begin{aligned}
 \big|\mathbb E[p^2 R\bar H]\big|
 &=\big|\mathbb E[q^2 R\bar H]\big|\\
 &\le \|R\|_2\sqrt{3S/4}
   +\tfrac45\big(\epsilon/2+\|pq\|_2\|R\|_2\big),
\end{aligned}
$$

where $q^3=q-p^2 q$. Combining these estimates yields

$$
 D\le\tfrac18\sqrt\epsilon+\tfrac65\sqrt{\epsilon S}+8\epsilon.
$$

In (1) maximize $(64/25)\sqrt{\epsilon S}-S$ over $S\ge0$. Since
$G\ge3/(100m^2)-(7/3)\epsilon$, we have

$$
 \frac{3}{100m^2}\le\frac4{15}\sqrt\epsilon+22\epsilon .
 \tag{2}
$$

This gives the claimed lower limit $(9/80)^2$ after multiplying by $m^2$ and considering any subsequence with bounded $m^4\epsilon$.

## 2. A six-outcome law matching the first-order bound

The following construction uses six anchor outcomes, followed by an exchangeable choice of tail phases. All equations below hold exactly for sufficiently small positive $w$. Define

$$
 h=\tan^2 w,\quad b=\frac1{2\cos^2w},\quad f=1-b,\quad
 \theta=\arctan\frac{h}{2-h},\qquad
 s=\tfrac12\sqrt{(2-h)^2+h^2},\quad \epsilon=1-s,\quad z=1/\sqrt2 .
$$

Here $b$ denotes a probability only in this section. In each outcome set $A=q+ip$, $B=q-ip$ and $T=e^{i\pi/4}t$.

* With probability $f$ take $(q,p)=(\cos\theta,-\sin\theta)$ and $t=1$. Use a fair sign $\sigma$ and put $V=V_0+i\sigma V_1$ and $U=U_0+i\sigma U_1$.
* With probability $b$ take independent fair signs $\sigma,\nu$ and set
  $(q,p)=(\sin(\theta+\sigma w),\cos(\theta+\sigma w))$ and $t=\cos w+i\nu\sin w$. Set $U=z(\sigma+i\nu)$ and $V=v+\sigma e+i\nu\sqrt{1-(v+\sigma e)^2}$.

The first two lines of moment conditions for $q,p,t$ follow from $b\cos^2w=1/2$ and

$$
 f=\tfrac{s}2(\cos\theta-\sin\theta),\quad
 b\cos^2w=\tfrac{s}2(\cos\theta+\sin\theta).
$$

To set the other moments define

$$
 v=\frac{as\sin\theta}{b\cos w},\qquad
 M(v,e)=\frac{\sqrt{1-(v+e)^2}+\sqrt{1-(v-e)^2}}2.
$$

Solve near $e=z$ for

$$
 M(v,e)-e=\frac{as(1-\cos\theta-\sin\theta)}{b\sin w}.
$$

The right side extends analytically by zero at $w=0$. The derivative of the left side with respect to $e$ is $-2$ there, so a real analytic solution exists. Now take

$$
\begin{aligned}
 V_0&=(as\cos\theta-b e\sin w)/f,\qquad V_1=\sqrt{1-V_0^2},\\
 U_0&=-b z\sin w/f,\qquad
 U_1=\frac{ds-bz(e+M(v,e))-fU_0V_0}{f V_1}.
\end{aligned}
$$

All these choices use only $w$, independent of $m$. To verify the formulas, take the components of $(q,p)$ along $(\cos\theta,-\sin\theta)$ and $(\sin\theta,\cos\theta)$. The first component equals $1$ or $\sigma\sin w$, the second $0$ or $\cos w$. The definitions of $v,V_0$ give the two correlations $as\cos\theta,as\sin\theta$ with $V$. The corresponding pair for $U$ is zero. Also
$\mathbb E[t\bar V]=fV_0+b(v\cos w+M(v,e)\sin w)=as$ and $\mathbb E[t\bar U]=0$. The definition of $U_1$ gives $\mathbb E[U\bar V]=ds$. The quantity $|U|$ never exceeds one, since it is exactly one on the second branch and tends to $4/5$ on the first.

The law requires a tail mean of squared size

$$
 B_*(w)=f(U_0^2+U_1^2)+b.
$$

At $w=0$ we have $(V_0,V_1,U_0,U_1)=(4/5,3/5,0,4/5)$. The derivative of $e+M(v,e)$ vanishes there, as $v'(0)=0$ and $M_e(0,z)=-1$. In the same order the derivatives of the four displayed coordinates are $(-z,4z/3,-z,-4z/9)$. Hence

$$
 B_*(w)=\tfrac{41}{50}-\tfrac{16}{45\sqrt2}w+O(w^2)
        =\tfrac{41}{50}-\tfrac{16}{45}\sqrt\epsilon+O(\epsilon),
 \qquad \epsilon=w^2/2+O(w^4).
$$

For any fixed $k>9/80$, take $w=k\sqrt2/m^2$. Then $B_*(w)<B_m$ for all sufficiently large $m$. Increase $\mathbb E|U|^2$ to $B_m$ while preserving the conditional mean of $U$, and resolve it into $m$ phases by the permutation construction in [the main note](Phase-consistency.md). Their mutual correlation is $(m B_m-1)/(m-1)=sr_m$. This attains a white-noise fraction with $m^4\epsilon\to k^2$. Let $k$ decrease to $9/80$ to finish the proof.

## 3. Finite checks

[The checks](spin_phase_noise.py) solve $B_*(w)=B_m$ on a small interval for selected finite sizes. Each time, they rebuild the complex moments from the six outcomes. The reported values are numerical sufficient noise estimates for that construction. They do not assert finite-size optimality. The lower estimates are from (2). See [the data](Phase-noise.csv).

## 中文说明

这族例子刻意把尾部的平均相关性设在兼容边界旁边。所有真子集都能单独解释。要让整体也能解释，往相关矩阵里混入多大比例的单位矩阵才够？把最小比例乘以 $m^4$，极限恰为 $81/6400$，这里 $m$ 是总能级数减四。证明一边限制任何随机相位模型，另一边写出六种情形构成的模型，再把一个平均值拆成 $m$ 个单位相位。二者在极限里吻合。这个结论只针对这族构造，无法给实验器件的噪声强度定标。
