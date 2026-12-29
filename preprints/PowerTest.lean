import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite algebra in the inverse Lagrange-Jacobi argument and the
mixed-force angular rank proof. The differential identities are assumed
as inputs. Analytic continuation and genericity are outside this file. -/
namespace PowerTest
noncomputable section
set_option maxHeartbeats 2000000

variable {I J : Type} [Fintype I]

theorem jacobi (p m v w : ℝ) (hm : m = 2*v-2*w) (hw : 2*w = -(2-p)*v) :
    m = (4-p)*v := by
  linarith

theorem edgeContraction (x a y ell w p : ℝ) :
    (-8*w*a + 2*p*w*ell*x) - (-2*w*y) =
    2*w*(-(4*a-y)+p*ell*x) := by
  ring

theorem mixedSum (w p t : I → ℝ) (c : ℝ) :
    (∑ i, (-8*w i*t i + 2*p i*w i*t i)) - (4-c)*(∑ i, -2*w i*t i) =
    ∑ i, 2*w i*(p i-c)*t i := by
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem equalPower (w t : I → ℝ) (c : ℝ) :
    (∑ i, (-8*w i*t i + 2*c*w i*t i)) = (4-c)*(∑ i, -2*w i*t i) := by
  apply sub_eq_zero.mp
  simpa using mixedSum w (fun _ => c) t c

theorem readPower (x y p r : ℝ) (hx : x ≠ 0) (hr : r ≠ 0)
    (hy : y = r * ((4-p)*x)) :
    4-y/(r*x) = p := by
  rw [hy]
  field_simp
  ring

theorem uniqueFromLine (x y p q a : ℝ) (hy : y ≠ 0) (hr : y = a*x)
    (hs : (4-q)*y = a*((4-p)*x)) :
    q = p := by
  apply mul_right_cancel₀ hy
  have hc : (4-q)*y = (4-p)*y := by
    rw [hs, hr]
    ring
  linarith

/- In normalized coordinates the edge polynomial is
   -(1+t²)(a+b*t)+p*t*(x+2*y*t+z*t²). -/
theorem restrictedPlane (p a b x y z : ℝ) (hp : p ≠ 0) (h0 : -a = 0)
    (h1 : p*x-b = 0) (h2 : 2*p*y-a = 0) (h3 : p*z-b = 0) :
    y = 0 ∧ x = z ∧ b = p*x := by
  have hpy : p*y = 0 := by linarith
  have hpz : p*x = p*z := by linarith
  exact ⟨(mul_eq_zero.mp hpy).resolve_left hp, mul_left_cancel₀ hp hpz, by linarith⟩

theorem differenceEigen (u v : J → ℝ) (a b c : ℝ)
    (indep : ∀ r s : ℝ, (∀ j, r*u j+s*v j = 0) → r = 0 ∧ s = 0)
    (edge : ∀ j, a*u j-b*v j = c*(u j-v j)) :
    a = c ∧ b = c := by
  have h : ∀ j, (a-c)*u j+(c-b)*v j = 0 := by
    intro j
    linarith [edge j]
  obtain ⟨ha,hb⟩ := indep (a-c) (c-b) h
  constructor <;> linarith

theorem differentCenters (l m b c : ℝ) (h : b ≠ c)
    (h1 : l + m = 0) (h2 : b*l+c*m = 0) :
    l = 0 ∧ m = 0 := by
  have he : (b-c)*l = 0 := by
    nlinarith [congrArg (fun z => c*z) h1]
  have hl : l = 0 := (mul_eq_zero.mp he).resolve_left (sub_ne_zero.mpr h)
  exact ⟨hl,by linarith⟩

theorem poleMoment (k r a b : ℝ) (h : 2*k-3 ≠ 0)
    (hz : (3-2*k)*a+r*b = 0) :
    a = r*b/(2*k-3) := by
  field_simp
  linarith

theorem simpleMoment (x y l s : ℝ) (h : x+y ≠ 0) (hs : s ≠ 0)
    (hz : (x+y)*l*s = 0) :
    l = 0 := by
  exact (mul_eq_zero.mp ((mul_eq_zero.mp hz).resolve_right hs)).resolve_left h

theorem curveObstruction (a b c d : ℝ)
    (h : d-c-b*(b-a) ≠ 0) :
    d-c-a*(b-a) ≠ (b-a)^2 := by
  intro g
  apply h
  linarith

theorem seriesDifference (k : ℝ) (h3 : k-3 ≠ 0) (h4 : k-4 ≠ 0) (h5 : k-5 ≠ 0) :
    k*(k+1)*(k-2)/(2*(k-4)*(k-5))*(k-3) -
    k*(k+1)*(k-1)*(k-2)/(2*(k-3)*(k-4)) -
    (-k*(k-2)/(k-4))*(-k*(k-2)/(k-4) - (-k*(k-1)/(k-3))) =
    4*k*(k-2)^2/((k-5)*(k-4)^2*(k-3)) := by
  field_simp
  ring

theorem seriesNonzero (k : ℝ) (h0 : k ≠ 0) (h2 : k-2 ≠ 0)
    (h3 : k-3 ≠ 0) (h4 : k-4 ≠ 0) (h5 : k-5 ≠ 0) :
    4*k*(k-2)^2/((k-5)*(k-4)^2*(k-3)) ≠ 0 := by
  exact div_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) h0) (pow_ne_zero _ h2))
    (mul_ne_zero (mul_ne_zero h5 (pow_ne_zero _ h4)) h3)

end
end PowerTest
