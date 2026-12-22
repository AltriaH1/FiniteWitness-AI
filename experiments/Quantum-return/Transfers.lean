/-
Exact double counting for excitation sectors. The weight depends on the
number of sites on which two equal-weight binary strings differ on each
side. Only the indicated two-by-two minor inequalities are assumed.
-/
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
noncomputable section
namespace Transfers
open Finset
set_option maxHeartbeats 1600000

variable {α : Type*} [DecidableEq α]
abbrev Trip (α : Type*) := Σ _ : Finset α × Finset α, Finset α

def leftSet (N : Finset α) (n r : ℕ) : Finset (Trip α) :=
  ((powersetCard n N) ×ˢ (powersetCard n N)).sigma fun p => powersetCard r (p.1 \ p.2)

def rightSet (N : Finset α) (n r : ℕ) : Finset (Trip α) :=
  ((powersetCard (n-r) N) ×ˢ (powersetCard (n+r) N)).sigma fun p => powersetCard r (p.2 \ p.1)

def move (q : Trip α) : Trip α := ⟨(q.1.1 \ q.2, q.1.2 ∪ q.2),q.2⟩
def undo (q : Trip α) : Trip α := ⟨(q.1.1 ∪ q.2, q.1.2 \ q.2),q.2⟩

variable {N S T R : Finset α} {n r : ℕ}

theorem pieces (h : R ⊆ S \ T) : R ⊆ S ∧ Disjoint T R ∧
    R ⊆ (T ∪ R) \ (S \ R) ∧ (S \ R) ∪ R = S ∧ (T ∪ R) \ R = T := by
  have a : R ⊆ S := fun i hi => (mem_sdiff.mp (h hi)).1
  have b : Disjoint T R := disjoint_left.mpr (fun _ ht hr => (mem_sdiff.mp (h hr)).2 ht)
  refine ⟨a,b,?_,?_,?_⟩
  · intro i hi
    exact mem_sdiff.mpr ⟨mem_union_right _ hi,fun he => (mem_sdiff.mp he).2 hi⟩
  · ext i
    have g : i ∈ R → i ∈ S := fun q => a q
    simp only [mem_union,mem_sdiff]
    tauto
  · ext i
    have g : i ∈ T → i ∉ R := fun q t => disjoint_left.mp b q t
    simp only [mem_union,mem_sdiff]
    tauto

theorem go (q : Trip α) (hq : q ∈ leftSet N n r) :
    move q ∈ rightSet N n r ∧ undo (move q)=q := by
  rcases q with ⟨⟨S,T⟩,R⟩
  simp only [leftSet,mem_sigma,mem_product,mem_powersetCard] at hq
  obtain ⟨⟨⟨hs,cs⟩,⟨ht,ct⟩⟩,hr,cr⟩ := hq
  obtain ⟨a,b,c,u,v⟩ := pieces hr
  simp only [move,undo,rightSet,mem_sigma,mem_product,mem_powersetCard,u,v]
  exact ⟨⟨⟨⟨Subset.trans sdiff_subset hs,by rw [card_sdiff a,cs,cr]⟩,
    ⟨union_subset ht (Subset.trans a hs),by rw [card_union_of_disjoint b,ct,cr]⟩⟩,c,cr⟩,trivial⟩

theorem back (h : r ≤ n) (q : Trip α) (hq : q ∈ rightSet N n r) :
    undo q ∈ leftSet N n r ∧ move (undo q)=q := by
  rcases q with ⟨⟨S,T⟩,R⟩
  simp only [rightSet,mem_sigma,mem_product,mem_powersetCard] at hq
  obtain ⟨⟨⟨hs,cs⟩,⟨ht,ct⟩⟩,hr,cr⟩ := hq
  obtain ⟨a,b,c,u,v⟩ := pieces hr
  simp only [move,undo,leftSet,mem_sigma,mem_product,mem_powersetCard,u,v]
  exact ⟨⟨⟨⟨union_subset hs (Subset.trans a ht),by rw [card_union_of_disjoint b,cs,cr];omega⟩,
    ⟨Subset.trans sdiff_subset ht,by rw [card_sdiff a,ct,cr];omega⟩⟩,c,cr⟩,trivial⟩

