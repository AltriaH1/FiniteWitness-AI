import Mathlib.Data.Real.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Algebraic certificate for the energy of the passive optical frame.
The mean and second-moment hypotheses are the frame and Welch identities. -/
namespace FWI
open scoped BigOperators

noncomputable def A (k d : ℝ) := d*(k^2+1)+4*k
noncomputable def B (k d : ℝ) := d^2*k^2+2*d*k-2*k^2+2
noncomputable def H (k d : ℝ) := (d+2)*(k^2+d*k+1)^2
noncomputable def slope (k d : ℝ) := H k d+A k d-(2*k+1+d)*B k d
noncomputable def f (d x : ℝ) := x*(1+x)/(1+d*x+x^2)
noncomputable def gap (k d x : ℝ) :=
    (1-x)*(k*x-1)^2*(B k d+A k d*x)/(1+d*x+x^2)

theorem Apos {k d : ℝ} (hk : 0 < k) (hd : 0 < d) : 0 < A k d := by
  unfold A
  positivity

theorem Hpos {k d : ℝ} (hk : 0 < k) (hd : 0 < d) : 0 < H k d := by
  unfold H
  positivity

theorem identity {d x : ℝ} (k : ℝ) (hd : 0 < d) (hx : 0 ≤ x) :
    B k d+slope k d*x-k^2*A k d*x^2-H k d*f d x = gap k d x := by
  have h : 0 < 1+d*x+x^2 := by positivity
  unfold gap f
  field_simp
  unfold slope H B A
  ring

theorem gap_nonneg {k d x : ℝ} (hk : 0 < k) (hd : 0 < d)
    (hb : 0 ≤ B k d) (hx : 0 ≤ x) (ht : x ≤ 1) : 0 ≤ gap k d x := by
  have h := Apos hk hd
  have h1 := sub_nonneg.mpr ht
  unfold gap
  positivity

theorem gap_zero {k d x : ℝ} (hk : 0 < k) (hd : 0 < d)
    (hb : 0 ≤ B k d) (hx : 0 ≤ x) (h : gap k d x=0) :
    x=1 ∨ k*x=1 ∨ (B k d=0 ∧ x=0) := by
  have ht : 0 < 1+d*x+x^2 := by positivity
  unfold gap at h
  have hj := (div_eq_zero_iff.mp h).resolve_right ht.ne'
  rcases mul_eq_zero.mp hj with z|z
  · rcases mul_eq_zero.mp z with f1|f2
    · left; linarith
    · right; left
      exact sub_eq_zero.mp (sq_eq_zero_iff.mp f2)
  · have hA := Apos hk hd
    have hn : 0 ≤ A k d*x := by positivity
    right; right
    have he : A k d*x = 0 := by linarith
    exact ⟨by linarith, (mul_eq_zero.mp he).resolve_left hA.ne'⟩

theorem mub_root {k r d : ℝ} (hk : 3 ≤ k) (hr : 0 ≤ r) (h : r^2=2*k^2-1)
    (e : d*k=r-1) : B k d=0 ∧ 1 < d ∧ d < 2 := by
  have h1 : k+1 < r := by nlinarith
  have h2 : r < 2*k+1 := by nlinarith
  refine ⟨?_, by nlinarith, by nlinarith⟩
  unfold B
  rw [← mul_pow,e]
  nlinarith

theorem sic_range {k d : ℝ} (hk : 0 < k) (hd : 0 < d) (ht : 2 ≤ d^2) :
    0 < B k d := by
  unfold B
  nlinarith [mul_le_mul_of_nonneg_right ht (sq_nonneg k)]

variable {J : Type*} [Fintype J]
noncomputable def ceiling (k d m : ℝ) :=
    B k d+slope k d*(1/m)-k^2*A k d*(2/(m*(m+1)))

theorem slack (p x : J → ℝ) (k d m : ℝ)
    (hd : 0 < d) (hx : ∀ j, 0 ≤ x j)
    (h0 : ∑ j, p j=1) (h1 : ∑ j, p j*x j = 1/m) :
    ceiling k d m-H k d*(∑ j, p j*f d (x j)) =
    k^2*A k d*((∑ j, p j*x j^2)-2/(m*(m+1))) + ∑ j, p j*gap k d (x j) := by
  have he : (∑ j, p j*gap k d (x j)) =
      ∑ j, (B k d*p j+slope k d*(p j*x j)-
          k^2*A k d*(p j*x j^2)-H k d*(p j*f d (x j))) := by
    apply Finset.sum_congr rfl
    intro j _
    rw [← identity k hd (hx j)]
    ring
  rw [he]
  simp only [Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,h0,h1]
  unfold ceiling
  ring

theorem energy_upper (p x : J → ℝ) {k d m : ℝ} (hk : 0 < k) (hd : 0 < d)
    (hb : 0 ≤ B k d) (hp : ∀ j, 0 ≤ p j) (hx : ∀ j, 0 ≤ x j) (ht : ∀ j, x j ≤ 1)
    (h0 : ∑ j, p j=1) (h1 : ∑ j, p j*x j = 1/m)
    (h2 : 2/(m*(m+1)) ≤ ∑ j, p j*x j^2) :
    H k d*(∑ j, p j*f d (x j)) ≤ ceiling k d m := by
  apply sub_nonneg.mp
  rw [slack p x k d m hd hx h0 h1]
  have ha := Apos hk hd
  have ht' := sub_nonneg.mpr h2
  exact add_nonneg (by positivity) (Finset.sum_nonneg fun j _ =>
    mul_nonneg (hp j) (gap_nonneg hk hd hb (hx j) (ht j)))

#print axioms Apos
#print axioms Hpos
#print axioms identity
#print axioms gap_nonneg
#print axioms gap_zero
#print axioms mub_root
#print axioms sic_range
#print axioms slack
#print axioms energy_upper

end FWI
