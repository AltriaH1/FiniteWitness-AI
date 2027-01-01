import FWSpinContract

noncomputable section
namespace FWSpin

open Finset

variable {I J : Type} [Fintype I] [Fintype J]

theorem scaled_caps {V : I → J → ℝ} (hu : Contractive V) {D : I → ℝ} {E : J → ℝ}
    (p : I) (q : J) {a c w z y X : ℝ}
    (ha : 0 < a) (hc : 0 < c) (hw : 0 ≤ w) (h1 : w ≤ 1) (hy : w < y)
    (hdet : y*(1-w)^2*z ≤ (y-w)^2) (hx : y * a * c ≤ X)
    (hp : D p ^ 2 ≤ a) (hpo : ∀ i, i ≠ p → D i ^ 2 ≤ w*a)
    (hq : E q ^ 2 ≤ c) (hqo : ∀ j, j ≠ q → E j ^ 2 ≤ w*c)
    (hz : V p q ^ 2 ≤ z) : Bound V D E X := by
  apply bound_mono _ hx
  apply two_caps hu p q (mul_nonneg hw ha.le) (mul_le_of_le_one_left ha.le h1)
    (mul_nonneg hw hc.le) (mul_le_of_le_one_left hc.le h1) _ _ hp hpo hq hqo hz
  · exact mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_right hy ha) hc
  · linarith only [mul_le_mul_of_nonneg_right hdet (sq_nonneg (a*c))]

theorem energy_positive (x : I → ℝ) : 0 ≤ energy x := sum_nonneg fun _ _ => sq_nonneg _

theorem bound_reverse {V : I → J → ℝ} {D : I → ℝ} {E : J → ℝ} {X : ℝ}
    (hX : 0 ≤ X) (h : Bound V D E X) :
    Bound (fun j i => V i j) E D X := by
  intro y
  let u := fun j => E j * act (fun j i => V i j) (fun i => D i * y i) j
  let t := fun i => D i * act V (fun j => E j * u j) i
  have he : energy u = ∑ i, y i * t i := by
    unfold energy
    calc
      _ = ∑ j, u j * (E j * ∑ i, V i j * (D i * y i)) := by
        simp only [sq]
        rfl
      _ = _ := by
        dsimp [t, act]
        simp_rw [mul_sum]
        rw [sum_comm]
        refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
        ring
  have hy := energy_positive y
  have ht : energy t ≤ X * energy u := h u
  have hsq : energy u ^ 2 ≤ energy y * (X * energy u) := by
    apply le_trans _ (mul_le_mul_of_nonneg_left ht hy)
    rw [he]
    exact sum_mul_sq_le_sq_mul_sq univ y t
  change energy u ≤ X * energy y
  rcases (energy_positive u).eq_or_lt with h0 | h0
  · rw [← h0]
    exact mul_nonneg hX hy
  · apply le_of_mul_le_mul_left _ h0
    linarith only [hsq]

#print axioms scaled_caps
#print axioms energy_positive
#print axioms bound_reverse

end FWSpin
