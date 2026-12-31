import FWCliqueRows

/-! From the support bound on each column to a cardinality bound
for whole collections of distinct rows. Multiplicities are separate. -/
namespace CliqueRange
open Finset
set_option maxHeartbeats 2000000

theorem column_arithmetic {K a d : ℕ} (h : d*(2^(a+1)*2^(a+1)) ≤ K) :
    (a+2)*d + K/2^(a+1)+1 ≤ K/2^a+1 := by
  have le : a+2 ≤ 2^(a+1) := Nat.lt_two_pow_self
  have p := Nat.two_pow_pos (a+1)
  have t : (a+2)*d ≤ K / 2^(a+1) := by
    apply (Nat.le_div_iff_mul_le p).mpr
    exact le_trans (Nat.mul_le_mul_right _
      (Nat.mul_le_mul_right d le)) (by rw [Nat.mul_comm _ d,Nat.mul_assoc]; exact h)
  have u : 2*(K / 2^(a+1)) ≤ K / 2^a := by
    apply (Nat.le_div_iff_mul_le (Nat.two_pow_pos _)).mpr
    rw [Nat.mul_comm 2,Nat.mul_assoc, Nat.mul_comm 2,← pow_succ]
    exact Nat.div_mul_le_self _ _
  omega

theorem column_length {K a d : ℕ} (h : a ≠ 0 → d*(2^(a+1)*2^(a+1)) ≤ K) :
    (lightSets (univ : Finset (Fin K)) d).card ≤ 2^(K/2^a+1) := by
  by_cases e : a = 0
  · have u : lightSets (univ : Finset (Fin K)) d ⊆ univ.powerset := filter_subset _ _
    apply (card_le_card u).trans
    rw [card_powerset,card_univ,Fintype.card_fin,e,pow_zero,Nat.div_one]
    exact Nat.pow_le_pow_right (by decide) (Nat.le_succ K)
  have q := sparse_bits (univ : Finset (Fin K)) d a
  rw [card_univ,Fintype.card_fin] at q
  exact q.trans (Nat.pow_le_pow_right (by decide) (column_arithmetic (h e)))

theorem prod_bound {α : Type} (S : Finset α) (f b : α → ℕ)
    (h : ∀ x ∈ S, f x ≤ 2^(b x)) :
    ∏ x ∈ S, f x ≤ 2^(∑ x ∈ S, b x) := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert x s hx ih =>
    rw [prod_insert hx,sum_insert hx,pow_add]
    exact Nat.mul_le_mul (h x (mem_insert_self _ _)) (ih fun i hi => h i (mem_insert_of_mem hi))

def bill {α : Type} (S : Finset α) (K : ℕ) (a : α → ℕ) := ∑ i ∈ S, (K/2^(a i)+1)

theorem row_bill {α : Type} [DecidableEq α] [Fintype α]
    {K : ℕ} (A : Finset (Finset (Finset α))) (d a : α → ℕ)
    (ha : ∀ S ∈ A, S.card = K) (hd : ∀ S ∈ A, ∀ i, (S.filter fun t => i ∈ t).card ≤ d i)
    (he : ∀ i, a i ≠ 0 → d i * (2^(a i+1)*2^(a i+1)) ≤ K) :
    A.card * K.factorial ≤ 2^bill univ K a :=
  (histogram_orders A d ha hd).trans
    (prod_bound univ _ (fun i => K/2^(a i)+1) fun i _ => column_length (he i))

theorem nat_ones (n : ℕ) : n • (1:ℕ) = n := by
  induction n with
  | zero => simp
  | succ n ih => rw [succ_nsmul,ih]

theorem bill_weight {α : Type} {S : Finset α} {a : α → ℕ} {K n : ℕ}
    (ha : ∀ i ∈ S, a i ≤ n) :
    bill S K a * 2^n ≤ K * weight S a n + S.card * 2^n := by
  rw [bill,sum_add_distrib,sum_const,nat_ones,Nat.add_mul,
    weight,sum_mul,mul_sum]
  apply Nat.add_le_add_right
  apply sum_le_sum
  intro i hi
  have h := Nat.div_mul_le_self K (2^(a i))
  exact (show K / 2^(a i) * 2^n = (K / 2^(a i) * 2^(a i)) * 2^(n-a i) by
      rw [Nat.mul_assoc,← pow_add,Nat.add_sub_of_le (ha i hi)]).le.trans
    (Nat.mul_le_mul_right _ h)

#print axioms column_arithmetic
#print axioms column_length
#print axioms prod_bound
#print axioms row_bill
#print axioms nat_ones
#print axioms bill_weight

end CliqueRange
