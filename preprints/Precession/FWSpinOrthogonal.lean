import FWSpinKernel
import FWSpinContract

noncomputable section
namespace FWSpin

open Finset

abbrev Idx (l : ℕ) := Fin (l+1)
def U (l : ℕ) (i k : Idx l) : ℝ := kernel l i.val k.val

theorem U_sym {l : ℕ} (i j : Idx l) : U l i j = U l j i :=
  kernel_sym (Nat.le_of_lt_succ i.isLt) (Nat.le_of_lt_succ j.isLt)

theorem U_orth {l : ℕ} (i j : Idx l) :
    ∑ k, U l i k * U l j k = if i = j then 1 else 0 := by
  have ht := kernel_orth (Nat.le_of_lt_succ i.isLt) (Nat.le_of_lt_succ j.isLt)
  rw [← Fin.sum_univ_eq_sum_range (fun k => kernel l i.val k * kernel l j.val k) (l+1)] at ht
  simpa only [U, Fin.val_inj] using ht

theorem U_row {l : ℕ} (i : Idx l) : energy (U l i) = 1 := by
  simpa only [energy, sq, if_pos rfl] using U_orth i i

theorem U_apply (l : ℕ) (x : Idx l → ℝ) (i : Idx l) :
    act (U l) (act (U l) x) i = x i := by
  unfold act
  simp_rw [mul_sum, ← mul_assoc]
  rw [sum_comm]
  have ht : ∀ k, ∑ j, U l i j * U l j k = if i = k then 1 else 0 := by
    intro k
    apply Eq.trans _ (U_orth i k)
    exact sum_congr rfl fun j _ => by rw [U_sym j k]
  simp_rw [← sum_mul, ht]
  simp [ite_mul]

theorem U_adjoint (l : ℕ) (x y : Idx l → ℝ) :
    ∑ i, y i * act (U l) x i = ∑ j, x j * act (U l) y j := by
  unfold act
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun j _ => sum_congr rfl fun i _ => ?_
  rw [U_sym i j]
  ring

theorem U_energy (l : ℕ) (x : Idx l → ℝ) : energy (act (U l) x) = energy x := by
  simpa only [energy, sq, U_apply] using U_adjoint l x (act (U l) x)

theorem U_contract (l : ℕ) : Contractive (U l) :=
  ⟨fun x => (U_energy l x).le, fun i => (U_row i).le⟩

theorem U_corner (l : ℕ) : U l 0 0 = B l := kernel_zero l

#print axioms U_sym
#print axioms U_orth
#print axioms U_row
#print axioms U_apply
#print axioms U_adjoint
#print axioms U_energy
#print axioms U_contract
#print axioms U_corner

end FWSpin
