import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fin.Rev
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-!
 j! times the coefficient of X^j in (1-X)^(-s) is rising s j.
 We prove the complete coefficient test, including its converse,
 for any finite nonnegative symmetric distribution of exponents.
-/
noncomputable section
namespace Depth
open Finset
open scoped Classical
set_option maxHeartbeats 650000

def rising (s : ℝ) : ℕ → ℝ
  | 0 => 1
  | j+1 => (s + j) * rising s j

theorem rising_dominate {s t : ℝ} (h : |t| ≤ s) (j : ℕ) :
    |rising t j| ≤ rising s j := by
  induction j with
  | zero => simp [rising]
  | succ j ih =>
    have hh := abs_le.mp h
    have ht : |t + j| ≤ s + j := by
      have hj : 0 ≤ (j : ℝ) := by positivity
      apply abs_le.mpr
      constructor <;> linarith
    rw [rising, rising, abs_mul]
    exact mul_le_mul ht ih (abs_nonneg _) ((abs_nonneg _).trans ht)

theorem reflected_pair {s t : ℝ} (h : 0 ≤ s + t) (j : ℕ) :
    0 ≤ rising s j + rising t j := by
  rcases le_total t s with he | he
  · have q := abs_le.mp (rising_dominate (s := s) (t := t)
      (abs_le.mpr ⟨by linarith, he⟩) j)
    linarith
  · have q := abs_le.mp (rising_dominate (s := t) (t := s)
      (abs_le.mpr ⟨by linarith, he⟩) j)
    linarith

variable {ι : Type*} [Fintype ι]

def transform (w a : ι → ℝ) (b : ℝ) (j : ℕ) : ℝ :=
  ∑ i, w i * rising (b - a i) j

theorem paired_sum (w a : ι → ℝ) (b : ℝ) (j : ℕ)
    (e : Equiv.Perm ι) (hw : ∀ i, w (e i) = w i) :
    2 * transform w a b j =
      ∑ i, w i * (rising (b - a i) j + rising (b - a (e i)) j) := by
  have eq := Equiv.sum_comp e (fun i => w i * rising (b - a i) j)
  simp only [hw] at eq
  simp only [transform, mul_add, sum_add_distrib, eq, two_mul]

theorem first_test (w a : ι → ℝ) (b M : ℝ)
    (e : Equiv.Perm ι) (hw : ∀ i, w (e i) = w i)
    (ha : ∀ i, a i + a (e i) = M) :
    2 * transform w a b 1 = (∑ i, w i) * (2*b-M) := by
  rw [paired_sum _ _ _ _ e hw, sum_mul]
  apply sum_congr rfl
  intro i _
  rw [← ha i]
  simp only [rising, Nat.cast_zero]
  ring

theorem reflection_criterion (w a : ι → ℝ) (b M : ℝ)
    (e : Equiv.Perm ι) (hw : ∀ i, w (e i) = w i)
    (ha : ∀ i, a i + a (e i) = M) (hn : ∀ i, 0 ≤ w i)
    (hp : 0 < ∑ i, w i) :
    (∀ j, 0 ≤ transform w a b j) ↔ M ≤ 2*b := by
  constructor
  · intro h
    by_contra! hh
    have ht := mul_neg_of_pos_of_neg hp (sub_neg.mpr hh)
    rw [← first_test w a b M e hw ha] at ht
    linarith [h 1]
  · intro h j
    have hj : 0 ≤ 2 * transform w a b j := by
      rw [paired_sum w a b j e hw]
      apply sum_nonneg
      intro i _
      exact mul_nonneg (hn i) (reflected_pair (by linarith [ha i]) j)
    linarith

variable {I : Type*} [Fintype I] [DecidableEq I]
abbrev Digits (n : I → ℕ) := (i : I) → Fin (n i)

def flip (n : I → ℕ) : Equiv.Perm (Digits n) where
  toFun u i := (u i).rev
  invFun u i := (u i).rev
  left_inv u := funext (fun i => Fin.rev_rev (u i))
  right_inv u := funext (fun i => Fin.rev_rev (u i))

def weight (n : I → ℕ) (u : Digits n) : ℕ := ∑ i, (u i).val

omit [DecidableEq I] in
theorem reflected_weight (n : I → ℕ) (u : Digits n) :
    weight n u + weight n (flip n u) + Fintype.card I = ∑ i, n i := by
  have hh : Fintype.card I = ∑ _ : I, (1 : ℕ) := by simp
  rw [weight, weight, hh, ← sum_add_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  change (u i).val + ((u i).rev).val + 1 = n i
  rw [Fin.val_rev]
  have hi := (u i).isLt
  omega

def digitTest (n : I → ℕ) (d : ℕ) (j : ℕ) : ℝ :=
  transform (fun _ : Digits n => 1) (fun u => weight n u)
    (((∑ i, n i : ℕ) : ℝ) - d) j

theorem disjoint_ideal (n : I → ℕ) (hn : ∀ i, 0 < n i) (d : ℕ) :
    (∀ j, 0 ≤ digitTest n d j) ↔ d ≤ ((∑ i, n i) + Fintype.card I) / 2 := by
  let N := ∑ i, n i
  let r := Fintype.card I
  have ha : ∀ u : Digits n, (weight n u : ℝ) + weight n (flip n u) =
      (N : ℝ) - r := by
    intro u
    apply eq_sub_iff_add_eq.mpr
    exact_mod_cast reflected_weight n u
  have hp : 0 < ∑ _u : Digits n, (1 : ℝ) := by
    let u : Digits n := fun i => ⟨0, hn i⟩
    exact sum_pos (fun _ _ => zero_lt_one) ⟨u, mem_univ _⟩
  unfold digitTest
  rw [reflection_criterion _ _ _ _ (flip n) (fun _ => rfl) ha (fun _ => zero_le_one) hp]
  change (N : ℝ) - r ≤ 2 * ((N : ℝ) - d) ↔ d ≤ (N + r) / 2
  have hk : (N : ℝ) - r ≤ 2 * ((N : ℝ) - d) ↔ (2 : ℝ) * d ≤ N + (r : ℝ) := by
    constructor <;> intro hh <;> linarith
  rw [hk]
  have ht : (2 : ℝ) * d ≤ N + (r : ℝ) ↔ 2*d ≤ N+r := by norm_cast
  rw [ht]
  omega

#print axioms rising_dominate
#print axioms reflected_pair
#print axioms paired_sum
#print axioms first_test
#print axioms reflection_criterion
#print axioms reflected_weight
#print axioms disjoint_ideal
end Depth
