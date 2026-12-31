import FWCubeSplit

/-! Each row of a dense graph has bounded support. We fix the bits
outside a same-sign block, then apply Sperner separately at 0 and 1. -/
noncomputable section
namespace CubeSlices
open Finset
open scoped Classical
set_option maxHeartbeats 1600000

variable {α : Type} [DecidableEq α]

theorem restrict_order {b x y : Finset α} (hx : x ⊆ b)
    (h : x.subtype (· ∈ b) ⊆ y.subtype (· ∈ b)) : x ⊆ y := by
  intro i hi
  have hii : (⟨i,hx hi⟩ : ↥b) ∈ x.subtype (· ∈ b) := mem_subtype.mpr hi
  exact mem_subtype.mp (h hii)

theorem antichain_block {b : Finset α} {S : Finset (Finset α)}
    (hs : ∀ x ∈ S, x ⊆ b)
    (hanti : ∀ x ∈ S, ∀ y ∈ S, x ⊆ y → x = y) :
    S.card ≤ b.card.choose (b.card / 2) := by
  let f : Finset α → Finset ↥b := fun x => x.subtype (· ∈ b)
  have inj : Set.InjOn f S := by
    intro x hx y hy he
    exact Subset.antisymm (restrict_order (hs x hx) (le_of_eq he))
      (restrict_order (hs y hy) (le_of_eq he.symm))
  have a : IsAntichain (· ⊆ ·) (S.image f).toSet := by
    intro u hu v hv ne le
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hu
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hv
    exact ne (congrArg f (hanti x hx y hy (restrict_order (hs x hx) le)))
  have h := a.sperner
  rwa [card_image_of_injOn inj, Fintype.card_coe] at h

theorem same_level {x y : Finset α} {w : α → ℝ} (h : x ⊆ y)
    (p : ∀ i ∈ y, 0 < w i) (e : ∑ i ∈ x, w i = ∑ i ∈ y, w i) :
    x = y := by
  apply Subset.antisymm h
  intro i hi
  by_contra hn
  have ne : (y \ x).Nonempty := ⟨i,mem_sdiff.mpr ⟨hi,hn⟩⟩
  have hp : 0 < ∑ j ∈ y \ x, w j := sum_pos
    (fun j hj => p j (mem_sdiff.mp hj).1) ne
  have ht := sum_sdiff h (f:=w)
  linarith

def SameSign (b : Finset α) (w : α → ℝ) : Prop :=
  (∀ i ∈ b, 0 < w i) ∨ (∀ i ∈ b, w i < 0)

theorem level_block {b : Finset α} {w : α → ℝ} (sign : SameSign b w)
    (v : ℝ) :
    (subcube b (fun y => (∑ i ∈ y, w i) = v)).card ≤
      b.card.choose (b.card / 2) := by
  apply antichain_block (fun _ h => (in_cube.mp h).1)
  intro x hx y hy le
  have hb := (in_cube.mp hy).1
  have e : (∑ i ∈ x, w i) = ∑ i ∈ y, w i :=
    (in_cube.mp hx).2.trans (in_cube.mp hy).2.symm
  rcases sign with hp | hn
  · exact same_level le (fun i hi => hp i (hb hi)) e
  · exact same_level (w:=fun i => - w i) le
      (fun i hi => neg_pos.mpr (hn i (hb hi))) (by simp only [sum_neg_distrib, e])

theorem row_bound {u b : Finset α} {F : Set (α → ℝ)} {w : α → ℝ}
    (hb : b ⊆ u) (hw : w ∈ F) (sign : SameSign b w) :
    (subcube u (fits F)).card ≤
      2^(u.card - b.card) * (2 * b.card.choose (b.card / 2)) := by
  apply factor_bound hb
  intro x hx
  let D : ℝ → Finset (Finset α) := fun v =>
    subcube b (fun y => (∑ i ∈ y, w i) = v)
  let t := ∑ i ∈ x, w i
  have hh : subcube b (fun y => fits F (x ∪ y)) ⊆ D (0-t) ∪ D (1-t) := by
    intro y hy
    obtain ⟨hyb,h⟩ := in_cube.mp hy
    have hd : Disjoint x y := disjoint_left.mpr (fun _ hi hj =>
      (mem_sdiff.mp (mem_powerset.mp hx hi)).2 (hyb hj))
    have hsum := h w hw
    unfold ok at hsum
    rw [sum_union hd] at hsum
    apply mem_union.mpr
    rcases hsum with hz|ho
    · exact Or.inl (in_cube.mpr ⟨hyb,by dsimp [t]; linarith⟩)
    · exact Or.inr (in_cube.mpr ⟨hyb,by dsimp [t]; linarith⟩)
  rw [two_mul]
  exact (card_le_card hh).trans ((card_union_le _ _).trans
    (Nat.add_le_add (level_block sign _) (level_block sign _)))

#print axioms restrict_order
#print axioms antichain_block
#print axioms same_level
#print axioms level_block
#print axioms row_bound

end CubeSlices
