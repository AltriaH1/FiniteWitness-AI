import FWIEnergy

/-! Finite-sector optical objectives. Visibility is squared throughout. -/
namespace FWI

noncomputable def phi (h x : ℝ) := x^2/(1+h*x)

theorem chord {h x : ℝ} (hh : 0 ≤ h) (hx : 0 ≤ x) (ht : x ≤ 2) :
    phi h x ≤ x/2 * phi h 2 := by
  unfold phi
  rw [← mul_div_assoc]
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  nlinarith

theorem mean_pair {h x : ℝ} (hh : 0 ≤ h) (hx : 0 ≤ x) (ht : x ≤ 1) :
    (phi h (1+x)+phi h (1-x))/2 = phi h 1+
    x^2 / ((1+h)*((1+h)^2-h^2*x^2)) := by
  have he : 0 ≤ 1-x := by linarith
  have h1 : 0 < (1+h)^2-h^2*x^2 := by
    nlinarith [mul_le_mul_of_nonneg_left (show x^2 ≤ 1 by nlinarith)
      (show 0 ≤ h^2 by positivity)]
  unfold phi
  field_simp
  ring

theorem optimal_one {h : ℝ} (hh : 0 ≤ h) :
    6*(phi h 2/2-(phi h 1+phi h 2)/3)=2/((1+h)*(1+2*h)) := by
  unfold phi
  field_simp
  ring

noncomputable def tet (h : ℝ) :=
    (1+2*h-h^2/2)/((1+h)*(1+2*h)*(1+2*h+h^2/4))
noncomputable def splitGain (h : ℝ) :=
    2*(3+6*h-h^2)/((1+h)*(1+2*h)*(9+18*h+h^2))

theorem tet_formula {h : ℝ} (hh : 0 ≤ h) :
    6*((1/3:ℝ)/((1+h)*(1+2*h))+
      (1/2:ℝ)/((1+h)*(1+2*h+h^2/4))-
      (2/3:ℝ)/((1+h)*(1+2*h))) = tet h := by
  unfold tet
  field_simp
  ring

theorem split_formula {h : ℝ} (hh : 0 ≤ h) :
    3*((8/9:ℝ)/((1+h)*(1+2*h+h^2/9))-
      (2/3:ℝ)/((1+h)*(1+2*h))) = splitGain h := by
  unfold splitGain
  field_simp
  ring

theorem tet_floor {h : ℝ} (hh : 0 ≤ h) (hu : h ≤ 1) :
    5/39 ≤ tet h := by
  unfold tet
  apply (le_div_iff₀ (by positivity)).mpr
  nlinarith [mul_le_mul_of_nonneg_left hu (show 0 ≤ h^3 by positivity),
             mul_le_mul_of_nonneg_left hu (show 0 ≤ h^2 by positivity),
             mul_le_mul_of_nonneg_left hu hh]

theorem split_floor {h : ℝ} (hh : 0 ≤ h) (hu : h ≤ 1) :
    2/21 ≤ splitGain h := by
  unfold splitGain
  apply (le_div_iff₀ (by positivity)).mpr
  nlinarith [mul_le_mul_of_nonneg_left hu (show 0 ≤ h^3 by positivity),
             mul_le_mul_of_nonneg_left hu (show 0 ≤ h^2 by positivity),
             mul_le_mul_of_nonneg_left hu hh]

theorem finite_bound {e : ℝ} (hu : e ≤ 1/2000) :
    (1-e)^14*(2/21:ℝ) > 1/11 ∧ (1-e)^14*(5/39:ℝ) > 1/8 := by
  have he := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1999/2000)
    (show (1999/2000:ℝ) ≤ 1-e by linarith) 14
  constructor <;> linarith

#print axioms chord
#print axioms mean_pair
#print axioms optimal_one
#print axioms tet_formula
#print axioms split_formula
#print axioms tet_floor
#print axioms split_floor
#print axioms finite_bound

end FWI
