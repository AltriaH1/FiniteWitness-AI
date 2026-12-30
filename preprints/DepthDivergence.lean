import DepthRem

/-! Coin changes of measure. All logarithms are natural. -/
noncomputable section
namespace Depth
open Real
set_option maxHeartbeats 2200000

def loss (a b p : ℝ) : ℝ :=
  a * log (a/((a+b)*p)) + b * log (b/((a+b)*(1-p)))

def spread (a b : ℝ) : ℝ := a*b/(a+b)

theorem cost_bounds {a b p : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hp : 0 < p) (hp' : p < 1) :
    0 ≤ loss a b p ∧ loss a b p ≤ (a-(a+b)*p)^2/((a+b)*p*(1-p)) := by
  have hq : 0 < 1-p := by linarith
  have h1 : 0 < (a+b)*p := by positivity
  have h2 : 0 < (a+b)*(1-p) := by positivity
  unfold loss
  constructor
  · have ha' := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (x := ((a+b)*p)/a) (by positivity)) ha.le
    have hb' := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (x := ((a+b)*(1-p))/b) (by positivity)) hb.le
    rw [log_div h1.ne' ha.ne'] at ha'
    rw [log_div h2.ne' hb.ne'] at hb'
    have ra : a * ((a+b)*p/a) = (a+b)*p := by field_simp
    have rb : b * ((a+b)*(1-p)/b) = (a+b)*(1-p) := by field_simp
    rw [log_div ha.ne' h1.ne', log_div hb.ne' h2.ne']
    linarith
  · have ha' := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (x := a/((a+b)*p)) (by positivity)) ha.le
    have hb' := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (x := b/((a+b)*(1-p))) (by positivity)) hb.le
    refine le_trans (add_le_add ha' hb') (le_of_eq ?_)
    field_simp
    ring

def corr (u v : ℕ) : ℝ := rem (u+v) - rem u - rem v

theorem choose_log {u v : ℕ} {p : ℝ} (hu : 0 < u) (hv : 0 < v)
    (hp : 0 < p) (hp' : p < 1) :
    log ((u+v).choose u : ℝ) =
      -(u:ℝ)*log p - v*log (1-p) - loss u v p -
      log (spread u v)/2 + corr u v := by
  have hq : 0 < 1-p := by linarith
  have ha : 0 < (u:ℝ) := by positivity
  have hb : 0 < (v:ℝ) := by positivity
  have hf : 0 < (Nat.factorial u : ℝ) := by exact_mod_cast Nat.factorial_pos u
  have hg : 0 < (Nat.factorial v : ℝ) := by exact_mod_cast Nat.factorial_pos v
  have hj : 0 < ((u+v).choose u : ℝ) := by exact_mod_cast Nat.choose_pos (by omega : u ≤ u+v)
  have eq := Nat.choose_mul_factorial_mul_factorial (by omega : u ≤ u+v)
  rw [Nat.add_sub_cancel_left] at eq
  have el : ((u+v).choose u : ℝ) * Nat.factorial u * Nat.factorial v =
      (Nat.factorial (u+v) : ℝ) := by exact_mod_cast eq
  have hm : 0 < (u:ℝ)+v := by positivity
  apply_fun log at el
  rw [log_mul (by positivity) hg.ne', log_mul hj.ne' hf.ne'] at el
  unfold corr rem loss spread
  rw [Nat.cast_add, log_div ha.ne' (by positivity), log_div hb.ne' (by positivity),
    log_div (by positivity) hm.ne', log_mul hm.ne' hp.ne', log_mul hm.ne' hq.ne',
    log_mul ha.ne' hb.ne']
  linarith

theorem correction_bounds {u v x y : ℕ} (hu : 48/5 ≤ (u:ℝ)) (hv : 48/5 ≤ (v:ℝ))
    (hx : 48/5 ≤ (x:ℝ)) (hy : 48/5 ≤ (y:ℝ)) :
    |corr u v - corr x y| ≤ 1/32 := by
  have hp : 0 < (48:ℝ)/5 := by norm_num
  have a := abs_le.mp (rem_distance hp hu hx)
  have b := abs_le.mp (rem_distance hp hv hy)
  have c := abs_le.mp (rem_distance (i := u+v) (j := x+y) hp
    (by rw [Nat.cast_add]; linarith) (by rw [Nat.cast_add]; linarith))
  unfold corr
  apply abs_le.mpr
  constructor <;> linarith

#print axioms cost_bounds
#print axioms choose_log
#print axioms correction_bounds
end Depth
