import FWSpinBinomial
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

noncomputable section
namespace FWSpin

open Finset

variable {I J : Type} [Fintype I] [Fintype J]

def act (U : I → J → ℝ) (x : J → ℝ) (i : I) : ℝ := ∑ j, U i j * x j
def energy (x : I → ℝ) : ℝ := ∑ i, x i ^ 2

structure Contractive (U : I → J → ℝ) : Prop where
  action : ∀ x, energy (act U x) ≤ energy x
  rows : ∀ i, energy (U i) ≤ 1

def Bound (U : I → J → ℝ) (D : I → ℝ) (E : J → ℝ) (X : ℝ) : Prop :=
  ∀ x : J → ℝ, (∑ i, (D i * act U (fun j => E j * x j) i) ^ 2) ≤ X * energy x

theorem peak_sum (f x : I → ℝ) (p : I) (a b : ℝ)
    (h : f p ≤ a) (ho : ∀ i, i ≠ p → f i ≤ b) :
    (∑ i, f i * x i ^ 2) ≤ b * energy x + (a-b) * x p ^ 2 := by
  classical
  calc
    _ ≤ ∑ i, (b * x i ^ 2 + if i = p then (a-b) * x p ^ 2 else 0) := by
      apply sum_le_sum
      intro i _
      by_cases e : i = p
      · rw [e, if_pos rfl]
        linarith only [mul_le_mul_of_nonneg_right h (sq_nonneg (x p))]
      · rw [if_neg e, add_zero]
        exact mul_le_mul_of_nonneg_right (ho i e) (sq_nonneg _)
    _ = _ := by simp [sum_add_distrib, ← mul_sum, energy]

