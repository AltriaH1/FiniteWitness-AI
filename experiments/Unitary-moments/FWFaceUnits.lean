import FWFaceRigidity
import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Matrix.Basis
import Mathlib.Algebra.Star.Pi

noncomputable section
namespace FWFace
open Finset
set_option maxHeartbeats 850000
variable {I : Type} [Fintype I] [DecidableEq I] {m : I → ℕ}

abbrev Labels (m : I → ℕ) := (Σ i, Fin (m i) × Fin (m i))
abbrev Blocks (m : I → ℕ) := (i : I) → Matrix (Fin (m i)) (Fin (m i)) ℂ

def E (i : I) (a b : Fin (m i)) : Blocks m :=
  Pi.single i (Matrix.single a b 1)

omit [Fintype I] in
theorem E_here (i : I) (a b : Fin (m i)) : E i a b i = Matrix.single a b 1 :=
  Pi.single_eq_same _ _

omit [Fintype I] in
theorem E_there {i j : I} (a b : Fin (m i)) (h : j ≠ i) : E i a b j = 0 :=
  Pi.single_eq_of_ne h _

omit [Fintype I] in
theorem E_star (i : I) (a b : Fin (m i)) : star (E i a b) = E i b a := by
  funext j
  by_cases e : j=i
  · subst j
    simp only [Pi.star_apply,E_here,Matrix.star_eq_conjTranspose,
      Matrix.conjTranspose_single,star_one]
  · simp only [Pi.star_apply,E_there _ _ e,star_zero]

omit [Fintype I] in
theorem E_mul (i : I) (a b c d : Fin (m i)) :
    E i a b * E i c d = if b=c then E i a d else 0 := by
  funext j
  by_cases e : j=i
  · subst j
    by_cases h : b=c
    · subst c; simp only [Pi.mul_apply,E_here,if_true,Matrix.single_mul_single_same,mul_one]
    · simp only [h,if_false,Pi.mul_apply,E_here,Pi.zero_apply]
      exact Matrix.single_mul_single_of_ne _ _ _ _ h _
  · simp [Pi.mul_apply,E_there _ _ e,ite_apply]

omit [Fintype I] in
theorem E_cross {i j : I} (a b : Fin (m i)) (c d : Fin (m j)) (h : i≠j) :
    E i a b * E j c d = 0 := by
  funext l
  by_cases e : l=i
  · subst l; simp [E_there _ _ h]
  · simp [E_there _ _ e]

theorem block_sum (x : Blocks m) :
    ∑ i, ∑ a, ∑ b, x i a b • E i a b = x := by
  funext i
  simp only [Finset.sum_apply, Pi.smul_apply]
  rw [Finset.sum_eq_single i]
  · simp only [E_here,Matrix.smul_single,smul_eq_mul,mul_one]
    exact (Matrix.matrix_eq_sum_single _).symm
  · intro j _ h
    simp only [E_there _ _ h.symm,smul_zero,sum_const_zero]
  · simp

theorem E_total (m : I → ℕ) : ∑ i, ∑ a : Fin (m i), E i a a = (1:Blocks m) := by
  have h := block_sum (1:Blocks m)
  simpa only [Pi.one_apply, Matrix.one_apply,ite_smul,one_smul,zero_smul,
    Fintype.sum_ite_eq] using h

theorem E_times (x : Blocks m) (i : I) (a b : Fin (m i)) :
    x * E i a b = ∑ j, x i j a • E i j b := by
  calc
    x * E i a b = (∑ u, ∑ v, ∑ w, x u v w • E u v w) * E i a b := by rw [block_sum]
    _ = _ := by
      rw [sum_mul,sum_eq_single i]
      · simp only [sum_mul,smul_mul_assoc,E_mul,smul_ite,smul_zero,Fintype.sum_ite_eq']
      · intro j _ h
        simp only [sum_mul,smul_mul_assoc,E_cross _ _ _ _ h,smul_zero,sum_const_zero]
      · simp

theorem times_E (x : Blocks m) (i : I) (a b : Fin (m i)) :
    E i a b * x = ∑ j, x i b j • E i a j := by
  calc
    E i a b * x = E i a b * (∑ u, ∑ v, ∑ w, x u v w • E u v w) := by rw [block_sum]
    _ = _ := by
      rw [mul_sum,sum_eq_single i]
      · simp only [mul_sum,mul_smul_comm,E_mul,smul_ite,smul_zero]
        rw [sum_comm]
        simp only [Fintype.sum_ite_eq]
      · intro j _ h
        simp only [mul_sum,mul_smul_comm,E_cross _ _ _ _ h.symm,smul_zero,sum_const_zero]
      · simp

#print axioms E_here
#print axioms E_there
#print axioms E_star
#print axioms E_mul
#print axioms E_cross
#print axioms block_sum
#print axioms E_total
#print axioms E_times
#print axioms times_E

end FWFace
