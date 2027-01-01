import FWSpinBinomial

noncomputable section
namespace FWSpin

theorem cross_square {x y w z a b c d : ℝ} (hx : 0 < x) (hy : 0 < y)
    (hw : 0 < w) (hz : 0 < z) (ha : 0 < a) (hc : 0 < c)
    (h1 : a * x^2 ≤ b * y^2) (h2 : c * w^2 ≤ d * z^2)
    (h3 : b*d ≤ a*c) : x*w ≤ y*z := by
  apply (sq_le_sq₀ (by positivity) (by positivity)).mp
  rw [mul_pow, mul_pow]
  apply le_of_mul_le_mul_left _ (show 0 < a*c by positivity)
  calc
    _ = a*x^2 * (c*w^2) := by ring
    _ ≤ b*y^2 * (d*z^2) := mul_le_mul h1 h2 (by positivity) (by
      exact le_trans (by positivity) h1)
    _ = b*d * (y^2*z^2) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right h3 (by positivity)

theorem B_stride (p k i : ℕ) (h : 4 * (3*p+1 : ℝ) ≤ 3*k*(4*i+1)) :
    B (p+k) / B (i+1) ≤ B p / B i := by
  apply (div_le_div_iff₀ (B_pos _) (B_pos _)).mpr
  have h1 : (3*↑(p+k:ℕ)+1 : ℝ) * B (p+k)^2 ≤ (3*p+1 : ℝ) * B p ^2 :=
    B_hi (Nat.le_add_right p k)
  have h2 : (4*i+1 : ℝ) * B i^2 ≤ (4*↑(i+1:ℕ)+1 : ℝ) * B (i+1)^2 :=
    B_lo (Nat.le_succ i)
  refine cross_square (B_pos _) (B_pos _) (B_pos _) (B_pos _) ?_ ?_ h1 h2 ?_
  · positivity
  · positivity
  · push_cast
    linarith only [h]

theorem C_stride (p k i : ℕ) (h : 4 * (5*p+4 : ℝ) ≤ 5*k*(4*i+3)) :
    C p / C i ≤ C (p+k) / C (i+1) := by
  apply (div_le_div_iff₀ (C_pos _) (C_pos _)).mpr
  have h1 := C_lo (Nat.le_add_right p k)
  have h2 := C_hi (Nat.le_succ i)
  refine cross_square (C_pos _) (C_pos _) (C_pos _) (C_pos _) ?_ ?_ h1 h2 ?_
  · positivity
  · positivity
  · push_cast
    linarith only [h]

theorem B_strided (s : ℕ) (hs : 1 ≤ s) :
    Antitone (fun i : ℕ => B (K s * i) / B i) := by
  apply antitone_nat_of_succ_le
  intro i
  rw [Nat.mul_succ]
  apply B_stride
  rw [Nat.cast_mul, K_cast]
  linarith only [show (1 : ℝ) ≤ s by exact_mod_cast hs]

theorem B_shifted (s : ℕ) (hs : 1 ≤ s) :
    Antitone (fun i : ℕ => B (K s * i - s) / B i) := by
  apply antitone_nat_of_succ_le
  intro i
  cases i with
  | zero =>
    have hi : K s * (0+1) - s = s+1 := by unfold K; omega
    rw [hi, Nat.mul_zero, Nat.zero_sub, B_zero, div_one, div_le_iff₀ (B_pos _), one_mul]
    exact B_anti.antitone (by omega)
  | succ i =>
    have hp : s ≤ K s * (i+1) := by rw [Nat.mul_succ]; unfold K; omega
    rw [Nat.mul_succ (K s) (i + 1),
      show K s * (i+1) + K s - s = K s * (i+1) - s + K s by omega]
    apply B_stride
    rw [Nat.cast_sub hp, Nat.cast_mul, K_cast]
    linarith only [show (1 : ℝ) ≤ s by exact_mod_cast hs]

theorem C_strided (s : ℕ) (hs : 1 ≤ s) :
    Monotone (fun i : ℕ => C (K s * i + s) / C i) := by
  apply monotone_nat_of_le_succ
  intro i
  rw [Nat.mul_succ, Nat.add_right_comm]
  apply C_stride
  rw [Nat.cast_add, Nat.cast_mul, K_cast]
  linarith only [show (1 : ℝ) ≤ s by exact_mod_cast hs]

#print axioms cross_square
#print axioms B_stride
#print axioms C_stride
#print axioms B_strided
#print axioms B_shifted
#print axioms C_strided

end FWSpin
