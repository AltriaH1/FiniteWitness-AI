import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# From an envelope to a testing bound

Algebraic inequalities only. The interval enclosures, actual passbands,
probabilistic count models and infinite-products argument are separate.
-/
open Finset
noncomputable section
namespace ColorAccuracy
set_option maxHeartbeats 1400000
variable {ι : Type*} {I : Finset ι}

theorem mix (w u v : ι → ℝ) (d : ℝ) (hw : ∀ i ∈ I, 0 ≤ w i)
    (hp : ∀ i ∈ I, 2 * (u i - v i) ≤ d * (u i + v i)) :
    2 * ((∑ i ∈ I, w i * u i) - (∑ i ∈ I, w i * v i)) ≤
      d * ((∑ i ∈ I, w i * u i) + (∑ i ∈ I, w i * v i)) := by
  rw [← sum_sub_distrib, ← sum_add_distrib, mul_sum, mul_sum]
  refine sum_le_sum (fun i hi => ?_)
  nlinarith only [mul_le_mul_of_nonneg_left (hp i hi) (hw i hi)]

theorem envelope {d u v lo hi left right : ℝ}
    (hd : 0 ≤ d) (hu : lo ≤ u) (hv : left ≤ v)
    (hu' : u ≤ hi) (hv' : v ≤ right)
    (hp : 2*(hi-left) ≤ d*(lo+left))
    (hm : 2*(right-lo) ≤ d*(lo+left)) : 2*|u-v| ≤ d*(u+v) := by
  have h := mul_le_mul_of_nonneg_left (add_le_add hu hv) hd
  rcases le_total u v with a|a
  · rw [abs_of_nonpos (sub_nonpos.mpr a)]
    linarith
  · rw [abs_of_nonneg (sub_nonneg.mpr a)]
    linarith

theorem factor {d m r : ℝ} (hm : 0 < m) (hr : 0 ≤ r) (hu : r ≤ 2*m)
    (hb : r*(4*m-r) ≤ d^2*m^2) : (4-d^2/2)*r ≤ d^2*m := by
  have hs : r ≤ d^2*m/2 := by
    apply le_of_mul_le_mul_right _ hm
    nlinarith only [hb, mul_le_mul_of_nonneg_left hu hr]
  apply le_of_mul_le_mul_right _ hm
  nlinarith only [hb,mul_le_mul_of_nonneg_left hs hr]

theorem rootGap {u v d : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) (hm : 0 < u+v)
    (hd : 2*|u-v| ≤ d*(u+v)) :
    (4-d^2/2)*(Real.sqrt u-Real.sqrt v)^2 ≤ d^2*((u+v)/2) := by
  have h : (Real.sqrt u-Real.sqrt v)^2*(4*((u+v)/2)-
      (Real.sqrt u-Real.sqrt v)^2) = (u-v)^2 := by
    calc
      _ = (Real.sqrt u-Real.sqrt v)^2*(Real.sqrt u+Real.sqrt v)^2 := by
        congr 1
        nlinarith only [Real.sq_sqrt hu, Real.sq_sqrt hv]
      _ = (Real.sqrt u^2-Real.sqrt v^2)^2 := by ring
      _ = _ := by rw [Real.sq_sqrt hu,Real.sq_sqrt hv]
  refine factor (half_pos hm) (sq_nonneg _) ?_ ?_
  · nlinarith only [Real.sq_sqrt hu,Real.sq_sqrt hv,
      mul_nonneg (Real.sqrt_nonneg u) (Real.sqrt_nonneg v)]
  · have hb := pow_le_pow_left₀ (mul_nonneg (show (0:ℝ) ≤ 2 by norm_num)
      (abs_nonneg (u-v))) hd 2
    rw [mul_pow, sq_abs] at hb
    rw [h]
    nlinarith only [hb]

theorem thermalFactor {u v : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) :
    Real.sqrt ((1+u)*(1+v)) - Real.sqrt u * Real.sqrt v ≤
    1 + (Real.sqrt u - Real.sqrt v)^2/2 := by
  have hab : 0 ≤ (1+u)*(1+v) := mul_nonneg (by linarith) (by linarith)
  have l : Real.sqrt ((1+u)*(1+v)) ≤ 1+(u+v)/2 := by
    by_contra! a
    have g := mul_self_lt_mul_self (show 0 ≤ 1+(u+v)/2 by linarith) a
    rw [Real.mul_self_sqrt hab] at g
    nlinarith only [g,sq_nonneg (u-v)]
  nlinarith only [l, Real.sq_sqrt hu,Real.sq_sqrt hv]

theorem finiteAffinity (x y : ι → ℝ)
    (hx : ∑ i ∈ I, x i ^ 2 = 1) (hy : ∑ i ∈ I, y i ^ 2 = 1) :
    (∑ i ∈ I, |x i ^ 2 - y i ^ 2|)^2 ≤
      4*(1-(∑ i ∈ I, x i * y i)^2) := by
  have s := sum_mul_sq_le_sq_mul_sq I (fun i => |x i-y i|) (fun i => |x i+y i|)
  have e : ∀ i, |x i-y i| * |x i+y i| = |x i^2-y i^2| := by
    intro i
    rw [← abs_mul]
    congr 1
    ring
  simp_rw [e,sq_abs] at s
  have left : ∑ i ∈ I, (x i - y i)^2 = 2 - 2*(∑ i ∈ I, x i*y i) := by
    simp_rw [show ∀ i, (x i-y i)^2 = (x i)^2+(y i)^2-2*(x i*y i) from by intro i;ring]
    rw [sum_sub_distrib,sum_add_distrib,← mul_sum,hx,hy]
    ring
  have right : ∑ i ∈ I, (x i + y i)^2 = 2 + 2*(∑ i ∈ I, x i*y i) := by
    simp_rw [show ∀ i, (x i+y i)^2 = (x i)^2+(y i)^2+2*(x i*y i) from by intro i;ring]
    rw [sum_add_distrib,sum_add_distrib,← mul_sum,hx,hy]
    ring
  rw [left,right] at s
  linarith only [s]

#print axioms mix
#print axioms envelope
#print axioms factor
#print axioms rootGap
#print axioms thermalFactor
#print axioms finiteAffinity
end ColorAccuracy
