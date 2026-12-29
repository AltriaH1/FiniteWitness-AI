import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/-!
Parity for the normalized signed readings and a sharp limiting scalar
optimization. The input to that optimization is the transformed list.
No smoothness or gravity estimates are assumed or proved in this file.
-/
namespace NorthParity
noncomputable section
set_option maxHeartbeats 1500000
variable {ι : Type*}

theorem odd_cube (s : Finset ι) (x : ι → ℝ)
    (bounds : ∀ i ∈ s, -1 ≤ x i ∧ x i ≤ 1)
    (t : ℤ) (odd : ∃ k : ℤ, (s.card : ℤ) + t = 2*k+1) :
    1 ≤ (∑ i ∈ s, (1-(x i)^2)) + ((t:ℝ)+∑ i ∈ s, x i)^2 := by
  classical
  induction s using Finset.induction_on generalizing t with
  | empty =>
    rcases odd with ⟨k,hk⟩
    simp only [Finset.card_empty, Nat.cast_zero, zero_add] at hk
    simp only [Finset.sum_empty, zero_add, add_zero]
    have ht : t ≤ -1 ∨ 1 ≤ t := by omega
    rcases ht with ht|ht
    · have he : (t:ℝ) ≤ -1 := by exact_mod_cast ht
      nlinarith
    · have he : (1:ℝ) ≤ t := by exact_mod_cast ht
      nlinarith
  | @insert i s hi ih =>
    have hb := bounds i (Finset.mem_insert_self i s)
    have hbs : ∀ j ∈ s, -1 ≤ x j ∧ x j ≤ 1 :=
      fun j hj => bounds j (Finset.mem_insert_of_mem hj)
    rcases odd with ⟨k,hk⟩
    rw [Finset.card_insert_of_notMem hi, Nat.cast_add, Nat.cast_one] at hk
    rw [Finset.sum_insert hi,Finset.sum_insert hi]
    by_cases h : 0 ≤ (t:ℝ)+∑ j ∈ s, x j
    · have a := ih hbs (t-1) ⟨k-1,by omega⟩
      simp only [Int.cast_sub, Int.cast_one] at a
      have z := mul_nonneg h (show 0 ≤ 1+x i by linarith [hb.1])
      linarith only [a,z]
    · have a := ih hbs (t+1) ⟨k,by omega⟩
      simp only [Int.cast_add, Int.cast_one] at a
      have z := mul_nonneg (neg_nonneg.mpr (le_of_not_ge h)) (sub_nonneg.mpr hb.2)
      linarith only [a,z]

def signReading (x : ℝ) : ℝ := (3*x-x^3)/2

theorem split (x : ℝ) :
    (x^2-1)^2 = 1-(signReading x)^2 + x^2*(x^2-1)^2/4 := by
  unfold signReading
  ring

theorem unit_loss (s : Finset ι) (x : ι → ℝ)
    (odd : ∃ k : ℤ, (s.card : ℤ) = 2*k+1)
    (b : ∀ i ∈ s, -1 ≤ signReading (x i) ∧ signReading (x i) ≤ 1) :
    1 + (∑ i ∈ s, (x i)^2*((x i)^2-1)^2/4) ≤
    (∑ i ∈ s, ((x i)^2-1)^2) + (∑ i ∈ s, signReading (x i))^2 := by
  have a := odd_cube s (fun i => signReading (x i)) b 0 (by simpa using odd)
  simp only [Int.cast_zero,zero_add] at a
  have eq : (∑ i ∈ s, ((x i)^2-1)^2) =
      (∑ i ∈ s, (1-(signReading (x i))^2))+
      (∑ i ∈ s, (x i)^2*((x i)^2-1)^2/4) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun i _ => split (x i))
  linarith only [a,eq]

def D (l : ℝ) := 225+128*l
def rate (l : ℝ) := 9600 / D l

theorem balance {l m n r H : ℝ} (hl : 0 ≤ l) (hr : 0 ≤ r)
    (hb : n^2 ≤ l*r) (he : H+3*m/2 = 4*n/5) :
    rate l * H^2 ≤ 96*m^2+48*r := by
  have hd : 0 < D l := by unfold D; positivity
  unfold rate
  rw [div_mul_eq_mul_div,div_le_iff₀ hd]
  rw [show H=4*n/5-3*m/2 by linarith only [he]]
  unfold D
  rcases eq_or_lt_of_le hl with h|h
  · subst l
    have hn : n = 0 := by nlinarith
    rw [hn]
    linarith only [hr]
  · apply le_of_mul_le_mul_left _ h
    have a := mul_nonneg (show 0 ≤ 10800+6144*l by positivity) (sub_nonneg.mpr hb)
    linarith only [a,sq_nonneg (16*l*m+15*n)]

theorem exact_lower (s : Finset ι) (x : ι → ℝ)
    (odd : ∃ k : ℤ, (s.card : ℤ) = 2*k+1)
    (b : ∀ i ∈ s, -1 ≤ x i ∧ x i ≤ 1)
    {l m n r : ℝ} (hl : 0 ≤ l) (hr : 0 ≤ r)
    (hb : n^2 ≤ l*r) (he : (∑ i ∈ s, x i)+3*m/2 = 4*n/5) :
    min 11 (rate l) ≤ 11*(∑ i ∈ s, (1-(x i)^2)) + 96*m^2+48*r := by
  have hc := odd_cube s x b 0 (by simpa using odd)
  simp only [Int.cast_zero,zero_add] at hc
  have hp : 0 ≤ min 11 (rate l) := le_min (by norm_num) (by unfold rate D; positivity)
  have he1 := balance hl hr hb he
  have ha : 0 ≤ ∑ i ∈ s, (1-(x i)^2) := by
    apply Finset.sum_nonneg
    intro i hi
    rcases b i hi with ⟨p,q⟩
    nlinarith
  have ht := mul_le_mul_of_nonneg_left hc hp
  have u := mul_le_mul_of_nonneg_right (min_le_left 11 (rate l)) ha
  have v := mul_le_mul_of_nonneg_right (min_le_right 11 (rate l))
    (sq_nonneg (∑ i ∈ s, x i))
  linarith only [ht,u,v,he1]

theorem branch {l : ℝ} (hl : 0 ≤ l) :
    (11 ≤ rate l ↔ l ≤ 7125/1408) := by
  have hd : 0 < D l := by unfold D; positivity
  unfold rate
  rw [le_div_iff₀ hd]
  unfold D
  constructor <;> intro h <;> linarith

theorem attain {l : ℝ} (hl : 0 ≤ l) :
    ∃ m n r : ℝ, 0 ≤ r ∧ n^2 = l*r ∧ 1+3*m/2 = 4*n/5 ∧ 96*m^2+48*r = rate l := by
  have hd : 0 < D l := by unfold D; positivity
  refine ⟨-150/D l,160*l/D l,25600*l/(D l)^2,by positivity,?_,?_,?_⟩
  · field_simp
    ring
  · field_simp
    unfold D
    ring
  · unfold rate
    field_simp
    unfold D
    ring

#print axioms NorthParity.odd_cube
#print axioms NorthParity.unit_loss
#print axioms NorthParity.exact_lower
#print axioms NorthParity.branch
#print axioms NorthParity.attain

end
end NorthParity
