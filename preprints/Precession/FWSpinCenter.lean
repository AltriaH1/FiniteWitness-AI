import FWSpinOrdinary

noncomputable section
namespace FWSpin

theorem center_value (s l : ℕ) : diag s l s s 0 ^ 2 = H s l := by
  rw [diag_sq, low_center, Fin.val_zero, Nat.mul_zero, B_zero, div_one, one_mul, Nat.sub_zero]
  rfl

theorem center_inner {s l : ℕ} (hs : 1 ≤ s) (i : Idx l) (hi : i ≠ 0) :
    diag s l s s i ^ 2 ≤ 2 * B (K s) * H s l := by
  have hp : i.val ≠ 0 := fun h => hi (Fin.ext h)
  rw [diag_sq]
  exact mul_le_mul (low_tail hs le_rfl (by omega : 1 ≤ i.val))
    (H_mono s hs (Nat.sub_le l i.val)) (high_pos _ _ _).le
    (mul_pos (by norm_num) (B_pos _)).le

theorem center_test {s l : ℕ} (hs : 1 ≤ s) {w z y : ℝ}
    (hw : 2 * B (K s) ≤ w) (hz : B l ^ 2 ≤ z) (h1 : w ≤ 1) (hy : w < y)
    (hdet : y*(1-w)^2*z ≤ (y-w)^2) (hx : y * H s l ^ 2 ≤ target s) :
    Bound (U l) (diag s l s s) (diag s l s s) (target s) := by
  have hp := H_pos s l
  have h0 : 0 ≤ w := (mul_pos (by norm_num) (B_pos _)).le.trans hw
  have hcap : ∀ i, i ≠ 0 → diag s l s s i ^ 2 ≤ w * H s l :=
    fun i hi => (center_inner hs i hi).trans (mul_le_mul_of_nonneg_right hw hp.le)
  rw [sq (H s l), ← mul_assoc] at hx
  have htop := (center_value s l).le
  exact scaled_caps (U_contract l) 0 0 hp hp h0 h1 hy hdet hx
    htop hcap htop hcap (by rwa [U_corner])

theorem center_loose {s l : ℕ} (hs : 1 ≤ s) {w z r : ℝ}
    (hw : 2 * B (K s) ≤ w) (hz : B l ^ 2 ≤ z) (h1 : w ≤ 1)
    (hy : w < (999/1000)^2*r)
    (hdet : ((999/1000)^2*r)*(1-w)^2*z ≤ ((999/1000)^2*r-w)^2)
    (hr : r * K s ≤ C s ^ 2) :
    Bound (U l) (diag s l s s) (diag s l s s) (target s) := by
  apply center_test hs hw hz h1 hy hdet
  have h := pow_le_pow_left₀ (H_pos s l).le (H_cap s l) 2
  rw [Real.sq_sqrt (K_pos s).le] at h
  have h0 : 0 ≤ (999/1000 : ℝ)^2*r := (mul_pos (by norm_num) (B_pos _)).le.trans (hw.trans hy.le)
  apply le_trans (mul_le_mul_of_nonneg_left h h0)
  rw [target, mul_pow, mul_assoc]
  exact mul_le_mul_of_nonneg_left hr (by norm_num)

theorem center_half {l : ℕ} (hl : 1 ≤ l) : B l ^ 2 ≤ (1/2)^2 := by
  exact pow_le_pow_left₀ (B_pos _).le (by simpa using B_anti.antitone hl) _

theorem center_eighths {l : ℕ} (hl : 2 ≤ l) : B l ^ 2 ≤ (3/8)^2 := by
  exact pow_le_pow_left₀ (B_pos _).le (by simpa using B_anti.antitone hl) _

theorem centered {s l : ℕ} (hs : 1 ≤ s) (hl : 1 ≤ l) :
    Bound (U l) (diag s l s s) (diag s l s s) (target s) := by
  by_cases h : s = 1
  · subst s
    rcases hl.eq_or_lt with hl | hl
    · subst l
      exact center_test hs (w := 2*B 3) (y := (999/1000)^2*(32/35)^2)
        le_rfl (center_half (by decide)) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num [H, target, C, K])
    · exact center_loose hs (w := 2*B 3) (r := 3/4)
        le_rfl (center_eighths hl) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num [C])
  by_cases h : s = 2
  · subst s
    rcases hl.eq_or_lt with hl | hl
    · subst l
      exact center_test hs (w := 2*B 5) (y := (999/1000)^2*(128/143)^2)
        le_rfl (center_half (by decide)) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num [H, target, C, K])
    · exact center_loose hs (w := 2*B 5) (r := 45/64)
        le_rfl (center_eighths hl) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num [C])
  by_cases h : s = 3
  · subst s
    exact center_loose hs (w := 2*B 7) (r := 175/256)
      le_rfl (center_half hl) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num [C])
  have hk : 9 ≤ K s := by unfold K; omega
  exact center_loose hs (w := 2*B 9) (r := 5/8)
    (mul_le_mul_of_nonneg_left (B_anti.antitone hk) (by norm_num)) (center_half hl)
    (by norm_num) (by norm_num) (by norm_num) (by linarith only [C_floor s hs, K_pos s])

theorem block_bound {s l m n : ℕ} (hs : 1 ≤ s) (hm : m ≤ 2*s) (hn : n ≤ 2*s)
    (h : ¬(l = 0 ∧ m = s ∧ n = s)) :
    Bound (U l) (diag s l m n) (diag s l n m) (target s) := by
  by_cases hmn : m = s ∧ n = s
  · rcases hmn with ⟨rfl, hn'⟩
    subst n
    exact centered hs (by omega)
  apply off_center hs hm hn
  omega

#print axioms center_value
#print axioms center_inner
#print axioms center_test
#print axioms center_loose
#print axioms center_half
#print axioms center_eighths
#print axioms centered
#print axioms block_bound

end FWSpin
