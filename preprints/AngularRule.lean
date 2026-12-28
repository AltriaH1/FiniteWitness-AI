import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

noncomputable section
namespace AngularRule
set_option maxHeartbeats 2000000

variable {ι : Type}
section
variable [DecidableEq ι]

/-- Once the rules have been combined as signed weights, only their
    constant moments differ. Allow repeated nodes in the list. -/
theorem polynomial_moments (I J : Finset ι) (x w : ι → ℝ) (d : ℝ)
    (h : ∀ m : ℕ, m < I.card →
      (∑ i ∈ I, w i * x i^m) = d*(0:ℝ)^m)
    (m : ℕ) (hm : m + J.card < I.card) :
    (∑ i ∈ I, w i*x i^m*(∏ j ∈ J, (x j-x i))) =
      d*(0:ℝ)^m*(∏ j ∈ J, x j) := by
  induction J using Finset.induction_on generalizing m with
  | empty =>
      simp only [Finset.card_empty, Nat.add_zero] at hm
      simp only [Finset.prod_empty, mul_one]
      exact h m hm
  | @insert a J ha ih =>
      rw [Finset.card_insert_of_notMem ha] at hm
      have h0 := ih m (by omega)
      have h1 := ih (m+1) (by omega)
      calc
        _ = x a*(∑ i ∈ I, w i*x i^m*(∏ j ∈ J, (x j-x i))) -
            ∑ i ∈ I, w i*x i^(m+1)*(∏ j ∈ J, (x j-x i)) := by
              rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
              apply Finset.sum_congr rfl
              intro i _
              rw [Finset.prod_insert ha, pow_succ]
              ring
        _ = _ := by
              rw [h0,h1,Finset.prod_insert ha,pow_succ]
              ring

/-- Evaluate the resolvent multiplied by part of the nodal polynomial. -/
theorem resolvent_step (I J : Finset ι) (x w : ι → ℝ) (d s : ℝ)
    (h : ∀ m : ℕ, m < I.card →
      (∑ i ∈ I, w i * x i^m) = d*(0:ℝ)^m)
    (hs : 0 < s) (hx : ∀ i ∈ I, 0 < x i) (hc : J.card ≤ I.card) :
    s*(∑ i ∈ I, w i/(s+x i)*(∏ j ∈ J, (x j-x i))) =
    d*(∏ j ∈ J, x j) +
      (∏ j ∈ J, (s+x j))*(s*(∑ i ∈ I, w i/(s+x i))-d) := by
  induction J using Finset.induction_on with
  | empty =>
      simp only [Finset.prod_empty, mul_one, one_mul]
      ring
  | @insert a J ha ih =>
      rw [Finset.card_insert_of_notMem ha] at hc
      have h0 := polynomial_moments I J x w d h 0 (by omega)
      simp only [pow_zero,mul_one] at h0
      have h1 := ih (by omega)
      calc
        _ = (s+x a)*(s*(∑ i ∈ I, w i/(s+x i)*(∏ j ∈ J, (x j-x i)))) -
            s*(∑ i ∈ I, w i*(∏ j ∈ J, (x j-x i))) := by
              rw [mul_left_comm (s+x a) s, ← mul_sub]
              congr 1
              rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
              apply Finset.sum_congr rfl
              intro i hi
              have dn : 0 < s+x i := add_pos hs (hx i hi)
              rw [Finset.prod_insert ha]
              field_simp
              ring
        _ = _ := by
              rw [h1,h0,Finset.prod_insert ha,Finset.prod_insert ha]
              ring

/-- A complete rational-function identity for two finite rules.
    It also holds if the node list contains repetitions. -/
theorem mixed_resolvent (I : Finset ι) (x w : ι → ℝ) (d s : ℝ)
    (h : ∀ m : ℕ, m < I.card →
      (∑ i ∈ I, w i * x i^m) = d*(0:ℝ)^m)
    (hs : 0 < s) (hx : ∀ i ∈ I, 0 < x i) :
    s*(∑ i ∈ I, w i/(s+x i)) =
      d*(1-∏ i ∈ I, x i/(s+x i)) := by
  have H := resolvent_step I I x w d s h hs hx le_rfl
  have hz : (∑ i ∈ I, w i/(s+x i)*(∏ j ∈ I, (x j-x i))) = 0 := by
    apply Finset.sum_eq_zero
    intro i hi
    rw [Finset.prod_eq_zero hi (sub_self (x i)),mul_zero]
  rw [hz,mul_zero] at H
  have hp : 0 < (∏ i ∈ I, (s+x i)) := by
    have aux : ∀ J : Finset ι, J ⊆ I → 0 < ∏ i ∈ J, (s+x i) := by
      intro J
      induction J using Finset.induction_on with
      | empty =>
          intro _
          simp
      | @insert a J ha ih =>
          intro ss
          rw [Finset.prod_insert ha]
          exact mul_pos (add_pos hs (hx a (ss (Finset.mem_insert_self a J))))
            (ih ((Finset.subset_insert a J).trans ss))
    exact aux I (Finset.Subset.refl _)
  rw [Finset.prod_div_distrib]
  field_simp
  linarith only [H]

end

/-- A difference of optimal prices, given a common interpolant represented
    by a constant and positive-degree monomials. -/
theorem mixed_value (I : Finset ι) (J : Finset ℕ) (x w f : ι → ℝ)
    (a : ℕ → ℝ) (d c : ℝ)
    (hc : (∑ i ∈ I, w i) = d)
    (h : ∀ j ∈ J, (∑ i ∈ I, w i*x i^(j+1)) = 0)
    (hf : ∀ i ∈ I, f i = c+∑ j ∈ J, a j*x i^(j+1)) :
    (∑ i ∈ I, w i*f i) = d*c := by
  calc
    _ = (∑ i ∈ I, w i)*c + ∑ j ∈ J, a j*(∑ i ∈ I, w i*x i^(j+1)) := by
      rw [Finset.sum_mul]
      simp_rw [Finset.mul_sum]
      rw [Finset.sum_comm (s:=J) (t:=I),← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i hi
      rw [hf i hi,mul_add,Finset.mul_sum]
      congr 1
      apply Finset.sum_congr rfl
      intro j _
      ring
    _ = _ := by
      rw [hc,Finset.sum_eq_zero (fun j hj => by rw [h j hj,mul_zero]),add_zero]

end AngularRule
end
#print axioms AngularRule.polynomial_moments
#print axioms AngularRule.resolvent_step
#print axioms AngularRule.mixed_resolvent
#print axioms AngularRule.mixed_value
