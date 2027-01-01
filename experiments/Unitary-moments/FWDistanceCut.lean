import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Ring.Finset

noncomputable section
namespace FWDistance
open Finset
set_option maxHeartbeats 1200000

/-! A positive normalized average. The cuts below use finitely many
possible thresholds, including for irrational inputs. -/

structure Avg (α : Type) where
  ev : (α → ℝ) → ℝ
  const : ∀ c : ℝ, ev (fun _ => c) = c
  add : ∀ f g, ev (fun x => f x + g x) = ev f + ev g
  mul : ∀ (c : ℝ) f, ev (fun x => c * f x) = c * ev f
  mono : ∀ {f g}, (∀ i, f i ≤ g i) → ev f ≤ ev g

def pureAvg {α : Type} (i : α) : Avg α :=
  ⟨fun f => f i, fun _ => rfl, fun _ _ => rfl, fun _ _ => rfl, fun h => h i⟩

def mixAvg {α : Type} (p q : ℝ) (hp : 0≤p) (hq : 0≤q) (h : p+q=1)
    (A B : Avg α) : Avg α where
  ev f := p*A.ev f + q*B.ev f
  const c := by rw [A.const,B.const,← add_mul,h,one_mul]
  add f g := by rw [A.add,B.add]; ring
  mul c f := by rw [A.mul,B.mul]; ring
  mono hfg := add_le_add (mul_le_mul_of_nonneg_left (A.mono hfg) hp)
    (mul_le_mul_of_nonneg_left (B.mono hfg) hq)

theorem Avg.sub {α : Type} (A : Avg α) (f g : α → ℝ) :
    A.ev (fun i => f i - g i) = A.ev f - A.ev g := by
  have w := A.add f (fun i => (-1:ℝ)*g i)
  rw [A.mul] at w
  simpa [sub_eq_add_neg] using w

theorem Avg.sum {α I : Type} (A : Avg α) (s : Finset I) (f : I → α → ℝ) :
    A.ev (fun i => ∑ j ∈ s, f j i) = ∑ j ∈ s, A.ev (f j) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [A.const]
  | @insert a s ha ih => simp only [sum_insert ha, A.add, ih]

def before (x z : ℝ) : ℝ := if z<x then 1 else 0

def Cuts (S : Finset ℝ) (u : ℝ) (A : Avg ℝ) : Prop :=
  (∀ f g : ℝ → ℝ, (∀ z, 0≤z → (z<u ∨ u=0 ∧ z=0) → f z ≤ g z) → A.ev f ≤ A.ev g) ∧
  A.ev (fun z => z) ≤ u/2 ∧
  ∀ x ∈ S, u * A.ev (before x) = x

theorem cuts_exist (S : Finset ℝ) (u : ℝ) (hu : 0≤u)
    (bounds : ∀ x ∈ S, 0≤x ∧ x≤u) : ∃ A : Avg ℝ, Cuts S u A := by
  classical
  induction S using Finset.strongInductionOn generalizing u with
  | _ S ih =>
    by_cases he : S.Nonempty
    · by_cases hz : u=0
      · refine ⟨pureAvg 0, fun f g h => h 0 le_rfl (Or.inr ⟨hz,rfl⟩), ?_, ?_⟩
        · change (0:ℝ) ≤ u/2
          linarith
        · intro x hx
          obtain ⟨a,b⟩ := bounds x hx
          rw [hz,zero_mul]
          linarith
      let a := S.max' he
      have ha : a ∈ S := S.max'_mem he
      obtain ⟨h0,h1⟩ := bounds a ha
      have hlt : 0 < u := lt_of_le_of_ne hu (Ne.symm hz)
      obtain ⟨A,m,d,v⟩ := ih (S.erase a) (erase_ssubset ha) a h0 (by
        intro x hx
        have h := (mem_erase.mp hx).2
        exact ⟨(bounds x h).1, le_max' S x h⟩)
      let B := mixAvg (a/u) ((u-a)/u) (by positivity)
        (div_nonneg (by linarith) hu) (by field_simp) A (pureAvg a)
      refine ⟨B, ?_, ?_, ?_⟩
      · intro f g h
        apply add_le_add
        · apply mul_le_mul_of_nonneg_left _ (by positivity)
          apply m
          intro z z0 za
          exact h z z0 (Or.inl (by rcases za with az|⟨az,az'⟩ <;> linarith))
        · rcases h1.eq_or_lt with H|H
          · simp [H]
          · exact mul_le_mul_of_nonneg_left (h a h0 (.inl H)) (div_nonneg (by linarith) hu)
      · change a/u*A.ev (fun z => z)+(u-a)/u*a ≤ u/2
        rw [div_mul_eq_mul_div,div_mul_eq_mul_div,← add_div,div_le_iff₀ hlt]
        nlinarith only [sq_nonneg (u-a),mul_le_mul_of_nonneg_left d h0]
      · intro x hx
        have hxa : x≤a := le_max' S x hx
        change u*(a/u*A.ev (before x)+(u-a)/u*before x a) = x
        have hzero : before x a = 0 := if_neg (not_lt_of_ge hxa)
        rw [hzero,mul_zero,add_zero,← mul_assoc,mul_div_cancel₀ _ hz]
        by_cases heq : x=a
        · subst x
          by_cases ha0 : a=0
          · rw [ha0,zero_mul]
          have hh : A.ev (before a) = A.ev (fun _ => 1) := by
            apply le_antisymm
            · exact m _ _ (by intro z _ _; unfold before; split <;> simp)
            · apply m
              intro z _ h
              rw [before,if_pos (h.resolve_right fun hb => ha0 hb.1)]
          rw [hh,A.const,mul_one]
        exact v x (mem_erase.mpr ⟨heq,hx⟩)
    · refine ⟨pureAvg 0, fun f g h => h 0 le_rfl (by rcases hu.eq_or_lt with t|t; exact .inr ⟨t.symm,rfl⟩; exact .inl t), ?_, ?_⟩
      · change (0:ℝ) ≤ u/2
        linarith
      · exact fun x hx => False.elim (he ⟨x,hx⟩)

#print axioms Avg.sub
#print axioms Avg.sum
#print axioms cuts_exist

end FWDistance
