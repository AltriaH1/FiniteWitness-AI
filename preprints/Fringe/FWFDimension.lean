import FWFMixture
import Mathlib.Tactic.FieldSimp

/-! The complete-scan bound in arbitrary dimension and a tree inequality. -/

namespace FWF

open scoped ComplexConjugate BigOperators

variable {I K H : Type*} [Fintype I] [Fintype K] [Fintype H]

def outside [DecidableEq I] (v : I → I → ℝ) : ℝ :=
  ∑ i, ∑ j, if i=j then 0 else v i j

theorem outside_eq [DecidableEq I] (v : I → I → ℝ) :
    outside v = (∑ i, ∑ j, v i j) - ∑ i, v i i := by
  unfold outside
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  have id : ∀ j, (if i=j then (0:ℝ) else v i j) =
      v i j - (if i=j then v i j else 0) := by
    intro j
    split <;> simp
  simp_rw [id, Finset.sum_sub_distrib]
  simp

theorem outside_bound [DecidableEq I] [Nonempty I] (a : Source I K) :
    (Fintype.card I : ℝ) * outside (fun i j => ‖amp a i‖*‖amp a j‖) ≤
      (Fintype.card K : ℝ)*((Fintype.card I:ℝ)-1) := by
  have hI : 0 ≤ (Fintype.card I:ℝ)-1 := by
    have aux : 1 ≤ (Fintype.card I:ℝ) := by exact_mod_cast Fintype.card_pos (α := I)
    linarith
  have h := mul_le_mul_of_nonneg_right (diagonal a) hI
  rw [outside_eq]
  simp_rw [← Finset.mul_sum, ← Finset.sum_mul, ← sq]
  linarith only [h, square_sum (fun i => ‖amp a i‖)]

theorem ensemble_bound [DecidableEq I] [Nonempty I] (a : H → Source I K)
    (p : H → ℝ) (z : H → I → I → ℂ) (hp : ∀ h, 0 ≤ p h)
    (hs : ∑ h, p h = 1) (hz : ∀ h i j, ‖z h i j‖ ≤ 1) :
    (Fintype.card I : ℝ)*outside (fun i j => ‖tone a p z i j‖) ≤
      (Fintype.card K : ℝ)*((Fintype.card I:ℝ)-1) := by
  have a₁ : outside (fun i j => ‖tone a p z i j‖) ≤
      ∑ h, p h * outside (fun i j => ‖amp (a h) i‖*‖amp (a h) j‖) := by
    unfold outside
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm (s := Finset.univ) (t := Finset.univ)
         (f := fun h i => ∑ j, p h * (if i=j then 0 else ‖amp (a h) i‖ * ‖amp (a h) j‖))]
    apply Finset.sum_le_sum
    intro i _
    rw [Finset.sum_comm (f := fun h j => p h * (if i=j then 0 else
         ‖amp (a h) i‖ * ‖amp (a h) j‖))]
    apply Finset.sum_le_sum
    intro j _
    by_cases e : i=j
    · simp [e]
    · simpa only [if_neg e] using tone_control a p z hp hz i j
  apply (mul_le_mul_of_nonneg_left a₁ (Nat.cast_nonneg _)).trans
  rw [Finset.mul_sum]
  have a₂ : (∑ h, (Fintype.card I:ℝ) * (p h *
      outside (fun i j => ‖amp (a h) i‖ * ‖amp (a h) j‖))) ≤
      ∑ h, p h * ((Fintype.card K : ℝ)*((Fintype.card I:ℝ)-1)) := by
    apply Finset.sum_le_sum
    intro h _
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (outside_bound (a h)) (hp h)
  simpa only [← Finset.sum_mul, hs, one_mul] using a₂

theorem tree_cosine (a b c d q : ℝ) (b0 : 0 ≤ b)
    (c0 : 0 ≤ c) (mass : a^2+b^2=1) (mass' : c^2+d^2=1)
    (delta : a^2-c^2=q) (order : b*c ≤ a*d) :
    1-q ≤ (a*c+b*d)^2 := by
  have p : 0 ≤ (a*d-b*c)*(2*b*c) :=
    mul_nonneg (sub_nonneg.mpr order) (by positivity)
  have e : (a*c+b*d)^2 + (a*d-b*c)^2 = 1 := by
    rw [show (a*c+b*d)^2 + (a*d-b*c)^2 = (a^2+b^2)*(c^2+d^2) by ring, mass, mass']
    ring
  have f : (a*d-b*c)*(a*d+b*c) = q := by
    rw [show (a*d-b*c)*(a*d+b*c) = a^2*(c^2+d^2) - c^2*(a^2+b^2) by ring, mass, mass']
    linarith
  linarith only [e,f,p]

#print axioms outside_eq
#print axioms outside_bound
#print axioms ensemble_bound
#print axioms tree_cosine

end FWF
