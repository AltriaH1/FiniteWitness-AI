import FWIEnergy

/-! The exceptional high-visibility interval for two temporal modes.
The third and fourth moment inequality from the frame is an explicit
input. The final proof only uses scalar consequences stated here. -/
namespace FWI

theorem sphere_point (t : ℝ) (h : -1 ≤ t) :
    (1-t)*(t+2/3)^2 ≤ 1 := by
  have hp : 0 ≤ (t-4/9)^2*(t+11/9) :=
    mul_nonneg (sq_nonneg _) (by linarith)
  nlinarith

theorem sphere_P (t : ℝ) : (1-(1+t)/2)*(3*((1+t)/2)-1)^2 =
    (1+5*t+3*t^2-9*t^3)/8 := by ring

theorem sphere_xP (t : ℝ) : (1+t)/2*((1-(1+t)/2)*(3*((1+t)/2)-1)^2) =
    (1+6*t+8*t^2-6*t^3-9*t^4)/16 := by ring

theorem cubic_rem (t : ℝ) :
    t^3-(7*t+2)/9=(t-1)*(t+1/3)*(t+2/3) := by ring

theorem rem_sq (t : ℝ) (h : -1 ≤ t) (ht : t ≤ 1) :
    (t^3-(7*t+2)/9)^2 ≤ (1-(1+t)/2)*(3*((1+t)/2)-1)^2 := by
  rw [cubic_rem]
  have e : 0 ≤ (1-t)*(t+1/3)^2 := mul_nonneg (by linarith) (sq_nonneg _)
  have r := mul_le_mul_of_nonneg_right (sphere_point t h) e
  linarith only [r,e]

theorem tetra_ratio {d x : ℝ} (hd : 1 ≤ d) (hx : 0 ≤ x) (ht : x ≤ 1) :
    8*x-1 ≤ (B 3 d+A 3 d*x)/(1+d*x+x^2) := by
  have hd' : 0 < d := by linarith
  apply (le_div_iff₀ (by positivity)).mpr
  have h : 0 ≤ x*(1-x)*(15+8*x) :=
    mul_nonneg (mul_nonneg hx (by linarith)) (by positivity)
  have r : 0 ≤ (d-1)*(9*d+15+11*x-8*x^2) :=
    mul_nonneg (by linarith) (by nlinarith)
  unfold A B
  linarith only [r,h]

theorem tetra_lower {d x : ℝ} (hd : 1 ≤ d) (hx : 0 ≤ x) (ht : x ≤ 1) :
    (1-x)*(3*x-1)^2*(8*x-1) ≤ gap 3 d x := by
  unfold gap
  rw [mul_div_assoc]
  exact mul_le_mul_of_nonneg_left (tetra_ratio hd hx ht)
    (mul_nonneg (by linarith) (sq_nonneg _))

theorem tetra_central {e p xp m2 m3 m4 w : ℝ}
    (h2 : e=m2-1/3) (h3 : 8*p=1+3*m2-9*m3)
    (h4 : 16*xp=1+8*m2-6*m3-9*m4)
    (hi : m3 ≤ 1-3*m4+7*e+(9/2)*w) :
    85/2*e+p/3-27/4*w ≤ 99/2*e+8*xp-p := by linarith

theorem tetra_coercive {e p w : ℝ}
    (he : 0 ≤ e) (hp : 0 ≤ p) (hw : w^2=e*p) :
    85/2*e+p/3-27/4*w ≥ 3*e+p/30 := by
  have k := sq_nonneg (4*w-45*e)
  have c : 0 ≤ 45^2*e+4^2*p-2*45*4*w := by
    by_cases hz : e=0
    · have h0 : w=0 := by nlinarith
      rw [h0,hz]
      linarith
    apply le_of_mul_le_mul_left _ (lt_of_le_of_ne he (Ne.symm hz))
    nlinarith only [k,hw]
  linarith only [c,he,hp]

theorem tetra_large {e p xp : ℝ}
    (he : 1/36 ≤ e) (hp : p ≤ 1/2) (hx : 0 ≤ xp) :
    3*e+p/30 ≤ 99/2*e+8*xp-p := by linarith

#print axioms sphere_point
#print axioms sphere_P
#print axioms sphere_xP
#print axioms cubic_rem
#print axioms rem_sq
#print axioms tetra_ratio
#print axioms tetra_lower
#print axioms tetra_central
#print axioms tetra_coercive
#print axioms tetra_large

end FWI
