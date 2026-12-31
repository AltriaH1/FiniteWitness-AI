import FWCliqueThousand
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise

/-! A subset of a disjoint union, read as two independent subsets. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 1800000

variable {α β : Type}

theorem split_sum (V : Finset α) (W : Finset β) (f : Finset (α ⊕ β) → ℕ) :
    ∑ S ∈ (V.disjSum W).powerset, f S =
      ∑ T ∈ V.powerset, ∑ U ∈ W.powerset, f (T.disjSum U) := by
  rw [← sum_product' V.powerset W.powerset (fun T U => f (T.disjSum U))]
  apply sum_nbij' (fun S => (S.toLeft,S.toRight)) (fun p => p.1.disjSum p.2)
  · intro S hs
    have a := mem_powerset.mp hs
    apply mem_product.mpr
    exact ⟨mem_powerset.mpr (fun _ hx => inl_mem_disjSum.mp (a (mem_toLeft.mp hx))),
      mem_powerset.mpr (fun _ hx => inr_mem_disjSum.mp (a (mem_toRight.mp hx)))⟩
  · rintro ⟨T,U⟩ hu
    exact mem_powerset.mpr (disjSum_mono (mem_powerset.mp (mem_product.mp hu).1)
        (mem_powerset.mp (mem_product.mp hu).2))
  · exact fun _ _ => toLeft_disjSum_toRight
  · rintro ⟨T,U⟩ _
    simp
  · intro S _
    rw [toLeft_disjSum_toRight]

theorem all_split (S : Finset α) (T : Finset β) (P : α ⊕ β → Prop) :
    (∀ x ∈ S.disjSum T, P x) ↔
      (∀ x ∈ S, P (.inl x)) ∧ (∀ y ∈ T, P (.inr y)) := by
  constructor
  · exact fun h => ⟨fun _ hx => h _ (inl_mem_disjSum.mpr hx),
      fun _ hy => h _ (inr_mem_disjSum.mpr hy)⟩
  · rintro ⟨h,g⟩ x hx
    cases x with
    | inl y => exact h y (inl_mem_disjSum.mp hx)
    | inr z => exact g z (inr_mem_disjSum.mp hx)

def completeOn (R : α → α → Prop) (S : Finset α) : Prop :=
  ∀ x ∈ S, ∀ y ∈ S, x ≠ y → R x y

def joinRel (R : α → α → Prop) (P : β → β → Prop) (D : α → β → Prop) :
    α ⊕ β → α ⊕ β → Prop
  | .inl x, .inl y => R x y
  | .inr x, .inr y => P x y
  | .inl x, .inr y => D x y
  | .inr y, .inl x => D x y

theorem complete_split (S : Finset α) (T : Finset β) (R : α → α → Prop)
    (P : β → β → Prop) (D : α → β → Prop) :
    completeOn (joinRel R P D) (S.disjSum T) ↔
      completeOn R S ∧ completeOn P T ∧ ∀ x ∈ S, ∀ y ∈ T, D x y := by
  constructor
  · intro c
    exact ⟨fun _ hx _ hy h => c _ (inl_mem_disjSum.mpr hx) _ (inl_mem_disjSum.mpr hy)
        (fun e => h (Sum.inl.inj e)),
      fun _ hx _ hy h => c _ (inr_mem_disjSum.mpr hx) _ (inr_mem_disjSum.mpr hy)
        (fun e => h (Sum.inr.inj e)),
      fun _ hx _ hy => c _ (inl_mem_disjSum.mpr hx) _ (inr_mem_disjSum.mpr hy) (by simp)⟩
  · rintro ⟨h,g,d⟩ (x|x) hx (y|y) hy ne
    · exact h _ (inl_mem_disjSum.mp hx) _ (inl_mem_disjSum.mp hy) (fun e => ne (by rw [e]))
    · exact d _ (inl_mem_disjSum.mp hx) _ (inr_mem_disjSum.mp hy)
    · exact d _ (inl_mem_disjSum.mp hy) _ (inr_mem_disjSum.mp hx)
    · exact g _ (inr_mem_disjSum.mp hx) _ (inr_mem_disjSum.mp hy) (fun e => ne (by rw [e]))

def cliqueNumber (V : Finset α) (R : α → α → Prop) :=
  (V.powerset.filter (completeOn R)).card

def occurs (n y : ℕ) : Prop :=
  ∃ (α : Type) (V : Finset α) (E : α → α → Prop),
    V.card = n ∧ Symmetric E ∧ Irreflexive E ∧ cliqueNumber V E = y

theorem simple_graph (V : Finset α) (R : α → α → Prop) :
    occurs V.card (cliqueNumber V R) := by
  let E : α → α → Prop := fun x y => x ≠ y ∧ R x y ∧ R y x
  refine ⟨α,V,E,rfl, fun _ _ h => ⟨h.1.symm,h.2.2,h.2.1⟩,fun _ h => h.1 rfl,?_⟩
  have eq : completeOn E = completeOn R := by
    funext S
    apply propext
    exact ⟨fun c x hx y hy ne => (c x hx y hy ne).2.1,
      fun c x hx y hy ne => ⟨ne,c x hx y hy ne,c y hy x hx ne.symm⟩⟩
  unfold cliqueNumber
  simp [eq]

#print axioms split_sum
#print axioms all_split
#print axioms complete_split
#print axioms simple_graph

end CliqueRange
