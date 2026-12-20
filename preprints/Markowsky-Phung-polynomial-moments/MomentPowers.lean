import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.NormNum
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Analysis.Calculus.Deriv.Polynomial
/-
FiniteWitness-AI. A direct proof from the complex interval integral.
The power family of the extremal quadratic has moment growth one and
ratio (4/5)^m. This settles the universal-bound question and the
universal part of the optimal-constant question of Markowsky and Phung
(arXiv:2011.06344v2, p. 3). This file is independent of the tree proof.
-/

open Polynomial Filter Set MeasureTheory Topology
open scoped ComplexConjugate

noncomputable section
namespace FiniteWitness.Powers
set_option maxHeartbeats 1800000

def moment (g : ℂ[X]) (n : ℕ) : ℂ :=
  ∫ x in (-1:ℝ)..1, g.eval (x:ℂ) ^ n

def growth (g : ℂ[X]) : ℝ :=
  limsup (fun n : ℕ => ‖moment g n‖ ^ ((1:ℝ) / (n:ℝ))) atTop

def supNorm (g : ℂ[X]) : ℝ :=
  sSup ((fun x : ℝ => ‖g.eval (x:ℂ)‖) '' Icc (-1) 1)

def ratio (g : ℂ[X]) : ℝ := growth g / supNorm g

def universalBound : Prop :=
  ∃ δ : ℝ, 0 < δ ∧ ∀ g : ℂ[X], g ≠ 0 → δ < ratio g

def optimal : ℝ := sInf {x : ℝ | ∃ g : ℂ[X], g ≠ 0 ∧ ratio g = x}

def u : ℂ := ⟨0, Real.sqrt 3 / 3⟩
def base : ℂ[X] := 1 - C (3/4) * (X - C u)^2
def F (z : ℂ) := 1 - 3/4 * (z-u)^2
def J (n : ℕ) : ℂ := ∫ x in (-1:ℝ)..1, F (x:ℂ) ^ n

theorem u_sq : u^2 = -1/3 := by
  have h : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  apply Complex.ext <;> simp [u, pow_two, Complex.div_ofNat_re, Complex.div_ofNat_im]
  nlinarith

theorem u_bound : ‖u‖ ≤ 2/3 := by
  have h : ‖u‖^2 = 1/3 := by
    rw [← norm_pow,u_sq,norm_div]
    norm_num
  nlinarith [norm_nonneg u]

@[simp] theorem eval_base (z : ℂ) : base.eval z = F z := by simp [base,F]

theorem form (z : ℂ) : F z = (5-3*z^2+6*z*u)/4 := by
  unfold F
  linear_combination (-(3:ℂ)/4)*u_sq

theorem F_real (x : ℝ) :
    F (x:ℂ) = (⟨(5-3*x^2)/4, x*Real.sqrt 3/2⟩ : ℂ) := by
  rw [form]
  apply Complex.ext <;> simp [u, pow_two, Complex.div_ofNat_re, Complex.div_ofNat_im]
  ring

theorem norm_F_sq (x : ℝ) :
    ‖F (x:ℂ)‖^2 = (25-18*x^2+9*x^4)/16 := by
  rw [F_real, Complex.sq_norm, Complex.normSq_mk]
  have h : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  linear_combination (x^2/4)*h

theorem width (x : ℝ) (hx : x ∈ Icc (-1:ℝ) 1) : ‖F (x:ℂ)‖ ≤ 5/4 := by
  obtain ⟨a,b⟩ := hx
  have c : x^2 ≤ 1 := by nlinarith
  nlinarith [norm_F_sq x, sq_nonneg x, mul_nonneg (sq_nonneg x) (sub_nonneg.mpr c)]

theorem origin : ‖F 0‖ = 5/4 := by
  have h := norm_F_sq 0
  norm_num at h
  nlinarith [norm_nonneg (F 0)]

theorem end_right : ‖F 1‖ = 1 := by
  have h := norm_F_sq 1
  norm_num at h
  exact h.resolve_right (by linarith [norm_nonneg (F 1)])

theorem end_left : ‖F (-1)‖ = 1 := by
  have h := norm_F_sq (-1)
  norm_num at h
  exact h.resolve_right (by linarith [norm_nonneg (F (-1))])

