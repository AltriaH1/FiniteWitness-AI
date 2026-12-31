import FWCubeFiber

/-! Encode a dense slice by a bounded-length list of powers of two,
padding with zeros. No enumeration of real coefficients is needed. -/
noncomputable section
namespace CubeSlices
open Finset
open scoped Classical
set_option maxHeartbeats 1600000

def digits (k : ℕ) : Finset ℕ := insert 0 ((range (k+1)).image (fun j => 2^j))

def sums (k : ℕ) : ℕ → Finset ℕ
  | 0 => {0}
  | n+1 => ((digits k) ×ˢ (sums k n)).image (fun q => q.1 + q.2)

theorem sums_size (k n : ℕ) : (sums k n).card ≤ (k+2)^n := by
  induction n with
  | zero => simp [sums]
  | succ n ih =>
    have h : (digits k).card ≤ k+2 := by
      refine (card_insert_le _ _).trans ?_
      exact Nat.add_le_add_right (card_image_le.trans (le_of_eq (card_range _))) 1
    rw [sums, pow_succ']
    apply card_image_le.trans
    rw [card_product]
    exact Nat.mul_le_mul h ih

theorem sums_zero (k n : ℕ) : 0 ∈ sums k n := by
  induction n with
  | zero => simp [sums]
  | succ n ih =>
    rw [sums]
    exact mem_image.mpr ⟨(0,0),mem_product.mpr ⟨mem_insert_self _ _,ih⟩,rfl⟩

theorem short_sum {β : Type} [DecidableEq β] {k n : ℕ}
    (g : β → ℕ) (S : Finset β) (h : S.card ≤ n) (d : ∀ b ∈ S, g b ∈ digits k) :
    (∑ b ∈ S, g b) ∈ sums k n := by
  induction n generalizing S with
  | zero =>
    rw [card_eq_zero.mp (Nat.eq_zero_of_le_zero h), sum_empty]
    exact sums_zero _ _
  | succ n ih =>
    obtain rfl | ⟨b,hb⟩ := S.eq_empty_or_nonempty
    · rw [sum_empty]
      exact sums_zero _ _
    have ht : (S.erase b).card ≤ n := by rw [card_erase_of_mem hb]; omega
    rw [sums]
    exact mem_image.mpr ⟨(g b,∑ x ∈ S.erase b, g x),
      mem_product.mpr ⟨d b hb, ih _ ht (fun x hx => d x (mem_of_mem_erase hx))⟩,
      add_sum_erase _ _ hb⟩

def lengthBound (A : ℕ) := 2 ^ bound A

theorem dense_code {α : Type} [DecidableEq α] [Fintype α]
    {F : Set (α → ℝ)} {A : ℕ} (hd : 2^(Fintype.card α) ≤ A * total F) :
    total F ∈ sums (Fintype.card α) (lengthBound A) := by
  obtain ⟨C,hC,sp⟩ := potential hd
  rw [total_by_slice F C]
  apply short_sum
  · rw [card_powerset]
    exact Nat.pow_le_pow_right (by decide) hC
  intro b _
  by_cases ne : (sliceAt F C b).Nonempty
  · obtain ⟨j,hj,he⟩ := size_patch sp ne
    exact mem_insert_of_mem (mem_image.mpr ⟨j,mem_range.mpr (by omega),he.symm⟩)
  · rw [not_nonempty_iff_eq_empty.mp ne,card_empty]
    exact mem_insert_self _ _

#print axioms sums_size
#print axioms sums_zero
#print axioms short_sum
#print axioms dense_code

end CubeSlices
