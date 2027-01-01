import FWBatchDual
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Data.Nat.Choose.Sum

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 1300000
variable {α : Type} [DecidableEq α]

/-- Number of sets of size d between B and A. -/
theorem interval_count (A B : Finset α) (d : ℕ)
    (sub : B ⊆ A) (le : B.card ≤ d) :
    (∑ U ∈ A.powerset, if B ⊆ U ∧ U.card = d then (1 : ℝ) else 0) =
      ((A.card - B.card).choose (d - B.card) : ℝ) := by
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
  have e : #(A.powerset.filter fun U => B ⊆ U ∧ U.card = d) =
      #((A \ B).powersetCard (d - B.card)) := by
    apply card_bij (fun U _ => U \ B)
    · intro U hU
      obtain ⟨u, b, s⟩ := mem_filter.mp hU
      apply mem_powersetCard.mpr
      exact ⟨sdiff_subset_sdiff (mem_powerset.mp u) (Subset.refl B),
        by rw [card_sdiff b,s]⟩
    · intro U hU V hV eq
      have eU := (mem_filter.mp hU).2.1
      have eV := (mem_filter.mp hV).2.1
      simpa only [sdiff_union_of_subset eU,sdiff_union_of_subset eV] using
        congrArg (fun C => C ∪ B) eq
    · intro V hV
      obtain ⟨v,c⟩ := mem_powersetCard.mp hV
      obtain ⟨va,vb⟩ := subset_sdiff.mp v
      refine ⟨V ∪ B, ?_, ?_⟩
      · apply mem_filter.mpr
        refine ⟨mem_powerset.mpr (union_subset va sub), subset_union_right, ?_⟩
        rw [card_union_of_disjoint vb,c]
        omega
      · change (V ∪ B) \ B = V
        ext x
        by_cases a : x ∈ B
        · have no : x ∉ V := fun h => disjoint_left.mp vb h a
          simp [a,no]
        · simp [a]
  rw [e,card_powersetCard,card_sdiff sub]

def cubeCoef (d : ℕ) (A B : Finset α) : ℝ :=
  ∑ U ∈ A.powerset, if B ⊆ U ∧ U.card ≤ d then (-1:ℝ)^(A.card + U.card) else 0

