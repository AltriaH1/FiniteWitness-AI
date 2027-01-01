import FWBatchRisk
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 1200000
variable {ι κ ω : Type} [Fintype ι] [Fintype κ] [Fintype ω]

/-- A row of the absolute extension cannot exceed its unsigned charge. -/
theorem charge_row (a b k : κ → ℝ) (x y σ : ℝ)
    (ha : ∀ j, 0 ≤ a j) (hb : ∀ j, 0 ≤ b j) (hk : ∀ j, 0 ≤ k j)
    (sgn : |σ| ≤ 1) (row : x-y = σ * ∑ j, k j * (a j - b j)) :
    |x-y| ≤ ∑ j, k j * (a j + b j) := by
  rw [row, abs_mul]
  refine le_trans (mul_le_of_le_one_left (abs_nonneg _) sgn) ?_
  refine le_trans (abs_sum_le_sum_abs _ _) ?_
  apply sum_le_sum
  intro j _
  rw [abs_mul, abs_of_nonneg (hk j)]
  exact mul_le_mul_of_nonneg_left (by
    simpa only [abs_of_nonneg (ha j), abs_of_nonneg (hb j)] using abs_sub (a j) (b j))
    (hk j)

/-- Evaluate a linear weight on an extension by applying the adjoint first. -/
theorem charge_swap (h : ι → ℝ) (k : ι → κ → ℝ) (v : κ → ℝ) :
    ∑ i, h i * ∑ j, k i j * v j = ∑ j, (∑ i, h i * k i j) * v j := by
  simp only [mul_sum, sum_mul, mul_assoc]
  exact sum_comm

/-- Supply in a positive test direction dominates the net early charges. -/
theorem supporting_cost (p q h : ι → ℝ) (k : ι → κ → ℝ) (a b : κ → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i) (hh : ∀ i, 0 ≤ h i)
    (cover : ∀ i, ∑ j, k i j * (a j - b j) ≤ |p i - q i|) :
    ∑ j, (∑ i, h i * k i j) * (a j - b j) ≤ ∑ i, h i * (p i + q i) := by
  rw [← charge_swap]
  apply sum_le_sum
  intro i _
  apply mul_le_mul_of_nonneg_left _ (hh i)
  refine le_trans (cover i) ?_
  simpa only [abs_of_nonneg (hp i), abs_of_nonneg (hq i)] using abs_sub (p i) (q i)

/-- Use a second array for an observation after coarsening. -/
theorem projected_cost (P Q : ω → ℝ) (l : ω → κ → ℝ) (a b : κ → ℝ)
    (cover : ∀ i, |P i - Q i| ≤ ∑ j, l i j * (a j + b j)) :
    ∑ i, |P i-Q i| ≤ ∑ j, (∑ i, l i j) * (a j + b j) := by
  have he := charge_swap (fun _ => 1) l (fun j => a j + b j)
  simp only [one_mul] at he
  rw [← he]
  exact sum_le_sum fun i _ => cover i

/-- A sufficient condition for a sharp or approximate total variation certificate.
The signed extension at the original resolution and the absolute upper
bound after observation can be different. All sums use counting measure. -/
theorem dual_visibility (p q h : ι → ℝ) (P Q : ω → ℝ)
    (k : ι → κ → ℝ) (l : ω → κ → ℝ) (a b : κ → ℝ) {τ : ℝ}
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i) (hh : ∀ i, 0 ≤ h i)
    (norm : ∑ i, h i * (p i + q i) = 2 * τ)
    (support : ∀ i, ∑ j, k i j * (a j - b j) ≤ |p i - q i|)
    (project : ∀ i, |P i - Q i| ≤ ∑ j, l i j * (a j + b j))
    (pay : ∑ j, ((∑ i, h i * k i j) + ∑ i, l i j) * b j <
       ∑ j, ((∑ i, h i * k i j) - ∑ i, l i j) * a j) :
    (∑ i, |P i-Q i|)/2 < τ := by
  have x := supporting_cost p q h k a b hp hq hh support
  have y := projected_cost P Q l a b project
  rw [norm] at x
  simp only [add_mul, sub_mul, mul_add, mul_sub, sum_add_distrib, sum_sub_distrib] at x y pay
  linarith

