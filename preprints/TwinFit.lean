import TwinSlope
import TwinSigns

namespace TwinFit
open TwinBound Set
noncomputable section
set_option maxHeartbeats 3400000

theorem regular {I : Set ℝ} (h : ∀ x ∈ I, A ≤ x) :
    ContinuousOn F I ∧ ContinuousOn G I := by
  have hs : ContinuousOn s I := by
    unfold s
    exact continuousOn_const.sub (continuousOn_const.div (continuousOn_id.pow 2)
      (fun x h' => pow_ne_zero _ (basic (h x h')).1.ne'))
  have hy : ContinuousOn y I := by
    unfold y
    apply continuousOn_const.div (continuousOn_const.add hs).sqrt
    intro x hx
    exact (Real.sqrt_pos.2 (add_pos (by norm_num [d,r]) (basic (h x hx)).2.1)).ne'
  constructor
  · unfold F force
    fun_prop
  · unfold G tide
    fun_prop

theorem select :
    ∃ f : ℝ → ℝ, ContinuousOn f (Icc L H) ∧
      ∀ x ∈ Icc L H, f x ∈ Icc A B ∧ F (f x) = need x := by
  have f0 := (regular (I := Icc A B) (fun _ h => h.1)).1
  have f1 := (regular (I := Icc L H) (fun _ h => on_shell h)).1
  have fn : ContinuousOn need (Icc L H) := continuousOn_const.sub f1
  have all (x : ℝ) (h : x ∈ Icc L H) :
      ∃ z ∈ Icc A B, F z = need x :=
    intermediate_value_Icc (by norm_num [A,B] : A ≤ B) f0 (room h)
  have total (x : ℝ) :
      ∃ z, x ∈ Icc L H → z ∈ Icc A B ∧ F z = need x := by
    by_cases h : x ∈ Icc L H
    · obtain ⟨z,hz⟩ := all x h
      exact ⟨z,fun _ => hz⟩
    · exact ⟨0,fun hh => False.elim (h hh)⟩
  let f (x : ℝ) := Classical.choose (total x)
  have good (x : ℝ) (h : x ∈ Icc L H) : f x ∈ Icc A B ∧ F (f x) = need x :=
    Classical.choose_spec (total x) h
  refine ⟨f,?_,good⟩
  apply Metric.continuousOn_iff.2
  intro x hx ε hε
  obtain ⟨δ,hδ,r⟩ := Metric.continuousOn_iff.1 fn x hx (ε/6) (by positivity)
  refine ⟨δ,hδ,?_⟩
  intro u hu he
  have v := close (good u hu).1 (good x hx).1
  rw [(good u hu).2,(good x hx).2] at v
  linarith only [v,r u hu he]

theorem solve :
    ∃ x ∈ Icc L H, ∃ z ∈ Icc A B,
      F x + F z + 914351*force E = 914355 ∧
      G x + G z + 914351*tide E = 914355 := by
  obtain ⟨f,cf,good⟩ := select
  have hle : L ≤ H := by norm_num [L,H]
  have g0 := (regular (I := Icc A B) (fun _ h => h.1)).2
  have g1 := (regular (I := Icc L H) (fun _ h => on_shell h)).2
  have gg : ContinuousOn (fun x => G (f x)) (Icc L H) :=
    g0.comp cf (fun x h => (good x h).1)
  have hg : ContinuousOn (fun x => G x + G (f x) + 914351*tide E) (Icc L H) :=
    (g1.add gg).add continuousOn_const
  have hz := signs (good L (left_mem_Icc.mpr hle)).1 (good H (right_mem_Icc.mpr hle)).1
  obtain ⟨x,hx,e⟩ := intermediate_value_Icc hle hg (show (914355:ℝ) ∈
    Icc (G L + G (f L) + 914351*tide E) (G H + G (f H) + 914351*tide E) from hz)
  obtain ⟨hf,hq⟩ := good x hx
  refine ⟨x,hx,f x,hf,?_,e⟩
  rw [hq]
  unfold need
  ring

#print axioms TwinFit.solve
end
end TwinFit
