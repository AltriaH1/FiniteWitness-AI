import FWSpinOrthogonal

noncomputable section
namespace FWSpin

open Finset

def u (l : ℕ) (i : Idx l) : ℝ := Real.sqrt (q l i.val)
def rev (l : ℕ) (i : Idx l) : Idx l := ⟨l-i.val, by omega⟩
def back (l : ℕ) (i : Idx l) : Idx l := ⟨l-(i.val-1), by omega⟩
def up (l : ℕ) (i : Idx l) : ℝ := (2*i.val+1) * u l i / u l (rev l i)
def dn (l : ℕ) (i : Idx l) : ℝ := 2*i.val * u l i / u l (back l i)

theorem u_pos (l : ℕ) (i : Idx l) : 0 < u l i := Real.sqrt_pos.mpr (q_pos _ _)

theorem u_sq (l : ℕ) (i : Idx l) : u l i ^ 2 = q l i.val :=
  Real.sq_sqrt (q_pos _ _).le

theorem U_root (l : ℕ) (i : Idx l) : act (U l) (u l) i = u l i := by
  have hi := Nat.le_of_lt_succ i.isLt
  have he :
      ∑ k ∈ range (l+1), kernel l i.val k * Real.sqrt (q l k) =
      u l i * F l i.val := by
    rw [← mirror l (fun k => kernel l i.val k * Real.sqrt (q l k)), F, mul_sum]
    apply sum_congr rfl
    intro k hk
    have hkl := Nat.le_of_lt_succ (mem_range.mp hk)
    have hq : Real.sqrt (q l (l-k))^2 = μ l k := by
      rw [Real.sq_sqrt (q_pos _ _).le, q, Nat.sub_sub_self hkl, μ]
    rw [kernel, Nat.sub_sub_self hkl, ← hq, u]
    ring
  rw [F_one hi, mul_one, ← Fin.sum_univ_eq_sum_range
    (fun k => kernel l i.val k * Real.sqrt (q l k)) (l+1)] at he
  exact he

theorem up_value (l : ℕ) (i : Idx l) :
    up l i = Real.sqrt ((2*i.val+1) * (2*((l-i.val:ℕ):ℝ)+1)) := by
  have hu := u_pos l i
  have hv := u_pos l (rev l i)
  have hpos : 0 ≤ up l i := by unfold up; positivity
  rw [← Real.sqrt_sq hpos]
  congr 1
  rw [up, div_pow, mul_pow, u_sq, u_sq, rev, q, q]
  change (2*(i.val:ℝ)+1)^2 * (B i.val * C (l-i.val)) /
    (B (l-i.val) * C (l-(l-i.val))) = _
  rw [Nat.sub_sub_self (Nat.le_of_lt_succ i.isLt), C, C]
  have hb := B_pos i.val
  have hc := B_pos (l-i.val)
  field_simp
  ring

theorem dn_value (l : ℕ) (i : Idx l) :
    dn l i = Real.sqrt ((2*i.val) * (2*((l-i.val:ℕ):ℝ)+2)) := by
  by_cases h : i.val = 0
  · simp [dn,h]
  have hu := u_pos l i
  have hv := u_pos l (back l i)
  have hpos : 0 ≤ dn l i := by unfold dn; positivity
  rw [← Real.sqrt_sq hpos]
  congr 1
  rw [dn, div_pow, mul_pow, u_sq, u_sq, back, q, q]
  have hi := i.isLt
  change (2*(i.val:ℝ))^2 * (B i.val * C (l-i.val)) /
    (B (l-(i.val-1)) * C (l-(l-(i.val-1)))) = _
  rw [show l-(l-(i.val-1)) = i.val-1 by omega,
    show l-(i.val-1) = l-i.val+1 by omega,
    ← bc_succ (l-i.val), ← bc_succ (i.val-1),
    Nat.sub_add_cancel (show 1 ≤ i.val by omega), Nat.cast_sub (show 1 ≤ i.val by omega),
    Nat.cast_one, show 2*((i.val:ℝ)-1)+2=2*(i.val:ℝ) by ring]
  have hb := B_pos i.val
  have hc := B_pos (l-i.val+1)
  have ht : 0 < i.val := by omega
  field_simp
  ring

#print axioms u_pos
#print axioms u_sq
#print axioms U_root
#print axioms up_value
#print axioms dn_value

end FWSpin
