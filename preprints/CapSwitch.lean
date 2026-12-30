import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/-!
# Two visits, two cycle counts

Generic parts of the proof. The radius variable in the KKT system is the
cap cosine. In the growth bound d denotes a chord, not an angle.
The public Python programs verify the data-dependent hypotheses.
-/

namespace CapSwitch
noncomputable section
open Finset
set_option maxHeartbeats 1400000

/-- An upper witness on the largest calendar and a lower witness on its
mandatory subset suffice at every intermediate sample, with perturbations. -/
theorem squeeze (bottom top trial low high e : ℝ)
    (hl : bottom - e ≤ low) (ht : high ≤ top + e)
    (hac : trial ≤ high) (sep : top + 2*e < bottom) :
    trial < low := by linarith

/-- Affine lower lines in cos(theta) versus a convex combination of
upper witnesses plus an error scaled by u(1-u). -/
theorem bridge (a b x y l r u E : ℝ)
    (hu : 0 ≤ u) (hv : u ≤ 1) (hE : 0 ≤ E)
    (h0 : l + E/4 < a + b*x) (h1 : r + E/4 < a + b*y) :
    (1-u)*l + u*r + u*(1-u)*E < a + b*((1-u)*x+u*y) := by
  have hq : u*(1-u)*E ≤ E/4 := by
    nlinarith only [mul_nonneg (sq_nonneg (u-1/2)) hE]
  by_cases eq : u = 0
  · subst u
    linarith
  have k := mul_lt_mul_of_pos_left h1 (lt_of_le_of_ne hu (Ne.symm eq))
  have m := mul_le_mul_of_nonneg_left h0.le (sub_nonneg.mpr hv)
  linarith only [k,m,hq]

/-- Exact interpolation error for the product of two scalars. -/
theorem bilinear (a b c d u : ℝ) :
    ((1-u)*a+u*b)*((1-u)*c+u*d) - ((1-u)*a*c+u*b*d) =
      -u*(1-u)*(b-a)*(d-c) := by ring

/-- Signed expansion with first derivatives taken at the proposed root.
r is the change in the delay, k is 4/T² and z is the frequency change. -/
theorem quadratic (s r f v k z b : ℝ) :
    ((f+z)*(s+r)+k*(v+b)*(s+r)^2) - (f*s+k*v*s^2) =
      z*s+k*b*s^2+(f+2*k*v*s)*r+(z*r+2*k*b*s*r+k*(v+b)*r^2) := by
  ring

/-- Exact secant, suitable for a six-contact interior solution. -/
theorem secant (s t f v k z b : ℝ) :
    ((f+z)*t+k*(v+b)*t^2) - (f*s+k*v*s^2) =
      z*t+k*b*t^2+(f+k*v*(s+t))*(t-s) := by ring

/-- A nonnegative cap multiplier can only increase the cost of leaving
the support point. The first triple is the support, the next a competitor. -/
theorem cap_loss (x y z a b c p q r L M d : ℝ)
    (h₁ : x^2+y^2+z^2=1) (h₂ : a^2+b^2+c^2=1)
    (hd : d^2=(a-x)^2+(b-y)^2+(c-z)^2)
    (hc : p*x+q*y+r*z ≤ p*a+q*b+r*c) (hm : 0 ≤ M) :
    (L*x-M*p)*(a-x)+(L*y-M*q)*(b-y)+(L*z-M*r)*(c-z) ≤ -L*d^2/2 := by
  have hs : x*(a-x)+y*(b-y)+z*(c-z) = -(d^2)/2 := by
    linarith only [h₁,h₂,hd]
  linarith only [congrArg (fun t => L*t) hs, mul_le_mul_of_nonneg_left hc hm]

variable {ι : Type*} [Fintype ι]

/-- When a fit cannot worsen, nonnegative contact deficits have a
weighted budget. Here s is the signed linear gain and e its signed error. -/
theorem support_budget (w s e : ι → ℝ) (L d E : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hn : ∑ i, w i = 1)
    (he : ∀ i, e i ≤ E)
    (hs : ∑ i, w i*s i ≤ -L*d^2/2) :
    (∑ i, w i * (s i + e i)) + L*d^2/2 ≤ E := by
  have hbound : (∑ i, w i*e i) ≤ ∑ i, w i*E := by
    apply sum_le_sum
    exact fun i _ => mul_le_mul_of_nonneg_left (he i) (hw i)
  rw [← sum_mul, hn, one_mul] at hbound
  simp only [mul_add, sum_add_distrib]
  linarith

