import SaddleDesign

/-!
# Values and counterexample to a stationarity converse
-/
open Finset
noncomputable section
namespace DesignGap
set_option maxHeartbeats 1200000

def HasValue (D : Plan) (v : ℝ) : Prop :=
    (∀ t, J t → v ≤ loss D t) ∧ ∃ t, J t ∧ loss D t = v

def Maximin (v : ℝ) : Prop :=
    (∃ D, HasValue D v) ∧ ∀ D, ∃ t, J t ∧ loss D t ≤ v

def Minimax (v : ℝ) : Prop :=
    (∃ t, J t ∧ ∀ x, X x → (r x t)^2 ≤ v) ∧
    ∀ t, J t → ∃ x, X x ∧ v ≤ (r x t)^2

theorem symmValue : HasValue symm (8/9) := by
  refine ⟨lower,1,by unfold J;norm_num,?_⟩
  rw [symmetricFactor]
  norm_num

theorem separated : Maximin (8/9) ∧ Minimax 1 ∧ (8/9:ℝ)<1 := by
  refine ⟨⟨⟨symm,symmValue⟩,upper⟩,⟨⟨0,by unfold J;norm_num,?_⟩,?_⟩,by norm_num⟩
  · intro x _
    rw [uniformZero]
    norm_num
  · intro t ht
    by_cases hn : t=0
    · exact ⟨0,by unfold X;norm_num,by rw [hn, uniformZero];norm_num⟩
    obtain ⟨x,hx,e⟩ := uniformStrict t ht hn
    exact ⟨x,hx,e.le⟩

def point : Plan where
  n := 1
  x := fun _ => -(1/32)
  w := fun _ => 1
  inside := by intro; unfold X; norm_num
  nonneg := by intro;norm_num
  prob := by simp

theorem stationary : score point = 0 := by
  unfold score point
  norm_num [linear]

def Q (t : ℝ) := t^4+2*t^3+2*t^2-12*t-24

theorem factor (t : ℝ) : 48*r (-(1/32)) t = (t-2)*Q t := by
  unfold Q r
  ring

theorem negative (t : ℝ) (ht : J t) : Q t < 0 := by
  obtain ⟨lo,hi⟩ := ht
  unfold Q
  rcases le_total t 0 with h|h
  · have t2 : t^2 ≤ 9/4 := by nlinarith
    have q : 0 ≤ t+2 := by linarith
    have tt : t^3 ≤ 0 := by
      linarith only [mul_nonpos_of_nonpos_of_nonneg h (sq_nonneg t)]
    linarith only [t2,lo,mul_nonpos_of_nonpos_of_nonneg tt q]
  · have t2 : t^2 ≤ (41/20)*t := by
      linarith only [mul_le_mul_of_nonneg_right hi h]
    have t3 : t^3 ≤ (41/20)^2*t := by
      linarith only [mul_le_mul_of_nonneg_right t2 h,t2]
    have t4 : t^4 ≤ (41/20)^3*t := by
      linarith only [mul_le_mul_of_nonneg_right t3 h,t2]
    linarith only [t2,t3,t4,hi]

theorem pointCost (t : ℝ) : loss point t = (r (-(1/32)) t)^2 := by
  unfold loss point
  simp

theorem uniqueFit (t : ℝ) (ht : J t) : loss point t = 0 ↔ t=2 := by
  rw [pointCost]
  constructor
  · intro h
    have q : (t-2)*Q t=0 := by nlinarith [factor t]
    exact sub_eq_zero.mp ((mul_eq_zero.mp q).resolve_right (negative t ht).ne)
  · intro h
    rw [h]
    norm_num [r]

theorem strictFailure : score point = 0 ∧ HasValue point 0 ∧
    (∀ t, J t → loss point t = 0 → t = 2) ∧
    (-(3/2:ℝ)<2 ∧ (2:ℝ)<41/20) ∧ ¬ HasValue point (8/9) := by
  have hj : J 2 := by unfold J;norm_num
  have hq := (uniqueFit 2 hj).mpr rfl
  refine ⟨stationary,⟨?_,2,hj,hq⟩,fun t ht => (uniqueFit t ht).mp,by norm_num,?_⟩
  · intro t _
    rw [pointCost]
    exact sq_nonneg _
  · intro h
    linarith only [h.1 2 hj,hq]

#print axioms symmValue
#print axioms separated
#print axioms stationary
#print axioms factor
#print axioms negative
#print axioms pointCost
#print axioms uniqueFit
#print axioms strictFailure
end DesignGap
