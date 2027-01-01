import FWFBound

/-! Completing the squares for transported qutrit contrasts.
The operator derivation of the two input bounds is in the paper. -/

namespace FWF

noncomputable def tri (a s z : ℝ) : ℝ := 2*a*s+s^2/2+(2*a-s)*z+z^2/2

theorem recenter (a b c d : ℝ) :
    2*(a*b+b*c+a*d) ≤ tri a (b+(c+d)/2) ((d-c)/2) := by
  unfold tri
  linarith only [sq_nonneg (b-c)]

theorem tri_mono (a u v z : ℝ) (a0 : 0 ≤ a)
    (hz : z ≤ u) (uv : u ≤ v) : tri a u z ≤ tri a v z := by
  have p := mul_nonneg (sub_nonneg.mpr uv)
    (show 0 ≤ 2*a+(v+u)/2-z by linarith)
  unfold tri
  linarith

theorem square_completion (a Q p z : ℝ) :
    p*(4-p)*tri a (Q-p*a) z ≤
      2*Q^2+4*(1-p)*Q*z+(4*p+2)*z^2 := by
  unfold tri
  linarith only [sq_nonneg (p*(4-p)*a-((2-p)*Q+(2+p)*z))]

theorem transport_input (a b c d Q p : ℝ)
    (a0 : 0 ≤ a) (b0 : 0 ≤ b) (c0 : 0 ≤ c)
    (pp : 0 < p) (p4 : p < 4)
    (input : p*a+b+(c+d)/2 ≤ Q) :
    p*(4-p)*(2*(a*b+b*c+a*d)) ≤
      2*Q^2+4*(1-p)*Q*((d-c)/2)+(4*p+2)*((d-c)/2)^2 := by
  have mono := tri_mono a (b+(c+d)/2) (Q-p*a) ((d-c)/2) a0
    (by linarith) (by linarith)
  exact (mul_le_mul_of_nonneg_left ((recenter a b c d).trans mono)
    (mul_nonneg pp.le (by linarith))).trans (square_completion a Q p ((d-c)/2))

theorem transport_tail (Q z t R : ℝ) (tt : 0 ≤ t) (t1 : t ≤ 1)
    (Qid : 2*Q^2=4+t^2) (R0 : 0 ≤ R) (Rid : R^2=4+t^2)
    (Z : 2*z^2 ≤ t^2) :
    2*Q^2+4*(1-(1-t/2))*Q*z+(4*(1-t/2)+2)*z^2 ≤
      4+(4-t+R)*t^2 := by
  have k : (2*Q*z)^2 ≤ (R*t)^2 := by
    have h := mul_le_mul_of_nonneg_left Z (show 0 ≤ 2*Q^2 by positivity)
    have e : 2*Q^2*t^2 = R^2*t^2 := by rw [Qid, Rid]
    linarith only [h,e]
  have h := mul_le_mul_of_nonneg_left
    (le_of_sq_le_sq k (mul_nonneg R0 tt)) tt
  linarith only [h,Qid,mul_le_mul_of_nonneg_left Z (show 0 ≤ 3-t by linarith)]

theorem transport_bound (a b c d Q t R : ℝ) (tt : 0 ≤ t) (t1 : t ≤ 1)
    (a0 : 0 ≤ a) (b0 : 0 ≤ b) (c0 : 0 ≤ c)
    (Qid : 2*Q^2=4+t^2) (R0 : 0 ≤ R) (Rid : R^2=4+t^2)
    (input : (1-t/2)*a+b+(c+d)/2 ≤ Q)
    (delta : 2*((d-c)/2)^2 ≤ t^2) :
    (3-t-t^2/4)*(2*(a*b+b*c+a*d)) ≤ 4+(4-t+R)*t^2 := by
  rw [show 3-t-t^2/4 = (1-t/2)*(4-(1-t/2)) by ring]
  exact (transport_input a b c d Q (1-t/2) a0 b0 c0
    (by linarith) (by linarith) input).trans
    (transport_tail Q _ t R tt t1 Qid R0 Rid delta)

#print axioms recenter
#print axioms tri_mono
#print axioms square_completion
#print axioms transport_input
#print axioms transport_tail
#print axioms transport_bound

end FWF
