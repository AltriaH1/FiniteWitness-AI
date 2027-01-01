import FWFaceReflection

noncomputable section
namespace FWFace
open Finset
set_option maxHeartbeats 1100000
variable {A ι : Type} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A]
    [Fintype ι]


variable [DecidableEq ι] (r : Row ι A)

theorem Row.sq (j k : ι) : ∑ i, r.U j i * r.U i k = if j=k then 1 else 0 := by
  have a : ∑ i, star (r.F j)*r.F i*(star (r.F i)*r.F k) =
      (2*(1+r.c)) • (star (r.F j)*r.F k) := by
    simp only [mul_assoc]
    simp_rw [← mul_assoc (r.F _) (star (r.F _))]
    rw [← mul_sum,← sum_mul,r.new_right,smul_mul_assoc,one_mul,mul_smul_comm]
  simp only [Row.U, sub_mul,mul_sub,ite_mul,mul_ite,mul_zero,zero_mul,mul_one,one_mul,
    sum_sub_distrib,Fintype.sum_ite_eq,Fintype.sum_ite_eq',smul_mul_assoc,
    mul_smul_comm,smul_sub,← smul_sum,a]
  simp only [smul_smul,show (1+r.c)⁻¹*((1+r.c)⁻¹*(2*(1+r.c))) =
      (1+r.c)⁻¹+(1+r.c)⁻¹ by field_simp [r.cp];ring,add_smul]
  abel

theorem Row.read_right (i : ι) : ∑ j, r.v j • r.U j i = -r.B i := by
  have a := congrArg star (r.read i)
  simpa only [star_sum,star_smul,r.vr,r.mirror,star_neg,star_star] using a

/-- Take a scalar entry of L(x*)* L(y), bilinear in x and y. -/
structure Form where
  G : A →ₗ[ℂ] A →ₗ[ℂ] ℂ
  h : A →ₗ[ℂ] ℂ
  z : ℂ
  iso : ∀ j k, ∑ i, G (r.U j i) (r.U i k) = if j=k then z else 0
  tw : ∀ x y, ∑ i, G (x*r.B i) (star (r.B i)*y) = h (x*y)
  swap : ∑ i, G (star (r.B i)) (r.B i) = ∑ i, G (r.B i) (star (r.B i))

variable {r} (f : Form r)

theorem Form.read : ∑ i, f.G (r.B i) (star (r.B i)) = f.z := by
  have e : ∑ i, f.G (∑ j, r.v j • r.U j i) (∑ k, r.v k • r.U i k) = f.z := by
    simp only [map_sum,LinearMap.sum_apply,map_smul,LinearMap.smul_apply,smul_eq_mul]
    rw [sum_comm]
    simp_rw [← mul_sum]
    have q (j : ι) : ∑ i, ∑ k, r.v k * f.G (r.U k i) (r.U i j) = r.v j * f.z := by
      rw [sum_comm]
      simp only [← mul_sum,f.iso,mul_ite,mul_zero,Fintype.sum_ite_eq']
    simp_rw [q,← mul_assoc]
    rw [← sum_mul,r.norm,one_mul]
  simpa only [r.read_right,r.read,map_neg,LinearMap.neg_apply,neg_neg] using e

theorem Form.h_one : f.h 1 = f.z := by
  have a := f.tw 1 1
  simpa only [one_mul,mul_one,f.read] using a.symm

theorem Form.new_tw (x y : A) :
    ∑ i, f.G (x*r.F i) (star (r.F i)*y) = f.h (x*y) + (1+2*r.c)*f.G x y := by
  have a : ∑ i, r.v i * f.G (x*r.B i) y = r.c * f.G x y := by
    have e := congrArg (fun u : A => f.G (x*u) y) r.middle
    simpa only [mul_sum,mul_smul_comm,mul_one,map_sum,map_smul,LinearMap.sum_apply,
      LinearMap.smul_apply,smul_eq_mul] using e
  have b : ∑ i, r.v i * f.G x (star (r.B i)*y) = r.c * f.G x y := by
    have e := congrArg (fun u : A => f.G x (u*y)) r.middle_star
    simpa only [sum_mul,smul_mul_assoc,one_mul,map_sum,map_smul,smul_eq_mul] using e
  simp only [Row.F,star_add,star_smul,r.vr,star_one,mul_add,add_mul,smul_mul_assoc,
    mul_smul_comm,mul_one,one_mul,map_add,LinearMap.add_apply,map_smul,LinearMap.smul_apply,
    smul_eq_mul,sum_add_distrib,f.tw,a,b]
  simp_rw [← mul_assoc (r.v _) (r.v _)]
  rw [← sum_mul,r.norm]
  ring

theorem Form.diag : ∑ j, f.G (star (r.F j)) (r.F j) =
    f.z + (1+2*r.c)*f.G 1 1 := by
  have a := congrArg (fun u => f.G u 1) r.middle_star
  have b := congrArg (fun u => f.G 1 u) r.middle
  simp only [map_sum,LinearMap.sum_apply,map_smul,LinearMap.smul_apply,smul_eq_mul] at a b
  simp only [Row.F,star_add,star_smul,r.vr,star_one,map_add,LinearMap.add_apply,map_smul,
    LinearMap.smul_apply,smul_eq_mul,mul_add,sum_add_distrib,a,b,f.swap,f.read]
  simp_rw [← mul_assoc (r.v _) (r.v _)]
  rw [← sum_mul,r.norm]
  ring

#print axioms Row.sq
#print axioms Row.read_right
#print axioms Form.read
#print axioms Form.h_one
#print axioms Form.new_tw
#print axioms Form.diag

end FWFace
