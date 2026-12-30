import DepthGeometry
import DepthDivergence

/-! Numerical slack for the comparison of the two binomial masses. -/
noncomputable section
namespace Depth
open Real
set_option maxHeartbeats 2200000

theorem spreads {n u v x y : ℝ} (h : Box n u v x y) :
    1/2 ≤ spread x y / spread u v ∧ spread x y / spread u v ≤ 6/5 := by
  obtain ⟨hn,hu,hv,hx,hx',hy,hy',hm,hl,hl'⟩ := h
  have h0 : 0 < n := by linarith
  have up : 0 < u := by linarith
  have vp : 0 < v := by linarith
  have xp : 0 < x := by linarith
  have yp : 0 < y := by linarith
  have uq : 0 < spread u v := by unfold spread; positivity
  have a : n*124/1000 ≤ spread x y := by
    unfold spread
    rw [le_div_iff₀ (by positivity)]
    nlinarith [mul_le_mul hx hy (by positivity) xp.le, mul_le_mul_of_nonneg_left hl' h0.le]
  have b : spread x y ≤ n*187/1000 := by
    unfold spread
    rw [div_le_iff₀ (by positivity)]
    nlinarith [mul_le_mul hx' hy' yp.le (by positivity), mul_le_mul_of_nonneg_left hl h0.le]
  have c : n*157/1000 ≤ spread u v := by
    unfold spread
    rw [le_div_iff₀ (by positivity)]
    nlinarith [mul_le_mul hu hv (by positivity) up.le, mul_le_mul_of_nonneg_left hm h0.le]
  have d : spread u v ≤ n*21/100 := by
    unfold spread
    rw [div_le_iff₀ (by positivity)]
    nlinarith [sq_nonneg (u-v), mul_le_mul_of_nonneg_left hm (show 0 ≤ u+v by linarith)]
  exact ⟨(le_div_iff₀ uq).mpr (by linarith), (div_le_iff₀ uq).mpr (by linarith)⟩

theorem small_A {n x y t : ℝ} (hn : 64 ≤ n) (hx : 0 < x) (hy : 0 < y)
    (ht : 0 < t) (hu : t < 1) (hw : 1/10 ≤ (1-t)*t)
    (hl : 15/10*n ≤ x+y) (hd : |x-(x+y)*(1-t)| ≤ 5/4) :
    loss x y (1-t) ≤ 1/6 := by
  have hq : 0 < 1-t := by linarith
  apply le_trans (cost_bounds hx hy hq (show 1-t < 1 by linarith)).2
  rw [show 1-(1-t)=t by ring, div_le_iff₀ (by positivity)]
  have hh : (x-(x+y)*(1-t))^2 ≤ (5/4:ℝ)^2 := by
    rw [← sq_abs]
    gcongr
  have hm : 96 ≤ x+y := by linarith
  linarith [mul_le_mul hm hw (by norm_num) (by positivity)]

theorem small_C {u v n p : ℝ} (hn : 64 ≤ n) (hu : 0 < u) (hv : 0 < v)
    (hp : 0 < p) (ht : p < 1) (hw : 24/100 ≤ p*(1-p))
    (hl : 817/1000*n ≤ u+v) (hd : |u-(u+v)*p| ≤ 3/2) :
    loss u v p ≤ 1/5 := by
  have hq : 0 < 1-p := by linarith
  apply le_trans (cost_bounds hu hv hp ht).2
  rw [div_le_iff₀ (by positivity)]
  have hh : (u-(u+v)*p)^2 ≤ (3/2:ℝ)^2 := by
    rw [← sq_abs]
    gcongr
  have hm : 52 ≤ u+v := by linarith
  linarith [mul_le_mul hm hw (by norm_num) (by positivity)]

def base (t s : ℝ) : ℝ := -s*log ((1+t)/(1-t))-log (t*(1-t))

theorem base_bounds {t c : ℝ} (hr : Root t c) :
    (∀ s : ℝ, 1 ≤ s → base t s < -(39/100)) ∧
    (∀ s : ℝ, s ≤ 0 → 7/8 < base t s) := by
  obtain ⟨ht,hu,_⟩ := t_basic hr
  have hq : 0 < 1-t := by linarith
  have hp : 0 < 1+t := by positivity
  have hi : 0 ≤ log ((1+t)/(1-t)) :=
    log_nonneg ((le_div_iff₀ hq).mpr (by linarith))
  have hh : -log (t*(1-t)) ≥ 1-t*(1-t) := by
    linarith [log_le_sub_one_of_pos (x := t*(1-t)) (by positivity)]
  have h0 := hr.tmin
  constructor
  · intro s hs
    have hl := log_le_sub_one_of_pos (x := (t*(1+t))⁻¹) (by positivity)
    rw [log_inv] at hl
    have hr' : (t*(1+t))⁻¹ < 61/100 := by
      rw [← one_div, div_lt_iff₀ (by positivity)]
      nlinarith
    have he : log ((1+t)/(1-t)) + log (t*(1-t)) = log (t*(1+t)) := by
      rw [log_div hp.ne' hq.ne', log_mul ht.ne' hq.ne', log_mul ht.ne' hp.ne']
      ring
    unfold base
    linarith [mul_le_mul_of_nonneg_right hs hi]
  · intro s hs
    unfold base
    have hw : t*(1-t) < 1/8 := by nlinarith
    linarith [mul_nonpos_of_nonpos_of_nonneg hs hi]

theorem spread_log {z : ℝ} (hl : 1/2 ≤ z) (hu : z ≤ 6/5) :
    -(1/2) ≤ log z/2 ∧ log z/2 ≤ 1/10 := by
  have hp : 0 < z := by linarith
  have hh := log_le_sub_one_of_pos (x := z⁻¹) (by positivity)
  rw [log_inv] at hh
  have hi : z⁻¹ ≤ 2 := by rw [← one_div, div_le_iff₀ hp]; linarith
  constructor <;> linarith [log_le_sub_one_of_pos hp]

#print axioms spreads
#print axioms small_A
#print axioms small_C
#print axioms base_bounds
#print axioms spread_log
end Depth
