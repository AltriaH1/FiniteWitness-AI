import FWCalibration

open Finset
noncomputable section
namespace Prism

variable {α : Type} [Fintype α] [DecidableEq α]

theorem negative_character {S : Finset α} (hS : S.card < Fintype.card α)
    {h : ℕ} (hp : 0 < h) (hm : h ≤ S.card) :
    ∃ X : Finset α, X.card = h ∧ walsh S X = -1 := by
  obtain ⟨U,hu⟩ := powersetCard_nonempty.mpr hm
  obtain ⟨hs,hc⟩ := mem_powersetCard.mp hu
  by_cases hneg : walsh S U = -1
  · exact ⟨U,hc,hneg⟩
  have hsome : ∃ i, i ∉ S := by
    by_contra! h0
    have hl : (univ : Finset α) ⊆ S := fun i _ => h0 i
    have hh := card_le_card hl
    rw [card_univ] at hh
    exact (not_le_of_gt hS) hh
  obtain ⟨i,hi⟩ := hsome
  obtain ⟨b,hb⟩ := card_pos.mp (hc.symm ▸ hp : 0 < U.card)
  have her : U.erase b ⊆ S := (erase_subset b U).trans hs
  have ha := card_erase_add_one hb
  have hu1 := (walsh_unit S U).resolve_right hneg
  rw [walsh_overlap, inter_eq_left.mpr hs, ← ha, pow_succ] at hu1
  refine ⟨insert i (U.erase b), ?_, ?_⟩
  · rw [card_insert_of_notMem (fun he => hi (her he)), ha, hc]
  · rw [walsh_overlap, insert_inter_of_notMem hi, inter_eq_left.mpr her]
    linarith

theorem project_lt_unit {S X : Finset α} (hs : walsh S X = -1) :
    project S.card X < 1 := by
  have hn : 0 < ((Fintype.card α).choose S.card : ℝ) :=
    Nat.cast_pos.mpr (Nat.choose_pos (card_le_univ S))
  rw [project, div_lt_iff₀ hn, one_mul]
  have hg : ∑ T ∈ layer α S.card, walsh T X < ∑ _T ∈ layer α S.card, (1:ℝ) := by
    refine sum_lt_sum ?_ ⟨S,in_layer.mpr rfl, ?_⟩
    · intro T _
      rcases walsh_unit T X with h|h
      · exact h.le
      rw [h]
      linarith
    · rw [hs]
      linarith
  rw [sum_const, nsmul_eq_mul, layer_size, mul_one] at hg
  exact hg

theorem project_zero_word (S : Finset α) :
    project S.card (∅ : Finset α) = 1 := by
  unfold project symSum
  have he (T : Finset α) : walsh T ∅ = 1 := by simp [walsh]
  simp_rw [he]
  rw [sum_const, nsmul_eq_mul, layer_size, mul_one, div_self (choose_ne S)]

variable {β : Type}

/-- The projected score on the noise count is recoverable from a tag and a total. -/
def Recover (S : Finset α) (tag : Fin (S.card+1) → β) : Prop :=
  ∀ i j, tag i = tag j → ∀ X Y : Finset α, i.val+X.card = j.val+Y.card →
    project S.card X = project S.card Y

theorem recover_lt {S : Finset α} (hS : S.card < Fintype.card α)
    {tag : Fin (S.card+1) → β} (hr : Recover S tag)
    {i j : Fin (S.card+1)} (ht : tag i = tag j) : ¬ i.val < j.val := by
  intro hlt
  obtain ⟨X,hc,hneg⟩ := negative_character hS (h := j.val-i.val) (by omega) (by omega)
  have h := hr i j ht X ∅ (by rw [hc, card_empty]; omega)
  rw [project_zero_word] at h
  exact (project_lt_unit hneg).ne h

/-- Exact score retention forces every possible clean count to have a different tag. -/
theorem recover_iff {S : Finset α} (hS : S.card < Fintype.card α)
    (tag : Fin (S.card+1) → β) : Recover S tag ↔ Function.Injective tag := by
  constructor
  · intro hr i j ht
    have h₁ := recover_lt hS hr ht
    have h₂ := recover_lt hS hr ht.symm
    apply Fin.ext
    omega
  intro hin i j ht X Y hz
  have h := hin ht
  subst j
  exact project_on_layer S.card (Nat.add_left_cancel hz)

theorem alphabet_size [Fintype β] {S : Finset α} (hS : S.card < Fintype.card α)
    {tag : Fin (S.card+1) → β} (hr : Recover S tag) :
    S.card+1 ≤ Fintype.card β := by
  simpa using Fintype.card_le_of_injective tag ((recover_iff hS tag).mp hr)

#print axioms negative_character
#print axioms project_lt_unit
#print axioms project_zero_word
#print axioms recover_lt
#print axioms recover_iff
#print axioms alphabet_size

end Prism
