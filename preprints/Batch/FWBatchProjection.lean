import FWBatchGap
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 1800000

variable {ι σ : Type} [Fintype ι] [Fintype σ] [DecidableEq ι]

/-- A family of columns. Its row set need not equal the prescribed grid. -/
def readColumns (P : ι → σ → ℝ) (x : σ → ℝ) (i : ι) :=
  ∑ j, P i j*x j

def restrictColumns (r : σ → ι) (P : ι → σ → ℝ) : (σ → ℝ) →ₗ[ℝ] (σ → ℝ) where
  toFun := fun x j => readColumns P x (r j)
  map_add' := by
    intro x y
    funext i
    simp [readColumns, mul_add, sum_add_distrib]
  map_smul' := by
    intro a x
    funext i
    simp only [readColumns, RingHom.id_apply, Pi.smul_apply, smul_eq_mul, mul_sum]
    apply sum_congr rfl
    intro j _
    ring

def columnError (r : σ → ι) (P : ι → σ → ℝ) (i : ι) (j : σ) :=
  (if i=r j then (1:ℝ) else 0) - P i j

def oneSum (x : σ → ℝ) := ∑ j, |x j|

omit [Fintype σ] in
theorem column_small (r : σ → ι) (P : ι → σ → ℝ)
    {ε : ℝ} (he : 0 ≤ ε)
    (tail : ∀ j, ∑ i, (columnError r P i j)^2 ≤ ε^2) (i : ι) (j : σ) :
    |columnError r P i j| ≤ ε := by
  have t := single_le_sum (s:=univ) (f:=fun l => (columnError r P l j)^2)
    (fun _ _ => sq_nonneg _) (mem_univ i)
  have x := le_trans t (tail j)
  nlinarith [sq_abs (columnError r P i j)]

omit [Fintype ι] in
theorem column_action (r : σ → ι) (P : ι → σ → ℝ)
    {ε : ℝ} (small : ∀ i j, |columnError r P i j| ≤ ε)
    (x : σ → ℝ) (i : ι) :
    |(∑ j, if i=r j then x j else 0) - readColumns P x i| ≤ ε * oneSum x := by
  rw [readColumns, ← sum_sub_distrib,oneSum,mul_sum]
  apply le_trans (abs_sum_le_sum_abs _ _)
  apply sum_le_sum
  intro j _
  have h := mul_le_mul_of_nonneg_right (small i j) (abs_nonneg (x j))
  rw [← abs_mul] at h
  simpa [columnError,sub_mul,ite_mul] using h

omit [Fintype ι] in
theorem sum_bound (r : σ → ι) (inj : Function.Injective r) (P : ι → σ → ℝ)
    {ε : ℝ} (small : ∀ i j, |columnError r P i j| ≤ ε)
    (cutoff : Fintype.card σ * ε ≤ 1/2) (x : σ → ℝ) :
    oneSum x ≤ 2 * oneSum (restrictColumns r P x) := by
  classical
  have nonneg : 0 ≤ oneSum x := sum_nonneg (fun _ _ => abs_nonneg _)
  have all : oneSum x ≤ ∑ j, (ε * oneSum x + |restrictColumns r P x j|) := by
    apply sum_le_sum
    intro j _
    have t : |x j - restrictColumns r P x j| ≤ ε * oneSum x := by
      change |x j - readColumns P x (r j)| ≤ _
      simpa [inj.eq_iff] using column_action r P small x (r j)
    have h := abs_add_le (x j-restrictColumns r P x j) (restrictColumns r P x j)
    rw [sub_add_cancel] at h
    exact h.trans (add_le_add_right t _)
  rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, ← mul_assoc] at all
  have y := mul_le_mul_of_nonneg_right cutoff nonneg
  change oneSum x ≤ _ + oneSum (restrictColumns r P x) at all
  linarith

omit [Fintype ι] in
theorem full_dimension (r : σ → ι) (inj : Function.Injective r) (P : ι → σ → ℝ)
    {ε : ℝ} (small : ∀ i j, |columnError r P i j| ≤ ε)
    (cutoff : Fintype.card σ * ε ≤ 1/2) :
    Function.Surjective (restrictColumns r P) := by
  apply LinearMap.surjective_of_injective
  intro x y e
  have t := sum_bound r inj P small cutoff (x-y)
  rw [map_sub,e,sub_self] at t
  have z : oneSum (0 : σ → ℝ)=0 := by simp [oneSum]
  rw [z,mul_zero] at t
  funext j
  have s := single_le_sum (s:=univ) (f:=fun l => |(x-y) l|)
    (fun _ _ => abs_nonneg _) (mem_univ j)
  have h := le_antisymm (s.trans t) (abs_nonneg _)
  exact sub_eq_zero.mp (abs_eq_zero.mp h)

/-- Interpolate arbitrary signed data of magnitude at most one. The
hypothesis is a squared leakage bound on each of the selected columns.
The conclusion controls every unselected position at once. -/
theorem interpolation (r : σ → ι) (inj : Function.Injective r) (P : ι → σ → ℝ)
    {ε : ℝ} (he : 0 ≤ ε) (cutoff : Fintype.card σ * ε ≤ 1/2)
    (tail : ∀ j, ∑ i, (columnError r P i j)^2 ≤ ε^2)
    (v : σ → ℝ) (hv : ∀ j, |v j|≤1) :
    ∃ x : σ → ℝ, (∀ j, readColumns P x (r j)=v j) ∧
      ∀ i, (∀ j, i≠r j) → |readColumns P x i| ≤ 2*Fintype.card σ*ε := by
  have small := column_small r P he tail
  obtain ⟨x,hx⟩ := full_dimension r inj P small cutoff v
  refine ⟨x,fun j => congrFun hx j,?_⟩
  intro i hi
  have d := column_action r P small x i
  simp only [if_neg (hi _),sum_const_zero, zero_sub, abs_neg] at d
  have m := sum_bound r inj P small cutoff x
  rw [hx] at m
  have z : oneSum v ≤ Fintype.card σ := by
    have h : oneSum v ≤ ∑ _ : σ, (1:ℝ) := sum_le_sum (fun j _ => hv j)
    simpa using h
  apply le_trans d
  rw [mul_comm (2 * (Fintype.card σ : ℝ))]
  apply mul_le_mul_of_nonneg_left _ he
  linarith

omit [Fintype σ] in
/-- Column identity for a real orthogonal projector, in coordinate form. -/
theorem projection_leakage (r : σ → ι) (P : ι → σ → ℝ) (j : σ)
    (ip : ∑ i, (P i j)^2 = P (r j) j) :
    ∑ i, (columnError r P i j)^2 = 1-P (r j) j := by
  have e (i : ι) : (columnError r P i j)^2 =
      (P i j)^2 + (if i=r j then 1-2*P (r j) j else 0) := by
    by_cases h : i=r j
    · subst i; simp [columnError]; ring
    · simp [columnError,h]
  simp_rw [e]
  rw [sum_add_distrib,ip]
  simp
  ring

#print axioms column_small
#print axioms column_action
#print axioms sum_bound
#print axioms full_dimension
#print axioms interpolation
#print axioms projection_leakage

end FWBatch
