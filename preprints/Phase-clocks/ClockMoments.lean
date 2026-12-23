/- Finite moment comparison for geometric and alternating weights.
   A charged odd clock with a negative real zero cannot be read
   as accurately as an arbitrary q-dimensional phase orbit. -/
import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
noncomputable section
namespace ClockMoments
set_option maxHeartbeats 2500000
open Finset

def S (q : ℕ) (x : ℝ) := ∑ j ∈ range q, x^j
def t (q : ℕ) (x : ℝ) (j : ℕ) := (-x)^j / S q x

theorem mass (q : ℕ) (hq : 0 < q) {x : ℝ} (hx : 0 ≤ x) : 1 ≤ S q x := by
  have w : x^0 ≤ S q x := single_le_sum (f:=fun j => x^j)
    (fun j _ => pow_nonneg hx j) (mem_range.mpr hq)
  simpa using w

theorem weight_le {q : ℕ} (hq : 0 < q) {x : ℝ} (hx : 0 ≤ x)
    (j : ℕ) (hj : j<q) : |t q x j| ≤ 1 := by
  have h := mass q hq hx
  rw [t,abs_div,abs_pow,abs_neg,abs_of_nonneg hx,abs_of_nonneg (by linarith : 0 ≤ S q x)]
  apply (div_le_one (by linarith : 0 < S q x)).mpr
  exact single_le_sum (f:=fun i => x^i) (fun i _ => pow_nonneg hx i) (mem_range.mpr hj)

theorem kernel {x y : ℝ} (h : 0 ≤ y) (hy : y ≤ x) (hx : x ≤ 1)
    {i j : ℕ} (hij : i ≤ j) : 0 ≤ (y^i-y^j)*(y^i*x^j-y^j*x^i) := by
  have x0 := h.trans hy
  have p := pow_le_pow_of_le_one h (hy.trans hx) hij
  apply mul_nonneg (sub_nonneg.mpr p)
  rw [← Nat.add_sub_of_le hij]
  apply sub_nonneg.mpr
  rw [pow_add,pow_add]
  have a := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ h hy (j-i))
    (mul_nonneg (pow_nonneg h i) (pow_nonneg x0 i))
  linarith

theorem ordered (q : ℕ) {x y : ℝ} (h : 0 ≤ y) (hy : y ≤ x) (hx : x ≤ 1) :
    S q (x*y)*S q y ≤ S q x*S q (y^2) := by
  let d (i j : ℕ) := x^i*(y^2)^j-(x*y)^i*y^j
  have pair : ∀ i j, 0 ≤ d i j + d j i := by
    intro i j
    have z : 0 ≤ (y^i-y^j)*(y^i*x^j-y^j*x^i) := by
      rcases le_total i j with hi|hi
      · exact kernel h hy hx hi
      · linarith [kernel h hy hx hi]
    dsimp [d]
    have ex (u : ℕ) : (y^2)^u=(y^u)^2 := by rw [←pow_mul,Nat.mul_comm,pow_mul]
    simp only [mul_pow,ex]
    linarith
  have a : 0 ≤ ∑ i ∈ range q, ∑ j ∈ range q, (d i j + d j i) :=
    sum_nonneg fun i _ => sum_nonneg fun j _ => pair i j
  have b : ∑ i ∈ range q, ∑ j ∈ range q, d i j =
      S q x*S q (y^2)-S q (x*y)*S q y := by
    unfold d S
    simp only [sum_sub_distrib,← mul_sum,← sum_mul]
  have c : ∑ i ∈ range q, ∑ j ∈ range q, d j i =
      ∑ i ∈ range q, ∑ j ∈ range q, d i j := by rw [sum_comm]
  simp only [sum_add_distrib] at a
  rw [c,b] at a
  linarith

theorem geometric (q : ℕ) (ho : Odd q) {y : ℝ} (hy : 0 ≤ y) :
    S q (y^2)=S q y*S q (-y) := by
  have a : S q (-y)*(y+1)=y^q+1 := by
    have h := geom_sum_mul (-y) q
    rw [ho.neg_pow] at h
    unfold S
    linarith
  apply mul_right_cancel₀ (by linarith : y+1≠0)
  rw [mul_assoc,a]
  by_cases h : y=1
  · subst y
    simp [S]
  apply mul_right_cancel₀ (sub_ne_zero.mpr h)
  rw [mul_assoc,mul_assoc (S q y),show (y+1)*(y-1)=y^2-1 by ring]
  unfold S
  rw [geom_sum_mul,show (y^q+1)*(y-1)=(y-1)*(y^q+1) by ring,←mul_assoc,geom_sum_mul]
  rw [← pow_mul,Nat.mul_comm,pow_mul]
  ring

