import FWFaceGram

noncomputable section
namespace FWFace
open Finset
set_option maxHeartbeats 1100000
variable {A ι : Type} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A]
    [Fintype ι]


variable [DecidableEq ι] {r : Row ι A}

variable (f : Form r)

/-- The comparison functional, without its constant denominator. -/
def Form.H : A →ₗ[ℂ] ℂ := (1+r.c) • (f.G 1 + f.G.flip 1) - f.h

theorem Form.H_eval (x : A) : f.H x = (1+r.c)*(f.G 1 x + f.G x 1) - f.h x := by
  simp [H,mul_add]

theorem Form.cell (j k : ι) :
    (1+2*r.c)*f.G (star (r.F j)) (r.F k) =
      f.H (star (r.F j) * r.F k) -
        (if j=k then (1+r.c)^2*(f.G 1 1 - f.z) else 0) := by
  have q (p : Prop) [Decidable p] (x : A) :
      f.G (if p then 1 else 0) x = if p then f.G 1 x else 0 := by
    by_cases h : p <;> simp [h]
  have w (p : Prop) [Decidable p] (x : A) :
      f.G x (if p then 1 else 0) = if p then f.G x 1 else 0 := by
    by_cases h : p <;> simp [h]
  have e := f.iso j k
  simp only [Row.U,map_sub,LinearMap.sub_apply,map_smul,LinearMap.smul_apply,
    smul_eq_mul,mul_sub,q,w,mul_ite,mul_zero,sum_sub_distrib,Fintype.sum_ite_eq,Fintype.sum_ite_eq',
    ← mul_sum] at e
  rw [f.new_tw] at e
  rw [f.H_eval]
  by_cases a : j=k <;> simp only [a, if_true, if_false] at e ⊢ <;>
    linear_combination (norm := (field_simp [r.cp];ring)) (1+r.c)^2 * e

theorem Form.fixed (hk : (Fintype.card ι:ℂ) ≠ 2) : f.G 1 1 = f.z := by
  have e := congrArg (fun h : ι → ℂ => ∑ i, h i) (funext (fun i => f.cell i i))
  simp only [if_true,sum_sub_distrib,sum_const,card_univ,nsmul_eq_mul] at e
  rw [← mul_sum,f.diag,← map_sum,r.new_left,map_smul,smul_eq_mul,f.H_eval,f.h_one] at e
  have t : ((Fintype.card ι:ℂ)-2) * ((1+2*r.c)*(f.G 1 1 - f.z)) = 0 := by
    linear_combination e - (f.G 1 1 - f.z) * r.kp
  exact sub_eq_zero.mp ((mul_eq_zero.mp ((mul_eq_zero.mp t).resolve_left (sub_ne_zero.mpr hk))).resolve_left r.tp)

omit [DecidableEq ι] in
theorem Row.full_star (r : Row ι A) (x : A) :
    ∃ a : ι → ℂ, ∑ i, a i • star (r.F i) = x := by
  obtain ⟨a,e⟩ := r.new_full (star x)
  exact ⟨fun i => star (a i),by simpa only [star_sum,star_smul,star_star] using congrArg star e⟩

theorem Form.factor (hk : (Fintype.card ι:ℂ) ≠ 2) (x y : A) :
    (1+2*r.c)*f.G x y = f.H (x*y) := by
  obtain ⟨a,rfl⟩ := r.full_star x
  obtain ⟨b,rfl⟩ := r.new_full y
  have t (j k : ι) : (1+2*r.c)*f.G (star (r.F j)) (r.F k) =
      f.H (star (r.F j)*r.F k) := by
    simpa only [f.fixed hk,sub_self,mul_zero,ite_self,sub_zero] using f.cell j k
  simp only [mul_sum,mul_smul_comm,sum_mul,smul_mul_assoc,
    map_sum,LinearMap.sum_apply,map_smul,LinearMap.smul_apply,smul_eq_mul]
  apply sum_congr rfl
  intro k _
  apply sum_congr rfl
  intro j _
  rw [mul_left_comm,mul_left_comm (1+2*r.c),t]

theorem Form.rigid (hk : (Fintype.card ι:ℂ) ≠ 2) (x y : A) :
    f.G x y = f.G 1 (x*y) := by
  apply mul_left_cancel₀ r.tp
  rw [f.factor hk,f.factor hk,one_mul]

#print axioms Form.H_eval
#print axioms Form.cell
#print axioms Form.fixed
#print axioms Row.full_star
#print axioms Form.factor
#print axioms Form.rigid

end FWFace