theorem count (h : R ⊆ S \ T) (g : S.card=T.card) :
    ((T ∪ R) \ (S \ R)).card = (S \ T).card + R.card := by
  have b : Disjoint (T \ S) R :=
    disjoint_left.mpr (fun _ ht hr => (mem_sdiff.mp ht).2 (mem_sdiff.mp (h hr)).1)
  have eq : (T ∪ R) \ (S \ R) = (T \ S) ∪ R := by
    ext i
    simp only [mem_union,mem_sdiff]
    tauto
  rw [eq,card_union_of_disjoint b,card_sdiff_comm g.symm]

variable (P : Finset α → ℝ) (X : Finset α → Finset α → ℝ)

def rhs (r : ℕ) (q : Trip α) : ℝ :=
  P q.1.1 * P q.1.2 / ((q.1.2 \ q.1.1).card.choose r : ℝ)

theorem right_sum :
    ∑ q ∈ rightSet N n r, rhs P r q =
    (∑ S ∈ powersetCard (n-r) N,P S) * (∑ T ∈ powersetCard (n+r) N,P T) := by
  unfold rightSet rhs
  rw [sum_sigma,sum_product,sum_mul]
  apply sum_congr rfl
  intro U hU
  rw [mul_sum]
  apply sum_congr rfl
  intro V hV
  have cu := (mem_powersetCard.mp hU).2
  have cv := (mem_powersetCard.mp hV).2
  have hs := le_card_sdiff U V
  have hp : 0 < ((V \ U).card.choose r : ℝ) := by
    exact_mod_cast Nat.choose_pos (show r ≤ (V \ U).card by omega)
  simp only [sum_const,card_powersetCard,nsmul_eq_mul]
  field_simp

theorem exchange (h : r ≤ n) :
    ∑ q ∈ leftSet N n r, rhs P r (move q) =
    (∑ S ∈ powersetCard (n-r) N,P S) * (∑ T ∈ powersetCard (n+r) N,P T) := by
  rw [← right_sum]
  exact sum_nbij' move undo (fun q hq => (go q hq).1) (fun q hq => (back h q hq).1)
    (fun q hq => (go q hq).2) (fun q hq => (back h q hq).2) (fun _ _ => rfl)

def weight (r d : ℕ) : ℝ := (d.choose r : ℝ) / ((d+r).choose r : ℝ)

theorem weighted (h : r ≤ n)
    (minor : ∀ S ∈ powersetCard n N, ∀ T ∈ powersetCard n N,
      ∀ R ∈ powersetCard r (S \ T), X S T ≤ P (S \ R) * P (T ∪ R)) :
    ∑ S ∈ powersetCard n N, ∑ T ∈ powersetCard n N,
      weight r (S \ T).card * X S T ≤
    (∑ U ∈ powersetCard (n-r) N,P U) * (∑ V ∈ powersetCard (n+r) N,P V) := by
  rw [← exchange P h]
  unfold leftSet
  rw [sum_sigma,sum_product]
  refine sum_le_sum fun S hs => sum_le_sum fun T ht => ?_
  have cc := (mem_powersetCard.mp hs).2.trans (mem_powersetCard.mp ht).2.symm
  let a := (((S \ T).card+r).choose r : ℝ)
  change weight r (S \ T).card * X S T ≤ ∑ R ∈ powersetCard r (S \ T),
    rhs P r (move ⟨(S,T),R⟩)
  calc
    _ = ∑ _R ∈ powersetCard r (S \ T), X S T / a := by
      simp only [sum_const,card_powersetCard,nsmul_eq_mul,weight,a]
      ring
    _ ≤ _ := by
      refine sum_le_sum fun R hr => ?_
      obtain ⟨b,c⟩ := mem_powersetCard.mp hr
      simp only [move,rhs,count b cc,c]
      exact div_le_div_of_nonneg_right (minor S hs T ht R hr) (by positivity)

#print axioms go
#print axioms back
#print axioms count
#print axioms right_sum
#print axioms exchange
#print axioms weighted
end Transfers
