import MemoryWindow

/-!
Two-bin bound for finite sums, for any nondecreasing hazard sequence
and every positive integer window size. There is no endpoint condition.
-/

noncomputable section
namespace MemoryLaw
open MemoryDual MemoryWindow Finset
set_option maxHeartbeats 3100000
set_option maxRecDepth 4096

def fee (a : Risk) (m i : ℕ) := g (r a m i)
def diff (a : Risk) (m i : ℕ) := fee a m (i+1) - fee a m i

theorem fee_mono (a : Risk) (m : ℕ) : Monotone (fee a m) :=
  (charge_mono MemoryGrid.nodes).comp (r_mono a m)

theorem fee_le (a : Risk) (m i : ℕ) : fee a m i ≤ S := by
  have h := charge_mono MemoryGrid.nodes (r_hi a m i)
  have p := dual_step 1 0 (by norm_num) le_rfl
  have nb : 0 ≤ b := by norm_num [b]
  apply le_trans h
  change g 1 ≤ S
  linarith only [nb,p]

theorem w_lo (a : Risk) (i : ℕ) : 0 ≤ w a i := stay_lo _ _ _
theorem diff_lo (a : Risk) (m i : ℕ) : 0 ≤ diff a m i :=
  sub_nonneg.mpr (fee_mono a m (Nat.le_succ _))

def piece (a : Risk) (m j s : ℕ) :=
  w a (s+1) * weight a m j s * diff a m s

theorem piece_pos (a : Risk) {m : ℕ} (hm : 0 < m) (j s : ℕ) :
    0 ≤ piece a m j s :=
  mul_nonneg (mul_nonneg (w_lo _ _) (weight_pos _ hm _ _)) (diff_lo _ _ _)

theorem pieces (a : Risk) {m : ℕ} (hm : 0 < m) (s : ℕ) :
    ∑ j ∈ range m, piece a m j s = w a (s+1)*diff a m s := by
  unfold piece
  rw [← sum_mul,← mul_sum,weight_sum _ hm,mul_one]

theorem enlarge (f : ℕ → ℝ) (hf : ∀ i, 0 ≤ f i) {n k : ℕ} (h : n ≤ k) :
    ∑ i ∈ range n, f i ≤ ∑ i ∈ range k, f i :=
  sum_le_sum_of_subset_of_nonneg (range_mono h) fun i _ _ => hf i

theorem shifted (f : ℕ → ℝ) (hf : ∀ i, 0 ≤ f i) (n : ℕ)
    {j m : ℕ} (hj : j < m) :
    ∑ i ∈ range n, f (i+j) ≤ ∑ i ∈ range (n+m), f i := by
  apply le_trans _ (enlarge f hf (show j+n ≤ n+m by omega))
  rw [sum_range_add]
  simp only [Nat.add_comm _ j]
  have h : 0 ≤ ∑ i ∈ range j, f i := sum_nonneg fun i _ => hf i
  exact le_add_of_nonneg_left h

def refund (a : Risk) (m i : ℕ) :=
  w a (i+m)*rho a m i*(fee a m (i+m)-fee a m i)

theorem scatter (a : Risk) (m i : ℕ) :
    refund a m i ≤ ∑ j ∈ range m, piece a m j (i+j) := by
  have h : ∑ j ∈ range m, diff a m (i+j) = fee a m (i+m)-fee a m i := by
    simpa only [diff,Nat.add_assoc,Nat.add_zero] using
      sum_range_sub (fun j => fee a m (i+j)) m
  unfold refund
  rw [← h,mul_sum]
  apply sum_le_sum
  intro j hj
  exact mul_le_mul_of_nonneg_right (charge_le a i (mem_range.mp hj)) (diff_lo _ _ _)

theorem total_refund (a : Risk) {m : ℕ} (hm : 0 < m) (n : ℕ) :
    ∑ i ∈ range n, refund a m i ≤
      ∑ s ∈ range (n+m), w a (s+1)*diff a m s := by
  calc
    _ ≤ ∑ i ∈ range n, ∑ j ∈ range m, piece a m j (i+j) :=
      sum_le_sum fun i _ => scatter _ _ _
    _ = ∑ j ∈ range m, ∑ i ∈ range n, piece a m j (i+j) := sum_comm
    _ ≤ ∑ j ∈ range m, ∑ s ∈ range (n+m), piece a m j s :=
      sum_le_sum fun j hj => shifted (piece a m j) (piece_pos a hm j) n (mem_range.mp hj)
    _ = _ := by rw [sum_comm]; exact sum_congr rfl fun i _ => pieces a hm i

