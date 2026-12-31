import FWCliqueWord

/-! A binary checksum for the number of ones turns all 2^l words
into incomparable subsets of l+2d letters. -/
namespace CliqueRange
open Finset
set_option maxHeartbeats 1800000

abbrev Letter := ℕ ⊕ (ℕ ⊕ ℕ)

def checkBits (d t : ℕ) := (word d t).disjSum (freeLetters d t)
def letters (l d : ℕ) : Finset Letter :=
  (range l).disjSum ((range d).disjSum (range d))
def signature (l d u : ℕ) : Finset Letter :=
  (freeLetters l u).disjSum (checkBits d (word l u).card)
def bundleSize (L : ℕ) : Letter → ℕ
  | .inl x => L * 2^x
  | .inr _ => 1

theorem letter_count (l d : ℕ) : (letters l d).card = l+2*d := by
  simp [letters,card_disjSum,two_mul]

theorem check_count (d t : ℕ) : (checkBits d t).card = d := by
  have h := card_sdiff_add_card_eq_card (word_subset d t)
  rw [card_range] at h
  rw [checkBits,card_disjSum, Nat.add_comm]
  exact h

theorem signature_sub (l d u : ℕ) : signature l d u ⊆ letters l d :=
  disjSum_mono sdiff_subset (disjSum_mono (word_subset _ _) sdiff_subset)

theorem signature_anti {l d u v : ℕ} (hd : l < 2^d) (hu : u < 2^l) (hv : v < 2^l)
    (h : signature l d u ⊆ signature l d v) : u = v := by
  unfold signature at h
  have f : freeLetters l u ⊆ freeLetters l v :=
    fun _ hp => inl_mem_disjSum.mp (h (inl_mem_disjSum.mpr hp))
  have p : checkBits d (word l u).card ⊆ checkBits d (word l v).card :=
    fun _ hp => inr_mem_disjSum.mp (h (inr_mem_disjSum.mpr hp))
  have he := eq_of_subset_of_card_le p (by rw [check_count,check_count])
  have hw : word d (word l u).card = word d (word l v).card := by
    ext x
    rw [← inl_mem_disjSum (t := freeLetters d (word l u).card)]
    change Sum.inl x ∈ checkBits d (word l u).card ↔ _
    rw [he,checkBits,inl_mem_disjSum]
  have ec := word_inj (lt_of_le_of_lt (size_le l u) hd) (lt_of_le_of_lt (size_le l v) hd) hw
  have rev : word l v ⊆ word l u := by
    have h' : range l \ freeLetters l v ⊆ range l \ freeLetters l u :=
      sdiff_subset_sdiff Subset.rfl f
    unfold freeLetters at h'
    rwa [sdiff_sdiff_eq_self (word_subset _ _), sdiff_sdiff_eq_self (word_subset _ _)] at h'
  exact word_inj hu hv (eq_of_subset_of_card_le rev (le_of_eq ec)).symm

theorem scale_unit (n : ℕ) : n • (1 : ℕ) = n := by
  induction n with
  | zero => simp
  | succ n ih => rw [succ_nsmul,ih]

theorem bundle_total (l d L : ℕ) :
    (∑ x ∈ letters l d, bundleSize L x) + L = L * 2^l + 2*d := by
  rw [letters,sum_disjSum]
  simp only [bundleSize,← mul_sum,sum_const,card_disjSum,card_range,scale_unit]
  have h := congrArg (L * ·) (weight_total l)
  simp only [Nat.mul_add,Nat.mul_one] at h
  omega

theorem bundle_offset {l u : ℕ} (hu : u < 2^l) (d L : ℕ) :
    ∑ x ∈ letters l d \ signature l d u, bundleSize L x = L*u+d := by
  have h := sum_sdiff (f := bundleSize L) (signature_sub l d u)
  rw [signature, sum_disjSum] at h
  simp only [bundleSize,← mul_sum,sum_const,check_count,scale_unit] at h
  have w := congrArg (L * ·) (free_total l u hu)
  simp only [Nat.mul_add,Nat.mul_one] at w
  have q := bundle_total l d L
  simp only [bundleSize] at q
  simp only [signature,bundleSize]
  omega

theorem dictionary {l d L : ℕ} (hd : l < 2^d) (hL : 0 < L) :
    Address (letters l d) (signature l d) (bundleSize L) (2^l) L d := by
  refine ⟨hL,fun u _ => signature_sub l d u,?_,fun _ h => bundle_offset h d L,?_⟩
  · intro x _
    cases x with
    | inl i => exact Nat.mul_pos hL (Nat.two_pow_pos _)
    | inr i => exact Nat.zero_lt_one
  · exact fun _ h _ h' => signature_anti hd h h'

#print axioms letter_count
#print axioms check_count
#print axioms signature_sub
#print axioms signature_anti
#print axioms scale_unit
#print axioms bundle_total
#print axioms bundle_offset
#print axioms dictionary

end CliqueRange
