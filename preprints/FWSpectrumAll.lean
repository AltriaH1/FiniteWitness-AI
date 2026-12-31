import FWSpectrumDistinct

/-! At every order n >= 2, t*k misses n^2/24 by at most 3/2. -/
noncomputable section
namespace Spectrum
open Finset
open scoped Classical
set_option maxHeartbeats 1600000
set_option maxRecDepth 3000

theorem choose_sizes (n : ℕ) (h : 2 ≤ n) :
    ∃ k t : ℕ, 3*k + 2*t = n ∧ n^2 ≤ 24*(k*t)+36 := by
  let k := n%2 + 2*((n+6-6*(n%2))/12)
  let t := (n-3*k)/2
  have hi : n ≤ 6*k+6 ∧ 6*k ≤ n+6 ∧ 3*k ≤ n ∧ 3*k+2*t=n := by
    by_cases ge : n≥6
    · dsimp [t,k]
      have hz : 6*(n%2) ≤ n+6 := by omega
      have hp : n%2 = 0 ∨ n%2 = 1 := by omega
      rcases hp with h0|h1
      · rw [h0]; simp only [mul_zero,Nat.sub_zero,zero_add]; omega
      · rw [h1]; simp only [mul_one]; omega
    · have c : n=2 ∨ n=3 ∨ n=4 ∨ n=5 := by omega
      dsimp [t,k]
      rcases c with rfl | rfl | rfl | rfl <;> decide
  refine ⟨k,t,hi.2.2.2,?_⟩
  have eq := hi.2.2.2
  rcases le_total (6*k) n with hk | hk
  · let d := n-6*k
    have hd : d ≤ 6 := by unfold d; omega
    have he : n = 6*k+d := by unfold d; omega
    have hd' := Nat.mul_le_mul hd hd
    rw [he] at eq ⊢
    have ht : 2*t = 3*k+d := by omega
    nlinarith [congrArg (fun x => 12*k*x) ht]
  · let d := 6*k-n
    have hd : d ≤ 6 := by unfold d; omega
    have he : 6*k = n+d := by unfold d; omega
    have hd' := Nat.mul_le_mul hd hd
    have ht : 2*t+d = 3*k := by omega
    rw [← eq]
    nlinarith [congrArg (fun x => x*x) ht,congrArg (fun x => d*x) ht,
      congrArg (fun x => 12*k*x) ht,congrArg (fun x => 2*t*x) ht]

theorem all_sizes (n : ℕ) (hn : 2 ≤ n) :
    ∃ (V : Finset Site) (W : Finset (ℕ → ℕ)) (e : ℕ),
      V.card = n ∧ n^2 ≤ 24*e + 36 ∧ W.card = 2^e ∧ ∀ h ∈ W, realized V h := by
  obtain ⟨k,t,eq,bd⟩ := choose_sizes n hn
  obtain ⟨V,W,hV,hW,hG⟩ := many_polynomials k t
  exact ⟨V,W,k*t,hV.trans eq,bd,hW,hG⟩

#print axioms choose_sizes
#print axioms all_sizes

end Spectrum
