import FWCliqueReserve

/-! Any finite schedule with the displayed space and slack inequalities
realizes the entire interval from twice up to just below four times
the number of cliques in the core, with a prescribed vertex total. -/
noncomputable section
namespace CliqueRange
open Finset
set_option maxHeartbeats 1800000

def fixedSum : List UnitBlock → ℕ
  | [] => 0
  | u::us => u.fixed + fixedSum us

def costSum : List UnitBlock → ℕ
  | [] => 0
  | u::us => u.cost + costSum us

def vertexSum : List UnitBlock → ℕ
  | [] => 0
  | u::us => u.satellites + vertexSum us

theorem costs_sum {us : List UnitBlock} {s h : ℕ} (g : ∀ u ∈ us, u.coreSize ≤ h)
    (v : allowed us s) : fixedSum us + s ≤ costSum us * 2^h := by
  induction us generalizing s with
  | nil => change s = 0 at v; simp [v,fixedSum,costSum]
  | cons u us ih =>
    rw [allowed] at v
    obtain ⟨X,_,t,ht,rfl⟩ := v
    have hu := cost_bound u X (g u (by simp))
    have hw := ih (fun x hx => g x (List.mem_cons_of_mem _ hx)) ht
    rw [fixedSum,costSum,Nat.add_mul]
    omega

theorem starter_cost (X : Finset ℕ) {i h : ℕ} (hi : i ≤ h) :
    starter i X ≤ i*2^h := by
  apply le_trans (b := ∑ _ ∈ range i, 2^h)
  · apply sum_le_sum
    intro j hj
    have := mem_range.mp hj
    apply Nat.pow_le_pow_right (by decide)
    split <;> omega
  · rw [times_sum,card_range]

theorem schedule_interval {us : List UnitBlock} {i k m n h R y : ℕ}
    (sched : fits us i k) (endBit : k ≤ m)
    (space : ∀ u ∈ us, u.coreSize ≤ h) (low : i ≤ h) (avail : h ≤ m)
    (budget : (i + costSum us)*2^h + R ≤ 2^m)
    (slots : m-k+2 ≤ R) (vertices : n = m + i + vertexSum us + R)
    (floorY : 2*2^m ≤ y) (ceilY : y < 4*2^m) :
    h ≤ m ∧ ∃ X ⊆ range i, ∃ s, allowed us s ∧ ∃ P, capped m P ∧
      m + i + vertexSum us + P.length = n ∧
      2^m + fixedSum us + starter i X + s + coins P = y := by
  obtain ⟨X,hx,s,ha,hr⟩ := chain_all sched (2^m + fixedSum us) y
  let v := 2^m + fixedSum us + starter i X + s
  have bound : v + R ≤ y := by
    have l := starter_cost X low
    have a := costs_sum space ha
    rw [Nat.add_mul] at budget
    unfold v
    omega
  have lowY : 2^m ≤ v := by unfold v; omega
  have d : 2^k ∣ y-v := (Nat.modEq_iff_dvd' (show v ≤ y by omega)).mp hr
  obtain ⟨P,hp,hl,hc⟩ := exact_slots (N := y-v) (s := R) endBit (by omega) d slots (by omega)
  refine ⟨avail,X,hx,s,ha,P,hp,by omega,?_⟩
  change v + coins P = y
  omega

#print axioms costs_sum
#print axioms starter_cost
#print axioms schedule_interval

end CliqueRange
