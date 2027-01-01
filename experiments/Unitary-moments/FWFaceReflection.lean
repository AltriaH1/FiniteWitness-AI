import Mathlib.Data.Real.Star
import Mathlib.Algebra.Star.BigOperators
import Mathlib.Data.Complex.Basic
import Mathlib.Algebra.Star.Module
import Mathlib.Algebra.Algebra.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Module
import Mathlib.LinearAlgebra.Matrix.ToLin
import Mathlib.Data.Matrix.ConjTranspose
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

noncomputable section
namespace FWFace
open Finset
set_option maxHeartbeats 1100000
variable {A ι : Type} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A]
    [Fintype ι]


/-- Data for the normalized matrix units and their distinguished vector. -/
structure Row (ι A : Type) [Fintype ι] [Ring A] [StarRing A] [Algebra ℂ A]
    [StarModule ℂ A] where
  B : ι → A
  v : ι → ℂ
  c : ℂ
  vr : ∀ i, star (v i) = v i
  cr : star c = c
  cp : 1+c ≠ 0
  tp : 1+2*c ≠ 0
  kp : (Fintype.card ι:ℂ)*c^2 = 1
  norm : ∑ i, v i * v i = 1
  middle : ∑ i, v i • B i = c • (1:A)
  left : ∑ i, star (B i) * B i = 1
  right : ∑ i, B i * star (B i) = 1
  full : ∀ x : A, ∃ a : ι → ℂ, ∑ i, a i • B i = x

variable (r : Row ι A)

def Row.F (i : ι) := r.B i + r.v i • (1:A)

theorem Row.middle_star : ∑ i, r.v i • star (r.B i) = r.c • (1:A) := by
  have e := congrArg star r.middle
  simpa only [star_sum,star_smul,r.vr,r.cr,star_one] using e

theorem Row.new_middle : ∑ i, r.v i • r.F i = (1+r.c) • (1:A) := by
  unfold Row.F
  simp only [smul_add,smul_smul,sum_add_distrib,← sum_smul,r.norm,r.middle]
  rw [add_smul,add_comm]

theorem Row.new_left : ∑ i, star (r.F i)*r.F i = (2*(1+r.c)) • (1:A) := by
  unfold Row.F
  simp only [star_add,star_smul,r.vr,star_one,mul_add,add_mul,smul_mul_assoc,
    mul_smul_comm,one_mul,mul_one,smul_add,smul_smul,sum_add_distrib,← sum_smul,r.norm,
    r.middle,r.middle_star,r.left]
  rw [show (2:ℂ)+2*r.c = (1+r.c)+(r.c+1) by ring]
  simp only [add_smul,one_smul]

theorem Row.new_right : ∑ i, r.F i * star (r.F i) = (2*(1+r.c)) • (1:A) := by
  unfold Row.F
  simp only [star_add,star_smul,r.vr,star_one,mul_add,add_mul,smul_mul_assoc,
    mul_smul_comm,one_mul,mul_one,smul_add,smul_smul,sum_add_distrib,← sum_smul,r.norm,
    r.middle,r.middle_star,r.right]
  rw [show (2:ℂ)+2*r.c = (1+r.c)+(r.c+1) by ring]
  simp only [add_smul,one_smul]

theorem Row.new_full (x : A) : ∃ a : ι → ℂ, ∑ i, a i • r.F i = x := by
  obtain ⟨a,e⟩ := r.full x
  let z := ∑ i, a i*r.v i
  let y := z/(1+r.c)
  refine ⟨fun i => a i-y*r.v i,?_⟩
  simp only [sub_smul,sum_sub_distrib,mul_smul,← smul_sum,r.new_middle]
  have q : ∑ i, a i • r.F i = x+z • (1:A) := by
    simp only [Row.F,smul_add,smul_smul,sum_add_distrib,e,← sum_smul,z]
  rw [q,smul_smul,show y*(1+r.c)=z from div_mul_cancel₀ _ r.cp,add_sub_cancel_right]

variable [DecidableEq ι]

def Row.U (i j : ι) : A :=
  (if i=j then 1 else 0) - (1+r.c)⁻¹ • (star (r.F i)*r.F j)

theorem Row.read (i : ι) : ∑ j, r.v j • r.U i j = -star (r.B i) := by
  have h (j : ι) : r.v j • ((1+r.c)⁻¹ • (star (r.F i)*r.F j)) =
      (1+r.c)⁻¹ • (star (r.F i)*(r.v j • r.F j)) := by
    rw [mul_smul_comm,smul_comm]
  simp only [Row.U,smul_sub,h,sum_sub_distrib,← smul_sum,← mul_sum,r.new_middle]
  simp only [smul_ite,smul_zero,Fintype.sum_ite_eq,mul_smul_comm,mul_one,
    inv_smul_smul₀ r.cp,Row.F,star_add,star_smul,r.vr,star_one]
  abel

theorem Row.mirror (i j : ι) : star (r.U j i)=r.U i j := by
  unfold Row.U
  simp only [star_sub,star_smul,star_inv₀,star_add,star_one,r.cr,star_mul,star_star]
  by_cases e : i=j
  · subst j; simp
  · simp [e,Ne.symm e]

#print axioms Row.middle_star
#print axioms Row.new_middle
#print axioms Row.new_left
#print axioms Row.new_right
#print axioms Row.new_full
#print axioms Row.read
#print axioms Row.mirror

end FWFace
