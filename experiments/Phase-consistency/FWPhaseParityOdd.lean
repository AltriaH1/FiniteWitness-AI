import FWPhaseParityControl
import Mathlib.Tactic.GCongr
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! An odd number of approximate signs. The loss is the mean absolute
rounding error. The second moment bound applies to the sum in one gauge. -/
noncomputable section
namespace FWPhase
open Finset
variable {I Ω : Type*} [Fintype I] [Fintype Ω]

omit [Fintype I] in
theorem sign_count (z : I → ℝ) (hz : ∀ i, z i=1 ∨ z i= -1)
    (S : Finset I) : ∃ k : ℕ, (∑ i ∈ S, z i)+2*(k:ℝ)=(S.card:ℝ) := by
  classical
  induction S using Finset.induction_on with
  | empty => exact ⟨0,by simp⟩
  | @insert i S hi ih =>
    obtain ⟨k,hk⟩ := ih
    rw [sum_insert hi,card_insert_of_notMem hi,Nat.cast_add,Nat.cast_one]
    rcases hz i with h|h
    · exact ⟨k,by linarith⟩
    · refine ⟨k+1,?_⟩
      rw [Nat.cast_add,Nat.cast_one]
      linarith

theorem odd_total (z : I → ℝ) (hz : ∀ i, z i=1 ∨ z i= -1)
    (ho : Odd (Fintype.card I)) : 1 ≤ |∑ i,z i| := by
  obtain ⟨k,hk⟩ := sign_count z hz univ
  obtain ⟨r,hr⟩ := ho
  rw [card_univ,hr] at hk
  push_cast at hk
  rcases le_or_gt k r with h|h
  · have h' : (k:ℝ)≤r := by exact_mod_cast h
    exact le_trans (by linarith : (1:ℝ)≤∑ i,z i) (le_abs_self _)
  · have h' : (r:ℝ)+1≤k := by exact_mod_cast (show r+1≤k from h)
    exact le_trans (by linarith : (1:ℝ)≤ -(∑ i,z i)) (neg_le_abs _)

theorem odd_cost (x z : I → ℝ) (hz : ∀ i,z i=1 ∨ z i= -1)
    (ho : Odd (Fintype.card I)) :
    1 ≤ (∑ i,x i)^2 + 2*(∑ i,|x i-z i|) := by
  have h := odd_total z hz ho
  have a := Finset.abs_sum_le_sum_abs (fun i => x i-z i) univ
  rw [sum_sub_distrib] at a
  have b : |∑ i,z i| ≤ |∑ i,x i| + |(∑ i,x i)-(∑ i,z i)| := by
    have e := abs_sub (∑ i,x i) ((∑ i,x i)-(∑ i,z i))
    rwa [sub_sub_cancel] at e
  have d := sq_nonneg (|(∑ i,x i)|-1)
  have e := sq_abs (∑ i,x i)
  nlinarith only [h,a,b,d,e]

def expParity (p f : Ω → ℝ) := ∑ i,p i*f i

theorem exp_parity_mono (p f g : Ω → ℝ) (hp : ∀ i,0≤p i) (h : ∀ i,f i≤g i) :
    expParity p f ≤ expParity p g :=
  sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (h i) (hp i)

theorem odd_need (p : Ω → ℝ) (hp : ∀ i,0≤p i) (hn : ∑ i,p i=1)
    (x z : Ω → I → ℝ) (hz : ∀ w i,z w i=1 ∨ z w i= -1)
    (ho : Odd (Fintype.card I)) :
    1 ≤ expParity p (fun w => (∑ i,x w i)^2)+2*(∑ i, expParity p (fun w => |x w i-z w i|)) := by
  have h := exp_parity_mono p _ _ hp fun w => odd_cost (x w) (z w) (hz w) ho
  unfold expParity at h ⊢
  simp only [mul_one,hn,mul_add,Finset.sum_add_distrib] at h
  rw [Finset.sum_comm (s:=univ) (t:=univ) (f:=fun i w => p w*|x w i-z w i|),Finset.mul_sum]
  refine le_trans h (le_of_eq ?_)
  congr 1
  apply Finset.sum_congr rfl
  intro w _
  rw [mul_left_comm,Finset.mul_sum]

#print axioms sign_count
#print axioms odd_total
#print axioms odd_cost
#print axioms exp_parity_mono
#print axioms odd_need

end FWPhase
