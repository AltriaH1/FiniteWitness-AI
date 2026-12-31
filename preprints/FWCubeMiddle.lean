import Mathlib.Combinatorics.SetFamily.LYM
import Mathlib.Data.Finset.Interval
import Mathlib.Data.Nat.Choose.Central
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The middle layer of a large even cube has small relative size.
All estimates here are over the natural numbers. -/
noncomputable section
namespace CubeSlices
open Finset
open scoped Classical
set_option maxHeartbeats 1600000

theorem middle_sq (n : ℕ) :
    (n + 1) * (Nat.centralBinom n)^2 ≤ 16^n := by
  induction n with
  | zero => simp [Nat.centralBinom]
  | succ n ih =>
    have h : (n+2) * (2*(2*n+1))^2 ≤ 16*(n+1)^3 := by
      nlinarith [Nat.zero_le n]
    apply Nat.le_of_mul_le_mul_left _ (show 0 < (n+1)^2 by positivity)
    calc
      _ = (n+2) * ((n+1)*Nat.centralBinom (n+1))^2 := by ring
      _ = (n+2) * (2*(2*n+1))^2 * (Nat.centralBinom n)^2 := by
        rw [Nat.succ_mul_centralBinom_succ]
        ring
      _ ≤ 16*(n+1)^3 * (Nat.centralBinom n)^2 := Nat.mul_le_mul_right _ h
      _ = (n+1)^2 * (16 * ((n+1) * (Nat.centralBinom n)^2)) := by ring
      _ ≤ (n+1)^2 * (16 * 16^n) := by gcongr
      _ = _ := by ring

theorem choose_small (A : ℕ) :
    let n := (2*A)^2
    A * (2 * (2*n).choose n) < 2^(2*n) := by
  intro n
  have hp := Nat.centralBinom_pos n
  by_contra! h
  have e := Nat.pow_le_pow_left h 2
  have hP : 0 < (Nat.centralBinom n)^2 := by positivity
  have h1 : (2^(2*n) : ℕ)^2 = 16^n := by
    rw [pow_mul, ← pow_mul, mul_comm n 2, pow_mul]
    norm_num
  rw [h1] at e
  have h2 : (A * (2 * (2*n).choose n))^2 = n * (Nat.centralBinom n)^2 := by
    change (A * (2 * (Nat.centralBinom n))) ^ 2 = (2*A)^2 * (Nat.centralBinom n)^2
    ring
  rw [h2] at e
  nlinarith [middle_sq n]

#print axioms middle_sq
#print axioms choose_small

end CubeSlices
