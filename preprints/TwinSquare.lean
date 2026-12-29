import TwinFit
import Mathlib.Data.Fintype.BigOperators

/-! Actual finite, equal-weight rules for four stations at a common radius.
The two axis directions are perpendicular. All projections of one point
are components of a single vector of length 2r. Multiplicities allowed. -/
namespace TwinSquare
open TwinBound TwinFit Set
noncomputable section
set_option maxHeartbeats 3000000

structure View where
  t : ℝ
  plus : ℝ
  minus : ℝ

def legal (p : View) := site p.plus p.t ∧ site p.minus (-p.t) ∧ p.t^2 ≤ (2*r)^2

variable {ι : Type} [Fintype ι]
def fits (v : ι → View) :=
  (∀ i, legal (v i)) ∧
  (∑ i, force (v i).plus = Fintype.card ι) ∧
  (∑ i, tide (v i).plus = Fintype.card ι) ∧
  (∑ i, force (v i).minus = Fintype.card ι) ∧
  (∑ i, tide (v i).minus = Fintype.card ι)

def square (ι : Type) [Fintype ι] :=
  ∃ v w : ι → View, fits v ∧ fits w ∧
    ∀ i, ∃ z : ℝ, (v i).t^2 + (w i).t^2 + z^2 = (2*r)^2

def flat : View := ⟨0,E,E⟩
def tip (x : ℝ) : Bool → View
  | true => ⟨s x,x,y x⟩
  | false => ⟨-s x,y x,x⟩

abbrev Group := Bool ⊕ Bool
abbrev Labels := (Group ⊕ Group) ⊕ Fin 914347

def cluster (x z : ℝ) : Group → View := Sum.elim (tip x) (tip z)
def v1 (x z : ℝ) : Labels → View :=
  Sum.elim (Sum.elim (cluster x z) (fun _ => flat)) (fun _ => flat)
def v2 (x z : ℝ) : Labels → View :=
  Sum.elim (Sum.elim (fun _ => flat) (cluster x z)) (fun _ => flat)

theorem pop : Fintype.card Labels = 914355 := by
  simp [Labels, Group, Fintype.card_sum]

theorem ordinary : legal flat := by
  simpa [legal,flat] using
    (show site E 0 ∧ site E (-0) ∧ (0:ℝ)^2 ≤ (2*r)^2 from
      ⟨base.1,by rw [neg_zero]; exact base.1,by simpa using sq_nonneg (2*r)⟩)

theorem either {x : ℝ} (h : A ≤ x) (u : x ≤ H) (a : Bool) : legal (tip x a) := by
  obtain ⟨h1,h2,h3,h4⟩ := pair h u
  have k := pow_le_pow_left₀ h3.le h4.le 2
  cases a
  · exact ⟨h2,by simp only [tip,neg_neg]; exact h1,by simpa [tip] using k⟩
  · exact ⟨h1,h2,k⟩

theorem four {x z : ℝ} (hx : x ∈ Icc L H) (hz : z ∈ Icc A B)
    (i : Group) : legal (cluster x z i) := by
  cases i with
  | inl a => exact either (on_shell hx) hx.2 a
  | inr a => exact either hz.1 (le_trans hz.2 (by norm_num [B,H])) a

theorem sharing {x z : ℝ} (hx : x ∈ Icc L H) (hz : z ∈ Icc A B)
    (i : Labels) : legal (v1 x z i) ∧ legal (v2 x z i) ∧
      ((v1 x z i).t=0 ∨ (v2 x z i).t=0) := by
  rcases i with (a|a)|a
  · exact ⟨four hx hz a,ordinary,Or.inr rfl⟩
  · exact ⟨ordinary,four hx hz a,Or.inl rfl⟩
  · exact ⟨ordinary,ordinary,Or.inl rfl⟩

theorem totals (x z : ℝ) (f : View → ℝ) :
    (∑ i, f (v1 x z i)) =
      f (tip x true)+f (tip x false)+f (tip z true)+f (tip z false)+914351*f flat ∧
    (∑ i, f (v2 x z i)) =
      f (tip x true)+f (tip x false)+f (tip z true)+f (tip z false)+914351*f flat := by
  simp only [v1,v2,Fintype.sum_sum_type,Sum.elim_inl,Sum.elim_inr,cluster,
             Fintype.sum_bool,Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
  constructor <;> norm_num <;> ring

theorem built : square Labels := by
  obtain ⟨x,hx,z,hz,l,u⟩ := solve
  refine ⟨v1 x z,v2 x z,?_⟩
  have h1 := totals x z (fun p => force p.plus)
  have h2 := totals x z (fun p => tide p.plus)
  have h3 := totals x z (fun p => force p.minus)
  have h4 := totals x z (fun p => tide p.minus)
  simp only [tip,flat] at h1 h2 h3 h4
  unfold F at l
  unfold G at u
  have fit1 : fits (v1 x z) := by
    refine ⟨fun i => (sharing hx hz i).1,?_,?_,?_,?_⟩
    all_goals rw [pop,show ((914355:ℕ):ℝ) = 914355 by norm_num]; linarith only [h1.1,h2.1,h3.1,h4.1,l,u]
  have fit2 : fits (v2 x z) := by
    refine ⟨fun i => (sharing hx hz i).2.1,?_,?_,?_,?_⟩
    all_goals rw [pop,show ((914355:ℕ):ℝ) = 914355 by norm_num]; linarith only [h1.2,h2.2,h3.2,h4.2,l,u]
  refine ⟨fit1,fit2,?_⟩
  intro i
  obtain ⟨p,q,k⟩ := sharing hx hz i
  have h : 0 ≤ (2*r)^2-((v1 x z i).t^2+(v2 x z i).t^2) := by
    rcases k with k|k
    · rw [k]; linarith only [q.2.2]
    · rw [k]; linarith only [p.2.2]
  exact ⟨Real.sqrt ((2*r)^2-((v1 x z i).t^2+(v2 x z i).t^2)), by rw [Real.sq_sqrt h];ring⟩

theorem minimum {v : ι → View} (n : 0 < Fintype.card ι) (h : fits v) :
    914355 ≤ Fintype.card ι := by
  obtain ⟨hv,h1,h2,h3,h4⟩ := h
  have t := floor_obstruction (fun _ => 1) (fun i => (v i).plus)
    (fun i => (v i).minus) (fun i => (v i).t)
    (fun i => (hv i).1) (fun i => (hv i).2.1) (fun i => le_rfl)
    (by simp [n]) (by simpa using h1.le) (by simpa using h2.ge)
    (by simpa using h3.le) (by simpa using h4.ge)
  have v : 914354 < Fintype.card ι := by simpa using t
  exact Nat.succ_le_of_lt v

theorem exact_count :
    (Fintype.card Labels = 914355 ∧ square Labels) ∧
    ∀ (ι : Type) [Fintype ι], 0 < Fintype.card ι →
       (∃ v : ι → View, fits v) → 914355 ≤ Fintype.card ι := by
  exact ⟨⟨pop,built⟩, fun _ _ n h => minimum n (Classical.choose_spec h)⟩

#print axioms TwinSquare.exact_count
#print axioms TwinSquare.built
#print axioms TwinSquare.minimum
end
end TwinSquare
