import FWIEnergy

/-! Conditional sensitivity and optimal binary discrimination within (2,1). -/
namespace FWI
open scoped BigOperators

theorem bench_factor (s c : ℝ) :
    c^2*(1+2*c)+(1+2*c+3*c^2)*s^2-s^4-2*c*(1+c)^2*s =
      (1-s)*(s-c)^2*(s+1+2*c) := by ring

theorem bench_majorant {s c : ℝ} (hs : 0 ≤ s) (ht : s ≤ 1) (hc : 0 ≤ c) :
    2*c*(1+c)^2*s ≤ c^2*(1+2*c)+(1+2*c+3*c^2)*s^2-s^4 := by
  apply sub_nonneg.mp
  rw [bench_factor]
  have h := sub_nonneg.mpr ht
  positivity

theorem bench_touch {s c : ℝ} (hs : 0 ≤ s) (hc : 0 ≤ c)
    (he : 2*c*(1+c)^2*s = c^2*(1+2*c)+(1+2*c+3*c^2)*s^2-s^4) :
    s = 1 ∨ s = c := by
  have h : (1-s)*(s-c)^2*(s+1+2*c)=0 := by
    rw [← bench_factor,← he,sub_self]
  have ht : 0 < s+1+2*c := by positivity
  rcases mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_right ht.ne') with h1|h2
  · left; linarith
  · right; exact sub_eq_zero.mp (sq_eq_zero_iff.mp h2)

theorem bench_value (c : ℝ) (he : 3*c^2=1) :
    c^2*(1+2*c)+(1+2*c+3*c^2)*(1/2)-1/3 =
      2*c*(1+c)^2*((1+3*c)/4) := by
  linear_combination (-c^2/2-c/2-1/6)*he

theorem bench_bound {J : Type*} [Fintype J] (p s : J → ℝ) {c : ℝ}
    (hc : 0 < c) (he : 3*c^2=1) (hp : ∀ j, 0 ≤ p j)
    (hs : ∀ j, 0 ≤ s j) (ht : ∀ j, s j ≤ 1)
    (h0 : ∑ j, p j=1) (h2 : ∑ j, p j*s j^2=1/2)
    (h4 : 1/3 ≤ ∑ j, p j*s j^4) :
    ∑ j, p j*s j ≤ (1+3*c)/4 := by
  have h : ∀ j, 2*c*(1+c)^2*(p j*s j) ≤ c^2*(1+2*c)*p j+
      (1+2*c+3*c^2)*(p j*s j^2)-p j*s j^4 := by
    intro j
    have h1 := mul_le_mul_of_nonneg_left (bench_majorant (hs j) (ht j) hc.le) (hp j)
    linarith only [h1]
  have u := Finset.sum_le_sum (s := Finset.univ) (fun j _ => h j)
  simp only [Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,h0,h2] at u
  apply le_of_mul_le_mul_left _ (show 0 < 2*c*(1+c)^2 by positivity)
  rw [← bench_value _ he]
  linarith only [u,h4]

theorem bench_range {h : ℝ} (hl : 0 ≤ h) (hu : h ≤ 1) :
    let g := (1+2*h-h^2/2)/(4*(1+2*h+h^2/4))
    5/26 ≤ g ∧ g ≤ 1/4 := by
  dsimp
  have hp : 0 < 4*(1+2*h+h^2/4) := by positivity
  rw [le_div_iff₀ hp,div_le_iff₀ hp]
  constructor <;> nlinarith [mul_le_mul_of_nonneg_left hu hl]

theorem bench_choice {s : ℝ} (hs : s^2=3) :
    4*(6-3*s)=(2/3)*(3-(6-3*s))^2 := by nlinarith

theorem bench_power_gap {s : ℝ} (hs : s^2=3) (ht : 0 ≤ s) :
    (1/2+(1+s)/30)-(1/2+1/15) > (270:ℝ)/24000 := by
  nlinarith

#print axioms bench_factor
#print axioms bench_majorant
#print axioms bench_touch
#print axioms bench_value
#print axioms bench_bound
#print axioms bench_range
#print axioms bench_choice
#print axioms bench_power_gap

end FWI
