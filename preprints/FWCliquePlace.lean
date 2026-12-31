import FWCliqueGlue

/-! Each exterior piece may use a different placement of its
local core in the m shared vertices. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 1800000

variable {α β : Type}

def placeId (W : Finset β) (x : ↥W) := (W.equivFin x).val

theorem place_inj (W : Finset β) : Function.Injective (placeId W) :=
  fun _ _ h => W.equivFin.injective (Fin.ext h)

def placeRel (W : Finset β) (D : α → β → Prop) (x : α) (i : ℕ) : Prop :=
  ∃ v : ↥W, placeId W v = i ∧ D x v

theorem place_count {W : Finset β} {m : ℕ} (h : W.card ≤ m)
    (D : α → β → Prop) {S : Finset α} (hs : S ≠ ∅) :
    (reach D S W).card = (reach (placeRel W D) S (range m)).card := by
  refine card_bij (fun y hy => placeId W ⟨y,(mem_filter.mp hy).1⟩) ?_ ?_ ?_
  · intro y hy
    have hyw := (mem_filter.mp hy).1
    exact mem_filter.mpr ⟨mem_range.mpr (lt_of_lt_of_le (W.equivFin ⟨y,hyw⟩).isLt h),
      fun x hx => ⟨⟨y,hyw⟩,rfl,(mem_filter.mp hy).2 x hx⟩⟩
  · intro x hx y hy he
    exact congrArg Subtype.val (place_inj W he)
  · intro i hi
    obtain ⟨x,hx⟩ := nonempty_iff_ne_empty.mpr hs
    have a := (mem_filter.mp hi).2
    obtain ⟨v,hv,_⟩ := a x hx
    have hy : (v : β) ∈ reach D S W := by
      refine mem_filter.mpr ⟨v.property,?_⟩
      intro y hys
      obtain ⟨w,hw,hd⟩ := a y hys
      have eq := place_inj W (hw.trans hv.symm)
      rw [eq] at hd
      exact hd
    exact ⟨v,hy,hv⟩

theorem pays_place {W : Finset β} {m : ℕ} (h : W.card ≤ m)
    (V : Finset α) (R : α → α → Prop) (D : α → β → Prop) :
    pays m V.card (part V R D W) := by
  refine ⟨α,V,R,placeRel W D,rfl,?_⟩
  apply sum_congr rfl
  intro S _
  by_cases hs : S = ∅
  · simp [valAt,hs]
  · rw [valAt,valAt,place_count h D hs]

#print axioms place_inj
#print axioms place_count
#print axioms pays_place

end CliqueRange
