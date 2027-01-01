import FWPhaseParityRegular

/-! From the phase data of each group to expected absolute errors.
All hypotheses involve unit lengths or bounds on second moments.
The same finite probability measure is used for every group. -/
noncomputable section
namespace FWPhase
open Finset
set_option maxHeartbeats 1000000

variable {Ω : Type*} [Fintype Ω]

theorem par_add (p f g : Ω → ℝ) :
    expParity p (fun w => f w+g w)=expParity p f+expParity p g := by
  simp only [expParity,mul_add,Finset.sum_add_distrib]

theorem par_mul (p f : Ω → ℝ) (a : ℝ) :
    expParity p (fun w => a*f w)=a*expParity p f := by
  unfold expParity
  rw [Finset.mul_sum]
  exact sum_congr rfl fun i _ => mul_left_comm _ _ _

theorem par_div (p f : Ω → ℝ) (a : ℝ) :
    expParity p (fun w => f w/a)=expParity p f/a := by
  unfold expParity
  simp only [div_eq_mul_inv,Finset.sum_mul,mul_assoc]

theorem par_const (p : Ω → ℝ) (hn : ∑ w,p w=1) (a : ℝ) :
    expParity p (fun _ => a)=a := by
  unfold expParity
  rw [← Finset.sum_mul,hn,one_mul]

def parLoss (p z : Ω → ℝ) := expParity p (fun w => |z w-signChoice (z w)|)

theorem sign_invariant (x z : ℝ) (h : z=x ∨ z= -x) :
    |z-signChoice z| = |x-signChoice x| := by
  rcases h with h|h
  · rw [h]
  rw [h]
  unfold signChoice
  split <;> split
  · next g f => have e : x=0 := by linarith
                rw [e,neg_zero]
  · rw [show -x-1= -(x- -1) by ring,abs_neg]
  · rw [show -x- -1= -(x-1) by ring,abs_neg]
  · exfalso; linarith

def fourData (p Z : Ω → ℝ) (m : ℝ) : Prop :=
  ∃ x y z w a b c d : Ω → ℝ,
    (∀ i, (x i)^2+(y i)^2=1) ∧
    (∀ i, (z i)^2+(w i)^2=1) ∧
    (∀ i, (a i)^2+(b i)^2=1) ∧
    (∀ i, (c i)^2+(d i)^2=1) ∧
    (∀ i, Z i=x i+z i-1 ∨ Z i= -(x i+z i-1)) ∧
    expParity p (fun i => oneCost (x i) (y i) (z i) (w i) (a i) (b i)+
      twoCost (x i) (y i) (z i) (w i) (c i) (d i)) ≤ (1/50000000)/m ∧
    expParity p (fun i => testF (x i) (y i) (z i) (w i)) ≤ (1/40000000)/m

theorem four_loss (p Z : Ω → ℝ) (m : ℝ) (hm : 0<m) (hp : ∀ i,0≤p i)
    (data : fourData p Z m) : parLoss p Z ≤ (1/1000)/m := by
  obtain ⟨x,y,z,w,a,b,c,d,h₁,h₂,h₃,h₄,h₅,h₆,h₇⟩ := data
  have h := exp_parity_mono p _ _ hp fun i =>
    (sign_invariant _ (Z i) (h₅ i)).le.trans
      (quadruple_rounding _ _ _ _ _ _ _ _ (h₁ i) (h₂ i) (h₃ i) (h₄ i))
  rw [par_add,par_mul,par_mul] at h
  refine h.trans ?_
  have bnd : 28800*((1/50000000)/m)+2*((1/40000000)/m) ≤ (1/1000)/m := by
    rw [← mul_div_assoc,← mul_div_assoc (2:ℝ),← add_div]
    exact div_le_div_of_nonneg_right (by norm_num) hm.le
  linarith only [bnd,h₆,h₇]

def threeData (p x : Ω → ℝ) : Prop :=
  ∃ (y a b u v : Ω → ℝ) (c s t : ℝ), 0<t ∧ s^2=t ∧ c^2+t=1 ∧ 1/2≤c ∧
    (∀ i, (a i)^2+(b i)^2=1) ∧
    (∀ i, (u i-s*y i)^2+(v i+s*x i)^2=1) ∧
    (∀ i, (u i+s*y i)^2+(v i-s*x i)^2=1) ∧
    expParity p (fun i => parErr (u i) (v i) c (a i) (b i)/t^2) ≤ 4/100000000 ∧
    expParity p (fun i => parErr (u i) (v i) c (a i) (b i)) ≤ 1/1000000000000 ∧
    expParity p (fun i => parRef (a i) (b i)) ≤ 1/100000000 ∧
    expParity p (fun i => parNorm (x i) (y i)) ≤ 4

theorem three_loss (p x : Ω → ℝ) (hp : ∀ i,0≤p i) (hn : ∑ i,p i=1)
    (data : threeData p x) : parLoss p x ≤ 1/1000 := by
  obtain ⟨y,a,b,u,v,c,s,t,ht,hs,hc,hp',ha,hu,hv,he,he',hr,hm⟩ := data
  have h i := triple_unit (u i) (v i) (x i) (y i) s t ht hs (hu i) (hv i)
  have g := exp_parity_mono p _ _ hp fun i =>
    triple_rounding (u i) (v i) _ _ _ _ c t (ha i) hc ht hp' (h i).1 (h i).2
  rw [par_add,par_add,par_mul,par_const _ hn,par_add,par_add,par_mul,par_mul,par_div,par_div] at g
  rw [par_div] at he
  unfold parLoss
  linarith only [g,he,he',hr,hm]

#print axioms par_add
#print axioms par_mul
#print axioms par_div
#print axioms par_const
#print axioms sign_invariant
#print axioms four_loss
#print axioms three_loss

end FWPhase
