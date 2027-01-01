import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open Finset
noncomputable section
namespace Prism

/-- The unsigned and signed coefficient lists for 14 positions. -/
def fair14 : ℕ → ℝ
  | 0 => 1
  | 1 => 14
  | 2 => 91
  | 3 => 364
  | 4 => 1001
  | 5 => 2002
  | 6 => 3003
  | 7 => 3432
  | 8 => 3003
  | 9 => 2002
  | 10 => 1001
  | 11 => 364
  | 12 => 91
  | 13 => 14
  | 14 => 1
  | _ => 0

theorem fair14_polynomial (x : ℝ) :
    ∑ r ∈ range 15, fair14 r * x^r = (1+x)^14 := by
  norm_num [sum_range_succ, fair14]
  ring

def signed14 : ℕ → ℝ
  | 0 => 1
  | 1 => 4
  | 2 => 1
  | 3 => -16
  | 4 => -19
  | 5 => 20
  | 6 => 45
  | 7 => 0
  | 8 => -45
  | 9 => -20
  | 10 => 19
  | 11 => 16
  | 12 => -1
  | 13 => -4
  | 14 => -1
  | _ => 0

theorem signed14_polynomial (x : ℝ) :
    ∑ r ∈ range 15, signed14 r * x^r = (1-x)^5*(1+x)^9 := by
  norm_num [sum_range_succ, signed14]
  ring

set_option maxRecDepth 4096 in
theorem normalize14 : Nat.choose 14 5 = 2002 := by decide

def lag14 (f : ℕ → ℝ) (h r : ℕ) : ℝ := if h ≤ r then f (r-h) else 0

def diagonal14 (h : ℕ) : ℝ :=
  (2002/32768) * ∑ r ∈ range (15+h),
    (signed14 r ^ 2 + lag14 signed14 h r ^ 2) / (fair14 r + lag14 fair14 h r)

def fringe14 (h : ℕ) : ℝ :=
  (2002/32768) * ∑ r ∈ range (15+h),
    (2 * signed14 r * lag14 signed14 h r) / (fair14 r + lag14 fair14 h r)

def accept14 (h : ℕ) (q : ℝ) : ℝ := diagonal14 h + fringe14 h * q^(h*h)

set_option maxRecDepth 4096
set_option maxHeartbeats 2400000

theorem coeff14_1 :
    diagonal14 1 = 8/15 ∧ fringe14 1 = 2/15 := by
  norm_num [diagonal14, fringe14, sum_range_succ, lag14, fair14, signed14]

theorem coeff14_2 :
    diagonal14 2 = 690872407/1256546304 ∧ fringe14 2 = -11203747/66134016 := by
  norm_num [diagonal14, fringe14, sum_range_succ, lag14, fair14, signed14]

theorem coeff14_3 :
    diagonal14 3 = 22479281277/39440650240 ∧ fringe14 3 = -1133455907/9224023040 := by
  norm_num [diagonal14, fringe14, sum_range_succ, lag14, fair14, signed14]

theorem coeff14_4 :
    diagonal14 4 = 18083977561/30559813632 ∧ fringe14 4 = 20343707/418627584 := by
  norm_num [diagonal14, fringe14, sum_range_succ, lag14, fair14, signed14]

theorem coeff14_5 :
    diagonal14 5 = 65319920421787/106367863738368 ∧ fringe14 5 = 9832592375/98125335552 := by
  norm_num [diagonal14, fringe14, sum_range_succ, lag14, fair14, signed14]

#print axioms fair14_polynomial
#print axioms signed14_polynomial
#print axioms normalize14
#print axioms coeff14_1
#print axioms coeff14_2
#print axioms coeff14_3
#print axioms coeff14_4
#print axioms coeff14_5

end Prism
