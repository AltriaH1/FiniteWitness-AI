import FWDistanceNorm

open scoped Matrix Matrix.Norms.L2Operator ComplexConjugate BigOperators
open Matrix Finset
noncomputable section
namespace FWDistance
variable {I J K : Type} [Fintype I] [DecidableEq I] [Fintype J] [DecidableEq J]
  [Fintype K] [DecidableEq K]
set_option maxHeartbeats 1500000

def mask (S : Finset I) (i j : I) : ℂ :=
  if i=j ∨ (i∉S ∧ j∉S) then 1 else 0

def masked (A : Coeff I) (S T : Finset I) : Coeff I :=
  fun i j k l => mask S i k * mask T j l * A i j k l

omit [Fintype I] in
theorem mask_add (S : Finset I) (a i j : I) :
    mask (insert a S) i j = ((1 + sign a i * sign a j) / 2) * mask S i j := by
  by_cases hi : i = a
  · subst i
    by_cases hj : j = a
    · subst j; simp [mask,sign]
    · simp [mask,sign,hj,Ne.symm hj]
  · by_cases hj : j = a
    · subst j; simp [mask,sign,hi]
    · simp [mask,sign,hi,hj, show (1 + (1:ℂ))/2 = 1 by norm_num]

theorem double_bound {U V W : Mat I} {t : ℝ} (a : ‖U‖ ≤ t) (b : ‖V‖ ≤ t)
    (h : (2:ℂ) • W = U + V) : ‖W‖ ≤ t := by
  have e := norm_add_le U V
  rw [← h,norm_smul] at e
  norm_num at e
  linarith

theorem left_step {A : Coeff I} {t : ℝ} {S T : Finset I} (a : I)
    (h : bound (masked A S T) t) : bound (masked A (insert a S) T) t := by
  intro X hx
  let D := diagonal (sign a)
  have hd : ‖D‖ ≤ 1 := reflection_le a
  have mul (Y : Mat I) : ‖D * Y‖ ≤ ‖Y‖ := by
    exact (norm_mul_le D Y).trans ((mul_le_of_le_one_left (norm_nonneg _) hd))
  refine double_bound (h X hx) ((mul _).trans (h _ ((mul X).trans hx))) ?_
  ext i j
  simp only [D, Matrix.smul_apply, smul_eq_mul, Matrix.add_apply, diagonal_mul,
    act, of_apply, masked, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro k _
  apply sum_congr rfl
  intro l _
  rw [mask_add]
  ring

theorem right_step {A : Coeff I} {t : ℝ} {S T : Finset I} (a : I)
    (h : bound (masked A S T) t) : bound (masked A S (insert a T)) t := by
  intro X hx
  let D := diagonal (sign a)
  have hd : ‖D‖ ≤ 1 := reflection_le a
  have mul (Y : Mat I) : ‖Y * D‖ ≤ ‖Y‖ := by
    exact (norm_mul_le Y D).trans ((mul_le_of_le_one_right (norm_nonneg _) hd))
  refine double_bound (h X hx) ((mul _).trans (h _ ((mul X).trans hx))) ?_
  ext i j
  simp only [D, Matrix.smul_apply, smul_eq_mul, Matrix.add_apply, mul_diagonal,
    act, of_apply, masked, mul_sum, sum_mul, ← sum_add_distrib]
  apply sum_congr rfl
  intro k _
  apply sum_congr rfl
  intro l _
  rw [mask_add]
  ring

theorem masked_bound {A : Coeff I} {t : ℝ} (h : bound A t) (S T : Finset I) :
    bound (masked A S T) t := by
  induction T using Finset.induction_on with
  | empty =>
    induction S using Finset.induction_on with
    | empty =>
      have e : masked A ∅ ∅ = A := by
        funext i j k l
        simp [masked,mask]
      rw [e]
      exact h
    | @insert a S _ ih => exact left_step a ih
  | @insert a T _ ih => exact right_step a ih

theorem full_mask (A : Coeff I) (X : Mat I) :
    act (masked A univ univ) X = schur (symb A) X := by
  ext i j
  simp [act,masked,mask,schur,symb,ite_mul]

theorem symbol_bound {A : Coeff I} {t : ℝ} (h : bound A t)
    (X : Mat I) (hx : ‖X‖ ≤ 1) : ‖schur (symb A) X‖ ≤ t := by
  rw [← full_mask]
  exact masked_bound h _ _ X hx

theorem hollow_bound {A : Coeff I} {t : ℝ} (h : bound A t)
    (kill : ∀ i, ∑ k, A i i k k = 0)
    (X : Mat I) (hx : ‖X‖ ≤ 1) :
    ‖schur (hollow (symb A)) X‖ ≤ 3/2 * t := by
  let d := fun i => A i i i i * X i i
  have hd : ‖diagonal d‖ ≤ t/2 := by
    apply diag_le _ (div_nonneg (bound_nonneg h) (by norm_num))
    intro i
    exact (norm_mul_le _ _).trans
      ((mul_le_of_le_one_right (norm_nonneg _) ((entry_le X i i).trans hx)).trans
        (diag_loss h kill i))
  have e : schur (hollow (symb A)) X = schur (symb A) X - diagonal d := by
    ext i j
    by_cases hij : i=j
    · subst j; simp [hollow,schur,symb,d]
    · simp [hollow,schur,symb,d,hij]
  rw [e]
  exact (norm_sub_le _ _).trans (by linarith [symbol_bound h X hx])

#print axioms mask_add
#print axioms double_bound
#print axioms left_step
#print axioms right_step
#print axioms masked_bound
#print axioms full_mask
#print axioms symbol_bound
#print axioms hollow_bound

end FWDistance
