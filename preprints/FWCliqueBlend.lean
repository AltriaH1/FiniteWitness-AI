import FWCliqueFlip
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! The geometric weights can be treated exactly with integers.
At the last scale all remaining weight goes to that scale. -/
namespace CliqueRange
open Finset
set_option maxHeartbeats 2000000

def blend : ℕ → (ℕ → ℕ) → ℕ
  | 0, f => f 0
  | n+1, f => 2^n*f 0 + blend n (fun i => f (i+1))

theorem blend_scale (n c : ℕ) (f : ℕ → ℕ) :
    blend n (fun x => c*f x) = c*blend n f := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    rw [blend,blend,ih (fun i => f (i+1))]
    ring

theorem blend_sum {α : Type} (S : Finset α) (F : α → ℕ → ℕ) (n : ℕ) :
    blend n (fun i => ∑ x ∈ S, F x i) = ∑ x ∈ S, blend n (F x) := by
  induction n generalizing F with
  | zero => rfl
  | succ n ih =>
    rw [blend,ih (fun x i => F x (i+1)),Finset.mul_sum,← Finset.sum_add_distrib]
    exact sum_congr rfl (fun _ _ => rfl)

theorem blend_strict {n : ℕ} {f g : ℕ → ℕ} (h : ∀ i ≤ n, f i < g i) :
    blend n f < blend n g := by
  induction n generalizing f g with
  | zero => exact h 0 (le_refl _)
  | succ n ih =>
    rw [blend,blend]
    exact Nat.add_lt_add_of_le_of_lt (Nat.mul_le_mul_left _ (h 0 (by omega)).le)
      (ih (fun i hi => h (i+1) (by omega)))

theorem blend_width (n B : ℕ) :
    blend n (fun i => B+2*i) ≤ 2^n*(B+2) := by
  induction n generalizing B with
  | zero => simp [blend]
  | succ n ih =>
    rw [blend,pow_succ]
    have eq : (fun i : ℕ => B+2*(i+1)) = (fun i => (B+2)+2*i) := by
      funext i
      omega
    rw [eq]
    have := ih (B+2)
    nlinarith

theorem blend_const (n : ℕ) : blend n (fun _ => 1) = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [blend,ih,pow_succ]; omega

theorem blend_level {a n : ℕ} (h : a ≤ n) :
    blend n (fun i => if a ≤ i then 1 else 0) = 2^(n-a) := by
  induction n generalizing a with
  | zero =>
    have : a = 0 := by omega
    simp [this,blend]
  | succ n ih =>
    cases a with
    | zero => simp [blend_const]
    | succ a =>
      have q := ih (a := a) (by omega)
      have t : (fun i : ℕ => if a.succ ≤ i+1 then (1:ℕ) else 0) =
          (fun i => if a ≤ i then 1 else 0) := by funext x; simp
      rw [blend,if_neg (Nat.not_succ_le_zero _),Nat.mul_zero,Nat.zero_add,t,q,
          Nat.succ_sub_succ_eq_sub]

#print axioms blend_scale
#print axioms blend_sum
#print axioms blend_strict
#print axioms blend_width
#print axioms blend_const
#print axioms blend_level

end CliqueRange
