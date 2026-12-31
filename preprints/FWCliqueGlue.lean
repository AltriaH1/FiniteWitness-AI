import FWCliqueAttach

/-! Glue exterior pieces along their common clique. There is no edge
between distinct exterior pieces, hence their contributions add. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 2000000

variable {α β γ : Type}

theorem joint_reach (D : α → γ → Prop) (E : β → γ → Prop)
    (T : Finset α) (U : Finset β) (W : Finset γ) :
    reach (Sum.elim D E) (T.disjSum U) W =
    W.filter (fun z => (∀ x ∈ T, D x z) ∧ ∀ y ∈ U, E y z) := by
  ext z
  simp only [reach,mem_filter,all_split,Sum.elim_inl,Sum.elim_inr]

theorem empty_pair (T : Finset α) (U : Finset β) :
    T.disjSum U = ∅ ↔ T = ∅ ∧ U = ∅ := by
  simp only [← card_eq_zero,card_disjSum,Nat.add_eq_zero_iff]

theorem glue_value (R : α → α → Prop) (P : β → β → Prop)
    (D : α → γ → Prop) (E : β → γ → Prop) (W : Finset γ)
    (T : Finset α) (U : Finset β) :
    valAt (joinRel R P (fun _ _ => False)) (Sum.elim D E) W (T.disjSum U) =
    (if U = ∅ then valAt R D W T else 0) + (if T = ∅ then valAt P E W U else 0) := by
  rcases T.eq_empty_or_nonempty with rfl|⟨t,ht⟩
  · have b : completeOn R ∅ := by simp [completeOn]
    simp only [valAt,complete_split,b,empty_pair,joint_reach]
    simp [reach]
  rcases U.eq_empty_or_nonempty with rfl|⟨u,hu⟩
  · have b : completeOn P ∅ := by simp [completeOn]
    simp only [valAt,complete_split,b,empty_pair,joint_reach]
    simp [reach]
  · have ne : ¬completeOn (joinRel R P (fun _ _ => False)) (T.disjSum U) :=
      fun c => (complete_split _ _ _ _ _ |>.mp c).2.2 t ht u hu
    have tne := Finset.nonempty_iff_ne_empty.mp (show T.Nonempty from ⟨t,ht⟩)
    have une := Finset.nonempty_iff_ne_empty.mp (show U.Nonempty from ⟨u,hu⟩)
    simp [valAt,ne,tne,une]

theorem glue_sum (V : Finset α) (V' : Finset β) (W : Finset γ)
    (R : α → α → Prop) (P : β → β → Prop) (D : α → γ → Prop) (E : β → γ → Prop) :
    part (V.disjSum V') (joinRel R P (fun _ _ => False)) (Sum.elim D E) W =
    part V R D W + part V' P E W := by
  rw [part,split_sum]
  simp_rw [glue_value,sum_add_distrib]
  rw [sum_comm (s := V.powerset) (t := V'.powerset) (f := fun T U =>
      if T = ∅ then valAt P E W U else 0)]
  simp [part]

theorem pays_add {m s k t l : ℕ} (h : pays m s k) (g : pays m t l) : pays m (s+t) (k+l) := by
  obtain ⟨α,V,R,D,rfl,rfl⟩ := h
  obtain ⟨β,V',P,E,rfl,rfl⟩ := g
  exact ⟨_,V.disjSum V',_,_,card_disjSum _ _,glue_sum V V' _ R P D E⟩

#print axioms joint_reach
#print axioms empty_pair
#print axioms glue_value
#print axioms glue_sum
#print axioms pays_add

end CliqueRange
