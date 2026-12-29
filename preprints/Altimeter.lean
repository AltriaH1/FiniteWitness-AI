import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FunProp

/-! Two exterior readings at radius 2. A source is parameterized by the
inverse-distance coordinate x = 2 / distance in [2/3,2].
The identification of the scalar polynomials with Newtonian observations
and the monopole normalization are the physical inputs, as in the paper. -/

namespace OneStation
noncomputable section
set_option maxHeartbeats 1500000

def force (x : ℝ) : ℝ := (3*x^3 + 4*x)/8
def tide (x : ℝ) : ℝ := (27*x^5 + 8*x^3 + 48*x)/128
def f (v : ℝ) : ℝ := v + 3*v^2/4 + 3*v^3/8
def g (v : ℝ) : ℝ := 2*v/3 + 3*v^2/4 + v^3 + 45*v^4/64 + 27*v^5/128
def drift (v : ℝ) : ℝ := f v - 5/9

theorem expressions (x : ℝ) :
    force x = 4/9 + f (x-2/3) ∧ tide x = 8/27 + g (x-2/3) := by
  constructor <;> simp only [force, tide, f, g] <;> ring

theorem increasing {u t : ℝ} (hu : 0 ≤ u) (h : u < t) : f u < f t := by
  have ht := hu.trans h.le
  have id : f t - f u = (t-u)*(3*t^2 + 3*t*u + 6*t + 3*u^2 + 6*u + 8)/8 := by
    unfold f
    ring
  apply sub_pos.mp
  rw [id]
  have hp : 0 < t-u := sub_pos.mpr h
  positivity

