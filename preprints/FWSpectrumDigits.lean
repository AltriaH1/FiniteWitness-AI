import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A finite binary table is separated at one positive integer argument.
The modulus 2x+1 separates the rows. Inside each row the powers of
1+x represent successive halvings modulo that modulus. -/
noncomputable section
namespace Spectrum
open Finset
open scoped Classical
set_option maxHeartbeats 1600000
set_option maxRecDepth 3000

def bit (b : Bool) : ℕ := if b then 1 else 0

def binary (r : ℕ → Bool) : ℕ → ℕ
  | 0 => 0
  | n+1 => 2 * binary r n + bit (r n)

def line (x t : ℕ) (r : ℕ → Bool) : ℕ :=
  ∑ j ∈ range t, bit (r j) * (1+x)^j

def table (x k t : ℕ) (b : ℕ → ℕ → Bool) : ℕ :=
  ∑ i ∈ range k, (1+2*x)^i * line x t (b i)

theorem binary_lt (r : ℕ → Bool) (t : ℕ) : binary r t < 2^t := by
  induction t with
  | zero => simp [binary]
  | succ t ih =>
    rw [binary,pow_succ]
    have h : bit (r t) ≤ 1 := by unfold bit; split <;> omega
    omega

theorem binary_items {r s : ℕ → Bool} {t : ℕ}
    (h : binary r t = binary s t) : ∀ j < t, r j = s j := by
  induction t with
  | zero => intro j hj; omega
  | succ t ih =>
    simp only [binary] at h
    have hbit : r t = s t ∧ binary r t = binary s t := by
      cases a : r t <;> cases b : s t <;> simp [a,b,bit] at h ⊢ <;> omega
    intro j hj
    by_cases w : j=t
    · exact w.symm ▸ hbit.1
    · exact ih hbit.2 j (by omega)

theorem twice_base (x : ℕ) : 2*(1+x) ≡ 1 [MOD 1+2*x] := by
  have h : 1+2*x ≡ 0 [MOD 1+2*x] := Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)
  simpa only [show 1+(1+2*x) = 2*(1+x) by ring,Nat.add_zero] using h.add_left 1

theorem line_mod (x t : ℕ) (r : ℕ → Bool) :
    2^t * line x t r ≡ 2 * binary r t [MOD 1+2*x] := by
  induction t with
  | zero => simp [line,binary,Nat.ModEq]
  | succ t ih =>
    have hh : 2^t * (1+x)^t ≡ 1 [MOD 1+2*x] := by
      simpa only [mul_pow,one_pow] using (twice_base x).pow t
    have w := (ih.mul_left 2).add (hh.mul_left (2*bit (r t)))
    rw [show line x (t+1) r = line x t r + bit (r t)*(1+x)^t by
      simp only [line,sum_range_succ],binary,pow_succ]
    convert w using 1 <;> ring

theorem line_unique {x t : ℕ} (hx : 2^t ≤ x) {r s : ℕ → Bool}
    (h : line x t r ≡ line x t s [MOD 1+2*x]) :
    ∀ j < t, r j = s j := by
  have he := (line_mod x t r).symm.trans ((h.mul_left (2^t)).trans (line_mod x t s))
  have hr := binary_lt r t
  have hs := binary_lt s t
  have hh := he.eq_of_lt_of_lt (by omega) (by omega)
  exact binary_items (Nat.mul_left_cancel (by decide : 0<2) hh)

theorem table_head (x k t : ℕ) (b : ℕ → ℕ → Bool) :
    table x (k+1) t b =
    (1+2*x) * table x k t (fun i => b (i+1)) + line x t (b 0) := by
  rw [table,sum_range_succ',table,mul_sum]
  simp only [pow_zero,one_mul]
  congr 1
  apply sum_congr rfl
  intro i _
  rw [pow_succ]
  ring

theorem table_unique {x k t : ℕ} (hx : 2^t ≤ x) {a b : ℕ → ℕ → Bool}
    (he : table x k t a = table x k t b) :
    ∀ i < k, ∀ j < t, a i j = b i j := by
  induction k generalizing a b with
  | zero => intro i hi; omega
  | succ k ih =>
    rw [table_head,table_head] at he
    have m : line x t (a 0) ≡ line x t (b 0) [MOD 1+2*x] := by
      unfold Nat.ModEq
      have hm := congrArg (fun y => y % (1+2*x)) he
      simpa [Nat.add_mod,Nat.mul_mod] using hm
    have ht := line_unique hx m
    have l : line x t (a 0) = line x t (b 0) := by
      apply sum_congr rfl
      intro j hj
      rw [ht j (mem_range.mp hj)]
    rw [l] at he
    have hs := Nat.mul_left_cancel (by omega : 0<1+2*x) (Nat.add_right_cancel he)
    rintro (_|i) hi
    · exact ht
    · exact ih hs i (by omega)

#print axioms binary_lt
#print axioms binary_items
#print axioms twice_base
#print axioms line_mod
#print axioms line_unique
#print axioms table_head
#print axioms table_unique

end Spectrum
