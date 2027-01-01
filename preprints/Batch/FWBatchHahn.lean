import FWBatchNewton
import Mathlib.LinearAlgebra.Matrix.SemiringInverse
import Mathlib.Data.Real.Sqrt

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 1600000

theorem shape_perp (n : ℕ) (k l : Fin (n+1)) (h : k≠l) :
    ∑ i : Fin (n+1), shape n k.val i.val * shape n l.val i.val = 0 := by
  have hk : shell k.val ≠ shell l.val := by
    unfold shell
    intro he
    have u : ((k.val:ℝ)-l.val)*(k.val+l.val+1:ℝ)=0 := by nlinarith
    have v := (mul_eq_zero.mp u).resolve_right (by positivity)
    apply h
    exact Fin.ext (by exact_mod_cast sub_eq_zero.mp v)
  let q := fun (a i : Fin (n+1)) => shape n a.val i.val
  have e : shell k.val*(∑ i, q k i*q l i) = shell l.val*(∑ i, q k i*q l i) := by
    calc
      _ = ∑ i, ∑ j, angular n i j * q k j * q l i := by
        rw [mul_sum]
        apply sum_congr rfl
        intro i _
        rw [← mul_assoc,← sum_mul,← shape_eigen n k.val (by omega)]
      _ = _ := by
        rw [sum_comm,mul_sum]
        apply sum_congr rfl
        intro j _
        rw [mul_left_comm,← shape_eigen n l.val (by omega),mul_sum]
        apply sum_congr rfl
        intro i _
        rw [angular_symmetric n i j]
        ring
  exact (mul_eq_zero.mp (show (shell k.val-shell l.val)*(∑ i, q k i*q l i)=0 by
    rw [sub_mul,e,sub_self])).resolve_left (sub_ne_zero.mpr hk)

def lengthSq (n l : ℕ) : ℝ :=
  ∑ i : Fin (n+1), (shape n l i.val)^2

theorem lengthSq_pos (n l : ℕ) : 0 < lengthSq n l := by
  apply sum_pos' (fun i _ => sq_nonneg _)
  exact ⟨0,mem_univ _,by simp [shape_zero]⟩

def normal (n : ℕ) (i j : Fin (n+1)) : ℝ :=
  shape n j.val i.val / Real.sqrt (lengthSq n j.val)

theorem group_div {ι : Type} [Fintype ι] (f : ι → ℝ) (d : ℝ) :
    ∑ i, f i / d = (∑ i, f i) / d := by
  simp only [div_eq_mul_inv,sum_mul]

theorem normal_columns (n : ℕ) (k l : Fin (n+1)) :
    ∑ i, normal n i k * normal n i l = point k l := by
  simp only [normal,div_mul_div_comm,group_div,point]
  by_cases h : k=l
  · subst l
    have e := lengthSq_pos n k.val
    rw [Real.mul_self_sqrt e.le,if_pos rfl]
    simp_rw [← sq]
    exact div_self e.ne'
  · rw [shape_perp n k l h,zero_div,if_neg (Ne.symm h)]

theorem normal_rows (n : ℕ) (i j : Fin (n+1)) :
    ∑ k, normal n j k * normal n i k = point i j := by
  let M : Matrix (Fin (n+1)) (Fin (n+1)) ℝ := Matrix.of (normal n)
  have h : Matrix.transpose M * M = 1 := by
    ext k l
    rw [Matrix.mul_apply,Matrix.one_apply]
    simp only [M,Matrix.transpose_apply,Matrix.of_apply]
    rw [normal_columns,point]
    by_cases hkl : k=l
    · simp [hkl]
    · simp [hkl,Ne.symm hkl]
  have e := congrArg (fun A : Matrix (Fin (n+1)) (Fin (n+1)) ℝ => A j i)
    (Matrix.mul_eq_one_comm.mp h)
  simpa only [Matrix.mul_apply,Matrix.one_apply,M,Matrix.of_apply,
    Matrix.transpose_apply,point] using e

def angularSpectrum (n : ℕ) : Spectrum (angular n) where
  eigen j := shell j.val
  val := normal n
  pos := by intro j; unfold shell; positivity
  row := normal_rows n
  col := normal_columns n
  apply := by
    intro i l
    simp only [normal,← mul_div_assoc,group_div]
    rw [shape_eigen n l.val (by omega)]

#print axioms shape_perp
#print axioms lengthSq_pos
#print axioms group_div
#print axioms normal_columns
#print axioms normal_rows

end FWBatch
