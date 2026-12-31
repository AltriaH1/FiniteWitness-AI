import FWCliquePadding

/-! Accounting, including cliques without selectors. Earlier and
later blocks use the same complete core but no cross edges. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 1800000

def UnitBlock.coreSize (u : UnitBlock) := u.hi + u.d + 2^u.l - 1
def UnitBlock.satellites (u : UnitBlock) := (u.l + 2*u.d) + u.L
def UnitBlock.cost (u : UnitBlock) := 2^(u.l+2*u.d)*(1+u.L)
def UnitBlock.places (u : UnitBlock) :=
  core (letters u.l u.d) (bundleSize u.L) u.b (2^u.l) u.L

def UnitBlock.fixed (u : UnitBlock) : ℕ :=
  ∑ T ∈ (letters u.l u.d).powerset.erase ∅,
    2^((u.places.filter fun t => ∀ p ∈ T, seesLetter (signature u.l u.d) p t).card)

theorem places_count (u : UnitBlock) : u.places.card = u.coreSize := by
  have h := core_count u.b u.l u.d u.L u.pos
  unfold UnitBlock.places UnitBlock.coreSize UnitBlock.hi UnitBlock.lo
  omega

theorem times_nat (n x : ℕ) : n • x = n*x := by
  induction n with
  | zero => simp
  | succ n ih => rw [succ_nsmul,ih,Nat.succ_mul]

theorem times_sum {α : Type} (M : Finset α) (x : ℕ) :
    (∑ _ ∈ M, x) = M.card*x := by rw [sum_const,times_nat]

theorem cost_bound (u : UnitBlock) (X : Finset ℕ) {m : ℕ} (h : u.coreSize ≤ m) :
    u.fixed + u.amount X ≤ u.cost * 2^m := by
  have pb : u.places.card ≤ m := (places_count u).le.trans h
  have fix : u.fixed ≤ 2^(u.l+2*u.d)*2^m := by
    let M := (letters u.l u.d).powerset.erase ∅
    have hM : M.card ≤ 2^(u.l+2*u.d) :=
      (card_le_card (erase_subset _ _)).trans
        (by rw [card_powerset,letter_count])
    apply le_trans _ (Nat.mul_le_mul_right _ hM)
    rw [← times_sum]
    refine sum_le_sum ?_
    intro T _
    exact Nat.pow_le_pow_right (by decide) ((card_filter_le _ _).trans pb)
  have var : u.amount X ≤ (2^(u.l+2*u.d) * u.L) * 2^m := by
    unfold UnitBlock.amount block pointed
    rw [card_sigma]
    suffices ∀ z : Finset Letter × ℕ, ((u.places.powerset).filter fun U =>
        ∀ t ∈ U, seesSelector X u.L z.2 t ∧ ∀ p ∈ z.1, seesLetter (signature u.l u.d) p t).card ≤ 2^m by
      apply le_trans (sum_le_sum (fun z _ => this z))
      rw [sum_const,card_product,card_powerset,card_range,letter_count]
      exact le_of_eq (by rw [times_nat])
    exact fun z => (card_filter_le _ _).trans (by
      rw [card_powerset]
      exact Nat.pow_le_pow_right (by decide) pb)
  unfold UnitBlock.cost
  rw [Nat.mul_add,Nat.mul_one,Nat.add_mul]
  exact Nat.add_le_add fix var

#print axioms places_count
#print axioms times_nat
#print axioms times_sum
#print axioms cost_bound

end CliqueRange
