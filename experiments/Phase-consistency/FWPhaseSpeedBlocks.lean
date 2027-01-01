import FWPhaseSpeedEnd

/-! Polynomial identities used at the endpoints. These identities give
sums of squares of degree at most two in the individual phase variables.
The application of a Fourier-moment functional is explained in the note. -/
noncomputable section
namespace FWPhase
set_option maxHeartbeats 1500000

theorem test_transfer_squares (r s a b : ℝ) (ht : a^2+b^2=1) :
    9*((r-a)^2+(s-b)^2)-(r^2+s^2-1)^2 =
      ((r+a)*(s-b)-(s+b)*(r-a))^2+
      ((3/2)*(4-r^2-s^2)+((r-2*a)^2+(s-2*b)^2)/2)*((r-a)^2+(s-b)^2) := by
  have id : 9-((r+a)^2+(s+b)^2) =
      (3/2)*(4-r^2-s^2)+((r-2*a)^2+(s-2*b)^2)/2 := by
    linear_combination -3*ht
  rw [← id,← ht]
  ring

theorem radial_squares (u v a b x y c t : ℝ)
    (ha : a^2+b^2=1) (hc : c^2+t=1) (hm : u^2+v^2+t*(x^2+y^2)=1) :
    4*((u-c*a)^2+(v-c*b)^2)-t^2*(1-x^2-y^2)^2 =
    ((u-c*a)^2+(v-c*b)^2+2*t*(x^2+y^2+1))*((u-c*a)^2+(v-c*b)^2)+
    ((u+c*a)*(v-c*b)-(v+c*b)*(u-c*a))^2 := by
  have q : 4-((u+c*a)^2+(v+c*b)^2) =
      (u-c*a)^2+(v-c*b)^2+2*t*(x^2+y^2+1) := by
    linear_combination -2*hm-2*hc-2*c^2*ha
  have e : t*(1-x^2-y^2)=u^2+v^2-((c*a)^2+(c*b)^2) := by
    linear_combination -hm+hc+c^2*ha
  rw [← q,← mul_pow,e]
  ring

theorem transverse_squares (u v x y c t : ℝ) (hm : u^2+v^2+t*(x^2+y^2)=1)
    (h : u*y=v*x) :
    (u-c)^2+v^2-t*c^2*y^2 =
    (u^2+v^2)*((u-c)^2+v^2)+t*((u-c)*x+v*y)^2 := by
  have e : ((u-c)*y-v*x)^2=c^2*y^2 := by
    rw [show (u-c)*y-v*x= -(c*y) by linarith]
    ring
  linear_combination -((u-c)^2+v^2)*hm+t*e

theorem angular_pad (F D M δ : ℝ) (hm : M≤(951/1000)^2) (hδ : δ≤1/1000000)
    (hg : ∀ x y z : ℝ, 0 ≤ (1+δ)*(x^2+y^2)+2*F*x*y+(M+δ)*z^2+2*D*y*z) :
    angularGram (1+1/1000000) (952/1000) F D := by
  intro x y z
  have a := mul_le_mul_of_nonneg_right (show 1+δ≤1+1/1000000 by linarith)
    (add_nonneg (sq_nonneg x) (sq_nonneg y))
  have b : M+δ≤(952/1000)^2 := by linarith
  linarith only [a,mul_le_mul_of_nonneg_right b (sq_nonneg z),hg x y z]

#print axioms test_transfer_squares
#print axioms radial_squares
#print axioms transverse_squares
#print axioms angular_pad

end FWPhase
