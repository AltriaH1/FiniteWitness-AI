import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

open Finset

noncomputable section
namespace Prism
variable {α : Type} [DecidableEq α] [Fintype α]

/-- Patterns are the subsets of bit positions carrying a one. -/
def layer (α : Type) [Fintype α] (k : ℕ) : Finset (Finset α) :=
  powersetCard k univ

omit [DecidableEq α] in
@[simp] theorem in_layer {X : Finset α} {k : ℕ} :
    X ∈ layer α k ↔ X.card = k := by
  simp [layer]

@[simp] theorem layer_size (α : Type) [Fintype α] (k : ℕ) :
    (layer α k).card = (Fintype.card α).choose k := by
  simp [layer]

theorem relabel {S T : Finset α} (he : S.card = T.card) :
    ∃ e : Equiv.Perm α, S.map e.toEmbedding = T := by
  have h : Fintype.card {a // a ∈ S} = Fintype.card {a // a ∈ T} := by
    simpa only [Fintype.card_coe] using he
  let e₁ := Fintype.equivOfCardEq h
  let e₂ : {a // a ∉ S} ≃ {a // a ∉ T} := Fintype.equivOfCardEq (by
    rw [Fintype.card_subtype_compl (· ∈ S), Fintype.card_subtype_compl (· ∈ T), h])
  let e := Equiv.subtypeCongr (p := (· ∈ S)) (q := (· ∈ T)) e₁ e₂
  refine ⟨e, eq_of_subset_of_card_le ?_ (by rw [card_map, he])⟩
  intro a ha
  obtain ⟨x, hx, rfl⟩ := mem_map.mp ha
  have ex : e x = (e₁ ⟨x,hx⟩ : α) := by
    simp [e, Equiv.subtypeCongr, Equiv.sumCompl, hx]
  change e x ∈ T
  rw [ex]
  exact (e₁ ⟨x,hx⟩).property

def signAt (S : Finset α) (i : α) : ℝ := if i ∈ S then -1 else 1

def walsh (S X : Finset α) : ℝ := ∏ i ∈ X, signAt S i

omit [Fintype α] in
theorem walsh_overlap (S X : Finset α) : walsh S X = (-1:ℝ) ^ (X ∩ S).card := by
  unfold walsh signAt
  rw [prod_ite, filter_mem_eq_inter]
  simp

omit [Fintype α] in
theorem walsh_swap (S X : Finset α) : walsh S X = walsh X S := by
  rw [walsh_overlap, walsh_overlap, inter_comm]

omit [Fintype α] in
theorem walsh_map (e : Equiv.Perm α) (S X : Finset α) :
    walsh (S.map e.toEmbedding) (X.map e.toEmbedding) = walsh S X := by
  rw [walsh_overlap, ← map_inter, card_map, walsh_overlap]

/-- The raw Walsh basis has identity Gram matrix under the uniform measure. -/
theorem walsh_ortho (S T : Finset α) :
    ∑ X : Finset α, walsh S X * walsh T X =
      if S = T then (2:ℝ) ^ Fintype.card α else 0 := by
  unfold walsh
  simp_rw [← prod_mul_distrib]
  rw [← powerset_univ, ← prod_add_one]
  by_cases h : S = T
  · subst T
    have hd (i : α) : signAt S i * signAt S i + 1 = 2 := by
      by_cases hi : i ∈ S <;> simp [hi, signAt] <;> ring
    simp [hd]
  rw [if_neg h]
  have hn : ∃ i, ¬ (i ∈ S ↔ i ∈ T) := by
    by_contra! hh
    exact h (Finset.ext hh)
  obtain ⟨i, hi⟩ := hn
  apply prod_eq_zero (mem_univ i)
  by_cases hs : i ∈ S
  · have ht : i ∉ T := fun ht => hi (iff_of_true hs ht)
    simp [signAt, hs, ht]
  · have ht : i ∈ T := by
      by_contra he
      exact hi (iff_of_false hs he)
    simp [signAt, hs, ht]

/-- Summing a Walsh character over an observed weight depends only on its degree. -/
theorem layer_same {S T : Finset α} (he : S.card = T.card) (k : ℕ) :
    ∑ X ∈ layer α k, walsh S X = ∑ X ∈ layer α k, walsh T X := by
  obtain ⟨e, rfl⟩ := relabel he
  refine sum_bij' (fun X _ => X.map e.toEmbedding) (fun Y _ => Y.map e.symm.toEmbedding) ?_ ?_ ?_ ?_ ?_
  · intro X hx
    simpa using hx
  · intro Y hy
    simpa using hy
  · intro X _
    ext a
    simp only [mem_map_equiv, Equiv.symm_symm, Equiv.symm_apply_apply]
  · intro Y _
    ext a
    simp only [mem_map_equiv, Equiv.symm_symm, Equiv.apply_symm_apply]
  · intro X _
    exact (walsh_map e S X).symm


/-- Unnormalized symmetric sum of characters. -/
def symSum (j : ℕ) (X : Finset α) : ℝ := ∑ S ∈ layer α j, walsh S X

/-- Average over the orbit of a degree-j Walsh character. -/
def project (j : ℕ) (X : Finset α) : ℝ :=
  symSum j X / ((Fintype.card α).choose j : ℝ)

theorem project_on_layer (j : ℕ) {X Y : Finset α} (h : X.card = Y.card) :
    project j X = project j Y := by
  unfold project symSum
  simp_rw [walsh_swap _ X, walsh_swap _ Y]
  rw [layer_same h]

omit [DecidableEq α] in
theorem choose_ne (S : Finset α) :
    ((Fintype.card α).choose S.card : ℝ) ≠ 0 := by
  have h := Nat.choose_pos (card_le_univ S)
  exact ne_of_gt (Nat.cast_pos.mpr h)

/-- Exact conditional expectation on each count, expressed without null events. -/
theorem project_fiber (S : Finset α) (k : ℕ) :
    ∑ X ∈ layer α k, project S.card X = ∑ X ∈ layer α k, walsh S X := by
  unfold project symSum
  simp_rw [div_eq_mul_inv]
  rw [← sum_mul, sum_comm]
  have eq : ∑ T ∈ layer α S.card, ∑ X ∈ layer α k, walsh T X =
      ∑ _T ∈ layer α S.card, ∑ X ∈ layer α k, walsh S X := by
    exact sum_congr rfl (fun _ hT => layer_same (in_layer.mp hT) k)
  rw [eq, sum_const, nsmul_eq_mul, layer_size]
  have h := choose_ne S
  field_simp

theorem sum_gram (j k : ℕ) :
    ∑ X : Finset α, symSum j X * symSum k X =
      if j = k then ((Fintype.card α).choose j : ℝ) * 2 ^ Fintype.card α else 0 := by
  unfold symSum
  simp_rw [sum_mul, mul_sum]
  rw [sum_comm]
  conv_lhs =>
    arg 2
    ext S
    rw [sum_comm]
  simp_rw [walsh_ortho]
  by_cases h : j = k
  · subst k
    rw [if_pos rfl]
    have hs (S : Finset α) (hS : S ∈ layer α j) :
        ∑ T ∈ layer α j, (if S = T then (2:ℝ) ^ Fintype.card α else 0) =
          2 ^ Fintype.card α := by simp [in_layer.mp hS]
    rw [sum_congr rfl hs, sum_const, nsmul_eq_mul, layer_size]
  rw [if_neg h]
  apply sum_eq_zero
  intro S hS
  apply sum_eq_zero
  intro T hT
  exact if_neg (fun he => h ((in_layer.mp hS).symm.trans
    ((congrArg card he).trans (in_layer.mp hT))))

/-- Gram matrix for the count projections, valid also for empty layers. -/
theorem project_gram (j k : ℕ) :
    ∑ X : Finset α, project j X * project k X =
      if j = k then (2:ℝ) ^ Fintype.card α / (Fintype.card α).choose j else 0 := by
  unfold project
  simp_rw [div_mul_div_comm, div_eq_mul_inv]
  rw [← sum_mul, sum_gram]
  split
  · subst k
    rw [mul_inv, ← mul_assoc]
    by_cases h : ((Fintype.card α).choose j : ℝ) = 0
    · simp [h]
    field_simp
  · exact zero_mul _

#print axioms in_layer
#print axioms layer_size
#print axioms relabel
#print axioms walsh_overlap
#print axioms walsh_swap
#print axioms walsh_map
#print axioms walsh_ortho
#print axioms layer_same
#print axioms project_on_layer
#print axioms choose_ne
#print axioms project_fiber
#print axioms sum_gram
#print axioms project_gram

end Prism
