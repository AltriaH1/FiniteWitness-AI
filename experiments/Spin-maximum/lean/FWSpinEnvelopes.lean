import FWSpinStride
import FWSpinConstants

noncomputable section
namespace FWSpin

def H (s j : ℕ) : ℝ := C (K s * j + s) / C j

theorem H_pos (s j : ℕ) : 0 < H s j := div_pos (C_pos _) (C_pos _)

theorem H_base (s : ℕ) : H s 0 = C s := by simp [H]

theorem H_mono (s : ℕ) (hs : 1 ≤ s) : Monotone (H s) := C_strided s hs

theorem K_expand (s j : ℕ) : j ≤ K s * j := by
  unfold K
  rw [Nat.add_mul, Nat.one_mul]
  omega

theorem C_cap {a b : ℕ} {d : ℝ} (h : a ≤ b) (hd : 0 ≤ d)
    (hu : 4 * (b:ℝ) + 3 ≤ d^2 * (4 * a + 3)) : C b / C a ≤ d := by
  rw [div_le_iff₀ (C_pos _)]
  apply (sq_le_sq₀ (C_pos _).le (mul_nonneg hd (C_pos _).le)).mp
  rw [mul_pow]
  apply le_of_mul_le_mul_left _ (show 0 < 4 * (a:ℝ) + 3 by positivity)
  exact (C_hi h).trans (by
    linarith only [mul_le_mul_of_nonneg_right hu (sq_nonneg (C a))])

theorem H_cap (s j : ℕ) : H s j ≤ Real.sqrt (K s) := by
  apply C_cap ((K_expand s j).trans (Nat.le_add_right _ _)) (Real.sqrt_nonneg _)
  rw [Real.sq_sqrt (K_pos _).le, Nat.cast_add, Nat.cast_mul, K_cast]
  linarith only [Nat.cast_nonneg (α := ℝ) s]

theorem H_cap_loose (s j : ℕ) :
    C (K s * j + 2*s) / C j ≤ 116/100 * Real.sqrt (K s) := by
  apply C_cap ((K_expand s j).trans (Nat.le_add_right _ _)) (by positivity)
  rw [mul_pow, Real.sq_sqrt (K_pos _).le, Nat.cast_add, Nat.cast_mul, Nat.cast_mul,
    Nat.cast_ofNat, K_cast]
  linarith only [Nat.cast_nonneg (α := ℝ) s, Nat.cast_nonneg (α := ℝ) j,
    mul_nonneg (Nat.cast_nonneg (α := ℝ) s) (Nat.cast_nonneg (α := ℝ) j)]

theorem B_interior {s i n : ℕ} (hs : 1 ≤ s) (hi : 1 ≤ i)
    (hn : K s * i ≤ n) : B n / B i ≤ 2 * B (K s) := by
  have h : B (K s * i) / B i ≤ B (K s * 1) / B 1 := B_strided s hs hi
  rw [Nat.mul_one, B_1] at h
  have hh := div_le_div_of_nonneg_right (B_anti.antitone hn) (B_pos i).le
  linarith only [h, hh]

theorem B_padded {s i n : ℕ} (hs : 1 ≤ s) (hi : 1 ≤ i)
    (hn : K s * i - s ≤ n) : B n / B i ≤ 2 * B (s+1) := by
  have h : B (K s * i - s) / B i ≤ B (K s * 1 - s) / B 1 := B_shifted s hs hi
  rw [Nat.mul_one, show K s - s = s+1 by unfold K; omega, B_1] at h
  have hh := div_le_div_of_nonneg_right (B_anti.antitone hn) (B_pos i).le
  linarith only [h, hh]

theorem B_except {i n : ℕ} (hi : 2 ≤ i)
    (hn : 3*i - 1 ≤ n) : B n / B i ≤ 21/32 := by
  have h : B (3*i - 1) / B i ≤ B (3*2 - 1) / B 2 := B_shifted 1 (by decide) hi
  norm_num only [show (3*2 - 1 : ℕ) = 5 by rfl, B_2, B_5] at h
  have hh := div_le_div_of_nonneg_right (B_anti.antitone hn) (B_pos i).le
  linarith only [h, hh]

#print axioms H_pos
#print axioms H_base
#print axioms H_mono
#print axioms K_expand
#print axioms C_cap
#print axioms H_cap
#print axioms H_cap_loose
#print axioms B_interior
#print axioms B_padded
#print axioms B_except

end FWSpin
