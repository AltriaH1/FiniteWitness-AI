import FWCliqueAddress
import Mathlib.Data.Finset.Sum
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! The occupied binary positions of a word, read from the top down. -/
namespace CliqueRange
open Finset
set_option maxHeartbeats 1200000

def word : ℕ → ℕ → Finset ℕ
  | 0, _ => ∅
  | l+1, x => if x < 2^l then word l x else insert l (word l (x-2^l))

theorem word_subset (l x : ℕ) : word l x ⊆ range l := by
  induction l generalizing x with
  | zero => simp [word]
  | succ l ih =>
    have sub := range_mono (Nat.le_succ l)
    rw [word]
    split
    · exact Subset.trans (ih x) sub
    · exact insert_subset (mem_range.mpr (Nat.lt_succ_self _)) (Subset.trans (ih _) sub)

theorem word_total (l x : ℕ) (hx : x < 2^l) :
    ∑ p ∈ word l x, 2^p = x := by
  induction l generalizing x with
  | zero => simp at hx; simp [word,hx]
  | succ l ih =>
    rw [pow_succ] at hx
    rw [word]
    split
    · exact ih _ (by assumption)
    · have hn : l ∉ word l (x-2^l) :=
        fun h => Nat.lt_irrefl _ (mem_range.mp (word_subset l _ h))
      rw [sum_insert hn, ih _ (by omega)]
      omega

theorem word_inj {l u v : ℕ} (hu : u < 2^l) (hv : v < 2^l)
    (h : word l u = word l v) : u = v := by
  exact (word_total _ _ hu).symm.trans ((congrArg (fun S => ∑ p ∈ S, 2^p) h).trans
    (word_total _ _ hv))

theorem weight_total (l : ℕ) : (∑ p ∈ range l, 2^p) + 1 = 2^l := by
  induction l with
  | zero => simp
  | succ l ih => rw [sum_range_succ,pow_succ]; omega

def freeLetters (l u : ℕ) := range l \ word l u

theorem size_le (l u : ℕ) : (word l u).card ≤ l :=
  (card_le_card (word_subset l u)).trans (le_of_eq (card_range l))

theorem free_total (l u : ℕ) (hu : u < 2^l) :
    (∑ p ∈ freeLetters l u, 2^p) + u + 1 = 2^l := by
  have h := sum_sdiff (f := fun p => (2:ℕ)^p) (word_subset l u)
  rw [word_total l u hu] at h
  exact (congrArg (·+1) h).trans (weight_total _)

#print axioms word_subset
#print axioms word_total
#print axioms word_inj
#print axioms weight_total
#print axioms size_le
#print axioms free_total

end CliqueRange
