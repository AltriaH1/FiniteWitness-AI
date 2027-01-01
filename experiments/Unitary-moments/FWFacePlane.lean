import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

noncomputable section
namespace FWProbe
set_option maxHeartbeats 650000

abbrev V := ℝ × ℝ

def ip (x y : V) : ℝ := x.1*y.1+x.2*y.2
def sq (x : V) : ℝ := ip x x
def step (x v : V) (t : ℝ) : V := (x.1+t*v.1,x.2+t*v.2)
def scale (c : ℝ) (x : V) : V := (c*x.1,c*x.2)

theorem ip_comm (x y : V) : ip x y = ip y x := by
  unfold ip
  ring

theorem sqpos {x : V} (h : x ≠ 0) : 0 < sq x := by
  by_contra! he
  have h₁ : x.1 = 0 := by
    unfold sq ip at he
    nlinarith [sq_nonneg x.1, sq_nonneg x.2]
  have h₂ : x.2 = 0 := by
    unfold sq ip at he
    nlinarith [sq_nonneg x.1, sq_nonneg x.2]
  exact h (Prod.ext h₁ h₂)

theorem step_sq (x v : V) (t : ℝ) :
    sq (step x v t) = sq x + (sq v*t^2 + 2*ip x v*t) := by
  unfold sq ip step
  dsimp
  ring

theorem step_ip (x y u v : V) (t : ℝ) :
    ip (step x u t) (step y v t) =
    ip x y + (ip x v + ip u y)*t + ip u v*t^2 := by
  unfold step ip
  dsimp
  ring

theorem normal (x y : V) (c : ℝ) :
    ∃ v : V, 0 < sq v ∧ ip x v = ip y (scale c v) := by
  by_cases h : x = scale c y
  · refine ⟨(1,0), ?_, ?_⟩
    · norm_num [sq,ip]
    · rw [h]
      simp [ip,scale]
      ring
  let v : V := (x.2-c*y.2, c*y.1-x.1)
  refine ⟨v, sqpos ?_, ?_⟩
  · intro hv
    apply h
    have hx := congrArg Prod.snd hv
    have hy := congrArg Prod.fst hv
    dsimp [v] at hx hy
    exact Prod.ext (sub_eq_zero.mp hx).symm (sub_eq_zero.mp hy)
  · unfold v ip scale
    dsimp
    ring

theorem positive_root (a b u : ℝ) (ha : 0 < a) (hu : 0 ≤ u) :
    ∃ t : ℝ, 0 ≤ t ∧ a*t^2 + 2*b*t = u := by
  have h : 0 ≤ b^2 + a*u := by positivity
  have h' := Real.sq_sqrt h
  refine ⟨(Real.sqrt (b^2+a*u)-b)/a, ?_, ?_⟩
  · apply div_nonneg _ ha.le
    apply sub_nonneg.mpr
    nlinarith [Real.sqrt_nonneg (b^2+a*u), mul_nonneg ha.le hu]
  · field_simp
    nlinarith

theorem choose_step (a b u L : ℝ) (ha : 0 < a) (hu : 0 ≤ u) :
    ∃ t : ℝ, 0 ≤ L*t ∧ a*t^2 + 2*b*t = u := by
  rcases le_total 0 L with h|h
  · obtain ⟨t,ht,he⟩ := positive_root a b u ha hu
    exact ⟨t,mul_nonneg h ht,he⟩
  · obtain ⟨t,ht,he⟩ := positive_root a (-b) u ha hu
    exact ⟨-t,mul_nonneg_of_nonpos_of_nonpos h (neg_nonpos.mpr ht),by linarith⟩

theorem scale_norm (v : V) {c : ℝ} (h : c*c=1) :
    sq (scale c v) = sq v := by
  unfold sq ip scale
  dsimp
  linear_combination (v.1*v.1+v.2*v.2)*h

theorem pair_ip (v : V) {c : ℝ} (h : c*c=1) :
    c*ip v (scale c v) = sq v := by
  unfold sq ip scale
  dsimp
  linear_combination (v.1*v.1+v.2*v.2)*h

theorem zero_step (x : V) (t : ℝ) : step x 0 t = x := by
  simp [step]

theorem ip_zero (v : V) : ip v 0 = 0 := by simp [ip]
theorem zero_ip (v : V) : ip 0 v = 0 := by simp [ip]

#print axioms ip_comm
#print axioms sqpos
#print axioms step_sq
#print axioms step_ip
#print axioms normal
#print axioms positive_root
#print axioms choose_step
#print axioms scale_norm
#print axioms pair_ip
#print axioms zero_step
#print axioms ip_zero
#print axioms zero_ip

end FWProbe
