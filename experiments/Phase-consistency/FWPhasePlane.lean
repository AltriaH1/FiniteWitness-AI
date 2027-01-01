import Mathlib.Data.Real.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.BigOperators

/-! The two real components represent one complex scalar.
This file proves a pointwise inequality with a free positive parameter.
Any test law can then average it. -/
noncomputable section
namespace FWPhase

abbrev V := ℝ × ℝ

def dot (u v : V) : ℝ := u.1*v.1+u.2*v.2

def sq (u : V) : ℝ := dot u u

def turn (u : V) : V := (-u.2,u.1)

def pair (a b : V) : V := ((a.1+b.1)/2,(a.2+b.2)/2)

def refVec (r : ℝ) (a b : V) : V := (r*(a.1-b.2),r*(a.2+b.1))

def dev (r : ℝ) (a b t : V) : ℝ := sq (refVec r a b-t)

theorem sq_pos (v : V) : 0 ≤ sq v := by
  unfold sq dot
  nlinarith [sq_nonneg v.1,sq_nonneg v.2]

theorem lgr (u v : V) :
    (dot u v)^2+(dot u (turn v))^2 = sq u * sq v := by
  unfold sq dot turn
  dsimp
  ring

theorem cs (u v : V) : (dot u v)^2 ≤ sq u*sq v := by
  nlinarith [lgr u v,sq_nonneg (dot u (turn v))]

theorem turn_norm (r : ℝ) (a b : V) (hr : 2*r^2=1)
    (ha : sq a=1) (hb : sq b=1) :
    sq (refVec r a b)=1+dot a (turn b) := by
  have h : sq (refVec r a b) = r^2*(sq a+sq b+2*dot a (turn b)) := by
    unfold sq dot turn refVec
    dsimp
    ring
  rw [h,ha,hb]
  rw [show r^2=1/2 by linarith]
  ring

theorem pair_norm (a b : V) (ha : sq a=1) (hb : sq b=1) :
    sq (pair a b)=(1+dot a b)/2 := by
  unfold sq dot pair at *
  dsimp
  linear_combination ha/4 + hb/4

theorem dev_expand (r : ℝ) (a b t : V) (hr : 2*r^2=1)
    (ha : sq a=1) (hb : sq b=1) (ht : sq t=1) :
    dev r a b t=2+dot a (turn b)-2*r*(dot t a+dot t (turn b)) := by
  have h : dev r a b t = sq (refVec r a b)+sq t-2*r*(dot t a+dot t (turn b)) := by
    unfold dev sq dot turn refVec
    simp only [Prod.fst_sub, Prod.snd_sub]
    ring
  rw [h,turn_norm r a b hr ha hb,ht]
  ring

theorem dot_bounds (a b : V) (ha : sq a=1) (hb : sq b=1) :
    -1 ≤ dot a b ∧ dot a b ≤ 1 := by
  have h := cs a b
  rw [ha,hb] at h
  constructor <;> nlinarith

theorem cross_cost (r : ℝ) (a b t : V) (hr : 2*r^2=1)
    (ha : sq a=1) (hb : sq b=1) (ht : sq t=1) :
    (dot a (turn b))^2 ≤ (25/4)*dev r a b t := by
  let k := refVec r a b
  have hk : sq k = 1+dot a (turn b) := turn_norm r a b hr ha hb
  have hk2 : sq k ≤ 2 := by
    have h := lgr a b
    rw [ha,hb] at h
    nlinarith [sq_nonneg (dot a b)]
  have hsq : sq (k+t) ≤ 25/4 := by
    have h := cs k t
    rw [ht] at h
    have e : sq (k+t)=sq k+2*dot k t+sq t := by
      unfold sq dot
      simp only [Prod.fst_add, Prod.snd_add]
      ring
    rw [e,ht]
    nlinarith
  have he : dot (k-t) (k+t)=sq k-sq t := by
    unfold sq dot
    simp only [Prod.fst_add, Prod.snd_add,Prod.fst_sub,Prod.snd_sub]
    ring
  rw [hk,ht] at he
  have c := cs (k-t) (k+t)
  rw [he] at c
  change _ ≤ 25/4*sq (k-t)
  nlinarith [mul_le_mul_of_nonneg_left hsq (sq_pos (k-t))]

#print axioms sq_pos
#print axioms lgr
#print axioms cs
#print axioms turn_norm
#print axioms pair_norm
#print axioms dev_expand
#print axioms dot_bounds
#print axioms cross_cost

end FWPhase
