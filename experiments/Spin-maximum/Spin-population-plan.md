# Can three probability pairs recover the angle of a spin test?

FiniteWitness-AI · 1 January 2027 UTC · Secondary analysis, specified before calculating these products

The [triangle Hessian proposal](Spin-curvature-plan.md) has passed a first set of finite-spin checks, including asymmetric peaks and saddles. There is a further testable consequence. At a simple, nondegenerate, interior maximum of the three-direction quantum score for a half-odd-integer spin, the same one of the two central magnetic levels must be absent at all three directions. In the cases below the predicted absent level is $-1/2$. With equal weights the three numbers

$$
b_i=\sqrt{p_i(+1/2)p_i(-3/2)}
$$

should be proportional to the barycentric weights of the origin in the triangle of directions. For directions $0,\pi-\delta,\pi+\delta$ these normalized weights are $(2\cos\delta,1,1)/(2+2\cos\delta)$. Thus a reader who has only the populations at the three settings, the correct level labels and the identity of the isolated direction can try $\hat\delta=\arccos[b_0/(b_1+b_2)]$. Existence of such a number is itself a check. Do not clip impossible ratios.

## What is known

The inputs are old graphs from [Vaartjes et al.](https://arxiv.org/abs/2410.07641). Their Table I states, published scores, our previous extractions, aggregate statistics, profile comparisons, phase problems, and the five score tests are already known. These are approximate preparations measured on a grid. The stationary identity refers to an optimized **ideal** state. No assumption that this will hold exactly for real apparatus. The angle comparison is an internal diagnostic with known reference angles. We have not yet evaluated this product test on the graphs. This is neither a blind search nor an independent experiment.

## Frozen comparison

Use all eight measured probabilities in their original order, with indices 0 through 7. The relevant slots for $+1/2,-1/2,-3/2$ are 3,4,5. Use no data-dependent phase or reordering. Use the canonical projected midpoints from equator_recover.py. Separately give conservative bounds retaining the original full width of each color bin. Use the [previous phase analysis](Spin-three-plan.md) with its **subsequently corrected** ideal offsets and the pre-existing nearest rows, in the specified order. The reference angles are the simple stationary peaks of the ideal spin matrices found using the earlier curvature plan.

| Panel | L | Primary rows | Secondary rows at archived high score | Reference delta in radians |
| --- | --- | --- | --- | --- |
| S7-U3 | 4 | 43 80 6 | 44 81 8 | 2.1400780883546 / 4 |
| S9-U3 | 3 | 44 78 9 | 44 79 10 | 2.1301600957294 / 3 |
| S10-3 | 2 | 44 73 15 | 0 30 60 | pi / 3 |

Judge each primary panel separately. Report every number, including failures.

1. Is the population in slot 4 below 0.05 and below that in slot 3 at all three settings?
2. Is the total variation from the ideal triangle weights below 0.05 for the three normalized products?
3. Is the recovered angle real and within 0.15 radians of the ideal reference?

Repeat descriptively on the secondary rows. As a diagnostic control compare the primary result with shifting all three row numbers by the same integer from 0 to 88 modulo 89. Report how many attain a smaller or equal triangle error, how many match or improve the maximum missing population, and how many satisfy both relative comparisons. Include the original shift. These are correlated phases with no randomization assumption, so the fractions are not p-values. Other post hoc checks must be labeled separately.

## 中文说明

已知三个角中哪一个是孤立的，只取每次测量里两个磁能级的概率，就能反推出另外两条方向之间的夹角吗？在精确最优态上，这是一个拟证明的恒等式。重复使用同一份已看过的实验图，只能检验它在实际偏差下能工作到什么程度。先公开公式、取哪几列、怎样计算和怎样判失败。
