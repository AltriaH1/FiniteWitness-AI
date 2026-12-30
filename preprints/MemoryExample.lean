import MemoryGate
import Mathlib.Tactic.SplitIfs

/-!
A four-value witness. The inputs are rational hazards. With a unit ramp
starting at -5 and errors 0,1,2,3, the corresponding probabilities in
order, in ten trillionths, are 1340728283611,2351041275008,
3403061416037 and 2905169025344. Hits include exact ties.
-/
noncomputable section
namespace MemoryExample
open MemoryGate MemoryWindow Finset
set_option maxHeartbeats 3000000
set_option maxRecDepth 4096

def levels (i : ℕ) : ℝ :=
  if i < 2 then 0 else
  if i < 3 then 2905169025344 / 10000000000000 else
  if i < 4 then 6308230441381 / 10000000000000 else
  if i < 5 then 8659271716389 / 10000000000000 else 1

def four : Risk where
  x := levels
  lo i := by unfold levels; split_ifs <;> norm_num
  hi i := by unfold levels; split_ifs <;> norm_num
  inc := by
    intro i j h
    unfold levels
    split_ifs <;> norm_num <;> omega

theorem near :
    max (A four 1 4 - 1/2) (1-A four 1 4-B four 1 4) ≤
    (98246197458011:ℝ)/1000000000000000 := by
  apply max_le <;>
    norm_num [A,B,sum_range_succ,w,stay,four,levels]

theorem bracket :
    98246197458002/1000000000000000 ≤
      max (A four 1 4 - 1/2) (1-A four 1 4-B four 1 4) ∧
    max (A four 1 4 - 1/2) (1-A four 1 4-B four 1 4) ≤
      (98246197458011:ℝ)/1000000000000000 :=
  ⟨gate_gap four (by decide : 0 < 1) 4, near⟩

#print axioms near
#print axioms bracket
end MemoryExample
