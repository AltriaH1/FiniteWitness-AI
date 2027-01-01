import FWCountParity
import Mathlib.Tactic.Linarith

open Finset
noncomputable section
namespace Prism

variable {α : Type} [Fintype α] [DecidableEq α]

/-- Work with one entry per integer total, including the endpoints. -/
def countLaw (S : Finset α) (δ : ℝ) (k : ℕ) : ℝ :=
  (∑ X ∈ layer α k, (1 + δ * walsh S X)) / (2:ℝ) ^ Fintype.card α

omit [DecidableEq α] in
theorem sum_layers (f : Finset α → ℝ) :
    ∑ k ∈ range (Fintype.card α + 1), ∑ X ∈ layer α k, f X = ∑ X, f X := by
  have h : ∀ X ∈ (univ : Finset (Finset α)), X.card ∈ range (Fintype.card α + 1) :=
    fun X _ => mem_range.mpr (Nat.lt_succ_of_le (card_le_univ X))
  simpa only [univ_filter_card_eq, layer] using
    (sum_fiberwise_of_maps_to (g := Finset.card) h f)

omit [Fintype α] in
theorem walsh_unit (S X : Finset α) : walsh S X = 1 ∨ walsh S X = -1 := by
  rw [walsh_overlap]
  induction (X ∩ S).card with
  | zero => simp
  | succ n ih =>
    rw [pow_succ]
    rcases ih with h|h <;> simp [h]

theorem law_positive (S : Finset α) {δ : ℝ} (h₁ : -1 < δ) (h₂ : δ < 1)
    {k : ℕ} (hk : k ≤ Fintype.card α) : 0 < countLaw S δ k := by
  apply div_pos _ (by positivity)
  refine sum_pos ?_ (powersetCard_nonempty.mpr ?_)
  · intro X _
    rcases walsh_unit S X with h|h <;> rw [h] <;> linarith
  · rwa [card_univ]

theorem total_mass {S : Finset α} (hne : S ≠ ∅) (δ : ℝ) :
    ∑ k ∈ range (Fintype.card α + 1), countLaw S δ k = 1 := by
  have h0 := walsh_ortho S ∅
  have emp (X : Finset α) : walsh (∅ : Finset α) X = 1 := by
    simp [walsh_overlap]
  simp only [emp, mul_one, if_neg hne] at h0
  unfold countLaw
  simp_rw [div_eq_mul_inv]
  rw [← sum_mul, sum_layers, sum_add_distrib, ← mul_sum, h0]
  simp [Fintype.card_finset]

theorem law_projected (S : Finset α) (δ : ℝ) (k : ℕ) :
    countLaw S δ k =
    (∑ X ∈ layer α k, (1 + δ * project S.card X)) / (2:ℝ) ^ Fintype.card α := by
  unfold countLaw
  simp only [sum_add_distrib, ← mul_sum, project_fiber]

theorem law_at (S X : Finset α) (δ : ℝ) :
    countLaw S δ X.card = (Fintype.card α).choose X.card *
      (1 + δ * project S.card X) / (2:ℝ) ^ Fintype.card α := by
  rw [law_projected]
  have h (Y : Finset α) (hY : Y ∈ layer α X.card) :
      1 + δ * project S.card Y = 1 + δ * project S.card X := by
    rw [project_on_layer S.card (in_layer.mp hY)]
  rw [sum_congr rfl h, sum_const, nsmul_eq_mul, layer_size]

/-- Pearson's chi-square divergence of two laws on 0,...,N. -/
def pearson (N : ℕ) (p q : ℕ → ℝ) : ℝ :=
  ∑ k ∈ range (N+1), (p k - q k)^2 / q k

theorem pearson_term (S : Finset α) (δ : ℝ) (k : ℕ) (hk : k ≤ Fintype.card α) :
    (countLaw S δ k - countLaw S 0 k)^2 / countLaw S 0 k =
      (δ^2 / (2:ℝ) ^ Fintype.card α) *
        ∑ X ∈ layer α k, project S.card X * project S.card X := by
  obtain ⟨X, hX⟩ := powersetCard_nonempty.mpr (show k ≤ (univ : Finset α).card by
    rwa [card_univ])
  have he : X.card = k := in_layer.mp hX
  subst k
  have h (Y : Finset α) (hY : Y ∈ layer α X.card) :
      project S.card Y * project S.card Y = project S.card X * project S.card X := by
    rw [project_on_layer S.card (in_layer.mp hY)]
  rw [law_at, law_at, sum_congr rfl h, sum_const, nsmul_eq_mul, layer_size]
  have hC := choose_ne X
  field_simp
  ring

/-- Exact calibration identity for an arbitrary finite number of bits.
The support of the parity bias can be any nonempty subset. -/
theorem calibration {S : Finset α} (hne : S ≠ ∅) (δ : ℝ) :
    (∑ k ∈ range (Fintype.card α + 1), countLaw S δ k = 1) ∧
    pearson (Fintype.card α) (countLaw S δ) (countLaw S 0) =
      δ^2 / (Fintype.card α).choose S.card := by
  refine ⟨total_mass hne δ, ?_⟩
  unfold pearson
  rw [sum_congr rfl (fun k hk => pearson_term S δ k (Nat.le_of_lt_succ (mem_range.mp hk)))]
  rw [← mul_sum, sum_layers, project_gram, if_pos rfl]
  field_simp

#print axioms sum_layers
#print axioms walsh_unit
#print axioms law_positive
#print axioms total_mass
#print axioms law_projected
#print axioms law_at
#print axioms pearson_term
#print axioms calibration

end Prism
