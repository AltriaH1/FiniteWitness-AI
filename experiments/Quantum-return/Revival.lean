/-
Scalar core of a three-readout test of positivity under all one-site
partial transposes. Decimal constants are exact rationals in Lean.
The interface at 'revival' is an explicit list of inequalities.
-/
import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
noncomputable section
namespace Revival
open Real
set_option maxHeartbeats 2000000

theorem charge_cost {u C : ℝ} (hm : u ≤ 0.77)
    (h : 2*C^2 ≤ 1-u^2) : C ≤ 0.71 ∧ u+C ≤ 1.225 := by
  constructor
  · nlinarith only [h,sq_nonneg u,sq_nonneg (C-0.71)]
  · have q : 3*u^2 - 4.9*u + 2.00125 ≥ 0 := by
      nlinarith only [hm,sq_nonneg (u-0.77)]
    by_contra! bad
    have p : (1.225-u)^2 < C^2 :=
      pow_lt_pow_left₀ (by linarith) (by linarith) (by decide)
    linarith only [h,p,q]

theorem reduce_middle {d e L u C y : ℝ}
    (hd : 0 ≤ d) (hl : 0 ≤ L) (h : d+e+L=1)
    (hm : u ≤ 0.77) (hc : 2*C^2 ≤ 1-u^2)
    (hy : y ≤ u*d + 0.27*e + C*L) (hs : y ≤ d+e) (ht : 0.625 < y) :
    y ≤ 0.77*d+0.27*e+0.455*L := by
  obtain ⟨c1,c2⟩ := charge_cost hm hc
  have q : L ≤ d := by
    linarith only [h,ht,hs,hy,mul_le_mul_of_nonneg_right hm hd,
      mul_le_mul_of_nonneg_right c1 hl]
  linarith only [hy,mul_le_mul_of_nonneg_right c2 hl,
    mul_le_mul_of_nonneg_right hm (sub_nonneg.mpr q)]

theorem arc1 {d z : ℝ} (hz : 0 ≤ z) (hu : z ≤ d/15) :
    2.5*z ≤ √((0.35*d+z)*z) := by
  apply Real.le_sqrt_of_sq_le
  nlinarith only [mul_nonneg hz (sub_nonneg.mpr hu)]

theorem arc2 {d z : ℝ} (hd : 0 ≤ d) (hl : d/15 ≤ z) (hu : z ≤ d/5) :
    0.085*d+1.225*z ≤ √((0.35*d+z)*z) := by
  apply Real.le_sqrt_of_sq_le
  nlinarith only [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hu),
    mul_nonneg hd (sub_nonneg.mpr hl)]

theorem arc3 {d z : ℝ} (hd : 0 ≤ d) (hl : d/5 ≤ z) (hu : z ≤ 0.3*d) :
    0.11*d+1.1*z ≤ √((0.35*d+z)*z) := by
  apply Real.le_sqrt_of_sq_le
  nlinarith only [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hu),
    mul_nonneg hd (sub_nonneg.mpr hl),mul_nonneg hd (sub_nonneg.mpr hu)]

theorem envelope {d e z : ℝ} (hd : 0 ≤ d) (he : 0 ≤ e)
    (hz : 0 ≤ z) (z1 : 0.20*d-1.4*e ≤ z) (z2 : 0.10*d-0.35*e ≤ z) :
    0.145*d - 0.355*e - 17/71*(0.65*d-min (0.65*d) (0.35*d+z)) ≤
    0.375*√(min (0.65*d) (0.35*d+z)*z) := by
  by_cases hu : z ≤ 0.3*d
  · rw [min_eq_right (by linarith : 0.35*d+z ≤ 0.65*d)]
    by_cases hs : z ≤ d/15
    · linarith only [arc1 hz hs,hs,hd,z2]
    by_cases hk : z ≤ d/5
    · linarith only [arc2 hd (le_of_not_ge hs) hk,hs,hk,hd,z1]
    linarith only [arc3 hd (le_of_not_ge hk) hu,hk,hu,he,hd]
  rw [min_eq_left (by linarith : 0.65*d ≤ 0.35*d+z)]
  have p : 0.44*d ≤ √(0.65*d*z) := by
    apply Real.le_sqrt_of_sq_le
    nlinarith only [mul_nonneg hd (sub_nonneg.mpr (le_of_not_ge hu)),sq_nonneg d]
  linarith only [p,hd,he]

theorem shrink {a c v x z : ℝ} (ha : 0 ≤ a) (hc : 0 ≤ c)
    (hx : 0 ≤ x) (hz : 0 ≤ z) (h : x ≤ v)
    (hv : a*v-c ≤ 0.375*√(v*z)) : a*x-c ≤ 0.375*√(x*z) := by
  by_cases p : a*x-c ≤ 0
  · exact p.trans (by positivity)
  have hh : 0 < v := by
    by_contra! ht
    linarith only [p,hc,mul_nonpos_of_nonneg_of_nonpos ha (h.trans ht)]
  apply le_of_mul_le_mul_left _ hh
  have u : v*√(x*z) ≥ x*√(v*z) := by
    apply le_of_sq_le_sq _ (by positivity)
    rw [mul_pow,mul_pow,sq_sqrt (by positivity),sq_sqrt (by positivity)]
    nlinarith only [mul_nonneg (mul_nonneg (mul_nonneg hx hh.le) hz) (sub_nonneg.mpr h)]
  linarith only [mul_le_mul_of_nonneg_left hv hx,u,
    mul_nonneg (sub_nonneg.mpr h) hc]

theorem revival (d e L u C x y z : ℝ)
    (hd : 0 ≤ d) (he : 0 ≤ e) (hl : 0 ≤ L) (hn : d+e+L=1)
    (hm : u ≤ 0.77) (hc : 2*C^2 ≤ 1-u^2)
    (hz : 0 ≤ z)
    (hy : y ≤ u*d+0.27*e+C*L) (hs : y ≤ d+e)
    (tx : 0.65*d-0.71*L ≤ x) (tz : 0.30*d-0.71*L ≤ z)
    (z1 : 0.20*d-1.4*e ≤ z) (z2 : 0.10*d-0.35*e ≤ z) :
    y ≤ 5/8+3/8*√(x*z) := by
  by_cases ht : 0.625 < y
  · have m := reduce_middle hd hl hn hm hc hy hs ht
    let X := 0.65*d-0.71*L
    have need : 0.145*d-0.355*e-0.17*L > 0 := by linarith only [m,hn,ht]
    have xp : 0 ≤ X := by unfold X;linarith only [need,he,hd]
    have xv : X ≤ min (0.65*d) (0.35*d+z) := by
      unfold X; exact le_min (by linarith only [hl]) (by linarith only [tz])
    let c := 17/71*(0.65*d)-0.145*d+0.355*e
    have cp : 0 ≤ c := by unfold c;linarith only [he,hd]
    have hp : 17/71 * X-c ≤ 0.375*√(X*z) :=
      shrink (by norm_num) cp xp hz xv (by unfold c; linarith only [envelope hd he hz z1 z2])
    have mx : √(X*z) ≤ √(x*z) := sqrt_le_sqrt (mul_le_mul_of_nonneg_right tx hz)
    unfold X c at hp
    unfold X at mx
    linarith only [m,hp,hn,mx]
  linarith only [ht,Real.sqrt_nonneg (x*z)]

#print axioms charge_cost
#print axioms reduce_middle
#print axioms envelope
#print axioms shrink
#print axioms revival
end Revival
