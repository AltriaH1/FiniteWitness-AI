import DepthEnd
import DepthPower

/-!
The ordinary Hilbert series reduced to coefficient sequences, indexed
from zero. We include the leading X^r of the disjoint-prime product.
For the quotient, the result tests all degrees, without a parity,
finite range or positivity condition hidden in the final statement.
-/
noncomputable section
namespace Depth
open Finset
set_option maxHeartbeats 2600000

def quot (n b j : ℕ) : ℝ :=
  jet b j + if n-1 ≤ j then
    jet ((b:ℝ)-n) (j-(n-1)) - jet b (j-(n-1)) else 0

theorem quot_at {n : ℕ} (b k : ℕ) :
    quot n b (n-1+k) = jet b (n-1+k) + jet ((b:ℝ)-n) k - jet b k := by
  unfold quot
  rw [if_pos (by omega), Nat.add_sub_cancel_left]
  ring

theorem odd_sign {k : ℕ} (h : k%2 = 1) : (-1:ℝ)^k = -1 := by
  rw [show k=2*(k/2)+1 by omega, pow_succ, pow_mul]
  norm_num

theorem quotient_test {n : ℕ} (hn : 2 ≤ n) (b : ℕ) :
    (∀ j, 0 ≤ quot n b j) ↔ Pass n b := by
  have eq : ∀ k : ℕ, 0 < b →
      quot n b (n-1+k) = large n b k + jet ((b:ℝ)-n) k - small b k := by
    intro k hb
    rw [quot_at, jet_positive hb, jet_positive hb]
    unfold small large
    rw [show b+(n-1+k)-1 = n+b+k-2 by omega]
  have sign : ∀ k : ℕ, b ≤ n →
      jet ((b:ℝ)-n) k = (-1:ℝ)^k * term n b k := by
    intro k h
    rw [show (b:ℝ)-n = -((n-b:ℕ):ℝ) by rw [Nat.cast_sub h]; ring, jet_negative]
    rfl
  constructor
  · intro ha
    have hb : 0 < b := by
      by_contra! h
      have had := ha (n-1+1)
      rw [show b=0 by omega, quot_at, Nat.cast_zero, jet_identity, jet_identity,
        zero_sub, jet_negative] at had
      have hp : 0 < (n:ℝ) := by exact_mod_cast (by omega : 0<n)
      simp at had
      linarith
    refine ⟨hb, ?_⟩
    intro k hk ho
    have hbn : b ≤ n := by omega
    have h := ha (n-1+k)
    rw [eq k hb, sign k hbn, odd_sign ho] at h
    have he : (small b k:ℝ) + term n b k ≤ large n b k := by linarith
    exact_mod_cast he
  · rintro ⟨hb,h⟩ j
    by_cases hj : n-1 ≤ j
    · obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hj
      rw [eq k hb]
      have he : (small b k:ℝ) ≤ large n b k :=
        by exact_mod_cast Nat.choose_le_choose (b-1) (by omega : b+k-1 ≤ n+b+k-2)
      by_cases hbn : b ≤ n
      · rw [sign k hbn]
        by_cases ho : k%2 = 1
        · rw [odd_sign ho]
          by_cases hk : k ≤ n-b
          · have hu : (small b k:ℝ) + term n b k ≤ large n b k := by exact_mod_cast h k hk ho
            linarith
          · rw [term, Nat.choose_eq_zero_of_lt (by omega), Nat.cast_zero]
            linarith
        · have ht : (-1:ℝ)^k = 1 := by
            rw [show k=2*(k/2) by omega, pow_mul]
            norm_num
          rw [ht]
          linarith [Nat.cast_nonneg (α := ℝ) (term n b k)]
      · have hx : 0 ≤ (b:ℝ)-n := sub_nonneg.mpr (by exact_mod_cast (by omega : n ≤ b))
        linarith [jet_nonneg hx k]
    · unfold quot
      rw [if_neg hj, add_zero]
      exact jet_nonneg (by positivity) _

theorem series_diagonal :
    ∃ α : ℝ, 1817/1000 < α ∧ α < 1818/1000 ∧
    ∀ n : ℕ, 2 ≤ n → ∃ d : ℕ,
      IsGreatest {a : ℕ | a ≤ 2*n-1 ∧ ∀ j, 0 ≤ quot n (2*n-1-a) j} d ∧
      (d+1 = ⌊α*n⌋₊ ∨ d+2 = ⌊α*n⌋₊) := by
  obtain ⟨α,h1,h2,h⟩ := conjecture34_quotient
  refine ⟨α,h1,h2,?_⟩
  intro n hn
  have e : {a : ℕ | a ≤ 2*n-1 ∧ ∀ j, 0 ≤ quot n (2*n-1-a) j} = available n := by
    ext a
    change (a ≤ 2*n-1 ∧ ∀ j, 0 ≤ quot n (2*n-1-a) j) ↔
      ∃ b, a+b = 2*n-1 ∧ Pass n b
    rw [quotient_test hn]
    constructor
    · rintro ⟨hl,hp⟩
      exact ⟨2*n-1-a, by omega, hp⟩
    · rintro ⟨b,he,hp⟩
      exact ⟨by omega, by rwa [show 2*n-1-a=b by omega]⟩
  rw [e]
  exact h n hn

variable {I : Type*} [Fintype I] [DecidableEq I]

def ideal (n : I → ℕ) (d j : ℕ) : ℝ :=
  if Fintype.card I ≤ j then
    ∑ u : Digits n, jet (((∑ i, n i : ℕ):ℝ)-d-weight n u) (j-Fintype.card I)
  else 0

theorem ideal_at (n : I → ℕ) (d k : ℕ) :
    ideal n d (Fintype.card I + k) = digitTest n d k / (k.factorial:ℝ) := by
  unfold ideal digitTest transform jet
  rw [if_pos (by omega), Nat.add_sub_cancel_left]
  simp only [one_mul, div_eq_mul_inv, Finset.sum_mul]

theorem series_ideal (n : I → ℕ) (hn : ∀ i, 0 < n i) (d : ℕ) :
    (∀ j, 0 ≤ ideal n d j) ↔ d ≤ ((∑ i, n i) + Fintype.card I)/2 := by
  rw [← disjoint_ideal n hn]
  constructor
  · intro h k
    have he := h (Fintype.card I+k)
    rw [ideal_at] at he
    have hp : 0 < (k.factorial:ℝ) := by exact_mod_cast Nat.factorial_pos k
    rw [le_div_iff₀ hp, zero_mul] at he
    exact he
  · intro h j
    by_cases hj : Fintype.card I ≤ j
    · obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hj
      rw [ideal_at]
      exact div_nonneg (h k) (by positivity)
    · simp [ideal,hj]

#print axioms quot_at
#print axioms odd_sign
#print axioms quotient_test
#print axioms series_diagonal
#print axioms ideal_at
#print axioms series_ideal
end Depth
