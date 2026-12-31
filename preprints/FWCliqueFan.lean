import FWCliquePlace

/-! In a complete letter graph joined to isolated selectors, we
can take no selector or exactly one. The selectors and letters
have distinct neighbourhoods in the shared clique. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 1950000

variable {α β γ : Type}

def fan (α β : Type) :=
  joinRel (α := α) (β := β) (fun _ _ => True) (fun _ _ => False) (fun _ _ => True)

theorem fan_rule (T : Finset α) (U : Finset β) :
    completeOn (fan α β) (T.disjSum U) ↔ U = ∅ ∨ ∃ j, U = {j} := by
  have e : completeOn (fun _ _ => True) T := fun _ _ _ _ _ => trivial
  rw [fan,complete_split]
  constructor
  · rintro ⟨_,h,_⟩
    rcases U.eq_empty_or_nonempty with rfl|⟨j,hj⟩
    · exact Or.inl rfl
    right
    refine ⟨j,?_⟩
    ext i
    rw [mem_singleton]
    exact ⟨fun hi => Classical.byContradiction (h i hi j hj), fun he => he.symm ▸ hj⟩
  · intro h
    refine ⟨e,?_,fun _ _ _ _ => trivial⟩
    rcases h with rfl|⟨j,rfl⟩ <;> simp [completeOn]

theorem selector_sum (V : Finset β) (f : Finset β → ℕ)
    (z : ∀ U ∈ V.powerset, U ≠ ∅ → (¬∃ j, U = {j}) → f U = 0) :
    ∑ U ∈ V.powerset, f U = f ∅ + ∑ j ∈ V, f {j} := by
  have h : (∅ : Finset β) ∈ V.powerset := mem_powerset.mpr (empty_subset _)
  rw [← add_sum_erase _ _ h]
  apply congrArg (f ∅ + ·)
  have hsub : V.image (fun j => ({j} : Finset β)) ⊆ V.powerset.erase ∅ := by
    intro U hu
    obtain ⟨j,hj,rfl⟩ := mem_image.mp hu
    exact mem_erase.mpr ⟨singleton_ne_empty _,mem_powerset.mpr (singleton_subset_iff.mpr hj)⟩
  rw [← sum_subset hsub]
  · rw [sum_image (fun _ _ _ _ he => singleton_injective he)]
  · intro U hu hn
    refine z U (mem_of_mem_erase hu) (mem_erase.mp hu).1 ?_
    rintro ⟨j,rfl⟩
    exact hn (mem_image.mpr ⟨j,singleton_subset_iff.mp
      (mem_powerset.mp (mem_of_mem_erase hu)),rfl⟩)

theorem fan_none (D : α → γ → Prop) (E : β → γ → Prop) (W : Finset γ)
    (T : Finset α) :
    valAt (fan α β) (Sum.elim D E) W (T.disjSum ∅) =
      if T = ∅ then 0 else 2^(reach D T W).card := by
  have ho : completeOn (fan α β) (T.disjSum ∅) :=
    (fan_rule _ _).mpr (Or.inl rfl)
  simp only [valAt,if_pos ho,empty_pair,joint_reach]
  simp [reach]

theorem fan_one (D : α → γ → Prop) (E : β → γ → Prop) (W : Finset γ)
    (T : Finset α) (j : β) :
    valAt (fan α β) (Sum.elim D E) W (T.disjSum {j}) =
      2^(W.filter fun t => E j t ∧ ∀ x ∈ T, D x t).card := by
  have ho : completeOn (fan α β) (T.disjSum {j}) :=
    (fan_rule _ _).mpr (Or.inr ⟨j,rfl⟩)
  simp only [valAt,if_pos ho,empty_pair,joint_reach]
  simp [and_comm]

theorem fan_formula (V : Finset α) (J : Finset β) (D : α → γ → Prop)
    (E : β → γ → Prop) (W : Finset γ) :
    part (V.disjSum J) (fan α β) (Sum.elim D E) W =
    (∑ T ∈ V.powerset.erase ∅, 2^(reach D T W).card) +
    ∑ T ∈ V.powerset, ∑ j ∈ J, 2^(W.filter fun t => E j t ∧ ∀ x ∈ T, D x t).card := by
  rw [part,split_sum]
  have key (T : Finset α) :
      ∑ U ∈ J.powerset, valAt (fan α β) (Sum.elim D E) W (T.disjSum U) =
      (if T = ∅ then 0 else 2^(reach D T W).card) +
      ∑ j ∈ J, 2^(W.filter fun t => E j t ∧ ∀ x ∈ T, D x t).card := by
    rw [selector_sum J (fun U => valAt (fan α β) (Sum.elim D E) W (T.disjSum U))]
    · simp_rw [fan_none,fan_one]
    · intro U _ hn hs
      have hc : ¬completeOn (fan α β) (T.disjSum U) := fun h =>
        hs ((fan_rule _ _ |>.mp h).resolve_left hn)
      simp [valAt,hc]
  simp_rw [key]
  rw [sum_add_distrib]
  apply congrArg (· + _)
  rw [← add_sum_erase _ _ (mem_powerset.mpr (empty_subset V))]
  simp only [if_true,zero_add]
  exact sum_congr rfl (fun T h => if_neg (mem_erase.mp h).1)

#print axioms fan_rule
#print axioms selector_sum
#print axioms fan_none
#print axioms fan_one
#print axioms fan_formula

end CliqueRange