theorem sup_pow (m : ℕ) : supNorm (base ^ m) = (5/4:ℝ)^m := by
  let S := (fun x : ℝ => ‖(base^m).eval (x:ℂ)‖) '' Icc (-1) 1
  have h : (5/4:ℝ)^m ∈ S := by
    refine ⟨0,by norm_num,?_⟩
    simp [norm_pow,origin]
  have hle : ∀ r ∈ S, r ≤ (5/4:ℝ)^m := by
    rintro r ⟨x,hx,rfl⟩
    change ‖(base^m).eval (x:ℂ)‖ ≤ _
    rw [eval_pow,eval_base,norm_pow]
    exact pow_le_pow_left₀ (norm_nonneg _) (width x hx) m
  exact le_antisymm (csSup_le ⟨_,h⟩ hle) (le_csSup ⟨_,hle⟩ h)

theorem pow_ne (m : ℕ) : base^m ≠ 0 := by
  apply pow_ne_zero
  intro h
  have q : ‖base.eval 0‖ = 5/4 := by rw [eval_base,origin]
  rw [h] at q
  norm_num at q

theorem eval_pow_moment (m n : ℕ) : moment (base^m) n = J (m*n) := by
  unfold moment J
  simp only [eval_pow, eval_base, pow_mul]

def bd (n : ℕ) : ℂ :=
  (1-u)*(F 1)^n - (-1-u)*(F (-1))^n
def phase (n : ℕ) : ℂ :=
  -2*u*(F 1)^n+2*u*(F (-1))^n

theorem phase_zero : phase 0 = 0 := by simp [phase]

theorem phase_diff (n : ℕ) : phase (n+1) - phase n = bd (n+1) := by
  have r : -2*u*(F 1-1) = (1-u)*F 1 := by
    rw [form]
    linear_combination (-3/2:ℂ)*u_sq
  have l : 2*u*(F (-1)-1) = (1+u)*F (-1) := by
    rw [form]
    linear_combination (-3/2:ℂ)*u_sq
  unfold phase bd
  rw [pow_succ,pow_succ]
  linear_combination (F 1)^n*r + (F (-1))^n*l

theorem bd_bound (n : ℕ) : ‖bd n‖ ≤ 4 := by
  unfold bd
  apply le_trans (norm_sub_le _ _)
  rw [norm_mul, norm_mul, norm_pow, norm_pow, end_right, end_left, one_pow, mul_one, mul_one]
  have r := norm_sub_le (1:ℂ) u
  have l := norm_sub_le (-1:ℂ) u
  rw [norm_one] at r
  rw [norm_neg,norm_one] at l
  linarith [u_bound]

theorem phase_bound (n : ℕ) : -3 ≤ (phase n).re := by
  have h : ‖phase n‖ ≤ 3 := by
    unfold phase
    apply le_trans (norm_add_le _ _)
    simp only [norm_mul,norm_neg,norm_pow,end_left,end_right,one_pow,mul_one]
    norm_num
    linarith [u_bound]
  linarith [(abs_le.mp (Complex.abs_re_le_norm (phase n))).1]