theorem weight_mono {v c b X : ℝ} (hv : v ≤ c) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hx : b*c < X) : v / (X-b*v) ≤ c / (X-b*c) := by
  have hp := (mul_le_mul_of_nonneg_left hv hb).trans_lt hx
  rw [div_le_div_iff₀ (sub_pos.mpr hp) (sub_pos.mpr hx)]
  have hx' := (mul_nonneg hb hc).trans hx.le
  linarith only [mul_le_mul_of_nonneg_left hv hx']

theorem wedge_scalar {a b c d z X : ℝ}
    (hb : 0 ≤ b) (hdc : d ≤ c)
    (hc : b*c < X)
    (hdet : X*(a-b)*(c-d)*z ≤ (X-a*d)*(X-b*c)) :
    (a-b) * (d / (X-b*d) + (c / (X-b*c) - d / (X-b*d))*z) ≤ 1 := by
  have hu := sub_pos.mpr hc
  have hv := sub_pos.mpr ((mul_le_mul_of_nonneg_left hdc hb).trans_lt hc)
  rw [show d/(X-b*d) + (c/(X-b*c) - d/(X-b*d))*z =
      (d*(X-b*c) + (c-d)*X*z) / ((X-b*d)*(X-b*c)) by
        field_simp
        ring, ← mul_div_assoc, div_le_iff₀ (mul_pos hv hu)]
  linarith only [hdet]

theorem weighted_row (u E x : J → ℝ) (b X : ℝ) (hx : ∀ j, b * E j ^ 2 < X) :
    (∑ j, u j * (E j * x j))^2 ≤
    (∑ j, E j ^ 2 / (X-b*E j ^ 2) * u j ^ 2) *
      (X * energy x - b * energy (fun j => E j * x j)) := by
  rw [show X * energy x - b * energy (fun j => E j * x j) =
      ∑ j, (X-b*E j^2)*x j^2 by
        unfold energy
        rw [mul_sum, mul_sum, ← sum_sub_distrib]
        apply sum_congr rfl
        intro j _
        ring]
  apply sum_sq_le_sum_mul_sum_of_sq_eq_mul
  · intro j _
    exact mul_nonneg (div_nonneg (sq_nonneg _) (sub_pos.mpr (hx j)).le) (sq_nonneg _)
  · intro j _
    exact mul_nonneg (sub_pos.mpr (hx j)).le (sq_nonneg _)
  · intro j _
    have ht := sub_pos.mpr (hx j)
    field_simp
    ring

theorem two_caps {U : I → J → ℝ} (hu : Contractive U) {D : I → ℝ} {E : J → ℝ}
    (p : I) (q : J) {a b c d z X : ℝ}
    (hb : 0 ≤ b) (hab : b ≤ a) (hd : 0 ≤ d) (hdc : d ≤ c)
    (hc : b*c < X) (hdet : X*(a-b)*(c-d)*z ≤ (X-a*d)*(X-b*c))
    (hp : D p ^ 2 ≤ a) (hpo : ∀ i, i ≠ p → D i ^ 2 ≤ b)
    (hq : E q ^ 2 ≤ c) (hqo : ∀ j, j ≠ q → E j ^ 2 ≤ d)
    (hz : U p q ^ 2 ≤ z) : Bound U D E X := by
  have hco := hd.trans hdc
  have hx : ∀ j, b*E j^2 < X := by
    intro j
    apply lt_of_le_of_lt _ hc
    apply mul_le_mul_of_nonneg_left _ hb
    by_cases he : j = q
    · rwa [he]
    · exact (hqo j he).trans hdc
  let w : J → ℝ := fun j => E j^2 / (X - b*E j^2)
  let A := c / (X-b*c)
  let B' := d / (X-b*d)
  have hdb := (mul_le_mul_of_nonneg_left hdc hb).trans_lt hc
  have hdiff : 0 ≤ A - B' := sub_nonneg.mpr (weight_mono hdc hb hco hc)
  have hw : (a-b) * (∑ j, w j * U p j ^ 2) ≤ 1 := by
    have h := peak_sum w (U p) q A B' (weight_mono hq hb hco hc)
      (fun j he => weight_mono (hqo j he) hb hd hdb)
    have h0 : 0 ≤ B' := div_nonneg hd (sub_pos.mpr hdb).le
    apply le_trans _ (wedge_scalar hb hdc hc hdet)
    apply mul_le_mul_of_nonneg_left _ (sub_nonneg.mpr hab)
    refine h.trans (add_le_add ?_ (mul_le_mul_of_nonneg_left hz hdiff))
    exact mul_le_of_le_one_right h0 (hu.rows p)
  intro x
  let y := fun j => E j * x j
  have hsl : 0 ≤ X * energy x - b * energy y := by
    apply sub_nonneg.mpr
    unfold energy
    rw [mul_sum, mul_sum]
    apply sum_le_sum
    intro j _
    dsimp [y]
    rw [mul_pow, ← mul_assoc]
    exact mul_le_mul_of_nonneg_right (hx j).le (sq_nonneg _)
  have htop : (a-b) * act U y p ^ 2 ≤ X * energy x - b * energy y := by
    apply le_trans (mul_le_mul_of_nonneg_left
      (weighted_row (U p) E x b X hx) (sub_nonneg.mpr hab))
    rw [← mul_assoc]
    exact mul_le_of_le_one_left hsl hw
  have h := peak_sum (fun i => D i ^ 2) (act U y) p a b hp hpo
  simp only [mul_pow]
  apply h.trans
  linarith only [htop, mul_le_mul_of_nonneg_left (hu.action y) hb]

theorem bounded_energy (D x : I → ℝ) {a : ℝ} (h : ∀ i, D i ^ 2 ≤ a) :
    energy (fun i => D i * x i) ≤ a * energy x := by
  unfold energy
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  rw [mul_pow]
  exact mul_le_mul_of_nonneg_right (h i) (sq_nonneg _)

theorem cap_product {U : I → J → ℝ} (hu : Contractive U) {D : I → ℝ} {E : J → ℝ}
    {a c X : ℝ} (ha : 0 ≤ a) (hd : ∀ i, D i ^ 2 ≤ a) (he : ∀ j, E j ^ 2 ≤ c)
    (hx : a*c ≤ X) : Bound U D E X := by
  intro x
  let y := fun j => E j * x j
  apply (bounded_energy D (act U y) hd).trans
  apply (mul_le_mul_of_nonneg_left ((hu.action y).trans (bounded_energy E x he)) ha).trans
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_right hx (sum_nonneg fun _ _ => sq_nonneg _)

theorem bound_mono {U : I → J → ℝ} {D : I → ℝ} {E : J → ℝ} {X Y : ℝ}
    (h : Bound U D E X) (hxy : X ≤ Y) : Bound U D E Y := by
  intro x
  exact (h x).trans (mul_le_mul_of_nonneg_right hxy (sum_nonneg fun _ _ => sq_nonneg _))

#print axioms peak_sum
#print axioms weight_mono
#print axioms wedge_scalar
#print axioms weighted_row
#print axioms two_caps
#print axioms bounded_energy
#print axioms cap_product
#print axioms bound_mono

end FWSpin
