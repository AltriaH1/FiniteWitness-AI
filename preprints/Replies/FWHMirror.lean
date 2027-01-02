import Mathlib.Data.Complex.Basic
import FWHCutoff
namespace FWH
open scoped BigOperators ComplexConjugate
/-! Finite matrix steps in the filtered reflection proof.
Indices are ordered pairs. The star denotes scalar complex conjugation. -/

variable {ι : Type} [Fintype ι]

noncomputable def symEntry (F G S : ι → ι → ℂ) (x y : ι × ι) : ℂ :=
  conj (F x.1 y.1 * S y.1 x.2) * (G x.2 y.2 * S y.2 x.1)

omit [Fintype ι] in
theorem mirror_exchange (F G S : ι → ι → ℂ)
    (hf : ∀ i j, conj (F i j) = F j i)
    (hg : ∀ i j, conj (G i j) = G j i)
    (hs : ∀ i j, S i j = S j i) (x y : ι × ι) :
    conj (symEntry F G S x y) = symEntry F G S y x := by
  unfold symEntry
  rw [map_mul, starRingEnd_self_apply, map_mul, map_mul, hf, hg, hs y.1 x.2, hs y.2 x.1]
  ring

theorem mirror_real (F G S : ι → ι → ℂ)
    (hf : ∀ i j, conj (F i j) = F j i)
    (hg : ∀ i j, conj (G i j) = G j i)
    (hs : ∀ i j, S i j = S j i) :
    (∑ x : ι × ι, ∑ y : ι × ι, symEntry F G S x y).im = 0 := by
  apply Complex.conj_eq_iff_im.mp
  simp only [map_sum, mirror_exchange F G S hf hg hs]
  exact Finset.sum_comm

theorem mirror_factors (F G S : ι → ι → ℂ) (x : ι × ι) :
    (∑ y : ι × ι, symEntry F G S x y) =
     conj (∑ j, F x.1 j * S j x.2) * (∑ k, G x.2 k * S k x.1) := by
  rw [Fintype.sum_prod_type, map_sum, Finset.sum_mul]
  simp only [Finset.mul_sum, symEntry]

theorem mirror_global (F G S : ι → ι → ℂ)
    (hf : ∀ i j, conj (F i j) = F j i)
    (hg : ∀ i j, conj (G i j) = G j i)
    (hs : ∀ i j, S i j = S j i) :
    (∑ x : ι × ι, conj (∑ j, F x.1 j * S j x.2) * (∑ k, G x.2 k * S k x.1)).im = 0 := by
  simp_rw [← mirror_factors]
  exact mirror_real F G S hf hg hs

theorem mirror_diagonal (a b u v : ℝ) (ha : a^2 = u)
    (hu : 0 < u) (hv : 0 < v) (x y t : ℝ) :
    2*a*((a*x+b*y)/(u+v))-x-t*(a*b*y) =
      (u-v)/(u+v)*x+(a*b)*(2/(u+v)-t)*y := by
  field_simp
  linear_combination 2*x*ha

theorem mirror_project (a b : ℝ) (hu : 0 < a^2+b^2) (x y : ℝ) :
    let z := (a*x+b*y)/(a^2+b^2)
    (a*z)^2+(b*z)^2+(x-a*z)^2+(y-b*z)^2=x^2+y^2 := by
  dsimp
  field_simp
  ring

theorem mirror_rows (u v a b K x y : ℝ) (hu : 1 ≤ u) (hv : 1 ≤ v)
    (hU : u ≤ K) (hV : v ≤ K) (ha : a^2 = u) (hb : b^2=v) :
    let d := (u-v)/(u+v)
    let t := (a*b)*(2/(u+v)-2/(K+1))
    (d*x+t*y)^2+(t*x-d*y)^2 ≤ ((K-1)/(K+1))^2*(x^2+y^2) := by
  dsimp
  rw [cutoff_reflection]
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  exact cutoff_norm hu hv hU hV (by rw [mul_pow, ha, hb])

theorem mirror_sum (A B : ι → ι → ℝ) (s : ℝ)
    (h : ∀ i j, A i j + A j i ≤ s*(B i j + B j i)) :
    ∑ i, ∑ j, A i j ≤ s*∑ i, ∑ j, B i j := by
  have g : ∑ i, ∑ j, (A i j + A j i) ≤ ∑ i, ∑ j, s*(B i j + B j i) :=
    Finset.sum_le_sum (fun i _ => Finset.sum_le_sum (fun j _ => h i j))
  simp only [← Finset.mul_sum, Finset.sum_add_distrib] at g
  have h1 : (∑ i, ∑ j, A j i) = ∑ i, ∑ j, A i j := Finset.sum_comm
  have h2 : (∑ i, ∑ j, B j i) = ∑ i, ∑ j, B i j := Finset.sum_comm
  rw [h1,h2] at g
  linarith

#print axioms mirror_exchange
#print axioms mirror_real
#print axioms mirror_factors
#print axioms mirror_global
#print axioms mirror_diagonal
#print axioms mirror_project
#print axioms mirror_rows
#print axioms mirror_sum

end FWH
