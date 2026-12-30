import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! Integer form of the quotient test. At degree n-1+k, for odd
k in range, the coefficient is large - small - term. -/
noncomputable section
namespace Depth
set_option maxHeartbeats 1800000

def large (n b k : ℕ) := Nat.choose (n+b+k-2) (b-1)
def small (b k : ℕ) := Nat.choose (b+k-1) (b-1)
def term (n b k : ℕ) := Nat.choose (n-b) k
def ratio (n b k : ℕ) : ℝ := (term n b k : ℝ) / large n b k

def Pass (n b : ℕ) : Prop :=
  0 < b ∧ ∀ k : ℕ, k ≤ n-b → k%2=1 → small b k + term n b k ≤ large n b k

theorem large_pos {n : ℕ} (hn : 2 ≤ n) (b k : ℕ) : 0 < large n b k :=
  Nat.choose_pos (by omega)

theorem pass_step {n b : ℕ} (hn : 2 ≤ n) (hb : Pass n b) : Pass n (b+1) := by
  obtain ⟨h,hb⟩ := hb
  refine ⟨by omega, ?_⟩
  intro k hk ho
  specialize hb k (by omega) ho
  unfold large term small at *
  have hc := Nat.choose_le_choose k (by omega : n-(b+1) ≤ n-b)
  have hd := Nat.choose_le_choose b (by omega : b+k-1 ≤ n+b+k-2)
  obtain ⟨r,rfl⟩ := Nat.exists_eq_succ_of_ne_zero h.ne'
  rw [show n+(r+1+1)+k-2=(n+(r+1)+k-2)+1 by omega,
      show r+1+1+k-1=(r+1+k-1)+1 by omega]
  simp only [Nat.add_sub_cancel, Nat.choose_succ_succ] at *
  simp only [Nat.succ_eq_add_one] at hb hd hc ⊢
  rw [show r+1-1=r by omega] at hb
  omega

theorem pass_mono {n b a : ℕ} (hn : 2 ≤ n) (hb : Pass n b) (ha : b ≤ a) :
    Pass n a := by
  induction a, ha using Nat.le_induction with
  | base => exact hb
  | succ a _ ih => exact pass_step hn ih

theorem choose_double {a d : ℕ} (h : 2*a ≤ d) (r : ℕ) :
    2^r * a.choose r ≤ d.choose r := by
  induction r with
  | zero => simp
  | succ r ih =>
    apply Nat.le_of_mul_le_mul_right _ (Nat.succ_pos r)
    rw [mul_assoc, Nat.choose_succ_right_eq, Nat.choose_succ_right_eq, pow_succ]
    have he := Nat.mul_le_mul ih (show 2*(a-r) ≤ d-r by omega)
    calc
      _ = (2^r*a.choose r)*(2*(a-r)) := by ring
      _ ≤ _ := he

theorem add_small {n b k : ℕ} (hn : 2 ≤ n) (hb : 5 ≤ b) (hk : k ≤ n-b)
    (hbn : b ≤ n) (h : ratio n b k < 12/13) :
    small b k + term n b k ≤ large n b k := by
  have he := choose_double (by omega : 2*(b+k-1) ≤ n+b+k-2) (b-1)
  have hp : 16 ≤ 2^(b-1) := by
    apply le_trans (by decide : 16 ≤ (2:ℕ)^4)
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have hd : 16 * small b k ≤ large n b k :=
    (Nat.mul_le_mul_right _ hp).trans he
  have hf : 0 < (large n b k : ℝ) := by exact_mod_cast large_pos hn b k
  unfold ratio at h
  rw [div_lt_iff₀ hf] at h
  have hd' : 16 * (small b k : ℝ) ≤ large n b k := by exact_mod_cast hd
  have hg : (small b k : ℝ) + term n b k ≤ large n b k := by linarith
  exact_mod_cast hg

#print axioms large_pos
#print axioms pass_step
#print axioms pass_mono
#print axioms choose_double
#print axioms add_small
end Depth
