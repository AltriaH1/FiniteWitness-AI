import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! A conditional certificate for two scalar exterior readings. The hypotheses
are normalized force at most 1.05 and radial tide at least 0.25. This module
does not assume, import or evaluate a lunar field model. -/
namespace PolarTest
noncomputable section
set_option maxHeartbeats 1600000

def force (r x : ℝ) := (x+(1-r^2)*x^3)/2
def tide (r x : ℝ) := 3*x/8+(1-3*r^2)*x^3/4+3*(1-r^2)^2*x^5/8

def A (r b : ℝ) := (1+3*(1-r^2)*b^2)/20 -
    (3/8+3*(1-3*r^2)*b^2/4+15*(1-r^2)^2*b^4/8)
def B (r b : ℝ) := 3*(1-r^2)*b/20 -
    (3*(1-3*r^2)*b/4+15*(1-r^2)^2*b^3/4)
def C (r b z : ℝ) := (1-r^2)/20 - (1-3*r^2)/4 -
    15*(1-r^2)^2*b^2/4 - 15*(1-r^2)^2*b*z/8 - 3*(1-r^2)^2*z^2/8

def valid (r b z M : ℝ) : Prop :=
  0 ≤ b ∧ 0 ≤ 1-r^2 ∧ 0 ≤ z ∧ 0 < M ∧
  0 ≤ A r b ∧ 0 ≤ B r b ∧ 0 ≤ C r b z ∧
  M * (21/20 - force r b) < force r (b+z) - force r b ∧
  tide r b + (21/20 - force r b)/10 < 1/4

theorem above {r b z M : ℝ} (h : valid r b z M)
    {x : ℝ} (hx : b ≤ x) (hz : x ≤ b+z) :
    tide r x - tide r b ≤ (force r x - force r b)/10 := by
  obtain ⟨hb, _, _, _, ha, hc, hd, _, _⟩ := h
  let t := x-b
  have ht : 0 ≤ t := sub_nonneg.mpr hx
  have hz' : 0 ≤ z-t := by unfold t; linarith
  have eq : (force r x - force r b)/10 - (tide r x - tide r b) =
       t * (A r b + t*B r b + t^2*(C r b z +
       (z-t)*(15*(1-r^2)^2*b/8+3*(1-r^2)^2*(z+t)/8))) := by
    unfold A B C t force tide
    ring
  have zp : 0 ≤ z := by linarith
  apply sub_nonneg.mp
  rw [eq]
  positivity

theorem ordered {r x y : ℝ} (hr : 0 ≤ 1-r^2) (hx : 0 ≤ x) (h : x ≤ y) :
    force r x ≤ force r y := by
  unfold force
  have hc := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx h 3) hr
  linarith only [hc,h]

variable {ι : Type*} [Fintype ι]
def reading (w x : ι → ℝ) (f : ℝ → ℝ) := ∑ i, w i * f (x i)

theorem no_fit {r b z M : ℝ} (h : valid r b z M)
    (w x : ι → ℝ) (hw : ∑ i, w i = 1)
    (hm : ∀ i, 1 ≤ M * w i) (hx : ∀ i, b ≤ x i)
    (hf : reading w x (force r) ≤ 21/20) :
    reading w x (tide r) < 1/4 := by
  have hv := h
  obtain ⟨hb, hr, hz, hp, _, _, _, hbar, ht⟩ := h
  have wp (i : ι) : 0 ≤ w i :=
    nonneg_of_mul_nonneg_right ((show (0:ℝ) ≤ 1 by norm_num).trans (hm i)) hp
  have shift (f : ℝ → ℝ) :
      ∑ i, w i * (f (x i)-f b) = reading w x f - f b := by
    simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, hw, one_mul, reading]
  have fg (i : ι) : 0 ≤ force r (x i)-force r b :=
    sub_nonneg.mpr (ordered hr hb (hx i))
  have range_all (i : ι) : x i ≤ b+z := by
    have he : w i * (force r (x i)-force r b) ≤
        ∑ j, w j * (force r (x j)-force r b) := by
      simpa using Finset.single_le_sum (f := fun j => w j * (force r (x j)-force r b))
        (fun j _ => mul_nonneg (wp j) (fg j)) (Finset.mem_univ i)
    rw [shift] at he
    have h1 := mul_le_mul_of_nonneg_right (hm i) (fg i)
    have h2 := mul_le_mul_of_nonneg_left
      (he.trans (sub_le_sub hf le_rfl)) hp.le
    by_contra! bad
    have h3 := ordered hr (add_nonneg hb hz) bad.le
    linarith only [h1,h2,h3,hbar]
  have each (i : ι) : w i * (tide r (x i)-tide r b) ≤
                        w i * (force r (x i)-force r b) / 10 := by
    rw [mul_div_assoc]
    exact mul_le_mul_of_nonneg_left (above hv (hx i) (range_all i)) (wp i)
  have s := Finset.sum_le_sum (s := Finset.univ) (fun i _ => each i)
  simp only [div_eq_mul_inv, ← Finset.sum_mul] at s
  rw [shift, shift, ← div_eq_mul_inv] at s
  linarith only [ht,hf,s]

theorem one_km : valid (1750/1751) (1751/3501) 1000 700000 := by
  norm_num [valid,A,B,C,force,tide]

theorem ten_km : valid (175/176) (176/351) 99 7000 := by
  norm_num [valid,A,B,C,force,tide]

theorem counts (N : ℕ) (hN : 0 < N)
    (x : Fin N → ℝ) (r b z M : ℝ) (h : valid r b z M)
    (hx : ∀ i, b ≤ x i)
    (hf : reading (fun _ => 1/(N:ℝ)) x (force r) ≤ 21/20)
    (ht : 1/4 ≤ reading (fun _ => 1/(N:ℝ)) x (tide r)) :
    M < N := by
  have pos : 0 < (N:ℝ) := by positivity
  have hw : ∑ _i : Fin N, 1/(N:ℝ) = 1 := by simp [ne_of_gt pos]
  by_contra! hn
  have hm (i : Fin N) : 1 ≤ M * (fun _ : Fin N => 1/(N:ℝ)) i := by
    change 1 ≤ M * (1/(N:ℝ))
    rw [← mul_div_assoc, mul_one]
    exact (one_le_div pos).mpr hn
  exact (not_lt.mpr ht) (no_fit h _ x hw hm hx hf)

#print axioms PolarTest.counts
#print axioms PolarTest.one_km
#print axioms PolarTest.ten_km
#print axioms PolarTest.no_fit
#print axioms PolarTest.above
end
end PolarTest
