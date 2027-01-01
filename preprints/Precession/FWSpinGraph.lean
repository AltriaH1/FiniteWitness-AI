import FWSpinJacobi

noncomputable section
namespace FWSpin

open Finset

def pairCost (l : ℕ) (x : Idx l → ℝ) (i j : Idx l) : ℝ :=
  - L l i j * u l i * u l j * (x i / u l i - x j / u l j)^2

theorem cost_nonnegative (l : ℕ) (x : Idx l → ℝ) (i j : Idx l) :
    0 ≤ pairCost l x i j := by
  by_cases h : i = j
  · simp [pairCost,h]
  have h1 := L_negative l i j h
  have h2 := u_pos l i
  have h3 := u_pos l j
  unfold pairCost
  exact mul_nonneg (mul_nonneg (mul_nonneg (neg_nonneg.mpr h1.le) h2.le) h3.le) (sq_nonneg _)

def flux (l : ℕ) (x : Idx l → ℝ) (i j : Idx l) : ℝ :=
  x i * (L l i j * x j) - x i ^ 2 / u l i * (L l i j * u l j)

theorem pair_expand (l : ℕ) (x : Idx l → ℝ) (i j : Idx l) :
    pairCost l x i j = flux l x i j + flux l x j i := by
  unfold pairCost flux
  rw [L_sym l j i]
  have h1 := u_pos l i
  have h2 := u_pos l j
  field_simp
  ring

theorem flux_sum (l : ℕ) (x : Idx l → ℝ) (i : Idx l) :
    ∑ j, flux l x i j = x i * act (L l) x i - x i ^ 2 := by
  unfold flux
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum]
  change x i * act (L l) x i - x i ^ 2 / u l i * act (L l) (u l) i = _
  rw [L_root, div_mul_cancel₀ _ (u_pos _ _).ne']

theorem graph_identity (l : ℕ) (x : Idx l → ℝ) :
    ∑ i, ∑ j, pairCost l x i j = 2*((∑ i, x i * act (L l) x i) - energy x) := by
  simp_rw [pair_expand, sum_add_distrib]
  rw [sum_comm (f := fun i j => flux l x j i)]
  simp_rw [flux_sum]
  rw [sum_sub_distrib]
  unfold energy
  ring

theorem graph_floor (l : ℕ) (x : Idx l → ℝ) :
    energy x ≤ ∑ i, x i * act (L l) x i := by
  have h : 0 ≤ ∑ i, ∑ j, pairCost l x i j :=
    sum_nonneg fun i _ => sum_nonneg fun j _ => cost_nonnegative l x i j
  rw [graph_identity] at h
  linarith only [h]

#print axioms cost_nonnegative
#print axioms pair_expand
#print axioms flux_sum
#print axioms graph_identity
#print axioms graph_floor

end FWSpin
