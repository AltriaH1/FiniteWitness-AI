import FWIEnergy

/-! Accounting in a crossed two-by-two minor. The optical proof constructs
the two matched pairs of indices and supplies the sector probabilities. -/
namespace FWI
open scoped BigOperators

theorem variational (p s z : ℝ) :
    p*s^2 - (2*z*(s*p)-z^2*p) = p*(z-s)^2 := by ring

theorem optimal_score (p dp z : ℝ) (hp : 0 < p) :
    2*z*dp-z^2*p ≤ dp^2/p := by
  apply (le_div_iff₀ hp).mpr
  linarith [sq_nonneg (z*p-dp)]

theorem offdiag_centered (h t R z s : ℝ) :
    2*z*(t+R*h)-z^2*h-(2*s*(t+R*h)-s^2*h) =
      (z-s)*(2*t+h*(2*R-z-s)) := by ring

theorem minor_loss {a b u : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : u^2 ≤ a*b) (v1 v2 : ℝ) :
    2*v1*v2*u ≤ a*v1^2+b*v2^2 := by
  have hp : 0 ≤ a*v1^2+b*v2^2 := by positivity
  have hw := mul_le_mul_of_nonneg_left h (show 0 ≤ 4*v1^2*v2^2 by positivity)
  have he : (2*v1*v2*u)^2 ≤ (a*v1^2+b*v2^2)^2 := by
    nlinarith only [hw,sq_nonneg (a*v1^2-b*v2^2)]
  nlinarith

theorem crossed {a b u w m M t r : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hm : 0 < m) (h : u^2 ≤ a*b) (ht : t^2 ≤ M^2) (hr : w^2=m*r)
    (z c : ℝ) :
    2*c*w*z*t*u ≤ m*a*z^2+c^2*M^2*r*b := by
  have hx := minor_loss (u:=u) ha hb h (m*z) (c*w*t)
  have hy := mul_le_mul_of_nonneg_left ht (show 0 ≤ b*c^2*w^2 by positivity)
  apply le_of_mul_le_mul_left _ hm
  linear_combination hx + hy + c^2*M^2*b*hr

theorem factor_range {h t R z s : ℝ} (h0 : 0 ≤ h) (hu : h ≤ 1)
    (ht : 998/1000 ≤ t) (ht' : t ≤ 501/500)
    (hr : -(1/100:ℝ) ≤ R) (hr' : R ≤ 1/100)
    (hz : -(1/100:ℝ) ≤ z) (hz' : z ≤ 202/100)
    (hs : -(1/100:ℝ) ≤ s) (hs' : s ≤ 202/100) :
    (2*t+h*(2*R-z-s))^2 ≤ (21/10:ℝ)^2 := by
  have hl := mul_le_mul_of_nonneg_left (show -(406/100:ℝ) ≤ 2*R-z-s by linarith) h0
  have hh := mul_le_mul_of_nonneg_left (show 2*R-z-s ≤ 4/100 by linarith) h0
  have l : -(21/10:ℝ) ≤ 2*t+h*(2*R-z-s) := by linarith
  have r : 2*t+h*(2*R-z-s) ≤ 21/10 := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr r)]

theorem offdiag_total {e : ℝ} (he : 0 < e) (h : e ≤ 1/2000) :
    (21/10:ℝ)^2*(e^4+8*e^5) < 9/2*e^4 := by
  nlinarith only [mul_le_mul_of_nonneg_right h (show 0 ≤ e^4 by positivity),
    show 0 < e^4 by positivity]

theorem uniform_gap {e a b c : ℝ} (he : 0 < e) (h : e ≤ 1/2000)
    (ha : a ≤ c+165*e^4+(21/10:ℝ)^2*(e^4+8*e^5))
    (hb : c+e^3/11 ≤ b) : a < b := by
  have hc : 170*e^4 < e^3/11 := by
    nlinarith only [mul_le_mul_of_nonneg_right h (show 0 ≤ e^3 by positivity),
      show 0 < e^3 by positivity]
  linarith [offdiag_total he h,show 0 < e^4 by positivity]

#print axioms variational
#print axioms optimal_score
#print axioms offdiag_centered
#print axioms minor_loss
#print axioms crossed
#print axioms factor_range
#print axioms offdiag_total
#print axioms uniform_gap

end FWI
