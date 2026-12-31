import FWCliqueLink

/-! Formal finite graph theorem. Vertices are the members of V.
An edge is a symmetric irreflexive predicate. Every subset of V
whose distinct vertices are pairwise adjacent counts once. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 2000000
set_option maxRecDepth 4000
set_option exponentiation.threshold 1200

theorem schedules_give_graphs {us : List UnitBlock} {i k m n h R y : ℕ}
    (sched : fits us i k) (endBit : k ≤ m)
    (space : ∀ u ∈ us, u.coreSize ≤ h) (low : i ≤ h) (avail : h ≤ m)
    (budget : (i + costSum us)*2^h + R ≤ 2^m)
    (slots : m-k+2 ≤ R) (vertices : n = m + i + vertexSum us + R)
    (floorY : 2*2^m ≤ y) (ceilY : y < 4*2^m) :
    occurs n y := by
  obtain ⟨_,X,_,s,hs,P,hp,he,hy⟩ :=
    schedule_interval sched endBit space low avail budget slots vertices floorY ceilY
  have h1 := pays_starter (low.trans avail) X
  have h2 := pays_blocks (m := m) hs (fun u hu => (space u hu).trans avail)
  have h3 := pays_coins hp
  have g := pays_occurs (pays_add (pays_add h1 h2) h3)
  have a : m + (i + vertexSum us + P.length) = n := by omega
  have b : 2^m + (starter i X + (fixedSum us + s) + coins P) = y := by omega
  rwa [a,b] at g

theorem every_thousand_bit_count {y : ℕ} (low : 2^999 ≤ y) (high : y < 2^1000) :
    ∃ (α : Type) (V : Finset α) (E : α → α → Prop), V.card = 1071 ∧
      Symmetric E ∧ Irreflexive E ∧
      (V.powerset.filter (fun S => ∀ x ∈ S, ∀ z ∈ S, x ≠ z → E x z)).card = y := by
  have f : fits examplePlan 3 979 := ⟨rfl,rfl,rfl,rfl⟩
  have g : ∀ u ∈ examplePlan, u.coreSize ≤ 981 := by
    intro u hu
    simp only [examplePlan,List.mem_cons,List.not_mem_nil,or_false] at hu
    rcases hu with rfl|rfl|rfl <;> decide
  have le : 2 * 2^998 ≤ y := low
  have lt : y < 4 * 2^998 := high
  obtain ⟨α,V,E,hv,hs,hi,hc⟩ :=
    schedules_give_graphs f (by decide) g (by decide) (by decide)
      thousand_budget.1 (by decide) thousand_budget.2.symm le lt
  refine ⟨α,V,E,hv,hs,hi,?_⟩
  rw [← hc,cliqueNumber]
  apply congrArg Finset.card
  ext S
  simp only [mem_filter,completeOn]

#print axioms schedules_give_graphs
#print axioms every_thousand_bit_count

end CliqueRange
