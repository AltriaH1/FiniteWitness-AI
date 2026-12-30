import DepthRoot

/-! Geometry of the two near-critical ranges. -/
noncomputable section
namespace Depth
open Real
set_option maxHeartbeats 2400000

def Upper (s h : ℝ) : Prop := 1 ≤ s ∧ s ≤ 2 ∧ -2 ≤ h ∧ h ≤ 1
def Lower (s h : ℝ) : Prop := -1 ≤ s ∧ s ≤ 0 ∧ -1 ≤ h ∧ h ≤ 1

structure Box (n u v x y : ℝ) : Prop where
  large : 64 ≤ n
  u0 : 35/100*n ≤ u
  v0 : 38/100*n ≤ v
  x0 : 15/100*n ≤ x
  x1 : x ≤ 20/100*n
  y0 : 133/100*n ≤ y
  y1 : y ≤ 14/10*n
  m1 : u+v ≤ 84/100*n
  l0 : 15/10*n ≤ x+y
  l1 : x+y ≤ 16/10*n

theorem enclose_counts {t c n b k : ℝ} (hr : Root t c) (hn : 64 ≤ n)
    (h : Upper (b-c*n) (k-n*(t-1/2)) ∨ Lower (b-c*n) (k-n*(t-1/2))) :
    Box n k (n-b-k) (b-1) (n+k-1) := by
  have hp : 0 ≤ n := by linarith
  have ht := mul_le_mul_of_nonneg_right hr.tmin.le hp
  have ht' := mul_le_mul_of_nonneg_right hr.tmax.le hp
  have hc := mul_le_mul_of_nonneg_right hr.cmin.le hp
  have hc' := mul_le_mul_of_nonneg_right hr.cmax.le hp
  rcases h with ⟨h1,h2,h3,h4⟩ | ⟨h1,h2,h3,h4⟩
  all_goals constructor <;> linarith

theorem counts_positive {n u v x y : ℝ} (h : Box n u v x y) :
    48/5 ≤ u ∧ 48/5 ≤ v ∧ 48/5 ≤ x ∧ 48/5 ≤ y := by
  obtain ⟨hn,hu,hv,hx,_,hy,_,_,_,_⟩ := h
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem t_basic {t c : ℝ} (hr : Root t c) :
    0 < t ∧ t < 1 ∧ 0 < t/(1+t) ∧ t/(1+t) < 1/2 ∧
    24/100 ≤ (t/(1+t))*(1-t/(1+t)) ∧ 1/10 ≤ (1-t)*t := by
  have he := hr.tmin
  have he' := hr.tmax
  have hp : 0 < t := by linarith
  have hu : t < 1 := by linarith
  refine ⟨hp, hu, by positivity, ?_, ?_, ?_⟩
  · rw [div_lt_iff₀ (by positivity)]
    linarith
  · have hl : 46/100 ≤ t/(1+t) := by
      rw [le_div_iff₀ (by positivity)]
      linarith
    have hh : t/(1+t) ≤ 1/2 := by
      rw [div_le_iff₀ (by positivity)]
      linarith
    nlinarith [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hh)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr he.le) (sub_nonneg.mpr he'.le)]

theorem tight_A {t c n b k : ℝ} (hr : Root t c)
    (h : Upper (b-c*n) (k-n*(t-1/2))) :
    |(b-1) - ((b-1)+(n+k-1))*(1-t)| ≤ 5/4 := by
  obtain ⟨ha,hb,hc,hd⟩ := h
  have ht := hr.tmin
  have hp : 0 ≤ t := by linarith
  have hv : 0 ≤ 1-t := by linarith [hr.tmax]
  have he := congrArg (fun x => x*n) hr.relation
  dsimp only at he
  apply abs_le.mpr
  constructor
  · linarith [mul_le_mul_of_nonneg_right ha hp, mul_le_mul_of_nonneg_right hd hv]
  · linarith [mul_le_mul_of_nonneg_right hb hp, mul_le_mul_of_nonneg_right hc hv]

theorem tight_C {t c n b k : ℝ} (hr : Root t c)
    (h : Lower (b-c*n) (k-n*(t-1/2))) :
    |k - (k+(n-b-k))*(t/(1+t))| ≤ 3/2 := by
  obtain ⟨ha,hb,hc,hd⟩ := h
  obtain ⟨ht,_,hp,hq,_⟩ := t_basic hr
  have he : k - (k+(n-b-k))*(t/(1+t)) =
      (k-n*(t-1/2))+(b-c*n)*(t/(1+t)) := by
    field_simp
    linear_combination (2*(1+t)*n)*hr.relation
  rw [he, abs_le]
  constructor
  · linarith [mul_le_mul_of_nonneg_right ha hp.le]
  · linarith [mul_le_mul_of_nonneg_right hb hp.le]

theorem m_low {t c n b k : ℝ} (hr : Root t c) (hn : 64 ≤ n)
    (h : Lower (b-c*n) (k-n*(t-1/2))) : 817/1000*n ≤ k+(n-b-k) := by
  have h1 := mul_le_mul_of_nonneg_right hr.cmax.le (show 0 ≤ n by linarith)
  linarith [h.2.1]

#print axioms enclose_counts
#print axioms counts_positive
#print axioms t_basic
#print axioms tight_A
#print axioms tight_C
#print axioms m_low
end Depth
