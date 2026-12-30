import MemoryDual

/-!
A rising hazard x generates a survival function w.  The estimates below
bind every window to a probability distribution on the preceding m sites.
Everything is finite. Infinite limits and interpretation as a first crossing
are separate arguments in the paper.
-/

noncomputable section
namespace MemoryWindow
open MemoryDual Finset
set_option maxHeartbeats 2800000
set_option maxRecDepth 4096

structure Risk where
  x : ℕ → ℝ
  lo : ∀ i, 0 ≤ x i
  hi : ∀ i, x i ≤ 1
  inc : Monotone x

/-- Probability of surviving m steps starting at i. -/
def stay (a : Risk) (i : ℕ) : ℕ → ℝ
  | 0 => 1
  | m+1 => stay a i m * (1-a.x (i+m))

def w (a : Risk) (i : ℕ) := stay a 0 i
def r (a : Risk) (m i : ℕ) := 1-stay a i m
def rho (a : Risk) (m i : ℕ) := a.x i / r a m i

theorem stay_lo (a : Risk) (i m : ℕ) : 0 ≤ stay a i m := by
  induction m with
  | zero => simp [stay]
  | succ m ih => exact mul_nonneg ih (sub_nonneg.mpr (a.hi _))

theorem stay_hi (a : Risk) (i m : ℕ) : stay a i m ≤ (1-a.x i)^m := by
  induction m with
  | zero => simp [stay]
  | succ m ih =>
    rw [stay,pow_succ]
    exact mul_le_mul ih (sub_le_sub_left (a.inc (Nat.le_add_right i m)) 1)
      (sub_nonneg.mpr (a.hi _)) (pow_nonneg (sub_nonneg.mpr (a.hi _)) _)

theorem stay_le_one (a : Risk) (i m : ℕ) : stay a i m ≤ 1 := by
  have h := pow_le_pow_left₀ (sub_nonneg.mpr (a.hi i))
    (show 1-a.x i ≤ 1 by linarith only [a.lo i]) m
  rw [one_pow] at h
  exact (stay_hi a i m).trans h

theorem stay_mono (a : Risk) (m : ℕ) : Antitone fun i => stay a i m := by
  intro i j h
  induction m with
  | zero => simp [stay]
  | succ m ih =>
    change stay a j (m+1) ≤ stay a i (m+1)
    simp only [stay]
    exact mul_le_mul ih (sub_le_sub_left (a.inc (Nat.add_le_add_right h m)) 1)
      (sub_nonneg.mpr (a.hi _)) (stay_lo _ _ _)

theorem w_succ (a : Risk) (i : ℕ) : w a (i+1) = w a i * (1-a.x i) := by
  simp only [w,stay,Nat.zero_add]

theorem w_add (a : Risk) (i m : ℕ) : w a (i+m) = w a i * stay a i m := by
  induction m with
  | zero => simp [stay]
  | succ m ih => rw [← Nat.add_assoc, w_succ, ih, stay, mul_assoc]

theorem r_lo (a : Risk) (m i : ℕ) : 0 ≤ r a m i :=
  sub_nonneg.mpr (stay_le_one _ _ _)

theorem r_hi (a : Risk) (m i : ℕ) : r a m i ≤ 1 := by
  unfold r
  linarith only [stay_lo a i m]

theorem r_mono (a : Risk) (m : ℕ) : Monotone (r a m) := by
  intro i j h
  exact sub_le_sub_left (stay_mono a m h) _

def den (t : ℝ) (m : ℕ) := ∑ j ∈ range m, (1-t)^(m-1-j)

theorem den_pos {t : ℝ} (ht : t ≤ 1) {m : ℕ} (hm : 0 < m) : 0 < den t m := by
  unfold den
  apply sum_pos'
  · intro j _
    exact pow_nonneg (sub_nonneg.mpr ht) _
  · refine ⟨m-1,mem_range.mpr (by omega),?_⟩
    simp

theorem den_identity (t : ℝ) (m : ℕ) : t*den t m = 1-(1-t)^m := by
  unfold den
  rw [mul_sum]
  have H : (∑ i ∈ range m, t*(1-t)^(m-1-i)) =
      ∑ i ∈ range m, ((1-t)^(m-(i+1))-(1-t)^(m-i)) := by
    apply sum_congr rfl
    intro i hi
    have := mem_range.mp hi
    rw [show m-(i+1)=m-1-i by omega, show m-i=m-1-i+1 by omega,pow_succ]
    ring
  rw [H,sum_range_sub (fun j => (1-t)^(m-j)) m]
  simp

