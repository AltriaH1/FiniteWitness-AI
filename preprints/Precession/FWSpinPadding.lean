import FWSpinEnvelopes

noncomputable section
namespace FWSpin

/- A shift u in [-s,s] is recorded by m=s+u, so the physical index is
   K*i + m - s. The absent row has weight exactly zero. -/
def low (s m i : ℕ) : ℝ :=
  if s ≤ K s * i + m then B (K s * i + m - s) / B i else 0

def high (s n j : ℕ) : ℝ := C (K s * j + n) / C j

def diag (s l m n : ℕ) (i : Fin (l+1)) : ℝ :=
  Real.sqrt (low s m i.val * high s n (l-i.val))

theorem low_nonneg (s m i : ℕ) : 0 ≤ low s m i := by
  unfold low
  split
  · exact (div_pos (B_pos _) (B_pos _)).le
  · exact le_rfl

theorem high_pos (s n j : ℕ) : 0 < high s n j := div_pos (C_pos _) (C_pos _)

theorem diag_sq (s l m n : ℕ) (i : Fin (l+1)) :
    diag s l m n i ^ 2 = low s m i.val * high s n (l-i.val) :=
  Real.sq_sqrt (mul_nonneg (low_nonneg _ _ _) (high_pos _ _ _).le)

theorem low_center (s i : ℕ) : low s s i = B (K s * i) / B i := by
  rw [low, if_pos (Nat.le_add_left _ _), Nat.add_sub_cancel]

theorem low_negative {s m : ℕ} (hm : m < s) : low s m 0 = 0 := by
  rw [low, Nat.mul_zero, zero_add, if_neg (not_le.mpr hm)]

theorem low_positive {s m : ℕ} (hm : s < m) : low s m 0 ≤ 1/2 := by
  rw [low, Nat.mul_zero, zero_add, if_pos hm.le, B_zero, div_one]
  simpa only [B_1] using B_anti.antitone (show 1 ≤ m-s by omega)

theorem low_tail {s m i : ℕ} (hs : 1 ≤ s) (hm : s ≤ m) (hi : 1 ≤ i) :
    low s m i ≤ 2 * B (K s) := by
  rw [low, if_pos (by omega)]
  exact B_interior hs hi (by omega)

theorem low_any_tail {s : ℕ} (hs : 1 ≤ s) (m : ℕ) {i : ℕ} (hi : 1 ≤ i) :
    low s m i ≤ 2 * B (s+1) := by
  rw [low]
  split
  · exact B_padded hs hi (by omega)
  · exact (mul_pos (by norm_num) (B_pos _)).le

theorem low_five {s : ℕ} (hs : 2 ≤ s) {m : ℕ} (hm : m ≠ s) (i : ℕ) :
    low s m i ≤ 5/8 := by
  cases i with
  | zero =>
    rcases lt_or_gt_of_ne hm with h | h
    · rw [low_negative h]
      norm_num
    · linarith only [low_positive h]
  | succ i =>
    exact (low_any_tail (by omega : 1 ≤ s) m (Nat.succ_pos i)).trans
      (by linarith only [B_small (s+1) (by omega)])

theorem low_pos_large {s : ℕ} (hs : 2 ≤ s) {m : ℕ} (hm : s < m) (i : ℕ) :
    low s m i ≤ 1/2 := by
  cases i with
  | zero => exact low_positive hm
  | succ i =>
    apply (low_tail (by omega : 1 ≤ s) hm.le (Nat.succ_pos i)).trans
    have h := B_anti.antitone (show 5 ≤ K s by unfold K; omega)
    rw [B_5] at h
    linarith only [h]

theorem low_unit {s : ℕ} (hs : 1 ≤ s) (m i : ℕ) : low s m i ≤ 1 := by
  cases i with
  | zero =>
    rcases lt_trichotomy m s with h | h | h
    · rw [low_negative h]
      norm_num
    · rw [h, low_center, Nat.mul_zero, B_zero, div_one]
    · linarith only [low_positive h]
  | succ i =>
    apply (low_any_tail hs m (Nat.succ_pos i)).trans
    have h := B_anti.antitone (show 2 ≤ s+1 by omega)
    rw [B_2] at h
    linarith only [h]

def loCap (s m : ℕ) : ℝ :=
  if m = s then 1 else
  if s = 1 then (if m < s then 3/4 else 5/8)
  else (if m < s then 5/8 else 1/2)

def hiCap (s m : ℕ) : ℝ := if m ≤ s then 1 else 116/100

theorem loCap_positive (s m : ℕ) : 0 < loCap s m := by
  unfold loCap
  split_ifs <;> norm_num

theorem hiCap_positive (s m : ℕ) : 0 < hiCap s m := by
  unfold hiCap
  split_ifs <;> norm_num

theorem low_cap {s : ℕ} (hs : 1 ≤ s) (m i : ℕ) : low s m i ≤ loCap s m := by
  unfold loCap
  by_cases hm : m = s
  · rw [if_pos hm]
    exact low_unit hs m i
  rw [if_neg hm]
  by_cases h : s = 1
  · subst s
    rw [if_pos rfl]
    rcases lt_or_gt_of_ne hm with h | h
    · rw [if_pos h]
      cases i with
      | zero => rw [low_negative h]; norm_num
      | succ i =>
        have u := low_any_tail hs m (Nat.succ_pos i)
        rw [show 1 + 1 = (2 : ℕ) by rfl, B_2] at u
        linarith only [u]
    · rw [if_neg (not_lt_of_ge h.le)]
      cases i with
      | zero => linarith only [low_positive h]
      | succ i =>
        have u := low_tail hs h.le (Nat.succ_pos i)
        rw [show K 1 = 3 from rfl, B_3] at u
        linarith only [u]
  · rw [if_neg h]
    rcases lt_or_gt_of_ne hm with h | h
    · rw [if_pos h]
      exact low_five (by omega) hm i
    · rw [if_neg (not_lt_of_ge h.le)]
      exact low_pos_large (by omega) h i

theorem high_cap {s n : ℕ} (hn : n ≤ 2*s) (j : ℕ) :
    high s n j ≤ hiCap s n * Real.sqrt (K s) := by
  unfold high hiCap
  split
  next h =>
    rw [one_mul]
    apply le_trans _ (H_cap s j)
    exact div_le_div_of_nonneg_right (C_mono.monotone (Nat.add_le_add_left h _)) (C_pos _).le
  next =>
    apply le_trans _ (H_cap_loose s j)
    exact div_le_div_of_nonneg_right (C_mono.monotone (Nat.add_le_add_left hn _)) (C_pos _).le

theorem diag_cap {s n : ℕ} (hs : 1 ≤ s) (hn : n ≤ 2*s) (l m : ℕ) (i : Fin (l+1)) :
    diag s l m n i ^ 2 ≤ loCap s m * (hiCap s n * Real.sqrt (K s)) := by
  rw [diag_sq]
  exact mul_le_mul (low_cap hs m _) (high_cap hn _) (high_pos _ _ _).le (loCap_positive _ _).le

#print axioms low_nonneg
#print axioms high_pos
#print axioms diag_sq
#print axioms low_center
#print axioms low_negative
#print axioms low_positive
#print axioms low_tail
#print axioms low_any_tail
#print axioms low_five
#print axioms low_pos_large
#print axioms low_unit
#print axioms loCap_positive
#print axioms hiCap_positive
#print axioms low_cap
#print axioms high_cap
#print axioms diag_cap

end FWSpin
