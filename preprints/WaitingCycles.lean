import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! Deterministic parts of a comparison between gated photocounts
and independent gaps. Analytic and probability steps are external. -/
noncomputable section
namespace Cycles
set_option maxHeartbeats 900000

/-- One interior deletion replaces two positive gaps by their sum. -/
def atMost (x t : ℝ) : ℝ := if x ≤ t then 1 else 0

theorem merge {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (t : ℝ) :
    0 ≤ atMost x t + atMost y t - atMost (x+y) t ∧
      atMost x t + atMost y t - atMost (x+y) t ≤ 2 := by
  unfold atMost
  split_ifs <;> constructor <;> linarith

theorem endpoint (x t : ℝ) : 0 ≤ atMost x t ∧ atMost x t ≤ 2 := by
  unfold atMost
  split <;> constructor <;> norm_num

theorem deletion {n N j F G p : ℝ}
    (hn : n=N+j) (hj : 0 ≤ j) (h0 : 0 ≤ p) (h1 : p ≤ 1)
    (a : 0 ≤ F-G) (b : F-G ≤ 2*j) :
    |F-n*p| ≤ |G-N*p|+2*j := by
  rw [abs_le]
  have g := le_abs_self (G-N*p)
  have h := neg_le_abs (G-N*p)
  rw [hn]
  constructor <;> nlinarith

theorem transfer {n N d j e : ℝ}
    (hn : n=N+j) (hN : 0 ≤ N) (hj : 0 ≤ j) (hd : 0 ≤ d)
    (h : n*d ≤ N*e+2*j) :
    2*n*d^2 ≤ 2*N*e^2+8*d*j := by
  rw [hn] at h ⊢
  have h1 := mul_nonneg hN (sq_nonneg (e-d))
  have h2 := mul_nonneg hj (sq_nonneg d)
  have h3 := mul_le_mul_of_nonneg_right h hd
  linarith only [h1,h2,h3]

/-- Each composition weight is a product of successive cycle weights.
After normalization each row of the renewal recurrence has mass ≤ 1. -/
theorem renewal (C w : ℕ → ℝ) {z : ℝ}
    (hz : 0 ≤ z) (h0 : C 0 ≤ 1) (hw : ∀ i, 0 ≤ w i)
    (hs : ∀ n, ∑ i ∈ Finset.range (n+1), w i*z^(i+1) ≤ 1)
    (hc : ∀ n, C (n+1) ≤ ∑ i ∈ Finset.range (n+1), w i*C (n-i)) :
    ∀ n, C n*z^n ≤ 1 := by
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    cases n with
    | zero => simpa using h0
    | succ n =>
      apply le_trans (mul_le_mul_of_nonneg_right (hc n) (pow_nonneg hz (n+1)))
      rw [Finset.sum_mul]
      apply le_trans _ (hs n)
      apply Finset.sum_le_sum
      intro i hi
      have hi' : i ≤ n := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
      have a := ih (n-i) (Nat.lt_succ_of_le (Nat.sub_le n i))
      have b := mul_le_mul_of_nonneg_left a (mul_nonneg (hw i) (pow_nonneg hz (i+1)))
      have u : n+1 = n-i+(i+1) := by rw [← Nat.add_assoc,Nat.sub_add_cancel hi']
      calc
        w i*C (n-i)*z^(n+1) = w i*z^(i+1)*(C (n-i)*z^(n-i)) := by
          rw [u,pow_add]; ring
        _ ≤ w i*z^(i+1) := by simpa using b

/-- The projected area constraint, away from the failure event. -/
theorem inferArea {T A b d r : ℝ} (hb : 0 < b) (hr : 0 < r)
    (certificate : A+1/b ≤ T → 2*d ≤ A*b*r) :
    min (T-1/b) (2*d/(b*r)) ≤ A := by
  rcases le_total (T-1/b) A with h|h
  · exact le_trans (min_le_left _ _) h
  · apply le_trans (min_le_right _ _)
    rw [div_le_iff₀ (mul_pos hb hr)]
    linarith only [certificate (by linarith only [h])]

#print axioms merge
#print axioms endpoint
#print axioms deletion
#print axioms transfer
#print axioms renewal
#print axioms inferArea
end Cycles
