import FWCubeWidth

/-! Use the 3/4 bound only on a two-dimensional face. All tests
supported on the previous coordinates are constant on that face. -/
noncomputable section
namespace CubeSlices
open Finset
open scoped Classical
set_option maxHeartbeats 1600000

variable {α : Type} [DecidableEq α]

theorem twoValues {s a : ℝ} (hne : a ≠ 0) (h : s = 0 ∨ s = 1)
    (h' : a+s = 0 ∨ a+s = 1) : 2*s+a=1 := by
  rcases h with h|h <;> rcases h' with h'|h'
  · exact False.elim (hne (by linarith))
  · linarith
  · linarith
  · exact False.elim (hne (by linarith))

theorem bad_corner {w : α → ℝ} {i j : α} (ne : i ≠ j)
    (hi : w i ≠ 0) (hj : w j ≠ 0) (x : Finset α) (hx : i ∉ x) (hy : j ∉ x)
    (all : ∀ y ⊆ ({i,j} : Finset α), ok w (x ∪ y)) : False := by
  have z := all ∅ (by simp)
  have u := all {i} (by simp)
  have v := all {j} (by simp)
  have r := all {i,j} Subset.rfl
  unfold ok at *
  simp [Finset.union_comm x, sum_insert, hx, hy, ne] at z u v r
  have a := twoValues hi z u
  have b := twoValues hi v r
  apply hj
  linarith

theorem face_bound {i j : α} {w : α → ℝ} (ne : i ≠ j)
    (hi : w i ≠ 0) (hj : w j ≠ 0) (x : Finset α) (hx : i ∉ x) (hy : j ∉ x)
    (P : Finset α → Prop) (h : ∀ z, P z → ok w z) :
    (subcube {i,j} (fun y => P (x ∪ y))).card ≤ 3 := by
  let b : Finset α := {i,j}
  have hc : b.powerset.card = 4 := by simp [b, ne]
  by_contra! bad
  change 3 < (subcube b (fun y => P (x ∪ y))).card at bad
  have full : subcube b (fun y => P (x ∪ y)) = b.powerset :=
    eq_of_subset_of_card_le (filter_subset _ _) (by omega)
  apply bad_corner ne hi hj x hx hy
  intro y hsub
  apply h
  have hy' : y ∈ b.powerset := mem_powerset.mpr hsub
  rw [← full] at hy'
  exact (in_cube.mp hy').2

variable [Fintype α]

def rows (F : Set (α → ℝ)) (C : Finset α) : Set (α → ℝ) :=
  {w | w ∈ F ∧ supp w ⊆ C}

def mass (F : Set (α → ℝ)) (C : Finset α) : ℕ :=
  total (rows F C)

omit [DecidableEq α] in
theorem all_le_mass (F : Set (α → ℝ)) (C : Finset α) :
    total F ≤ mass F C := by
  apply card_le_card
  intro x hx
  exact in_cube.mpr ⟨(in_cube.mp hx).1,fun w hw => (in_cube.mp hx).2 w hw.1⟩

theorem face_old {F : Set (α → ℝ)} {C b : Finset α} (d : Disjoint b C)
    {x y : Finset α} (hy : y ⊆ b) (h : fits (rows F C) (x ∪ y)) :
    subcube b (fun z => fits (rows F C) (x ∪ z)) = b.powerset := by
  apply Subset.antisymm (filter_subset _ _)
  intro z hz
  have hz' := mem_powerset.mp hz
  apply in_cube.mpr
  refine ⟨hz',?_⟩
  intro w hw
  apply ok_agree (h w hw)
  intro i hi
  have hn : i ∉ b := fun him => disjoint_left.mp d him (hw.2 (mem_supp.mpr hi))
  have h1 : i ∉ y := fun h' => hn (hy h')
  have h2 : i ∉ z := fun h' => hn (hz' h')
  simp [h1,h2]

theorem decrease {F : Set (α → ℝ)} {C D : Finset α} {w : α → ℝ} {i j : α}
    (ne : i ≠ j) (hi : w i ≠ 0) (hj : w j ≠ 0) (hic : i ∉ C) (hjc : j ∉ C)
    (hc : C ⊆ D) (hw : w ∈ rows F D) :
    4 * mass F D ≤ 3 * mass F C := by
  let b : Finset α := {i,j}
  have db : Disjoint b C := by simp [b, hic, hjc]
  unfold mass total
  rw [divide univ b _ (subset_univ b),divide univ b (fits (rows F C)) (subset_univ b),
      mul_sum,mul_sum]
  apply sum_le_sum
  intro x hx
  have dx := mem_powerset.mp hx
  have ni : i ∉ x := fun h => (mem_sdiff.mp (dx h)).2 (by simp [b])
  have nj : j ∉ x := fun h => (mem_sdiff.mp (dx h)).2 (by simp [b])
  let T := subcube b (fun y => fits (rows F D) (x ∪ y))
  by_cases h : T.Nonempty
  · obtain ⟨y,hy⟩ := h
    obtain ⟨hyb,hyfit⟩ := in_cube.mp hy
    have hold : fits (rows F C) (x ∪ y) :=
      fun a ha => hyfit a ⟨ha.1, ha.2.trans hc⟩
    rw [face_old db hyb hold]
    have hb : b.powerset.card = 4 := by simp [b, ne]
    rw [hb]
    exact Nat.mul_le_mul_left 4 (face_bound ne hi hj x ni nj _ (fun z hz => hz w hw))
  · change 4 * T.card ≤ _
    rw [not_nonempty_iff_eq_empty.mp h,card_empty,mul_zero]
    exact Nat.zero_le _

#print axioms twoValues
#print axioms bad_corner
#print axioms face_bound
#print axioms all_le_mass
#print axioms face_old
#print axioms decrease

end CubeSlices
