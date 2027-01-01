import FWBatchCube

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 1500000

def rowUnit (d j i : ℕ) : ℝ :=
  if d < i then
    if j ≤ d then ((i-j-1).choose (d-j) : ℝ) else 0
  else if i=j then 1 else 0

def rowCharge (n d : ℕ) (h : ℕ → ℝ) (j : ℕ) : ℝ :=
  ∑ i ∈ range (n+1), if j ≤ i then
    h i * rowUnit d j i * ((n-j).choose (i-j) : ℝ) else 0

variable {α : Type} [DecidableEq α] [Fintype α]

def layerMass (p : Finset α → ℝ) (j : ℕ) :=
  ∑ A : Finset α with A.card = j, p A

/- An initial word can contribute only to supersets of itself. -/
omit [Fintype α] in
theorem row_by_size (d : ℕ) (A B : Finset α) :
    cubeKernel d A B =
      if B ⊆ A then rowUnit d B.card A.card else 0 := by
  by_cases h : B ⊆ A
  · have h' : A.card = B.card ↔ A=B := by
      constructor
      · exact fun eq => (eq_of_subset_of_card_le h eq.le).symm
      · exact fun e => by rw [e]
    simp [cubeKernel,rowUnit,h,h']
  · have h' : A ≠ B := fun e => h (by rw [e])
    simp [cubeKernel,h,h']

omit [DecidableEq α] in
/- Direct passage from a sum over subsets to a sum over input sizes. -/
theorem split_layers (w : Finset α → ℝ) :
    ∑ A, w A = ∑ i ∈ range (Fintype.card α + 1), layerMass w i := by
  symm
  exact sum_fiberwise_of_maps_to (g:=fun A : Finset α => A.card)
    (fun i _ => mem_range.mpr (Nat.lt_succ_of_le (card_le_univ i))) w

/-- The cost for an individual column depends only on the initial weight. -/
theorem charge_by_layer (d : ℕ) (h : ℕ → ℝ) (B : Finset α) :
    ∑ A : Finset α, h A.card * cubeKernel d A B =
      rowCharge (Fintype.card α) d h B.card := by
  rw [split_layers,rowCharge]
  apply sum_congr rfl
  intro i _
  rw [layerMass,sum_filter]
  by_cases hh : B.card ≤ i
  · have e := interval_count (univ : Finset α) B i (subset_univ B) hh
    rw [powerset_univ,card_univ] at e
    rw [if_pos hh,← e,mul_sum]
    apply sum_congr rfl
    intro A _
    by_cases u : A.card = i <;> by_cases v : B ⊆ A <;>
      simp [row_by_size,u,v]
  · rw [if_neg hh]
    apply sum_eq_zero
    intro A _
    by_cases u : A.card = i
    · have v : ¬ B ⊆ A := fun e => hh (u ▸ card_le_card e)
      simp [row_by_size,u,v]
    · simp [u]

def earlyWord (d : ℕ) (p : Finset α → ℝ) (A : Finset α) :=
  if 1 ≤ A.card ∧ A.card ≤ d then p A else 0

omit [DecidableEq α] in
theorem early_sum (d : ℕ) (p : Finset α → ℝ) (v : ℕ → ℝ) :
    ∑ A, v A.card * earlyWord d p A =
      ∑ j ∈ Icc 1 d, v j * layerMass p j := by
  classical
  simp only [layerMass,mul_sum,sum_filter]
  rw [sum_comm (s:=Icc 1 d)]
  apply sum_congr rfl
  intro A _
  unfold earlyWord
  by_cases h : 1 ≤ A.card ∧ A.card ≤ d
  · rw [if_pos h,sum_eq_single_of_mem A.card (mem_Icc.mpr h)]
    · simp
    · intro j _ ne
      simp [Ne.symm ne]
  · rw [if_neg h,mul_zero]
    symm
    apply sum_eq_zero
    intro j hj
    have ne : A.card ≠ j := fun e => h (e.symm ▸ mem_Icc.mp hj)
    simp [ne]

/-- A supply concentrated on the first two sites pays for all
debits, using the given nonnegative credit and debit table. -/
theorem price_comparison (a b u v cap : ℕ → ℝ) {d : ℕ} {r β : ℝ}
    (hd : 2 ≤ d) (hr : 0 < r) (ha : ∀ j, 0 ≤ a j)
    (supply : β * r ≤ a 1 + a 2)
    (upper : ∀ j ∈ Icc 1 d, b j ≤ cap j * r)
    (hu : ∀ j ∈ Icc 1 d, 0 ≤ u j) (hv : ∀ j ∈ Icc 1 d, 0 ≤ v j)
    (test : ∑ j ∈ Icc 1 d, v j * cap j < β * min (u 1) (u 2)) :
    ∑ j ∈ Icc 1 d, v j * b j < ∑ j ∈ Icc 1 d, u j * a j := by
  have h1 : 1 ∈ Icc 1 d := mem_Icc.mpr ⟨le_rfl, by omega⟩
  have h2 : 2 ∈ Icc 1 d := mem_Icc.mpr ⟨by decide,hd⟩
  have h0 := le_min (hu _ h1) (hu _ h2)
  calc
    _ ≤ ∑ j ∈ Icc 1 d, v j * (cap j * r) :=
        sum_le_sum fun j hj => mul_le_mul_of_nonneg_left (upper j hj) (hv j hj)
    _ = (∑ j ∈ Icc 1 d, v j * cap j)*r := by simp_rw [← mul_assoc, sum_mul]
    _ < β * min (u 1) (u 2) * r := mul_lt_mul_of_pos_right test hr
    _ = min (u 1) (u 2) * (β*r) := by ring
    _ ≤ min (u 1) (u 2) * (a 1+a 2) := mul_le_mul_of_nonneg_left supply h0
    _ ≤ u 1*a 1+u 2*a 2 := by
        rw [mul_add]
        exact add_le_add (mul_le_mul_of_nonneg_right (min_le_left _ _) (ha _))
          (mul_le_mul_of_nonneg_right (min_le_right _ _) (ha _))
    _ = ∑ j ∈ ({1,2} : Finset ℕ), u j * a j := by simp
    _ ≤ _ := by
        apply sum_le_sum_of_subset_of_nonneg
        · intro j hj
          simp at hj
          rcases hj with rfl|rfl
          · exact h1
          · exact h2
        · exact fun j h _ => mul_nonneg (hu j h) (ha j)

def chargeDiff (n d : ℕ) (h : ℕ → ℝ) (j : ℕ) :=
    rowCharge n d h j - rowCharge n d (fun _ => 1) j

def chargePlus (n d : ℕ) (h : ℕ → ℝ) (j : ℕ) :=
    rowCharge n d h j + rowCharge n d (fun _ => 1) j

theorem layered_visibility (d : ℕ) (p q : Finset α → ℝ) (h cap : ℕ → ℝ)
    {β τ : ℝ} (hd : 2 ≤ d) (hp : ∀ A, 0 ≤ p A) (hq : ∀ A, 0 ≤ q A)
    (hh : ∀ i, 0 ≤ h i) (top : 0 < p ∅) (same : p ∅ = q ∅)
    (faces : ∀ U : Finset α, d < U.card → freeFace (fun B => p B-q B) U = 0)
    (norm : ∑ A, h A.card * (p A + q A) = 2 * τ)
    (supply : β * p ∅ ≤ layerMass p 1 + layerMass p 2)
    (upper : ∀ j ∈ Icc 1 d, layerMass q j ≤ cap j * p ∅)
    (hu : ∀ j ∈ Icc 1 d, 0 ≤ chargeDiff (Fintype.card α) d h j)
    (hv : ∀ j ∈ Icc 1 d, 0 ≤ chargePlus (Fintype.card α) d h j)
    (test : ∑ j ∈ Icc 1 d, chargePlus (Fintype.card α) d h j * cap j <
      β * min (chargeDiff (Fintype.card α) d h 1) (chargeDiff (Fintype.card α) d h 2)) :
    (∑ A, |p A-q A|)/2 < τ := by
  have ha : ∀ j, 0 ≤ layerMass p j := fun j => sum_nonneg (fun i _ => hp i)
  have test' := price_comparison _ _ _ _ _ hd top ha supply upper hu hv test
  refine cube_visibility d p q (earlyWord d p) (earlyWord d q)
    (fun A => h A.card) hp hq (fun A => hh _) ?_ ?_ ?_ faces norm ?_
  · intro B
    unfold earlyWord
    split
    · exact hp _
    · exact le_rfl
  · intro B
    unfold earlyWord
    split
    · exact hq _
    · exact le_rfl
  · intro B le
    by_cases eb : B = ∅
    · subst B
      simp [earlyWord,same]
    · have hz : 1 ≤ B.card := card_pos.mpr (nonempty_iff_ne_empty.mpr eb)
      simp [earlyWord,hz,le]
  · have ident (B : Finset α) : ∑ A, cubeKernel d A B =
        rowCharge (Fintype.card α) d (fun _ => 1) B.card := by
      simpa using charge_by_layer d (fun _ => 1) B
    simp_rw [charge_by_layer d h,ident]
    rw [← early_sum d q (chargePlus (Fintype.card α) d h),
      ← early_sum d p (chargeDiff (Fintype.card α) d h)] at test'
    exact test'

#print axioms row_by_size
#print axioms split_layers
#print axioms charge_by_layer
#print axioms early_sum
#print axioms price_comparison
#print axioms layered_visibility

end FWBatch
