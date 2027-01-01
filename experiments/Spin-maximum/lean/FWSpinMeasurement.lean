import FWSpinInteger
import FWSpinMaximum

noncomputable section
namespace FWSpin

/-- The spectral specification includes the zero eigenvalue. -/
def SignOf (N : ℕ) (A : Arr) : Prop :=
  ∀ (x : ℕ → ℝ) (t : ℝ), Eigen N x t → ∀ i ≤ N,
    op N A x i = (if 0 < t then 1 else if t < 0 then -1 else (0:ℝ)) * x i

theorem odd_sign (l : ℕ) : SignOf (2*l+1) (oddS l) := by
  intro x t h i hi
  rcases lt_trichotomy 0 t with hp | hp | hp
  · rw [if_pos hp]
    exact odd_spectral h (by norm_num) (by simpa using hp.le) hi
  · subst t
    have hz : ∀ k ≤ 2*l+1, x k = 0 :=
      fun _ hk => odd_vanish h (by norm_num) (by norm_num) hk
    rw [op_zero _ hz, hz i hi, mul_zero]
  · rw [if_neg (not_lt_of_ge hp.le), if_pos hp]
    exact odd_spectral h (by norm_num) (by linarith only [hp]) hi

theorem even_sign (l : ℕ) : SignOf (2*l+2) (reduce (2*l+2) (oddS l)) := by
  intro x t h i hi
  rcases lt_trichotomy 0 t with hp | hp | hp
  · rw [if_pos hp]
    exact even_nonzero h (by norm_num) (by simpa using hp) hi
  · subst t
    rw [even_zero h hi]
    simp
  · rw [if_neg (not_lt_of_ge hp.le), if_pos hp]
    exact even_nonzero h (by norm_num) (by linarith only [hp]) hi

def spinSign (N : ℕ) : Arr :=
  if N = 0 then fun _ _ => 0 else if N%2 = 1 then oddS (N/2) else reduce N (oddS ((N-2)/2))

theorem spinSign_odd (l : ℕ) : spinSign (2*l+1) = oddS l := by
  rw [spinSign, if_neg (by omega), if_pos (by omega), show (2*l+1)/2 = l by omega]

theorem spinSign_even (l : ℕ) : spinSign (2*l+2) = reduce (2*l+2) (oddS l) := by
  rw [spinSign, if_neg (by omega), if_neg (by omega), show (2*l+2-2)/2 = l by omega]

theorem measurement_sign (N : ℕ) : SignOf N (spinSign N) := by
  by_cases hz : N = 0
  · subst N
    intro x t h i hi
    have he : i = 0 := by omega
    subst i
    have hh := h 0 le_rfl
    have hh' : t*x 0 = 0 := by simpa [X] using hh.symm
    have hh := mul_eq_zero.mp hh'
    rcases hh with h0 | h0 <;> simp [h0, op, spinSign]
  by_cases hp : N%2 = 1
  · obtain ⟨l,rfl⟩ : ∃ l, N = 2*l+1 := ⟨N/2, by omega⟩
    rw [spinSign_odd]
    exact odd_sign _
  · obtain ⟨l,rfl⟩ : ∃ l, N = 2*l+2 := ⟨(N-2)/2, by omega⟩
    rw [spinSign_even]
    exact even_sign _

theorem measurement_form (s N : ℕ) (x : ℕ → ℝ) :
    form N (pin s (spinSign N)) x = spinForm s N x := by
  by_cases hz : N = 0
  · subst N
    simp [spinSign, pin, form, op, spinForm]
  by_cases hp : N%2 = 1
  · obtain ⟨l,rfl⟩ : ∃ l, N = 2*l+1 := ⟨N/2, by omega⟩
    rw [spinSign_odd, pin_odd_form, form_odd]
  · obtain ⟨l,rfl⟩ : ∃ l, N = 2*l+2 := ⟨(N-2)/2, by omega⟩
    rw [spinSign_even, pin_even_form, form_even]

#print axioms odd_sign
#print axioms even_sign
#print axioms spinSign_odd
#print axioms spinSign_even
#print axioms measurement_sign
#print axioms measurement_form

end FWSpin
