import FWCubeSpectrum
import Mathlib.LinearAlgebra.Dual.Lemmas

/-! On every real subspace, some subset of the ambient coordinates
gives a linear isomorphism with the standard coordinate chart. -/
noncomputable section
namespace CubeSlices
open Finset
open scoped Classical
set_option maxHeartbeats 1800000

theorem chart {n k : ℕ} (U : Submodule ℝ (Fin n → ℝ))
    (hU : Module.finrank ℝ U = k) :
    ∃ e : U ≃ₗ[ℝ] (Fin k → ℝ), ∀ j : Fin k, ∃ i : Fin n, ∀ x : U, e x j = x.val i := by
  let f (i : Fin n) : U →ₗ[ℝ] ℝ :=
    (LinearMap.proj (R:=ℝ) (φ:=fun _ : Fin n => ℝ) i).comp U.subtype
  have hs : Submodule.span ℝ (Set.range f) = ⊤ := by
    apply Submodule.span_eq_top_of_ne_zero
    intro z hz
    by_contra! no
    apply hz
    apply Subtype.ext
    funext i
    exact no (f i) ⟨i,rfl⟩
  obtain ⟨t,ht,he,hl⟩ := exists_linearIndependent ℝ (Set.range f)
  letI : Fintype t := ((Set.finite_range f).subset ht).fintype
  have hsp : ⊤ ≤ Submodule.span ℝ (Set.range (fun y : t => y.val)) := by
    rw [← hs, ← he]
    exact Submodule.span_mono (fun v hv => ⟨⟨v,hv⟩,rfl⟩)
  let b : Module.Basis t ℝ (Module.Dual ℝ U) := Module.Basis.mk hl hsp
  have hn : Fintype.card t = k :=
    (Module.finrank_eq_card_basis b).symm.trans (Subspace.dual_finrank_eq.trans hU)
  let p := Fintype.equivFinOfCardEq hn
  let c := b.reindex p
  refine ⟨(Module.evalEquiv ℝ U).trans c.dualBasis.equivFun, ?_⟩
  intro j
  obtain ⟨i,hi⟩ := ht (p.symm j).property
  refine ⟨i, ?_⟩
  intro x
  rw [LinearEquiv.trans_apply, Module.Basis.dualBasis_equivFun]
  have hc : c j = f i := by
    rw [show c = b.reindex p from rfl, Module.Basis.reindex_apply]
    exact (Module.Basis.mk_apply hl hsp _).trans hi.symm
  rw [hc]
  rfl

#print axioms chart

end CubeSlices
