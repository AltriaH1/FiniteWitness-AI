import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

noncomputable section
namespace TwoSkies
set_option maxHeartbeats 1900000
set_option maxRecDepth 3500

/- Second coordinate stores squared tilt. Same observation predicate as Nine. -/
def sees (a b g k : ℝ) (r : ℝ × ℝ) : Prop :=
  ∃ c s : ℝ, c^2+s^2=1 ∧ r.1=a+b*c+g*s ∧ r.2=(k*c)^2

def shared (y : ℝ) : Prop :=
  ∃ t : ℝ, sees 10 (1/10) 1 (3/5) (t,y) ∧
    sees (101/10) (1/5) 2 (3/10) (t,y)

def low (z : ℝ) := 1-25*z^2/9
def high (z : ℝ) := 4-400*z^2/9
def gap (u v z : ℝ) := 1/10+(4*v-u)*z/6
def test (u v z : ℝ) := (low z+gap u v z^2-high z)^2-4*gap u v z^2*low z

theorem pick (H I d : ℝ) (hd : d ≠ 0)
    (h : (H+d^2-I)^2-4*d^2*H=0) :
    ∃ w : ℝ, w^2=H ∧ (w-d)^2=I := by
  refine ⟨(H+d^2-I)/(2*d),?_,?_⟩
  · field_simp
    linear_combination h
  · field_simp
    linear_combination h

theorem intersection (u v z : ℝ)
    (hu : u=1 ∨ u= -1) (hv : v=1 ∨ v= -1) (hz : 23/100 < z)
    (ht : test u v z=0) : shared (z^2) := by
  have hd : gap u v z ≠ 0 := by
    unfold gap
    rcases hu with rfl|rfl <;> rcases hv with rfl|rfl <;> linarith
  obtain ⟨w,hw,hw'⟩ := pick (low z) (high z) (gap u v z) hd ht
  have hu2 : u^2=1 := by rcases hu with rfl|rfl <;> norm_num
  have hv2 : v^2=1 := by rcases hv with rfl|rfl <;> norm_num
  refine ⟨10+u*z/6+w,⟨5*u*z/3,w,?_,?_,?_⟩,⟨10*v*z/3,(w-gap u v z)/2,?_,?_,?_⟩⟩
  · unfold low at hw
    linear_combination hw + (25*z^2/9)*hu2
  · dsimp
    ring
  · dsimp
    linear_combination -z^2*hu2
  · unfold high at hw'
    linear_combination hw'/4 + (100*z^2/9)*hv2
  · dsimp [gap]
    ring
  · dsimp
    linear_combination -z^2*hv2

theorem between (u v a b : ℝ) (hu : u=1 ∨ u= -1) (hv : v=1 ∨ v= -1)
    (ha : 23/100 < a) (hb : a < b)
    (ends : test u v a * test u v b < 0) :
    ∃ y, (a^2 < y ∧ y < b^2) ∧ shared y := by
  have ct : ContinuousOn (test u v) (Set.Icc a b) := by
    apply Continuous.continuousOn
    unfold test low high gap
    fun_prop
  have hvv : ∃ x ∈ Set.Ioo a b, test u v x = 0 := by
    rcases (mul_neg_iff.mp ends) with hp|hm
    · exact intermediate_value_Ioo' hb.le ct (show 0 ∈ Set.Ioo _ _ from ⟨hp.2,hp.1⟩)
    · exact intermediate_value_Ioo hb.le ct (show 0 ∈ Set.Ioo _ _ from ⟨hm.1,hm.2⟩)
  obtain ⟨z,⟨hl,hr⟩,he⟩ := hvv
  exact ⟨z^2,⟨by nlinarith,by nlinarith⟩,intersection u v z hu hv (lt_trans ha hl) he⟩

theorem case0 : ∃ y : ℝ, ((2381/10000 : ℝ)^2 < y ∧ y < (2382/10000 : ℝ)^2) ∧ shared y := by
  exact between (-1) (1) (2381/10000) (2382/10000) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num [test,low,high,gap])

theorem case1 : ∃ y : ℝ, ((2470/10000 : ℝ)^2 < y ∧ y < (2471/10000 : ℝ)^2) ∧ shared y := by
  exact between (1) (1) (2470/10000) (2471/10000) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num [test,low,high,gap])