theorem moment (q : ℕ) (ho : Odd q) (hq : 0 < q) {x : ℝ}
    (hx : 0 ≤ x) (le : x ≤ 1) (r : ℕ) :
    ∑ j ∈ range q, (t q x j)^(2*r+2) ≤ ∑ j ∈ range q, (t q x j)^(2*r+1) := by
  let y := x^(2*r+1)
  have py : 0 ≤ y := pow_nonneg hx _
  have p := mass q hq py
  have m := mass q hq hx
  have hy : y ≤ x := by
    have h := pow_le_pow_of_le_one hx le (show 1 ≤ 2*r+1 by omega)
    simpa [y] using h
  have h := ordered q py hy le
  rw [geometric q ho py,← mul_assoc, mul_comm (S q x) (S q y),mul_assoc,
    mul_comm (S q y)] at h
  have h' : S q (x*y) ≤ S q x*S q (-y) :=
    le_of_mul_le_mul_right h (by linarith : 0 < S q y)
  have e (k : ℕ) :
      (∑ j ∈ range q, (t q x j)^k)=S q ((-x)^k)/(S q x)^k := by
    have pair (j : ℕ) : ((-x)^j)^k=((-x)^k)^j := by rw [←pow_mul,Nat.mul_comm,pow_mul]
    unfold t S
    simp only [div_pow,pair]
    simp only [div_eq_mul_inv,sum_mul]
  have h1 : (-x)^(2*r+1)= -y := (odd_two_mul_add_one r).neg_pow x
  have h2 : (-x)^(2*r+2)=x*y := by
    rw [pow_succ _ (2*r+1),h1]
    ring
  rw [e,e,h1,h2,pow_succ (S q x) (2*r+1)]
  have ms : 0<S q x := by linarith
  have p0 := pow_pos ms (2*r+1)
  apply (div_le_div_iff₀ (mul_pos p0 ms) p0).mpr
  linarith only [mul_le_mul_of_nonneg_right h' p0.le]

theorem even_floor (q : ℕ) (hq : 0 < q) {x : ℝ} (hx : 0 ≤ x) (r : ℕ) :
    (1/(q : ℝ))^(2*r+1) ≤ ∑ j ∈ range q, (t q x j)^(2*r+2) := by
  let v (j : ℕ) := x^j / S q x
  have s := mass q hq hx
  have hpos : 0 < S q x := by linarith
  have qpos : 0 < (q : ℝ) := by exact_mod_cast hq
  have sv : (∑ j ∈ range q, v j) = 1 := by
    simp only [v,div_eq_mul_inv,← sum_mul]
    exact mul_inv_cancel₀ hpos.ne'
  have bern (j : ℕ) :
      1 + ((2*r+2 : ℕ) : ℝ)*((q : ℝ)*v j-1) ≤
        (q : ℝ)^(2*r+2)*(t q x j)^(2*r+2) := by
    have p : 0 ≤ v j := div_nonneg (pow_nonneg hx _) hpos.le
    have z := one_add_mul_le_pow (a:=(q:ℝ)*v j-1)
        (by linarith [mul_nonneg qpos.le p]) (2*r+2)
    have eq : (t q x j)^(2*r+2)=(v j)^(2*r+2) := by
      have e : |t q x j|=v j := by
        rw [t,abs_div,abs_pow,abs_neg,abs_of_nonneg hx,abs_of_pos hpos]
      rw [←e,←abs_pow, abs_of_nonneg ((show Even (2*r+2) from
        ⟨r+1,by omega⟩).pow_nonneg _)]
    rw [eq,← mul_pow]
    rwa [show (1 : ℝ)+(q*v j-1)=q*v j by ring] at z
  have w := sum_le_sum (s:=range q) (fun j _ => bern j)
  simp only [sum_add_distrib,← mul_sum,sum_sub_distrib,sv,sum_const,card_range,
    nsmul_eq_mul,mul_one,sub_self,mul_zero,add_zero] at w
  rw [div_pow,one_pow,div_le_iff₀ (pow_pos qpos _)]
  have y := le_of_mul_le_mul_left
    (show (q:ℝ)*1 ≤ q*((∑ j ∈ range q, (t q x j)^(2*r+2))*(q:ℝ)^(2*r+1)) by
      rw [pow_succ (q:ℝ) (2*r+1)] at w
      linarith only [w]) qpos
  exact y

#print axioms mass
#print axioms weight_le
#print axioms kernel
#print axioms ordered
#print axioms geometric
#print axioms moment
#print axioms even_floor
end ClockMoments
