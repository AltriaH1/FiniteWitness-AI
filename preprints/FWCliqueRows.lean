import FWCliqueColumn
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.BigOperators

/-! A histogram with K distinct masks admits K! different orders,
all giving distinct incidence matrices, including across histograms. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 2000000

variable {α : Type} [DecidableEq α] {K : ℕ}

def arrange {S : Finset (Finset α)} (h : S.card = K) :
    Fin K ≃ ↥S := (finCongr h.symm).trans S.equivFin.symm

def marks (f : Fin K → Finset α) (i : α) : Finset (Fin K) :=
  univ.filter (fun j => i ∈ f j)

theorem marks_inj {f g : Fin K → Finset α}
    (h : ∀ i, marks f i = marks g i) : f = g := by
  funext j
  ext i
  have q := congrArg (fun T : Finset (Fin K) => j ∈ T) (h i)
  simpa [marks] using q

theorem marks_card {S : Finset (Finset α)} (f : Fin K ≃ ↥S) (i : α) :
    (marks (fun j => (f j).val) i).card ≤ (S.filter fun t => i ∈ t).card := by
  apply card_le_card_of_injOn (fun j => (f j).val)
  · exact fun j hj => mem_filter.mpr ⟨(f j).property,(mem_filter.mp hj).2⟩
  · exact fun _ _ _ _ eq => f.injective (Subtype.ext eq)

omit [DecidableEq α] in
theorem same_arrangement {S T : Finset (Finset α)}
    (f : Fin K ≃ ↥S) (g : Fin K ≃ ↥T)
    (h : ∀ i, (f i).val = (g i).val) : S = T := by
  ext x
  constructor
  · intro hx
    obtain ⟨i,e⟩ := f.surjective ⟨x,hx⟩
    have u := h i
    rw [e] at u
    exact (show x = (g i).val from u).symm ▸ (g i).property
  · intro hx
    obtain ⟨i,e⟩ := g.surjective ⟨x,hx⟩
    have u := h i
    rw [e] at u
    exact (show (f i).val = x from u) ▸ (f i).property

theorem histogram_orders [Fintype α] (A : Finset (Finset (Finset α))) (d : α → ℕ)
    (ha : ∀ S ∈ A, S.card = K) (hd : ∀ S ∈ A, ∀ i, (S.filter fun t => i ∈ t).card ≤ d i) :
    A.card * K.factorial ≤ ∏ i, (lightSets (univ : Finset (Fin K)) (d i)).card := by
  let cols := fun i => lightSets (univ : Finset (Fin K)) (d i)
  let order (p : ↥A × Equiv.Perm (Fin K)) := p.2.trans (arrange (ha p.1 p.1.property))
  let F (p : ↥A × Equiv.Perm (Fin K)) := fun j => (order p j).val
  have hm : ∀ p i, marks (F p) i ∈ cols i := by
    intro p i
    exact mem_filter.mpr ⟨mem_powerset.mpr (subset_univ _),
      (marks_card (order p) i).trans (hd p.1 p.1.property i)⟩
  let enc : (↥A × Equiv.Perm (Fin K)) → ∀ i, ↥(cols i) :=
    fun p i => ⟨_,hm p i⟩
  have hi : Function.Injective enc := by
    intro p q eq
    have e : F p = F q := marks_inj (fun i => congrArg Subtype.val (congrFun eq i))
    have same : p.1 = q.1 :=
      Subtype.ext (same_arrangement (order p) (order q) (congrFun e))
    rcases p with ⟨P,π⟩
    rcases q with ⟨Q,σ⟩
    change P = Q at same
    subst Q
    refine Prod.ext rfl ?_
    apply Equiv.ext
    intro x
    apply (arrange (ha P P.property)).injective
    exact Subtype.ext (congrFun e x)
  have v := Fintype.card_le_of_injective enc hi
  rw [Fintype.card_prod,Fintype.card_perm,Fintype.card_fin,Fintype.card_pi] at v
  simpa only [Fintype.card_coe] using v

#print axioms marks_inj
#print axioms marks_card
#print axioms same_arrangement
#print axioms histogram_orders

end CliqueRange
