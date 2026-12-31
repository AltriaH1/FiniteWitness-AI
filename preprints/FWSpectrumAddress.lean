import FWSpectrumDigits

/-! The table used by the two-track construction carries a further
    factor (1+x)^(k-i) in each row. This neither loses digits nor
    requires polynomial factorization. -/
noncomputable section
namespace Spectrum
open Finset
open scoped Classical
set_option maxHeartbeats 1600000
set_option maxRecDepth 3000


def trackTable (x k t : ℕ) (b : ℕ → ℕ → Bool) : ℕ :=
  ∑ i ∈ range k, (1+2*x)^i * ((1+x)^(k-i) * line x t (b i))

theorem track_head (x k t : ℕ) (b : ℕ → ℕ → Bool) :
    trackTable x (k+1) t b =
    (1+2*x) * trackTable x k t (fun i => b (i+1)) + (1+x)^(k+1)*line x t (b 0) := by
  rw [trackTable,sum_range_succ',trackTable,mul_sum]
  simp only [pow_zero,one_mul,Nat.sub_zero,Nat.succ_sub_succ_eq_sub]
  congr 1
  apply sum_congr rfl
  intro i _
  rw [pow_succ]
  ring

theorem track_unit (x m : ℕ) :
    2^m * (1+x)^m ≡ 1 [MOD 1+2*x] := by
  simpa only [mul_pow,one_pow] using (twice_base x).pow m

theorem track_unique {x k t : ℕ} (hx : 2^t ≤ x) {a b : ℕ → ℕ → Bool}
    (he : trackTable x k t a = trackTable x k t b) :
    ∀ i < k, ∀ j < t, a i j = b i j := by
  induction k generalizing a b with
  | zero => intro i hi; omega
  | succ k ih =>
    rw [track_head,track_head] at he
    have m : (1+x)^(k+1)*line x t (a 0) ≡
        (1+x)^(k+1)*line x t (b 0) [MOD 1+2*x] := by
      unfold Nat.ModEq
      have hm := congrArg (fun y => y % (1+2*x)) he
      simpa [Nat.add_mod,Nat.mul_mod] using hm
    have e := m.mul_left (2^(k+1))
    rw [← mul_assoc,← mul_assoc] at e
    have p := track_unit x (k+1)
    have q := (p.mul_right (line x t (a 0))).symm.trans
      (e.trans (p.mul_right (line x t (b 0))))
    simp only [one_mul] at q
    have ht := line_unique hx q
    have l : line x t (a 0) = line x t (b 0) := by
      apply sum_congr rfl
      intro j hj
      rw [ht j (mem_range.mp hj)]
    rw [l] at he
    have hs := Nat.mul_left_cancel (by omega : 0<1+2*x) (Nat.add_right_cancel he)
    rintro (_|i) hi
    · exact ht
    · exact ih hs i (by omega)

#print axioms track_head
#print axioms track_unit
#print axioms track_unique

end Spectrum