/-- Recover both inequalities for the full-resolution comparison from a
single signed kernel identity, including nonsymmetric laws. -/
theorem same_resolution (p q h σ : ι → ℝ) (k : ι → κ → ℝ)
    (a b : κ → ℝ) {τ : ℝ}
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i) (hh : ∀ i, 0 ≤ h i)
    (ha : ∀ j, 0 ≤ a j) (hb : ∀ j, 0 ≤ b j) (hk : ∀ i j, 0 ≤ k i j)
    (norm : ∑ i, h i * (p i + q i) = 2 * τ)
    (sgn : ∀ i, |σ i| = 1)
    (row : ∀ i, p i-q i = σ i * ∑ j, k i j * (a j - b j))
    (pay : ∑ j, ((∑ i, h i * k i j) + ∑ i, k i j) * b j <
       ∑ j, ((∑ i, h i * k i j) - ∑ i, k i j) * a j) :
    (∑ i, |p i-q i|)/2 < τ := by
  refine dual_visibility p q h p q k k a b hp hq hh norm ?_ ?_ pay
  · intro i
    rw [row,abs_mul,sgn,one_mul]
    exact le_abs_self _
  · exact fun i => charge_row a b (k i) _ _ _ ha hb (hk i) (sgn i).le (row i)

/-- The sum of both testing errors is at least the product of the
one-observation overlaps, without excluding atoms of probability zero. -/
theorem tv_to_errors (p q : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i)
    (sp : ∑ i, p i = 1) (sq : ∑ i, q i = 1) (N : ℕ)
    (f : (Fin N → ι) → ℝ) (hf : ∀ x, 0 ≤ f x ∧ f x ≤ 1) :
    (1-(∑ i, |p i-q i|)/2)^N ≤ avg p N f + avg q N (fun x => 1-f x) := by
  classical
  let w := fun i => min (p i) (q i)
  have hw : ∀ i, 0 ≤ w i := fun i => le_min (hp i) (hq i)
  have he : (∑ i, w i) = 1-(∑ i, |p i-q i|)/2 := by
    have hj : ∀ i, |p i-q i| = p i + q i - 2*w i := by
      intro i
      dsimp only [w]
      rcases le_total (p i) (q i) with h|h
      · rw [min_eq_left h,abs_of_nonpos (sub_nonpos.mpr h)]
        ring
      · rw [min_eq_right h,abs_of_nonneg (sub_nonneg.mpr h)]
        ring
    simp_rw [hj]
    rw [sum_sub_distrib,sum_add_distrib,sp,sq,← mul_sum]
    ring
  have mass := Fintype.prod_sum (ι:=Fin N) (κ:=fun _ => ι) (fun _ i => w i)
  have hwprod : ∑ x, word w N x = (∑ i, w i)^N := by
    simpa [word] using mass.symm
  rw [← he, ← hwprod, avg, avg, ← sum_add_distrib]
  apply sum_le_sum
  intro x _
  have u : word w N x ≤ word p N x :=
    prod_le_prod (fun i _ => hw (x i)) (fun i _ => min_le_left _ _)
  have v : word w N x ≤ word q N x :=
    prod_le_prod (fun i _ => hw (x i)) (fun i _ => min_le_right _ _)
  have u' := mul_le_mul_of_nonneg_right u (hf x).1
  have v' := mul_le_mul_of_nonneg_right v (sub_nonneg.mpr (hf x).2)
  linarith

/-- A strict total variation bound and a strict survival inequality
exclude the requested two-sided error level. -/
theorem no_two_errors (p q : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i)
    (sp : ∑ i, p i = 1) (sq : ∑ i, q i = 1) (N : ℕ)
    (f : (Fin N → ι) → ℝ) (hf : ∀ x, 0 ≤ f x ∧ f x ≤ 1)
    {τ ε : ℝ} (ht : τ ≤ 1) (htv : (∑ i, |p i-q i|)/2 < τ)
    (sep : 2*ε < (1-τ)^N) :
    ε < avg p N f ∨ ε < avg q N (fun x => 1-f x) := by
  have h := tv_to_errors p q hp hq sp sq N f hf
  have e : (1-τ)^N ≤ (1-(∑ i, |p i-q i|)/2)^N :=
    pow_le_pow_left₀ (sub_nonneg.mpr ht) (by linarith) N
  by_contra! hno
  linarith [hno.1,hno.2]

#print axioms charge_row
#print axioms charge_swap
#print axioms supporting_cost
#print axioms projected_cost
#print axioms dual_visibility
#print axioms same_resolution
#print axioms tv_to_errors
#print axioms no_two_errors

end FWBatch