theorem case2 : ∃ y : ℝ, ((2582/10000 : ℝ)^2 < y ∧ y < (2583/10000 : ℝ)^2) ∧ shared y := by
  exact between (1) (-1) (2582/10000) (2583/10000) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num [test,low,high,gap])

theorem case3 : ∃ y : ℝ, ((2656/10000 : ℝ)^2 < y ∧ y < (2657/10000 : ℝ)^2) ∧ shared y := by
  exact between (-1) (-1) (2656/10000) (2657/10000) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num [test,low,high,gap])

theorem case4 : ∃ y : ℝ, ((2710/10000 : ℝ)^2 < y ∧ y < (2711/10000 : ℝ)^2) ∧ shared y := by
  exact between (-1) (-1) (2710/10000) (2711/10000) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num [test,low,high,gap])

theorem case5 : ∃ y : ℝ, ((2778/10000 : ℝ)^2 < y ∧ y < (2779/10000 : ℝ)^2) ∧ shared y := by
  exact between (1) (-1) (2778/10000) (2779/10000) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num [test,low,high,gap])

theorem case6 : ∃ y : ℝ, ((2843/10000 : ℝ)^2 < y ∧ y < (2844/10000 : ℝ)^2) ∧ shared y := by
  exact between (1) (1) (2843/10000) (2844/10000) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num [test,low,high,gap])

theorem case7 : ∃ y : ℝ, ((2890/10000 : ℝ)^2 < y ∧ y < (2891/10000 : ℝ)^2) ∧ shared y := by
  exact between (-1) (1) (2890/10000) (2891/10000) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num [test,low,high,gap])

theorem eight : ∃ y0 y1 y2 y3 y4 y5 y6 y7 : ℝ,
    0 < y0 ∧ y0 < y1 ∧ y1 < y2 ∧ y2 < y3 ∧ y3 < y4 ∧ y4 < y5 ∧ y5 < y6 ∧ y6 < y7 ∧
    shared y0 ∧ shared y1 ∧ shared y2 ∧ shared y3 ∧ shared y4 ∧ shared y5 ∧ shared y6 ∧ shared y7 := by
  obtain ⟨y0,⟨a0,b0⟩,s0⟩ := case0
  obtain ⟨y1,⟨a1,b1⟩,s1⟩ := case1
  obtain ⟨y2,⟨a2,b2⟩,s2⟩ := case2
  obtain ⟨y3,⟨a3,b3⟩,s3⟩ := case3
  obtain ⟨y4,⟨a4,b4⟩,s4⟩ := case4
  obtain ⟨y5,⟨a5,b5⟩,s5⟩ := case5
  obtain ⟨y6,⟨a6,b6⟩,s6⟩ := case6
  obtain ⟨y7,⟨a7,b7⟩,s7⟩ := case7
  refine ⟨y0,y1,y2,y3,y4,y5,y6,y7,?_,?_,?_,?_,?_,?_,?_,?_,
    s0,s1,s2,s3,s4,s5,s6,s7⟩
  · exact lt_trans (by norm_num) a0
  · exact lt_trans b0 (lt_trans (by norm_num) a1)
  · exact lt_trans b1 (lt_trans (by norm_num) a2)
  · exact lt_trans b2 (lt_trans (by norm_num) a3)
  · exact lt_trans b3 (lt_trans (by norm_num) a4)
  · exact lt_trans b4 (lt_trans (by norm_num) a5)
  · exact lt_trans b5 (lt_trans (by norm_num) a6)
  · exact lt_trans b6 (lt_trans (by norm_num) a7)

theorem distinct :
    ((1/10:ℝ)^2+1^2)/10^2 ≠ ((1/5:ℝ)^2+2^2)/(101/10)^2 ∧
    (10:ℝ)^2-(1/10)^2-1^2 ≠ (101/10:ℝ)^2-(1/5)^2-2^2 := by
  norm_num

end TwoSkies
end
#print axioms TwoSkies.pick
#print axioms TwoSkies.intersection
#print axioms TwoSkies.between
#print axioms TwoSkies.case0
#print axioms TwoSkies.case1
#print axioms TwoSkies.case2
#print axioms TwoSkies.case3
#print axioms TwoSkies.case4
#print axioms TwoSkies.case5
#print axioms TwoSkies.case6
#print axioms TwoSkies.case7
#print axioms TwoSkies.eight
#print axioms TwoSkies.distinct
