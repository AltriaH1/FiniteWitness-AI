import DepthCoeff

/-!
Direct finite checks, evaluated within the Lean kernel. We switch
only the way the binomial coefficients are evaluated.
-/
namespace Depth
set_option maxHeartbeats 3600000
set_option maxRecDepth 4096

def fc (n k : ℕ) := n.factorial / (k.factorial*(n-k).factorial)

def fast (n b : ℕ) : Prop :=
  0 < b ∧ ∀ k : Fin (n-b+1), k.val % 2 = 1 →
    fc (b+k.val-1) (b-1) + fc (n-b) k.val ≤ fc (n+b+k.val-2) (b-1)

instance (n b : ℕ) : Decidable (fast n b) := by unfold fast; infer_instance

theorem fast_correct {n : ℕ} (hn : 2 ≤ n) (b : ℕ) :
    fast n b ↔ Pass n b := by
  have eq : ∀ k : ℕ, k ≤ n-b →
      (fc (b+k-1) (b-1) + fc (n-b) k ≤ fc (n+b+k-2) (b-1) ↔
      small b k + term n b k ≤ large n b k) := by
    intro k hk
    unfold fc small term large
    rw [Nat.choose_eq_factorial_div_factorial hk,
        Nat.choose_eq_factorial_div_factorial (by omega : b-1 ≤ b+k-1),
        Nat.choose_eq_factorial_div_factorial (by omega : b-1 ≤ n+b+k-2)]
  constructor
  · rintro ⟨h,f⟩
    exact ⟨h, fun k hk ho => (eq k hk).mp (f ⟨k,by omega⟩ ho)⟩
  · rintro ⟨h,f⟩
    refine ⟨h, fun k ho => ?_⟩
    have hk : k.val ≤ n-b := by omega
    exact (eq k.val hk).mpr (f k.val hk ho)

def cut (n : ℕ) := (183*n+999)/1000
def row (n : ℕ) : Prop :=
  0 < cut n ∧ (cut n - 1)*1000 < 182*n ∧ 183*n ≤ cut n*1000 ∧
    ¬fast n (cut n-1) ∧ fast n (cut n+1)
instance (n : ℕ) : Decidable (row n) := by unfold row; infer_instance

theorem finite_rows : ∀ i : Fin 62, row (i.val+2) := by decide +kernel

theorem small_cases {n : ℕ} (hn : 2 ≤ n) (hu : n < 64) {c : ℝ}
    (hl : 182/1000 < c) (hr : c < 183/1000) :
    ¬Pass n (⌈c*n⌉₊ - 1) ∧ Pass n (⌈c*n⌉₊ + 1) := by
  have h := finite_rows ⟨n-2, by omega⟩
  change row (n-2+2) at h
  rw [Nat.sub_add_cancel hn] at h
  obtain ⟨h0,h1,h2,h3,h4⟩ := h
  have he : ⌈c*n⌉₊ = cut n := by
    have hp : 0 ≤ (n:ℝ) := by positivity
    have ha : ((cut n:ℝ)-1)*1000 < 182*(n:ℝ) := by
      rw [← Nat.cast_one (R := ℝ), ← Nat.cast_sub h0]
      exact_mod_cast h1
    have hb : 183*(n:ℝ) ≤ (cut n:ℝ)*1000 := by exact_mod_cast h2
    apply le_antisymm
    · apply Nat.ceil_le.mpr
      linarith [mul_le_mul_of_nonneg_right hr.le hp]
    · by_contra! hx
      have ht : (⌈c*n⌉₊:ℝ)+1 ≤ cut n := by exact_mod_cast hx
      linarith [mul_le_mul_of_nonneg_right hl.le hp, Nat.le_ceil (c*n)]
  rw [he, ← fast_correct hn, ← fast_correct hn]
  exact ⟨h3,h4⟩

#print axioms fast_correct
#print axioms finite_rows
#print axioms small_cases
end Depth
