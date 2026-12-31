import FWSpectrumTags

/-! The full partition sum. Only the final term depends on the bits. -/
noncomputable section
namespace Spectrum
open Finset
open scoped Classical
set_option maxHeartbeats 1600000
set_option maxRecDepth 3000

open Site

theorem column_gas (f : Grid) (x k t c : ℕ) (p : ℕ → Bool) (h : c ≤ t) :
    gas x (edge f) (columns k t c p) =
      (1+2*x)^k * (1+x)^t + x * (1+2*x)^k * line x c p := by
  induction c with
  | zero => simp [columns,tag_gas,line]
  | succ c ih =>
    have hh : c ≤ t := by omega
    have hi : col c ∉ columns k t c p := by simp [columns,tags,mem_image]
    rw [add_column,show line x (c+1) p = line x c p + bit (p c)*(1+x)^c by
      simp only [line,sum_range_succ]]
    split
    next hy =>
        rw [gas_insert (edge_sym f) (edge_irrefl f) x hi,col_restrict f k t c p hh,
          tag_gas,ih hh,bit,if_pos hy]
        ring
    next hn =>
        rw [ih hh,bit,if_neg hn]
        ring

def common (x k t r : ℕ) : ℕ :=
  (1+2*x)^k * (1+x)^t + x * (1+2*x)^k * line x t (fun _ => true) +
  x * (1+x)^t * ∑ i ∈ range r, (1+2*x)^i

theorem expansion (f : Grid) (x k t r : ℕ) (h : r ≤ k) :
    gas x (edge f) (board k t r) = common x k t r + x^2 * table x r t f := by
  induction r with
  | zero =>
    have he : board k t 0 = columns k t t (fun _ => true) := by simp [board]
    rw [he,column_gas f x k t t _ (le_refl t)]
    simp [common,table]
  | succ r ih =>
    have hr : row r ∉ board k t r := by simp [board,columns,tags,mem_image]
    have hh : r ≤ k := by omega
    rw [add_row,gas_insert (edge_sym f) (edge_irrefl f) x hr,ih hh,
        row_restrict f k t r hh,column_gas f x r t t _ (le_refl t)]
    simp only [table,common,sum_range_succ]
    ring

theorem separate {f g : Grid} {k t x : ℕ} (hx : 2^t ≤ x)
    (he : gas x (edge f) (board k t k) = gas x (edge g) (board k t k)) :
    ∀ i < k, ∀ j < t, f i j = g i j := by
  rw [expansion f x k t k (le_refl k),expansion g x k t k (le_refl k)] at he
  have hp := lt_of_lt_of_le (by exact pow_pos (by decide : (0:ℕ)<2) t) hx
  exact table_unique hx (Nat.mul_left_cancel (pow_pos hp 2) (Nat.add_left_cancel he))

#print axioms column_gas
#print axioms expansion
#print axioms separate

end Spectrum
