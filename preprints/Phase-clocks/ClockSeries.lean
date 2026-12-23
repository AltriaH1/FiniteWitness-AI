/- The deficit in reading an odd clock from a charge polynomial that
has a negative real zero. This file uses the moment bounds and proves
the weighted Cauchy and geometric-series steps. -/
import ClockMoments
noncomputable section
namespace ClockSeries
open Finset ClockMoments
set_option maxHeartbeats 3000000

def term (z : ℝ) (r : ℕ) := z^(2*r+1)-z^(2*r+2)
def value (z : ℝ) := z/(1+z)

theorem scalar {z : ℝ} (h : |z| < 1) :
    HasSum (term z) (value z) := by
  have hz := abs_lt.mp h
  have h2 : z^2<1 := (sq_lt_one_iff_abs_lt_one z).mpr h
  have a := (hasSum_geometric_of_lt_one (sq_nonneg z) h2).mul_left (z*(1-z))
  have e : term z = fun r : ℕ => z*(1-z)*(z^2)^r := by
    funext r
    unfold term
    rw [pow_add,pow_add,pow_mul]
    ring
  have b : z*(1-z)*(1-z^2)⁻¹=value z := by
    rw [value,←div_eq_mul_inv]
    apply (div_eq_div_iff (by linarith : 1-z^2≠0) (by linarith : 1+z≠0)).mpr
    ring
  rw [e,← b]
  exact a

theorem coeff {q : ℕ} (ho : Odd q) {x u : ℝ} (hx : 0 ≤ x) (h : x ≤ 1)
    (hu : 0<u) (le : u<1) (r : ℕ) :
    (1-u)*(u/q)^(2*r+1) ≤ ∑ j ∈ range q, term (u*t q x j) r := by
  have z := moment q ho ho.pos hx h r
  have b := even_floor q ho.pos hx r
  unfold term
  simp only [mul_pow,sum_sub_distrib,← mul_sum]
  rw [pow_succ u (2*r+1),show u/(q:ℝ)=u*(1/q) by ring,mul_pow]
  have c := mul_le_mul_of_nonneg_left b (sub_nonneg.mpr le.le)
  have w := pow_pos hu (2*r+1)
  linarith only [mul_le_mul_of_nonneg_left c w.le,mul_le_mul_of_nonneg_left z w.le]

theorem boundary {q : ℕ} (hq : 0 < q) {u : ℝ} (hu : 0<u) (le : u<1) :
    HasSum (fun r : ℕ => (1-u)*(u/q)^(2*r+1)) ((1-u)*(u/q)/(1-(u/q)^2)) := by
  have hb : (1 : ℝ) ≤ q := by exact_mod_cast hq
  have h1 := div_pos hu (by linarith : 0 < (q:ℝ))
  have h2 : u/q<1 := (div_lt_one (by linarith : 0<(q:ℝ))).mpr (by linarith)
  have a := (hasSum_geometric_of_lt_one (sq_nonneg (u/q)) (pow_lt_one₀ h1.le h2
    (by decide : (2 : ℕ)≠0))).mul_left ((1-u)*(u/q))
  have e : (fun r : ℕ => (1-u)*(u/q)^(2*r+1)) =
      (fun r : ℕ => (1-u)*(u/q)*((u/q)^2)^r) := by
    funext r
    rw [pow_succ,pow_mul]
    ring
  rw [e,div_eq_mul_inv ((1-u)*(u/q))]
  exact a

theorem deficit {q : ℕ} (ho : Odd q) {x u : ℝ} (hx : 0 ≤ x) (h : x ≤ 1)
    (hu : 0<u) (le : u<1) :
    (1-u)*(u/q)/(1-(u/q)^2) ≤ ∑ j ∈ range q, value (u*t q x j) := by
  have a := boundary ho.pos hu le
  have b : HasSum (fun r : ℕ => ∑ j ∈ range q, term (u*t q x j) r)
      (∑ j ∈ range q, value (u*t q x j)) := by
    refine hasSum_sum (f:=fun j => term (u*t q x j)) ?_
    intro j hj
    apply scalar
    rw [abs_mul,abs_of_pos hu]
    exact lt_of_le_of_lt (mul_le_of_le_one_right hu.le
      (weight_le ho.pos hx j (mem_range.mp hj))) le
  exact le_of_tendsto_of_tendsto' a.tendsto_sum_nat b.tendsto_sum_nat
    fun k => sum_le_sum fun r _ => coeff ho hx h hu le r

theorem young {s p z : ℝ} (hp : 0 ≤ p) (hz : -1<z) :
    2*s*Real.sqrt p-s^2*p*(1+z) ≤ 1-value z := by
  have y : 0 < 1+z := by linarith
  rw [value,le_sub_comm,div_le_iff₀ y]
  nlinarith only [sq_nonneg (s*Real.sqrt p*(1+z)),
    sq_nonneg (s*Real.sqrt p*(1+z)-1),
    congrArg (fun v : ℝ => s^2*v*(1+z)^2) (Real.sq_sqrt hp)]