def capital (a : Risk) (m i : ℕ) := w a i * (S-fee a m i)
def pay (a : Risk) (m i : ℕ) := (w a i - w a (i+1)) * (S-fee a m i)
def low (a : Risk) (m i : ℕ) := a.x i * (w a i - w a (i+m))
def high (a : Risk) (m i : ℕ) := a.x i * (w a (i+m) - w a (i+m+m))

theorem pay_lo (a : Risk) (m i : ℕ) : 0 ≤ pay a m i := by
  apply mul_nonneg _ (sub_nonneg.mpr (fee_le _ _ _))
  rw [w_succ]
  linarith only [mul_nonneg (w_lo a i) (a.lo i)]

theorem local_score (a : Risk) {m : ℕ} (hm : 0 < m) (i : ℕ) :
    b*low a m i + high a m i ≤ pay a m i + refund a m i := by
  have h := mul_le_mul_of_nonneg_left
    (dual_step (r a m i) (r a m (i+m)) (r_lo _ _ _) (r_hi _ _ _))
    (mul_nonneg (w_lo a i) (rho_pos a m i))
  have s (k : ℕ) : w a (k+m) = w a k * (1-r a m k) := by
    rw [w_add]; unfold r; ring
  unfold low high pay refund fee
  rw [w_succ,s (i+m),s i,← cancel a hm i]
  linarith only [h]

theorem telescope (a : Risk) (m n : ℕ) :
    ∑ s ∈ range n, pay a m s + ∑ s ∈ range n, w a (s+1)*diff a m s ≤ S := by
  rw [← sum_add_distrib]
  have h : ∀ i, pay a m i + w a (i+1)*diff a m i =
      capital a m i - capital a m (i+1) := by
    intro i
    unfold capital pay diff
    ring
  simp_rw [h]
  rw [sum_range_sub']
  have hc : 0 ≤ capital a m n :=
    mul_nonneg (w_lo _ _) (sub_nonneg.mpr (fee_le _ _ _))
  have hz : capital a m 0 ≤ S := by
    unfold capital
    rw [show w a 0 = 1 from rfl,one_mul]
    exact sub_le_self _ (charge_pos _ _)
  linarith only [hc,hz]

theorem two_bins (a : Risk) {m : ℕ} (hm : 0 < m) (n : ℕ) :
    b*(∑ i ∈ range n, low a m i) + (∑ i ∈ range n, high a m i) ≤ S := by
  rw [mul_sum, ← sum_add_distrib]
  calc
    _ ≤ ∑ i ∈ range n, (pay a m i + refund a m i) :=
      sum_le_sum fun i _ => local_score a hm i
    _ = _ := sum_add_distrib
    _ ≤ (∑ i ∈ range (n+m), pay a m i) + ∑ i ∈ range (n+m), w a (i+1)*diff a m i :=
      add_le_add (enlarge (pay a m) (pay_lo a m) (Nat.le_add_right n m))
        (total_refund a hm n)
    _ ≤ S := telescope a m (n+m)

theorem numerical {A B : ℝ} (h : b*A+B ≤ S) :
    98246197458002/1000000000000000 ≤ max (A-1/2) (1-A-B) := by
  unfold b S at h
  linarith only [h,le_max_left (A-1/2) (1-A-B),le_max_right (A-1/2) (1-A-B)]

theorem finite_gap (a : Risk) {m : ℕ} (hm : 0 < m) (n : ℕ) :
    let A := ∑ i ∈ range n, low a m i
    let B := ∑ i ∈ range n, high a m i
    (98246197458002:ℝ)/1000000000000000 ≤ max (A-1/2) (1-A-B) :=
  numerical (two_bins a hm n)

#print axioms fee_mono
#print axioms fee_le
#print axioms w_lo
#print axioms diff_lo
#print axioms piece_pos
#print axioms pieces
#print axioms enlarge
#print axioms shifted
#print axioms scatter
#print axioms total_refund
#print axioms pay_lo
#print axioms local_score
#print axioms telescope
#print axioms two_bins
#print axioms numerical
#print axioms finite_gap
end MemoryLaw
