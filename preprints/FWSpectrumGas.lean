import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Direct finite graph semantics. The graph has vertex set V and an
irreflexive symmetric edge relation. Sum once over every subset of V. -/
noncomputable section
namespace Spectrum
open Finset
open scoped Classical
set_option maxHeartbeats 1600000
set_option maxRecDepth 3000

variable {α : Type}

def independent (E : α → α → Prop) (S : Finset α) : Prop :=
  ∀ a ∈ S, ∀ b ∈ S, ¬ E a b

def mass (z : ℕ) (E : α → α → Prop) (S : Finset α) : ℕ :=
  if independent E S then z^S.card else 0

def gas (z : ℕ) (E : α → α → Prop) (V : Finset α) : ℕ :=
  ∑ S ∈ V.powerset, mass z E S

theorem gas_empty (z : ℕ) (E : α → α → Prop) : gas z E ∅ = 1 := by
  simp [gas,mass,independent]

theorem walls [DecidableEq α] {v : α} {E : α → α → Prop} (hs : ∀ a b, E a b → E b a)
    (hi : ∀ a, ¬ E a a) (S : Finset α) :
    independent E (insert v S) ↔ independent E S ∧ ∀ a ∈ S, ¬ E v a := by
  constructor
  · intro h
    exact ⟨fun a ha b hb => h a (mem_insert_of_mem ha) b (mem_insert_of_mem hb),
        fun a ha => h v (mem_insert_self _ _) a (mem_insert_of_mem ha)⟩
  · rintro ⟨h,hv⟩ a ha b hb
    rcases mem_insert.mp ha with ra | ia
    · subst a
      rcases mem_insert.mp hb with rb | ib
      · subst b; exact hi _
      · exact hv _ ib
    · rcases mem_insert.mp hb with rb | ib
      · subst b; exact fun he => hv a ia (hs _ _ he)
      · exact h a ia b ib

theorem gas_insert [DecidableEq α] {E : α → α → Prop} (hs : ∀ a b, E a b → E b a)
    (hi : ∀ a, ¬ E a a) (z : ℕ) {V : Finset α} {v : α} (hv : v ∉ V) :
    gas z E (insert v V) = gas z E V + z * gas z E (V.filter (fun a => ¬ E v a)) := by
  have inn : ∀ S ∈ V.powerset, v ∉ S :=
    fun _ h h' => hv (mem_powerset.mp h h')
  have d : Disjoint V.powerset (V.powerset.image (insert v)) := by
    rw [disjoint_left]
    intro S h j
    obtain ⟨T,_,rfl⟩ := mem_image.mp j
    exact inn _ h (mem_insert_self _ _)
  have inj : Set.InjOn (insert v) (↑V.powerset : Set (Finset α)) := by
    intro S h T k e
    ext u
    by_cases a : u=v
    · subst u; simp [inn _ h,inn _ k]
    · simpa [a] using (show u ∈ insert v S ↔ u ∈ insert v T from by rw [e])
  have a : (V.filter (fun x => ¬ E v x)).powerset =
      V.powerset.filter (fun S => ∀ x ∈ S, ¬ E v x) := by
    ext S
    simp only [mem_powerset,mem_filter]
    exact ⟨fun j => ⟨fun _ hx => (mem_filter.mp (j hx)).1,
      fun _ hx => (mem_filter.mp (j hx)).2⟩,
      fun j _ hx => mem_filter.mpr ⟨j.1 hx,j.2 _ hx⟩⟩
  unfold gas
  rw [powerset_insert,sum_union d,sum_image inj,a,sum_filter,mul_sum]
  congr 1
  apply sum_congr rfl
  intro S h
  simp only [mass,walls hs hi,card_insert_of_notMem (inn _ h),pow_succ]
  by_cases h₁ : independent E S <;> by_cases h₂ : ∀ x ∈ S, ¬ E v x <;>
    simp [h₁,h₂,mul_comm]

#print axioms gas_empty
#print axioms walls
#print axioms gas_insert

end Spectrum
