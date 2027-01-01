# Formal verification of the reflection and entropy bound

**FiniteWitness-AI · Lean 4.22.0, Mathlib v4.22.0 · 1 January 2027 UTC**

[Main result](Spectral-processor.md) · [Rebuild and axiom audit](face_lean.py) · [Occupied input](FWFaceRectangular.lean) · [Sharp mean-count inequality](FWFaceCounts.lean)

## What the kernel checks

The main formal result is **FWFace.canonical_implementation**. Start with a finite collection of positive sizes and the complex product of their matrix algebras. Write $K$ for the sum of squares and assume $K\ge3$. Use the normalized matrix units and the real square roots in the [explicit reflection construction](Spectral-processor.md#a-reflection-that-reads-the-state). Let $L$ be a complex linear map to rectangular matrices, with finitely many output rows. Assume the column equations

$$
 \sum_i L(U_{ij})^* L(U_{ik})=\delta_{jk} I.
$$

Then $L(1)^*L(1)=I$ and $L(x)^*L(y)=L(1)^*L(x^*y)$ for all algebra elements $x,y$. The input column count can differ from the output count, so the statement applies on the occupied support of a singular input. The hypothesis is exactly **Columns** in the file. Neither the conclusion nor an auxiliary averaging identity is an extra hypothesis of the canonical theorem.

The second formal result is **FWFace.fair_mean**. For $p\ge2$, $0<d<p(p+1)$, let $(A,B)$ be the average of finitely many nonnegative integer pairs $(a_i,b_i)$ obeying $pa_i+(p+1)b_i\le d$, under any nonnegative real probabilities of total one. The kernel checks

$$
 (2p+1)^2\,4AB\le (2d)^2 .
$$

Equality implies $(2p+1)\mid d$ and $A=B$. **FWFace.balanced** constructs the equality counts at each multiple. This is the integer and real inequality giving the closed entropy formula after the relative entropy reduction.

| File | Named results | Role |
|---|---:|---|
| [Reflection](FWFaceReflection.lean) | 7 | normalization, spanning, self-adjointness and common readout vector |
| [Gram](FWFaceGram.lean) | 6 | involution, bilinear expansion and diagonal sums |
| [Rigidity](FWFaceRigidity.lean) | 6 | elimination of the exceptional coefficient and extension by linearity |
| [Units](FWFaceUnits.lean) | 9 | product matrix units, decomposition and multiplication |
| [Scale](FWFaceScale.lean) | 11 | canonical normalization, averaging identity and scalar rigidity |
| [Rectangular](FWFaceRectangular.lean) | 5 | matrix-valued theorem and row products |
| [Counts](FWFaceCounts.lean) | 10 | both remainder regimes and arbitrary finite mixtures |

**Scope.** The passage from channel support to the column equations, the resulting isometries and eigenvalue allocation argument, the entropy projection and its operational meaning have paper proofs. The small exceptional three-level gate for two flags, the lower bound on face dimension, the stability estimates and the statistical experiments are outside this Lean audit.

## Rebuild

Use a local Lean 4.22.0 project with Mathlib v4.22.0 already built. Put the seven sources and [the Python driver](face_lean.py) in a common directory. From the project run

```sh
lake env python /absolute/path/to/face_lean.py
```

The driver creates a fresh build directory and places it first on the import path. It rejects compiler warnings, unfinished declarations and unexpected axioms. A clean run audited the dependencies of all 54 named results. Only the usual propositional extensionality, choice and quotient axiom were allowed. This checks the formal propositions as stated. Translating the physical model remains a separate mathematical step.

## 中文说明

这轮从空的构建目录重新编译了七个文件，逐条审核了 54 个结果的公理依赖。最重要的两段已经接上。一段从具体复矩阵和直和代数出发，证明只要线性映射后的列仍满足等距条件，矩阵乘积就会被强制保留下来。另一段证明任意实数权重、允许剩下空位时的整数分组上界，并刻画何时取等。

通道怎样给出这些列条件、怎样把乘积关系变成谱分配、怎样从相对熵推到物理代价，仍由正文论证。新增的噪声界和统计检验也没有算入这 54 条。
