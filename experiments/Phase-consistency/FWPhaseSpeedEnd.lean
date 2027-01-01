import FWPhaseSpeedAngle
import Mathlib.Analysis.Calculus.Deriv.MeanValue

/-! If the one-coordinate trajectory has a small harmonic-oscillator
residual, its endpoints are almost opposite. The proof uses a one-sided
derivative estimate, so no integration machinery is needed. -/
noncomputable section
namespace FWPhase
open Real Set Finset
set_option maxHeartbeats 1000000

theorem oscillator_end (g h u : ℝ → ℝ) (B : ℝ)
    (dg : ∀ t ∈ Icc 0 π, HasDerivAt g (h t) t)
    (dh : ∀ t ∈ Icc 0 π, HasDerivAt h (u t) t)
    (bnd : ∀ t ∈ Icc 0 π, g t+u t≤B) :
    g 0+g π ≤ 2*B := by
  let q := fun t => (B-g t)*cos t+h t*sin t
  let v := fun t => (g t+u t-B)*sin t
  have der (t : ℝ) (ht : t ∈ Icc 0 π) : HasDerivAt q (v t) t := by
    have H := (((dg t ht).const_sub B).mul (Real.hasDerivAt_cos t)).add
      ((dh t ht).mul (Real.hasDerivAt_sin t))
    have E : v t = -(h t)*cos t+(B-g t)* -sin t+(u t*sin t+h t*cos t) := by
      unfold v
      ring
    rw [E]
    exact H
  have aux : AntitoneOn q (Icc 0 π) :=
    antitoneOn_of_hasDerivWithinAt_nonpos (f':=v) (convex_Icc _ _)
      (fun t ht => (der t ht).continuousAt.continuousWithinAt)
      (fun t ht => (der t (interior_subset ht)).hasDerivWithinAt)
      (fun t ht => by
        have h1 := interior_subset (s:=Icc 0 π) ht
        exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (bnd t h1))
          (Real.sin_nonneg_of_nonneg_of_le_pi h1.1 h1.2))
  have out := aux (left_mem_Icc.2 pi_pos.le) (right_mem_Icc.2 pi_pos.le) pi_pos.le
  simp only [q,sin_zero,cos_zero,sin_pi,cos_pi,mul_zero,mul_one] at out
  linarith

theorem oscillator_chain {I : Type*} [Fintype I]
    (g d e : I → ℝ → ℝ) (b : I → ℝ) (F : ℝ → ℝ)
    (p : ∀ i, ∀ t ∈ Icc 0 π, HasDerivAt (g i) (d i t) t)
    (q : ∀ i, ∀ t ∈ Icc 0 π, HasDerivAt (d i) (e i t) t)
    (w : ∀ i, ∀ t ∈ Icc 0 π, g i t+e i t≤b i)
    (sum_end : F 0+F π = ∑ i, (g i 0+g i π))
    (small : ∑ i,b i ≤ 4/1000) :
    F 0+F π ≤ 8/1000 := by
  have h := sum_le_sum (s:=univ) (fun i _ => oscillator_end _ _ _ _ (p i) (q i) (w i))
  rw [← Finset.mul_sum,← sum_end] at h
  linarith

theorem half_order_contradiction {I : Type*} [Fintype I]
    (F D : ℝ → ℝ) (g d e : I → ℝ → ℝ) (b : I → ℝ)
    (hd : ∀ t ∈ Icc 0 π, HasDerivAt F (D t) t)
    (hg : ∀ t ∈ Icc 0 π, angularGram (1+1/1000000) (952/1000) (F t) (D t))
    (h0 : F 0=1)
    (p : ∀ i, ∀ t ∈ Icc 0 π, HasDerivAt (g i) (d i t) t)
    (q : ∀ i, ∀ t ∈ Icc 0 π, HasDerivAt (d i) (e i t) t)
    (w : ∀ i, ∀ t ∈ Icc 0 π, g i t+e i t≤b i)
    (sum_end : F 0+F π = ∑ i,(g i 0+g i π))
    (small : ∑ i,b i ≤ 4/1000) : False := by
  have h := oscillator_chain g d e b F p q w sum_end small
  rw [h0] at h
  exact speed_contradiction F D hd hg h0 h

#print axioms oscillator_end
#print axioms oscillator_chain
#print axioms half_order_contradiction

end FWPhase
