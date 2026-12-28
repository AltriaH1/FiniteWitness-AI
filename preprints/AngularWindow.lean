import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

noncomputable section
namespace AngularWindow
set_option maxHeartbeats 1400000

/-- The Fejer envelope z is nonnegative and at most one.
    With u the square root of normalized frequency and k the number
    of terms in the kernel, its cube has the endpoint power five. -/
theorem envelope (k u z : ℝ) (hk : 0 < k) (hu : 0 < u) (hz : 0 ≤ z)
    (h1 : z ≤ 1) (h2 : (k*u)^2*z ≤ 1) :
    z^3 ≤ (1 / k^5) * (1 / u^5) := by
  have h3 : (k*u)^5*z^3 ≤ 1 := by
    rcases le_total (k*u) 1 with h|h
    · have p := pow_le_pow_left₀ (show 0 ≤ k*u by positivity) h 5
      have q := pow_le_pow_left₀ hz h1 3
      calc
        _ ≤ 1^5*1^3 := mul_le_mul p q (by positivity) (by norm_num)
        _ = 1 := by norm_num
    · have p := pow_le_pow_left₀ (show 0 ≤ (k*u)^2*z by positivity) h2 3
      calc
        _ ≤ (k*u)*((k*u)^5*z^3) := le_mul_of_one_le_left (by positivity) h
        _ = ((k*u)^2*z)^3 := by ring
        _ ≤ 1^3 := p
        _ = 1 := by norm_num
  rw [mul_pow] at h3
  rw [div_mul_div_comm, one_mul]
  apply (le_div_iff₀ (by positivity : 0 < k^5*u^5)).mpr
  linarith only [h3]

variable {ι κ : Type}

theorem weighted (s : Finset ι) (w p q : ι → ℝ) (C M : ℝ)
    (hc : 0 ≤ C) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hpos : ∀ i ∈ s, |q i| ≤ C*p i)
    (hm : ∑ i ∈ s, w i*p i ≤ M) :
    |∑ i ∈ s, w i*q i| ≤ C*M := by
  calc
    _ ≤ ∑ i ∈ s, |w i*q i| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ s, C*(w i*p i) := by
      apply Finset.sum_le_sum
      intro i hi
      rw [abs_mul,abs_of_nonneg (hw i hi)]
      have d := mul_le_mul_of_nonneg_left (hpos i hi) (hw i hi)
      calc
        _ ≤ w i*(C*p i) := d
        _ = C*(w i*p i) := by ring
    _ = C*(∑ i ∈ s, w i*p i) := by rw [Finset.mul_sum]
    _ ≤ C*M := mul_le_mul_of_nonneg_left hm hc

theorem recover (s : Finset ι) (J : Finset κ)
    (w p : ι → ℝ) (a : κ → ℝ) (V : ι → κ → ℝ) (C M : ℝ)
    (hc : 0 ≤ C) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hpos : ∀ i ∈ s, |1 - ∑ j ∈ J, a j*V i j| ≤ C*p i)
    (hm : ∑ i ∈ s, w i*p i ≤ M) :
    |(∑ i ∈ s, w i) - ∑ j ∈ J, a j*(∑ i ∈ s, w i * V i j)| ≤ C*M := by
  have h := weighted s w p (fun i => 1-∑ j ∈ J, a j*V i j) C M hc hw hpos hm
  simp_rw [mul_sub, mul_one, Finset.mul_sum] at h
  rw [Finset.sum_sub_distrib, Finset.sum_comm (s := s) (t := J)] at h
  have he : (∑ j ∈ J, a j*(∑ i ∈ s, w i * V i j)) =
      ∑ j ∈ J, ∑ i ∈ s, w i*(a j*V i j) := by
    apply Finset.sum_congr rfl
    intro j _
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [he]
  exact h

/-- Two noisy observations in a common relative error interval. -/
theorem noise_overlap (u v e : ℝ) (hv : 0 ≤ v) (he : 0 ≤ e)
    (h : |v-u| ≤ e * min u v) :
    |v-u| ≤ e*u ∧ |v-v| ≤ e*v := by
  refine ⟨h.trans (mul_le_mul_of_nonneg_left (min_le_left _ _) he), ?_⟩
  rw [sub_self,abs_zero]
  exact mul_nonneg he hv

theorem fourth_channel (r b : ℝ) (hb : b ≠ 0) :
    -b / (4 * (-b/(4*r))) = r := by
  field_simp
  ring

theorem noisy_fourth (r e q : ℝ) (hr : 0 < r) (he : 0 ≤ e) (he1 : e < 1)
    (hq : |q-1| ≤ e) :
    |(r / q) / r - 1| ≤ e/(1-e) := by
  have h1 : 1-e ≤ q := by linarith only [(abs_le.mp hq).1]
  have h2 : 0 < q := by linarith only [he1,h1]
  have heq : r/q/r-1 = -(q-1)/q := by
    field_simp
    ring
  rw [heq,abs_div,abs_neg,abs_of_pos h2]
  apply (div_le_div_iff₀ h2 (sub_pos.mpr he1)).mpr
  exact mul_le_mul hq h1 (sub_pos.mpr he1).le he

end AngularWindow
end
#print axioms AngularWindow.envelope
#print axioms AngularWindow.weighted
#print axioms AngularWindow.recover
#print axioms AngularWindow.noise_overlap
#print axioms AngularWindow.fourth_channel
#print axioms AngularWindow.noisy_fourth
