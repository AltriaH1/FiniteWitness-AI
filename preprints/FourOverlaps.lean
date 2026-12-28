import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-!
Algebraic step of the four-overlap result. With u = 1/sin(t/2)^2,
the numerator remaining after two squared, scaled derivatives agree
has degree at most three. Three distinct roots beyond the physical
interval force equal parameters. The area integral, differentiation,
Rolle step, positive derivative magnitudes and observation hypotheses
are stated separately in the manuscript.
-/

namespace FourOverlaps

def cubic (a b c d x : ℝ) := a*x^3+b*x^2+c*x+d

theorem factor (a b c d r s t : ℝ)
    (rs : r ≠ s) (rt : r ≠ t) (st : s ≠ t)
    (hr : cubic a b c d r = 0) (hs : cubic a b c d s = 0)
    (ht : cubic a b c d t = 0) (x : ℝ) :
    cubic a b c d x = a*(x-r)*(x-s)*(x-t) := by
  unfold cubic at *
  have u : a*(r^2+r*s+s^2)+b*(r+s)+c = 0 := by
    apply (mul_eq_zero.mp (show (r-s)*(a*(r^2+r*s+s^2)+b*(r+s)+c) = 0 by
      linear_combination hr-hs)).resolve_left
    exact sub_ne_zero.mpr rs
  have v : a*(r^2+r*t+t^2)+b*(r+t)+c = 0 := by
    apply (mul_eq_zero.mp (show (r-t)*(a*(r^2+r*t+t^2)+b*(r+t)+c) = 0 by
      linear_combination hr-ht)).resolve_left
    exact sub_ne_zero.mpr rt
  have w : a*(r+s+t)+b = 0 := by
    apply (mul_eq_zero.mp (show (s-t)*(a*(r+s+t)+b) = 0 by
      linear_combination u-v)).resolve_left
    exact sub_ne_zero.mpr st
  linear_combination hr+(x-r)*u+(x-r)*(x-s)*w

def num (a b c d y z u : ℝ) :=
  (a*(u-y)-b*y)*(u-z)^2-(c*(u-z)-d*z)*(u-y)^2

theorem expand (a b c d y z u : ℝ) :
    num a b c d y z u = cubic (a-c)
      (-(a+b)*y-2*a*z+(c+d)*z+2*c*y)
      (a*z^2+2*(a+b)*y*z-c*y^2-2*(c+d)*z*y)
      (-(a+b)*y*z^2+(c+d)*z*y^2) u := by
  unfold num cubic
  ring

theorem below (r s t x : ℝ) (hx : x < 1) (hr : 1 < r) (hs : 1 < s)
    (ht : 1 < t) : (x-r)*(x-s)*(x-t) < 0 :=
  mul_neg_of_pos_of_neg (mul_pos_of_neg_of_neg (sub_neg.mpr (hx.trans hr))
     (sub_neg.mpr (hx.trans hs))) (sub_neg.mpr (hx.trans ht))

theorem rigidity (a b c d y z r s t : ℝ)
    (hy : 0 < y ∧ y < 1) (hz : 0 < z ∧ z < 1) (hb : 0 < b) (hd : 0 < d)
    (hr : 1 < r) (hs : 1 < s) (ht : 1 < t)
    (rs : r ≠ s) (rt : r ≠ t) (st : s ≠ t)
    (pr : num a b c d y z r = 0) (ps : num a b c d y z s = 0)
    (pt : num a b c d y z t = 0) :
    y = z ∧ a = c ∧ b = d := by
  have f (x : ℝ) : num a b c d y z x = (a-c)*((x-r)*(x-s)*(x-t)) := by
    simp only [expand] at pr ps pt ⊢
    rw [factor _ _ _ _ _ _ _ rs rt st pr ps pt x]
    ring
  have e : y = z := by
    by_contra h
    have p : num a b c d y z y < 0 := by
      rw [show num a b c d y z y = -(b*y)*(y-z)^2 by unfold num; ring]
      exact mul_neg_of_neg_of_pos (neg_lt_zero.mpr (mul_pos hb hy.1))
        (sq_pos_of_ne_zero (sub_ne_zero.mpr h))
    have q : 0 < num a b c d y z z := by
      rw [show num a b c d y z z = d*z*(z-y)^2 by unfold num; ring]
      exact mul_pos (mul_pos hd hz.1) (sq_pos_of_ne_zero (sub_ne_zero.mpr (Ne.symm h)))
    rw [f] at p q
    rcases le_total (a-c) 0 with g|g
    · exact p.not_ge (mul_nonneg_of_nonpos_of_nonpos g (below _ _ _ _ hy.2 hr hs ht).le)
    · exact q.not_ge (mul_nonpos_of_nonneg_of_nonpos g (below _ _ _ _ hz.2 hr hs ht).le)
  subst z
  have lin (x : ℝ) (hx : 1 < x) (p : num a b c d y y x = 0) :
      (a-c)*(x-y)-(b-d)*y = 0 := by
    apply (mul_eq_zero.mp (show ((a-c)*(x-y)-(b-d)*y)*(x-y)^2 = 0 by
      unfold num at p
      linear_combination p)).resolve_right
    exact pow_ne_zero _ (sub_ne_zero.mpr (hy.2.trans hx).ne')
  have u := lin r hr pr
  have v := lin s hs ps
  have m : a-c = 0 := by
    exact (mul_eq_zero.mp (show (a-c)*(r-s) = 0 by linear_combination u-v)).resolve_right
      (sub_ne_zero.mpr rs)
  rw [m, zero_mul,zero_sub,neg_eq_zero] at u
  exact ⟨rfl,sub_eq_zero.mp m,sub_eq_zero.mp ((mul_eq_zero.mp u).resolve_right hy.1.ne')⟩

end FourOverlaps
