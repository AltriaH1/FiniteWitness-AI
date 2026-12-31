import FWCliqueEnd

/-! Concrete parameters for every positive integer of exactly
1000 binary digits. The square root of two example is one member.
All numeral computations are reduced in the Lean kernel. -/
noncomputable section
namespace CliqueRange
open Finset
set_option maxHeartbeats 2000000
set_option maxRecDepth 4000
set_option exponentiation.threshold 1200

def u1 : UnitBlock := ⟨6,3,0,14,by decide,by decide⟩
def u2 : UnitBlock := ⟨3,2,897,9,by decide,by decide⟩
def u3 : UnitBlock := ⟨1,1,970,4,by decide,by decide⟩
def examplePlan : List UnitBlock := [u1,u2,u3]

theorem thousand_budget :
    (3 + costSum examplePlan) * 2^981 + 21 ≤ 2^998 ∧
    998 + 3 + vertexSum examplePlan + 21 = 1071 := by
  unfold examplePlan costSum vertexSum UnitBlock.cost UnitBlock.satellites u1 u2 u3
  decide

theorem thousand {y : ℕ} (low : 2^999 ≤ y) (high : y < 2^1000) :
    ∃ X ⊆ range 3, ∃ s, allowed examplePlan s ∧ ∃ P, capped 998 P ∧
      998 + 3 + vertexSum examplePlan + P.length = 1071 ∧
      2^998 + fixedSum examplePlan + starter 3 X + s + coins P = y := by
  have f : fits examplePlan 3 979 := ⟨rfl,rfl,rfl,rfl⟩
  have g : ∀ u ∈ examplePlan, u.coreSize ≤ 981 := by
    intro u hu
    simp only [examplePlan,List.mem_cons,List.not_mem_nil,or_false] at hu
    rcases hu with rfl|rfl|rfl <;> decide
  have le : 2 * 2^998 ≤ y := low
  have lt : y < 4 * 2^998 := high
  exact (schedule_interval f (by decide) g (by decide) (by decide)
    thousand_budget.1 (by decide) thousand_budget.2.symm le lt).2

#print axioms thousand_budget
#print axioms thousand

end CliqueRange