theorem derivative (n : ℕ) (z : ℂ) :
    HasDerivAt (fun w => (w-u)*F w^(n+1))
      ((2*(n:ℂ)+3)*F z^(n+1)-(2*(n:ℂ)+2)*F z^n) z := by
  have d := (hasDerivAt_id' z).sub_const u
  have p := ((d.pow 2).const_mul (3/4:ℂ)).const_sub 1
  have h := d.mul (p.pow (n+1))
  convert h using 1
  simp only [Pi.pow_apply]
  simp only [F, Nat.cast_succ, Nat.add_sub_cancel, pow_succ]
  ring

theorem integrableTerm (n : ℕ) (c : ℂ) :
    IntervalIntegrable (fun x : ℝ => c * F (x:ℂ)^n) volume (-1) 1 := by
  apply Continuous.intervalIntegrable
  unfold F
  fun_prop

theorem recurrence (n : ℕ) :
    (2*(n:ℂ)+3)*J (n+1)-(2*(n:ℂ)+2)*J n = bd (n+1) := by
  let f := fun x : ℝ => ((x:ℂ)-u)*F (x:ℂ)^(n+1)
  let g := fun x : ℝ => (2*(n:ℂ)+3)*F (x:ℂ)^(n+1) - (2*(n:ℂ)+2)*F (x:ℂ)^n
  have d : ∀ x, HasDerivAt f (g x) x := fun x => (derivative n (x:ℂ)).comp_ofReal
  have hi := integrableTerm (n+1) (2*(n:ℂ)+3)
  have hj := integrableTerm n (2*(n:ℂ)+2)
  have k := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f:=f) (f':=g) (a:=(-1:ℝ)) (b:=1) (fun x _ => d x) (hi.sub hj)
  dsimp only [g, f] at k
  rw [intervalIntegral.integral_sub hi hj,intervalIntegral.integral_const_mul,
      intervalIntegral.integral_const_mul] at k
  simpa only [Complex.ofReal_one,Complex.ofReal_neg,bd,J] using k

theorem J_zero : J 0 = 2 := by
  simp only [J,pow_zero,intervalIntegral.integral_const]
  norm_num [Complex.real_smul]

theorem norms (n : ℕ) : ‖J n‖ ≤ 4 := by
  induction n with
  | zero => rw [J_zero]; norm_num
  | succ n ih =>
    have r := sub_eq_iff_eq_add.mp (recurrence n)
    have g := norm_add_le (bd (n+1)) ((2*(n:ℂ)+2)*J n)
    rw [←r,norm_mul,norm_mul] at g
    have f (a : ℕ) : ‖(2*(n:ℂ)+a)‖ = (2*(n:ℝ)+a) := by
      have e : (2*(n:ℂ)+a) = ((2*(n:ℝ)+a:ℝ):ℂ) := by push_cast; rfl
      rw [e,Complex.norm_real,Real.norm_of_nonneg (by positivity)]
    have u := f 3
    have v := f 2
    norm_num only [Nat.cast_ofNat] at u v
    rw [u,v] at g
    apply le_of_mul_le_mul_left _ (show (0:ℝ) < 2*n + 3 by positivity)
    nlinarith [bd_bound (n+1),mul_le_mul_of_nonneg_left ih (show (0:ℝ) ≤ 2*n+2 by positivity)]

theorem real_step (n : ℕ) :
    (2*((n+1:ℕ):ℝ)+1)*(J (n+1)).re =
    (2*(n:ℝ)+1)*(J n).re+(J n).re+(phase (n+1)).re-(phase n).re := by
  have e := recurrence n
  rw [←phase_diff] at e
  have v := congrArg Complex.re e
  simp only [Complex.sub_re, Complex.mul_re, Complex.add_re, Complex.mul_im,
    Complex.add_im, Complex.natCast_re, Complex.natCast_im, Complex.re_ofNat,
    Complex.im_ofNat] at v
  push_cast
  linarith

theorem real_invariant (n : ℕ) :
    4+(phase (n+1)).re ≤ (2*((n+1:ℕ):ℝ)+1)*(J (n+1)).re := by
  induction n with
  | zero =>
    rw [real_step,phase_zero,J_zero]
    norm_num
  | succ n ih =>
    rw [real_step]
    have hl : 0 ≤ (J (n+1)).re := by
      apply nonneg_of_mul_nonneg_right _ (show (0:ℝ) < 2*((n+1:ℕ):ℝ)+1 by positivity)
      linarith [phase_bound (n+1)]
    linarith

theorem lower (n : ℕ) : 1 ≤ (2*(n:ℝ)+1)*‖J n‖ := by
  cases n with
  | zero => rw [J_zero]; norm_num
  | succ n =>
    have l := mul_le_mul_of_nonneg_left (Complex.re_le_norm (J (n+1)))
      (show (0:ℝ) ≤ 2*((n+1:ℕ):ℝ)+1 by positivity)
    linarith [real_invariant n,phase_bound (n+1)]

theorem const_root {c : ℝ} (hc : 0<c) :
    Tendsto (fun k : ℕ => c ^ ((1:ℝ)/k)) atTop (𝓝 1) := by
  have h : Tendsto (fun k : ℕ => (1:ℝ)/k) atTop (𝓝 0) :=
    tendsto_one_div_atTop_nhds_zero_nat
  have q := (tendsto_const_nhds (x:=c) (f:=atTop (α:=ℕ))).rpow h (Or.inl hc.ne')
  simpa using q

theorem growth_limit (m : ℕ) :
    Tendsto (fun k : ℕ => ‖moment (base^m) k‖ ^ ((1:ℝ)/k)) atTop (𝓝 1) := by
  simp only [eval_pow_moment]
  let c : ℝ := 2*m+1
  have cp : 0<c := by unfold c; positivity
  have a : Tendsto (fun k : ℕ => (c*(k:ℝ)) ^ ((1:ℝ)/k)) atTop (𝓝 1) := by
    have e : Tendsto (fun k : ℕ => (k:ℝ) ^ ((1:ℝ)/k)) atTop (𝓝 1) :=
      tendsto_rpow_div.comp tendsto_natCast_atTop_atTop
    have s := (const_root cp).mul e
    simp only [mul_one] at s
    refine s.congr' (Eventually.of_forall fun k => ?_)
    exact (Real.mul_rpow cp.le (Nat.cast_nonneg k)).symm
  have b : Tendsto (fun k : ℕ => (1/(c*(k:ℝ))) ^ ((1:ℝ)/k)) atTop (𝓝 1) := by
    have s := a.inv₀ (by norm_num)
    rw [inv_one] at s
    refine s.congr' (Eventually.of_forall fun k => ?_)
    dsimp
    rw [one_div (c * (k:ℝ)), Real.inv_rpow (by positivity)]
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' b (const_root (c:=4) (by norm_num))
  · filter_upwards [eventually_ge_atTop 1] with k hk
    apply Real.rpow_le_rpow (by positivity) _ (by positivity)
    have q : 1 ≤ (k:ℝ) := by exact_mod_cast hk
    apply (div_le_iff₀ (show 0 < c*(k:ℝ) by positivity)).mpr
    refine (lower (m*k)).trans ?_
    rw [mul_comm ‖J (m*k)‖]
    apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
    unfold c
    rw [Nat.cast_mul]
    linarith
  · exact Eventually.of_forall fun k => Real.rpow_le_rpow (norm_nonneg _) (norms (m*k)) (by positivity)

theorem exact_growth (m : ℕ) : growth (base^m) = 1 := (growth_limit m).limsup_eq

theorem exact_ratio (m : ℕ) : ratio (base^m) = (4/5:ℝ)^m := by
  rw [ratio,exact_growth,sup_pow,one_div,←inv_pow]
  norm_num

theorem arbitrarily_small (δ : ℝ) (hδ : 0 < δ) :
    ∃ g : ℂ[X], g ≠ 0 ∧ ratio g < δ := by
  have h : Tendsto (fun m : ℕ => (4/5:ℝ)^m) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
  obtain ⟨m,hm⟩ := (h.eventually (gt_mem_nhds hδ)).exists
  exact ⟨base^m,pow_ne m,by rw [exact_ratio]; exact hm⟩

theorem question_one : ¬ universalBound := by
  rintro ⟨δ,hδ,H⟩
  obtain ⟨g,hg,he⟩ := arbitrarily_small δ hδ
  exact (H g hg).not_ge he.le

theorem ratio_nonneg (g : ℂ[X]) : 0 ≤ ratio g := by
  apply div_nonneg
  · unfold growth
    rw [Filter.limsup_eq]
    apply Real.sInf_nonneg
    intro b h
    obtain ⟨n,hn⟩ := Filter.Eventually.exists h
    exact le_trans (Real.rpow_nonneg (norm_nonneg _) _) hn
  · unfold supNorm
    apply Real.sSup_nonneg
    rintro v ⟨x,_,rfl⟩
    exact norm_nonneg _

theorem optimal_universal : optimal = 0 := by
  have hl : ∀ y ∈ {x : ℝ | ∃ g : ℂ[X], g ≠ 0 ∧ ratio g = x}, 0 ≤ y := by
    rintro y ⟨g,_,rfl⟩
    exact ratio_nonneg g
  refine le_antisymm (le_of_not_gt ?_) (Real.sInf_nonneg hl)
  intro h
  obtain ⟨g,hg,hg'⟩ := arbitrarily_small optimal h
  have v : optimal ≤ ratio g := csInf_le ⟨_,hl⟩ ⟨g,hg,rfl⟩
  exact hg'.not_ge v

#print axioms recurrence
#print axioms lower
#print axioms growth_limit
#print axioms exact_ratio
#print axioms question_one
#print axioms optimal_universal
end FiniteWitness.Powers
end
