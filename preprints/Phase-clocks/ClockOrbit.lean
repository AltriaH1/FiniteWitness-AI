/-
Finite clock orthogonality. The column phases need only be a finite
collection of distinct complex q-th roots of unity. The physical
argument converting certain outcomes to vanished moments is separate.
-/
import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
noncomputable section
namespace ClockOrbit
set_option maxHeartbeats 1700000

variable {ι : Type} [Fintype ι]

theorem column_sum {q : ℕ} {x y : ℂ} (hx : x^q=1) (hy : y^q=1) (ne : x≠y)
    (ny : y≠0) : ∑ j ∈ Finset.range q, (x/y)^j = 0 := by
  have e : x/y-1≠0 := sub_ne_zero.mpr (fun t => ne ((div_eq_one_iff_eq ny).mp t))
  have h := geom_sum_mul (x/y) q
  rw [div_pow,hx,hy,div_one,sub_self] at h
  exact (mul_eq_zero.mp h).resolve_right e

theorem fourier_inversion {q : ℕ} (z : ι → ℂ) (p : ι → ℝ)
    (unity : ∀ i, z i ^ q = 1) (nz : ∀ i, z i ≠ 0)
    (inj : Function.Injective z) (i : ι) :
    (∑ t ∈ Finset.range q,
      (∑ k, (p k : ℂ)*z k^t)/(z i)^t) = (p i : ℂ)*(q : ℂ) := by
  have distrib (f : ι → ℂ) (a : ℂ) : (∑ j, f j) / a = ∑ j, f j / a := by
    simp only [div_eq_mul_inv, Finset.sum_mul]
  simp_rw [distrib,mul_div_assoc,← div_pow]
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum]
  rw [Finset.sum_eq_single i]
  · simp [div_self (nz i)]
  · intro j _ hne
    rw [column_sum (unity j) (unity i) (fun e => hne (inj e)) (nz i),mul_zero]
  · simp

theorem forced_population {q : ℕ} (hq : 0 < q) (z : ι → ℂ) (p : ι → ℝ)
    (unity : ∀ i, z i ^ q = 1) (nz : ∀ i, z i ≠ 0)
    (inj : Function.Injective z) (total : ∑ i, p i=1)
    (vanish : ∀ j, 0<j → j<q → ∑ i, (p i : ℂ)*z i^j = 0) (i : ι) :
    p i*(q : ℝ)=1 := by
  have t := fourier_inversion z p unity nz inj i
  rw [Finset.sum_eq_single 0] at t
  · simp only [pow_zero,mul_one,div_one,← Complex.ofReal_sum,total,Complex.ofReal_one] at t
    exact_mod_cast t.symm
  · intro j hj ne
    rw [vanish j (Nat.pos_of_ne_zero ne) (Finset.mem_range.mp hj),zero_div]
  · intro h
    exact (h (Finset.mem_range.mpr hq)).elim

theorem orthogonality {u v w t : ℝ} (split : t ≤ u+v)
    (a : u^2 ≤ w) {b : ℝ} (z : v^2 ≤ b) : t ≤ 0 ∨ t^2 ≤ 2*(w+b) := by
  rcases le_or_gt t 0 with h|h
  · exact Or.inl h
  · right
    nlinarith [sq_nonneg (u-v)]

theorem two_parts {s x y e f : ℝ} (hs : 0 ≤ s)
    (split : s ≤ x+y) (he : 0 ≤ e) (hf : 0 ≤ f)
    (hx : x^2 ≤ (1-e)*f) (hy : y^2 ≤ e*(1-f)) : s^2 ≤ 2*(e+f) := by
  have xx : x^2 ≤ f := by nlinarith
  have yy : y^2 ≤ e := by nlinarith
  nlinarith [sq_nonneg (x-y)]

theorem linear_error {e0 e1 e3 e5 r1 r3 r5 H : ℝ}
    (h : H=2*(r1^2+r3^2+r5^2))
    (h1 : r1^2 ≤ 2*(e0+e1)) (h3 : r3^2 ≤ 2*(e0+e3))
    (h5 : r5^2 ≤ 2*(e0+e5)) (lo : 0.0098312 ≤ H) :
    0.0098312 ≤ 4*(3*e0+e1+e3+e5) := by linarith

theorem robust {e0 e1 e3 e5 : ℝ}
    (h : 0.0098312 ≤ 4*(3*e0+e1+e3+e5))
    (a : e0≤0.000409) (b : e1≤0.000409)
    (c : e3≤0.000409) (d : e5≤0.000409) : False := by linarith

theorem near_uniform {p v : ι → ℝ} :
    2*(∑ i, v i * p i) - (∑ i, (v i)^2) ≤ ∑ i, (p i)^2 := by
  rw [Finset.mul_sum,← Finset.sum_sub_distrib]
  exact Finset.sum_le_sum fun i _ => by nlinarith [sq_nonneg (p i-v i)]

#print axioms column_sum
#print axioms fourier_inversion
#print axioms forced_population
#print axioms orthogonality
#print axioms two_parts
#print axioms linear_error
#print axioms robust
#print axioms near_uniform
end ClockOrbit
