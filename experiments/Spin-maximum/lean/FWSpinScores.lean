import FWSpinFactor

noncomputable section
namespace FWSpin

open Finset

def mass (N : ℕ) (x : ℕ → ℝ) : ℝ := ∑ i ∈ range (N+1), x i ^ 2
def left (M : ℕ) (x : ℕ → ℝ) (i : Idx M) : ℝ := (-1:ℝ)^i.val * x (2*i.val)
def right (M : ℕ) (x : ℕ → ℝ) (j : Idx M) : ℝ :=
  (-1:ℝ)^(M-j.val) * x (2*(M-j.val)+1)

def oddForm (s M : ℕ) (x : ℕ → ℝ) : ℝ :=
  2 * ∑ i, left M x i * act (filtered M s) (right M x) i

theorem mass_nonneg (N : ℕ) (x : ℕ → ℝ) : 0 ≤ mass N x :=
  sum_nonneg fun _ _ => sq_nonneg _

theorem parity_split (M : ℕ) (f : ℕ → ℝ) :
    (∑ i ∈ range (2*M), f i) =
    (∑ i ∈ range M, f (2*i)) + ∑ i ∈ range M, f (2*i+1) := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [Nat.mul_succ, sum_range_succ, sum_range_succ, ih,
      sum_range_succ (fun i => f (2*i)), sum_range_succ (fun i => f (2*i+1))]
    ring

theorem rephase_sq (i : ℕ) (t : ℝ) : ((-1:ℝ)^i*t)^2 = t^2 := by
  rw [mul_pow, ← pow_mul, mul_comm i, pow_mul]
  norm_num

theorem odd_mass (M : ℕ) (x : ℕ → ℝ) :
    mass (2*M+1) x = energy (left M x) + energy (right M x) := by
  unfold mass energy left right
  simp_rw [rephase_sq]
  rw [show 2*M+1+1 = 2*(M+1) by omega, parity_split,
    Fin.sum_univ_eq_sum_range (fun i => x (2*i)^2),
    Fin.sum_univ_eq_sum_range (fun j => x (2*(M-j)+1)^2),
    mirror M (fun j => x (2*j+1)^2)]

theorem quadratic_gap {I : Type} [Fintype I] (x y : I → ℝ) (r a : ℝ)
    (hr : 0 < r) (h : energy y ≤ r^2*a) :
    2 * (∑ i, x i * y i) ≤ r * (energy x + a) := by
  have hz : 0 ≤ ∑ i, (r*x i - y i)^2 := sum_nonneg fun _ _ => sq_nonneg _
  have he : (∑ i, (r*x i - y i)^2) =
      r^2 * energy x - 2*r*(∑ i, x i*y i) + energy y := by
    unfold energy
    rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    exact sum_congr rfl fun _ _ => by ring
  apply le_of_mul_le_mul_left _ hr
  linarith only [h, he, hz]

theorem odd_gap {s M : ℕ} (hs : 1 ≤ s) (hne : M ≠ s) (x : ℕ → ℝ) :
    oddForm s M x ≤ 999/1000 * B s * mass (2*M+1) x := by
  rw [odd_mass]
  exact quadratic_gap _ _ _ _ (mul_pos (by norm_num) (B_pos s)) (crossed_gap hs hne _)

theorem odd_winner (s : ℕ) (x : ℕ → ℝ) :
    oddForm s s x = 2 * B s * x 0 * ((-1:ℝ)^s * x (2*s+1)) := by
  unfold oddForm act
  simp [winning_entry, ite_mul, mul_ite, left, right, ite_and]
  ring

theorem outer_pair (j : ℕ) (x : ℕ → ℝ) :
    mass j x + x (j+1)^2 = mass (j+1) x := by
  unfold mass
  rw [sum_range_succ _ (j+1)]

theorem mass_le {j k : ℕ} (h : j ≤ k) (x : ℕ → ℝ) : mass j x ≤ mass k x := by
  induction k, h using Nat.le_induction with
  | base => exact le_rfl
  | succ k _ ih =>
    rw [← outer_pair]
    exact ih.trans (le_add_of_nonneg_right (sq_nonneg _))

theorem mass_zero (x : ℕ → ℝ) : mass 0 x = x 0^2 := by simp [mass]

theorem corners (j : ℕ) (x : ℕ → ℝ) :
    x 0 ^ 2 + x (j+1)^2 ≤ mass (j+1) x := by
  rw [← outer_pair, ← mass_zero]
  exact add_le_add_right (mass_le (Nat.zero_le _) x) _

theorem odd_top (s : ℕ) (x : ℕ → ℝ) :
    oddForm s s x ≤ B s * mass (2*s+1) x := by
  rw [odd_winner, show 2 * B s * x 0 * ((-1:ℝ)^s * x (2*s+1)) =
      B s * (2*x 0*((-1:ℝ)^s * x (2*s+1))) by ring]
  apply mul_le_mul_of_nonneg_left _ (B_pos _).le
  apply le_trans _ (corners (2*s) x)
  have h := sq_nonneg (x 0 - (-1:ℝ)^s * x (2*s+1))
  rw [sub_sq, rephase_sq] at h
  linarith only [h]

theorem winner_iff (s : ℕ) (x : ℕ → ℝ) :
    oddForm s s x = B s * mass (2*s+1) x ↔
    x 0 = (-1:ℝ)^s * x (2*s+1) ∧ mass (2*s) x = x 0^2 := by
  rw [odd_winner, ← outer_pair, show 2 * B s * x 0 * ((-1:ℝ)^s * x (2*s+1)) =
      B s * (2*x 0*((-1:ℝ)^s * x (2*s+1))) by ring]
  rw [show ∀ a b : ℝ, B s * a = B s * b ↔ a = b from fun _ _ =>
    ⟨mul_left_cancel₀ (B_pos s).ne', congrArg (B s * ·)⟩]
  have h := sq_nonneg (x 0 - (-1:ℝ)^s * x (2*s+1))
  rw [sub_sq, rephase_sq] at h
  have h0 := mass_le (Nat.zero_le (2*s)) x
  rw [mass_zero] at h0
  constructor
  · intro e
    constructor
    · apply sub_eq_zero.mp
      apply sq_eq_zero_iff.mp
      rw [sub_sq, rephase_sq]
      linarith only [e, h0, h]
    · linarith only [e, h0, h]
  · rintro ⟨he,hm⟩
    rw [hm, he]
    linarith only [rephase_sq s (x (2*s+1))]

#print axioms mass_nonneg
#print axioms parity_split
#print axioms rephase_sq
#print axioms odd_mass
#print axioms quadratic_gap
#print axioms odd_gap
#print axioms odd_winner
#print axioms outer_pair
#print axioms mass_le
#print axioms mass_zero
#print axioms corners
#print axioms odd_top
#print axioms winner_iff

end FWSpin
