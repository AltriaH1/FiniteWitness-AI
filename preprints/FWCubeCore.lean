import FWCubeDrop

/-! Choose a potential minimizer. No estimate has to depend on the
number of tests or the ambient dimension. -/
noncomputable section
namespace CubeSlices
open Finset
open scoped Classical
set_option maxHeartbeats 1600000

variable {α : Type} [DecidableEq α] [Fintype α]

def Sparse (F : Set (α → ℝ)) (C : Finset α) : Prop :=
  ∀ w ∈ F, ∀ i ∉ C, w i ≠ 0 → ∀ j ∉ C, w j ≠ 0 → i = j

def bound (A : ℕ) := 5 * width A * A

theorem potential {F : Set (α → ℝ)} {A : ℕ}
    (hd : 2^(Fintype.card α) ≤ A * total F) :
    ∃ C : Finset α, C.card ≤ bound A ∧ Sparse F C := by
  let score := fun C => 5 * width A * mass F C + C.card * total F
  have hp : 0 < total F := by
    by_contra! hn
    have he := Nat.eq_zero_of_le_zero hn
    rw [he, mul_zero] at hd
    exact (not_le_of_gt (by positivity)) hd
  obtain ⟨C,_,opt⟩ := exists_min_image univ score univ_nonempty
  refine ⟨C,?_,?_⟩
  · apply Nat.le_of_mul_le_mul_right _ hp
    calc
      C.card * total F ≤ score C := Nat.le_add_left _ _
      _ ≤ score ∅ := opt ∅ (mem_univ _)
      _ = 5 * width A * mass F ∅ := by simp [score]
      _ ≤ 5 * width A * 2^Fintype.card α := by
        apply Nat.mul_le_mul_left
        simpa only [card_univ] using cube_size univ (fits (rows F ∅))
      _ ≤ 5 * width A * (A * total F) := Nat.mul_le_mul_left _ hd
      _ = _ := (Nat.mul_assoc _ _ _).symm
  · intro w hw i hic hi j hjc hj
    by_contra ne
    let D := C ∪ supp w
    have hde : 4 * mass F D ≤ 3 * mass F C :=
      decrease ne hi hj hic hjc subset_union_left ⟨hw,subset_union_right⟩
    have hm := all_le_mass F C
    have hs : D.card ≤ C.card + width A :=
      (card_union_le _ _).trans (Nat.add_le_add_left (width_bound hd hw) C.card)
    have hw0 : 0 < width A := by unfold width; omega
    have hl : 5 * mass F D + total F < 5 * mass F C := by omega
    have hlt := Nat.mul_lt_mul_of_pos_left hl hw0
    have hos := opt D (mem_univ _)
    dsimp [score] at hos
    have hx := Nat.mul_le_mul_right (total F) hs
    nlinarith

#print axioms potential

end CubeSlices
