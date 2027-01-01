import FWPhaseParityLaw

/-! No finite common phase law can obey all the specified quadratic moment
bounds. Each three-label group may choose its own positive scale. In the
application the groups have the same scale. See Phase-parity.md, Section 5. -/
noncomputable section
namespace FWPhase
open Finset
set_option maxHeartbeats 1200000

variable {I Ω : Type*} [Fintype I] [Fintype Ω]

theorem combined_loss (p : Ω → ℝ) (x : Ω → I → ℝ) (S : Finset I)
    (hp : ∀ i,0≤p i) (hn : ∑ i,p i=1)
    (hm : 0<(Fintype.card I:ℝ)) (hk : S.card≤8)
    (hr : ∀ j,j∉S → fourData p (fun i => x i j) (Fintype.card I:ℝ))
    (hs : ∀ j,j∈S → threeData p (fun i => x i j)) :
    (∑ j, parLoss p (fun i => x i j)) ≤ 9/1000 := by
  classical
  let m : ℝ := Fintype.card I
  have m0 : 0<m := hm
  have r (j : I) :
      parLoss p (fun i => x i j) ≤ (1/1000)/m+if j∈S then 1/1000 else 0 := by
    by_cases hj : j∈S
    · rw [if_pos hj]
      exact (three_loss p _ hp hn (hs j hj)).trans (le_add_of_nonneg_left (by positivity))
    · rw [if_neg hj,add_zero]
      exact four_loss p _ m m0 hp (hr j hj)
  refine (sum_le_sum (s:=univ) (fun j _ => r j)).trans ?_
  rw [sum_add_distrib,← sum_filter]
  have f : univ.filter (fun j => j∈S) = S := by ext j; simp
  rw [f,sum_const,sum_const,card_univ,nsmul_eq_mul,nsmul_eq_mul]
  change m*((1/1000)/m)+(S.card:ℝ)*(1/1000) ≤ 9/1000
  rw [mul_div_cancel₀ _ m0.ne']
  have k : (S.card:ℝ)≤8 := by exact_mod_cast hk
  linarith

theorem parity_no_global (p : Ω → ℝ) (x : Ω → I → ℝ) (S : Finset I)
    (hp : ∀ i,0≤p i) (hn : ∑ i,p i=1)
    (ho : Odd (Fintype.card I)) (hk : S.card≤8)
    (hr : ∀ j,j∉S → fourData p (fun i => x i j) (Fintype.card I:ℝ))
    (hs : ∀ j,j∈S → threeData p (fun i => x i j))
    (small : expParity p (fun i => (∑ j,x i j)^2) ≤ (96/100)^2) : False := by
  have hm : 0<(Fintype.card I:ℝ) := by
    obtain ⟨r,h⟩ := ho
    rw [h]
    positivity
  have cost := combined_loss p x S hp hn hm hk hr hs
  unfold parLoss at cost
  have lower := odd_need p hp hn x (fun i j => signChoice (x i j))
    (fun i j => signChoice_mem (x i j)) ho
  linarith only [cost,lower,small]

#print axioms combined_loss
#print axioms parity_no_global

end FWPhase
