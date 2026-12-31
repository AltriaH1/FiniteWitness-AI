import FWCliqueLocal
import Mathlib.Data.Finset.SDiff
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Abstract address block. S is a word's set of adjacent letters.
A missing letter releases its positive bundle of core vertices. -/
namespace CliqueRange
open Finset
set_option maxHeartbeats 1800000

variable {α : Type} [DecidableEq α]

structure Address (M : Finset α) (S : ℕ → Finset α) (w : α → ℕ)
    (Q L d : ℕ) : Prop where
  pos : 0 < L
  inside : ∀ u < Q, S u ⊆ M
  bundle : ∀ x ∈ M, 0 < w x
  offset : ∀ u < Q, ∑ x ∈ M \ S u, w x = L*u+d
  anti : ∀ u < Q, ∀ v < Q, S u ⊆ S v → u = v

def bits (S : ℕ → Finset α) (Q L : ℕ) (z : Finset α × ℕ) :=
  ((range Q).filter fun u => z.1 ⊆ S u).image (fun u => L*u+z.2)

def exponent (M : Finset α) (w : α → ℕ) (b : ℕ) (z : Finset α × ℕ) :=
  b + (∑ x ∈ M \ z.1, w x) + z.2

variable {M : Finset α} {S : ℕ → Finset α} {w : α → ℕ} {Q L d : ℕ}

theorem full_word (A : Address M S w Q L d) {u : ℕ} (hu : u < Q) (j : ℕ) :
    bits S Q L (S u,j) = {L*u+j} := by
  ext i
  rw [bits,mem_image,mem_singleton]
  constructor
  · rintro ⟨v,hv,rfl⟩
    obtain ⟨hq,hsub⟩ := mem_filter.mp hv
    have e := A.anti u hu v (mem_range.mp hq) hsub
    rw [e]
  · rintro rfl
    exact ⟨u,mem_filter.mpr ⟨mem_range.mpr hu,Subset.rfl⟩,rfl⟩

theorem omitted_letter (A : Address M S w Q L d) {u : ℕ} (hu : u < Q)
    {T : Finset α} (ht : T ⊆ S u) (ne : T ≠ S u) :
    L*u+d < ∑ x ∈ M \ T, w x := by
  obtain ⟨x,hx,hxt⟩ := exists_of_ssubset (show T ⊂ S u from ⟨ht,
     fun hv => ne (Subset.antisymm ht hv)⟩)
  have hxm := A.inside u hu hx
  have hf : x ∉ M \ S u := fun h => (mem_sdiff.mp h).2 hx
  have le : insert x (M \ S u) ⊆ M \ T :=
    insert_subset (mem_sdiff.mpr ⟨hxm,hxt⟩) (sdiff_subset_sdiff Subset.rfl ht)
  have q := sum_le_sum_of_subset (f := w) le
  rw [sum_insert hf,A.offset u hu] at q
  have := A.bundle x hxm
  omega

theorem block_controls (A : Address M S w Q L d) (b : ℕ) :
    Controls (M.powerset ×ˢ range L) (exponent M w b) (bits S Q L) (b+d) (L*Q) := by
  intro i hi
  have hu : i/L < Q := (Nat.div_lt_iff_lt_mul A.pos).mpr (by rw [Nat.mul_comm]; exact hi)
  have hj := Nat.mod_lt i A.pos
  have hv := Nat.div_add_mod i L
  refine ⟨(S (i/L),i%L),mem_product.mpr
    ⟨mem_powerset.mpr (A.inside _ hu),mem_range.mpr hj⟩,?_,?_,?_⟩
  · change b + (∑ x ∈ M \ S (i/L), w x) + i%L = _
    rw [A.offset _ hu]
    omega
  · rw [full_word A hu,hv]
  · rintro ⟨T,j⟩ hy ne hb
    have hj' : j < L := mem_range.mp (mem_product.mp hy).2
    obtain ⟨v,hv',he⟩ := mem_image.mp hb
    change L*v+j = i at he
    have hjj : i%L = j := by rw [← he, Nat.mul_add_mod, Nat.mod_eq_of_lt hj']
    have hvv : i/L = v := by rw [← he, Nat.mul_add_div A.pos, Nat.div_eq_of_lt hj',Nat.add_zero]
    have hs : T ⊆ S (i/L) := hvv.symm ▸ (show T ⊆ S v from (mem_filter.mp hv').2)
    have nt : T ≠ S (i/L) := fun e => ne (Prod.ext e hjj.symm)
    have q := omitted_letter A hu hs nt
    change _ < b + (∑ x ∈ M \ T, w x) + j
    omega

theorem block_reaches (A : Address M S w Q L d) (b c y : ℕ)
    (start : expansion (M.powerset ×ˢ range L) (exponent M w b) (bits S Q L) c ∅
      ≡ y [MOD 2^(b+d)]) :
    ∃ X ⊆ range (L*Q), expansion (M.powerset ×ˢ range L)
      (exponent M w b) (bits S Q L) c X ≡ y [MOD 2^(b+d+L*Q)] :=
  lift_residue (triangular (block_controls A b) c) start

#print axioms full_word
#print axioms omitted_letter
#print axioms block_controls
#print axioms block_reaches

end CliqueRange
