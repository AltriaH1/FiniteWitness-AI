import Mathlib.LinearAlgebra.Matrix.Nondegenerate
import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.Topology.Instances.Matrix
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Algebra.Ring.Parity
import Mathlib.Tactic.Ring

/-!
# Sign changes and exact collisions of finite spectra

The hypotheses are a continuous real response matrix, signs of its
determinant, and strict signs of the deletion minors.  This file does not
establish the Planck formulas or compute the signs from the calibration.
-/
open Matrix Set
noncomputable section
namespace ColorCollision
set_option maxHeartbeats 1200000

variable {n : ℕ}

abbrev Square (n : ℕ) := Matrix (Fin (n+1)) (Fin (n+1)) ℝ

def minorAt (A : Square n) (i j : Fin (n+1)) : ℝ :=
  (A.submatrix i.succAbove j.succAbove).det

def red (A : Square n) (i j : Fin (n+1)) : ℝ :=
  if Even j.val then minorAt A i j else 0

def blue (A : Square n) (i j : Fin (n+1)) : ℝ :=
  if Even j.val then 0 else minorAt A i j

theorem checker (A : Square n) (i j : Fin (n+1)) :
    A.adjugate j i = (-1:ℝ)^i.val * (red A i j - blue A i j) := by
  rw [Matrix.adjugate_fin_succ_eq_det_submatrix, pow_add]
  unfold red blue minorAt
  by_cases h : Even j.val
  · simp [h,h.neg_one_pow]
  · have t : Odd j.val := Nat.not_even_iff_odd.mp h
    simp [h,t.neg_one_pow]

theorem equalReadings (A : Square n) (i : Fin (n+1)) (hz : A.det = 0) :
    A *ᵥ red A i = A *ᵥ blue A i := by
  funext k
  have eq := congrArg (fun D : Square n => D k i) (Matrix.mul_adjugate A)
  have hzero : (∑ j, A k j * A.adjugate j i) = 0 := by
    simpa [Matrix.mul_apply,hz] using eq
  rw [← sub_eq_zero]
  apply (mul_eq_zero.mp (show ((-1:ℝ)^i.val) *
    ((A *ᵥ red A i) k - (A *ᵥ blue A i) k) = 0 from by
      change (-1:ℝ)^i.val * ((∑ j, A k j * red A i j) -
        (∑ j, A k j * blue A i j)) = 0
      rw [← Finset.sum_sub_distrib, Finset.mul_sum]
      refine Eq.trans ?_ hzero
      refine Finset.sum_congr rfl (fun j _ => ?_)
      rw [checker]
      ring)).resolve_left
  exact pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero)

def Pair (A : Square n) : Prop :=
  ∃ p m : Fin (n+1) → ℝ,
    A *ᵥ p = A *ᵥ m ∧
    (∀ j, if Even j.val then 0 < p j ∧ m j = 0 else p j = 0 ∧ 0 < m j)

theorem collision (A : Square n) (i : Fin (n+1))
    (hd : A.det = 0) (hp : ∀ j, 0 < minorAt A i j) : Pair A := by
  refine ⟨red A i,blue A i,equalReadings A i hd,?_⟩
  intro j
  by_cases h : Even j.val <;> simp [red,blue,h,hp j]

theorem knownMass (A : Square n) (p m : Fin (n+1) → ℝ)
    (i : Fin (n+1)) (ha : ∀ j, A i j = 1) (h : A *ᵥ p = A *ᵥ m) :
    ∑ j, p j = ∑ j, m j := by
  have hx := congrFun h i
  simpa [Matrix.mulVec,dotProduct,ha] using hx

theorem fullRank {r : ℕ} (A : Matrix (Fin r) (Fin r) ℝ)
    (h : A.det ≠ 0) (p m : Fin r → ℝ) (e : A *ᵥ p = A *ᵥ m) :
    p = m := by
  apply sub_eq_zero.mp
  apply Matrix.eq_zero_of_mulVec_eq_zero h
  rw [Matrix.mulVec_sub,e,sub_self]

theorem twoWindows (A : ℝ → Square n) (i : Fin (n+1))
    {a b c : ℝ} (hab : a < b) (hbc : b < c)
    (hc : Continuous A)
    (ha : 0 < (A a).det) (hb : (A b).det < 0) (hd : 0 < (A c).det)
    (hp : ∀ t ∈ Icc a c, ∀ j, 0 < minorAt (A t) i j) :
    (∃ x ∈ Ioo a b, Pair (A x)) ∧ (∃ y ∈ Ioo b c, Pair (A y)) := by
  have h : Continuous (fun t => (A t).det) := hc.matrix_det
  obtain ⟨x,⟨ax,xb⟩,hx⟩ := intermediate_value_Icc' hab.le h.continuousOn
    (show (0:ℝ) ∈ Icc ((A b).det) ((A a).det) from ⟨hb.le,ha.le⟩)
  obtain ⟨y,⟨by',yc⟩,hy⟩ := intermediate_value_Icc hbc.le h.continuousOn
    (show (0:ℝ) ∈ Icc ((A b).det) ((A c).det) from ⟨hb.le,hd.le⟩)
  change (A x).det = 0 at hx
  change (A y).det = 0 at hy
  constructor
  · refine ⟨x,⟨lt_of_le_of_ne ax ?_,lt_of_le_of_ne xb ?_⟩,
      collision (A x) i hx (hp x ⟨ax,xb.trans hbc.le⟩)⟩
    · intro hxa
      subst x
      exact ha.ne' hx
    · intro hxb
      subst x
      exact hb.ne hx
  · refine ⟨y,⟨lt_of_le_of_ne by' ?_,lt_of_le_of_ne yc ?_⟩,
      collision (A y) i hy (hp y ⟨hab.le.trans by',yc⟩)⟩
    · intro hyb
      subst y
      exact hb.ne hy
    · intro hyc
      subst y
      exact hd.ne' hy

#print axioms checker
#print axioms equalReadings
#print axioms collision
#print axioms knownMass
#print axioms fullRank
#print axioms twoWindows
end ColorCollision
