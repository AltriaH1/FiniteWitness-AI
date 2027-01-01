import FWIEnergy

/-! Scalar certificates for a reply in the two-photon by one-photon sector. -/
namespace FWI

theorem reply_tangent (g v w d q t : ℝ) (he : g = t * (1+g*v^2)) :
    (1+v*q)*g*(1+d^2-2*d*w-v*(1-d^2)*q)-q^2 =
    g*(w-d*(1+v*q))^2 + (1+g*v^2)*(t*(1-w^2)-q^2) := by
  linear_combination (1-w^2)*he

theorem reply_equator {g v w d q t : ℝ} (he : g = t * (1+g*v^2))
    (hg : 0 ≤ g) (hr : q^2 ≤ t*(1-w^2)) (hp : 0 < 1+v*q) :
    q^2/(1+v*q) ≤ g*(1+d^2-2*d*w-v*(1-d^2)*q) := by
  apply (div_le_iff₀ hp).2
  have h₁ := mul_nonneg hg (sq_nonneg (w-d*(1+v*q)))
  have h₂ := mul_nonneg (show 0 ≤ 1+g*v^2 by positivity) (sub_nonneg.mpr hr)
  linarith only [reply_tangent g v w d q t he,h₁,h₂]

theorem reply_affine (g r z v q : ℝ) :
    g*(1+(1-2*r)^2-2*(1-2*r)*(1-2*z)-v*(1-(1-2*r)^2)*q) =
    4*g*r^2 + 4*g*(1-2*r)*z - v*4*g*r*(1-r)*q := by ring

theorem reply_variational {v q s : ℝ} (hp : 0 < 1+v*q)
    (h : ∀ x : ℝ, 2*x*q-x^2*(1+v*q) ≤ s) :
    q^2/(1+v*q) ≤ s := by
  have he : 2*(q/(1+v*q))*q-(q/(1+v*q))^2*(1+v*q) = q^2/(1+v*q) := by
    field_simp
    ring
  exact he ▸ h (q/(1+v*q))

theorem reply_det (P Q U V t y : ℝ) :
    Q*(P-U*y)*(P+U*y)-t*(1-y^2)*V^2/2*((P-U*y)+(P+U*y)) =
      y^2*Q*(P^2-U^2)+(1-y^2)*P*(P*Q-t*V^2) := by ring

theorem reply_interpolate {P Q U V t y : ℝ} (hy : y^2 ≤ 1) (hp : 0 ≤ P)
    (hq : 0 ≤ Q) (hz : U^2 ≤ P^2) (hx : t*V^2 ≤ P*Q) :
    0 ≤ Q*(P-U*y)*(P+U*y)-t*(1-y^2)*V^2/2*((P-U*y)+(P+U*y)) := by
  rw [reply_det]
  exact add_nonneg (mul_nonneg (mul_nonneg (sq_nonneg y) hq) (sub_nonneg.mpr hz))
    (mul_nonneg (mul_nonneg (sub_nonneg.mpr hy) hp) (sub_nonneg.mpr hx))

theorem reply_schur {A B Q L : ℝ} (ha : 0 < A) (hb : 0 < B)
    (h : 0 ≤ Q*A*B - L^2*(A+B)) (x y z : ℝ) :
    0 ≤ A*x^2+B*z^2+Q*y^2-2*L*y*(x+z) := by
  apply nonneg_of_mul_nonneg_left _ (mul_pos ha hb)
  have ha' := mul_nonneg ha.le (sq_nonneg (B*z-L*y))
  have hb' := mul_nonneg hb.le (sq_nonneg (A*x-L*y))
  have hc := mul_nonneg h (sq_nonneg y)
  linarith only [ha',hb',hc]

theorem reply_mixture {r p : ℝ} (hp : 3*r*p = 1) :
    (1-p)/2+p*(1-r)/2 = 1/3 ∧ p*r = 1/3 := by
  constructor <;> linarith

theorem reply_excess (s r : ℝ) :
    4*s^2*r^2+4*s^2*(1-2*r) = (2*s-2*s*r)^2 := by ring

theorem reply_threshold {v t : ℝ} (ha : 0 < 1-v^2)
    (ht : 0 < 1-v^2*t) :
    1/(1-v^2) < 4*t/(1-v^2*t) ↔ 1 < (4-3*v^2)*t := by
  rw [div_lt_div_iff₀ ha ht]
  constructor <;> intro h <;> linarith

theorem reply_window (v t : ℝ) (hv : v ≠ 0) (ht : 0 < t) :
    (4-4*v^2)*t < (4-3*v^2)*t := by
  linarith only [mul_pos (sq_pos_of_ne_zero hv) ht]

#print axioms reply_tangent
#print axioms reply_equator
#print axioms reply_affine
#print axioms reply_variational
#print axioms reply_det
#print axioms reply_interpolate
#print axioms reply_schur
#print axioms reply_mixture
#print axioms reply_excess
#print axioms reply_threshold
#print axioms reply_window

end FWI
