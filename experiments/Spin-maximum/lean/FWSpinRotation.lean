import FWSpinMeasurement
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Data.Complex.BigOperators

noncomputable section
namespace FWSpin

open Finset
open scoped ComplexConjugate

def stepAngle (s : ℕ) : ℂ := 2*Real.pi*Complex.I / (K s : ℂ)
def root (s : ℕ) : ℂ := Complex.exp (stepAngle s)
def ratio (s i j : ℕ) : ℂ := conj (root s ^ i) * root s ^ j
def rotate (s k : ℕ) (x : ℕ → ℂ) (i : ℕ) : ℂ := (root s ^ i)^k * x i

theorem K_complex (s : ℕ) : (K s : ℂ) ≠ 0 := by exact_mod_cast (K_nat s).ne'

theorem step_ne (s : ℕ) : stepAngle s ≠ 0 :=
  div_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num)
    (Complex.ofReal_ne_zero.mpr Real.pi_ne_zero)) Complex.I_ne_zero) (K_complex s)

theorem one_turn (s : ℕ) : (K s : ℂ) * stepAngle s = 2*Real.pi*Complex.I :=
  mul_div_cancel₀ _ (K_complex s)

theorem root_turn (s : ℕ) : root s ^ K s = 1 := by
  rw [root, ← Complex.exp_nat_mul, one_turn, Complex.exp_two_pi_mul_I]

theorem root_conj (s : ℕ) : conj (root s) = (root s)⁻¹ := by
  rw [root, ← Complex.exp_conj, ← Complex.exp_neg, stepAngle]
  simp [show conj (2:ℂ) = 2 by rw [show (2:ℂ)=1+1 by norm_num, map_add, map_one], neg_div]

theorem ratio_one (s i j : ℕ) : ratio s i j = 1 ↔ i ≡ j [MOD K s] := by
  rw [ratio, map_pow, root_conj, inv_pow,
    inv_mul_eq_one₀ (pow_ne_zero i (show root s ≠ 0 from Complex.exp_ne_zero _)), root, ← Complex.exp_nat_mul,
    ← Complex.exp_nat_mul, Complex.exp_eq_exp_iff_exists_int, Nat.modEq_iff_dvd]
  constructor
  · rintro ⟨z,h⟩
    refine ⟨-z, ?_⟩
    apply (Int.cast_inj (α := ℂ)).mp
    push_cast
    apply mul_right_cancel₀ (step_ne s)
    rw [← one_turn s] at h
    rw [sub_mul, h]
    ring
  · rintro ⟨z,h⟩
    refine ⟨-z, ?_⟩
    have hh := congrArg (fun t : ℤ => (t:ℂ) * stepAngle s) h
    dsimp at hh
    push_cast at hh
    rw [← one_turn s, Int.cast_neg]
    apply sub_eq_zero.mp
    apply Eq.trans _ (sub_eq_zero.mpr hh.symm)
    ring

theorem ratio_turn (s i j : ℕ) : ratio s i j ^ K s = 1 := by
  rw [ratio, mul_pow, ← map_pow, ← pow_mul, ← pow_mul, mul_comm i (K s),
    mul_comm j (K s), pow_mul, pow_mul, root_turn, one_pow, one_pow, map_one, mul_one]

theorem angle_sum (s i j : ℕ) :
    ∑ k ∈ range (K s), ratio s i j ^ k =
    if i ≡ j [MOD K s] then (K s:ℂ) else 0 := by
  by_cases h : i ≡ j [MOD K s]
  · simp [(ratio_one s i j).mpr h,h]
  · rw [if_neg h]
    apply mul_right_cancel₀ (sub_ne_zero.mpr (mt (ratio_one s i j).mp h))
    rw [geom_sum_mul, ratio_turn, sub_self, zero_mul]

#print axioms K_complex
#print axioms step_ne
#print axioms one_turn
#print axioms root_turn
#print axioms root_conj
#print axioms ratio_one
#print axioms ratio_turn
#print axioms angle_sum

end FWSpin
