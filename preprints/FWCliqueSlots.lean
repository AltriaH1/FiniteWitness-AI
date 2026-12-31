import FWCliqueDictionary
import Mathlib.Data.Finset.Sigma
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

/-! The shared clique has four disjoint classes of vertices.
Slots records the actual common neighbours of a set of letters
and a single selector. No multiplicities are put on the graph. -/
namespace CliqueRange
open Finset
set_option maxHeartbeats 1800000

abbrev Slot (α : Type) := (ℕ ⊕ (Σ _ : α, ℕ)) ⊕ (ℕ ⊕ ℕ)
variable {α : Type} [DecidableEq α]

def slots (M : Finset α) (w : α → ℕ) (b j : ℕ) (D : Finset ℕ) : Finset (Slot α) :=
  ((range b).disjSum (M.sigma fun x => range (w x))).disjSum ((range j).disjSum D)

omit [DecidableEq α] in
theorem slots_count (M : Finset α) (w : α → ℕ) (b j : ℕ) (D : Finset ℕ) :
    (slots M w b j D).card = b + (∑ x ∈ M, w x) + j + D.card := by
  simp [slots,card_disjSum,card_sigma,Nat.add_assoc]

def core (M : Finset α) (w : α → ℕ) (b Q L : ℕ) :=
  slots M w b (L-1) (range Q)

theorem core_count (b l d L : ℕ) (hL : 0 < L) :
    (core (letters l d) (bundleSize L) b (2^l) L).card + 1 =
      b + d + L * 2^l + d + 2^l := by
  rw [core,slots_count,card_range]
  have := bundle_total l d L
  omega

def accepted (S : ℕ → Finset α) (Q L : ℕ) (X : Finset ℕ) (z : Finset α × ℕ) :=
  (range Q).filter fun u => z.1 ⊆ S u ∧ L*u + z.2 ∈ X

def common (M : Finset α) (w : α → ℕ) (b : ℕ)
    (S : ℕ → Finset α) (Q L : ℕ) (X : Finset ℕ) (z : Finset α × ℕ) :=
  slots (M \ z.1) w b z.2 (accepted S Q L X z)

def seesLetter (S : ℕ → Finset α) (p : α) : Slot α → Prop
  | .inl (.inl _) => True
  | .inl (.inr r) => r.1 ≠ p
  | .inr (.inl _) => True
  | .inr (.inr v) => p ∈ S v

def seesSelector (X : Finset ℕ) (L j : ℕ) : Slot α → Prop
  | .inl _ => True
  | .inr (.inl t) => t < j
  | .inr (.inr v) => L*v+j ∈ X

theorem common_iff (M : Finset α) (w : α → ℕ) (b : ℕ)
    (S : ℕ → Finset α) (Q L : ℕ) (X : Finset ℕ) (z : Finset α × ℕ)
    (hj : z.2 < L) (t : Slot α) :
    t ∈ common M w b S Q L X z ↔
      t ∈ core M w b Q L ∧ seesSelector X L z.2 t ∧ ∀ p ∈ z.1, seesLetter S p t := by
  rcases t with ((m|⟨p,k⟩)|(j|v))
  · simp [common,core,slots,seesLetter,seesSelector]
  · simp only [common,core,slots,inl_mem_disjSum,inr_mem_disjSum,mem_sigma,
      mem_sdiff,seesLetter,seesSelector]
    constructor
    · rintro ⟨⟨hp,hn⟩,hk⟩
      exact ⟨⟨hp,hk⟩,trivial,fun x hx e => hn (e.symm ▸ hx)⟩
    · rintro ⟨⟨hp,hk⟩,_,hn⟩
      exact ⟨⟨hp,fun h => hn p h rfl⟩,hk⟩
  · simp [common,core,slots,seesLetter,seesSelector]; omega
  · simp only [common,core,slots,accepted,inr_mem_disjSum,
      mem_filter,seesLetter,seesSelector]
    exact ⟨fun h => ⟨h.1,h.2.2,fun _ hp => h.2.1 hp⟩,
      fun h => ⟨h.1,fun _ hp => h.2.2 _ hp,h.2.1⟩⟩

theorem accepted_count (S : ℕ → Finset α) (Q L : ℕ) (hl : 0 < L)
    (X : Finset ℕ) (z : Finset α × ℕ) :
    (accepted S Q L X z).card = (bits S Q L z ∩ X).card := by
  let g : ℕ → ℕ := fun u => L*u+z.2
  have inj : Function.Injective g := fun _ _ h =>
    Nat.mul_left_cancel hl (Nat.add_right_cancel h)
  have same : (accepted S Q L X z).image g = bits S Q L z ∩ X := by
    ext i
    simp only [accepted,bits,mem_image,mem_inter,mem_filter]
    constructor
    · rintro ⟨u,⟨hu,hs,hx⟩,rfl⟩
      exact ⟨⟨u,⟨hu,hs⟩,rfl⟩,hx⟩
    · rintro ⟨⟨u,⟨hu,hs⟩,rfl⟩,hx⟩
      exact ⟨u,⟨hu,hs,hx⟩,rfl⟩
  rw [← same, card_image_of_injective _ inj]

#print axioms slots_count
#print axioms core_count
#print axioms common_iff
#print axioms accepted_count

end CliqueRange
