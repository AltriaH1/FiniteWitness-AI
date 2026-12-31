import FWCubeRows

/-! For density at least 1/A, no row can have an arbitrarily
large set of coefficients of one sign. -/
noncomputable section
namespace CubeSlices
open Finset
open scoped Classical
set_option maxHeartbeats 1600000

variable {α : Type} [DecidableEq α] [Fintype α]

def total (F : Set (α → ℝ)) : ℕ := (subcube univ (fits F)).card

def supp (w : α → ℝ) : Finset α := univ.filter (fun i => w i ≠ 0)

omit [DecidableEq α] in
theorem mem_supp {w : α → ℝ} {i : α} : i ∈ supp w ↔ w i ≠ 0 := by
  simp [supp]

def width (A : ℕ) := 4*(2*A)^2 + 1

theorem sign_bound {F : Set (α → ℝ)} {w : α → ℝ} {A : ℕ}
    (hd : 2^(Fintype.card α) ≤ A * total F)
    (hw : w ∈ F) (b : Finset α) (hs : SameSign b w) :
    b.card < 2*(2*A)^2 := by
  let n := (2*A)^2
  let k := Fintype.card α
  by_contra! h
  obtain ⟨c,hc,hn⟩ := exists_subset_card_eq h
  change c.card = 2*n at hn
  have hsub : SameSign c w := by
    rcases hs with h1|h2
    · exact Or.inl (fun _ hi => h1 _ (hc hi))
    · exact Or.inr (fun _ hi => h2 _ (hc hi))
  have he := row_bound (subset_univ c) hw hsub
  have hc2 : 2*n/2=n := by omega
  rw [card_univ, hn, hc2] at he
  have hk : 2*n ≤ k := hn ▸ c.card_le_univ
  have hh : A * total F < 2^k := by
    calc
      _ ≤ A * (2^(k-2*n) * (2*(2*n).choose n)) := Nat.mul_le_mul_left A he
      _ = 2^(k-2*n) * (A * (2*(2*n).choose n)) := by ring
      _ < 2^(k-2*n) * 2^(2*n) :=
        Nat.mul_lt_mul_of_pos_left (choose_small A) (by positivity)
      _ = _ := by rw [← pow_add, Nat.sub_add_cancel hk]
  exact (not_lt_of_ge hd) hh

theorem width_bound {F : Set (α → ℝ)} {w : α → ℝ} {A : ℕ}
    (hd : 2^(Fintype.card α) ≤ A * total F) (hw : w ∈ F) :
    (supp w).card ≤ width A := by
  let a := univ.filter (fun i => 0 < w i)
  let b := univ.filter (fun i => w i < 0)
  have ha := sign_bound hd hw a (Or.inl (fun _ hi => (mem_filter.mp hi).2))
  have hb := sign_bound hd hw b (Or.inr (fun _ hi => (mem_filter.mp hi).2))
  have h : supp w ⊆ a ∪ b := by
    intro i hi
    rcases lt_or_gt_of_ne (mem_supp.mp hi) with hn|hp
    · exact mem_union_right _ (mem_filter.mpr ⟨mem_univ _,hn⟩)
    · exact mem_union_left _ (mem_filter.mpr ⟨mem_univ _,hp⟩)
  unfold width
  have hz := (card_le_card h).trans (card_union_le a b)
  omega

#print axioms mem_supp
#print axioms sign_bound
#print axioms width_bound

end CubeSlices
