import FWCubeMiddle

/-! Count by a group of coordinates. The number of solutions is a sum
of counts on the remaining subcubes. Rows are homogeneous in this file,
as in the graph representation of a linear space. -/
noncomputable section
namespace CubeSlices
open Finset
open scoped Classical
set_option maxHeartbeats 1600000

variable {α : Type} [DecidableEq α]

def ok (w : α → ℝ) (x : Finset α) : Prop :=
  (∑ i ∈ x, w i) = 0 ∨ (∑ i ∈ x, w i) = 1

def fits (F : Set (α → ℝ)) (x : Finset α) : Prop :=
  ∀ w ∈ F, ok w x

def subcube (u : Finset α) (P : Finset α → Prop) : Finset (Finset α) :=
  u.powerset.filter P

omit [DecidableEq α] in
theorem in_cube {P : Finset α → Prop} {x u : Finset α} :
    x ∈ subcube u P ↔ x ⊆ u ∧ P x := by
  simp [subcube]

theorem divide (u b : Finset α) (P : Finset α → Prop) (hb : b ⊆ u) :
    (subcube u P).card =
      ∑ x ∈ (u \ b).powerset, (subcube b fun y => P (x ∪ y)).card := by
  have maps : Set.MapsTo (fun z => z \ b) (subcube u P : Set (Finset α))
      ((u \ b).powerset : Set (Finset α)) := by
    intro z hz
    exact mem_powerset.mpr (sdiff_subset_sdiff (in_cube.mp hz).1 (Subset.refl _))
  rw [Finset.card_eq_sum_card_fiberwise maps]
  refine sum_congr rfl fun x hx => ?_
  have hs := mem_powerset.mp hx
  symm
  refine card_bij (fun y _ => x ∪ y) ?_ ?_ ?_
  · intro y hy
    obtain ⟨hyb, hp⟩ := in_cube.mp hy
    apply mem_filter.mpr
    refine ⟨in_cube.mpr ⟨union_subset (hs.trans sdiff_subset) (hyb.trans hb),hp⟩, ?_⟩
    change (x ∪ y) \ b = x
    ext i
    simp only [mem_sdiff, mem_union]
    exact ⟨fun h => h.1.resolve_right (fun h' => h.2 (hyb h')),
      fun h => ⟨Or.inl h, (mem_sdiff.mp (hs h)).2⟩⟩
  · intro a ha c hc e
    change x ∪ a = x ∪ c at e
    ext i
    by_cases h : i ∈ x
    · have hn := (mem_sdiff.mp (hs h)).2
      exact iff_of_false (fun q => hn ((in_cube.mp ha).1 q))
        (fun q => hn ((in_cube.mp hc).1 q))
    · have z := Finset.ext_iff.mp e i
      simpa [h] using z
  · intro z hz
    obtain ⟨hgood,hx'⟩ := mem_filter.mp hz
    change z \ b = x at hx'
    subst x
    refine ⟨z ∩ b, in_cube.mpr ⟨inter_subset_right,?_⟩,sdiff_union_inter z b⟩
    rw [sdiff_union_inter]
    exact (in_cube.mp hgood).2

omit [DecidableEq α] in
theorem cube_size (u : Finset α) (P : Finset α → Prop) :
    (subcube u P).card ≤ 2^u.card :=
  (card_le_card (show subcube u P ⊆ u.powerset from filter_subset _ _)).trans
    (card_powerset u).le

theorem factor_bound {u b : Finset α} {P : Finset α → Prop} {m : ℕ}
    (hb : b ⊆ u)
    (h : ∀ x ∈ (u \ b).powerset, (subcube b fun y => P (x ∪ y)).card ≤ m) :
    (subcube u P).card ≤ 2^(u.card - b.card) * m := by
  rw [divide u b P hb]
  refine (sum_le_sum h).trans ?_
  simp [card_sdiff hb]

theorem sum_depends {w : α → ℝ} {x y : Finset α}
    (h : ∀ i, w i ≠ 0 → (i ∈ x ↔ i ∈ y)) :
    (∑ i ∈ x, w i) = ∑ i ∈ y, w i := by
  calc
    _ = ∑ i ∈ x ∪ y, w i := sum_subset subset_union_left (by
      intro i hi hn
      by_contra ne
      exact hn ((h i ne).mpr ((mem_union.mp hi).resolve_left hn)))
    _ = _ := (sum_subset subset_union_right (by
      intro i hi hn
      by_contra ne
      exact hn ((h i ne).mp ((mem_union.mp hi).resolve_right hn)))).symm

theorem ok_agree {w : α → ℝ} {x y : Finset α} (hx : ok w x)
    (h : ∀ i, w i ≠ 0 → (i ∈ x ↔ i ∈ y)) : ok w y := by
  unfold ok at *
  rwa [← sum_depends h]

#print axioms in_cube
#print axioms divide
#print axioms cube_size
#print axioms factor_bound
#print axioms sum_depends
#print axioms ok_agree

end CubeSlices
