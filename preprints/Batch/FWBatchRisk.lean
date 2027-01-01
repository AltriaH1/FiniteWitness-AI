import FWBatchGap
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 1100000
variable {ι : Type} [Fintype ι]

def mixture (δ : ℝ) (w p : ι → ℝ) (i : ι) : ℝ :=
  (1-δ)*w i + δ*p i

def word (p : ι → ℝ) (n : ℕ) (x : Fin n → ι) : ℝ := ∏ i, p (x i)

/-- A conditional decision, including a randomized test, on the n observed labels. -/
def avg (p : ι → ℝ) (n : ℕ) (f : (Fin n → ι) → ℝ) :=
  ∑ x, word p n x * f x

theorem word_mass (w : ι → ℝ) (hw : ∑ i, w i = 1) (n : ℕ) :
    ∑ x, word w n x = 1 := by
  classical
  have e := Fintype.prod_sum (ι:=Fin n) (κ:=fun _ => ι) (fun _ i => w i)
  simpa [word,hw] using e.symm

omit [Fintype ι] in
theorem word_lower {δ : ℝ} (d0 : 0≤δ) (d1 : δ≤1) (w p : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hp : ∀ i, 0 ≤ p i) (n : ℕ) (x : Fin n → ι) :
    (1-δ)^n * word w n x ≤ word (mixture δ w p) n x := by
  classical
  have h : (∏ j, (1-δ)*w (x j)) ≤ ∏ j, mixture δ w p (x j) := by
    apply prod_le_prod
    · exact fun i _ => mul_nonneg (sub_nonneg.mpr d1) (hw _)
    · exact fun i _ => le_add_of_nonneg_right (mul_nonneg d0 (hp _))
  simpa [word, prod_mul_distrib] using h

theorem overlap {δ : ℝ} (d0 : 0≤δ) (d1 : δ≤1)
    (w p q : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (sw : ∑ i, w i = 1)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i) (n : ℕ)
    (f : (Fin n → ι) → ℝ) (hf : ∀ x, 0 ≤ f x ∧ f x ≤ 1) :
    (1-δ)^n ≤ avg (mixture δ w p) n f +
      avg (mixture δ w q) n (fun x => 1-f x) := by
  classical
  rw [avg, avg, ← sum_add_distrib]
  calc
    _ = ∑ x, (1-δ)^n * word w n x := by rw [← mul_sum, word_mass w sw, mul_one]
    _ ≤ _ := by
      apply sum_le_sum
      intro x _
      have a := mul_le_mul_of_nonneg_right (word_lower d0 d1 w p hw hp n x) (hf x).1
      have b := mul_le_mul_of_nonneg_right (word_lower d0 d1 w q hw hq n x)
        (sub_nonneg.mpr (hf x).2)
      linarith

theorem small_coin {δ : ℝ} (d1 : δ≤1) (n : ℕ) :
    1 - n*δ ≤ (1-δ)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Nat.cast_succ]
    have a := mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr d1)
    have b : 0 ≤ (n:ℝ)*δ^2 := by positivity
    nlinarith

theorem cannot_test {δ : ℝ} (d0 : 0≤δ) (d1 : δ≤1)
    (w p q : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (sw : ∑ i, w i = 1)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i) (n : ℕ) (rare : n*δ ≤ 1/2)
    (f : (Fin n → ι) → ℝ) (hf : ∀ x, 0 ≤ f x ∧ f x ≤ 1) :
    1/20 < avg (mixture δ w p) n f ∨
    1/20 < avg (mixture δ w q) n (fun x => 1-f x) := by
  have h := overlap d0 d1 w p q hw sw hp hq n f hf
  have a := small_coin d1 n
  by_contra! hr
  linarith [hr.1,hr.2]

/-- With two and three levels the local transport spends 3/2 of the
requested forward probability and one unit per backward probability. -/
theorem spend (w f g : ℝ) (f0 : 0≤f) (g0 : 0≤g)
    (hf : f≤2/5*w) (hg : g≤2/5*w) :
    0 ≤ 3/2*f ∧ 0 ≤ g ∧ 3/2*f + g ≤ w := by
  constructor
  · linarith
  · exact ⟨g0,by linarith⟩

theorem signed_split (x : ℝ) : max x 0 - max (-x) 0 = x := by
  rcases le_total x 0 with h|h
  · rw [max_eq_right h, max_eq_left (by linarith)]; ring
  · rw [max_eq_left h, max_eq_right (by linarith)]; ring

theorem flow (p q before after : ℝ) (h : after=before+p-q) :
    (p - 3/2*max after 0 - max (-before) 0) +
      1/2*max after 0 + max before 0 + max (-after) 0 = q := by
  linarith [signed_split after, signed_split before]

#print axioms word_mass
#print axioms word_lower
#print axioms overlap
#print axioms small_coin
#print axioms cannot_test
#print axioms spend
#print axioms signed_split
#print axioms flow

end FWBatch
