import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-!
Local algebra for the four-view inverse. No sampling or flow theorem is
formalized here. Coordinates in the cross-product identities are real.
-/

namespace FourViews
open Real Set

/-- Each component of the sum of mass-weighted pair moments. -/
theorem barycentric (h j k X Y T : ℝ) (hj : j ≠ 0) (hk : k ≠ 0) :
    h*j*X+h*k*Y+j*k*(X+Y+T) = j*k*((1+h/k)*X+(1+h/j)*Y+T) := by
  field_simp
  ring

/-- The derivative of the moment vanishes. U,V,S are arbitrary radial
    coefficients for the two legs and their difference. -/
theorem torque (h j k U V S L : ℝ) (hj : j ≠ 0) (hk : k ≠ 0) :
    (1+h/k)*k*(S-V) - (1+h/j)*j*(S-U)
      - (-(h+k)*V-j*S+L) + (-(h+j)*U-k*S+L) = 0 := by
  field_simp
  ring

/-- Difference of logarithmic rates, including the unknown acceleration
    of a local parameter. -/
theorem cancelClock (r R w : ℝ) : ((2*r+w)-(2*R+w))/2 = r-R := by ring

/-- Mixed pair area, one antisymmetric component. -/
theorem mixed (r R h k x y X Y dx dy dX dY : ℝ) :
    -(r*x*(R*dY+R*k*Y)-r*y*(R*dX+R*k*X))
     -(R*X*(r*dy+r*h*y)-R*Y*(r*dx+r*h*x)) =
    r*R*(-(x*dY-y*dX)-(X*dy-Y*dx)+(h-k)*(x*Y-y*X)) := by ring

theorem conic (a b r R u : ℝ) :
    (b*r^2*u)*(a*R^2*u) = (a*b)*(r*R*u)^2 := by ring

theorem readShape (b r R u : ℝ) (hr : r ≠ 0) (hR : R ≠ 0) (hu : u ≠ 0) :
    (b*r^2*u)/(r*R*u) = b*(r/R) := by
  field_simp
  ring

theorem splitRatio (K t : ℝ) (hK : K ≠ 1) (ht : t ≠ 1)
    (ha : 1+(K-1)*t ≠ 0) :
    ((1+(K-1)*t)-1)/(K/(1+(K-1)*t)-1) = (1+(K-1)*t)*t/(1-t) := by
  have e : K/(1+(K-1)*t)-1 ≠ 0 := by
    intro g
    have g' := (div_eq_iff ha).mp (sub_eq_zero.mp g)
    apply mul_ne_zero (sub_ne_zero.mpr hK) (sub_ne_zero.mpr ht)
    linarith
  apply (div_eq_div_iff e (sub_ne_zero.mpr (Ne.symm ht))).2
  field_simp
  ring

/-- The shape-acceleration Jacobian, with b,e the transverse speeds. -/
theorem shapeDet (z c b e : ℝ) :
    (2*z*b)*(2*b-2*c*e) - (-2*z*e)*(2*e-2*c*b) =
    4*z*((b-c*e)^2+(1-c^2)*e^2) := by ring

theorem shapePos (z c b e : ℝ) (hz : 0 < z) (hc : c^2 < 1) (he : b ≠ 0 ∨ e ≠ 0) :
    0 < 4*z*((b-c*e)^2+(1-c^2)*e^2) := by
  apply mul_pos (mul_pos (by norm_num) hz)
  by_cases h : e = 0
  · have hb := he.resolve_right (not_not.mpr h)
    simpa [h] using sq_pos_of_ne_zero hb
  · exact add_pos_of_nonneg_of_pos (sq_nonneg _) (mul_pos (sub_pos.mpr hc) (sq_pos_of_ne_zero h))

/-- Logarithmic scale ratios between two epochs. -/
theorem otherScales (p L M H G : ℝ) (hp : p ≠ 4)
    (he : -p*L-2*H = -p*M-2*G) (hv : 2*L+H = 2*M+G) :
    L = M ∧ H = G := by
  have a : L = M := by
    apply mul_left_cancel₀ (sub_ne_zero.mpr hp)
    linarith
  exact ⟨a, by linarith⟩

/-- A ratio of two distinct exponential slopes has at most one zero
    against a constant. -/
theorem slopeRigid (p q U V x y : ℝ) (hp : p ≠ 0) (hU : U ≠ 0) (hxy : x ≠ y)
    (h1 : U*(exp (p*x)*p) - V*(exp (q*x)*q) = 0)
    (h2 : U*(exp (p*y)*p) - V*(exp (q*y)*q) = 0) :
    p = q := by
  have E (z : ℝ) (h : U*(exp (p*z)*p) - V*(exp (q*z)*q) = 0) :
      U*p*exp ((p-q)*z) = V*q := by
    rw [sub_mul, exp_sub]
    apply mul_right_cancel₀ (exp_pos (q*z)).ne'
    rw [mul_assoc, div_mul_cancel₀ _ (exp_pos (q*z)).ne']
    linarith
  have v := mul_left_cancel₀ (mul_ne_zero hU hp) ((E x h1).trans (E y h2).symm)
  have w := exp_injective v
  apply sub_eq_zero.mp
  apply mul_right_cancel₀ (sub_ne_zero.mpr hxy)
  linarith

/-- Three distinct log lengths. A cross-multiplied ratio of inverse-power
    differences at those lengths determines the strength exponent. -/
theorem threeLengths (p q u v w : ℝ) (hp : 0 < p) (hq : 0 < q) (hu : u < v) (hv : v < w)
    (h : (exp (q*w)-exp (q*u))*(exp (p*v)-exp (p*u)) =
      (exp (p*w)-exp (p*u))*(exp (q*v)-exp (q*u))) :
    p = q := by
  let U := exp (q*w)-exp (q*u)
  let V := exp (p*w)-exp (p*u)
  have hU : U ≠ 0 := (sub_pos.mpr (exp_lt_exp.mpr (mul_lt_mul_of_pos_left (hu.trans hv) hq))).ne'
  let f : ℝ → ℝ := fun t => U*exp (p*t)-V*exp (q*t)
  let g : ℝ → ℝ := fun t => U*(exp (p*t)*p)-V*(exp (q*t)*q)
  have der (t : ℝ) : HasDerivAt f (g t) t := by
    have E (r : ℝ) : HasDerivAt (fun z : ℝ => exp (r*z)) (exp (r*t)*r) t := by
      simpa using ((hasDerivAt_id' t).const_mul r).exp
    exact ((E p).const_mul U).sub ((E q).const_mul V)
  have cont : Continuous f := continuous_iff_continuousAt.mpr (fun t => (der t).continuousAt)
  have a : f u = f v := by
    dsimp [f,U,V]
    linarith
  have b : f v = f w := by
    rw [← a]
    dsimp [f,U,V]
    ring
  obtain ⟨x, hx, h1⟩ := exists_hasDerivAt_eq_zero (f' := g) hu cont.continuousOn a (fun z _ => der z)
  obtain ⟨y, hy, h2⟩ := exists_hasDerivAt_eq_zero (f' := g) hv cont.continuousOn b (fun z _ => der z)
  exact slopeRigid p q U V x y hp.ne' hU (ne_of_lt (hx.2.trans hy.1)) h1 h2

end FourViews
