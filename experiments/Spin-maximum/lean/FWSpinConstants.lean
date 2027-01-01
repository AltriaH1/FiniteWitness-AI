import FWSpinBinomial

noncomputable section
namespace FWSpin

@[simp] theorem B_1 : B 1 = 1/2 := by
  change B (0 + 1) = _
  rw [B_step]
  norm_num

@[simp] theorem B_2 : B 2 = 3/8 := by
  change B (1 + 1) = _
  rw [B_step]
  norm_num

@[simp] theorem B_3 : B 3 = 5/16 := by
  change B (2 + 1) = _
  rw [B_step]
  norm_num

@[simp] theorem B_4 : B 4 = 35/128 := by
  change B (3 + 1) = _
  rw [B_step]
  norm_num

@[simp] theorem B_5 : B 5 = 63/256 := by
  change B (4 + 1) = _
  rw [B_step]
  norm_num

@[simp] theorem B_6 : B 6 = 231/1024 := by
  change B (5 + 1) = _
  rw [B_step]
  norm_num

@[simp] theorem B_7 : B 7 = 429/2048 := by
  change B (6 + 1) = _
  rw [B_step]
  norm_num

@[simp] theorem B_8 : B 8 = 6435/32768 := by
  change B (7 + 1) = _
  rw [B_step]
  norm_num

@[simp] theorem B_9 : B 9 = 12155/65536 := by
  change B (8 + 1) = _
  rw [B_step]
  norm_num

/-- An elementary substitute for Wallis, with room for the 0.999 factor. -/
theorem C_floor (s : ℕ) (hs : 1 ≤ s) : 81/128 * (K s : ℝ) < C s ^ 2 := by
  rcases hs.eq_or_lt with h | h
  · subst s
    norm_num [C]
  have t : 2 ≤ s := h
  have u := B_lo t
  change (4 * (↑(2:ℕ) : ℝ) + 1) * B 2 ^ 2 ≤ (4 * s + 1 : ℝ) * B s ^ 2 at u
  rw [B_2] at u
  norm_num at u
  rw [K_cast, C, mul_pow, sq (2*(s:ℝ)+1), mul_assoc]
  rw [mul_comm (81/128 : ℝ)]
  apply mul_lt_mul_of_pos_left _ (by positivity)
  linarith only [u, pow_pos (B_pos s) 2]

theorem C_margin (s : ℕ) (hs : 1 ≤ s) :
    5/8 * (K s : ℝ) < (999/1000 * C s)^2 := by
  rw [mul_pow]
  linarith only [C_floor s hs, K_pos s]

theorem B_small (n : ℕ) (hn : 3 ≤ n) : B n ≤ 5/16 := by
  simpa using B_anti.antitone hn

theorem B_unit (n : ℕ) : B n ≤ 1 := by
  simpa using B_anti.antitone (Nat.zero_le n)

#print axioms B_1
#print axioms B_2
#print axioms B_3
#print axioms B_4
#print axioms B_5
#print axioms B_6
#print axioms B_7
#print axioms B_8
#print axioms B_9
#print axioms C_floor
#print axioms C_margin
#print axioms B_small
#print axioms B_unit

end FWSpin
