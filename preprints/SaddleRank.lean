import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Finite algebra for the bidegree result
The hypotheses of these lemmas are supplied by interpolation,
positive quadrature and the endpoint construction in the paper.
No formalization of orthogonal polynomials is assumed.
-/
open Finset
noncomputable section
namespace RankGap
set_option maxHeartbeats 1400000
variable {ι : Type*}

theorem leverage (I : Finset ι) (L v : ι → ℝ)
    (h : ∑ i ∈ I, L i^2 ≤ 1) :
    (∑ i ∈ I, L i*v i)^2 ≤ ∑ i ∈ I, v i^2 := by
  let t := ∑ i ∈ I,L i*v i
  have p : 0 ≤ ∑ i ∈ I, (v i^2 + t^2*L i^2 - 2*t*(L i*v i)) := by
    apply sum_nonneg
    intro i _
    linarith only [sq_nonneg (v i-t*L i)]
  rw [sum_sub_distrib,sum_add_distrib,← mul_sum,← mul_sum] at p
  have d := mul_le_mul_of_nonneg_left h (sq_nonneg t)
  change t^2 ≤ _
  change 0 ≤ _ + _ - _ * t at p
  linarith only [p,d]

theorem priorBound (I : Finset ι) (w : ι → ℝ) (M V : ℝ)
    (hw : ∑ i ∈ I,w i=1) (hc : ∀ i ∈ I, w i*M ≤ V) :
    M ≤ (I.card:ℝ)*V := by
  have g := sum_le_sum hc
  rw [← sum_mul,hw,one_mul,sum_const,nsmul_eq_mul] at g
  exact g

theorem diagonal (I : Finset ι) (L v d : ι → ℝ) {c B h : ℝ}
    (hL : ∑ i ∈ I,L i^2 = 1-c*B)
    (hv : ∑ i ∈ I,L i*(v i-L i) = h*B)
    (hc : c ≤ h) (hb : 0 ≤ B)
    (hs : ∀ i ∈ I, 0 ≤ L i*(v i-L i))
    (hd : ∀ i ∈ I, 1 ≤ d i) :
    1 ≤ ∑ i ∈ I, d i*(L i*v i) := by
  have e (i : ι) : L i*v i = L i^2+L i*(v i-L i) := by ring
  calc
    1 ≤ ∑ i ∈ I,L i*v i := by
      simp_rw [e]
      rw [sum_add_distrib,hL,hv]
      linarith only [mul_le_mul_of_nonneg_right hc hb]
    _ ≤ _ := by
      apply sum_le_sum
      intro i hi
      have p : 0 ≤ L i*v i := by linarith only [sq_nonneg (L i),hs i hi,e i]
      exact le_mul_of_one_le_left p (hd i hi)

theorem lowerSquare (I : Finset ι) (L v : ι → ℝ) {c B h : ℝ}
    (hL : ∑ i ∈ I,L i^2 = 1-c*B)
    (hv : ∑ i ∈ I,L i*(v i-L i) = h*B)
    (hc : c ≤ 2*h) (hb : 0 ≤ B) :
    1 ≤ ∑ i ∈ I,v i^2 := by
  have s : ∑ i ∈ I, (L i^2+2*(L i*(v i-L i))) ≤ ∑ i ∈ I,v i^2 := by
    apply sum_le_sum
    intro i hi
    linarith only [sq_nonneg (v i-L i)]
  rw [sum_add_distrib,← mul_sum,hL,hv] at s
  linarith only [s,mul_le_mul_of_nonneg_right hc hb]

theorem nodalIdentity (I : Finset ι) (a : ι → ℝ) :
    (∑ i ∈ I, a i*((∑ j ∈ I,a j)-a i)) - 2*(∑ j ∈ I,a j)^2 =
      -(∑ j ∈ I, a j)^2 - (∑ i ∈ I,a i^2) := by
  simp_rw [mul_sub]
  have hx (i : ι) : a i*a i=a i^2 := by ring
  simp_rw [hx]
  rw [sum_sub_distrib, ← sum_mul]
  ring

#print axioms leverage
#print axioms priorBound
#print axioms diagonal
#print axioms lowerSquare
#print axioms nodalIdentity
end RankGap
