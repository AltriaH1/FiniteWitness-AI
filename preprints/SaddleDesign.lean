import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Algebra.BigOperators.Fin

/-!
# A nonlinear, nested discrimination problem

The design and parameter spaces are intervals. t is the sole fitted
parameter. The fixed target is 0, the competitor is r, the ambient
two-parameter model is r+s. Designs may have any finite support.
-/
open Finset
noncomputable section
namespace DesignGap
set_option maxHeartbeats 1500000

def X (x : ℝ) := -1 ≤ x ∧ x ≤ 1
def J (t : ℝ) := -(3/2) ≤ t ∧ t ≤ 41/20
def r (x t : ℝ) := 1-t^2/3+2*x*t/3+t*(t^2-1)^2/48
def full (x t s : ℝ) := r x t + s
def linear (x : ℝ) := 2*x/3 + 1/48

theorem nested (x : ℝ) : full x 0 (-1) = 0 ∧ ∀ t, full x t 0 = r x t := by
  simp [full,r]

theorem ident {a b s t : ℝ} (h : ∀ x, X x → full x a s = full x b t) :
    a=b ∧ s=t := by
  have l := h (-1) (by unfold X; norm_num)
  have u := h 1 (by unfold X; norm_num)
  unfold full r at l u
  have e : a=b := by linarith only [l,u]
  subst b
  exact ⟨rfl, by linarith only [l]⟩

theorem coefficient (x t : ℝ) :
    r x t = 1 + linear x*t + t^2*(-1/3 - t/24 + t^3/48) := by
  unfold linear r
  ring

theorem uniformZero (x : ℝ) : r x 0 = 1 := by
  simp [r]

theorem uniformStrict (t : ℝ) (ht : J t) (hn : t ≠ 0) :
    ∃ x, X x ∧ 1 < (r x t)^2 := by
  obtain ⟨lo,hi⟩ := ht
  rcases lt_or_gt_of_ne hn with h|h
  · refine ⟨-1,by unfold X; norm_num,?_⟩
    have t2 : t^2 ≤ 9/4 := by nlinarith
    have b : (t^2-1)^2 ≤ 25/16 := by
      nlinarith [mul_nonneg (show 0 ≤ 9/4-t^2 by linarith) (show 0 ≤ t^2+1/4 by positivity)]
    have g : 1 < r (-1) t := by
      unfold r
      linarith only [mul_le_mul_of_nonpos_left b h.le,
        mul_nonpos_of_nonpos_of_nonneg h.le (sub_nonneg.mpr lo),h]
    nlinarith
  · refine ⟨1,by unfold X;norm_num,?_⟩
    have g : 1 < r 1 t := by
      unfold r
      have p := mul_nonneg h.le (sq_nonneg (t^2-1))
      by_cases k : t < 2
      · linarith only [p,mul_pos h (sub_pos.mpr k)]
      have z : 3 ≤ t^2-1 := by nlinarith
      have b : 9 ≤ (t^2-1)^2 := by nlinarith [sq_nonneg (t^2-1-3)]
      linarith only [mul_le_mul_of_nonneg_left b h.le,
        mul_nonneg h.le (sub_nonneg.mpr hi),h]
    nlinarith

structure Plan where
  n : ℕ
  x : Fin n → ℝ
  w : Fin n → ℝ
  inside : ∀ i, X (x i)
  nonneg : ∀ i, 0 ≤ w i
  prob : ∑ i, w i = 1

def loss (D : Plan) (t : ℝ) := ∑ i, D.w i * (r (D.x i) t)^2
def score (D : Plan) := ∑ i, D.w i * (-(r (D.x i) 0)) * linear (D.x i)

theorem opposed (x : ℝ) (hx : X x) :
    (r x 1)^2+(r x (-1))^2 ≤ 16/9 := by
  unfold r
  obtain ⟨l,u⟩ := hx
  nlinarith [mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]

theorem twoFits (D : Plan) : loss D 1 + loss D (-1) ≤ 16/9 := by
  unfold loss
  rw [← sum_add_distrib]
  calc
    _ ≤ ∑ i, D.w i * (16/9) := by
      apply sum_le_sum
      intro i _
      rw [← mul_add]
      exact mul_le_mul_of_nonneg_left (opposed _ (D.inside i)) (D.nonneg i)
    _ = 16/9 := by rw [← sum_mul,D.prob,one_mul]

theorem upper (D : Plan) : ∃ t, J t ∧ loss D t ≤ 8/9 := by
  rcases le_or_gt (loss D 1) (8/9) with e|e
  · exact ⟨1,by unfold J;norm_num,e⟩
  · exact ⟨-1,by unfold J;norm_num,by linarith [twoFits D]⟩

def symm : Plan where
  n := 2
  x := ![-1,1]
  w := fun _ => 1/2
  inside := by
    intro i
    refine Fin.cases ?_ (fun j => ?_) i
    · norm_num [X]
    · norm_num [X,Subsingleton.elim j 0]
  nonneg := by intro; norm_num
  prob := by norm_num [Fin.sum_univ_two]

theorem symmetricFactor (t : ℝ) :
    loss symm t = 8/9+(t^2-1)^2*(1/9+t*(1-t^2/3)/24+(t*(t^2-1)/48)^2) := by
  simp [loss,symm,Fin.sum_univ_two,r]
  ring

theorem lower (t : ℝ) (ht : J t) : 8/9 ≤ loss symm t := by
  obtain ⟨lo,hi⟩ := ht
  have a : t^2 ≤ 9/2 := by nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)]
  have h1 : -(1:ℝ) ≤ 1-t^2/3 := by linarith
  have h2 : 1-t^2/3 ≤ 1 := by nlinarith
  have h3 : -(41/20:ℝ) ≤ t*(1-t^2/3) := by
    rcases le_total 0 t with h|h
    · linarith only [mul_le_mul_of_nonneg_left h1 h,hi]
    · linarith only [mul_le_mul_of_nonpos_left h2 h,lo]
  rw [symmetricFactor]
  exact le_add_of_nonneg_right (mul_nonneg (sq_nonneg _)
    (by linarith only [h3,sq_nonneg (t*(t^2-1)/48)]))

theorem nonzeroScore : score symm = -1/48 := by
  unfold score symm
  simp only [Fin.sum_univ_two]
  norm_num [r,linear]

#print axioms nested
#print axioms ident
#print axioms coefficient
#print axioms uniformZero
#print axioms uniformStrict
#print axioms opposed
#print axioms twoFits
#print axioms upper
#print axioms symmetricFactor
#print axioms lower
#print axioms nonzeroScore
end DesignGap
