import FWCliqueFlip

/-! A clique containing a selector has 2^e choices of fixed core
neighbours. Every active compatible data vertex doubles this number.
Only one summand must be controlled exactly for each input switch. -/
namespace CliqueRange
open Finset
set_option maxHeartbeats 1600000

variable {α : Type} [DecidableEq α]

def score (e : α → ℕ) (A : α → Finset ℕ) (S : Finset ℕ) (x : α) :=
  2 ^ (e x + ((A x) ∩ S).card)

def expansion (B : Finset α) (e : α → ℕ) (A : α → Finset ℕ) (c : ℕ)
    (S : Finset ℕ) : ℕ := c + ∑ x ∈ B, score e A S x

def Controls (B : Finset α) (e : α → ℕ) (A : α → Finset ℕ) (a n : ℕ) : Prop :=
  ∀ i < n, ∃ z ∈ B, e z = a+i ∧ A z = {i} ∧
    ∀ y ∈ B, y ≠ z → i ∈ A y → a+i < e y

theorem add_congr (B : Finset α) {f g : α → ℕ} {m : ℕ}
    (h : ∀ x ∈ B, f x ≡ g x [MOD m]) :
    ∑ x ∈ B, f x ≡ ∑ x ∈ B, g x [MOD m] := by
  induction B using Finset.induction_on with
  | empty => simp [Nat.ModEq]
  | @insert x s hx ih =>
    rw [sum_insert hx,sum_insert hx]
    exact (h x (mem_insert_self _ _)).add (ih (fun y hy => h y (mem_insert_of_mem hy)))

omit [DecidableEq α] in
theorem high_bit (e : α → ℕ) (A : α → Finset ℕ) (S : Finset ℕ)
    {y : α} {a i : ℕ} (h : i ∈ A y → a+i < e y) :
    score e A (insert i S) y ≡ score e A S y [MOD 2^(a+i+1)] := by
  by_cases hy : i ∈ A y
  · have hi := h hy
    have z : ∀ X : Finset ℕ, score e A X y % 2^(a+i+1) = 0 :=
      fun X => Nat.mod_eq_zero_of_dvd (Nat.pow_dvd_pow 2 (show a+i+1 ≤ e y + (A y ∩ X).card by omega))
    exact (z _).trans (z _).symm
  · have eq : A y ∩ insert i S = A y ∩ S := by
      ext j
      by_cases he : j = i
      · simp [he,hy]
      · simp [he]
    simp [score,eq,Nat.ModEq]

omit [DecidableEq α] in
theorem first_bit (e : α → ℕ) (A : α → Finset ℕ) {S : Finset ℕ}
    {z : α} {j i : ℕ} (he : e z = j) (ha : A z = {i}) (hs : S ⊆ range i) :
    score e A (insert i S) z = score e A S z + 2^j := by
  have hi : i ∉ S := fun h => Nat.lt_irrefl _ (mem_range.mp (hs h))
  have hp : ({i} : Finset ℕ) ∩ insert i S = {i} := by
    ext x
    by_cases h : x = i <;> simp [h]
  have hq : ({i} : Finset ℕ) ∩ S = ∅ := by
    ext x
    by_cases h : x = i <;> simp [h,hi]
  simp [score,he,ha,hp,hq,pow_succ,Nat.mul_two]

theorem triangular {B : Finset α} {e : α → ℕ} {A : α → Finset ℕ} {a n : ℕ}
    (h : Controls B e A a n) (c : ℕ) :
    Switches (expansion B e A c) a n := by
  intro i hi S hs
  obtain ⟨z,hz,he,ha,hrest⟩ := h i hi
  have q : ∑ x ∈ B.erase z, score e A (insert i S) x ≡
      ∑ x ∈ B.erase z, score e A S x [MOD 2^(a+i+1)] := by
    apply add_congr
    intro y hy
    exact high_bit e A S (hrest y (mem_of_mem_erase hy) (mem_erase.mp hy).1)
  unfold expansion
  rw [← sum_erase_add B _ hz,← sum_erase_add B (score e A S) hz,
      first_bit e A he ha hs, Nat.add_assoc c, Nat.add_assoc _ (score e A S z)]
  exact (q.add_right _).add_left c

#print axioms add_congr
#print axioms high_bit
#print axioms first_bit
#print axioms triangular

end CliqueRange
