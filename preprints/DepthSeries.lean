import DepthLog

/-! The logarithm of a rational near one, with explicit remainder. -/
noncomputable section
namespace Depth
open Real Finset
set_option maxHeartbeats 2400000

def truncLog (x : ℝ) : ℝ := 2*x+2/3*x^3+2/5*x^5

theorem log_three {x : ℝ} (h0 : 0 ≤ x) (hx : x < 1) :
    truncLog x ≤ log ((1+x)/(1-x)) ∧
    log ((1+x)/(1-x)) ≤ truncLog x + 2/7*x^7*(1-x^2)⁻¹ := by
  have hm := hasSum_log_sub_log_of_abs_lt_one
    (show |x| < 1 by rwa [abs_of_nonneg h0])
  have ht := (hasSum_nat_add_iff' 3).mpr hm
  have hg := (hasSum_geometric_of_lt_one (sq_nonneg x)
    (show x^2 < 1 by nlinarith)).mul_left ((2 : ℝ)/7*x^7)
  have hh : ∀ n : ℕ,
      2 * (1/(2*((n+3:ℕ):ℝ)+1)) * x^(2*(n+3)+1) ≤ 2/7*x^7*(x^2)^n := by
    intro n
    have hk : (1:ℝ)/(2*((n+3:ℕ):ℝ)+1) ≤ 1/7 :=
      one_div_le_one_div_of_le (by norm_num) (by push_cast; linarith [(Nat.cast_nonneg (α := ℝ) n)])
    calc
      _ ≤ 2 * (1/7) * x^(2*(n+3)+1) := by gcongr
      _ = _ := by rw [← pow_mul, show 2*(n+3)+1=2*n+7 by omega, pow_add]; ring
  have h := hasSum_le hh ht hg
  have z := hasSum_le (fun _ => by positivity)
    (show HasSum (fun _ : ℕ => (0:ℝ)) 0 from hasSum_zero) ht
  norm_num [sum_range_succ] at z h
  unfold truncLog
  rw [log_div (by linarith) (by linarith)]
  constructor <;> linarith

theorem log_bracket {r x a b : ℝ} (hx : 0 ≤ x) (hh : x < 1)
    (hr : r = (1+x)/(1-x)) (ha : a ≤ truncLog x)
    (hb : truncLog x + 2/7*x^7*(1-x^2)⁻¹ ≤ b) :
    a ≤ log r ∧ log r ≤ b := by
  rw [hr]
  exact ⟨ha.trans (log_three hx hh).1, (log_three hx hh).2.trans hb⟩

theorem log2_tight : 693146/1000000 ≤ log 2 ∧ log 2 ≤ 693148/1000000 := by
  have ha : 2231434/10000000 ≤ log (5/4) ∧ log (5/4) ≤ 2231436/10000000 := by
    apply log_bracket (x := 1/9) <;> norm_num [truncLog]
  have hb : 2468599/10000000 ≤ log (32/25) ∧ log (32/25) ≤ 2468601/10000000 := by
    apply log_bracket (x := 7/57) <;> norm_num [truncLog]
  have hr : log 2 = log (5/4) + log (5/4) + log (32/25) := by
    rw [← log_mul (by norm_num) (by norm_num), ← log_mul (by norm_num) (by norm_num)]
    norm_num
  constructor <;> linarith

#print axioms log_three
#print axioms log_bracket
#print axioms log2_tight
end Depth
