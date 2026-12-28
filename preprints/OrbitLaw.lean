import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

noncomputable section
namespace OrbitLaw
set_option maxHeartbeats 1000000

/-- Strength and inferred mass in units with U=1. -/
def cubic (a d : ℝ) := a*d
def mass (a d : ℝ) := a/d^3
def fourth (a d : ℝ) := a*d^2

theorem alignment (a b d k : ℝ) (hd : d ≠ 0) (hk : k ≠ 0) :
    k*a+(b+(1-k)*a) = a+b ∧
    cubic (k*a) (d/k) = cubic a d ∧
    mass (k*a) (d/k) = k^4 * mass a d ∧
    fourth (k*a) (d/k) = fourth a d / k := by
  unfold cubic mass fourth
  refine ⟨?_,?_,?_,?_⟩
  · ring
  all_goals (field_simp; ring)

/-- A nonzero finite source cannot move along the ambiguous family if
    its fourth-order strength is also fixed. -/
theorem fourth_fixes (a d k : ℝ) (ha : 0 < a) (hd : 0 < d) (hk : 0 < k)
    (h : fourth (k*a) (d/k) = fourth a d) : k = 1 := by
  rw [(alignment a 0 d k hd.ne' hk.ne').2.2.2] at h
  have hp : 0 < fourth a d := by unfold fourth; positivity
  have h1 := (div_eq_iff hk.ne').mp h
  apply mul_left_cancel₀ hp.ne'
  rw [mul_one]
  exact h1.symm

def recover (x y z : ℝ) : ℝ := x-y^2/z

theorem schur (a b c s : ℝ) (hb : b ≠ 0) (hs : s ≠ 0) :
    recover (a+b*c^2) (b*c*s) (b*s^2) = a := by
  unfold recover
  field_simp
  ring

theorem keep_cross (b c s δ : ℝ) (hp : b*c^2-δ ≠ 0) :
    (b*c*s)^2 / (b*c^2-δ) - b*s^2 = δ*b*s^2/(b*c^2-δ) := by
  field_simp
  ring

theorem condition (c s : ℝ) (hs : s ≠ 0) (hc : c^2+s^2=1) :
    1 + 2*(c/s)^2 + (c/s)^4 = (1/s^2)^2 := by
  calc
    _ = ((c^2+s^2)/s^2)^2 := by field_simp; ring
    _ = _ := by rw [hc]

/-- Coefficient of the trace-free cubic and the trace direction.
    F is the acceleration magnitude at the origin, p the force exponent.
    z is a direction cosine. -/
def amplitude (F d p : ℝ) : ℝ := F*d^2*(p+1)*(p+3)/15
def traceTerm (F d p : ℝ) : ℝ := F*d^2*(p+1)*(p-2)/15
theorem splitting (F d p z : ℝ) :
    F*d^2*(p+1)*((p+3)*z^3-3*z)/3 =
      amplitude F d p*(5*z^3-3*z) + 3*traceTerm F d p*z := by
  unfold amplitude traceTerm
  ring

theorem force_ratio (F d p : ℝ) (h : amplitude F d p ≠ 0) (hp : p+3 ≠ 0) :
    traceTerm F d p / amplitude F d p = (p-2)/(p+3) := by
  apply (div_eq_div_iff h hp).2
  unfold traceTerm amplitude
  ring

theorem exponent (p t : ℝ) (hp : p+3 ≠ 0) (h : t = (p-2)/(p+3)) :
    (1-t) ≠ 0 ∧ (2+3*t)/(1-t) = p := by
  have hc := (eq_div_iff hp).1 h
  have hn : 1-t ≠ 0 := by
    intro e
    have ht : t = 1 := by linarith only [e]
    rw [ht] at hc
    linarith only [hc]
  refine ⟨hn,(div_eq_iff hn).2 ?_⟩
  linarith only [hc]

end OrbitLaw
end
#print axioms OrbitLaw.alignment
#print axioms OrbitLaw.fourth_fixes
#print axioms OrbitLaw.schur
#print axioms OrbitLaw.keep_cross
#print axioms OrbitLaw.condition
#print axioms OrbitLaw.splitting
#print axioms OrbitLaw.force_ratio
#print axioms OrbitLaw.exponent
