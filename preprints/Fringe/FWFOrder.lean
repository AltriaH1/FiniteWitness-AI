import FWFLog

/-! Scalar and finite-sum steps for the order-invariant statistic.
    No stationarity or independence assumption occurs in the inequalities. -/

namespace FWF

theorem tangent_log (u b : ℝ) (hu : 0 < u) (hb : 0 < b) :
    Real.log u - Real.log b ≤ (u-b) / b := by
  have h := Real.log_le_sub_one_of_pos (show 0 < u/b by positivity)
  rw [Real.log_div hu.ne' hb.ne'] at h
  calc
    _ ≤ _ := h
    _ = _ := by field_simp

theorem fractional_log (r v : ℝ) (hr : 0 ≤ r) (ht : r ≤ 1) (hv : 0 < v) :
    r * Real.log v ≤ Real.log (1-r+r*v) := by
  have hp : 0 < 1-r+r*v := by
    by_cases h : r = 0
    · simp [h]
    · exact add_pos_of_nonneg_of_pos (by linarith) (mul_pos (lt_of_le_of_ne hr (Ne.symm h)) hv)
  have a := mul_le_mul_of_nonneg_left (tangent_log v _ hv hp) hr
  have b := mul_le_mul_of_nonneg_left (tangent_log 1 _ one_pos hp) (sub_nonneg.mpr ht)
  rw [Real.log_one] at b
  have u : r * ((v-(1-r+r*v))/(1-r+r*v)) +
      (1-r) * ((1-(1-r+r*v))/(1-r+r*v)) = 0 := by
    rw [← mul_div_assoc, ← mul_div_assoc, ← add_div]
    ring
  linarith only [a,b,u]

theorem weighted_log {I : Type*} [Fintype I] (w v : I → ℝ) (b : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hv : ∀ i, 0 < v i) (hb : 0 < b)
    (mass : ∑ i, w i * (v i-b) ≤ 0) :
    ∑ i, w i * (Real.log (v i) - Real.log b) ≤ 0 := by
  calc
    _ ≤ ∑ i, w i * ((v i-b)/b) :=
      Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
        (tangent_log _ _ (hv i) hb) (hw i)
    _ = (∑ i, w i * (v i-b))/b := by simp_rw [← mul_div_assoc, div_eq_mul_inv, Finset.sum_mul]
    _ ≤ 0 := div_nonpos_of_nonpos_of_nonneg mass hb.le

theorem order_log {I : Type*} [Fintype I] (w m a : I → ℝ) (x b : ℝ)
    (hw : ∀ i, 0 ≤ w i) (ht : ∀ i, w i ≤ 1)
    (hm : ∀ i, 0 < 1+x*m i) (ha : ∀ i, 0 < 1+x*a i) (hb : 0 < 1+x*b)
    (mass : ∑ i, w i * (m i-b) = 0) :
    ∑ i, w i * (Real.log (1+x*a i) - Real.log (1+x*b)) ≤
    ∑ i, Real.log (1-w i+w i*((1+x*a i)/(1+x*m i))) := by
  have h : ∑ i, w i * ((1+x*m i)-(1+x*b)) ≤ 0 := by
    have u : ∀ i, w i * ((1+x*m i)-(1+x*b)) = x*(w i * (m i-b)) := by
      intro i
      ring
    simp_rw [u, ← Finset.mul_sum, mass, mul_zero, le_refl]
  have j := weighted_log w (fun i => 1+x*m i) (1+x*b) hw hm hb h
  calc
    _ ≤ (∑ i, Real.log (1-w i+w i*((1+x*a i)/(1+x*m i)))) +
        ∑ i, w i * (Real.log (1+x*m i)-Real.log (1+x*b)) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_le_sum fun i _ => ?_
      have k := fractional_log (w i) ((1+x*a i)/(1+x*m i)) (hw i) (ht i)
        (div_pos (ha i) (hm i))
      rw [Real.log_div (ha i).ne' (hm i).ne'] at k
      linarith only [k]
    _ ≤ _ := add_le_of_nonpos_right j

theorem mixture_log {I : Type*} [Fintype I] (q z : I → ℝ)
    (hq : ∀ i, 0 ≤ q i) (hz : ∀ i, 0 < z i)
    (one : ∑ i, q i = 1) (pos : 0 < ∑ i, z i) :
    ∑ i, q i * Real.log (if q i = 0 then 1 else z i / q i) ≤
      Real.log (∑ i, z i) := by
  let v := fun i => if q i = 0 then (1 : ℝ) else z i / q i
  have hv : ∀ i, 0 < v i := by
    intro i
    unfold v
    split
    · exact one_pos
    · rename_i hn
      exact div_pos (hz i) (lt_of_le_of_ne (hq i) (Ne.symm hn))
  have m : ∑ i, q i * v i ≤ ∑ i, z i := by
    refine Finset.sum_le_sum fun i _ => ?_
    unfold v
    split
    · rename_i h
      rw [h,zero_mul]
      exact (hz i).le
    · rename_i h
      rw [mul_div_cancel₀ _ h]
  have c : ∑ i, q i * (v i - ∑ j, z j) ≤ 0 := by
    simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, one, one_mul]
    exact sub_nonpos.mpr m
  have t := weighted_log q v _ hq hv pos c
  simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, one, one_mul] at t
  exact sub_nonpos.mp t

#print axioms tangent_log
#print axioms fractional_log
#print axioms weighted_log
#print axioms order_log
#print axioms mixture_log

end FWF
