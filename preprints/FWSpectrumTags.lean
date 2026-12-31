import FWSpectrumGas
import FWSpectrumAtoms

/-! Direct deletion recurrence for the tag subgraphs. -/
noncomputable section
namespace Spectrum
open Finset
open scoped Classical
set_option maxHeartbeats 1600000
set_option maxRecDepth 3000

open Site

theorem tag_single (f : Grid) (x k t : ℕ) :
    gas x (edge f) (tags k (t+1)) =
    gas x (edge f) (tags k t) * (1+x) := by
  have hu : u t ∉ tags k t := by simp [tags,mem_image]
  have hz : (tags k t).filter (fun v => ¬ edge f (u t) v) = tags k t := by
    ext v; cases v <;> simp [edge,tags,mem_image]
  rw [tag_u,gas_insert (edge_sym f) (edge_irrefl f) x hu,hz]
  ring

theorem tag_pair (f : Grid) (x k t : ℕ) :
    gas x (edge f) (tags (k+1) t) =
    gas x (edge f) (tags k t) * (1+2*x) := by
  have hd : d k ∉ insert (a k) (tags k t) := by simp [tags,mem_image]
  have ha : a k ∉ tags k t := by simp [tags,mem_image]
  have hz : (insert (a k) (tags k t)).filter (fun v => ¬ edge f (d k) v)
          = tags k t := by
    ext v; cases v <;> simp [edge,tags,mem_image]
    omega
  have hw : (tags k t).filter (fun v => ¬ edge f (a k) v) = tags k t := by
    ext v; cases v <;> simp [edge,tags,mem_image]
    omega
  rw [tag_a,gas_insert (edge_sym f) (edge_irrefl f) x hd,hz,
      gas_insert (edge_sym f) (edge_irrefl f) x ha,hw]
  ring

theorem tag_gas (f : Grid) (x k t : ℕ) :
    gas x (edge f) (tags k t) = (1+2*x)^k * (1+x)^t := by
  induction k with
  | zero =>
    induction t with
    | zero => simp [tags,gas_empty]
    | succ t h => rw [tag_single,h,pow_succ,mul_assoc]
  | succ k h => rw [tag_pair,h,pow_succ]; ring

theorem col_restrict (f : Grid) (k t c : ℕ) (p : ℕ → Bool) (h : c ≤ t) :
    (columns k t c p).filter (fun v => ¬ edge f (col c) v) = tags k c := by
  ext v
  cases v <;> simp [edge,columns,tags,mem_image] <;> omega

theorem row_restrict (f : Grid) (k t i : ℕ) (h : i ≤ k) :
    (board k t i).filter (fun v => ¬ edge f (row i) v) = columns i t t (f i) := by
  ext v
  cases v <;> simp [edge,board,columns,tags,mem_image] <;> omega

#print axioms tag_single
#print axioms tag_pair
#print axioms tag_gas
#print axioms col_restrict
#print axioms row_restrict

end Spectrum
