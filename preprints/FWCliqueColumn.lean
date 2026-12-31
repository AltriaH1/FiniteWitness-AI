import FWCliqueWindow
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Choose.Bounds

/-! An integer proof of a sparse column's bit budget. Use a
weighted product to count low-cardinality subsets. -/
namespace CliqueRange
open Finset
set_option maxHeartbeats 2400000

theorem ratio_step (R i : ℕ) :
    R * (R+1)^i ≤ R * R^i + i * (R+1)^i := by
  induction i with
  | zero => simp
  | succ i ih =>
    have p := Nat.mul_le_mul_right (R+1) ih
    have q := Nat.pow_le_pow_left (Nat.le_succ R) (i+1)
    simp only [pow_succ] at q ⊢
    nlinarith

theorem ratio_half {q : ℕ} (p : 0 < q) : (2*q+1)^q ≤ 2*(2*q)^q := by
  have h := ratio_step (2*q) q
  apply le_of_mul_le_mul_left _ p
  nlinarith

theorem ratio_many {q : ℕ} (p : 0 < q) (K : ℕ) :
    (2*q+1)^K ≤ 2^(K/q+1) * (2*q)^K := by
  let z := K/q+1
  have u : K ≤ q*z := by
    have := Nat.mod_add_div K q
    have := Nat.mod_lt K p
    unfold z
    rw [Nat.mul_add,Nat.mul_one]
    omega
  have h : (2*q+1)^(q*z) ≤ 2^z * (2*q)^(q*z) := by
    rw [pow_mul,pow_mul,← mul_pow]
    exact Nat.pow_le_pow_left (ratio_half p) _
  have e : q*z = K+(q*z-K) := (Nat.add_sub_of_le u).symm
  conv at h =>
    lhs
    rw [e,pow_add]
  conv at h =>
    rhs
    rhs
    rw [e,pow_add]
  rw [← Nat.mul_assoc] at h
  apply le_of_mul_le_mul_right _ (show 0 < (2*q)^(q*z-K) from Nat.pow_pos (by omega))
  exact le_trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.le_succ _) _)) h

def lightSets {α : Type} (S : Finset α) (d : ℕ) :=
  S.powerset.filter fun A => A.card ≤ d

theorem sparse_weight {α : Type} [DecidableEq α] (S : Finset α) (d : ℕ)
    {R : ℕ} (p : 0 < R) :
    (lightSets S d).card * R^S.card ≤ R^d * (R+1)^S.card := by
  have h : ∑ A ∈ S.powerset, R^(S \ A).card = (R+1)^S.card := by
    have t := Finset.prod_add (fun _ : α => (1:ℕ)) (fun _ => R) S
    simpa [Nat.add_comm] using t.symm
  rw [← h,mul_sum]
  have le : lightSets S d ⊆ S.powerset := filter_subset _ _
  apply le_trans _ (sum_le_sum_of_subset le)
  have t : (lightSets S d).card * R^S.card = ∑ _ ∈ lightSets S d, R^S.card := by
    rw [sum_const]
    generalize (lightSets S d).card = n
    induction n with
    | zero => simp
    | succ n ih => rw [succ_nsmul, Nat.succ_mul,ih]
  rw [t]
  apply sum_le_sum
  intro A ha
  obtain ⟨hs,hc⟩ := mem_filter.mp ha
  have x := card_sdiff_add_card_eq_card (mem_powerset.mp hs)
  rw [← pow_add]
  exact Nat.pow_le_pow_right p (by omega)

theorem sparse_bits {α : Type} [DecidableEq α] (S : Finset α) (d a : ℕ) :
    (lightSets S d).card ≤ 2^((a+2)*d + S.card/2^(a+1)+1) := by
  let q := 2^(a+1)
  have pq : 0 < q := Nat.two_pow_pos _
  have h := sparse_weight S d (R := 2*q) (by omega)
  have g := le_trans h (Nat.mul_le_mul_left _ (ratio_many pq S.card))
  have e : 2*q = 2^(a+2) := by unfold q; rw [pow_succ _ (a+1),Nat.mul_comm]
  rw [← Nat.mul_assoc] at g
  apply le_of_mul_le_mul_right _ (show 0 < (2*q)^S.card from Nat.pow_pos (by omega))
  refine g.trans (le_of_eq ?_)
  congr 1
  rw [e,← pow_mul,← pow_add,Nat.add_assoc]

#print axioms ratio_step
#print axioms ratio_half
#print axioms ratio_many
#print axioms sparse_weight
#print axioms sparse_bits

end CliqueRange
