import FWSpectrumDistinct

/-! One integer equality captures coefficientwise equality at a
    common order. The proof uses natural numbers throughout. -/
noncomputable section
namespace Spectrum
open Finset
open scoped Classical
set_option maxHeartbeats 1600000
set_option maxRecDepth 3000


variable {α β : Type}

def numeral (b n : ℕ) (f : ℕ → ℕ) : ℕ :=
  ∑ i ∈ range n, f i * b^i

theorem numeral_step (b n : ℕ) (f : ℕ → ℕ) :
    numeral b (n+1) f = b * numeral b n (fun i => f (i+1)) + f 0 := by
  rw [numeral, sum_range_succ', numeral, mul_sum]
  simp only [pow_zero,mul_one]
  congr 1
  apply sum_congr rfl
  intro i _
  rw [pow_succ]
  ring

theorem numeral_eq {b n : ℕ} (hb : 0 < b) {f g : ℕ → ℕ}
    (hf : ∀ i, f i < b) (hg : ∀ i, g i < b)
    (h : numeral b n f = numeral b n g) : ∀ i < n, f i = g i := by
  induction n generalizing f g with
  | zero => intro i hi; omega
  | succ n ih =>
    rw [numeral_step, numeral_step] at h
    have e : f 0 = g 0 := by
      have z := congrArg (fun x => x % b) h
      simpa [Nat.add_mod, Nat.mul_mod, Nat.mod_eq_of_lt (hf 0),
             Nat.mod_eq_of_lt (hg 0)] using z
    rw [e] at h
    have hs := Nat.mul_left_cancel hb (Nat.add_right_cancel h)
    rintro (_|i) hi
    · exact e
    · exact ih (fun j => hf (j+1)) (fun j => hg (j+1)) hs i (by omega)

theorem spectrum_digit (E : α → α → Prop) (V : Finset α) (i : ℕ) :
    spectrum E V i < 2^V.card + 1 := by
  have h := card_filter_le V.powerset (fun S => independent E S ∧ S.card = i)
  rw [card_powerset] at h
  exact Nat.lt_succ_of_le h

theorem spectrum_end (E : α → α → Prop) (V : Finset α) {i : ℕ} (hi : V.card < i) :
    spectrum E V i = 0 := by
  rw [spectrum, card_eq_zero, filter_eq_empty_iff]
  intro S hs he
  have h := card_le_card (mem_powerset.mp hs)
  exact (Nat.not_lt_of_ge (he.2 ▸ h : i ≤ V.card)) hi

theorem packed_equality (E : α → α → Prop) (F : β → β → Prop)
    (V : Finset α) (W : Finset β) (he : W.card = V.card) :
    gas (2^V.card+1) E V = gas (2^V.card+1) F W ↔ spectrum E V = spectrum F W := by
  rw [weighted_count, weighted_count, he]
  refine ⟨fun q => ?_, fun h => by rw [h]⟩
  have g : ∀ i, spectrum F W i < 2^V.card+1 := by
    rw [← he]; exact spectrum_digit F W
  have u := numeral_eq (b := 2^V.card+1) (n := V.card+1) (Nat.succ_pos _)
    (spectrum_digit E V) g q
  funext i
  by_cases hi : i < V.card+1
  · exact u i hi
  · rw [spectrum_end E V (by omega : V.card < i), spectrum_end F W (by omega : W.card < i)]

#print axioms numeral_step
#print axioms numeral_eq
#print axioms spectrum_digit
#print axioms spectrum_end
#print axioms packed_equality

end Spectrum
