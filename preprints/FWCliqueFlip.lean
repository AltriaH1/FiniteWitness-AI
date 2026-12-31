import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Adding a higher multiple is harmless. We need one controllable
bit at a time, even when all previous choices influence that bit. -/
namespace CliqueRange
open Finset
set_option maxHeartbeats 1600000

theorem split_digit (a b : ℕ) :
    a % (b * 2) = a % b ∨ a % (b * 2) = a % b + b := by
  have h := Nat.mod_add_div (a % (b*2)) b
  rw [Nat.mod_mul_right_mod, Nat.mod_mul_right_div_self] at h
  rcases Nat.mod_two_eq_zero_or_one (a / b) with q|q
  · left
    simpa [q] using h.symm
  · right
    simpa [q] using h.symm

theorem lift_digit {x y b : ℕ} (h : x ≡ y [MOD b]) :
    x ≡ y [MOD b*2] ∨ x+b ≡ y [MOD b*2] := by
  change x % b = y % b at h
  have inc : (x+b) % (b*2) = (x%(b*2)+b)%(b*2) := by
    rw [Nat.add_mod (x%(b*2)) b, Nat.mod_mod, ← Nat.add_mod]
  have twice : y % b + b + b = y % b + b * 2 := by omega
  change x % (b*2) = y % (b*2) ∨ (x+b) % (b*2) = y % (b*2)
  rcases split_digit x b with hx|hx <;> rcases split_digit y b with hy|hy
  · left; rw [hx, hy, h]
  · right; rw [inc, hx, h, ← hy, Nat.mod_mod]
  · right; rw [inc, hx, h, twice, Nat.add_mod_right, ← hy, Nat.mod_mod]
  · left; rw [hx, hy, h]

def Switches (F : Finset ℕ → ℕ) (a n : ℕ) : Prop :=
  ∀ i < n, ∀ S ⊆ range i, F (insert i S) ≡ F S + 2^(a+i) [MOD 2^(a+i+1)]

theorem lift_residue {F : Finset ℕ → ℕ} {a n y : ℕ} (sw : Switches F a n)
    (start : F ∅ ≡ y [MOD 2^a]) :
    ∃ S ⊆ range n, F S ≡ y [MOD 2^(a+n)] := by
  induction n with
  | zero => exact ⟨∅,empty_subset _,start⟩
  | succ i ih =>
    obtain ⟨S,hs,h⟩ := ih (fun j hj => sw j (by omega))
    rw [← Nat.add_assoc, pow_succ]
    rcases lift_digit h with h'|h'
    · exact ⟨S,Subset.trans hs (range_mono (Nat.le_succ _)),h'⟩
    · have u := sw i (by omega) S hs
      rw [pow_succ _ (a+i)] at u
      refine ⟨insert i S, ?_, u.trans h'⟩
      intro x hx
      rcases mem_insert.mp hx with rfl|hx
      · exact mem_range.mpr (Nat.lt_succ_self _)
      · exact range_mono (Nat.le_succ _) (hs hx)

theorem unique_residue {F : Finset ℕ → ℕ} {n : ℕ} (sw : Switches F 0 n) :
    Set.InjOn (fun S => F S % 2^n) (range n).powerset.toSet := by
  apply injOn_of_surjOn_of_card_le (t := range (2^n))
  · intro S _
    exact mem_range.mpr (Nat.mod_lt _ (Nat.pow_pos (by decide)))
  · intro y hy
    have h : F ∅ ≡ y [MOD 2^0] := by simp [Nat.ModEq, Nat.mod_one]
    obtain ⟨S,hs,h'⟩ := lift_residue sw h
    rw [Nat.zero_add] at h'
    exact ⟨S,mem_powerset.mpr hs,Eq.trans h' (Nat.mod_eq_of_lt (mem_range.mp hy))⟩
  · simp [card_powerset]

#print axioms split_digit
#print axioms lift_digit
#print axioms lift_residue
#print axioms unique_residue

end CliqueRange
