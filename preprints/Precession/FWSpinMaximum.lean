import FWSpinDelete

noncomputable section
namespace FWSpin

open Finset

/-- Signed expectation without division by state norm squared.
    N is the number of spin halves and 2s+1 the number of settings. -/
def spinForm (s N : ℕ) (x : ℕ → ℝ) : ℝ :=
  if N = 0 then 0 else if N % 2 = 1 then oddForm s (N/2) x
  else evenForm s ((N-2)/2) x

theorem form_odd (s M : ℕ) (x : ℕ → ℝ) :
    spinForm s (2*M+1) x = oddForm s M x := by
  rw [spinForm, if_neg (by omega), if_pos (by omega), show (2*M+1)/2 = M by omega]

theorem form_even (s M : ℕ) (x : ℕ → ℝ) :
    spinForm s (2*M+2) x = evenForm s M x := by
  rw [spinForm, if_neg (by omega), if_neg (by omega), show (2*M+2-2)/2 = M by omega]

theorem uniform_gap {s N : ℕ} (hs : 1 ≤ s) (h : N ≠ K s) (x : ℕ → ℝ) :
    spinForm s N x ≤ 999/1000 * B s * mass N x := by
  unfold K at h
  by_cases h0 : N = 0
  · rw [spinForm, if_pos h0]
    exact mul_nonneg (mul_pos (by norm_num) (B_pos _)).le (mass_nonneg _ _)
  by_cases hp : N % 2 = 1
  · obtain ⟨M,hM⟩ : ∃ M, N = 2*M+1 := ⟨N/2,by omega⟩
    subst N
    rw [form_odd]
    exact odd_gap hs (by omega) x
  · obtain ⟨M,hM⟩ : ∃ M, N = 2*M+2 := ⟨(N-2)/2,by omega⟩
    subst N
    rw [form_even]
    exact even_gap hs M x

theorem maximum {s : ℕ} (hs : 1 ≤ s) (N : ℕ) (x : ℕ → ℝ) :
    spinForm s N x ≤ B s * mass N x := by
  by_cases h : N = K s
  · rw [h, K, form_odd]
    exact odd_top _ _
  apply (uniform_gap hs h x).trans
  exact mul_le_mul_of_nonneg_right (by linarith only [B_pos s]) (mass_nonneg _ _)

theorem winner {s N : ℕ} (hs : 1 ≤ s) {x : ℕ → ℝ} (hx : 0 < mass N x) :
    spinForm s N x = B s * mass N x ↔
    N = K s ∧ x 0 = (-1:ℝ)^s * x (K s) ∧ mass (2*s) x = x 0^2 := by
  by_cases h : N = K s
  · rw [and_iff_right h, h, K, form_odd]
    exact winner_iff s x
  · have he := uniform_gap hs h x
    have ht := mul_pos (B_pos s) hx
    exact iff_of_false (fun e => by linarith only [e, he, ht]) (fun e => h e.1)

def cat (s i : ℕ) : ℝ := if i = 0 then 1 else if i = K s then (-1:ℝ)^s else 0

theorem cat_mass (s : ℕ) : mass (K s) (cat s) = 2 := by
  have hv : mass (2*s) (cat s) = 1 := by
    unfold mass
    rw [sum_eq_single_of_mem 0 (mem_range.mpr (by omega))]
    · simp [cat]
    · intro i hi hn
      have hit : i ≠ K s := ne_of_lt (mem_range.mp hi)
      simp [cat, hn, hit]
  rw [K, ← outer_pair, hv, show cat s (2*s+1) = (-1:ℝ)^s by
    simp [cat, K], ← pow_mul, mul_comm s, pow_mul]
  norm_num

theorem cat_attains (s : ℕ) : spinForm s (K s) (cat s) = B s * mass (K s) (cat s) := by
  rw [cat_mass, K, form_odd, odd_winner]
  simp only [cat, K, if_true, Nat.succ_ne_zero, if_false]
  rw [← sq, ← pow_mul, mul_comm s, pow_mul]
  norm_num
  ring

#print axioms form_odd
#print axioms form_even
#print axioms uniform_gap
#print axioms maximum
#print axioms winner
#print axioms cat_mass
#print axioms cat_attains

end FWSpin
