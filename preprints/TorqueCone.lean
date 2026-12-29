import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-!
Pointwise identities for the short torque proof. A dot in the accompanying
text means physical differentiation. Here derivatives enter as named scalars.
The analytic continuation and dimension arguments are outside this file.
-/
namespace TorqueCone

/-- One coordinate of the identity for W applied to the second cone.
    The two equalities implement y' - w x' = g x + d y. -/
theorem coneImage (x y X Y u v U V w g d : ℝ) (hw : w ≠ 0)
    (hx : U - w*u = g*x+d*X) (hy : V - w*v = g*y+d*Y) :
    w*(x*v-y*u)+(X*V-Y*U)/w-(x*V-y*U)-(X*v-Y*u) =
    (-g-d*w)/w*(x*Y-y*X) := by
  rw [show U = g*x+d*X+w*u by linarith, show V = g*y+d*Y+w*v by linarith]
  field_simp
  ring

/-- Product and tangent equation on a second cone. -/
theorem tangentPair (a b c w K : ℝ) (hw : w ≠ 0) (hc : c ≠ 0)
    (he : a*b=K*c^2) (ht : a/w + w*b = 2*K*c) :
    a/(w*c) * (w*b/c) = K ∧ a/(w*c)+w*b/c = 2*K := by
  constructor
  · field_simp
    linear_combination w*he
  · field_simp at ht ⊢
    linear_combination c*ht

/-- The two tangent ratios have reciprocal sum two, so their
    fixed values may be written as 1/(1-s) and 1/(1+s). -/
theorem splitPair (m n K : ℝ) (hK : 1 < K) (hp : m*n = K) (hs : m+n = 2*K) :
    ∃ s : ℝ, s ≠ 0 ∧ (1-s)*m=1 ∧ (1+s)*n=1 ∧ K*(1-s^2)=1 := by
  have km : K ≠ 0 := by linarith
  have hm : m ≠ 0 := fun e => km (by rw [← hp, e, zero_mul])
  have hn : n ≠ 0 := fun e => km (by rw [← hp, e, mul_zero])
  have r : 1/m+1/n=2 := by
    field_simp
    linarith
  let s := 1-1/m
  have f : (1-s)*m=1 := by
    dsimp [s]
    field_simp
  have g : (1+s)*n=1 := by
    rw [show 1+s=1/n by dsimp [s]; linarith]
    field_simp
  have k : K*(1-s^2)=1 := by
    rw [← hp]
    linear_combination ((1+s)*n)*f + g
  have nz : s ≠ 0 := by
    intro e
    rw [e] at k
    linarith
  exact ⟨s,nz,f,g,k⟩

/-- The top and bottom derivative equations force the cubic. Here
    G=w'/w, r is v3'/v3, and A is (C v)/v3 after expansion. -/
theorem obstruction (w s m n G r L M a b : ℝ) (hw : w ≠ 0)
    (hm : (1-s)*m=1) (hn : (1+s)*n=1)
    (ht : m*(G+r)=r)
    (hb : G*r = -(L*(m*w-b)-M*(n/w-a))) :
    (1-s^2)*G^2-s*(L*((1+s)*w-b*(1-s^2))-M*((1-s)/w-a*(1-s^2)))=0 := by
  have f : G+s*r=0 := by
    linear_combination (1-s)*ht - (G+r)*hm
  have g : (1-s^2)*m=1+s := by linear_combination (1+s)*hm
  have h : (1-s^2)*n=1-s := by linear_combination (1-s)*hn
  have e : G^2=s*(L*(m*w-b)-M*(n/w-a)) := by
    linear_combination G*f - s*hb
  rw [e]
  field_simp
  linear_combination L*s*w^2*g - M*s*h

/-- Clearing z at a common root supplies a homogeneous null vector
    to the degree-three Sylvester equations. -/
theorem shiftedRoot (c d e f s t : ℝ) (h : c+d*s+e*s^2+f*s^3=0) :
    c*t+d*(t*s)+e*(t*s^2)+f*(t*s^3)=0 := by
  linear_combination t*h

/-- Coefficients of the two rows at the equilateral preparation.
    l = derivative of L and m = derivative of M. -/
theorem witnessRow (a b l m H s : ℝ) :
    H*(1-s^2)-s*(l*(2*(1+s)-b*(1-s^2))-m*((1-s)/2-a*(1-s^2))) =
    H+(-2*l+b*l+m/2-a*m)*s+(-H-2*l-m/2)*s^2+(-b*l+a*m)*s^3 := by
  ring

/-- Under the two derivative data at +1 and -1, the first five
    entries of a Sylvester null vector vanish. The cubic term kills
    its last entry. Thus the obstruction cannot hold identically. -/
theorem noKernel (A B C D u v w x y z : ℝ)
    (hp : A+B+C+D ≠ 0) (hm : A-B+C-D ≠ 0) (hd : D ≠ 0)
    (h0 : 4*u-4*w=0) (h1 : 4*v-4*x=0) (h2 : 4*w-4*y=0)
    (r0 : A*u+B*v+C*w+D*x=0) (r1 : A*v+B*w+C*x+D*y=0) (r2 : A*w+B*x+C*y+D*z=0) :
    u=0 ∧ v=0 ∧ w=0 ∧ x=0 ∧ y=0 ∧ z=0 := by
  have eu : u=w := by linarith
  have ev : v=x := by linarith
  have ey : y=w := by linarith
  rw [eu,ev] at r0
  rw [ev,ey] at r1
  have a : w+x=0 := (mul_eq_zero.mp (show (A+B+C+D)*(w+x)=0 by linarith)).resolve_left hp
  have b : w-x=0 := (mul_eq_zero.mp (show (A-B+C-D)*(w-x)=0 by linarith)).resolve_left hm
  have ew : w=0 := by linarith
  have ex : x=0 := by linarith
  rw [ey, ew, ex] at r2
  have ez : z=0 := (mul_eq_zero.mp (show D*z=0 by linarith)).resolve_left hd
  exact ⟨eu.trans ew,ev.trans ex,ew,ex,ey.trans ew,ez⟩

theorem witnessSigns (a b j k t H : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hj : 0 < j) (hk : 0 < k) (ht : t ≠ 0) :
    H+(-2*(k*t)+b*(k*t)+(-j*t)/2-a*(-j*t))+(-H-2*(k*t)-(-j*t)/2)+(-b*(k*t)+a*(-j*t)) ≠ 0 ∧
    H-(-2*(k*t)+b*(k*t)+(-j*t)/2-a*(-j*t))+(-H-2*(k*t)-(-j*t)/2)-(-b*(k*t)+a*(-j*t)) ≠ 0 ∧
    -b*(k*t)+a*(-j*t) ≠ 0 := by
  have f := mul_ne_zero hk.ne' ht
  have g := mul_ne_zero hj.ne' ht
  have m := mul_ne_zero (add_pos (mul_pos hb hk) (mul_pos ha hj)).ne' ht
  refine ⟨?_,?_,?_⟩
  · intro e
    apply f
    linarith
  · intro e
    apply g
    linarith
  · intro e
    apply m
    linarith

end TorqueCone
