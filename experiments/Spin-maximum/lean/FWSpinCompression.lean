import FWSpinChannels
import FWSpinArray

noncomputable section
namespace FWSpin

open Finset

def reduce (N : ℕ) (A : Arr) : Arr := fun i j =>
  (Real.sqrt ((N:ℝ)-i) * (A i j * Real.sqrt ((N:ℝ)-j)) +
   Real.sqrt i * (A (i-1) (j-1) * Real.sqrt j)) / (N:ℝ)

theorem pin_reduce (N s : ℕ) (A : Arr) : pin s (reduce N A) = reduce N (pin s A) := by
  funext i j
  unfold pin reduce
  by_cases hi : i = 0
  · simp [hi]
    split <;> simp
  by_cases hj : j = 0
  · simp [hj]
    split <;> simp
  have he : (i-1 ≡ j-1 [MOD K s]) ↔ i ≡ j [MOD K s] := by
    constructor
    · intro h
      have hv := h.add_right 1
      rwa [Nat.sub_add_cancel (by omega : 1 ≤ i), Nat.sub_add_cancel (by omega : 1 ≤ j)] at hv
    · intro h
      apply Nat.ModEq.add_right_cancel' 1
      rwa [Nat.sub_add_cancel (by omega : 1 ≤ i), Nat.sub_add_cancel (by omega : 1 ≤ j)]
  by_cases h : i ≡ j [MOD K s]
  · simp [h, he.mpr h]
  · simp [h, mt he.mp h]

theorem op_reduce (N : ℕ) (A : Arr) (x : ℕ → ℝ) (i : ℕ) :
    ((N+1:ℕ):ℝ) * op (N+1) (reduce (N+1) A) x i =
    glue (N+1) (op N A (headDel (N+1) x)) (op N A (tailDel x)) i := by
  have hp : ((N+1:ℕ):ℝ) ≠ 0 := by positivity
  unfold op reduce glue headDel tailDel
  rw [mul_sum]
  simp_rw [← mul_assoc ((N+1:ℕ):ℝ), mul_div_cancel₀ _ hp, add_mul, sum_add_distrib]
  congr 1
  · rw [sum_range_succ, sub_self, Real.sqrt_zero, mul_zero, mul_zero, zero_mul, add_zero,
      mul_sum]
    exact sum_congr rfl fun _ _ => by ring
  · rw [sum_range_succ', Nat.cast_zero, Real.sqrt_zero, mul_zero, mul_zero, zero_mul,
      add_zero, mul_sum]
    refine sum_congr rfl fun j _ => ?_
    rw [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one]
    ring

theorem glue_form (N : ℕ) (x a b : ℕ → ℝ) :
    (∑ i ∈ range (N+1+1), x i * glue (N+1) a b i) =
      (∑ i ∈ range (N+1), headDel (N+1) x i * a i) +
        ∑ i ∈ range (N+1), tailDel x i * b i := by
  unfold glue headDel tailDel
  simp_rw [mul_add, sum_add_distrib]
  congr 1
  · rw [sum_range_succ, sub_self, Real.sqrt_zero, zero_mul, mul_zero, add_zero]
    exact sum_congr rfl fun _ _ => by ring
  · rw [sum_range_succ', Nat.cast_zero, Real.sqrt_zero, zero_mul, mul_zero, add_zero]
    refine sum_congr rfl fun i _ => ?_
    rw [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one]
    ring

theorem form_reduce (N : ℕ) (A : Arr) (x : ℕ → ℝ) :
    form (N+1) (reduce (N+1) A) x =
      (form N A (headDel (N+1) x) + form N A (tailDel x)) / ((N+1:ℕ):ℝ) := by
  rw [eq_div_iff (by positivity), mul_comm, form, mul_sum]
  apply Eq.trans _ (glue_form N x (op N A (headDel (N+1) x)) (op N A (tailDel x)))
  refine sum_congr rfl fun i _ => ?_
  rw [mul_left_comm, op_reduce]

theorem pin_even_form (l s : ℕ) (x : ℕ → ℝ) :
    form (2*l+2) (pin s (reduce (2*l+2) (oddS l))) x = evenForm s l x := by
  rw [pin_reduce, form_reduce (2*l+1), pin_odd_form, pin_odd_form, evenForm]
  push_cast
  rw [show (2*(l:ℝ)+1+1) = 2*l+2 by ring]

#print axioms pin_reduce
#print axioms op_reduce
#print axioms glue_form
#print axioms form_reduce
#print axioms pin_even_form

end FWSpin
