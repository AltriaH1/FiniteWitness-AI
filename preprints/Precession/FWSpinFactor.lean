import FWSpinPull

noncomputable section
namespace FWSpin

open Finset

def filtered (M s : ℕ) (i j : Idx M) : ℝ :=
  if 2*i.val ≡ 2*(M-j.val)+1 [MOD K s] then U M i j else 0

theorem denom_scale {M s l m n a b i j : ℕ} (h : Aligned M s l m n)
    (hb : b ≤ l) (hi : At s m a i) (hj : At s n b j) :
    den i (M-j) = (K s : ℝ) * den a (l-b) := by
  have he : (i:ℝ)+s = (K s:ℝ)*a+m := by exact_mod_cast (show i+s = _ from hi)
  rw [den, den, sub_position (aligned_symm h) hb hj, Nat.cast_add, Nat.cast_mul]
  linarith only [he, K_cast s]

theorem diag_scale {M s l m n : ℕ} (h : Aligned M s l m n)
    {a : Idx l} {i : Idx M} (hi : At s m a.val i.val) :
    diag s l m n a * Real.sqrt (q l a.val) = Real.sqrt (q M i.val) := by
  unfold diag
  rw [← Real.sqrt_mul (mul_nonneg (low_nonneg s m a.val) (high_pos s n _).le)]
  congr 1
  have hp := B_pos a.val
  have hc := C_pos (l-a.val)
  have hp' : s ≤ K s*a.val + m := by unfold At at hi; omega
  rw [low, if_pos hp', ← hi, Nat.add_sub_cancel, high, q, q,
    sub_position h (Nat.le_of_lt_succ a.isLt) hi]
  field_simp

theorem diag_missing {M s l m n : ℕ} (h : Aligned M s l m n)
    {a : Idx l} (ha : ¬ ∃ i : Idx M, At s m a.val i.val) : diag s l m n a = 0 := by
  rw [diag, low, if_neg (fun hp => ha (hit_exists h a hp)), zero_mul, Real.sqrt_zero]

theorem smaller_spin {M s l m n : ℕ} (h : Aligned M s l m n)
    {a b : Idx l} {i j : Idx M} (hi : At s m a.val i.val) (hj : At s n b.val j.val) :
    (K s : ℝ) * U M i j = diag s l m n a * U l a b * diag s l n m b := by
  unfold U kernel
  rw [denom_scale h (Nat.le_of_lt_succ b.isLt) hi hj, ← diag_scale h hi,
    ← diag_scale (aligned_symm h) hj]
  have hk := K_pos s
  have hd := den_ne a.val (l-b.val)
  field_simp
  ring

theorem row_on_block {M s l m n : ℕ} (h : Aligned M s l m n)
    {a : Idx l} {i : Idx M} (hi : At s m a.val i.val) (x : Idx M → ℝ) :
    act (filtered M s) x i = ∑ b, pull s n l (fun j => U M i j * x j) b := by
  rw [pull_sum (aligned_symm h)]
  apply sum_congr rfl
  intro j _
  have he := phase_at h (Nat.le_of_lt_succ a.isLt) hi (Nat.le_of_lt_succ i.isLt)
    (Nat.le_of_lt_succ j.isLt)
  by_cases hh : res s j.val = n
  · rw [filtered, if_pos (he.mpr hh), if_pos hh]
  · rw [filtered, if_neg (mt he.mp hh), if_neg hh, zero_mul]

theorem block_action {M s l m n : ℕ} (h : Aligned M s l m n)
    (x : Idx M → ℝ) (a : Idx l) :
    (K s : ℝ) * pull s m l (act (filtered M s) x) a =
      diag s l m n a * act (U l) (fun b => diag s l n m b * pull s n l x b) a := by
  by_cases ha : ∃ i : Idx M, At s m a.val i.val
  · obtain ⟨i,hi⟩ := ha
    rw [pull_at _ hi, row_on_block h hi, act, mul_sum, mul_sum]
    apply sum_congr rfl
    intro b _
    by_cases hb : ∃ j : Idx M, At s n b.val j.val
    · obtain ⟨j,hj⟩ := hb
      rw [pull_at _ hj, pull_at _ hj, ← mul_assoc, smaller_spin h hi hj]
      ring
    · rw [pull_none _ hb, pull_none _ hb]
      ring
  · rw [pull_none _ ha, diag_missing h ha, mul_zero, zero_mul]

theorem block_energy {M s l m n : ℕ} (h : Aligned M s l m n)
    (hs : 1 ≤ s) (hne : M ≠ s) (x : Idx M → ℝ) :
    (K s : ℝ)^2 * portion s m (act (filtered M s) x) ≤ target s * portion s n x := by
  have hm : m ≤ 2*s := Nat.le_of_lt_succ h.2.1
  have hn : n ≤ 2*s := Nat.le_of_lt_succ h.2.2
  have hx : ¬(l = 0 ∧ m = s ∧ n = s) := by
    rintro ⟨rfl,rfl,rfl⟩
    have he := h.1
    rw [Nat.mul_zero] at he
    omega
  rw [← pull_energy h, ← pull_energy (aligned_symm h)]
  apply le_trans _ (block_bound hs hm hn hx (pull s n l x))
  unfold energy
  rw [mul_sum]
  apply sum_le_sum
  intro a _
  rw [← mul_pow, block_action h]

/-- Every odd N = 2M+1, off the target.
    The matrix itself is indexed by the original physical sites. -/
theorem crossed_gap {M s : ℕ} (hs : 1 ≤ s) (hne : M ≠ s) (x : Idx M → ℝ) :
    energy (act (filtered M s) x) ≤ (999/1000 * B s)^2 * energy x := by
  have ht : (K s : ℝ)^2 * energy (act (filtered M s) x) ≤ target s * energy x := by
    rw [← sum_parts s, ← sum_partners s x, mul_sum, mul_sum]
    exact sum_le_sum fun m _ => block_energy (label_aligned m) hs hne x
  apply le_of_mul_le_mul_left _ (pow_pos (K_pos s) 2)
  apply ht.trans
  rw [target, C, K_cast]
  exact le_of_eq (by ring)

theorem winning_entry {s : ℕ} (i j : Idx s) :
    filtered s s i j = if i = 0 ∧ j = 0 then B s else 0 := by
  have hi := Nat.le_of_lt_succ i.isLt
  have hj := Nat.le_of_lt_succ j.isLt
  have eq : (2*i.val ≡ 2*(s-j.val)+1 [MOD K s]) ↔ i = 0 ∧ j = 0 := by
    rw [phase_iff hi hj, Nat.ModEq,
      Nat.mod_eq_of_lt (show j.val+s < K s by unfold K; omega),
      Nat.mod_eq_of_lt (show s-i.val < K s by unfold K; omega)]
    simp only [Fin.ext_iff, Fin.val_zero]
    omega
  by_cases h : i = 0 ∧ j = 0
  · rw [filtered, if_pos (eq.mpr h), if_pos h, h.1, h.2, U_corner]
  · rw [filtered, if_neg (mt eq.mp h), if_neg h]

#print axioms denom_scale
#print axioms diag_scale
#print axioms diag_missing
#print axioms smaller_spin
#print axioms row_on_block
#print axioms block_action
#print axioms block_energy
#print axioms crossed_gap
#print axioms winning_entry

end FWSpin
