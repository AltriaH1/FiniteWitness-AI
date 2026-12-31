import FWCubeCore

/-! After fixing the core, the surviving subsets occupy an interval
in the inclusion order, or the fiber is empty. -/
noncomputable section
namespace CubeSlices
open Finset
open scoped Classical
set_option maxHeartbeats 1600000

variable {α : Type} [DecidableEq α] [Fintype α]

def sliceAt (F : Set (α → ℝ)) (C B : Finset α) : Finset (Finset α) :=
  (subcube univ (fits F)).filter fun x => x ∩ C = B

theorem slice_iff {F : Set (α → ℝ)} {C B x : Finset α} :
    x ∈ sliceAt F C B ↔ fits F x ∧ x ∩ C = B := by
  simp only [sliceAt, mem_filter, in_cube, subset_univ, true_and]

theorem patch {F : Set (α → ℝ)} {C B z : Finset α}
    (sp : Sparse F C) (ne : (sliceAt F C B).Nonempty)
    (h : ∀ i, ∃ x ∈ sliceAt F C B, i ∈ x ↔ i ∈ z) : z ∈ sliceAt F C B := by
  have hz : z ∩ C = B := by
    ext i
    obtain ⟨y,hy,hi⟩ := h i
    have e := (slice_iff.mp hy).2
    rw [← e, mem_inter, mem_inter, hi]
  apply slice_iff.mpr
  refine ⟨?_,hz⟩
  have agree (y : Finset α) (hy : y ∈ sliceAt F C B) :
      ∀ i ∈ C, (i ∈ y ↔ i ∈ z) := by
    intro i hic
    have e := (slice_iff.mp hy).2.trans hz.symm
    simpa only [mem_inter, hic, and_true] using Finset.ext_iff.mp e i
  intro w hw
  by_cases ha : ∃ i ∉ C, w i ≠ 0
  · obtain ⟨i,hic,hwi⟩ := ha
    obtain ⟨y,hy,hi⟩ := h i
    apply ok_agree ((slice_iff.mp hy).1 w hw)
    intro j hj
    by_cases hjc : j ∈ C
    · exact agree y hy j hjc
    · rw [← sp w hw i hic hwi j hjc hj]
      exact hi
  · obtain ⟨y,hy⟩ := ne
    apply ok_agree ((slice_iff.mp hy).1 w hw)
    intro i hi
    exact agree y hy i (Classical.byContradiction fun hn => ha ⟨i,hn,hi⟩)

theorem size_patch {F : Set (α → ℝ)} {C B : Finset α}
    (sp : Sparse F C) (ne : (sliceAt F C B).Nonempty) :
    ∃ j ≤ Fintype.card α, (sliceAt F C B).card = 2^j := by
  let S := sliceAt F C B
  let lo := univ.filter (fun i => ∀ x ∈ S, i ∈ x)
  let hi := univ.filter (fun i => ∃ x ∈ S, i ∈ x)
  have sub : ∀ z ∈ S, lo ⊆ z ∧ z ⊆ hi := by
    intro y hy
    exact ⟨fun _ h => (mem_filter.mp h).2 y hy, fun i h =>
      mem_filter.mpr ⟨mem_univ i,y,hy,h⟩⟩
  have he : S = Icc lo hi := by
    ext z
    rw [mem_Icc]
    constructor
    · exact sub z
    · rintro ⟨hlo,hhi⟩
      apply patch sp ne
      intro i
      by_cases hz : i ∈ z
      · obtain ⟨x,hx,hix⟩ := (mem_filter.mp (hhi hz)).2
        exact ⟨x,hx,iff_of_true hix hz⟩
      · have hl : i ∉ lo := fun h => hz (hlo h)
        have hne : ¬ ∀ x ∈ S, i ∈ x := fun t => hl (mem_filter.mpr ⟨mem_univ _,t⟩)
        push_neg at hne
        obtain ⟨x,hx,hn⟩ := hne
        exact ⟨x,hx,iff_of_false hn hz⟩
  obtain ⟨y,hy⟩ := ne
  have inc := (sub y hy).1.trans (sub y hy).2
  exact ⟨hi.card - lo.card, (Nat.sub_le _ _).trans hi.card_le_univ,
    (congrArg Finset.card he).trans (card_Icc_finset inc)⟩

theorem total_by_slice (F : Set (α → ℝ)) (C : Finset α) :
    total F = ∑ B ∈ C.powerset, (sliceAt F C B).card := by
  unfold total sliceAt
  exact card_eq_sum_card_fiberwise
    (f:=fun z => z ∩ C) (fun _ _ => mem_powerset.mpr inter_subset_right)

#print axioms slice_iff
#print axioms patch
#print axioms size_patch
#print axioms total_by_slice

end CubeSlices
