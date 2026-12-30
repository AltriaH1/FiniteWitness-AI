import MemoryLaw

/-!
Finite observation gate. At step i+2m the low bin and middle bin are
differences of the hit probabilities at i, i+m and i+2m. Sum from the
first index with both predecessors. Earlier hits cost zero, even if the
gate opens late. No condition is imposed on the end of the actual gate.
-/

noncomputable section
namespace MemoryGate
open MemoryDual MemoryWindow MemoryLaw Finset
set_option maxHeartbeats 2400000
set_option maxRecDepth 4096

def A (a : Risk) (m n : ℕ) :=
  ∑ i ∈ range n, w a (m+(m+i)) * (a.x (m+(m+i)) - a.x (m+i))
def B (a : Risk) (m n : ℕ) :=
  ∑ i ∈ range n, w a (m+(m+i)) * (a.x (m+i) - a.x i)

def cut (a : Risk) (n : ℕ) : Risk where
  x i := if i < n then a.x i else 1
  lo i := by split; exact a.lo _; exact zero_le_one
  hi i := by split; exact a.hi _; exact le_rfl
  inc := by
    intro i j h
    dsimp only
    split
    · split
      · exact a.inc h
      · exact a.hi _
    · split
      · omega
      · exact le_rfl

theorem cut_eq (a : Risk) {i n : ℕ} (h : i < n) :
    (cut a n).x i = a.x i := if_pos h

theorem initial (a : Risk) {i n : ℕ} (h : i ≤ n) :
    w (cut a n) i = w a i := by
  induction i with
  | zero => rfl
  | succ i ih => rw [w_succ,w_succ,ih (by omega),cut_eq a (by omega)]

theorem end_cut (a : Risk) (n : ℕ) : w (cut a n) (n+1) = 0 := by
  rw [w_succ]
  simp [cut]

theorem crop (a : Risk) (y : ℕ → ℝ) {p s : ℕ} (h : w a (s+p) = 0) :
    ∑ i ∈ range (s+p), w a (p+i) * y i =
      ∑ i ∈ range s, w a (p+i) * y i := by
  rw [sum_range_add]
  have c : (∑ i ∈ range p, w a (p+(s+i))*y (s+i)) = 0 := by
    apply sum_eq_zero
    intro i _
    rw [show p+(s+i)=s+p+i by omega,w_add,h,zero_mul,zero_mul]
  rw [c,add_zero]

theorem gate_paid (a : Risk) {m : ℕ} (hm : 0 < m) (n : ℕ)
    (h : w a (m+(m+n)) = 0) : b * A a m n + B a m n ≤ S := by
  let k := m+(m+n)
  let T (p : ℕ) := ∑ i ∈ range k, w a (p+i)*a.x i
  let H (j l : ℕ) := ∑ i ∈ range m, w a (j+i)*a.x (l+i)
  have cover : b*(T 0 - T m)+(T m-T (m+m)) ≤ S := by
    have L : (∑ i ∈ range k, low a m i) = T 0 - T m := by
      unfold T
      rw [← sum_sub_distrib]
      apply sum_congr rfl
      intro i _
      rw [low,Nat.zero_add,Nat.add_comm i m]
      ring
    have R : (∑ i ∈ range k, high a m i) = T m - T (m+m) := by
      unfold T
      rw [← sum_sub_distrib]
      apply sum_congr rfl
      intro i _
      rw [high,show i+m=m+i by omega,show m+i+m=m+m+i by omega]
      ring
    rw [← L,← R]
    exact two_bins a hm k
  let Y (l : ℕ) := ∑ i ∈ range n, w a (m+(m+i))*a.x (l+i)
  have L0 : T 0 = H 0 0 + (H m m + Y (m+m)) := by
    unfold T H Y k
    rw [sum_range_add, sum_range_add]
    simp only [Nat.zero_add,Nat.add_assoc]
  have L1 : T m = H m 0 + Y m := by
    have hh : w a ((m+n)+m) = 0 := by rw [Nat.add_comm]; exact h
    unfold T k
    rw [Nat.add_comm m (m+n),crop a a.x hh,sum_range_add]
    simp only [H,Y,Nat.zero_add]
  have L2 : T (m+m) = Y 0 := by
    have hh : w a (n+(m+m)) = 0 := by rw [show n+(m+m)=m+(m+n) by omega]; exact h
    unfold T k
    rw [show m+(m+n)=n+(m+m) by omega,crop a a.x hh]
    simp only [Y,Nat.zero_add,Nat.add_assoc]
  have ha : A a m n = Y (m+m) - Y m := by
    simp only [A,Y,Nat.add_assoc,mul_sub,sum_sub_distrib]
  have hb : B a m n = Y m - Y 0 := by
    simp only [B,Y,Nat.zero_add,mul_sub,sum_sub_distrib]
  have e : 0 ≤ H 0 0 := sum_nonneg fun i _ => mul_nonneg (w_lo _ _) (a.lo _)
  have f : 0 ≤ H m 0 := sum_nonneg fun i _ => mul_nonneg (w_lo _ _) (a.lo _)
  have z : H m 0 ≤ H m m := by
    apply sum_le_sum
    intro i _
    exact mul_le_mul_of_nonneg_left (a.inc (show 0+i ≤ m+i by omega)) (w_lo _ _)
  rw [L0,L1,L2] at cover
  rw [ha,hb]
  have p : 0 ≤ b := by norm_num [b]
  linarith only [cover, f, mul_nonneg p e, mul_le_mul_of_nonneg_left z p]

theorem gate (a : Risk) {m : ℕ} (hm : 0 < m) (n : ℕ) :
    b * A a m n + B a m n ≤ S := by
  let k := m+(m+n)
  let d := cut a k
  have h : w d (m+(m+(n+1))) = 0 := end_cut a k
  have ha : A a m n = A d m n := by
    apply sum_congr rfl
    intro i hi
    have hh := mem_range.mp hi
    unfold d k
    rw [initial a (by omega),cut_eq a (by omega),cut_eq a (by omega)]
  have hb : B a m n = B d m n := by
    apply sum_congr rfl
    intro i hi
    have hh := mem_range.mp hi
    unfold d k
    rw [initial a (by omega),cut_eq a (by omega),cut_eq a (by omega)]
  have p := gate_paid d hm (n+1) h
  have aa : A d m n ≤ A d m (n+1) := by
    unfold A
    rw [sum_range_succ]
    exact le_add_of_nonneg_right (mul_nonneg (w_lo _ _) (sub_nonneg.mpr (d.inc (by omega))))
  have bb : B d m n ≤ B d m (n+1) := by
    unfold B
    rw [sum_range_succ]
    exact le_add_of_nonneg_right (mul_nonneg (w_lo _ _) (sub_nonneg.mpr (d.inc (by omega))))
  rw [ha,hb]
  exact le_trans (add_le_add (mul_le_mul_of_nonneg_left aa (by norm_num [b])) bb) p

theorem gate_gap (a : Risk) {m : ℕ} (hm : 0 < m) (n : ℕ) :
    98246197458002/1000000000000000 ≤ max (A a m n - 1/2) (1-A a m n-B a m n) :=
  numerical (gate a hm n)

#print axioms cut_eq
#print axioms initial
#print axioms end_cut
#print axioms crop
#print axioms gate_paid
#print axioms gate
#print axioms gate_gap
end MemoryGate
