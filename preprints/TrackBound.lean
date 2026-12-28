import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Complex.Basic

namespace TrackBound

theorem separated {ι κ : Type} {d : ℕ} (v : ι → Fin d → ℂ)
    (z : ι → κ → ℂ) (L : κ → (Fin d → ℂ) →ₗ[ℂ] (Fin d → ℂ))
    (hn : ∀ i, v i ≠ 0) (hd : ∀ i j, i ≠ j → ∃ r, z i r ≠ z j r)
    (he : ∀ i r, L r (v i) = z i r • v i) :
    LinearIndependent ℂ v := by
  classical
  rw [linearIndependent_iff']
  intro s
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    intro g h i hi
    by_cases other : ∃ j ∈ s, i ≠ j
    · obtain ⟨j,hj,hij⟩ := other
      obtain ⟨r,hr⟩ := hd i j hij
      let a : ι → ℂ := fun k => g k * (z k r-z j r)
      have hall : ∑ k ∈ s, a k • v k = 0 := by
        calc
          _ = L r (∑ k ∈ s, g k • v k) - z j r • ∑ k ∈ s, g k • v k := by
              rw [map_sum, Finset.smul_sum, ← Finset.sum_sub_distrib]
              refine Finset.sum_congr rfl fun k _ => ?_
              dsimp [a]
              rw [map_smul, he, mul_sub, sub_smul, mul_smul, mul_smul, smul_comm (z j r) (g k)]
          _ = 0 := by rw [h, map_zero, smul_zero, sub_zero]
      have hcut : ∑ k ∈ s.erase j, a k • v k = 0 := by
        rw [Finset.sum_erase s (show a j • v j = 0 by simp [a])]
        exact hall
      have hz := ih _ (Finset.erase_ssubset hj) a hcut i (Finset.mem_erase.mpr ⟨hij,hi⟩)
      exact (mul_eq_zero.mp hz).resolve_right (sub_ne_zero.mpr hr)
    · have hsi : s = {i} := by
        ext k
        rw [Finset.mem_singleton]
        constructor
        · exact fun hk => Classical.byContradiction fun hki => other ⟨k,hk,Ne.symm hki⟩
        · exact fun hki => hki.symm ▸ hi
      rw [hsi, Finset.sum_singleton] at h
      exact (smul_eq_zero.mp h).resolve_right (hn i)

theorem bound64 {ι : Type} [Fintype ι] (v : ι → Fin 64 → ℂ)
    (z : ι → Fin 4 → ℂ) (L : Fin 4 → (Fin 64 → ℂ) →ₗ[ℂ] (Fin 64 → ℂ))
    (hn : ∀ i, v i ≠ 0) (hd : ∀ i j, i ≠ j → ∃ r, z i r ≠ z j r)
    (he : ∀ i r, L r (v i) = z i r • v i) :
    Fintype.card ι ≤ 64 := by
  have h := (separated v z L hn hd he).fintype_card_le_finrank
  rw [Module.finrank_fintype_fun_eq_card, Fintype.card_fin] at h
  exact h

end TrackBound
