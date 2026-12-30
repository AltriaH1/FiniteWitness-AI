import SaddleDesign

/-!
# Nonzero weights and unbounded loss of efficiency under a stationary rule
The optimizer is a balanced endpoint design. For every 0<a<1 the
stationary design puts an additional fraction a at the left endpoint.
-/
open Finset
noncomputable section
namespace Tilted
open DesignGap
set_option maxHeartbeats 1800000

def J₀ (t : ℝ) := -(3/2) ≤ t ∧ t ≤ 3/2
def W (a t : ℝ) := 4*t^2+2*a*t/3
def R (a x t : ℝ) := 1-t^2/3+2*x*t/3+W a t*(1-t^2)^2
def unit (a t : ℝ) := ((R a 1 t)^2+(R a (-1) t)^2)/2
def biased (a t : ℝ) := (1-a)*unit a t + a*(R a (-1) t)^2
def value (a : ℝ) := (1-a)*(8/9)

theorem zero (a x : ℝ) : R a x 0 = 1 := by simp [R,W]

theorem upRight {a t : ℝ} (ha : 0 < a) (ht : 0 < t) (hi : t ≤ 3/2) :
    1 < R a 1 t := by
  have w : 0 ≤ W a t := by unfold W;positivity
  unfold R
  linarith only [mul_nonneg w (sq_nonneg (1-t^2)),
    mul_pos ht (show 0<2-t by linarith)]

theorem upLeft {a t : ℝ} (ha : a < 1) (ht : t < 0) (lo : -(3/2) ≤ t) :
    1 < R a (-1) t := by
  unfold R
  have e : 0 < (-t)*(2+t) := mul_pos (neg_pos.mpr ht) (by linarith)
  by_cases h : 0 ≤ W a t
  · linarith only [e,mul_nonneg h (sq_nonneg (1-t^2))]
  have hw := lt_of_not_ge h
  unfold W at hw
  have l : -(1/6) < t := by
    by_contra! k
    linarith only [hw,mul_nonneg (neg_nonneg.mpr ht.le)
      (show 0 ≤ -t-1/6 by linarith),mul_lt_mul_of_neg_right ha ht]
  have b : t^2 < 1/2 := by nlinarith
  have u : (1-t^2)^2 ≤ 1 := by nlinarith [mul_nonneg (sq_nonneg t) (show 0 ≤ 2-t^2 by linarith)]
  have f : (1/4:ℝ) ≤ (1-t^2)^2 := by nlinarith
  unfold W
  linarith only [mul_le_mul_of_nonneg_left f (sq_nonneg t),
    mul_le_mul_of_nonpos_left u ht.le,sq_nonneg t,
    mul_neg_of_neg_of_pos (sub_neg.mpr (mul_lt_mul_of_neg_right ha ht))
      (show 0 < (1-t^2)^2 by linarith)]

theorem strict {a t : ℝ} (ha : 0 < a) (hb : a < 1) (ht : J₀ t) (hn : t ≠ 0) :
    ∃ x, X x ∧ 1 < (R a x t)^2 := by
  rcases lt_or_gt_of_ne hn with h|h
  · exact ⟨-1,by unfold X;norm_num,by nlinarith [upLeft hb h ht.1]⟩
  · exact ⟨1,by unfold X;norm_num,by nlinarith [upRight ha h ht.2]⟩

theorem profile {a t : ℝ} (ha : 0 < a) (hb : a < 1) (ht : J₀ t) :
    8/9+(1-t^2)^2*(1/18) ≤ unit a t := by
  have w : -(1/36:ℝ) ≤ W a t := by
    unfold W
    nlinarith only [sq_nonneg (2*t+a/6),mul_nonneg ha.le (sub_nonneg.mpr hb.le),hb]
  have e : 0 ≤ 1-t^2/3 := by
    obtain ⟨x,y⟩ := ht
    nlinarith
  have b : 1/18 ≤ 1/9+2*W a t*(1-t^2/3)+(W a t)^2*(1-t^2)^2 := by
    linarith only [mul_le_mul_of_nonneg_right w e,sq_nonneg t,
      mul_nonneg (sq_nonneg (W a t)) (sq_nonneg (1-t^2))]
  unfold unit R
  linarith only [mul_le_mul_of_nonneg_left b (sq_nonneg (1-t^2))]

theorem upper (a : ℝ) (D : Plan) :
    ∃ t, J₀ t ∧ ∑ i,D.w i*(R a (D.x i) t)^2 ≤ (8/9:ℝ) := by
  have e (x : ℝ) (hx : X x) :
      (R a x 1)^2+(R a x (-1))^2 ≤ 16/9 := by
    have p := opposed x hx
    norm_num [R,W,DesignGap.r] at *
    exact p
  have u : (∑ i,D.w i*(R a (D.x i) 1)^2)+(∑ i,D.w i*(R a (D.x i) (-1))^2) ≤
      ∑ i,D.w i*(16/9:ℝ) := by
    rw [← sum_add_distrib]
    apply sum_le_sum
    intro i _
    rw [← mul_add]
    exact mul_le_mul_of_nonneg_left (e _ (D.inside i)) (D.nonneg i)
  rw [← sum_mul,D.prob,one_mul] at u
  by_cases h : ∑ i,D.w i*(R a (D.x i) 1)^2 ≤ (8/9:ℝ)
  · exact ⟨1,by unfold J₀;norm_num,h⟩
  exact ⟨-1,by unfold J₀;norm_num,by linarith only [h,u]⟩

theorem balancedValue (a : ℝ) : unit a 1 = 8/9 := by norm_num [unit,R,W]

theorem equalityAtOne (a : ℝ) : biased a 1 = value a := by
  unfold biased value
  rw [balancedValue]
  norm_num [R,W]

theorem unique {a t : ℝ} (ha : 0 < a) (hb : a < 1) (ht : J₀ t) (hne : t ≠ 1) :
    value a < biased a t := by
  unfold biased value
  by_cases l : t = -1
  · subst t
    norm_num [R,W,unit]
    linarith
  have g : 8/9 < unit a t := by
    have b : 0 < (1-t^2)^2 := sq_pos_of_ne_zero (by
      intro k
      have m : (t-1)*(t+1)=0 := by linarith
      rcases mul_eq_zero.mp m with h|h
      · exact hne (by linarith)
      · exact l (by linarith))
    linarith only [profile ha hb ht,b]
  exact lt_add_of_lt_of_nonneg (mul_lt_mul_of_pos_left g (sub_pos.mpr hb))
    (mul_nonneg ha.le (sq_nonneg _))

theorem weights (a t : ℝ) :
    biased a t = (1+a)/2*(R a (-1) t)^2+(1-a)/2*(R a 1 t)^2 := by
  unfold biased unit
  ring

#print axioms zero
#print axioms upRight
#print axioms upLeft
#print axioms strict
#print axioms profile
#print axioms upper
#print axioms balancedValue
#print axioms equalityAtOne
#print axioms unique
#print axioms weights
end Tilted
