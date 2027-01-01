import FWIEnergy

/-! Spin-one posterior optimization and a phase threshold. -/
namespace FWI

noncomputable def lengthSq (a z w : ℝ) :=
  (1-z)^2-w^2+2*a^2*z*(1-z+w)

theorem complete_spin (a z w : ℝ) :
    lengthSq a z w=(1-(1-a^2)*z)^2-(w-a^2*z)^2 := by
  unfold lengthSq
  ring

theorem end_spin {a z w : ℝ} (hw : w ≤ 1-z) (hz : 1 ≤ (1+a^2)*z) :
    lengthSq a z w ≤ 4*a^2*z*(1-z) := by
  have h : 0 ≤ (1-z-w)*(2*a^2*z-w-(1-z)) := mul_nonneg
    (by linarith) (by linarith)
  unfold lengthSq
  linarith only [h]

theorem low_line {a z w b : ℝ} (hz : 0 ≤ z) (ht : (1+a^2)*z ≤ 1)
    (hc : (1-a^2)^2 ≤ (2*(1-a^2)-b)*(1+a^2)) :
    lengthSq a z w ≤ 1-b*z := by
  have h1 := mul_le_mul_of_nonneg_left ht (sq_nonneg (1-a^2))
  have h2 : (1-a^2)^2*z ≤ 2*(1-a^2)-b := by
    apply le_of_mul_le_mul_left _ (show 0 < 1+a^2 by positivity)
    linarith only [h1,hc]
  rw [complete_spin]
  linarith only [mul_le_mul_of_nonneg_right h2 hz,sq_nonneg (w-a^2*z)]

theorem weak_coherence {a z w : ℝ} (ha : 0 ≤ a) (ht : a ≤ 1/2)
    (hz : 0 ≤ z) (hu : z ≤ 1) (hw : w ≤ 1-z) :
    lengthSq a z w ≤ 1-z := by
  rcases le_total ((1+a^2)*z) 1 with h|h
  · have le : a^2 ≤ 1/4 := by nlinarith
    have h1 := mul_nonneg (sq_nonneg a) (show 0 ≤ 1-3*a^2 by linarith)
    have he := low_line (w:=w) (b:=1) hz h (by linarith only [h1])
    simpa using he
  · apply (end_spin hw h).trans
    have h1 : 4*a^2*z ≤ 1 := by nlinarith [show 4*a^2 ≤ 1 by nlinarith]
    simpa using mul_le_mul_of_nonneg_right h1 (sub_nonneg.mpr hu)

theorem strong_coherence {a z w : ℝ} (hz : 0 ≤ z) (hw : w ≤ 1-z) :
    lengthSq a z w ≤ 1-4*a*(1-a)*z := by
  rcases le_total ((1+a^2)*z) 1 with h|h
  · apply low_line hz h
    linarith only [show 0 ≤ (1-a)^4 by positivity]
  · apply (end_spin hw h).trans
    linarith only [sq_nonneg (1-2*a*z)]

theorem slope_gain (a : ℝ) :
    6*((1-4*a*(1-a)/3)-2/3)=2*(2*a-1)^2 := by ring

theorem touch_point {a z : ℝ} (h : 2*a*z=1) :
    lengthSq a z (1-z)=1-4*a*(1-a)*z := by
  unfold lengthSq
  linear_combination -(2*a*z-1)*h

theorem noise_scale {k c w : ℝ} (hk : 3 ≤ k) (hw : 0 ≤ w)
    (h : c ≤ 3*w-w^2/4) : c-k*w ≤ 0 := by nlinarith

theorem frame_moment {e W m2 m3 : ℝ}
    (hr : 1-m2 ≤ 2*W-3*W^2/2) (ht : m3 ≤ 4*W^2)
    (h : e ≤ (3*(1-m2)+m3)/2) : e ≤ 3*W-W^2/4 := by linarith

#print axioms complete_spin
#print axioms end_spin
#print axioms low_line
#print axioms weak_coherence
#print axioms strong_coherence
#print axioms slope_gain
#print axioms touch_point
#print axioms noise_scale
#print axioms frame_moment

end FWI
