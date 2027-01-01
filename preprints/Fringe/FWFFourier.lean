import FWFMixture
import Mathlib.Tactic.FieldSimp

/-! A finite phase grid can be supplied by its four vanishing moments.
The state and contrast assumptions are encoded separately. -/

namespace FWF
open scoped BigOperators ComplexConjugate

variable {L H : Type*} [Fintype L] [Fintype H]

structure Grid (L : Type*) [Fintype L] where
  w : L → ℂ
  unit : ∀ i, conj (w i) * w i = 1
  first : ∑ i, w i = 0
  second : ∑ i, (w i)^2 = 0
  third : ∑ i, (w i)^3 = 0
  fourth : ∑ i, (w i)^4 = 0

noncomputable def coeff (g : Grid L) (f : L → ℂ) :=
  (∑ j, f j * (g.w j)^2) / (Fintype.card L : ℂ)

theorem at_one (m u v z t w : ℂ) (h : conj w * w = 1) :
    (m+u*w+v*conj w+z*(conj w)^2+t*w^2)*w^2 =
      m*w^2+u*w^3+v*w+z+t*w^4 := by
  linear_combination (v*w+z*(conj w*w+1))*h

theorem recover [Nonempty L] (g : Grid L) (f : L → ℂ) (m u v z t : ℂ)
    (hyp : ∀ i, f i = m+u*g.w i+v*conj (g.w i)+z*(conj (g.w i))^2+t*(g.w i)^2) :
    coeff g f = z := by
  have h : ∀ j, f j * g.w j^2 =
      m*g.w j^2+u*g.w j^3+v*g.w j+z+t*g.w j^4 := by
    intro j
    rw [hyp]
    exact at_one m u v z t (g.w j) (g.unit j)
  unfold coeff
  simp_rw [h,Finset.sum_add_distrib,← Finset.mul_sum, g.first,g.second,g.third,g.fourth,
    Finset.sum_const,Finset.card_univ,nsmul_eq_mul]
  have hL : (Fintype.card L : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  field_simp

def Consistent (g : Grid L) (f : L → ℂ) (z : ℂ) : Prop :=
  ∃ m u v t : ℂ, ∀ i, f i = m+u*g.w i+v*conj (g.w i)+z*(conj (g.w i))^2+t*(g.w i)^2

theorem consistent_coeff [Nonempty L] (g : Grid L) (f : L → ℂ) (z : ℂ)
    (hf : Consistent g f z) : coeff g f = z := by
  obtain ⟨m,u,v,t,h⟩ := hf
  exact recover g f m u v z t h

theorem qutrit_grid [Nonempty L] (g : Grid L) (f₁ f₂ f₃ : L → ℂ)
    (a : H → Source (Fin 3) (Fin 2)) (p : H → ℝ)
    (z : H → Fin 3 → Fin 3 → ℂ)
    (hp : ∀ h, 0 ≤ p h) (psum : ∑ h, p h = 1) (hz : ∀ h i j, ‖z h i j‖ ≤ 1)
    (c₁ : Consistent g f₁ (tone a p z 0 1))
    (c₂ : Consistent g f₂ (tone a p z 1 2))
    (c₃ : Consistent g f₃ (tone a p z 0 2)) :
    2*(‖coeff g f₁‖+‖coeff g f₂‖+‖coeff g f₃‖) ≤ 4/3 := by
  rw [consistent_coeff _ _ _ c₁,consistent_coeff _ _ _ c₂,consistent_coeff _ _ _ c₃]
  exact Schmidt_two_ceiling a p z hp psum hz

#print axioms at_one
#print axioms recover
#print axioms consistent_coeff
#print axioms qutrit_grid

end FWF