/-- Pair a set with the set obtained by toggling one free position.
Only the outermost layer can remain. -/
theorem cube_pair (d : ℕ) (A B : Finset α) (x : α) (hx : x ∈ A) (hB : x ∉ B) :
    cubeCoef d A B = (-1:ℝ)^(A.card+d) *
      ∑ U ∈ (A.erase x).powerset, if B ⊆ U ∧ U.card = d then (1:ℝ) else 0 := by
  let f := fun U : Finset α =>
    if B ⊆ U ∧ U.card ≤ d then (-1:ℝ)^(A.card + U.card) else 0
  have e := sum_powerset_insert (notMem_erase x A) f
  rw [insert_erase hx,← sum_add_distrib] at e
  change (∑ U ∈ A.powerset, f U) = _
  rw [e,mul_sum]
  apply sum_congr rfl
  intro U hU
  have hu : x ∉ U := fun h => notMem_erase x A (mem_powerset.mp hU h)
  have iff : B ⊆ insert x U ↔ B ⊆ U := by
    constructor
    · intro h a ha
      rcases mem_insert.mp (h ha) with rfl|hit
      · exact (hB ha).elim
      · exact hit
    · exact fun h => Subset.trans h (subset_insert _ _)
  dsimp only [f]
  simp only [iff,card_insert_of_notMem hu]
  by_cases sub : B ⊆ U
  · rcases lt_trichotomy U.card d with h|h|h
    · rw [if_pos ⟨sub,h.le⟩,if_pos ⟨sub,h⟩, if_neg (fun e => h.ne e.2)]
      rw [← Nat.add_assoc, pow_succ]
      ring
    · simp [h,sub]
    · simp [sub,not_le.mpr h,show ¬U.card+1≤d by omega,h.ne']
  · simp [sub]

/-- The truncated inverse has the same sign in a whole output row. -/
theorem cube_weight (A B : Finset α) (d : ℕ) (high : d < A.card) :
    cubeCoef d A B = (-1:ℝ)^(A.card+d) *
      (if B ⊆ A ∧ B.card ≤ d then
       ((A.card-B.card-1).choose (d-B.card) : ℝ) else 0) := by
  by_cases h : B ⊆ A ∧ B.card ≤ d
  · rw [if_pos h]
    have ne : ¬ A ⊆ B := fun he => by have t := card_le_card he; exact (not_le.mpr high) (le_trans t h.2)
    obtain ⟨x,hx,no⟩ := not_subset.mp ne
    have e : B ⊆ A.erase x := by
      intro i hi
      exact mem_erase.mpr ⟨by rintro rfl; exact no hi,h.1 hi⟩
    rw [cube_pair d A B x hx no, interval_count _ _ _ e h.2, card_erase_of_mem hx]
    rw [show A.card - 1 - B.card = A.card - B.card - 1 by omega]
  · rw [if_neg h,mul_zero]
    rw [cubeCoef]
    apply sum_eq_zero
    intro U hU
    exact if_neg (fun e => h ⟨Subset.trans e.1 (mem_powerset.mp hU),(card_le_card e.1).trans e.2⟩)

theorem cube_identity (A B : Finset α) :
    cubeCoef A.card A B = if A=B then 1 else 0 := by
  by_cases sub : A ⊆ B
  · by_cases e : A=B
    · subst B
      rw [if_pos rfl,cubeCoef,sum_eq_single A]
      · rw [if_pos ⟨Subset.refl _,le_rfl⟩,pow_add]
        rw [← mul_pow]
        simp
      · intro U hU ne
        exact if_neg fun p => ne (Subset.antisymm (mem_powerset.mp hU) p.1)
      · simp
    · rw [if_neg e,cubeCoef]
      apply sum_eq_zero
      intro U hU
      exact if_neg fun p => e (Subset.antisymm sub (Subset.trans p.1 (mem_powerset.mp hU)))
  · obtain ⟨x,hx,no⟩ := not_subset.mp sub
    rw [if_neg (by intro e; rw [e] at sub; exact sub (Subset.refl _)),
      cube_pair _ _ _ x hx no]
    have h : ∀ U ∈ (A.erase x).powerset, ¬(B ⊆ U ∧ U.card = A.card) := by
      intro U hU eq
      have hlt := card_le_card (mem_powerset.mp hU)
      rw [card_erase_of_mem hx] at hlt
      have pos := card_pos.mpr (show A.Nonempty from ⟨x,hx⟩)
      omega
    rw [sum_eq_zero fun U hU => if_neg (h U hU),mul_zero]

variable [Fintype α]
/-- A face with free coordinates U and zero outside U. -/
def freeFace (v : Finset α → ℝ) (U : Finset α) : ℝ :=
  ∑ B : Finset α, if B ⊆ U then v B else 0

theorem cube_interchange (v : Finset α → ℝ) (d : ℕ) (A : Finset α) :
    ∑ B : Finset α, cubeCoef d A B * v B =
      ∑ U ∈ A.powerset, if U.card ≤ d then
         (-1:ℝ)^(A.card + U.card) * freeFace v U else 0 := by
  simp only [cubeCoef,sum_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro U _
  by_cases h : U.card ≤ d
  · rw [if_pos h,freeFace,mul_sum]
    apply sum_congr rfl
    intro B _
    by_cases b : B ⊆ U <;> simp [b,h]
  · simp [h]

theorem cube_extension (v : Finset α → ℝ) (d : ℕ)
    (h : ∀ U : Finset α, d < U.card → freeFace v U = 0) (A : Finset α) :
    v A = ∑ B, cubeCoef d A B * v B := by
  have id : ∑ B : Finset α, cubeCoef A.card A B * v B = v A := by
    simp [cube_identity]
  rw [← id,cube_interchange,cube_interchange]
  apply sum_congr rfl
  intro U hu
  rw [if_pos (card_le_card (mem_powerset.mp hu))]
  by_cases u : U.card ≤ d
  · rw [if_pos u]
  · rw [if_neg u,h U (lt_of_not_ge u),mul_zero]

/-- A nonnegative matrix acting on the masses on the initial layers. -/
def cubeKernel (d : ℕ) (A B : Finset α) : ℝ :=
  if d < A.card then
    if B ⊆ A ∧ B.card ≤ d then
       ((A.card - B.card - 1).choose (d - B.card) : ℝ) else 0
  else if A = B then 1 else 0

def cubeSign (d : ℕ) (A : Finset α) : ℝ :=
  if d < A.card then (-1:ℝ)^(A.card + d) else 1

omit [Fintype α] in
theorem cube_nonnegative (d : ℕ) (A B : Finset α) : 0 ≤ cubeKernel d A B := by
  unfold cubeKernel
  split_ifs <;> positivity

omit [Fintype α] [DecidableEq α] in
theorem cube_sign (d : ℕ) (A : Finset α) : |cubeSign d A| = 1 := by
  unfold cubeSign
  split_ifs <;> simp [abs_pow]

theorem cube_row (p q a b : Finset α → ℝ) (d : ℕ)
    (low : ∀ B : Finset α, B.card ≤ d → p B-q B = a B-b B)
    (h : ∀ U : Finset α, d < U.card → freeFace (fun B => p B-q B) U = 0)
    (A : Finset α) :
    p A-q A = cubeSign d A * ∑ B, cubeKernel d A B * (a B-b B) := by
  by_cases high : d < A.card
  · refine (cube_extension (fun B => p B-q B) d h A).trans ?_
    rw [mul_sum]
    apply sum_congr rfl
    intro B _
    rw [cube_weight A B d high]
    simp only [cubeKernel,cubeSign,if_pos high]
    by_cases e : B ⊆ A ∧ B.card ≤ d
    · rw [low _ e.2,mul_assoc]
    · simp [e]
  · simpa [cubeKernel,cubeSign,high] using low A (le_of_not_gt high)

/-- Total variation bound for two laws with matching subrecords and
a positive dual test. The numerical parameters remain explicit hypotheses. -/
theorem cube_visibility (d : ℕ) (p q a b h : Finset α → ℝ) {τ : ℝ}
    (hp : ∀ A, 0 ≤ p A) (hq : ∀ A, 0 ≤ q A) (hh : ∀ A, 0 ≤ h A)
    (ha : ∀ B, 0 ≤ a B) (hb : ∀ B, 0 ≤ b B)
    (low : ∀ B : Finset α, B.card ≤ d → p B-q B = a B-b B)
    (faces : ∀ U : Finset α, d < U.card → freeFace (fun B => p B-q B) U = 0)
    (norm : ∑ A, h A * (p A + q A) = 2 * τ)
    (pay : ∑ B, ((∑ A, h A * cubeKernel d A B) + ∑ A, cubeKernel d A B) * b B <
       ∑ B, ((∑ A, h A * cubeKernel d A B) - ∑ A, cubeKernel d A B) * a B) :
    (∑ A, |p A-q A|)/2 < τ :=
  same_resolution p q h (cubeSign d) (cubeKernel d) a b hp hq hh ha hb
    (cube_nonnegative d) norm (cube_sign d) (cube_row p q a b d low faces) pay

#print axioms interval_count
#print axioms cube_pair
#print axioms cube_weight
#print axioms cube_identity
#print axioms cube_interchange
#print axioms cube_extension
#print axioms cube_nonnegative
#print axioms cube_sign
#print axioms cube_row
#print axioms cube_visibility

end FWBatch
