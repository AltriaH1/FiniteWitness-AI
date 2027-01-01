import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Complex.BigOperators
import Mathlib.Data.Complex.Norm
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A Schmidt expansion is supplied as input. The inequalities apply even
without orthogonality of the vectors in its two families. -/

open scoped BigOperators ComplexConjugate

namespace FWF

variable {I K H : Type*} [Fintype I] [Fintype K] [Fintype H]

structure Source (I K : Type*) [Fintype I] [Fintype K] where
  x : K → I → ℂ
  y : K → I → ℂ
  s : K → ℝ
  xn : ∀ r, ∑ i, ‖x r i‖^2 = 1
  yn : ∀ r, ∑ i, ‖y r i‖^2 = 1
  sn : ∑ r, (s r)^2 = 1
  pos : ∀ r, 0 ≤ s r

def amp (a : Source I K) (i : I) : ℂ :=
  ∑ r, (a.s r : ℂ) * (a.x r i * a.y r i)

theorem square_sum (q : I → ℝ) :
    (∑ i, q i)^2 ≤ (Fintype.card I : ℝ) * ∑ i, (q i)^2 := by
  have h : (0 : ℝ) ≤ ∑ i, ∑ j, (q i - q j)^2 :=
    Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _
  simp_rw [sub_sq, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, ← Finset.sum_mul, Finset.sum_const,
    Finset.card_univ, nsmul_eq_mul] at h
  simp_rw [← Finset.mul_sum] at h
  linarith

theorem one_pair (a : Source I K) (r : K) : ∑ i, ‖a.x r i * a.y r i‖ ≤ 1 := by
  have h : ∑ i, ‖a.x r i * a.y r i‖ ≤
      ∑ i, ((‖a.x r i‖^2 + ‖a.y r i‖^2) / 2) := by
    apply Finset.sum_le_sum
    intro i _
    rw [Complex.norm_mul]
    linarith [sq_nonneg (‖a.x r i‖-‖a.y r i‖)]
  simp_rw [div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib, a.xn, a.yn] at h
  linarith

theorem diagonal (a : Source I K) : (∑ i, ‖amp a i‖)^2 ≤ (Fintype.card K : ℝ) := by
  have h : ∑ i, ‖amp a i‖ ≤ ∑ r, a.s r := by
    calc
      _ ≤ ∑ i, ∑ r, ‖(a.s r : ℂ) * (a.x r i * a.y r i)‖ :=
        Finset.sum_le_sum fun _ _ => norm_sum_le _ _
      _ ≤ _ := by
        rw [Finset.sum_comm]
        apply Finset.sum_le_sum
        intro r _
        simp_rw [Complex.norm_mul (a.s r : ℂ), Complex.norm_real, Real.norm_eq_abs,
          abs_of_nonneg (a.pos r), ← Finset.mul_sum]
        simpa using mul_le_mul_of_nonneg_left (one_pair a r) (a.pos r)
  have b := square_sum a.s
  rw [a.sn, mul_one] at b
  exact le_trans (pow_le_pow_left₀ (by positivity) h 2) b

theorem tri_arithmetic (x y z : ℝ) (h : (x+y+z)^2 ≤ 2) :
    2*(x*y+y*z+x*z) ≤ 4/3 := by
  linarith [sq_nonneg (x-y), sq_nonneg (y-z), sq_nonneg (z-x)]

theorem three_arcs (a : Source (Fin 3) (Fin 2)) :
    2*(‖amp a 0‖*‖amp a 1‖ + ‖amp a 1‖*‖amp a 2‖ + ‖amp a 0‖*‖amp a 2‖) ≤ 4/3 := by
  apply tri_arithmetic
  simpa [Fin.sum_univ_succ, add_assoc] using diagonal a

theorem from_pair (v : ℂ) (x y : ℂ) (hv : ‖v‖ ≤ 1) :
    ‖v * x * conj y‖ ≤ ‖x‖ * ‖y‖ := by
  rw [Complex.norm_mul,Complex.norm_mul, Complex.norm_conj]
  simpa using mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right hv (norm_nonneg x)) (norm_nonneg y)

#print axioms square_sum
#print axioms one_pair
#print axioms diagonal
#print axioms tri_arithmetic
#print axioms three_arcs
#print axioms from_pair

end FWF
