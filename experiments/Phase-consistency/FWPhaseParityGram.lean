import Mathlib.Data.Real.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.BigOperators


/-! The two integer forms in the phase parity proof. Positivity is
proved by exact square completions with rational coefficients. -/
noncomputable section
namespace FWPhase
set_option maxHeartbeats 2000000

def parityBelow (a b c d e f : ℝ) : ℝ :=
  a*(2047*a - 5118*b - 4096*c + 7170*d - 8332*e - 3918*f) +
  b*(5247*b + 1024*c - 12968*d + 18434*e + 804*f) +
  c*(4148*c - 3250*d + 220*e + 8060*f) +
  d*(8323*d - 22394*e - 3072*f) +
  e*(16387*e) +
  f*(4100*f)

theorem parityBelow_nonneg (a b c d e f : ℝ) :
    0 ≤ parityBelow a b c d e f := by
  have id : parityBelow a b c d e f =
      (2047*a - 2559*b - 2048*c + 3585*d - 4166*e - 1959*f)^2 / 2047 +
      (4192128*b - 4192768*c - 4098733*d + 8206405*e - 4190187*f)^2 / 8581286016 +
      (211437056*c - 171317632*d - 203032832*e + 95334144*f)^2 / 886371202695168 +
      (11336883156*d - 4327940020*e - 18622769396*f)^2 / 2397037198720628736 +
      (70803572851*e + 95722590239*f)^2 / 802691832439120797756 +
      (908045331844*f)^2 / 64292853805227124167244 := by
    unfold parityBelow
    ring
  rw [id]
  positivity

def parityAbove (a b c d e f : ℝ) : ℝ :=
  a*(2049*a - 5118*b - 4096*c + 7170*d - 8332*e - 3918*f) +
  b*(5249*b + 1024*c - 12968*d + 18434*e + 804*f) +
  c*(4152*c - 3250*d + 220*e + 8060*f) +
  d*(8321*d - 22394*e - 3072*f) +
  e*(16385*e) +
  f*(4096*f)

theorem parityAbove_nonneg (a b c d e f : ℝ) :
    0 ≤ parityAbove a b c d e f := by
  have id : parityAbove a b c d e f =
      (2049*a - 2559*b - 2048*c + 3585*d - 4166*e - 1959*f)^2 / 2049 +
      (4206720*b - 4191744*c - 4111701*d + 8224839*e - 4189383*f)^2 / 8619569280 +
      (279878656*c - 173705856*d - 227929856*e + 145704192*f)^2 / 1177371139768320 +
      (17233080072*d - 5106652888*e - 23897966376*f)^2 / 4823171289291743232 +
      (293406854057*e + 300253006323*f)^2 / 5056303809637899052104 +
      (9565966344488*f)^2 / 2806720091151364402387816 := by
    unfold parityAbove
    ring
  rw [id]
  positivity

#print axioms parityBelow_nonneg
#print axioms parityAbove_nonneg

end FWPhase
