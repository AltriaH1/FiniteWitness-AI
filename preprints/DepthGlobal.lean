import DepthMode
import DepthCompare

/-! From estimates near the real stationary point to the full integer
coefficient inequalities, including the odd index in the failure case. -/
noncomputable section
namespace Depth
open Finset
set_option maxHeartbeats 2800000

theorem integer_ratio {t c : ℝ} {n b k : ℕ} (hr : Root t c) (hn : 64 ≤ n)
    (hb : 1 ≤ b) (hk : k ≤ n-b) (hbn : b ≤ n)
    (h : Upper (b-c*n) (k-n*(t-1/2)) ∨ Lower (b-c*n) (k-n*(t-1/2))) :
    (Upper (b-c*n) (k-n*(t-1/2)) → ratio n b k < 12/13) ∧
    (Lower (b-c*n) (k-n*(t-1/2)) → 1 < ratio n b k) := by
  have ev : ((n-b-k:ℕ):ℝ) = (n:ℝ)-b-k := by
    rw [Nat.cast_sub hk, Nat.cast_sub hbn]
  have ex : ((b-1:ℕ):ℝ) = (b:ℝ)-1 := by rw [Nat.cast_sub hb, Nat.cast_one]
  have ey : ((n+k-1:ℕ):ℝ) = (n:ℝ)+k-1 := by
    rw [Nat.cast_sub (by omega), Nat.cast_add, Nat.cast_one]
  have he := local_ratio hr (by exact_mod_cast hn : (64:ℝ) ≤ n) ev ex ey h
  rw [show k+(n-b-k) = n-b by omega, show (b-1)+(n+k-1) = n+b+k-2 by omega] at he
  exact he

theorem peak_location {t c : ℝ} {n b k : ℕ} (hr : Root t c) (hn : 64 ≤ n)
    (hb : 1 ≤ b) (hk : k ≤ n-b)
    (h1 : 1 ≤ (b:ℝ)-c*n) (h2 : (b:ℝ)-c*n ≤ 2)
    (hm : ∀ j ≤ n-b, ratio n b j ≤ ratio n b k) :
    Upper (b-c*n) (k-n*(t-1/2)) := by
  have hn' : (64:ℝ) ≤ n := by exact_mod_cast hn
  have hn2 : 2 ≤ n := by omega
  have hp : 0 < (n:ℝ) := by linarith
  have hb' : 0 ≤ (b:ℝ) := by positivity
  have ht := mul_le_mul_of_nonneg_right hr.tmax.le hp.le
  have ht' := mul_le_mul_of_nonneg_right hr.tmin.le hp.le
  have hc := mul_le_mul_of_nonneg_right hr.cmax.le hp.le
  obtain ⟨hlo,hhi⟩ := cross_window hr hn' h1 h2
  refine ⟨h1,h2,?_,?_⟩
  · by_contra! h
    have hkn : k < n-b := by
      have hai : (k:ℝ)+b < n := by linarith
      have ha : k+b<n := by exact_mod_cast hai
      omega
    have hh := after_peak hn2 hb hkn (hm _ hkn)
    have hp' := cross_anti hp hb' (show 0 ≤ (k:ℝ) by positivity)
      (show (k:ℝ) ≤ n*(t-1/2)-2 by linarith)
    linarith
  · by_contra! h
    have hkp : 1 ≤ k := by
      have ha : (1:ℝ) ≤ k := by linarith
      exact_mod_cast ha
    have hk' : k-1 < n-b := by omega
    have hm' := hm (k-1) hk'.le
    have hh := before_peak hn2 hb hk' (by rwa [Nat.sub_add_cancel hkp])
    rw [Nat.cast_sub hkp, Nat.cast_one] at hh
    have hp' := cross_anti hp hb' (show 0 ≤ n*(t-1/2) by linarith)
      (show n*(t-1/2) ≤ (k:ℝ)-1 by linarith)
    linarith

theorem all_above {t c : ℝ} {n b : ℕ} (hr : Root t c) (hn : 64 ≤ n)
    (h1 : 1 ≤ (b:ℝ)-c*n) (h2 : (b:ℝ)-c*n ≤ 2) : Pass n b := by
  have hn' : (64:ℝ) ≤ n := by exact_mod_cast hn
  have hp : 0 ≤ (n:ℝ) := by positivity
  have hb5 : 5 ≤ b := by
    have h : (5:ℝ) ≤ b := by linarith [mul_le_mul_of_nonneg_right hr.cmin.le hp]
    exact_mod_cast h
  have hb : 1 ≤ b := by omega
  have hbn : b ≤ n := by
    have h : (b:ℝ) ≤ n := by linarith [mul_le_mul_of_nonneg_right hr.cmax.le hp]
    exact_mod_cast h
  obtain ⟨k,hk,hh⟩ := exists_max_image (range (n-b+1)) (ratio n b)
    (show (range (n-b+1)).Nonempty from ⟨0, by simp⟩)
  have hk' : k ≤ n-b := Nat.le_of_lt_succ (mem_range.mp hk)
  have hm : ∀ i ≤ n-b, ratio n b i ≤ ratio n b k :=
    fun i hi => hh _ (mem_range.mpr (Nat.lt_succ_of_le hi))
  have h := peak_location hr hn hb hk' h1 h2 hm
  have he := (integer_ratio hr hn hb hk' hbn (Or.inl h)).1 h
  refine ⟨hb, ?_⟩
  intro i hi _
  exact add_small (by omega) hb5 hi hbn ((hm i hi).trans_lt he)

theorem odd_below {t c : ℝ} {n b : ℕ} (hr : Root t c) (hn : 64 ≤ n)
    (h1 : -1 ≤ (b:ℝ)-c*n) (h2 : (b:ℝ)-c*n ≤ 0) : ¬Pass n b := by
  rintro ⟨hb,he⟩
  have hn' : (64:ℝ) ≤ n := by exact_mod_cast hn
  have hp : 0 ≤ (n:ℝ) := by positivity
  have ht := mul_le_mul_of_nonneg_right hr.tmax.le hp
  have ht' := mul_le_mul_of_nonneg_right hr.tmin.le hp
  have hc := mul_le_mul_of_nonneg_right hr.cmax.le hp
  let y := (n:ℝ)*(t-1/2)/2
  let k := 2*⌊y⌋₊+1
  have hy : 0 ≤ y := by dsimp [y]; linarith
  have ha : Lower (b-c*n) (k-n*(t-1/2)) := by
    have hf := Nat.floor_le hy
    have hg := Nat.lt_floor_add_one y
    dsimp only [k, y] at hf hg ⊢
    push_cast
    exact ⟨h1,h2,by linarith,by linarith⟩
  have hj : (k:ℝ)+b ≤ n := by linarith [ha.2.2.2]
  have hj' : k+b ≤ n := by exact_mod_cast hj
  have hk : k ≤ n-b := by omega
  have hbn : b ≤ n := by omega
  have hl := (integer_ratio hr hn hb hk hbn (Or.inr ha)).2 ha
  have hf : 0 < (large n b k : ℝ) := by exact_mod_cast large_pos (by omega : 2 ≤ n) b k
  unfold ratio at hl
  rw [lt_div_iff₀ hf, one_mul] at hl
  have hu : large n b k < term n b k := by exact_mod_cast hl
  specialize he k hk (by unfold k; omega)
  omega

#print axioms integer_ratio
#print axioms peak_location
#print axioms all_above
#print axioms odd_below
end Depth
