import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/-! Algebra used in the six-site exclusion and the sensitivity test.
The per-axis support inequalities and numerical enclosures are inputs.
No file access, numerical oracle, or assumption of a covariance law. -/
namespace TwinDual
noncomputable section
set_option maxHeartbeats 2400000

theorem newton (r t x : ℝ) (e : x^2*(1+r^2-2*r*t)=1) :
    (1-r*t)*x^3 = (x+(1-r^2)*x^3)/2 ∧
    (3*(1-r*t)^2*x^5-x^3)/2 =
      (3*x+(2-6*r^2)*x^3+3*(1-r^2)^2*x^5)/8 := by
  have q : 2*(1-r*t)*x^2 = 1+(1-r^2)*x^2 := by linarith only [e]
  constructor
  · linarith only [congrArg (fun z : ℝ => z*x) q]
  · linarith only [congrArg (fun z : ℝ => z^2*x) q]

theorem levels (k l u v γ δ a : ℝ)
    (he : v = γ*u) (hd : (2-γ*(k+l))*δ = k-l)
    (ha : 2*a = 1+γ*δ) :
    (a*k-(1-a)*l = δ) ∧
    a*(u-k*v)+(1-a)*(-u+l*v)=0 := by
  have e : a*k-(1-a)*l = δ := by
    linarith only [hd,congrArg (fun z : ℝ => z*(k+l)) ha]
  refine ⟨e,?_⟩
  linarith only [congrArg (fun z : ℝ => z*v) e,congrArg (fun z : ℝ => z*u) ha,
                 congrArg (fun z : ℝ => z*δ) he]

theorem tangent_loss (H H₀ c m d : ℝ) (hc : 0 < c)
    (hs : H₀ + m*d + c*d^2/2 ≤ H) :
    H₀ - m^2/(2*c) ≤ H := by
  suffices e : H₀-H ≤ m^2/(2*c) by linarith only [e]
  rw [le_div_iff₀ (by positivity)]
  linarith only [sq_nonneg (m+c*d),mul_le_mul_of_nonneg_left hs hc.le]

theorem eliminate (n f g a b A B F G C D p q k : ℝ)
    (hf : a+C+p = n*f) (hg : b+D+q = n*g)
    (h : a-A = k*(b-B)) :
    (p-k*q) + (C-k*D) - (n-6)*(F-k*G) =
    (n*f-A-(n-6)*F) - k*(n*g-B-(n-6)*G) := by
  linarith only [hf,congrArg (fun z : ℝ => k*z) hg,h]

variable {α β : Type*} [Fintype α] [Fintype β]

theorem axis (z H₀ L e B c Y : ℝ) (t H : β → ℝ) (hp : 0 < L)
    (hs : ∀ i, H₀+L*(t i ^ 2-z)-e ≤ H i)
    (hc : c ≤ Y) (hb : (∑ i, H i) + Y - Fintype.card β * H₀ ≤ B) :
    (∑ i, (t i^2-z)) ≤ (B-c+Fintype.card β * e)/L := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => hs i)
  simp only [Finset.sum_sub_distrib,Finset.sum_add_distrib,Finset.sum_const,
    Finset.card_univ,nsmul_eq_mul, ← Finset.mul_sum] at h
  rw [Finset.sum_sub_distrib,Finset.sum_const,Finset.card_univ,nsmul_eq_mul,le_div_iff₀ hp]
  linarith only [h,hb,hc]

theorem no_fit (t : α → β → ℝ) (z B : α → ℝ)
    (hs : ∀ i, ∑ j, (t j i)^2 = 1) (hz : ∑ j, z j = 1)
    (h : ∀ j, ∑ i, (t j i ^ 2-z j) ≤ B j)
    (hB : ∑ j, B j < 0) : False := by
  have a := Finset.sum_le_sum (s := Finset.univ) (fun j _ => h j)
  rw [Finset.sum_comm] at a
  have k (i : β) : ∑ j, (t j i ^ 2-z j) = 0 := by
    rw [Finset.sum_sub_distrib,hs,hz,sub_self]
  simp only [k,Finset.sum_const_zero] at a
  exact (not_lt.mpr a) hB

theorem radius (R T V : ℝ) (w v u : α → ℝ)
    (hp : 0 < R) (hv : 0 < V)
    (h : ∑ j, v j ^ 2 = V^2) (ha : ∑ j, u j ^ 2 ≤ R^2) :
    (∑ j, (w j*u j-T*w j*v j/V)) ≤
      ((R-T)*(∑ j, w j*v j)+R*(∑ j, (w j-v j)^2)/2)/V := by
  have point (j : α) :
      2*R*V*(w j*u j) ≤ R^2*w j^2+V^2*u j^2 := by
    linarith only [sq_nonneg (R*w j-V*u j)]
  have p := Finset.sum_le_sum (s := Finset.univ) (fun j _ => point j)
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum] at p
  have bound := mul_le_mul_of_nonneg_left ha (sq_nonneg V)
  have expansion (j : α) :
      (w j-v j)^2 = w j^2 - 2*(w j*v j) + v j^2 := by ring
  have aux : ∑ j, T*w j*v j/V = T*(∑ j, w j*v j)/V := by
    simp only [div_eq_mul_inv,Finset.mul_sum,Finset.sum_mul,mul_assoc]
  rw [Finset.sum_sub_distrib,aux]
  simp only [expansion,Finset.sum_add_distrib,Finset.sum_sub_distrib,
    ← Finset.mul_sum,h]
  rw [le_div_iff₀ hv,sub_mul,div_mul_cancel₀ _ hv.ne']
  apply le_of_mul_le_mul_left _ hp
  linarith only [p,bound]

#print axioms TwinDual.newton
#print axioms TwinDual.levels
#print axioms TwinDual.tangent_loss
#print axioms TwinDual.eliminate
#print axioms TwinDual.axis
#print axioms TwinDual.no_fit
#print axioms TwinDual.radius
end
end TwinDual
