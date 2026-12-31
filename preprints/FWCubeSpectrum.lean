import FWCubeCode

/-! Finite counting inequality for the spectrum. We allow any set of
rows on a k-dimensional chart. In particular this covers a finite set
of output coordinates for any ambient dimension. -/
noncomputable section
namespace CubeSlices
open Finset
open scoped Classical
set_option maxHeartbeats 1400000

def spectrum (k : ℕ) : Finset ℕ :=
  (range (2^k+1)).filter fun m => ∃ F : Set (Fin k → ℝ), total F = m

theorem mem_spectrum {k m : ℕ} :
    m ∈ spectrum k ↔ ∃ F : Set (Fin k → ℝ), total F = m := by
  rw [spectrum, mem_filter]
  refine ⟨And.right, fun h => ⟨?_,h⟩⟩
  obtain ⟨F,rfl⟩ := h
  rw [mem_range, Nat.lt_succ_iff]
  simpa only [total, card_univ, Fintype.card_fin] using cube_size univ (fits F)

theorem polynomial_above (k A : ℕ) :
    ((spectrum k).filter fun m => 2^k ≤ A*m).card ≤ (k+2)^lengthBound A := by
  apply le_trans _ (sums_size _ _)
  apply card_le_card
  intro m hm
  obtain ⟨hs, hd⟩ := mem_filter.mp hm
  obtain ⟨F,rfl⟩ := mem_spectrum.mp hs
  simpa only [Fintype.card_fin] using dense_code (F:=F) (A:=A)
    (by simpa only [Fintype.card_fin] using hd)

theorem counting_bound (k A : ℕ) :
    A * (spectrum k).card ≤ 2^k + A * (1 + (k+2)^lengthBound A) := by
  by_cases hp : 0 < A
  swap
  · simp [Nat.eq_zero_of_le_zero (Nat.le_of_not_gt hp)]
  have h : spectrum k ⊆ range (2^k/A + 1) ∪
      ((spectrum k).filter fun m => 2^k ≤ A*m) := by
    intro m hm
    by_cases hi : 2^k ≤ A*m
    · exact mem_union_right _ (mem_filter.mpr ⟨hm,hi⟩)
    · apply mem_union_left
      rw [mem_range, Nat.lt_succ_iff, Nat.le_div_iff_mul_le hp, Nat.mul_comm]
      exact le_of_not_ge hi
  have b := (card_le_card h).trans (card_union_le _ _)
  rw [card_range] at b
  have t := b.trans (Nat.add_le_add_left (polynomial_above k A) _)
  apply (Nat.mul_le_mul_left A t).trans
  rw [Nat.add_assoc,Nat.mul_add]
  apply Nat.add_le_add_right
  rw [Nat.mul_comm]
  exact Nat.div_mul_le_self _ _

#print axioms mem_spectrum
#print axioms polynomial_above
#print axioms counting_bound

end CubeSlices
