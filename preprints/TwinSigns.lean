import TwinFrame

namespace TwinFit
open TwinBound Set
noncomputable section
set_option maxHeartbeats 3400000

theorem on_shell {x : ℝ} (h : x ∈ Icc L H) : A ≤ x :=
  le_trans (by norm_num [A,L]) h.1

theorem posA : 0 ≤ A := by norm_num [A]

theorem room {x : ℝ} (h : x ∈ Icc L H) : need x ∈ Icc (F A) (F B) := by
  have hE1 := increasing (by norm_num) base.2.1
  have hE2 := increasing (by linarith [base.2.1] : 0 ≤ E) base.2.2
  have l := increasing (by norm_num [L]) h.1
  have u := increasing (posA.trans (on_shell h)) h.2
  have ylo (t : ℝ) (ht : A ≤ t) :=
    increasing (by norm_num) (far ht).1
  have yhi (t : ℝ) (ht : A ≤ t) :=
    increasing (le_trans (by norm_num) (far ht).1) (far ht).2.1
  unfold need F
  constructor
  · have bound : force A + force (61/100) + 914351*force (7073087252/10000000000) +
        force H + force (61/100) ≤ 914355 := by norm_num [force,A,H,c,r]
    linarith only [bound,yhi x (on_shell h),yhi A le_rfl,u,hE2]
  · have bound : 914355 ≤ force B + force (1/2) + 914351*force (7073087251/10000000000) +
        force L + force (1/2) := by norm_num [force,B,L,c,r]
    linarith only [bound,ylo x (on_shell h),ylo B (by norm_num [A,B]),l,hE1]

theorem gentle {x : ℝ} (hx : 0 ≤ x) (hu : x ≤ B) :
    -2 ≤ tide x ∧ tide x ≤ 1 := by
  have x3 := pow_le_pow_left₀ hx hu 3
  have x5 := pow_le_pow_left₀ hx hu 5
  have p3 : 0 ≤ x^3 := by positivity
  have p5 : 0 ≤ x^5 := by positivity
  norm_num [tide,c,r,B] at x3 x5 hu ⊢
  constructor <;> linarith only [hx,hu,x3,x5,p3,p5]

theorem qbase : 8861570/100000000 ≤ tide E ∧ tide E ≤ 8861571/100000000 := by
  have lo := base.2.1
  have hi := base.2.2
  have hp : 0 ≤ E := by linarith only [lo]
  have x3 := pow_le_pow_left₀ hp hi 3
  have x5 := pow_le_pow_left₀ hp hi 5
  have y3 := pow_le_pow_left₀ (by norm_num) lo 3
  have y5 := pow_le_pow_left₀ (by norm_num) lo 5
  norm_num [tide,c,r]
  constructor <;> linarith only [lo,hi,x3,x5,y3,y5]

theorem tail {x : ℝ} (hx : A ≤ x) : -2 ≤ tide (y x) ∧ tide (y x) ≤ 1 :=
  gentle (le_trans (by norm_num) (far hx).1)
    (le_trans (far hx).2.1 (by norm_num [B]))

theorem signs {x u : ℝ} (hx : x ∈ Icc A B) (hu : u ∈ Icc A B) :
    G L + G x + 914351*tide E ≤ 914355 ∧
    914355 ≤ G H + G u + 914351*tide E := by
  have low : tide L + 3 + 914351*(8861571/100000000) ≤ 914355 := by
    norm_num [tide,L,c,r]
  have high : 914355 ≤ tide H - 6 + 914351*(8861570/100000000) := by
    norm_num [tide,H,c,r]
  unfold G
  constructor
  · linarith only [low,qbase.2,(tail (by norm_num [A,L] : A ≤ L)).2,(tail hx.1).2,
      (gentle (posA.trans hx.1) hx.2).2]
  · linarith only [high,qbase.1,(tail (by norm_num [A,H] : A ≤ H)).1,(tail hu.1).1,
      (gentle (posA.trans hu.1) hu.2).1]
end
end TwinFit
