import FWBatchGap
import Mathlib.Data.Nat.Choose.Basic

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 900000

/-- Sum over a specified number of hidden bits of an exchangeable word weight. -/
def hide : ℕ → (ℕ → ℝ) → ℕ → ℝ
  | 0, f => f
  | h+1, f => hide h (fun i => f i + f (i+1))

theorem hide_add (h : ℕ) (f g : ℕ → ℝ) (i : ℕ) :
    hide h (fun j => f j + g j) i = hide h f i + hide h g i := by
  induction h generalizing f g with
  | zero => rfl
  | succ h ih =>
    simp only [hide]
    rw [← ih]
    congr 2
    funext i
    ring

theorem hide_scale (h : ℕ) (x : ℝ) (f : ℕ → ℝ) (i : ℕ) :
    hide h (fun j => x * f j) i = x * hide h f i := by
  induction h generalizing f with
  | zero => rfl
  | succ h ih =>
    simp only [hide,← mul_add]
    exact ih _

theorem hide_const (h : ℕ) (x : ℝ) (i : ℕ) :
    hide h (fun _ => x) i = 2^h * x := by
  induction h generalizing x with
  | zero => simp [hide]
  | succ h ih =>
    rw [hide,ih,pow_succ]
    ring

theorem hide_finset {ι : Type*} (s : Finset ι) (f : ι → ℕ → ℝ) (h i : ℕ) :
    hide h (fun j => ∑ r ∈ s, f r j) i = ∑ r ∈ s, hide h (f r) i := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [hide_const]
  | @insert a s hs ih =>
    simp only [sum_insert hs,hide_add,ih]

/-- Signed binomial basis on the number of small draws. -/
def basis (m i : ℕ) : ℝ := (-1:ℝ)^i * (i.choose m : ℝ)

theorem basis_step (m i : ℕ) :
    basis (m+1) i + basis (m+1) (i+1) = -1 * basis m i := by
  simp only [basis,Nat.choose_succ_succ,Nat.cast_add,pow_succ]
  ring

theorem basis_start (i : ℕ) : basis 0 i + basis 0 (i+1) = 0 := by
  simp [basis,pow_succ]

theorem hide_kills (h m i : ℕ) (cut : m<h) : hide h (basis m) i = 0 := by
  induction h generalizing m with
  | zero => omega
  | succ h ih =>
    cases m with
    | zero => simp only [hide,basis_start,hide_const,mul_zero]
    | succ m =>
      simp only [hide,basis_step,hide_scale]
      rw [ih m (by omega),mul_zero]

/-- Real coefficients include arbitrary attenuation or full-support mixing.
Given h or more summed-out positions, every pattern on the named remaining
bits has exactly its uniform reference mass. -/
theorem exact_marginals (h steps i : ℕ) (c : ℕ → ℝ) (x : ℝ) (hs : h ≤ steps) :
    hide steps (fun j => x + ∑ m ∈ range h, c m * basis m j) i = 2^steps*x := by
  rw [hide_add,hide_const]
  apply add_eq_left.mpr
  rw [hide_finset (range h) (fun m j => c m * basis m j)]
  apply sum_eq_zero
  intro m hm
  rw [hide_scale, hide_kills steps m i (lt_of_lt_of_le (mem_range.mp hm) hs), mul_zero]

theorem fair_word (h t i : ℕ) (c : ℕ → ℝ) :
    hide h (fun j => 1/2^(t+h) + ∑ m ∈ range h, c m * basis m j) i =
       1 / 2^t := by
  rw [exact_marginals h h i c _ le_rfl,pow_add]
  field_simp
  exact mul_comm _ _

#print axioms hide_add
#print axioms hide_scale
#print axioms hide_const
#print axioms hide_finset
#print axioms basis_step
#print axioms basis_start
#print axioms hide_kills
#print axioms exact_marginals
#print axioms fair_word

end FWBatch
