import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-!
Elimination for the logarithmic force ratio. Here A,B denote the two
logarithmic slopes in the calculation, and W stands for 1/z. The input
identities are the specified first and second derivative equations.
-/
namespace ShapeSurface

theorem gradient (z W c U V A B : ℝ) (h : z+W-2*c ≠ 0)
    (e : U*(z+W-2*c)=B-A)
    (f : V*(z+W-2*c)=(z-c)*A+(W-c)*B) :
    A=V+(c-W)*U ∧ B=V+(z-c)*U := by
  constructor
  · apply mul_right_cancel₀ h
    linear_combination -f - (c-W)*e
  · apply mul_right_cancel₀ h
    linear_combination -f - (z-c)*e

theorem curvature (A B U Y p T : ℝ) (h : T ≠ 0)
    (e : B-A=U*T) (f : T*(T*Y-2*U)=B*(B-p)-A*(A-p)) :
    T*Y=U*(2+A+B-p) := by
  apply mul_left_cancel₀ h
  linear_combination f+(A+B-p)*e

/-- Eliminate p before expanding in z and its reciprocal. -/
theorem firstRow (A B U V Y Z p T c W : ℝ) (h : A=V+(c-W)*U)
    (e : T*(Z+U+(c-W)*Y)=A*(A-p)) (f : T*Y=U*(2+A+B-p)) :
    T*((Z+U)*U-V*Y)+U*A*(2+B)=0 := by
  linear_combination U*e-A*f+T*Y*h

theorem firstLinear (U V C z W c : ℝ) (h : W*z=1) :
    (z+W-2*c)*C+(V+(c-W)*U)*(2+V+(z-c)*U) =
    (C+(V+c*U)*U)*z+(C-(2+V-c*U)*U)*W+
    (-2*c*C+(V+c*U)*(2+V-c*U)-U^2) := by
  linear_combination -U^2*h

theorem secondLinear (X Y Z U z W c : ℝ) (h : W*z=1) :
    X+(c-W)*Z+W*U+(z-c)*(Z+U+(c-W)*Y) =
    (Z+U+c*Y)*z+(-Z+U+c*Y)*W+(X-c*U-(1+c^2)*Y) := by
  linear_combination -Y*h

theorem solveTwo (a b c d e f z w u v : ℝ) (h : a*d-b*c ≠ 0)
    (a1 : a*z+b*w+e=0) (a2 : c*z+d*w+f=0)
    (b1 : a*u+b*v+e=0) (b2 : c*u+d*v+f=0) :
    z=u ∧ w=v := by
  constructor
  · apply mul_left_cancel₀ h
    linear_combination d*a1 - d*b1 - b*a2 + b*b2
  · apply mul_left_cancel₀ h
    linear_combination a*a2 - a*b2 - c*a1 + c*b1

theorem limitingRows (l p Z C : ℝ) (e : Z=l*(l-p)/2)
    (f : C=Z-l*((2+2*l-p)/2)) :
    C*(-Z)-C*Z=l^2*(2+l)*(l-p)/2 := by
  rw [f,e]
  ring

theorem limitNonzero (l p : ℝ) (hl : 0 < l) (hp : p < l) :
    l^2*(2+l)*(l-p)/2 ≠ 0 := by
  exact (div_pos (mul_pos (mul_pos (sq_pos_of_ne_zero hl.ne') (by linarith))
    (sub_pos.mpr hp)) (by norm_num)).ne'

theorem uniquePower (T U A B Y p q : ℝ) (h : U ≠ 0)
    (e : T*Y=U*(2+A+B-p)) (f : T*Y=U*(2+A+B-q)) :
    p=q := by
  apply mul_left_cancel₀ h
  linear_combination e-f

theorem torquePlane (L M a b z r R u : ℝ)
    (hr : r ≠ 0) (hR : R ≠ 0) (hu : u ≠ 0) (hz : z=r/R) :
    L/(z*u^2)*(r^2*u) = (r*R/u)*L ∧
    M*z/u^2*(R^2*u) = (r*R/u)*M ∧
    (a*M-b*L)/u^2*(r*R*u) = (r*R/u)*(a*M-b*L) := by
  rw [hz]
  refine ⟨?_,?_,?_⟩ <;> field_simp <;> ring

theorem identifyField (E F I J k : ℝ) (h : J ≠ I)
    (e : E-k*I/2=F-k*J/2) :
    k=2*(F-E)/(J-I) := by
  apply (eq_div_iff (sub_ne_zero.mpr h)).2
  linarith

theorem splitThird (j v r d : ℝ) (hj : j ≠ 0) (hv : v ≠ 0) (hr : 1 ≠ r) :
    j*(d-r)-j*v*(d-1)/v ≠ 0 := by
  have f : j*(d-r)-j*v*(d-1)/v=j*(1-r) := by
    field_simp
    ring
  rw [f]
  exact mul_ne_zero hj (sub_ne_zero.mpr hr)

end ShapeSurface
