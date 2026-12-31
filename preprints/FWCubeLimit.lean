import FWCubeSpectrum
import Mathlib.Analysis.SpecificLimits.Normed

/-! The proportion of realized counts tends to zero, even relative to
any fixed lower dyadic interval. This gives Conjecture C of Groenland
and Johnston with the explicit choice epsilon = 1/2. -/
noncomputable section
namespace CubeSlices
open Finset Filter Topology
open scoped Classical
set_option maxHeartbeats 1800000

theorem tail_bound (A d : ℕ) :
    ∀ᶠ k : ℕ in atTop, A * (1 + (k+2)^d) ≤ 2^k := by
  have h := (tendsto_pow_const_div_const_pow_of_one_lt d
    (show (1:ℝ) < 2 by norm_num)).comp (tendsto_add_atTop_nat 2)
  have g := h.const_mul (8 * (A:ℝ))
  rw [mul_zero] at g
  filter_upwards [(tendsto_order.mp g).2 1 zero_lt_one] with k hk
  change 8 * (A:ℝ) * ((↑(k+2:ℕ):ℝ)^d / 2^(k+2)) < 1 at hk
  rw [← mul_div_assoc,div_lt_iff₀ (by positivity),one_mul] at hk
  have hi : 8*A*(k+2)^d < 2^(k+2) := by exact_mod_cast hk
  rw [pow_add] at hi
  have hn : 1 ≤ (k+2)^d := Nat.one_le_pow _ _ (by omega)
  have hm := Nat.mul_le_mul_left A hn
  rw [Nat.mul_one] at hm
  rw [Nat.mul_add,Nat.mul_one]
  rw [Nat.mul_assoc] at hi
  norm_num at hi
  omega

theorem arbitrarily_sparse (c : ℕ) :
    ∀ᶠ k : ℕ in atTop, c * (spectrum k).card ≤ 2^k := by
  filter_upwards [tail_bound (2*c) (lengthBound (2*c))] with k hk
  have h := counting_bound k (2*c)
  rw [Nat.mul_assoc] at h
  omega

theorem spectrum_density_zero :
    Tendsto (fun k : ℕ => ((spectrum k).card : ℝ) / 2^k) atTop (𝓝 0) := by
  apply tendsto_order.mpr
  constructor
  · intro b hb
    exact Eventually.of_forall fun k => lt_of_lt_of_le hb (by positivity)
  intro b hb
  obtain ⟨c,hc⟩ := exists_nat_gt (1 / b)
  have hcb := (div_lt_iff₀ hb).mp hc
  have hp : (0:ℝ) < c := (by positivity : (0:ℝ) < 1/b).trans hc
  filter_upwards [arbitrarily_sparse c] with k hk
  apply (div_lt_iff₀ (by positivity)).mpr
  apply lt_of_mul_lt_mul_left _ hp.le
  rw [← mul_assoc (↑c : ℝ) b]
  have hc' : (c : ℝ) * (spectrum k).card ≤ 2^k := by exact_mod_cast hk
  have hx := mul_lt_mul_of_pos_right hcb (show (0:ℝ) < 2^k by positivity)
  rw [one_mul] at hx
  exact hc'.trans_lt hx

theorem conjecture_C (M : ℕ) :
    ∀ᶠ k : ℕ in atTop,
      2 * ((spectrum k).filter fun m => m ≤ 2^(k-M)).card ≤ 2^(k-M) := by
  filter_upwards [arbitrarily_sparse (2^M * 2), eventually_ge_atTop M] with k h hk
  apply Nat.le_of_mul_le_mul_left _ (show 0 < 2^M by positivity)
  rw [← pow_add, Nat.add_sub_of_le hk, ← Nat.mul_assoc]
  exact (Nat.mul_le_mul_left _ (card_filter_le _ _)).trans h

#print axioms tail_bound
#print axioms arbitrarily_sparse
#print axioms spectrum_density_zero
#print axioms conjecture_C

end CubeSlices
