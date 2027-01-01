import FWSpinRotation

noncomputable section
namespace FWSpin

open Finset
open scoped ComplexConjugate

def meanSign (N : ℕ) (A : Arr) (x : ℕ → ℂ) : ℝ :=
  ∑ i ∈ range (N+1), ∑ j ∈ range (N+1), A i j * (conj (x i) * x j).re

def average (s N : ℕ) (x : ℕ → ℂ) : ℝ :=
  (∑ k ∈ range (K s), meanSign N (spinSign N) (rotate s k x)) / K s

theorem angle_pair (s i j : ℕ) (x : ℕ → ℂ) :
    ∑ k ∈ range (K s), conj (rotate s k x i) * rotate s k x j =
    (∑ k ∈ range (K s), ratio s i j ^ k) * (conj (x i) * x j) := by
  rw [sum_mul]
  apply sum_congr rfl
  intro k _
  rw [rotate, rotate, map_mul, map_pow, ratio, mul_pow]
  ring

theorem angle_re (s i j : ℕ) (x : ℕ → ℂ) (A : Arr) :
    ∑ k ∈ range (K s), A i j * (conj (rotate s k x i) * rotate s k x j).re =
    (K s : ℝ) * (pin s A i j * (conj (x i) * x j).re) := by
  rw [← mul_sum, ← Complex.re_sum, angle_pair, angle_sum, pin]
  by_cases h : i ≡ j [MOD K s]
  · rw [if_pos h, if_pos h, Complex.mul_re]
    simp only [Complex.natCast_re, Complex.natCast_im, zero_mul, sub_zero]
    ring
  · rw [if_neg h, if_neg h, zero_mul, zero_mul]
    simp

theorem averaged_array (s N : ℕ) (x : ℕ → ℂ) (A : Arr) :
    ∑ k ∈ range (K s), meanSign N A (rotate s k x) =
    (K s : ℝ) * meanSign N (pin s A) x := by
  unfold meanSign
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm, mul_sum]
  exact sum_congr rfl fun j _ => angle_re s i j x A

def xr (x : ℕ → ℂ) (i : ℕ) := (x i).re
def xi (x : ℕ → ℂ) (i : ℕ) := (x i).im

theorem parts_real (N : ℕ) (x : ℕ → ℂ) (A : Arr) :
    meanSign N A x = form N A (xr x) + form N A (xi x) := by
  unfold meanSign form op xr xi
  rw [← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun j _ => ?_
  rw [Complex.mul_re, Complex.conj_re, Complex.conj_im]
  ring

theorem average_eq (s N : ℕ) (x : ℕ → ℂ) :
    average s N x = spinForm s N (xr x) + spinForm s N (xi x) := by
  rw [average, averaged_array, mul_div_cancel_left₀ _ (K_pos s).ne',
    parts_real, measurement_form, measurement_form]

#print axioms angle_pair
#print axioms angle_re
#print axioms averaged_array
#print axioms parts_real
#print axioms average_eq

end FWSpin
