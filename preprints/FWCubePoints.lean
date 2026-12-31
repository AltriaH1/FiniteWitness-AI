import FWCubeChart

/-! Bits may be read in the ambient coordinates or on a chart.
This file gives a bijection, including the case of a zero-dimensional
subspace. -/
noncomputable section
namespace CubeSlices
open Finset
open scoped Classical
set_option maxHeartbeats 2600000

variable {n k : ℕ}

def vertex (x : Finset (Fin n)) : Fin n → ℝ := fun i => if i ∈ x then 1 else 0

def lit (v : Fin n → ℝ) : Finset (Fin n) := univ.filter fun i => v i = 1

def binary (v : Fin n → ℝ) : Prop := ∀ i, v i = 0 ∨ v i = 1

theorem unlit {v : Fin n → ℝ} (h : binary v) : vertex (lit v) = v := by
  ext i
  rcases h i with hi | hi <;> simp [vertex,lit,hi]

theorem relit (x : Finset (Fin n)) : lit (vertex x) = x := by
  ext i
  by_cases hi : i ∈ x <;> simp [vertex,lit,hi]

theorem binary_vertex (x : Finset (Fin n)) : binary (vertex x) := by
  intro i
  by_cases hi : i ∈ x <;> simp [vertex,hi]

theorem split_vertex (x : Finset (Fin n)) : vertex x = ∑ i ∈ x, (Pi.basisFun ℝ (Fin n)) i := by
  ext j
  simp only [sum_apply,Pi.basisFun_apply,Pi.single_apply]
  by_cases hj : j ∈ x <;> simp [vertex,hj]

def rowCoord (T : (Fin k → ℝ) →ₗ[ℝ] (Fin n → ℝ)) (i : Fin n) (j : Fin k) : ℝ :=
  T ((Pi.basisFun ℝ (Fin k)) j) i

theorem fits_iff (T : (Fin k → ℝ) →ₗ[ℝ] (Fin n → ℝ)) (x : Finset (Fin k)) :
    fits (Set.range (rowCoord T)) x ↔ binary (T (vertex x)) := by
  rw [split_vertex,map_sum]
  constructor
  · intro h i
    rw [sum_apply]
    exact h _ ⟨i,rfl⟩
  · rintro h _ ⟨i,rfl⟩
    unfold ok rowCoord
    simpa only [sum_apply] using h i

def points (U : Submodule ℝ (Fin n → ℝ)) :=
  subcube univ (fun x => vertex x ∈ U)

theorem points_spectrum (U : Submodule ℝ (Fin n → ℝ)) (hU : Module.finrank ℝ U = k) :
    (points U).card ∈ spectrum k := by
  obtain ⟨e,hc⟩ := chart U hU
  let T := U.subtype.comp e.symm.toLinearMap
  have hT (x) : T x = (e.symm x).val := rfl
  have btn (x) (hx : x ∈ subcube univ (fits (Set.range (rowCoord T)))) :
      binary (T (vertex x)) := (fits_iff T _).mp (in_cube.mp hx).2
  rw [mem_spectrum]
  refine ⟨Set.range (rowCoord T), ?_⟩
  unfold total points
  refine card_bij (fun x _ => lit (T (vertex x))) ?_ ?_ ?_
  · intro x hx
    apply in_cube.mpr
    refine ⟨subset_univ _,?_⟩
    rw [unlit (btn x hx)]
    exact (e.symm (vertex x)).property
  · intro x hx y hy he
    have hv := congrArg vertex he
    rw [unlit (btn x hx),unlit (btn y hy),hT,hT] at hv
    have eq := e.symm.injective (Subtype.ext hv)
    simpa only [relit] using congrArg lit eq
  · intro y hy
    let z : U := ⟨vertex y,(in_cube.mp hy).2⟩
    have hz : binary (e z) := by
      intro j
      obtain ⟨i,hi⟩ := hc j
      rw [hi]
      exact binary_vertex y i
    have ht : T (vertex (lit (e z))) = vertex y := by
      rw [unlit hz, hT, e.symm_apply_apply]
    refine ⟨lit (e z),in_cube.mpr ⟨subset_univ _,(fits_iff T _).mpr ?_⟩,?_⟩
    · rw [ht]
      exact binary_vertex y
    · exact (congrArg lit ht).trans (relit y)

#print axioms unlit
#print axioms relit
#print axioms binary_vertex
#print axioms split_vertex
#print axioms fits_iff
#print axioms points_spectrum

end CubeSlices
