import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Ring.Finset

noncomputable section
namespace FWLottery
open Finset
set_option maxHeartbeats 1200000


def width (D m : ℕ) := m * (D*(D-1)/m)

def Large (D a : ℕ) : Prop := D < 2*a ∧ a ≤ D

theorem coprime_step {a b : ℕ} (ha : 0<a) (hc : Nat.Coprime a b) (t : ℕ) :
    ∃ n : ℕ, n<a ∧ b*n ≡ t [MOD a] := by
  let f : ℕ → ℕ := fun i => (b*i)%a
  have inR (i : ℕ) : f i ∈ range a := mem_range.mpr (Nat.mod_lt _ ha)
  have inj : Set.InjOn f (↑(range a)) := by
    intro i hi j hj h
    have eq : b*i ≡ b*j [MOD a] := h
    exact (Nat.ModEq.cancel_left_of_coprime hc eq).eq_of_lt_of_lt
      (mem_range.mp hi) (mem_range.mp hj)
  have sur := Finset.surjOn_of_injOn_of_card_le f (s := range a) (t := range a)
    (fun i _ => inR i) inj le_rfl
  obtain ⟨n,hn,h⟩ := sur (show t%a ∈ range a from mem_range.mpr (Nat.mod_lt _ ha))
  exact ⟨n,mem_range.mp hn,h⟩

theorem gcd_step {a b t : ℕ} (ha : 0<a) (ht : Nat.gcd a b ∣ t) :
    ∃ n : ℕ, (n+1) * Nat.gcd a b ≤ a ∧ b*n ≡ t [MOD a] := by
  let g := Nat.gcd a b
  have hg : 0<g := Nat.gcd_pos_of_pos_left b ha
  have e : g*(a/g)=a := Nat.mul_div_cancel' (Nat.gcd_dvd_left a b)
  have ep : 0<a/g := by
    by_contra! h
    rw [Nat.eq_zero_of_le_zero h,mul_zero] at e
    omega
  obtain ⟨n,hn,he⟩ := coprime_step ep (Nat.coprime_div_gcd_div_gcd hg) (t/g)
  refine ⟨n, (Nat.le_div_iff_mul_le hg).mp hn, ?_⟩
  have r : g * (b/g*n) ≡ g*(t/g) [MOD g*(a/g)] := by
    unfold Nat.ModEq
    rw [Nat.mul_mod_mul_left, Nat.mul_mod_mul_left]
    exact congrArg (g * ·) he
  rw [← mul_assoc, Nat.mul_div_cancel' (show g ∣ b from Nat.gcd_dvd_right a b),
    Nat.mul_div_cancel' ht, e] at r
  exact r

theorem width_est {D m : ℕ} (hD : 2≤D) (hm : Large D m) :
    (D-1)*(D-1) ≤ width D m ∧ width D m ≤ D*(D-1) ∧ 0 < width D m ∧
    m ∣ width D m := by
  obtain ⟨hm,hm'⟩ := hm
  have hd : D - 1 + 1 = D := by omega
  have h := Nat.mod_add_div (D*(D-1)) m
  have j := Nat.mod_lt (D*(D-1)) (show 0<m by omega)
  refine ⟨?_,?_,?_,Nat.dvd_mul_right m _⟩ <;> unfold width
  · nlinarith [congrArg (fun x => x*(D-1)) hd]
  · omega
  · nlinarith [show 1≤D-1 by omega]

theorem width_divisor {D m a : ℕ} (hD : 2≤D) (hm : Large D m)
    (ha : Large D a) (hne : a≠m) : a≤D*(D-1)/m := by
  unfold Large at *
  rw [Nat.le_div_iff_mul_le (by omega)]
  rcases lt_or_gt_of_ne hne with t|t
  · rw [mul_comm]
    exact Nat.mul_le_mul hm.2 (by omega)
  · exact Nat.mul_le_mul ha.2 (by omega)

theorem pad_large {D a : ℕ} (ap : 0<a) (ha : a≤D) :
    Large D (a*(D/a)) ∧ a ∣ a*(D/a) := by
  have u := Nat.mod_add_div D a
  have h := Nat.mod_lt D ap
  have k : 1≤D/a := (Nat.le_div_iff_mul_le ap).mpr (by simpa using ha)
  have r : a≤a*(D/a) := by simpa using Nat.mul_le_mul_left a k
  exact ⟨⟨by omega,by omega⟩,Nat.dvd_mul_right _ _⟩

theorem pair_product {D a b : ℕ} (ha : Large D a) (hb : Large D b) (ne : a≠b) :
    (a-1)*b ≤ (D-1)*(D-1) := by
  unfold Large at *
  by_cases h : b=D
  · subst b
    have h1 : a-1+1=a := by omega
    have h2 : D-1+1=D := by omega
    nlinarith [show a≤D-1 by omega]
  · exact Nat.mul_le_mul (by omega) (by omega)

theorem width_three {D m : ℕ} (hd : 6≤D) (hm : Large D m) :
    3*D*D ≤ 4*width D m := by
  by_cases t : 8≤D
  · have e : D-1+1=D := by omega
    nlinarith [(width_est (by omega) hm).1]
  · unfold Large at hm
    obtain ⟨m1,m2⟩ := hm
    interval_cases D <;> interval_cases m <;> first | omega | decide

theorem split_modulus {D a b : ℕ} (ha : Large D a) (hb : Large D b) (hne : a≠b) :
    2*Nat.gcd a b ≤ a := by
  by_contra! e
  unfold Large at *
  have r : a = Nat.gcd a b :=
    Nat.eq_of_dvd_of_lt_two_mul (by omega) (Nat.gcd_dvd_left a b) e
  have s : a ∣ b := r.symm ▸ Nat.gcd_dvd_right a b
  exact hne (Nat.eq_of_dvd_of_lt_two_mul (by omega) s (by omega)).symm

theorem small_coprime {D a b : ℕ} (ha : Large D a) (hb : Large D b)
    (hne : a≠b) (hg : 1<Nat.gcd a b) : 6≤D := by
  by_contra! hd
  unfold Large at *
  obtain ⟨a1,a2⟩ := ha
  obtain ⟨b1,b2⟩ := hb
  interval_cases D <;> interval_cases a <;> interval_cases b <;> first | omega | revert hg; decide

#print axioms coprime_step
#print axioms gcd_step
#print axioms width_est
#print axioms width_divisor
#print axioms pad_large
#print axioms pair_product
#print axioms width_three
#print axioms split_modulus
#print axioms small_coprime

end FWLottery
