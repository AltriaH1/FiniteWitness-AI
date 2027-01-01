import FWDistanceNorm

open scoped Matrix Matrix.Norms.L2Operator ComplexConjugate BigOperators
open Matrix Finset
noncomputable section
namespace FWDistance
variable {I J K : Type} [Fintype I] [DecidableEq I] [Fintype J] [DecidableEq J]
  [Fintype K] [DecidableEq K]
set_option maxHeartbeats 1500000


/-- One column per label, supported on the corresponding reference fiber. -/
def frame (x : I × J → ℂ) : Matrix (I × J) I ℂ :=
  Matrix.of fun ij i => if ij.1=i then x ij else 0

def fiberSize (x : I × J → ℂ) (i : I) : ℝ :=
  Real.sqrt (∑ j : J, ‖x (i,j)‖ ^ 2)

def fiberDir (x : I × J → ℂ) (ij : I × J) : ℂ := x ij / (fiberSize x ij.1 : ℂ)

omit [Fintype I] [DecidableEq I] [DecidableEq J] in
theorem size_square (x : I × J → ℂ) (i : I) :
    (∑ j : J, conj (x (i,j)) * x (i,j)) = (fiberSize x i : ℂ)^2 := by
  unfold fiberSize
  rw [← Complex.ofReal_pow,Real.sq_sqrt (by positivity),Complex.ofReal_sum]
  simp [Complex.conj_mul']

omit [Fintype I] [DecidableEq I] [DecidableEq J] in
theorem fiber_zero {x : I × J → ℂ} {i : I} (h : fiberSize x i = 0) (j : J) :
    x (i,j) = 0 := by
  have hz : ∑ a : J, ‖x (i,a)‖^2 = 0 := by
    have q := Real.sq_sqrt (show 0≤ ∑ a : J, ‖x (i,a)‖^2 by positivity)
    change (fiberSize x i)^2 = _ at q
    rw [← q,h]
    norm_num
  have e := Finset.single_le_sum (f := fun a : J => ‖x (i,a)‖ ^ 2)
    (fun _ _ => sq_nonneg _) (mem_univ j)
  rw [hz] at e
  exact norm_eq_zero.mp (by nlinarith [norm_nonneg (x (i,j))])

omit [DecidableEq J] in
theorem frame_gram (x y : I × J → ℂ) :
    (frame x)ᴴ * frame y =
      diagonal (fun i => ∑ j : J, conj (x (i,j)) * y (i,j)) := by
  ext i k
  simp [mul_apply,Fintype.sum_prod_type,frame,mul_ite,diagonal_apply,sum_ite_irrel]
  by_cases e : i=k
  · subst k; simp
  · simp [e,Ne.symm e]

omit [DecidableEq J] in
theorem frame_le (x : I × J → ℂ)
    (h : ∀ i, ‖∑ j : J, conj (x (i,j)) * x (i,j)‖ ≤ 1) :
    ‖frame x‖ ≤ 1 := by
  have g : ‖(frame x)ᴴ * frame x‖ ≤ 1 := by
    rw [frame_gram]
    exact diag_le _ zero_le_one h
  rw [Matrix.l2_opNorm_conjTranspose_mul_self] at g
  nlinarith

omit [DecidableEq J] in
theorem normal_frame_le (x : I × J → ℂ) :
    ‖frame (fiberDir x)‖ ≤ 1 := by
  apply frame_le
  intro i
  have e : ∀ j : J, conj (fiberDir x (i,j)) * fiberDir x (i,j) =
      (conj (x (i,j)) * x (i,j)) / (fiberSize x i : ℂ)^2 := by
    intro j
    simp [fiberDir,div_mul_div_comm,pow_two]
  simp only [e, ← Finset.sum_div,size_square]
  by_cases h : fiberSize x i = 0
  · simp [h]
  · rw [div_self (pow_ne_zero _ (Complex.ofReal_ne_zero.mpr h))]
    simp

omit [Fintype J] [DecidableEq J] in
theorem frame_apply (x : I × J → ℂ) (a : I → ℂ) (i : I) (j : J) :
    ((frame x) *ᵥ a) (i,j) = x (i,j) * a i := by
  simp [Matrix.mulVec,dotProduct,frame,ite_mul]

omit [DecidableEq J] in
theorem frame_adj_apply (x y : I × J → ℂ) (i : I) :
    ((frame x)ᴴ *ᵥ y) i = ∑ j : J, conj (x (i,j)) * y (i,j) := by
  simp [Matrix.mulVec,dotProduct,frame,apply_ite (starRingEnd ℂ),ite_mul,Fintype.sum_prod_type]
  rw [Finset.sum_comm]
  simp

omit [DecidableEq J] in
theorem frame_recovers (x : I × J → ℂ) :
    (frame (fiberDir x) * (frame (fiberDir x))ᴴ) *ᵥ x = x := by
  rw [← mulVec_mulVec]
  funext ij
  obtain ⟨i,j⟩ := ij
  rw [frame_apply,frame_adj_apply]
  have e : ∀ k : J, conj (fiberDir x (i,k)) * x (i,k) =
      (conj (x (i,k)) * x (i,k)) / (fiberSize x i : ℂ) := by
    intro k
    simp [fiberDir,div_mul_eq_mul_div]
  simp only [e, ← Finset.sum_div,size_square]
  by_cases h : fiberSize x i = 0
  · simp [fiber_zero h j,h]
  · have hh := Complex.ofReal_ne_zero.mpr h
    change (x (i,j) / (fiberSize x i : ℂ)) * _ = _
    field_simp
    exact Or.inl (pow_two _)

#print axioms size_square
#print axioms fiber_zero
#print axioms frame_gram
#print axioms frame_le
#print axioms normal_frame_le
#print axioms frame_apply
#print axioms frame_adj_apply
#print axioms frame_recovers

end FWDistance