theorem cauchy {q : ℕ} (hq : 0 < q) (p : ℕ → ℝ)
    (hp : ∀ j ∈ range q, 0 ≤ p j) (m : ∑ j ∈ range q, p j=1)
    {x u : ℝ} (hx : 0 ≤ x) (hu : 0<u) (le : u<1)
    (root : ∑ j ∈ range q, p j * (-x)^j=0) :
    (∑ j ∈ range q, Real.sqrt (p j))^2 ≤ (q:ℝ)-∑ j ∈ range q, value (u*t q x j) := by
  let s := ∑ j ∈ range q, Real.sqrt (p j)
  have row (j : ℕ) (hj : j ∈ range q) :
      2*s*Real.sqrt (p j)-s^2*p j*(1+u*t q x j) ≤ 1-value (u*t q x j) := by
    apply young (hp j hj)
    have th := weight_le hq hx j (mem_range.mp hj)
    have w : |u*t q x j|<1 := by
      rw [abs_mul,abs_of_pos hu]
      exact lt_of_le_of_lt (mul_le_of_le_one_right hu.le th) le
    exact (abs_lt.mp w).1
  have h := sum_le_sum (s:=range q) row
  have z : ∑ j ∈ range q, s^2*p j*(1+u*t q x j)=s^2 := by
    have eq (j : ℕ) : s^2*p j*(1+u*t q x j)=s^2*p j+(s^2*u/S q x)*(p j*(-x)^j) := by
      unfold t
      ring
    simp only [eq,sum_add_distrib,← mul_sum,root,m,mul_one,mul_zero,add_zero]
  rw [sum_sub_distrib,sum_sub_distrib,←mul_sum,z,sum_const,card_range,nsmul_eq_mul,mul_one] at h
  dsimp only [s] at h
  linarith

theorem rational_bound {q : ℕ} (ho : Odd q) (p : ℕ → ℝ)
    (hp : ∀ j ∈ range q, 0 ≤ p j) (m : ∑ j ∈ range q, p j=1)
    {x u : ℝ} (hx : 0 ≤ x) (h : x ≤ 1) (hu : 0<u) (le : u<1)
    (root : ∑ j ∈ range q, p j * (-x)^j=0) :
    (1-u)*(u/q)/(1-(u/q)^2) ≤ (q:ℝ)-(∑ j ∈ range q, Real.sqrt (p j))^2 := by
  linarith only [cauchy ho.pos p hp m hx hu le root, deficit ho hx h hu le]

theorem optimal {q : ℕ} (ho : Odd q) (hbig : 1<q) (p : ℕ → ℝ)
    (hp : ∀ j ∈ range q, 0 ≤ p j) (m : ∑ j ∈ range q, p j=1)
    {x : ℝ} (hx : 0 ≤ x) (h : x ≤ 1)
    (root : ∑ j ∈ range q, p j * (-x)^j=0) :
    (∑ j ∈ range q, Real.sqrt (p j))^2/(q:ℝ)
      ≤ (1+Real.sqrt (1-1/(q:ℝ)^2))/2 := by
  let b := Real.sqrt (1-1/(q:ℝ)^2)
  have q1 : 1<(q:ℝ) := by exact_mod_cast hbig
  have q0 : 0<(q:ℝ) := by linarith
  have q2 : 1<(q:ℝ)^2 := by nlinarith
  have z : 0 < 1-1/(q:ℝ)^2 :=
    sub_pos.mpr ((div_lt_one (by linarith : 0<(q:ℝ)^2)).mpr q2)
  have bp : 0 < b := Real.sqrt_pos.mpr z
  have bb : b^2=1-1/(q:ℝ)^2 := Real.sq_sqrt z.le
  let u := 1/(1+b)
  have p0 : 0<1+b := by linarith
  have up : 0 < u := div_pos one_pos p0
  have ul : u < 1 := (div_lt_one p0).mpr (by linarith)
  have us : u*(1+b)=1 := div_mul_cancel₀ _ p0.ne'
  have t : (u/(q:ℝ))^2=2*u-1 := by
    have b1 : 1/(q:ℝ)^2=1-b^2 := by linarith
    rw [div_pow,show u^2/(q:ℝ)^2=u^2*(1/(q:ℝ)^2) by ring,b1]
    linarith only [congrArg (fun a : ℝ => a*a) us,congrArg (fun a : ℝ => u*a) us]
  have rel : u/(q:ℝ)=q*(1-b) := by
    have ex : u/(q:ℝ)^2=1-b := by
      rw [show u/(q:ℝ)^2=u*(1/(q:ℝ)^2) by ring,show 1/(q:ℝ)^2=1-b^2 by linarith]
      linarith only [congrArg (fun a : ℝ => a*(1-b)) us]
    rw [← ex]
    field_simp
    ring
  have f := rational_bound ho p hp m hx h up ul root
  have db : (1-u)*(u/q)/(1-(u/q)^2)=q*(1-b)/2 := by
    rw [t,rel,show 1-(2*u-1)=2*(1-u) by ring]
    have d := sub_pos.mpr ul
    field_simp
    ring
  rw [db] at f
  apply (div_le_iff₀ q0).mpr
  change _ ≤ (1+b)/2*q
  linarith

#print axioms scalar
#print axioms coeff
#print axioms boundary
#print axioms deficit
#print axioms young
#print axioms cauchy
#print axioms rational_bound
#print axioms optimal
end ClockSeries