theorem order {u t : ℝ} (hu : 0 ≤ u) (h : u ≤ t) : f u ≤ f t := by
  rcases lt_or_eq_of_le h with h' | h'
  · exact (increasing hu h').le
  · rw [h']

theorem secant {t u : ℝ} (hu : 0 ≤ u) (h : u ≤ t) :
    f t * g u ≤ g t * f u := by
  have ht := hu.trans h
  have hd : 0 ≤ t-u := sub_nonneg.mpr h
  have id : g t * f u - f t * g u = t*u*(t-u)*
      (81*t^3*u^2 + 162*t^3*u + 216*t^3 + 81*t^2*u^3 + 432*t^2*u^2 +
      756*t^2*u + 720*t^2 + 162*t*u^3 + 756*t*u^2 + 1200*t*u +
      768*t + 216*u^3 + 720*u^2 + 768*u + 256)/1024 := by
    unfold f g
    ring
  apply sub_nonneg.mp
  rw [id]
  positivity

theorem balanced :
    ∃ t : ℝ, 0 < t ∧ t ≤ 4/3 ∧ f t + g t = 34/27 ∧
    10215800286/100000000000 < drift t ∧ drift t < 10215800287/100000000000 := by
  let l : ℝ := 4613020454724/10000000000000
  let r : ℝ := 4613020454725/10000000000000
  have hc : Continuous (fun v : ℝ => f v + g v) := by
    unfold f g
    fun_prop
  have hm : (34/27:ℝ) ∈ Set.Icc (f l + g l) (f r + g r) := by
    constructor <;> norm_num [f, g, l, r]
  obtain ⟨t, ⟨hl,hr⟩, ht⟩ := intermediate_value_Icc
    (show l ≤ r by norm_num [l,r]) hc.continuousOn hm
  have lp : 0 < l := by norm_num [l]
  have tp := lp.trans_le hl
  refine ⟨t, tp, hr.trans (by norm_num [r]), ht, ?_, ?_⟩
  · have H := order lp.le hl
    have c : 10215800286/100000000000 < f l - 5/9 := by norm_num [f,l]
    unfold drift
    exact lt_of_lt_of_le c (sub_le_sub H le_rfl)
  · have H := order tp.le hr
    have c : f r - 5/9 < 10215800287/100000000000 := by norm_num [f,r]
    unfold drift
    exact lt_of_le_of_lt (sub_le_sub H le_rfl) c

variable {ι : Type*} [Fintype ι]

def loss (w v : ι → ℝ) (a : ℝ) : ℝ :=
  max |(∑ i, w i * f (v i)) - a*(5/9)| |(∑ i, w i * g (v i)) - a*(19/27)|

def actual (w x : ι → ℝ) (a : ℝ) : ℝ :=
  max |(∑ i, w i * force (x i)) - ((1-a)*(4/9) + a)|
      |(∑ i, w i * tide (x i)) - ((1-a)*(8/27) + a)|

theorem readings (w x : ι → ℝ) (a : ℝ) (hw : ∑ i, w i = 1) :
    actual w x a = loss w (fun i => x i-2/3) a := by
  unfold actual loss
  have hf (i : ι) := (expressions (x i)).1
  have hg (i : ι) := (expressions (x i)).2
  simp only [hf, hg, mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, hw, one_mul]
  congr 1 <;> congr 1 <;> ring

theorem obstruction (w v : ι → ℝ) (a t : ℝ) (ha : 0 < a)
    (ht : 0 < t) (bal : f t + g t = 34/27)
    (hw : ∀ i, a ≤ w i) (hv : ∀ i, 0 ≤ v i) :
    a * drift t ≤ loss w v a := by
  have ft : 0 < f t := by unfold f; positivity
  have gt : 0 < g t := by unfold g; positivity
  by_contra! bad
  unfold loss at bad
  obtain ⟨hf,hg⟩ := max_lt_iff.mp bad
  have tf : ∑ i, w i * f (v i) < a * f t := by
    unfold drift at hf
    linarith only [(abs_lt.mp hf).2]
  have tg : a * g t < ∑ i, w i * g (v i) := by
    unfold drift at hg
    linarith only [(abs_lt.mp hg).1, congrArg (fun z => a*z) bal]
  have pos (i : ι) : 0 ≤ f (v i) := by
    have hi := hv i
    unfold f
    positivity
  have each (i : ι) : v i ≤ t := by
    have he : w i * f (v i) ≤ ∑ j, w j * f (v j) := by
      simpa using Finset.single_le_sum (f := fun j => w j * f (v j))
        (fun j _ => mul_nonneg (ha.le.trans (hw j)) (pos j)) (Finset.mem_univ i)
    by_contra! H
    have lt := mul_lt_mul_of_pos_left (increasing ht.le H) ha
    exact (not_lt.mpr (mul_le_mul_of_nonneg_right (hw i) (pos i))) (he.trans_lt (tf.trans lt))
  have cross : f t * (∑ i, w i * g (v i)) ≤ g t * ∑ i, w i * f (v i) := by
    rw [Finset.mul_sum, Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    rw [mul_left_comm, mul_left_comm (g t)]
    exact mul_le_mul_of_nonneg_left (secant (hv i) (each i)) (ha.le.trans (hw i))
  linarith only [cross, mul_lt_mul_of_pos_left tf gt, mul_lt_mul_of_pos_left tg ft]

theorem sharp [DecidableEq ι] (w : ι → ℝ) (a t : ℝ) (ha : 0 < a)
    (hp : 0 < drift t) (bal : f t + g t = 34/27) (j : ι) (hw : w j = a) :
    loss w (fun i => if i = j then t else 0) a = a * drift t := by
  have s₁ : ∑ i, w i * f (if i = j then t else 0) = a*f t := by
    rw [Finset.sum_eq_single j]
    · simp [hw]
    · intro i _ hi
      simp [hi, f]
    · simp
  have s₂ : ∑ i, w i * g (if i = j then t else 0) = a*g t := by
    rw [Finset.sum_eq_single j]
    · simp [hw]
    · intro i _ hi
      simp [hi, g]
    · simp
  unfold loss
  rw [s₁, s₂, show a*f t-a*(5/9)=a*drift t by unfold drift; ring,
      show a*g t-a*(19/27)= -(a*drift t) by
        unfold drift
        linarith only [congrArg (fun z => a*z) bal]]
  rw [abs_neg, abs_of_pos (mul_pos ha hp), max_self]

theorem exact_minimum :
    ∃ c : ℝ, 10215800286/100000000000 < c ∧ c < 10215800287/100000000000 ∧
    ∀ N : ℕ, 0 < N →
      let a : ℝ := 1/(N:ℝ)
      let w : Fin N → ℝ := fun _ => a
      (∀ x : Fin N → ℝ, (∀ i, x i ∈ Set.Icc (2/3:ℝ) 2) → a*c ≤ actual w x a) ∧
      (∃ x : Fin N → ℝ, (∀ i, x i ∈ Set.Icc (2/3:ℝ) 2) ∧ actual w x a = a*c) := by
  obtain ⟨t, ht, tr, bal, lo, hi⟩ := balanced
  refine ⟨drift t, lo, hi, ?_⟩
  intro N hN a w
  have h : 0 < (N:ℝ) := by positivity
  have ha : 0 < a := by unfold a; positivity
  have hw : ∑ i, w i = 1 := by simp [w, a, ne_of_gt h]
  have hp : 0 < drift t := lt_trans (by norm_num) lo
  constructor
  · intro x hx
    rw [readings w x a hw]
    exact obstruction w _ a t ha ht bal (fun _ => le_rfl)
      (fun i => sub_nonneg.mpr (hx i).1)
  · let j : Fin N := ⟨0,hN⟩
    let v : Fin N → ℝ := fun i => if i = j then t else 0
    refine ⟨fun i => v i+2/3, ?_, ?_⟩
    · intro i
      change 2/3 ≤ v i + 2/3 ∧ v i + 2/3 ≤ 2
      unfold v
      split <;> constructor <;> linarith
    · rw [readings w _ _ hw]
      simp only [add_sub_cancel_right]
      exact sharp w a t ha hp bal j rfl

#print axioms OneStation.exact_minimum
#print axioms OneStation.secant
#print axioms OneStation.balanced
#print axioms OneStation.obstruction
#print axioms OneStation.sharp
#print axioms OneStation.readings

end
end OneStation
