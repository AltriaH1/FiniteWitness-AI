import DepthGlobal
import DepthFinite

/-!
The final diagonal conjecture in coefficient form. For d+b=2n-1,
Pass n b states exactly the remaining potentially negative coefficients
of (1-X)^(-b) (1-X^(n-1)(1-(1-X)^n)) are nonnegative. The
Hilbert-series interpretation uses Uliczka's external theorem.
-/
noncomputable section
namespace Depth
open Set
set_option maxHeartbeats 2200000

def available (n : ℕ) : Set ℕ :=
  {d | ∃ b : ℕ, d+b = 2*n-1 ∧ Pass n b}

theorem bracket {t c : ℝ} (hr : Root t c) (n : ℕ) (hn : 2 ≤ n) :
    ¬Pass n (⌈c*n⌉₊-1) ∧ Pass n (⌈c*n⌉₊+1) := by
  by_cases hl : n < 64
  · exact small_cases hn hl hr.cmin hr.cmax
  have h : 64 ≤ n := by omega
  have hp : 0 < c := by linarith [hr.cmin]
  have hq : 0 < c*n := mul_pos hp (by exact_mod_cast (by omega : 0 < n))
  have he := Nat.le_ceil (c*n)
  have hu := Nat.ceil_lt_add_one hq.le
  have hb := Nat.ceil_pos.mpr hq
  constructor
  · apply odd_below hr h
    all_goals rw [Nat.cast_sub hb, Nat.cast_one]; linarith
  · apply all_above hr h
    all_goals rw [Nat.cast_add, Nat.cast_one]; linarith

theorem rounded {t c : ℝ} (hr : Root t c) (n : ℕ) (hn : 2 ≤ n) :
    ⌈c*n⌉₊ ≤ n ∧ ⌊(2-c)*n⌋₊ = 2*n-⌈c*n⌉₊ := by
  have hp : 0 < c := by linarith [hr.cmin]
  have hq : c < 1 := by linarith [hr.cmax]
  have h0 : 0 < (n:ℝ) := by exact_mod_cast (by omega : 0 < n)
  have h : ⌈c*n⌉₊ ≤ n :=
    Nat.ceil_le.mpr (by linarith [mul_le_mul_of_nonneg_right hq.le h0.le])
  have he := Nat.le_ceil (c*n)
  have hu := Nat.ceil_lt_add_one (mul_pos hp h0).le
  refine ⟨h, (Nat.floor_eq_iff (mul_nonneg (by linarith) h0.le)).mpr ?_⟩
  rw [Nat.cast_sub (by omega), Nat.cast_mul, Nat.cast_ofNat]
  constructor <;> linarith

theorem greatest_test {n b : ℕ} (hn : 2 ≤ n) (hb : b ≤ 2*n-1)
    (hp : Pass n b) (hf : ¬Pass n (b-1)) :
    IsGreatest (available n) (2*n-1-b) := by
  refine ⟨⟨b,by omega,hp⟩, ?_⟩
  rintro i ⟨a,ha,he⟩
  by_contra! h
  exact hf (pass_mono hn he (by omega))

theorem diagonal {t c : ℝ} (hr : Root t c) (n : ℕ) (hn : 2 ≤ n) :
    ∃ d : ℕ, IsGreatest (available n) d ∧
      (d+1 = ⌊(2-c)*n⌋₊ ∨ d+2 = ⌊(2-c)*n⌋₊) := by
  obtain ⟨hfail,hpass⟩ := bracket hr n hn
  obtain ⟨hle,he⟩ := rounded hr n hn
  by_cases h : Pass n ⌈c*n⌉₊
  · exact ⟨_, greatest_test hn (by omega) h hfail, Or.inl (by omega)⟩
  · have hh : ¬Pass n (⌈c*n⌉₊+1-1) := by rwa [Nat.add_sub_cancel]
    exact ⟨_, greatest_test hn (by omega) hpass hh, Or.inr (by omega)⟩

theorem conjecture34_quotient :
    ∃ α : ℝ, 1817/1000 < α ∧ α < 1818/1000 ∧
    ∀ n : ℕ, 2 ≤ n → ∃ d : ℕ, IsGreatest (available n) d ∧
      (d+1 = ⌊α*n⌋₊ ∨ d+2 = ⌊α*n⌋₊) := by
  obtain ⟨t,c,hr⟩ := exists_root
  exact ⟨2-c, by linarith [hr.cmax], by linarith [hr.cmin], diagonal hr⟩

#print axioms bracket
#print axioms rounded
#print axioms greatest_test
#print axioms diagonal
#print axioms conjecture34_quotient
end Depth
