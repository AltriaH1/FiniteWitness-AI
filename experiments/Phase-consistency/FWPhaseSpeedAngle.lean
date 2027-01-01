import Mathlib.Analysis.SpecialFunctions.Trigonometric.InverseDeriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Data.Real.Pi.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

noncomputable section
namespace FWPhase
open Real Set
set_option maxHeartbeats 1400000

/-! A speed limit for a three by three moment test. The diagonal has
already been increased to allow for a finite Taylor approximation.
The last diagonal entry is an upper bound on the generator cost. -/

def angularGram (a v F D : ℝ) : Prop :=
  ∀ x y z : ℝ, 0 ≤ a*(x^2+y^2)+2*F*x*y+v^2*z^2+2*D*y*z

theorem angular_minor (a v F D : ℝ) (ha : 0<a) (hv : 0<v)
    (hg : angularGram a v F D) :
    F^2 ≤ a^2 ∧ a*D^2 ≤ v^2*(a^2-F^2) := by
  constructor
  · have h := hg F (-a) 0
    apply le_of_mul_le_mul_left _ ha
    linarith only [h]
  · have h := hg (F*v^2) (-a*v^2) (a*D)
    apply le_of_mul_le_mul_left _ (by positivity : 0<a*v^2)
    linarith only [h]

theorem angular_rate (a b v F D : ℝ) (ha : 1≤a) (hab : a<b) (hv : 0<v)
    (hg : angularGram a v F D) :
    |F/b| < 1 ∧ (D/b)^2 ≤ v^2*(1-(F/b)^2) := by
  have a0 : 0<a := by linarith
  have b0 : 0<b := by linarith
  obtain ⟨h,g⟩ := angular_minor a v F D a0 hv hg
  have ab : a^2<b^2 := by nlinarith
  constructor
  · rw [abs_lt]
    rw [lt_div_iff₀ b0,div_lt_iff₀ b0]
    constructor <;> nlinarith
  have q : D^2 ≤ v^2*(b^2-F^2) := by
    calc
      D^2 ≤ a*D^2 := le_mul_of_one_le_left (sq_nonneg _) ha
      _ ≤ v^2*(a^2-F^2) := g
      _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith) (sq_nonneg v)
  field_simp
  exact div_le_div_of_nonneg_right q (sq_nonneg _)

theorem angular_deriv_bound (x d v : ℝ) (hx : |x|<1)
    (hv : 0<v) (h : d^2 ≤ v^2*(1-x^2)) :
    ‖-(1/√(1-x^2))*d‖ ≤ v := by
  have p : 0<1-x^2 := by nlinarith [abs_nonneg x,sq_abs x]
  have s : 0<√(1-x^2) := Real.sqrt_pos.2 p
  rw [Real.norm_eq_abs,neg_mul,abs_neg,one_div,inv_mul_eq_div,abs_div,
      abs_of_pos s,div_le_iff₀ s]
  have u : d^2 ≤ (v*√(1-x^2))^2 := by
    rw [mul_pow,Real.sq_sqrt p.le]
    exact h
  nlinarith [sq_abs d,abs_nonneg d,mul_pos hv s]

theorem angular_interval (F D : ℝ → ℝ) (a b v u : ℝ)
    (ha : 1≤a) (hab : a<b) (hv : 0<v) (hu : 0≤u)
    (hd : ∀ t ∈ Icc 0 u, HasDerivAt F (D t) t)
    (hg : ∀ t ∈ Icc 0 u, angularGram a v (F t) (D t)) :
    arccos (F u/b) - arccos (F 0/b) ≤ v*u := by
  let f := fun t => arccos (F t / b)
  let g := fun t => -(1/√(1-(F t / b)^2))*(D t / b)
  have h (t : ℝ) (ht : t ∈ Icc 0 u) := angular_rate a b v (F t) (D t) ha hab hv (hg t ht)
  have df : ∀ t ∈ Icc 0 u, HasDerivWithinAt f (g t) (Icc 0 u) t := by
    intro t ht
    obtain ⟨lo,hi⟩ := abs_lt.mp (h t ht).1
    exact ((Real.hasDerivAt_arccos lo.ne' hi.ne).comp t
      ((hd t ht).div_const b)).hasDerivWithinAt
  have bd : ∀ t ∈ Ico 0 u, ‖g t‖ ≤ v := by
    intro t ht
    have w := h t ⟨ht.1,ht.2.le⟩
    exact angular_deriv_bound _ _ _ w.1 hv w.2
  have mn := norm_image_sub_le_of_norm_deriv_le_segment' df bd u (right_mem_Icc.2 hu)
  rw [Real.norm_eq_abs,sub_zero] at mn
  exact (le_abs_self _).trans mn

theorem angle_close (x z : ℝ) (hx : 0<x) (hx' : x≤1) (hz : 0<z)
    (h : 1<x^2*(1+z^2)) : arccos x < z := by
  let q := arccos x
  have hq : 0≤q := arccos_nonneg x
  have hq' : q≤π := arccos_le_pi x
  have hpi := Real.pi_pos
  have w := Real.cos_le_one_div_sqrt_sq_add_one
    (show -(3*π/2)≤q by linarith) (show q≤3*π/2 by linarith)
  have sq : 0<q^2+1 := by positivity
  have hp : 0<√(q^2+1) := Real.sqrt_pos.2 sq
  have e : cos q=x := Real.cos_arccos (by linarith) hx'
  rw [e,le_div_iff₀ hp] at w
  have w2 : (x*√(q^2+1))^2≤1 := by
    nlinarith only [w,mul_pos hx hp]
  rw [mul_pow,Real.sq_sqrt sq.le] at w2
  change q<z
  by_contra! hb
  have k : 1+z^2 ≤ q^2+1 := by nlinarith
  exact (not_le.mpr h) ((mul_le_mul_of_nonneg_left k (sq_nonneg x)).trans w2)

theorem speed_contradiction (F D : ℝ → ℝ)
    (hd : ∀ t ∈ Icc 0 π, HasDerivAt F (D t) t)
    (hg : ∀ t ∈ Icc 0 π, angularGram (1+1/1000000) (952/1000) (F t) (D t))
    (h0 : F 0=1) (hπ : 1+F π ≤ 8/1000) : False := by
  let b : ℝ := 1+2/1000000
  have hu := Real.pi_pos.le
  have hi := angular_interval F D _ b _ π (by norm_num) (by unfold b; norm_num)
    (by norm_num) hu hd hg
  have start : arccos (F 0/b)<3/1000 := by
    rw [h0]
    unfold b
    apply angle_close <;> norm_num
  have last : arccos (-(F π/b))<13/100 := by
    have hh := (angular_rate (1+1/1000000) b (952/1000) _ _
      (by norm_num) (by unfold b; norm_num) (by norm_num) (hg π (right_mem_Icc.2 hu))).1
    have pos : (992/1000)/b ≤ -(F π/b) := by
      rw [← neg_div]
      apply div_le_div_of_nonneg_right _ (by unfold b; norm_num)
      linarith
    have h : 0<(992/1000)/b := by unfold b; norm_num
    apply angle_close _ _ (h.trans_le pos) (by linarith [(abs_lt.mp hh).1]) (by norm_num)
    have bnd : 1<((992/1000)/b)^2*(1+(13/100)^2) := by unfold b; norm_num
    nlinarith
  rw [Real.arccos_neg] at last
  linarith [Real.pi_gt_three]

#print axioms angular_minor
#print axioms angular_rate
#print axioms angular_deriv_bound
#print axioms angular_interval
#print axioms angle_close
#print axioms speed_contradiction

end FWPhase
