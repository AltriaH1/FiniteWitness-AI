import DepthSeries

/-! A real solution of the implicit equation with certified enclosure. -/
noncomputable section
namespace Depth
open Real
set_option maxHeartbeats 2800000

def rate (t : ℝ) : ℝ := (t+1/2)*(1-t)/t
def shape (t : ℝ) : ℝ := (1-rate t)*log (1+t)+log t+rate t*log (1-t)

structure Root (t c : ℝ) : Prop where
  tmin : 883/1000 < t
  tmax : t < 884/1000
  cmin : 182/1000 < c
  cmax : c < 183/1000
  relation : c*t = (t+1/2)*(1-t)
  vanishes : (1-c)*log (1+t)+log t+c*log (1-t) = 0

theorem shape_alt {t : ℝ} (hp : 0 < t) (hu : t < 1) :
    shape t = (1-4*rate t)*log 2 -
      ((1-rate t)*log (2/(1+t))+log (1/t)+rate t*log (1/(8*(1-t)))) := by
  have hq : 0 < 1-t := by linarith
  have h8 : log 8 = 3 * log 2 := by
    have h := log_pow (2:ℝ) 3
    norm_num at h
    exact h
  unfold shape
  rw [log_div (by norm_num) (by positivity), log_div one_ne_zero hp.ne',
      log_div one_ne_zero (by positivity), log_mul (by norm_num) hq.ne', h8, log_one]
  ring

theorem shape_negative : shape (883154/1000000) < 0 := by
  have h0 : 60199/1000000 ≤ log (2/(1+(883154:ℝ)/1000000)) ∧
      log (2/(1+(883154:ℝ)/1000000)) ≤ 60200/1000000 := by
    apply log_bracket (x := 58423/1941577) <;> norm_num [truncLog]
  have h1 : 124255/1000000 ≤ log (1/((883154:ℝ)/1000000)) ∧
      log (1/((883154:ℝ)/1000000)) ≤ 124256/1000000 := by
    apply log_bracket (x := 58423/941577) <;> norm_num [truncLog]
  have h2 : 67456/1000000 ≤ log (1/(8*(1-(883154:ℝ)/1000000))) ∧
      log (1/(8*(1-(883154:ℝ)/1000000))) ≤ 67457/1000000 := by
    apply log_bracket (x := 4077/120923) <;> norm_num [truncLog]
  rw [shape_alt (t := 883154/1000000) (by norm_num) (by norm_num)]
  unfold rate
  linarith [log2_tight.1, log2_tight.2]

theorem shape_positive : 0 < shape (8835/10000) := by
  have h0 : 60015/1000000 ≤ log (2/(1+(8835:ℝ)/10000)) ∧
      log (2/(1+(8835:ℝ)/10000)) ≤ 60016/1000000 := by
    apply log_bracket (x := 233/7767) <;> norm_num [truncLog]
  have h1 : 123863/1000000 ≤ log (1/((8835:ℝ)/10000)) ∧
      log (1/((8835:ℝ)/10000)) ≤ 123864/1000000 := by
    apply log_bracket (x := 233/3767) <;> norm_num [truncLog]
  have h2 : 70422/1000000 ≤ log (1/(8*(1-(8835:ℝ)/10000))) ∧
      log (1/(8*(1-(8835:ℝ)/10000))) ≤ 70423/1000000 := by
    apply log_bracket (x := 17/483) <;> norm_num [truncLog]
  rw [shape_alt (t := 8835/10000) (by norm_num) (by norm_num)]
  unfold rate
  linarith [log2_tight.1, log2_tight.2]

theorem exists_root : ∃ t c : ℝ, Root t c := by
  let l : ℝ := 883154/1000000
  let u : ℝ := 8835/10000
  have hl : 883/1000 < l := by norm_num [l]
  have hu : u < 884/1000 := by norm_num [u]
  have hh : l ≤ u := by norm_num [l,u]
  have h1 : ∀ x ∈ Set.Icc l u, x ≠ (0:ℝ) := fun x h => by linarith [hl.trans_le h.1]
  have h2 : ∀ x ∈ Set.Icc l u, 1+x ≠ (0:ℝ) := fun x h => by linarith [hl.trans_le h.1]
  have h3 : ∀ x ∈ Set.Icc l u, 1-x ≠ (0:ℝ) := fun x h => by linarith [h.2.trans_lt hu]
  have hrate : ContinuousOn rate (Set.Icc l u) := by
    unfold rate
    exact ((continuousOn_id.add continuousOn_const).mul
      (continuousOn_const.sub continuousOn_id)).div continuousOn_id h1
  have hshape : ContinuousOn shape (Set.Icc l u) := by
    unfold shape
    exact (((continuousOn_const.sub hrate).mul
      ((continuousOn_const.add continuousOn_id).log h2)).add
        (continuousOn_id.log h1)).add
      (hrate.mul ((continuousOn_const.sub continuousOn_id).log h3))
  obtain ⟨t,⟨ht,ht'⟩,he⟩ := intermediate_value_Icc hh hshape
    (show (0:ℝ) ∈ Set.Icc (shape l) (shape u) from ⟨shape_negative.le, shape_positive.le⟩)
  have hp : 0 < t := by linarith [hl.trans_le ht]
  refine ⟨t, rate t, hl.trans_le ht, ht'.trans_lt hu, ?_, ?_, ?_, he⟩
  · unfold rate
    apply (lt_div_iff₀ hp).mpr
    unfold l at ht
    unfold u at ht'
    nlinarith [mul_le_mul_of_nonneg_left ht' hp.le]
  · unfold rate
    apply (div_lt_iff₀ hp).mpr
    unfold l at ht
    unfold u at ht'
    nlinarith [mul_le_mul_of_nonneg_left ht hp.le]
  · exact div_mul_cancel₀ _ hp.ne'

#print axioms shape_alt
#print axioms shape_negative
#print axioms shape_positive
#print axioms exists_root
end Depth
