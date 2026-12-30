import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/-!
# A timing comparison on a rotating ellipsoid

Conditional algebra and logic used by the rational verifiers.
The table, contact search, residual bounds and astronomical approximations
are outside this file.
-/

namespace Observer
noncomputable section
open Finset
set_option maxHeartbeats 1400000

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

def proj (a b : ι → ℝ) := ∑ i, a i * b i

/-- Cauchy bound with the unit vector written out. -/
theorem unit_bound (v u : ι → ℝ) (r : ℝ)
    (hu : proj u u = 1) (hr : 0 ≤ r) (hv : proj v v ≤ r^2) :
    proj v u ≤ r := by
  let b := proj v u
  have h : 0 ≤ ∑ i, (v i - b*u i)^2 :=
    sum_nonneg fun i _ => sq_nonneg _
  have shape : ∀ i, (v i - b*u i)^2 =
      v i*v i - (2*b)*(v i*u i) + b^2*(u i*u i) :=
    fun i => by ring
  have hb : ∑ i, v i*u i = b := rfl
  unfold proj at hu hv
  simp only [shape, sum_add_distrib, sum_sub_distrib, ← mul_sum, hb, hu] at h
  change b ≤ r
  nlinarith

/-- A weighted set of necessary projections gives a lower bound on
any other projection, even with a nonzero residual vector. -/
theorem transfer (u c v : ι → ℝ) (a : κ → ι → ℝ) (weight b : κ → ℝ) (R : ℝ)
    (hu : proj u u = 1) (hR : 0 ≤ R) (he : proj v v ≤ R^2)
    (hl : ∀ j, 0 ≤ weight j) (hb : ∀ j, b j ≤ proj (a j) u)
    (hs : proj c u = (∑ j, weight j * proj (a j) u) - proj v u) :
    (∑ j, weight j * b j) - R ≤ proj c u := by
  have h1 : (∑ j, weight j * b j) ≤ ∑ j, weight j * proj (a j) u :=
    sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hb j) (hl j)
  rw [hs]
  exact sub_le_sub h1 (unit_bound v u R hu hR he)

/-- Bound a scalar function at every unit vector from a Taylor upper
inequality at a unit anchor. No definiteness of the full Hessian is needed. -/
theorem sphere_upper (u a g : ι → ℝ) (F Fa μ R : ℝ)
    (hu : proj u u = 1) (ha : proj a a = 1) (hr : 0 ≤ R)
    (hv : proj (fun i => g i - μ*a i) (fun i => g i - μ*a i) ≤ R^2)
    (ht : F ≤ Fa + (∑ i, g i * (u i-a i)) + μ/2 * ∑ i, (u i-a i)^2) :
    F ≤ Fa - proj (fun i => g i - μ*a i) a + R := by
  have h1 := unit_bound (fun i => g i - μ*a i) u R hu hr hv
  have line : ∀ i, (u i-a i)^2 =
      u i*u i + a i*a i - 2*(a i*u i) := fun i => by ring
  unfold proj at *
  simp only [line, sum_sub_distrib, sum_add_distrib, ← mul_sum, hu, ha,
    mul_sub] at ht
  simp only [sub_mul, mul_assoc, sum_sub_distrib, ← mul_sum, ha] at h1 ⊢
  linarith

theorem infeasible (f w : κ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (h : proj w f < 0) :
    ¬ (∀ i, 0 ≤ f i) := by
  intro ha
  exact not_lt_of_ge (sum_nonneg fun i _ => mul_nonneg (hw i) (ha i)) h

/-- Both horizontal components and frequency are free. The two normal
components need only lie on the same side of the ecliptic. -/
theorem normal_secant (f h x y z a b c : ℝ)
    (hf : x^2+y^2+z^2=f^2) (hh : a^2+b^2+c^2=h^2) (hp : z+c ≠ 0) :
    z-c=((f+h)*(f-h) - (x+a)*(x-a) - (y+b)*(y-b))/(z+c) := by
  apply (eq_div_iff hp).mpr
  nlinarith

/-- Exact phase secant, with the quadratic coefficient already rescaled. -/
theorem clock_secant (t f g x y v w : ℝ) (hf : f ≠ 0) :
    f*(t+x) + v*(t+x)^2 - (g*(t+y)+w*(t+y)^2) =
      (t - v*(2*t+x+y)/f*y)*(f-g) +
      (1 + v*(2*t+x+y)/f)*(f*x-g*y) + (v-w)*(t+y)^2 := by
  field_simp
  ring

/-- A sign-aligned inverse row prices every contact slack. -/
theorem deficit (w d h : κ → ℝ) (M q : ℝ)
    (hd : ∀ j, 0 ≤ d j) (hb : ∀ j, h j ≤ M*w j)
    (he : proj w d = q) : proj h d ≤ M*q := by
  have h1 := sum_le_sum (s := univ) fun i _ =>
    mul_le_mul_of_nonneg_right (hb i) (hd i)
  unfold proj at *
  simp only [mul_assoc, ← mul_sum, he] at h1
  exact h1

/-- When even the most favorable redistribution of the contact deficits
falls short, a hidden solution cannot reappear at a competitive cost. -/
theorem blocked (w d h : κ → ℝ) (M q F F₀ E : ℝ)
    (hd : ∀ j, 0 ≤ d j) (hb : ∀ j, h j ≤ M*w j)
    (he : proj w d = q)
    (hgain : F - F₀ ≤ proj h d + E) (hcut : F₀ + M*q + E < 0) :
    F < 0 := by
  linarith [deficit w d h M q hd hb he]

/-- A stationary comparison cannot be inferred by just comparing the
unconstrained radii when the best slower direction is invisible. -/
theorem visible_fast {α : Type*} (slow altitude : α → ℝ) (fast : ℝ)
    (h : ∀ x, slow x ≤ fast → altitude x < 0) :
    ∀ x, 0 ≤ altitude x → fast < slow x := by
  intro x hx
  exact lt_of_not_ge fun H => not_lt_of_ge hx (h x H)

/-- Projection of a nonpositive product bound.
The tangent to the first norm is permitted to be negative. -/
theorem solar (a b x y D L : ℝ)
    (hD : 0 ≤ D) (hxa : x ≤ a) (hyb : y ≤ b)
    (ha : 0 ≤ a) (hy : 0 ≤ y) (h : D*(a*b) ≤ L) :
    D*(x*y) ≤ L := by
  have h1 : x*y ≤ a*b := le_trans (mul_le_mul_of_nonneg_right hxa hy)
    (mul_le_mul_of_nonneg_left hyb ha)
  exact le_trans (mul_le_mul_of_nonneg_left h1 hD) h

/-- A supporting inequality for the extra polar factor on the unit sphere. -/
theorem ellipsoid (k x a r t : ℝ)
    (hk : 0 ≤ k) (hr : r^2 = 1+k*x^2) (ht : t^2 = 1+k*a^2)
    (h : 0 ≤ r*t) : 1 + k*a*x ≤ r*t := by
  have he : (r*t)^2 - (1+k*a*x)^2 = k*(x-a)^2 := by
    rw [mul_pow, hr, ht]
    ring
  nlinarith [mul_nonneg hk (sq_nonneg (x-a))]

end
end Observer

#print axioms Observer.transfer
#print axioms Observer.sphere_upper
#print axioms Observer.blocked
#print axioms Observer.ellipsoid
