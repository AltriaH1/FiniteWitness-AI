import FWFacePlane
import Mathlib.Data.Finset.Powerset

noncomputable section
namespace FWProbe
open Finset
set_option maxHeartbeats 850000

/-- Two explicit phase rotations gain against a nonzero pair moment. -/
theorem pair_gain (m b a : ℝ) (hb : b = -m/4) (ha : -b^2 ≤ a) :
    7/16*m^2 ≤ 8*a+a^2-b^2-4*b*m := by
  subst b
  nlinarith [sq_nonneg a]

/-- A joint random sign on two disjoint rotations exposes a fourth moment. -/
theorem four_gain (m b w a v : ℝ) (hb : b = |m|/4) (hw : w=m*b/5)
    (ha : -b^2 ≤ a) (hav : a ≤ 0) (hv : -w^2 ≤ v) (hvv : v ≤ 0) :
    17/1280*m^4 ≤ -3*a^2+10*v+5*a*v+4*b*w*m := by
  have h : a^2 ≤ b^4 := by nlinarith [mul_nonneg (sub_nonneg.mpr ha) (show 0 ≤ b^2-a by nlinarith [sq_nonneg b])]
  have h1 : b^2 = m^2/16 := by rw [hb,div_pow,sq_abs]; norm_num
  have h2 : b^4 = m^4/256 := by nlinarith [congrArg (fun x : ℝ => x^2) h1]
  have he : -3*b^4-10*w^2+4*b*w*m = 17/1280*m^4 := by
    rw [hw,h2]
    linear_combination 2/5*m^2*h1
  linarith [mul_nonneg_of_nonpos_of_nonpos hav hvv]

theorem cos_loss (x y : ℝ) (hc : y^2 + x^2=1) (h : 0 ≤ y) :
    -x^2 ≤ y-1 ∧ y-1 ≤ 0 := by
  have a : y ≤ 1 := by nlinarith
  exact ⟨by nlinarith [mul_nonneg h (sub_nonneg.mpr a)],by linarith⟩

abbrev Strand := Fin 5 → Bool
def phaseSign (v : Strand) (i : Fin 5) : ℝ := if v i then -1 else 1
def walsh (v : Strand) (s : Finset (Fin 5)) := ∏ i ∈ s, phaseSign v i

theorem walsh_bound (v : Strand) (s : Finset (Fin 5)) : |walsh v s|=1 := by
  simp only [walsh,Finset.abs_prod]
  have h (i : Fin 5) : |phaseSign v i| = 1 := by unfold phaseSign;split <;> simp
  simp [h]

theorem walsh_delta (v w : Strand) :
    ∑ s ∈ (univ : Finset (Fin 5)).powerset, walsh v s * walsh w s =
    if v=w then 32 else 0 := by
  simp only [walsh,← Finset.prod_mul_distrib,← Finset.prod_one_add]
  by_cases h : v=w
  · rw [if_pos h,h]
    have a (i : Fin 5) : 1+phaseSign w i * phaseSign w i = 2 := by
      unfold phaseSign
      split <;> norm_num
    norm_num [a,Finset.prod_const]
  · rw [if_neg h]
    obtain ⟨i,hi⟩ : ∃ i, v i ≠ w i := by
      by_contra! he
      exact h (funext he)
    apply Finset.prod_eq_zero (mem_univ i)
    unfold phaseSign
    cases a : v i <;> cases b : w i <;> norm_num [a,b] at hi ⊢

variable {Ω : Type} [Fintype Ω]

def moment (p : Ω → ℝ) (z : Ω → Strand) (s : Finset (Fin 5)) :=
  ∑ i, p i * walsh (z i) s

def atom (p : Ω → ℝ) (z : Ω → Strand) (v : Strand) :=
  ∑ i, if z i=v then p i else 0

theorem invert (p : Ω → ℝ) (z : Ω → Strand) (v : Strand) :
    ∑ s ∈ (univ : Finset (Fin 5)).powerset, moment p z s * walsh v s =
    32 * atom p z v := by
  simp only [moment,Finset.sum_mul,mul_assoc]
  rw [sum_comm]
  simp only [← mul_sum,walsh_delta]
  unfold atom
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  split <;> ring

theorem parity_law (p : Ω → ℝ) (z : Ω → Strand) (h : ∑ i, p i=1)
    (cancel : ∀ s, s ≠ ∅ → s ≠ univ → moment p z s = 0) (v : Strand) :
    32 * atom p z v = 1 + moment p z univ * walsh v univ := by
  rw [← invert]
  have hæ : (∅ : Finset (Fin 5)) ≠ univ := by decide
  have ht (s : Finset (Fin 5)) : moment p z s * walsh v s =
      (if s=∅ then 1 else 0) + (if s=univ then moment p z univ * walsh v univ else 0) := by
    by_cases e : s = ∅
    · subst s
      simp [moment,walsh,h,hæ]
    by_cases f : s = univ
    · subst s
      simp [e]
    simp [cancel s e f,e,f]
  have hh := Finset.sum_congr (show (univ : Finset (Fin 5)).powerset = univ.powerset from rfl) (fun k _ => ht k)
  rw [hh,sum_add_distrib]
  simp

theorem atom_bound (p : Ω → ℝ) (z : Ω → Strand) (h : ∑ i, p i=1)
    (hp : ∀ i, 0 ≤ p i) (cancel : ∀ s, s ≠ ∅ → s ≠ univ → moment p z s = 0)
    (v : Strand) : atom p z v ≤ 1/16 := by
  have hw : moment p z univ * walsh v univ ≤ 1 := by
    unfold moment
    rw [sum_mul,← h]
    apply sum_le_sum
    intro i _
    rw [mul_assoc]
    apply mul_le_of_le_one_right (hp i)
    have a := le_abs_self (walsh (z i) univ * walsh v univ)
    rwa [abs_mul,walsh_bound,walsh_bound,one_mul] at a
  linarith [parity_law p z h cancel v]

theorem at_least_sixteen (p : Ω → ℝ) (z : Ω → Strand) (h : ∑ i, p i=1)
    (hp : ∀ i, 0 ≤ p i) (cancel : ∀ s, s ≠ ∅ → s ≠ univ → moment p z s = 0) :
    16 ≤ Fintype.card Ω := by
  have a (i : Ω) : p i ≤ 1/16 := by
    apply le_trans _ (atom_bound p z h hp cancel (z i))
    unfold atom
    have hn (j : Ω) (_ : j ∈ (univ : Finset Ω)) :
        0 ≤ if z j=z i then p j else 0 := by split; exact hp j; exact le_rfl
    simpa using Finset.single_le_sum hn (mem_univ i)
  have g := Finset.sum_le_sum (s := (univ : Finset Ω)) (fun i _ => a i)
  rw [h,Finset.sum_const,card_univ,nsmul_eq_mul] at g
  have a' : (16:ℝ) ≤ Fintype.card Ω := by linarith
  exact_mod_cast a'

#print axioms pair_gain
#print axioms four_gain
#print axioms cos_loss
#print axioms walsh_bound
#print axioms walsh_delta
#print axioms invert
#print axioms parity_law
#print axioms atom_bound
#print axioms at_least_sixteen

end FWProbe
