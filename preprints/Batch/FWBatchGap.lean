import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Ring.Finset

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 1200000


/-- A single exact configuration, tested against another one with no large block.
A is the common divisor left after the gap. -/
theorem separated {A s d a : ℕ} (cop : Nat.Coprime A s)
    (empty : A ∣ d) (filled : A ∣ d-a*s)
    (present : 0 < a) (room : a*s ≤ d) :
    A*s ≤ d := by
  have e : d-(d-a*s) = a*s := by omega
  have h : A ∣ a*s := e ▸ (Nat.dvd_sub empty filled)
  exact le_trans (Nat.mul_le_mul_right s
    (Nat.le_of_dvd present (cop.dvd_of_dvd_mul_right h))) room

/-- Each index names a packing. Its nonnegative integer b counts all forbidden
blocks together with the absolute integer error of that configuration.
Only the consequences of that interpretation are needed. -/
theorem gap_from_means {ι : Type*} (S : Finset ι) (w : ι → ℝ)
    (a b : ι → ℕ) {A s d : ℕ} (cop : Nat.Coprime A s)
    (hw : ∀ i ∈ S, 0 ≤ w i) (hm : ∑ i ∈ S, w i = 1)
    (capacity : ∀ i ∈ S, a i*s ≤ d+b i)
    (divisor : ∀ i ∈ S, b i = 0 → A ∣ d-a i*s)
    (rare : ∑ i ∈ S, w i * (↑(a i)+↑(b i)) < 1)
    (separate : (d+1 : ℝ) * (∑ i ∈ S, w i * ↑(b i)) <
      (s : ℝ) * (∑ i ∈ S, w i * ↑(a i))) :
    A*s ≤ d := by
  have e : ∃ i ∈ S, a i + b i = 0 := by
    by_contra! h
    apply rare.not_ge
    conv_lhs => rw [← hm]
    apply sum_le_sum
    intro i hi
    have z : 1 ≤ a i+b i := Nat.one_le_iff_ne_zero.mpr (h i hi)
    apply le_mul_of_one_le_right (hw i hi)
    exact_mod_cast z
  obtain ⟨i, hi, h⟩ := e
  have h0 := divisor i hi (by omega)
  simp only [show a i = 0 by omega, zero_mul, Nat.sub_zero] at h0
  have f : ∃ j ∈ S, (d+1)*b j < a j*s := by
    by_contra! h
    apply separate.not_ge
    rw [mul_sum, mul_sum]
    apply sum_le_sum
    intro j hj
    rw [mul_left_comm, mul_left_comm (d+1:ℝ) (w j), mul_comm (s:ℝ)]
    apply mul_le_mul_of_nonneg_left _ (hw j hj)
    exact_mod_cast h j hj
  obtain ⟨j, hj, h⟩ := f
  have z := capacity j hj
  have hb : b j = 0 := by
    by_contra u
    have ub := Nat.le_mul_of_pos_right d (Nat.pos_of_ne_zero u)
    rw [add_mul, one_mul] at h
    omega
  apply separated cop h0 (divisor _ hj hb)
  · by_contra! u
    simp [Nat.eq_zero_of_le_zero u] at h
  · simpa [hb] using z

theorem powers_coprime (K n : ℕ) : Nat.Coprime (2^K) (3^n) := by
  exact ((show Nat.Coprime 2 3 by decide).pow_left K).pow_right n

/-- If neither the skipped levels nor any integer errors have total expected
count as large as the top probability, a whole factor survives.
The two upper bounds below leave room for perturbations. -/
theorem binary_gap {ι : Type*} (S : Finset ι) (w : ι → ℝ)
    (a b : ι → ℕ) {K n d : ℕ}
    (hw : ∀ i ∈ S, 0 ≤ w i) (hm : ∑ i ∈ S, w i = 1)
    (capacity : ∀ i ∈ S, a i*3^n ≤ d+b i)
    (divisor : ∀ i ∈ S, b i = 0 → 2^K ∣ d-a i*3^n)
    (ha : ∑ i ∈ S, w i * ↑(a i) ≤ 1/2)
    (hb : ∑ i ∈ S, w i * ↑(b i) < 1/2)
    (ht : (d+1 : ℝ) * (∑ i ∈ S, w i * ↑(b i)) <
      (3 : ℝ)^n * (∑ i ∈ S, w i * ↑(a i))) :
    2^K*3^n ≤ d := by
  apply gap_from_means S w a b (powers_coprime K n) hw hm capacity divisor
  · simp only [mul_add,sum_add_distrib]
    linarith
  · exact_mod_cast ht

#print axioms separated
#print axioms gap_from_means
#print axioms powers_coprime
#print axioms binary_gap

end FWBatch
