import FWFBound

/-! Complex harmonics from heterogeneous ensembles of pure states.
The coefficient may depend on the pure component and on the edge. -/

open scoped BigOperators ComplexConjugate
namespace FWF
variable {I K H : Type*} [Fintype I] [Fintype K] [Fintype H]

def tone (a : H → Source I K) (p : H → ℝ) (z : H → I → I → ℂ) (i j : I) : ℂ :=
  ∑ h, (p h : ℂ) * (z h i j * amp (a h) i * conj (amp (a h) j))

theorem tone_control (a : H → Source I K) (p : H → ℝ) (z : H → I → I → ℂ)
    (hp : ∀ h, 0 ≤ p h) (hz : ∀ h i j, ‖z h i j‖ ≤ 1) (i j : I) :
    ‖tone a p z i j‖ ≤ ∑ h, p h * (‖amp (a h) i‖ * ‖amp (a h) j‖) := by
  unfold tone
  refine (norm_sum_le _ _).trans ?_
  apply Finset.sum_le_sum
  intro h _
  rw [Complex.norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (hp h)]
  exact mul_le_mul_of_nonneg_left (from_pair _ _ _ (hz h i j)) (hp h)

theorem Schmidt_two_ceiling (a : H → Source (Fin 3) (Fin 2)) (p : H → ℝ)
    (z : H → Fin 3 → Fin 3 → ℂ)
    (hp : ∀ h, 0 ≤ p h) (psum : ∑ h, p h = 1) (hz : ∀ h i j, ‖z h i j‖ ≤ 1) :
    2*(‖tone a p z 0 1‖ + ‖tone a p z 1 2‖ + ‖tone a p z 0 2‖) ≤ 4/3 := by
  have h : ∑ r, p r * (2*(‖amp (a r) 0‖*‖amp (a r) 1‖ +
      ‖amp (a r) 1‖*‖amp (a r) 2‖ + ‖amp (a r) 0‖*‖amp (a r) 2‖)) ≤ ∑ r, p r * (4/3) :=
    Finset.sum_le_sum fun r _ => mul_le_mul_of_nonneg_left (three_arcs (a r)) (hp r)
  rw [← Finset.sum_mul, psum, one_mul] at h
  have id : ∀ p a b c : ℝ, p*(2*(a+b+c)) = 2*(p*a+p*b+p*c) := by intros; ring
  simp_rw [id, ← Finset.mul_sum, Finset.sum_add_distrib] at h
  linarith only [h, tone_control a p z hp hz 0 1, tone_control a p z hp hz 1 2,
    tone_control a p z hp hz 0 2]

theorem local_readout (u v w x y z : ℂ)
    (hu : ‖u‖ ≤ 1/2) (hv : ‖v‖ ≤ 1/2) (hw : ‖w‖ ≤ 1)
    (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) (hz : ‖z‖ ≤ 1) :
    ‖(u*v)*(w-x-y+z)‖ ≤ 1 := by
  have h : ‖w-x-y+z‖ ≤ 4 := by
    linarith [norm_add_le (w-x-y) z, norm_sub_le (w-x) y, norm_sub_le w x]
  rw [Complex.norm_mul, Complex.norm_mul]
  have hv' := mul_le_mul hu hv (norm_nonneg _) (by norm_num)
  exact (mul_le_mul hv' h (norm_nonneg _) (by norm_num)).trans (by norm_num)

#print axioms tone_control
#print axioms Schmidt_two_ceiling
#print axioms local_readout

end FWF
