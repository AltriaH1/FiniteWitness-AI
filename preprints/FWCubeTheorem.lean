import FWCubePoints
import FWCubeLimit

/-! The original problem. Each vertex is its set of coordinates equal
to one (vertex x is its indicator vector), and U is any k-dimensional
real linear subspace in any finite ambient dimension. -/
noncomputable section
namespace CubeSlices
open Finset Filter Topology
open scoped Classical
set_option maxHeartbeats 1800000

def realized (k m : ℕ) : Prop :=
  ∃ (n : ℕ) (U : Submodule ℝ (Fin n → ℝ)), Module.finrank ℝ U = k ∧ (points U).card = m

def H (k : ℕ) := (range (2^k+1)).filter (realized k)

theorem covered {k m : ℕ} (hm : realized k m) : m ∈ spectrum k := by
  obtain ⟨n,U,hu,rfl⟩ := hm
  exact points_spectrum U hu

theorem H_exact {k m : ℕ} : m ∈ H k ↔ realized k m := by
  rw [H,mem_filter]
  exact ⟨And.right, fun h => ⟨(mem_filter.mp (covered h)).1,h⟩⟩

theorem H_le (k : ℕ) : H k ⊆ spectrum k :=
  fun _ hm => covered (H_exact.mp hm)

theorem H_polynomial (k A : ℕ) :
    ((H k).filter fun m => 2^k ≤ A*m).card ≤ (k+2)^lengthBound A :=
  (card_le_card (filter_subset_filter _ (H_le k))).trans (polynomial_above k A)

theorem zero_density :
    Tendsto (fun k : ℕ => ((H k).card : ℝ) / 2^k) atTop (𝓝 0) := by
  apply squeeze_zero (fun _ => by positivity) _ spectrum_density_zero
  intro k
  exact div_le_div_of_nonneg_right (Nat.cast_le.mpr (card_le_card (H_le k))) (by positivity)

/-- This applies even to varying bands of integers. -/
theorem band_density (I : ℕ → ℕ → Prop) :
    Tendsto (fun k : ℕ => (((H k).filter (I k)).card : ℝ) / 2^k) atTop (𝓝 0) := by
  apply squeeze_zero (fun _ => by positivity) _ zero_density
  intro k
  exact div_le_div_of_nonneg_right (Nat.cast_le.mpr (card_filter_le _ _)) (by positivity)

/-- Groenland and Johnston, arXiv:1810.02729, Section 6, Conjecture C,
with epsilon equal to one half. The intersection is expressed directly
by testing all integers from zero through 2^(k-M), inclusive. -/
theorem Groenland_Johnston (M : ℕ) :
    ∃ k₀ ≥ M, ∀ k ≥ k₀,
      2 * ((range (2^(k-M)+1)).filter (realized k)).card ≤ 2^(k-M) := by
  obtain ⟨L,hL⟩ := eventually_atTop.1 (conjecture_C M)
  refine ⟨max M L,le_max_left _ _,fun k hk => ?_⟩
  apply le_trans _ (hL k ((le_max_right _ _).trans hk))
  apply Nat.mul_le_mul_left
  apply card_le_card
  intro m hm
  obtain ⟨hr,hu⟩ := mem_filter.mp hm
  exact mem_filter.mpr ⟨covered hu, Nat.lt_succ_iff.mp (mem_range.mp hr)⟩

#print axioms covered
#print axioms H_exact
#print axioms H_le
#print axioms H_polynomial
#print axioms zero_density
#print axioms band_density
#print axioms Groenland_Johnston

end CubeSlices
