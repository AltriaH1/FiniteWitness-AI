import DepthCoeff
import DepthRoot

/-! Localize the largest C/A via its exact adjacent ratio. -/
noncomputable section
namespace Depth
open Finset
set_option maxHeartbeats 2800000

def cross (n b k : ℝ) : ℝ :=
  (n-b-k)*(n+k)-(k+1)*(n+b+k-1)

theorem adjacent {n b k : ℕ} (hn : 2 ≤ n) (hb : 1 ≤ b) (hk : k < n-b) :
    ((k:ℝ)+1)*(n+b+(k:ℝ)-1)*ratio n b (k+1) =
       (n-(b:ℝ)-k)*(n+(k:ℝ))*ratio n b k := by
  have ha : large n b k * (n+b+k-1) = large n b (k+1) * (n+k) := by
    have h := Nat.choose_mul_succ_eq (n+b+k-2) (b-1)
    rw [show n+b+k-2+1-(b-1) = n+k by omega,
      show n+b+k-2+1 = n+b+k-1 by omega] at h
    unfold large
    rwa [show n+b+(k+1)-2 = n+b+k-1 by omega]
  have hc : term n b (k+1) * (k+1) = term n b k * (n-b-k) :=
    Nat.choose_succ_right_eq (n-b) k
  have har : (large n b k : ℝ) * (n+b+(k:ℝ)-1) =
      (large n b (k+1) : ℝ)*(n+(k:ℝ)) := by
    have a := congrArg (fun i : ℕ => (i:ℝ)) ha
    dsimp only at a
    rw [Nat.cast_mul, Nat.cast_sub (by omega), Nat.cast_one, Nat.cast_add,
      Nat.cast_add, Nat.cast_mul, Nat.cast_add] at a
    exact a
  have hcr : (term n b (k+1) : ℝ)*(k+1:ℝ) =
      (term n b k : ℝ)*(n-(b:ℝ)-k) := by
    have a := congrArg (fun i : ℕ => (i:ℝ)) hc
    dsimp only at a
    rw [Nat.cast_mul, Nat.cast_add, Nat.cast_one, Nat.cast_mul,
      Nat.cast_sub (by omega), Nat.cast_sub (by omega)] at a
    exact a
  have hp : 0 < (large n b k : ℝ) := by exact_mod_cast large_pos hn b k
  have hp' : 0 < (large n b (k+1) : ℝ) := by exact_mod_cast large_pos hn b (k+1)
  unfold ratio
  field_simp
  linear_combination (term n b (k+1) : ℝ)*(k+1:ℝ)*har +
    (large n b (k+1) : ℝ)*(n+(k:ℝ))*hcr

theorem ratio_pos {n b k : ℕ} (hn : 2 ≤ n) (hk : k ≤ n-b) :
    0 < ratio n b k := by
  unfold ratio term
  exact div_pos (by exact_mod_cast Nat.choose_pos hk)
    (by exact_mod_cast large_pos hn b k)

theorem before_peak {n b k : ℕ} (hn : 2 ≤ n) (hb : 1 ≤ b) (hk : k < n-b)
    (h : ratio n b k ≤ ratio n b (k+1)) : 0 ≤ cross n b k := by
  have h1 : (2:ℝ) ≤ n := by exact_mod_cast hn
  have h2 : 0 < (n:ℝ)+b+k-1 := by linarith [Nat.cast_nonneg (α := ℝ) b, Nat.cast_nonneg (α := ℝ) k]
  have q := mul_le_mul_of_nonneg_left h
    (show 0 ≤ ((k:ℝ)+1)*(n+b+(k:ℝ)-1) by positivity)
  rw [adjacent hn hb hk] at q
  unfold cross
  exact sub_nonneg.mpr (le_of_mul_le_mul_right q (ratio_pos hn hk.le))

theorem after_peak {n b k : ℕ} (hn : 2 ≤ n) (hb : 1 ≤ b) (hk : k < n-b)
    (h : ratio n b (k+1) ≤ ratio n b k) : cross n b k ≤ 0 := by
  have h1 : (2:ℝ) ≤ n := by exact_mod_cast hn
  have h2 : 0 < (n:ℝ)+b+k-1 := by linarith [Nat.cast_nonneg (α := ℝ) b, Nat.cast_nonneg (α := ℝ) k]
  have q := mul_le_mul_of_nonneg_left h
    (show 0 ≤ ((k:ℝ)+1)*(n+b+(k:ℝ)-1) by positivity)
  rw [adjacent hn hb hk] at q
  unfold cross
  exact sub_nonpos.mpr (le_of_mul_le_mul_right q (ratio_pos hn hk.le))

theorem cross_anti {n b x y : ℝ} (hn : 0 < n) (hb : 0 ≤ b)
    (hx : 0 ≤ x) (hy : x ≤ y) :
    cross n b y ≤ cross n b x := by
  unfold cross
  nlinarith [mul_le_mul_of_nonneg_left hy hn.le, mul_le_mul_of_nonneg_left hy hb]

theorem cross_window {t c n b : ℝ} (h : Root t c) (hn : 64 ≤ n)
    (hb : 1 ≤ b-c*n) (hb' : b-c*n ≤ 2) :
    0 < cross n b (n*(t-1/2)-2) ∧ cross n b (n*(t-1/2)) < 0 := by
  have hp : 0 < n := by linarith
  have a := mul_le_mul_of_nonneg_right h.tmin.le hp.le
  have d := mul_le_mul_of_nonneg_right h.cmin.le hp.le
  have he : cross n b (n*(t-1/2)) =
      -(b-c*n)*n*(2*t) - (n+b-1) := by
    unfold cross
    linear_combination -2*n^2*h.relation
  have hw : 0 < n*(2*t) := by linarith
  have ht : cross n b (n*(t-1/2)-2) =
      cross n b (n*(t-1/2)) + 2*(n+2*b+4*n*(t-1/2))-8 := by
    unfold cross
    ring
  constructor
  · linarith [mul_le_mul_of_nonneg_right hb' hw.le]
  · linarith [mul_le_mul_of_nonneg_right hb hw.le]

#print axioms adjacent
#print axioms ratio_pos
#print axioms before_peak
#print axioms after_peak
#print axioms cross_anti
#print axioms cross_window
end Depth
