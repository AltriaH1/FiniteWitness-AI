import Mathlib.Analysis.CStarAlgebra.Matrix
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NoncommRing
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.Matrix.Trace

open scoped Matrix Matrix.Norms.L2Operator ComplexConjugate BigOperators
open Matrix Finset
noncomputable section
namespace FWDistance
variable {I J K : Type} [Fintype I] [DecidableEq I] [Fintype J] [DecidableEq J]
  [Fintype K] [DecidableEq K]
set_option maxHeartbeats 1500000

abbrev Mat (I : Type) := Matrix I I ℂ
abbrev Coeff (I : Type) := I → I → I → I → ℂ

def act (A : Coeff I) (X : Mat I) : Mat I :=
  Matrix.of fun i j => ∑ k, ∑ l, A i j k l * X k l

def bound (A : Coeff I) (t : ℝ) := ∀ X : Mat I, ‖X‖ ≤ 1 → ‖act A X‖ ≤ t

def symb (A : Coeff I) : Mat I := Matrix.of fun i j => A i j i j

def schur (H X : Mat I) : Mat I := Matrix.of fun i j => H i j * X i j

def hollow (H : Mat I) : Mat I := Matrix.of fun i j => if i=j then 0 else H i j

def sign (a : I) (i : I) : ℂ := if i=a then 1 else -1

theorem entry_le (M : Mat I) (i j : I) : ‖M i j‖ ≤ ‖M‖ := by
  let v : EuclideanSpace ℂ I := EuclideanSpace.single j 1
  have b := (PiLp.norm_apply_le ((Matrix.toEuclideanCLM (𝕜 := ℂ) (n := I)) M v) i).trans
    (((Matrix.toEuclideanCLM (𝕜 := ℂ) (n := I)) M).le_opNorm v)
  have k : ‖v‖ = 1 := by simp [v]
  have bj : WithLp.ofLp v = Pi.single j 1 := by
    funext s
    simp [v, EuclideanSpace.single_apply,Pi.single_apply]
  change ‖(WithLp.ofLp ((Matrix.toEuclideanCLM (𝕜 := ℂ) (n := I)) M v)) i‖ ≤ _ at b
  rw [ofLp_toEuclideanCLM,bj,mulVec_single,k,mul_one] at b
  simpa [Matrix.cstar_norm_def] using b

theorem diag_le (d : I → ℂ) {t : ℝ} (ht : 0≤t) (hd : ∀ i, ‖d i‖ ≤ t) :
    ‖diagonal d‖ ≤ t := by
  rw [Matrix.cstar_norm_def]
  refine ContinuousLinearMap.opNorm_le_bound _ ht ?_
  intro v
  have h : ‖(Matrix.toEuclideanCLM (𝕜 := ℂ) (n := I)) (diagonal d) v‖ ^ 2 ≤ (t*‖v‖)^2 := by
    rw [mul_pow, EuclideanSpace.norm_sq_eq,EuclideanSpace.norm_sq_eq, Finset.mul_sum]
    refine sum_le_sum fun i _ => ?_
    change ‖WithLp.ofLp ((Matrix.toEuclideanCLM (𝕜 := ℂ) (n := I)) (diagonal d) v) i‖ ^ 2 ≤ _
    rw [ofLp_toEuclideanCLM,mulVec_diagonal,norm_mul,mul_pow]
    exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (norm_nonneg _) (hd i) _) (sq_nonneg _)
  exact le_of_sq_le_sq h (by positivity)

theorem reflection_le (a : I) : ‖diagonal (sign a)‖ ≤ 1 := by
  exact diag_le _ zero_le_one (by intro i; unfold sign; split <;> simp)

theorem bound_nonneg {A : Coeff I} {t : ℝ} (h : bound A t) : 0≤t :=
  (norm_nonneg _).trans (h 0 (by simp))

theorem diag_loss {A : Coeff I} {t : ℝ} (h : bound A t)
    (kill : ∀ i, ∑ k, A i i k k = 0) (i : I) :
    ‖A i i i i‖ ≤ t/2 := by
  have s : (act A (diagonal (sign i))) i i =
      ∑ k, ((if k=i then (2:ℂ)*A i i k k else 0) - A i i k k) := by
    simp only [act,Matrix.of_apply]
    apply sum_congr rfl
    intro k _
    simp [diagonal_apply,sign]
    split <;> simp_all
    ring
  rw [Finset.sum_sub_distrib,kill i] at s
  have b := (entry_le _ i i).trans (h _ (reflection_le i))
  rw [s] at b
  simp at b
  linarith

#print axioms entry_le
#print axioms diag_le
#print axioms reflection_le
#print axioms bound_nonneg
#print axioms diag_loss

end FWDistance