theorem den_mono {s t : ℝ} (hst : s ≤ t) (ht : t ≤ 1) (m : ℕ) :
    den t m ≤ den s m := by
  unfold den
  apply sum_le_sum
  intro i _
  exact pow_le_pow_left₀ (sub_nonneg.mpr ht) (sub_le_sub_left hst 1) _

theorem price_ref (a : Risk) (m i : ℕ) : a.x i * den (a.x i) m ≤ r a m i := by
  rw [den_identity]
  exact sub_le_sub_left (stay_hi a i m) _

theorem rho_pos (a : Risk) (m i : ℕ) : 0 ≤ rho a m i :=
  div_nonneg (a.lo i) (r_lo _ _ _)

theorem cancel (a : Risk) {m : ℕ} (hm : 0 < m) (i : ℕ) :
    rho a m i * r a m i = a.x i := by
  unfold rho
  rcases (r_lo a m i).eq_or_lt with h|h
  · have hx : a.x i = 0 := by
      have u := price_ref a m i
      have d := den_pos (a.hi i) hm
      by_contra h0
      have v := mul_pos ((a.lo i).lt_of_ne (Ne.symm h0)) d
      linarith only [h,u,v]
    rw [hx,zero_div,zero_mul]
  · exact div_mul_cancel₀ _ h.ne'

theorem rho_le (a : Risk) (m : ℕ) {i s : ℕ} (his : i ≤ s) :
    rho a m i * den (a.x s) m ≤ 1 := by
  unfold rho
  rcases (r_lo a m i).eq_or_lt with h|h
  · rw [← h,div_zero,zero_mul]
    exact zero_le_one
  · rw [div_mul_eq_mul_div,div_le_iff₀ h, one_mul]
    exact le_trans (mul_le_mul_of_nonneg_left (den_mono (a.inc his) (a.hi s) m)
                    (a.lo i)) (price_ref a m i)

def weight (a : Risk) (m j s : ℕ) :=
  (1-a.x (s+1))^(m-1-j) / den (a.x (s+1)) m

theorem weight_sum (a : Risk) {m : ℕ} (hm : 0 < m) (s : ℕ) :
    ∑ j ∈ range m, weight a m j s = 1 := by
  simp only [weight,div_eq_mul_inv,← sum_mul]
  exact mul_inv_cancel₀ (den_pos (a.hi (s+1)) hm).ne'

theorem weight_pos (a : Risk) {m : ℕ} (hm : 0 < m) (j s : ℕ) :
    0 ≤ weight a m j s :=
  div_nonneg (pow_nonneg (sub_nonneg.mpr (a.hi _)) _) (den_pos (a.hi _) hm).le

theorem charge_le (a : Risk) (i : ℕ) {j m : ℕ} (hj : j < m) :
    w a (i+m)*rho a m i ≤ w a (i+j+1)*weight a m j (i+j) := by
  have hm : 0 < m := by omega
  have hs : i ≤ i+j+1 := by omega
  have h := rho_le a m hs
  have h' : rho a m i ≤ 1/den (a.x (i+j+1)) m :=
    (le_div_iff₀ (den_pos (a.hi _) hm)).mpr h
  have d := stay_hi a (i+j+1) (m-1-j)
  have v := mul_le_mul d h' (rho_pos _ _ _) (pow_nonneg (sub_nonneg.mpr (a.hi _)) _)
  have u := mul_le_mul_of_nonneg_left v (show 0 ≤ w a (i+j+1) from stay_lo _ _ _)
  rw [← mul_assoc, ← w_add,show i+j+1+(m-1-j)=i+m by omega] at u
  unfold weight
  simpa only [div_eq_mul_inv,one_mul] using u

#print axioms stay_lo
#print axioms stay_hi
#print axioms stay_le_one
#print axioms stay_mono
#print axioms w_succ
#print axioms w_add
#print axioms r_lo
#print axioms r_hi
#print axioms r_mono
#print axioms den_pos
#print axioms den_identity
#print axioms den_mono
#print axioms price_ref
#print axioms rho_pos
#print axioms cancel
#print axioms rho_le
#print axioms weight_sum
#print axioms weight_pos
#print axioms charge_le
end MemoryWindow
