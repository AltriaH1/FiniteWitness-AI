/-
Scale-free midpoint tests. K is the allowed factor for the AMPLITUDE
ratio y^2/(x*z). Fold a positive initial population into each probability
profile. Sum probabilities, take the square root and finally mix amplitudes.
-/
import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
noncomputable section
namespace ThreeReadings
open Real
set_option maxHeartbeats 1500000

structure Bound (K x y z : ℝ) : Prop where
  left : 0 ≤ x
  middle : 0 ≤ y
  right : 0 ≤ z
  limit : y^2 ≤ K*x*z

variable {K L x y z u v w : ℝ}

theorem Bound.add (a : Bound K x y z) (b : Bound K u v w) (h : 0 ≤ K) :
    Bound K (x+u) (y+v) (z+w) := by
  obtain ⟨a1,a2,a3,a4⟩ := a
  obtain ⟨b1,b2,b3,b4⟩ := b
  have e : 2*y*v ≤ K*(x*w+u*z) := by
    apply le_of_sq_le_sq _ (by positivity)
    have h1 := mul_le_mul a4 b4 (sq_nonneg _) (by positivity)
    nlinarith only [h1,sq_nonneg (K*(x*w-u*z))]
  exact ⟨by positivity,by positivity,by positivity,by linarith only [a4,b4,e]⟩

theorem Bound.scale (a : Bound K x y z) (b : Bound L u v w) (h : 0 ≤ K) :
    Bound (K*L) (x*u) (y*v) (z*w) := by
  obtain ⟨a1,a2,a3,a4⟩ := a
  obtain ⟨b1,b2,b3,b4⟩ := b
  refine ⟨by positivity,by positivity,by positivity,?_⟩
  nlinarith only [mul_le_mul a4 b4 (sq_nonneg _) (by positivity)]

theorem Bound.gain (a : Bound K x y z) (b : Bound 1 u v w) (h : 0 ≤ K) :
    Bound K (x*u) (y*v) (z*w) := by simpa using a.scale b h

theorem Bound.root (a : Bound (K^2) x y z) (h : 0 ≤ K) :
    Bound K (√x) (√y) (√z) := by
  obtain ⟨a1,a2,a3,a4⟩ := a
  refine ⟨by positivity,by positivity,by positivity,?_⟩
  rw [sq_sqrt a2]
  apply le_of_sq_le_sq _ (by positivity)
  rw [mul_pow,mul_pow,sq_sqrt a1,sq_sqrt a3]
  exact a4

theorem mix {ι : Type*} (S : Finset ι) (a b c : ι → ℝ)
    (h : 0 ≤ K) (hp : ∀ i ∈ S, Bound K (a i) (b i) (c i)) :
    Bound K (∑ i ∈ S, a i) (∑ i ∈ S, b i) (∑ i ∈ S, c i) := by
  classical
  induction S using Finset.induction_on with
  | empty => simp;exact ⟨le_rfl,le_rfl,le_rfl,by simp⟩
  | @insert i S hi ih =>
    simp only [Finset.sum_insert hi]
    exact (hp i (by simp)).add (ih (fun j hj => hp j (by simp [hj]))) h

theorem compare (a : Bound K x y z) (h : 0 ≤ K)
    (hu : x ≤ u) (hv : v ≤ L*y) (hw : z ≤ w) (h0 : 0 ≤ v) :
    Bound (L^2*K) u v w := by
  obtain ⟨a1,a2,a3,a4⟩ := a
  obtain ⟨a5,a6⟩ : 0 ≤ u ∧ 0 ≤ w := ⟨a1.trans hu,a3.trans hw⟩
  have f : y^2 ≤ K*u*w := a4.trans (mul_le_mul (mul_le_mul_of_nonneg_left hu h)
    hw a3 (by positivity))
  refine ⟨a5,h0,a6,?_⟩
  nlinarith only [pow_le_pow_left₀ h0 hv 2, mul_le_mul_of_nonneg_left f (sq_nonneg L)]

theorem sandwich (a : Bound (K^2) x y z) (h : 0 ≤ K)
    (l : 0 ≤ L) (hu : x ≤ u) (hv : v ≤ L*y) (hw : z ≤ w) (h0 : 0 ≤ v) :
    Bound (L*K) (√u) (√v) (√w) := by
  apply Bound.root _ (mul_nonneg l h)
  rw [mul_pow]
  exact compare a (sq_nonneg K) hu hv hw h0

#print axioms Bound.add
#print axioms Bound.gain
#print axioms Bound.root
#print axioms mix
#print axioms sandwich
end ThreeReadings
