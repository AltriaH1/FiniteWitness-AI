import FWCliqueSlots

/-! Count cliques containing one selector as triples (T,j,U).
T is a subset of the address letters and U is a subset of the
shared clique. They form a clique with j precisely when every
member of U is adjacent to j and all members of T. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 1800000

variable {α : Type} [DecidableEq α]

def pointed (M : Finset α) (w : α → ℕ) (S : ℕ → Finset α)
    (b Q L : ℕ) (X : Finset ℕ) :=
  (M.powerset ×ˢ range L).sigma fun z =>
    ((core M w b Q L).powerset.filter fun U =>
      ∀ t ∈ U, seesSelector X L z.2 t ∧ ∀ p ∈ z.1, seesLetter S p t)

theorem pointed_card (M : Finset α) (w : α → ℕ) (S : ℕ → Finset α)
    (b Q L : ℕ) (hL : 0 < L) (X : Finset ℕ) (c : ℕ) :
    c + (pointed M w S b Q L X).card =
    expansion (M.powerset ×ˢ range L) (exponent M w b) (bits S Q L) c X := by
  rw [pointed,card_sigma,expansion]
  apply congrArg (c + ·)
  refine sum_congr rfl ?_
  intro z hz
  have hj := mem_range.mp (mem_product.mp hz).2
  have he : ((core M w b Q L).powerset.filter fun U =>
      ∀ t ∈ U, seesSelector X L z.2 t ∧ ∀ p ∈ z.1, seesLetter S p t) =
      (common M w b S Q L X z).powerset := by
    ext U
    rw [mem_filter,mem_powerset,mem_powerset]
    constructor
    · rintro ⟨hu,hh⟩ t ht
      exact (common_iff M w b S Q L X z hj t).mpr ⟨hu ht,hh _ ht⟩
    · intro h
      exact ⟨fun t ht => ((common_iff M w b S Q L X z hj t).mp (h ht)).1,
        fun t ht => ((common_iff M w b S Q L X z hj t).mp (h ht)).2⟩
  rw [he,card_powerset,common,slots_count,accepted_count S Q L hL]
  rfl

def block (l d b L : ℕ) (X : Finset ℕ) : ℕ :=
  (pointed (letters l d) (bundleSize L) (signature l d) b (2^l) L X).card

theorem block_switches {l d b L : ℕ} (hd : l < 2^d) (hL : 0 < L) (c : ℕ) :
    Switches (fun X => c + block l d b L X) (b+d) (L*2^l) := by
  have eq : (fun X => c + block l d b L X) =
      expansion ((letters l d).powerset ×ˢ range L)
        (exponent (letters l d) (bundleSize L) b)
        (bits (signature l d) (2^l) L) c :=
    funext (fun X => pointed_card _ _ _ _ _ _ hL X c)
  rw [eq]
  exact triangular (block_controls (dictionary hd hL) _) c

theorem selector_cliques {l d b L : ℕ} (hd : l < 2^d) (hL : 0 < L) (c y : ℕ)
    (start : c + block l d b L ∅ ≡ y [MOD 2^(b+d)]) :
    ∃ X ⊆ range (L*2^l), c + block l d b L X ≡ y [MOD 2^(b+d+L*2^l)] :=
  lift_residue (block_switches hd hL c) start

#print axioms pointed_card
#print axioms block_switches
#print axioms selector_cliques

end CliqueRange
