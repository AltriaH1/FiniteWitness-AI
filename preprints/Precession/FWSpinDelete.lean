import FWSpinScores

noncomputable section
namespace FWSpin

open Finset

/-- The two deletion maps are in units of sqrt N. -/
def headDel (N : ℕ) (x : ℕ → ℝ) (i : ℕ) := Real.sqrt ((N:ℝ) - i) * x i
def tailDel (x : ℕ → ℝ) (i : ℕ) := Real.sqrt ((i:ℝ) + 1) * x (i+1)
def evenForm (s M : ℕ) (x : ℕ → ℝ) : ℝ :=
  (oddForm s M (headDel (2*M+2) x) + oddForm s M (tailDel x)) / (2*M+2)

theorem head_mass (N : ℕ) (x : ℕ → ℝ) :
    mass N (headDel (N+1) x) =
    ∑ i ∈ range (N+1+1), (((N+1:ℕ):ℝ)-i)*x i^2 := by
  rw [sum_range_succ _ (N+1), sub_self, zero_mul, add_zero]
  apply sum_congr rfl
  intro i hi
  have hn : (i:ℝ) ≤ ((N+1:ℕ):ℝ) := by
    exact_mod_cast (mem_range.mp hi).le
  rw [headDel, mul_pow, Real.sq_sqrt (sub_nonneg.mpr hn)]

theorem tail_mass (N : ℕ) (x : ℕ → ℝ) :
    mass N (tailDel x) =
    ∑ i ∈ range (N+1+1), (i:ℝ)*x i^2 := by
  rw [sum_range_succ' _ (N+1), Nat.cast_zero, zero_mul, add_zero]
  apply sum_congr rfl
  intro i _
  rw [tailDel, mul_pow, Real.sq_sqrt (by positivity), Nat.cast_add, Nat.cast_one]

theorem deletion_mass (N : ℕ) (x : ℕ → ℝ) :
    mass N (headDel (N+1) x) + mass N (tailDel x) = (N+1 : ℝ)*mass (N+1) x := by
  rw [head_mass, tail_mass, mass, ← sum_add_distrib, mul_sum]
  apply sum_congr rfl
  intro i _
  push_cast
  ring

theorem exterior_four {s : ℕ} (hs : 1 ≤ s) (x : ℕ → ℝ) :
    x 0^2 + x 1^2 + x (2*s+1)^2 + x (2*s+2)^2 ≤ mass (2*s+2) x := by
  have h := mass_le (by omega : 1 ≤ 2*s) x
  rw [← outer_pair 0, mass_zero] at h
  rw [← outer_pair (2*s+1), ← outer_pair (2*s)]
  exact add_le_add (add_le_add h le_rfl) le_rfl

theorem deleted_value (s : ℕ) (x : ℕ → ℝ) :
    evenForm s s x =
    B s / Real.sqrt (2*s+2 : ℝ) * (2*x 0*((-1:ℝ)^s*x (2*s+1)) +
                                2*x 1*((-1:ℝ)^s*x (2*s+2))) := by
  rw [evenForm, odd_winner, odd_winner]
  unfold headDel tailDel
  push_cast
  rw [show 2*(s:ℝ)+2-(2*s+1) = 1 by ring, Real.sqrt_one,
    sub_zero, zero_add, Real.sqrt_one, show 2*(s:ℝ)+1+1 = 2*s+2 by ring]
  have hp : 0 < Real.sqrt (2*s+2 : ℝ) := by positivity
  field_simp
  ring_nf
  rw [Real.sq_sqrt (by positivity : (0:ℝ) ≤ 2+(s:ℝ)*2)]
  ring

theorem deleted_gap {s : ℕ} (hs : 1 ≤ s) (x : ℕ → ℝ) :
    evenForm s s x ≤ 999/1000 * B s * mass (2*s+2) x := by
  have h1 := sq_nonneg (x 0 - (-1:ℝ)^s*x (2*s+1))
  have h2 := sq_nonneg (x 1 - (-1:ℝ)^s*x (2*s+2))
  rw [sub_sq, rephase_sq] at h1 h2
  have ht : 2*x 0*((-1:ℝ)^s*x (2*s+1)) + 2*x 1*((-1:ℝ)^s*x (2*s+2))
      ≤ mass (2*s+2) x := by linarith only [exterior_four hs x, h1, h2]
  have hp : 0 < Real.sqrt (2*s+2:ℝ) := by positivity
  rw [deleted_value]
  apply le_trans (mul_le_mul_of_nonneg_left ht (div_pos (B_pos s) hp).le)
  apply mul_le_mul_of_nonneg_right _ (mass_nonneg _ _)
  rw [div_le_iff₀ hp]
  have hsq : 2 ≤ Real.sqrt (2*s+2:ℝ) := by
    apply (sq_le_sq₀ (by norm_num) hp.le).mp
    rw [Real.sq_sqrt (by positivity)]
    linarith only [show (1 : ℝ) ≤ s by exact_mod_cast hs]
  linarith only [mul_le_mul_of_nonneg_left hsq (B_pos s).le, B_pos s]

theorem even_gap {s : ℕ} (hs : 1 ≤ s) (M : ℕ) (x : ℕ → ℝ) :
    evenForm s M x ≤ 999/1000 * B s * mass (2*M+2) x := by
  by_cases h : M = s
  · subst M
    exact deleted_gap hs x
  rw [evenForm, div_le_iff₀ (by positivity)]
  apply le_trans (add_le_add (odd_gap hs h (headDel (2*M+2) x)) (odd_gap hs h (tailDel x)))
  have he := deletion_mass (2*M+1) x
  push_cast at he
  rw [← mul_add, he]
  exact le_of_eq (by ring)

#print axioms head_mass
#print axioms tail_mass
#print axioms deletion_mass
#print axioms exterior_four
#print axioms deleted_value
#print axioms deleted_gap
#print axioms even_gap

end FWSpin