/-- Obtain the two scalar bounds simultaneously from a contact budget. -/
theorem contact (w e : ι → ℝ) (L d E : ℝ)
    (hw : ∀ i, 0 < w i) (he : ∀ i, 0 ≤ e i)
    (hL : 0 ≤ L)
    (h : (∑ i, w i*e i) + L*d^2/2 ≤ E) :
    L*d^2/2 ≤ E ∧ ∀ i, e i ≤ E/w i := by
  have hn : ∀ i ∈ (univ : Finset ι), 0 ≤ w i*e i :=
    fun i _ => mul_nonneg (hw i).le (he i)
  constructor
  · linarith only [h, sum_nonneg hn]
  intro i
  have ht : w i*e i ≤ ∑ j, w j*e j :=
    single_le_sum hn (mem_univ i)
  rw [le_div_iff₀ (hw i)]
  linarith only [ht,h,mul_nonneg hL (sq_nonneg d)]

/-- Global rigidity on an active cap.
M bounds the change of the three nonsky coordinates, I is the inverse
norm, G is the sky column bound, W = 1+1/minweight. No locality assumption
on the competitor is needed other than the stated chord diameter. -/
theorem rigidity (M d E L A B I G W : ℝ)
    (hd : 0 ≤ d) (hdiam : d ≤ 1/4)
    (hM : 0 ≤ M) (hE : 0 ≤ E) (hA : 0 ≤ A) (hI : 0 ≤ I) (hW : 0 ≤ W)
    (hg : L*d^2/2 ≤ E)
    (hr : E ≤ A*M*d+B*d^2)
    (hi : M ≤ I*(G*d+W*E))
    (hp : 0 < 1-A*I*W/4)
    (hc : 2*(A*I*G+B) < L*(1-A*I*W/4)) :
    d = 0 ∧ M = 0 ∧ E = 0 := by
  have h1 := mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left hi hA) hd
  have h2 := mul_le_mul_of_nonneg_left hdiam
    (show 0 ≤ A*I*W*E by positivity)
  have h3 : (1-A*I*W/4)*E ≤ (A*I*G+B)*d^2 := by
    linarith only [hr,h1,h2]
  have h4 := mul_le_mul_of_nonneg_left hg hp.le
  have dz : d=0 := by
    by_contra hne
    have h5 := mul_lt_mul_of_pos_right hc (sq_pos_of_ne_zero hne)
    linarith only [h3,h4,h5]
  have ez : E=0 := by
    rw [dz] at hr
    linarith
  rw [dz,ez] at hi
  exact ⟨dz,by linarith,ez⟩

/-- At a regular KKT solution, differentiating the contact equations,
unit norm and cap constraint gives the cap multiplier as value slope. -/
theorem slope (w p c : ι → ℝ) (h L M nn nd : ℝ)
    (hp : ∑ i, w i * p i = 1)
    (he : ∀ i, c i + h * p i = 0)
    (hm : ∑ i, w i*c i = L*nn-M*nd)
    (hn : nn = 0) (hd : nd = 1) :
    h = M := by
  have ht : ∑ i, w i*(c i+h*p i) = 0 := by
    apply sum_eq_zero
    intro i _
    rw [he i, mul_zero]
  have hdistr : ∀ i, w i*(c i+h*p i) = w i*c i + h*(w i*p i) :=
    fun i => by ring
  simp only [hdistr, sum_add_distrib, ← mul_sum, hm, hp, hn, hd] at ht
  linarith

/-- Transverse crossing on a closed interval. Use increasing cosine order,
with B the winner for the larger angular radius. -/
theorem one_crossing (A B m n : ℝ → ℝ) (a b : ℝ)
    (hab : a < b)
    (hcA : ContinuousOn A (Set.Icc a b)) (hcB : ContinuousOn B (Set.Icc a b))
    (hA : ∀ t ∈ interior (Set.Icc a b), HasDerivAt A (m t) t)
    (hB : ∀ t ∈ interior (Set.Icc a b), HasDerivAt B (n t) t)
    (hm : ∀ t ∈ interior (Set.Icc a b), m t < n t)
    (hl : B a < A a) (hr : A b < B b) :
    ∃! t : ℝ, t ∈ Set.Icc a b ∧ B t = A t := by
  let g : ℝ → ℝ := fun t => B t - A t
  have hg : ContinuousOn g (Set.Icc a b) := hcB.sub hcA
  have hmono : StrictMonoOn g (Set.Icc a b) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc a b) hg
    intro t ht
    have hh : HasDerivAt g (n t - m t) t := (hB t ht).sub (hA t ht)
    rw [hh.deriv]
    exact sub_pos.mpr (hm t ht)
  have hin : (0:ℝ) ∈ Set.Icc (g a) (g b) :=
    ⟨(sub_nonpos.mpr hl.le), (sub_nonneg.mpr hr.le)⟩
  obtain ⟨t,ht,he⟩ := intermediate_value_Icc hab.le hg hin
  refine ⟨t, ⟨ht, sub_eq_zero.mp he⟩, ?_⟩
  intro y hy
  exact hmono.injOn hy.1 ht ((sub_eq_zero.mpr hy.2).trans he.symm)

#print axioms rigidity
#print axioms one_crossing

end
end CapSwitch
