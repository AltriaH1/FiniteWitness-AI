import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/-! Conditional comparison for two perpendicular pairs.
The derivatives, secants, geometry and accounting hypotheses are
provided in the manuscript. The calculation here is independent of
the number of particles, and also allows positive nonintegral weights. -/
namespace TwinGap
noncomputable section
set_option maxHeartbeats 1700000

/-- A clipped transverse projection has one of three kinds of support. -/
def face (v d b : ℝ) : Prop :=
  (v = d ∧ b ≤ 0) ∨ (v = -d ∧ 0 ≤ b) ∨ b = 0

def dir (v d b : ℝ) : ℝ := if b = 0 then 0 else if v = d then b else -b

theorem cross {v d b u D : ℝ} (h : face v d b) (hd : 0 < d)
    (hu : -D ≤ u) (hv : u ≤ D) : dir v d b * (D-d) ≤ b*(u-v) := by
  by_cases hb : b = 0
  · simp [dir,hb]
  rcases h with ⟨rfl,h⟩ | ⟨rfl,h⟩ | h
  · simp only [dir,if_neg hb,if_true]
    exact mul_le_mul_of_nonpos_left (sub_le_sub_right hv _) h
  · have hh : -d ≠ d := by linarith
    simp only [dir,if_neg hb,if_neg hh]
    linarith only [mul_le_mul_of_nonneg_left hu h]
  · exact (hb h).elim

/-- 'own' is the contribution on the particle's own axis.
'other' is the support function on the perpendicular axis, both
measured above the respective ordinary baseline. -/
structure Cap where
  v : ℝ
  d : ℝ
  b : ℝ
  u : ℝ
  D : ℝ
  own : ℝ
  other : ℝ
  refOwn : ℝ
  refOther : ℝ
  mass : ℝ
  norm : face v d b
  radius : 0 < d
  low : -D ≤ u
  high : u ≤ D
  tangent : refOther + b*(u-v) ≤ other
  secant : own-refOwn + dir v d b*(D-d) = 0
  gap : 0 < refOwn + refOther
  weight : 1 ≤ mass

theorem charge (s : Cap) :
    s.refOwn+s.refOther+(s.mass-1)*(s.refOwn+s.refOther) ≤
    s.mass*(s.own+s.other) := by
  have h := cross s.norm s.radius s.low s.high
  have h1 : s.refOwn+s.refOther ≤ s.own+s.other := by
    linarith only [h,s.tangent,s.secant]
  have hm : 0 ≤ s.mass := le_trans zero_le_one s.weight
  linarith only [mul_le_mul_of_nonneg_left h1 hm]

theorem compare {α : Type*} [Fintype α] (s : α → Cap)
    (n W c background : ℝ) (h : 0 < c) (hb : 0 ≤ background)
    (h1 : W*c = ∑ i, ((s i).refOwn+(s i).refOther))
    (h2 : n*c ≥ background+∑ i, (s i).mass*((s i).own+(s i).other)) :
    W ≤ n ∧ (n = W → background = 0 ∧ ∀ i, (s i).mass = 1) := by
  have hc := Finset.sum_le_sum (s := Finset.univ) (fun i _ => charge (s i))
  rw [Finset.sum_add_distrib,← h1] at hc
  let e := fun i => ((s i).mass-1)*((s i).refOwn+(s i).refOther)
  have he (i : α) : 0 ≤ e i :=
    mul_nonneg (sub_nonneg.mpr (s i).weight) (s i).gap.le
  have he1 : 0 ≤ ∑ i, e i := Finset.sum_nonneg (fun i _ => he i)
  have h3 : W*c + background + ∑ i, e i ≤ n*c := by
    dsimp [e]
    linarith only [hc,h2]
  constructor
  · exact le_of_mul_le_mul_right (by linarith only [h3,hb,he1]) h
  intro heq
  subst n
  refine ⟨by linarith only [h3,hb,he1],?_⟩
  intro i
  have hh : e i ≤ ∑ j, e j :=
    Finset.single_le_sum (f := e) (fun j _ => he j) (Finset.mem_univ i)
  have z : e i = 0 := by linarith only [hh,he i,h3,hb]
  exact sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_right (s i).gap.ne')

#print axioms TwinGap.cross
#print axioms TwinGap.charge
#print axioms TwinGap.compare
end
end TwinGap
