import FWDistanceFrame
import FWDistanceProjection

open scoped Matrix Matrix.Norms.L2Operator ComplexConjugate BigOperators
open Matrix Finset
noncomputable section
namespace FWDistance
variable {I J K : Type} [Fintype I] [DecidableEq I] [Fintype J] [DecidableEq J]
  [Fintype K] [DecidableEq K]
set_option maxHeartbeats 1500000


def lifted (H : Mat I) (X : Mat (I × J)) : Mat (I × J) :=
  Matrix.of fun u v => H u.1 v.1 * X u v

omit [DecidableEq J] in
theorem frame_restrict (H : Mat I) (X : Mat (I × J)) (x y : I × J → ℂ) :
    (frame x)ᴴ * lifted H X * frame y =
      schur H ((frame x)ᴴ * X * frame y) := by
  ext i j
  simp only [Matrix.mul_apply,schur,Matrix.of_apply,conjTranspose_apply,
    Finset.mul_sum,Finset.sum_mul]
  apply sum_congr rfl
  intro b _
  apply sum_congr rfl
  intro a _
  by_cases ai : a.1=i <;> by_cases bj : b.1=j <;>
    simp [frame,lifted,ai,bj]
  ring

omit [DecidableEq I] in
theorem norm_left {A : Matrix I J ℂ} (h : ‖A‖ ≤ 1) (B : Matrix J K ℂ) :
    ‖A * B‖ ≤ ‖B‖ := (l2_opNorm_mul A B).trans (mul_le_of_le_one_left (norm_nonneg _) h)

omit [DecidableEq I] in
theorem norm_right {B : Matrix J K ℂ} (h : ‖B‖ ≤ 1) (A : Matrix I J ℂ) :
    ‖A * B‖ ≤ ‖A‖ := (l2_opNorm_mul A B).trans (mul_le_of_le_one_right (norm_nonneg _) h)

theorem frame_norm {Z : Mat (I × J)} {t : ℝ} (ht : 0≤t) (h :
    ∀ x y : I × J → ℂ, ‖(frame (fiberDir x))ᴴ * Z * frame (fiberDir y)‖ ≤ t) :
    ‖Z‖ ≤ t := by
  rw [Matrix.cstar_norm_def]
  apply ContinuousLinearMap.opNorm_le_bound _ ht
  intro v
  let y := WithLp.ofLp v
  let x := Z *ᵥ y
  let P := frame (fiberDir x)
  let Q := frame (fiberDir y)
  let U := P * (Pᴴ * Z * Q) * Qᴴ
  have hu : ‖U‖ ≤ t := by
    have hq : ‖Qᴴ‖ ≤ 1 := by rw [l2_opNorm_conjTranspose]; exact normal_frame_le y
    exact (norm_right hq _).trans ((norm_left (normal_frame_le x) _).trans (h x y))
  have hu' : U *ᵥ y = Z *ᵥ y := by
    have e : U = (P * Pᴴ) * Z * (Q * Qᴴ) := by simp only [U,Matrix.mul_assoc]
    rw [e,← mulVec_mulVec,show (Q * Qᴴ) *ᵥ y = y from frame_recovers y,
      ← mulVec_mulVec]
    exact frame_recovers x
  have hv : (Matrix.toEuclideanCLM (𝕜 := ℂ) (n := I × J)) Z v =
      (Matrix.toEuclideanCLM (𝕜 := ℂ) (n := I × J)) U v := by
    apply (EuclideanSpace.equiv (I × J) ℂ).injective
    change WithLp.ofLp ((Matrix.toEuclideanCLM (𝕜 := ℂ) (n := I × J)) Z v) =
      WithLp.ofLp ((Matrix.toEuclideanCLM (𝕜 := ℂ) (n := I × J)) U v)
    rw [ofLp_toEuclideanCLM,ofLp_toEuclideanCLM]
    exact hu'.symm
  rw [hv]
  rw [Matrix.cstar_norm_def] at hu
  exact (((Matrix.toEuclideanCLM (𝕜 := ℂ) (n := I × J)) U).le_opNorm v).trans
    (mul_le_mul_of_nonneg_right hu (norm_nonneg _))

theorem schur_cb {H : Mat I} {t : ℝ}
    (h : ∀ M : Mat I, ‖M‖ ≤ 1 → ‖schur H M‖ ≤ t)
    (X : Mat (I × J)) (hx : ‖X‖ ≤ 1) : ‖lifted H X‖ ≤ t := by
  apply frame_norm ((norm_nonneg _).trans (h 0 (by simp)))
  intro x y
  rw [frame_restrict]
  apply h
  have hp : ‖(frame (fiberDir x))ᴴ‖ ≤ 1 := by
    rw [l2_opNorm_conjTranspose]; exact normal_frame_le x
  exact (norm_right (normal_frame_le y) _).trans ((norm_left hp X).trans hx)

/-- Even after an arbitrary finite amplification, extracting a hollow
Schur symbol costs at most 3/2 for maps killing the diagonal of the identity. -/
theorem hollow_cb_bound {A : Coeff I} {t : ℝ} (h : bound A t)
    (kill : ∀ i, ∑ k, A i i k k = 0)
    (X : Mat (I × J)) (hx : ‖X‖ ≤ 1) :
    ‖lifted (hollow (symb A)) X‖ ≤ 3/2 * t := by
  exact schur_cb (hollow_bound h kill) X hx

#print axioms frame_restrict
#print axioms norm_left
#print axioms norm_right
#print axioms frame_norm
#print axioms schur_cb
#print axioms hollow_cb_bound

end FWDistance
