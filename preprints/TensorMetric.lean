import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Finite inverse tensor virial problem, in coordinates of the symmetric matrices.
A row of P gives the coordinates of one edge dyad, and H the dual coordinates
of the metric. The coverage assumption is injectivity of the linear readings.
This file is about uniqueness given exact readings, without time integration.
-/
namespace TensorMetric
noncomputable section
set_option maxHeartbeats 1000000

variable {I J : Type} [Fintype I] [Fintype J]

def read (P : I → J → ℝ) (H : J → ℝ) (i : I) : ℝ :=
  ∑ j, P i j * H j

def tensor (P : I → J → ℝ) (w x : I → ℝ) (j : J) : ℝ :=
  ∑ i, w i * (1 / (x i)^3) * P i j

def gap (x y : ℝ) : ℝ := (1 / x^3 - 1 / y^3) * (x^2 - y^2)

theorem gapFactor (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    gap x y = -((x-y)^2 * (x+y) * (x^2 + x*y + y^2)) / (x^3*y^3) := by
  unfold gap
  field_simp
  ring

theorem loss (x y : ℝ) (hx : 0 < x) (hy : 0 < y) (hn : x ≠ y) :
    gap x y < 0 := by
  rw [gapFactor x y hx hy]
  have hs : 0 < (x-y)^2 := sq_pos_of_ne_zero (sub_ne_zero.mpr hn)
  exact div_neg_of_neg_of_pos (neg_neg_of_pos (by positivity)) (by positivity)

theorem nonpos (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    gap x y ≤ 0 := by
  by_cases h : x = y
  · subst y
    simp [gap]
  · exact (loss x y hx hy h).le

theorem duality (P : I → J → ℝ) (w x y : I → ℝ) (H D : J → ℝ)
    (hx : ∀ i, read P H i = (x i)^2) (hy : ∀ i, read P D i = (y i)^2) :
    ∑ j, (H j - D j) * (tensor P w x j - tensor P w y j) =
    ∑ i, w i * gap (x i) (y i) := by
  unfold tensor
  simp only [← Finset.sum_sub_distrib, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  unfold gap
  rw [← hx i, ← hy i]
  unfold read
  simp only [← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem sameRadii (P : I → J → ℝ) (w x y : I → ℝ) (H D : J → ℝ)
    (hw : ∀ i, 0 < w i) (hx : ∀ i, 0 < x i) (hy : ∀ i, 0 < y i)
    (hH : ∀ i, read P H i = (x i)^2) (hD : ∀ i, read P D i = (y i)^2)
    (ht : tensor P w x = tensor P w y) :
    x = y := by
  have eq := duality P w x y H D hH hD
  rw [ht] at eq
  have zero : ∑ i, w i * gap (x i) (y i) = 0 := by simpa using eq.symm
  have h : ∀ i ∈ (Finset.univ : Finset I), w i * gap (x i) (y i) ≤ 0 :=
    fun i _ => mul_nonpos_of_nonneg_of_nonpos (hw i).le (nonpos _ _ (hx i) (hy i))
  have h0 := (Finset.sum_eq_zero_iff_of_nonpos h).mp zero
  funext i
  by_contra bad
  exact (mul_neg_of_pos_of_neg (hw i) (loss _ _ (hx i) (hy i) bad)).ne (h0 i (Finset.mem_univ i))

theorem metricUnique (P : I → J → ℝ) (w x y : I → ℝ) (H D : J → ℝ)
    (hw : ∀ i, 0 < w i) (hx : ∀ i, 0 < x i) (hy : ∀ i, 0 < y i)
    (hH : ∀ i, read P H i = (x i)^2) (hD : ∀ i, read P D i = (y i)^2)
    (ht : tensor P w x = tensor P w y) (hP : Function.Injective (read P)) :
    H = D := by
  have he := sameRadii P w x y H D hw hx hy hH hD ht
  apply hP
  funext i
  rw [hH i, hD i, he]

theorem polar (a b c d e f : ℝ) (ha : a = d) (hb : b = e)
    (hedge : a + b - 2*c = d + e - 2*f) :
    c = f := by
  linarith

theorem pairMoment (w a b x y : ℝ) :
    w * ((x-y)*a + (y-x)*b) = w * (x-y) * (a-b) := by
  ring

theorem undoTime (v a q k : ℝ) (h : k ≠ 0) :
    ((k^2*a+q*v) - q*((k*v)/k))/k^2 = a := by
  field_simp

end
end TensorMetric
