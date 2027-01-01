import FWPhaseParityOdd

/-! Three-label rounding. In the common gauge A=a+i b, M=u+i v and
B=x+i y. The three phases are A, M+i sqrt(t) B and M-i sqrt(t) B.
The pointwise costs are linear combinations of second moments. -/
noncomputable section
namespace FWPhase
set_option maxHeartbeats 1100000

def parErr (u v c a b : ℝ) := (u-c*a)^2+(v-c*b)^2
def parRef (a b : ℝ) := (a-1)^2+b^2
def parNorm (x y : ℝ) := x^2+y^2

theorem parabola (a b c d : ℝ) :
    |a*c+b*d| ≤ 5000*(a^2+b^2)+(c^2+d^2)/20000 := by
  apply abs_le.mpr
  constructor
  · nlinarith [sq_nonneg (10000*a+c),sq_nonneg (10000*b+d)]
  · nlinarith [sq_nonneg (10000*a-c),sq_nonneg (10000*b-d)]

theorem project_real (x y : ℝ) :
    |x-signChoice x| ≤ |parNorm x y-1|+|y| := by
  unfold parNorm
  rcases le_or_gt |y| 1 with h|h
  · have z : y^2≤|y| := by nlinarith [sq_abs y,abs_nonneg y]
    refine (signChoice_err x).trans ?_
    have q := le_abs_self (x^2+y^2-1)
    have p := neg_le_abs (x^2+y^2-1)
    exact abs_le.mpr ⟨by nlinarith [sq_nonneg y],by linarith⟩
  rcases le_or_gt 1 |x| with hx|hx
  · have z : 1 ≤ x^2 := by nlinarith [sq_abs x]
    refine (signChoice_err x).trans ?_
    rw [abs_of_nonpos (by linarith : 1-x^2≤0)]
    nlinarith [le_abs_self (x^2+y^2-1),abs_nonneg y,sq_nonneg y]
  have hx' := abs_lt.mp hx
  have hh : |x-signChoice x| ≤ 1 := by
    unfold signChoice
    split
    · exact abs_le.mpr ⟨by linarith,by linarith⟩
    · exact abs_le.mpr ⟨by linarith,by linarith⟩
  linarith [abs_nonneg (x^2+y^2-1)]

theorem rad_cost (u v a b x y c t : ℝ)
    (ha : a^2+b^2=1) (hc : c^2+t=1) (ht : 0<t)
    (hu : u^2+v^2+t*(x^2+y^2)=1) :
    |parNorm x y-1| ≤ 5000*(parErr u v c a b/t^2)+1/5000 := by
  have h : parNorm x y-1 =
      (c*a-u)/t*(c*a+u)+(c*b-v)/t*(c*b+v) := by
    unfold parNorm
    field_simp
    linear_combination hu-hc-c^2*ha
  rw [h]
  refine (parabola _ _ _ _).trans ?_
  have s : ((c*a-u)/t)^2+((c*b-v)/t)^2 = parErr u v c a b/t^2 := by
    unfold parErr
    field_simp
    ring
  rw [s]
  have l : u^2+v^2≤1 := by nlinarith [mul_nonneg ht.le (sq_nonneg x),mul_nonneg ht.le (sq_nonneg y)]
  have g : (c*a)^2+(c*b)^2=c^2 := by linear_combination c^2*ha
  nlinarith only [l,g,hc,ht,sq_nonneg (c*a-u),sq_nonneg (c*b-v)]

theorem transverse_cost (u v a b x y c : ℝ)
    (hc : 1/2≤c) (ho : u*y=v*x) :
    |y| ≤ 40000*parErr u v c a b+10000*parRef a b+parNorm x y/20000 := by
  have cp : 0<c := by linarith
  have h : y=(1-u/c)*y+v/c*x := by
    field_simp
    linarith
  conv_lhs => rw [h]
  refine (parabola _ _ _ _).trans ?_
  have g : (u/c-a)^2+(v/c-b)^2=parErr u v c a b/c^2 := by
    unfold parErr
    field_simp
  have bnd : parErr u v c a b/c^2≤4*parErr u v c a b := by
    apply (div_le_iff₀ (by positivity : (0:ℝ)<c^2)).mpr
    have he : 0≤parErr u v c a b := by unfold parErr; positivity
    nlinarith only [mul_le_mul_of_nonneg_left (show (1:ℝ)≤4*c^2 by nlinarith) he]
  unfold parNorm parRef
  nlinarith only [g,bnd,sq_nonneg ((u/c-a)+(1-a)),sq_nonneg ((v/c-b)-b)]

theorem triple_rounding (u v a b x y c t : ℝ)
    (ha : a^2+b^2=1) (hc : c^2+t=1) (ht : 0<t) (cp : 1/2≤c)
    (hu : u^2+v^2+t*(x^2+y^2)=1) (ho : u*y=v*x) :
    |x-signChoice x| ≤ 5000*(parErr u v c a b/t^2)+1/5000+
      (40000*parErr u v c a b+10000*parRef a b+parNorm x y/20000) := by
  exact (project_real x y).trans (add_le_add
    (rad_cost u v a b x y c t ha hc ht hu) (transverse_cost u v a b x y c cp ho))

theorem triple_unit (u v x y s t : ℝ) (ht : 0<t) (hs : s^2=t)
    (h₁ : (u-s*y)^2+(v+s*x)^2=1) (h₂ : (u+s*y)^2+(v-s*x)^2=1) :
    u^2+v^2+t*(x^2+y^2)=1 ∧ u*y=v*x := by
  have sn : s≠0 := by intro h; rw [h] at hs; nlinarith
  constructor
  · linear_combination h₁/2+h₂/2-(x^2+y^2)*hs
  · apply mul_left_cancel₀ sn
    linear_combination h₂/4-h₁/4

#print axioms parabola
#print axioms project_real
#print axioms rad_cost
#print axioms transverse_cost
#print axioms triple_rounding
#print axioms triple_unit

end FWPhase
