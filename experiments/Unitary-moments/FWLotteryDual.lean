import FWLotteryUniform

noncomputable section
namespace FWLottery
open Finset
set_option maxHeartbeats 1200000

variable {S T : Finset ℕ} {f w : ℕ → ℝ} {d D m : ℕ} {B : ℝ}

theorem Cap.restrict (cap : Cap S f d B) (ts : T ⊆ S) : Cap T f d B :=
  fun _ ac => cap _ (ac.extend ts)

/-- Any common upper bound on per-unit payoffs of the integer packings
also bounds every size lottery with maximal weight at m. -/
theorem weighted_limit (cap : Cap S f (width D m) B) (hD : 2≤D)
    (hl : ∀ a ∈ S, Large D a) (hm : m ∈ S)
    (pw : ∀ a ∈ S, 0≤w a) (wm : ∀ a ∈ S, w a≤w m)
    (mass : ∑ i ∈ S, w i=1) :
    ∑ i ∈ S, w i*f i ≤ B := by
  classical
  let T := S.filter (fun i => i=m ∨ B<f i)
  have ts : T ⊆ S := filter_subset _ _
  have mt : m ∈ T := mem_filter.mpr ⟨hm,Or.inl rfl⟩
  have le := uniform_limit (cap.restrict ts) hD (fun a h => hl a (ts h)) mt
  have rule : ∑ i ∈ S, w i*(f i-B) ≤ 0 := by
    calc
      _ ≤ ∑ i ∈ S, if i=m ∨ B<f i then w m*(f i-B) else 0 := by
        apply sum_le_sum
        intro i hi
        split
        next h =>
          rcases h with rfl|h
          · exact le_rfl
          · exact mul_le_mul_of_nonneg_right (wm i hi) (sub_nonneg.mpr h.le)
        next h =>
          exact mul_nonpos_of_nonneg_of_nonpos (pw i hi)
            (sub_nonpos.mpr (le_of_not_gt (fun v => h (Or.inr v))))
      _ = ∑ i ∈ T, w m*(f i-B) := (sum_filter _ _).symm
      _ = w m*((∑ i ∈ T, f i)-T.card*B) := by
        rw [← mul_sum,sum_sub_distrib]
        simp
      _ ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (pw m hm) (sub_nonpos.mpr le)
  simp_rw [mul_sub] at rule
  rw [sum_sub_distrib,← sum_mul,mass,one_mul] at rule
  exact sub_nonpos.mp rule

/-- The width is selected once for all objective functions. -/
theorem dual_packing (hD : 2≤D) (hl : ∀ a ∈ S, Large D a)
    (pw : ∀ a ∈ S, 0≤w a) (mass : ∑ i ∈ S, w i=1) :
    ∃ d : ℕ, 0<d ∧ d≤D*(D-1) ∧
      ∀ (f : ℕ → ℝ) (B : ℝ), Cap S f d B → ∑ i ∈ S, w i*f i ≤ B := by
  have ns : S.Nonempty := by
    by_contra h
    simp [not_nonempty_iff_eq_empty.mp h] at mass
  obtain ⟨a,ha,hmax⟩ := exists_max_image S w ns
  have hd := width_est hD (hl a ha)
  exact ⟨_,hd.2.2.1,hd.2.1,fun _ _ cap => weighted_limit cap hD hl ha pw hmax mass⟩

#print axioms Cap.restrict
#print axioms weighted_limit
#print axioms dual_packing

end FWLottery
