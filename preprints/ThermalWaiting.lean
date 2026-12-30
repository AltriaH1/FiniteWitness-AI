import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Scalar and finite-sample steps in the waiting time argument.
No formalization of the optical detection model or data provenance. -/
noncomputable section
namespace Waiting
set_option maxHeartbeats 900000

variable {ι : Type*}

theorem baseProduct (s : Finset ι) (x : ι → ℝ) (hx : ∀ i ∈ s, 0 ≤ x i) :
    1 ≤ ∏ i ∈ s, (1+x i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have u := hx a (Finset.mem_insert_self a s)
    have v := ih fun i hi => hx i (Finset.mem_insert_of_mem hi)
    rw [Finset.prod_insert ha]
    linarith only [v,mul_nonneg u (le_trans zero_le_one v)]

theorem gateProduct (s : Finset ι) (x : ι → ℝ) (hx : ∀ i ∈ s, 0 ≤ x i)
    {k : ℝ} (hk : 1 ≤ k) :
    1+k*((∏ i ∈ s, (1+x i))-1) ≤ ∏ i ∈ s, (1+k*x i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have u := hx a (Finset.mem_insert_self a s)
    have v : ∀ i ∈ s, 0 ≤ x i :=
      fun i hi => hx i (Finset.mem_insert_of_mem hi)
    have w := baseProduct s x v
    rw [Finset.prod_insert ha,Finset.prod_insert ha]
    have h0 : 0 ≤ k := le_trans zero_le_one hk
    have h1 : 0 ≤ 1+k*x a := by positivity
    have h2 := mul_le_mul_of_nonneg_left (ih v) h1
    apply le_trans _ h2
    have h3 := mul_nonneg (mul_nonneg (mul_nonneg h0 (sub_nonneg.mpr hk)) u)
      (sub_nonneg.mpr w)
    linarith only [h3]

def den (k x : ℝ) := k-(k-1)*x

theorem denPos {k p : ℝ} (hk : 1 ≤ k) (hp : p ≤ 1) :
    0 < den k p := by
  unfold den
  nlinarith

/-- d is the single-gate reciprocal survival and b a lower bound
on the joint reciprocal survival. -/
theorem productToGate {p q k d b : ℝ}
    (hp : 0 ≤ p) (hq : 0 ≤ q) (h : p*d=1) (e : q*b ≤ 1)
    (hu : 1+k*(d-1) ≤ b) : q*den k p ≤ p := by
  have w := mul_le_mul_of_nonneg_left hu hq
  unfold den
  have a := mul_le_mul_of_nonneg_left (le_trans w e) hp
  linarith only [a,congrArg (fun z : ℝ => z*k*q) h]

theorem singleTangent {k r p q : ℝ} (hk : 1 ≤ k)
    (hp : p ≤ 1) (h : q*den k p ≤ p) :
    k*(1-p)*(den k r + (k-1)*(p-r)) ≤ (1-q)*(den k r)^2 := by
  apply le_of_mul_le_mul_left _ (denPos hk hp)
  have u := mul_le_mul_of_nonneg_right h (sq_nonneg (den k r))
  have v := mul_nonneg (mul_nonneg (le_trans zero_le_one hk) (sub_nonneg.mpr hp))
    (sq_nonneg ((k-1)*(p-r)))
  unfold den at *
  linarith only [u,v]

/-- An affine lower support for (1−q)/(1−p) gives a spread lower
bound whenever the weighted mean reaches the indicated comparison.
The numerator of the centered second moment is unnormalized. -/
theorem tangentSpread (s : Finset ι) (p q : ι → ℝ) {P Q r a b c : ℝ}
    (hs : ∑ i ∈ s, p i = s.card * P)
    (ht : ∑ i ∈ s, q i = s.card * Q)
    (hb : 0 < b)
    (h : ∀ i ∈ s, (1-p i)*(a+b*(p i-r)) ≤ c*(1-q i))
    (he : c*(1-Q) ≤ a*(1-P)) :
    (s.card : ℝ) * (1-P)*(P-r) ≤ ∑ i ∈ s, (p i - P)^2 := by
  have hi : ∀ i ∈ s, b*(1-P)*(P-r) ≤
      b*(p i-P)^2 + (a-b*(1+r-2*P))*(p i-P) + c*(1-q i)-a*(1-P) := by
    intro i hj
    linarith only [h i hj]
  have sum := Finset.sum_le_sum hi
  rw [Finset.sum_const,nsmul_eq_mul] at sum
  rw [Finset.sum_sub_distrib,Finset.sum_add_distrib,Finset.sum_add_distrib,
      ← Finset.mul_sum,← Finset.mul_sum,← Finset.mul_sum,
      Finset.sum_sub_distrib,Finset.sum_sub_distrib,hs,ht] at sum
  simp only [Finset.sum_const,nsmul_eq_mul] at sum
  apply le_of_mul_le_mul_left _ hb
  linarith only [sum,mul_le_mul_of_nonneg_left he (Nat.cast_nonneg (α := ℝ) s.card)]

theorem thermalSpread (s : Finset ι) (p q : ι → ℝ) {P Q k r : ℝ}
    (hs : ∑ i ∈ s, p i = s.card * P)
    (ht : ∑ i ∈ s, q i = s.card * Q)
    (hk : 1 < k) (hr : r ≤ 1) (hp : ∀ i ∈ s, p i ≤ 1)
    (h : ∀ i ∈ s, q i*den k (p i) ≤ p i)
    (he : den k r*(1-Q) ≤ k*(1-P)) :
    (s.card : ℝ) * (1-P)*(P-r) ≤ ∑ i ∈ s, (p i-P)^2 := by
  apply tangentSpread s p q (a:=k*den k r) (b:=k*(k-1)) (c:=(den k r)^2) hs ht
  · exact mul_pos (lt_trans zero_lt_one hk) (sub_pos.mpr hk)
  · intro i hi
    linarith only [singleTangent (r:=r) hk.le (hp i hi) (h i hi)]
  · linarith only [mul_le_mul_of_nonneg_left he (denPos hk.le hr).le]

#print axioms baseProduct
#print axioms gateProduct
#print axioms denPos
#print axioms productToGate
#print axioms singleTangent
#print axioms tangentSpread
#print axioms thermalSpread
end Waiting
