import DepthLog
import Mathlib.Data.Nat.Choose.Basic

/-! A relative factorial bound obtained by telescoping. It uses
neither a limiting Stirling constant nor a value of pi. -/
noncomputable section
namespace Depth
open Finset Real
set_option maxHeartbeats 2000000

theorem log_head {x : ℝ} (h0 : 0 ≤ x) (hx : x < 1) :
    2*x ≤ log ((1+x)/(1-x)) := by
  have hm := hasSum_log_sub_log_of_abs_lt_one
    (show |x| < 1 by rwa [abs_of_nonneg h0])
  have ht := (hasSum_nat_add_iff' 1).mpr hm
  have h := hasSum_le (fun _ => by positivity) (show HasSum (fun _ : ℕ => (0:ℝ)) 0 from hasSum_zero) ht
  simp only [sum_range_one, Nat.cast_zero, mul_zero, zero_add, div_one, mul_one, pow_one] at h
  rw [log_div (by linarith) (by linarith)]
  linarith

def rem (i : ℕ) : ℝ :=
  log (Nat.factorial i : ℝ) - ((i:ℝ)+1/2)*log i + i

theorem log_step {x : ℝ} (h : 0 < x) :
    0 ≤ (x+1/2)*log ((x+1)/x)-1 ∧
    (x+1/2)*log ((x+1)/x)-1 ≤ 1/(12*x)-1/(12*(x+1)) := by
  have hn : 0 ≤ 1/(2*x+1) := by positivity
  have ht : 1/(2*x+1)<1 := (div_lt_one (by positivity)).mpr (by linarith)
  have hi : 0 < 2*x+1 := by positivity
  have hd : 0 < 1-1/(2*x+1) := by linarith
  have he : 0 < 1-(1/(2*x+1))^2 := by nlinarith
  have hq : (x+1)/x = (1+1/(2*x+1))/(1-1/(2*x+1)) := by
    field_simp
    ring
  rw [hq]
  have heq : (x+1/2)*(2*(1/(2*x+1))) = 1 := by field_simp; ring
  constructor
  · linarith [mul_le_mul_of_nonneg_left (log_head hn ht) (show 0 ≤ x+1/2 by linarith)]
  · have htail : (x+1/2)*(2/3*(1/(2*x+1))^3*(1-(1/(2*x+1))^2)⁻¹) =
        1/(12*x)-1/(12*(x+1)) := by
      have haux : 1-(1/(2*x+1))^2 = 4*x*(x+1)/(2*x+1)^2 := by
        field_simp
        ring
      rw [haux]
      field_simp
      ring
    linarith [mul_le_mul_of_nonneg_left (log_tail hn ht) (show 0 ≤ x+1/2 by linarith)]

theorem rem_step {i : ℕ} (h : 0 < i) :
    0 ≤ rem i - rem (i+1) ∧
    rem i - rem (i+1) ≤ 1/(12*(i:ℝ))-1/(12*((i:ℝ)+1)) := by
  have hp : 0 < (i:ℝ) := by positivity
  have hf : 0 < (Nat.factorial i : ℝ) := by exact_mod_cast Nat.factorial_pos i
  have eq : rem i - rem (i+1) =
      ((i:ℝ)+1/2)*log (((i:ℝ)+1)/i)-1 := by
    unfold rem
    rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one,
      log_mul (by positivity) hf.ne', log_div (by positivity) hp.ne']
    ring
  rw [eq]
  exact log_step hp

theorem rem_many {i j : ℕ} (h : 0 < i) (he : i ≤ j) :
    0 ≤ rem i - rem j ∧
    rem i - rem j ≤ 1/(12*(i:ℝ))-1/(12*(j:ℝ)) := by
  induction j, he using Nat.le_induction with
  | base => simp
  | succ j he ih =>
    obtain ⟨ha,hb⟩ := rem_step (h.trans_le he)
    rw [Nat.cast_succ]
    constructor <;> linarith

theorem rem_distance {i j : ℕ} {r : ℝ} (hr : 0 < r)
    (hi : r ≤ (i:ℝ)) (hj : r ≤ (j:ℝ)) :
    |rem i - rem j| ≤ 1/(12*r) := by
  have h1 : 0 < (i:ℝ) := hr.trans_le hi
  have h2 : 0 < (j:ℝ) := hr.trans_le hj
  have hi' : 0 < i := by exact_mod_cast h1
  have hj' : 0 < j := by exact_mod_cast h2
  have qi : 1/(12*(i:ℝ)) ≤ 1/(12*r) := by gcongr
  have qj : 1/(12*(j:ℝ)) ≤ 1/(12*r) := by gcongr
  have pi : 0 < 1/(12*(i:ℝ)) := by positivity
  have pj : 0 < 1/(12*(j:ℝ)) := by positivity
  apply abs_le.mpr
  rcases le_total i j with h | h
  · obtain ⟨a,b⟩ := rem_many hi' h
    constructor <;> linarith
  · obtain ⟨a,b⟩ := rem_many hj' h
    constructor <;> linarith

#print axioms log_head
#print axioms log_step
#print axioms rem_step
#print axioms rem_many
#print axioms rem_distance
end Depth
