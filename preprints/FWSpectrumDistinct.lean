import FWSpectrumExpansion

/-! A theorem about actual lists of counts. Index m is the number of
independent vertex sets of size m (zero beyond the vertex count). -/
noncomputable section
namespace Spectrum
open Finset
open scoped Classical
set_option maxHeartbeats 1600000
set_option maxRecDepth 3000

variable {α : Type}

def spectrum (E : α → α → Prop) (V : Finset α) (m : ℕ) : ℕ :=
  (V.powerset.filter (fun S => independent E S ∧ S.card = m)).card

theorem weighted_count (x : ℕ) (E : α → α → Prop) (V : Finset α) :
    gas x E V = ∑ m ∈ range (V.card+1), spectrum E V m * x^m := by
  calc
    gas x E V = ∑ S ∈ V.powerset, ∑ m ∈ range (V.card+1),
      if independent E S ∧ S.card = m then x^m else 0 := by
        apply sum_congr rfl
        intro S hS
        have hh := card_le_card (mem_powerset.mp hS)
        by_cases h : independent E S
        · have hm : S.card ∈ range (V.card+1) := mem_range.mpr (by omega)
          simp [mass,h,hm]
        · simp [mass,h]
    _ = _ := by
      rw [sum_comm]
      apply sum_congr rfl
      intro m _
      rw [← sum_filter]
      simp [spectrum]

abbrev Bits (k t : ℕ) := Fin k → Fin t → Bool

def grid {k t : ℕ} (f : Bits k t) : Grid :=
  fun i j => if hi : i<k then
    if hj : j<t then f ⟨i,hi⟩ ⟨j,hj⟩ else false else false

theorem bits_inj {k t x : ℕ} (hx : 2^t ≤ x) :
    Function.Injective (fun f : Bits k t => gas x (edge (grid f)) (board k t k)) := by
  intro f g e
  have h := separate hx e
  funext i j
  simpa [grid,i.isLt,j.isLt] using h i.val i.isLt j.val j.isLt

theorem spectrum_inj (k t : ℕ) :
    Function.Injective (fun f : Bits k t => spectrum (edge (grid f)) (board k t k)) := by
  intro f g e
  apply bits_inj (le_refl (2^t))
  change spectrum (edge (grid f)) (board k t k) =
    spectrum (edge (grid g)) (board k t k) at e
  simp only [weighted_count,e]

def realized (V : Finset α) (h : ℕ → ℕ) : Prop :=
  ∃ E : α → α → Prop, (∀ a b, E a b → E b a) ∧ (∀ a, ¬ E a a) ∧ spectrum E V = h

theorem many_polynomials (k t : ℕ) :
    ∃ (V : Finset Site) (W : Finset (ℕ → ℕ)),
      V.card = 3*k+2*t ∧ W.card = 2^(k*t) ∧ ∀ h ∈ W, realized V h := by
  let V := board k t k
  let output : Bits k t → ℕ → ℕ := fun f => spectrum (edge (grid f)) V
  refine ⟨V,univ.image output,?_,?_,?_⟩
  · unfold V; rw [card_board]; omega
  · rw [card_image_of_injective _ (spectrum_inj k t),card_univ]
    simp only [Bits,Fintype.card_fun,Fintype.card_bool,Fintype.card_fin,← pow_mul]
    rw [Nat.mul_comm t k]
  · intro h hh
    obtain ⟨f,_,rfl⟩ := mem_image.mp hh
    exact ⟨edge (grid f),edge_sym _,edge_irrefl _,rfl⟩

theorem twelve (m : ℕ) :
    ∃ (V : Finset Site) (W : Finset (ℕ → ℕ)),
      V.card = 12*m ∧ W.card = 2^(6*m^2) ∧ ∀ h ∈ W, realized V h := by
  simpa only [show 3*(2*m)+2*(3*m) = 12*m by ring,show 2*m*(3*m) = 6*m^2 by ring]
    using many_polynomials (2*m) (3*m)

#print axioms weighted_count
#print axioms bits_inj
#print axioms spectrum_inj
#print axioms many_polynomials
#print axioms twelve

end Spectrum
