import FWSpinCompression

noncomputable section
namespace FWSpin

open Finset

def ip (N : ℕ) (x y : ℕ → ℝ) : ℝ := ∑ i ∈ range (N+1), x i * y i

theorem ip_sym (N : ℕ) (x y : ℕ → ℝ) : ip N x y = ip N y x :=
  sum_congr rfl fun _ _ => mul_comm _ _

theorem ip_kronecker {N i : ℕ} (hi : i ≤ N) (f : ℕ → ℝ) :
    ip N (fun j => if j = i then 1 else 0) f = f i := by
  unfold ip
  simp [ite_mul, mem_range, Nat.lt_succ_of_le hi]

theorem ip_eq {N : ℕ} (f g : ℕ → ℝ) (h : ∀ x, ip N x f = ip N x g)
    {i : ℕ} (hi : i ≤ N) : f i = g i := by
  have ht := h (fun j => if j = i then 1 else 0)
  rwa [ip_kronecker hi, ip_kronecker hi] at ht

theorem ip_scalar (N : ℕ) (x y : ℕ → ℝ) (s : ℝ) :
    ip N x (fun i => s * y i) = s * ip N x y := by
  unfold ip
  rw [mul_sum]
  exact sum_congr rfl fun _ _ => by ring

theorem ip_edge (N : ℕ) (x y : ℕ → ℝ) :
    ∑ i ∈ range (N+1), x i * (Real.sqrt ((i:ℝ)*(N+1-i : ℝ)) * y (i-1)) =
    ∑ i ∈ range (N+1), y i * (Real.sqrt (((i:ℝ)+1)*(N-i : ℝ)) * x (i+1)) := by
  rw [sum_range_succ', sum_range_succ]
  simp only [Nat.cast_zero, zero_mul, Real.sqrt_zero, mul_zero, add_zero, sub_self]
  refine sum_congr rfl fun i _ => ?_
  rw [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one, show (N:ℝ)+1-(i+1)=N-i by ring]
  ring

theorem ip_X (N : ℕ) (x y : ℕ → ℝ) : ip N (X N x) y = ip N x (X N y) := by
  rw [ip_sym]
  unfold ip X
  simp_rw [mul_add, sum_add_distrib]
  rw [ip_edge N y x, ip_edge N x y, add_comm]

theorem ip_eigen {N : ℕ} {y : ℕ → ℝ} {t : ℝ} (h : Eigen N y t) (x : ℕ → ℝ) :
    ip N (X N x) y = t * ip N x y := by
  rw [ip_X, ← ip_scalar]
  exact sum_congr rfl fun i hi => by rw [h i (Nat.le_of_lt_succ (mem_range.mp hi))]

def liftX (N : ℕ) (y : ℕ → ℝ) (e : ℝ) := glue (N+1) y (fun k => e*y k)

theorem lift_adj (N : ℕ) (x y : ℕ → ℝ) (e : ℝ) :
    ip (N+1) x (liftX N y e) = ip N (headDel (N+1) x) y + e * ip N (tailDel x) y := by
  rw [← ip_scalar]
  exact glue_form N x y _

theorem X_lift {N : ℕ} {y : ℕ → ℝ} {t e : ℝ} (h : Eigen N y t) (he : e^2 = 1) :
    Eigen (N+1) (liftX N y e) (t+e) := by
  intro i hi
  apply ip_eq (N := N+1) (X (N+1) (liftX N y e)) (fun j => (t+e)*liftX N y e j) _ hi
  intro x
  have h0 : ip N (headDel (N+1) (X (N+1) x)) y =
      ip N (X N (headDel (N+1) x)) y + ip N (tailDel x) y := by
    unfold ip
    rw [← sum_add_distrib]
    refine sum_congr rfl fun j hj => ?_
    rw [head_X (Nat.le_of_lt_succ (mem_range.mp hj)), add_mul]
  have h1 : ip N (tailDel (X (N+1) x)) y =
      ip N (X N (tailDel x)) y + ip N (headDel (N+1) x) y := by
    unfold ip
    rw [← sum_add_distrib]
    refine sum_congr rfl fun j hj => ?_
    rw [tail_X (Nat.le_of_lt_succ (mem_range.mp hj)), add_mul]
  rw [← ip_X, ip_scalar, lift_adj, lift_adj, h0, h1, ip_eigen h, ip_eigen h]
  linarith only [congrArg (fun z => z * ip N (tailDel x) y) he]

#print axioms ip_sym
#print axioms ip_kronecker
#print axioms ip_eq
#print axioms ip_scalar
#print axioms ip_edge
#print axioms ip_X
#print axioms ip_eigen
#print axioms lift_adj
#print axioms X_lift

end FWSpin
