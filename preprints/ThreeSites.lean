import SaddleDesign

/-!
# A single fitted parameter with exactly three necessary observations
A through C are total masses at -1,0,1 after the support restriction.
-/
open Finset
noncomputable section
namespace ThreeSites
open DesignGap
set_option maxHeartbeats 1800000

def W (s : ℝ) := 1+s-s^2/2
def r3 (x t : ℝ) :=
  x*(x-1)/2*W t - (1-x^2)*W (-2*t) + x*(x+1)/2*W (3*t)
def poly (A B C t : ℝ) :=
    A*(W t)^2 + B*(W (-2*t))^2 + C*(W (3*t))^2
def ev (D : Plan) (t : ℝ) := ∑ i,D.w i*(r3 (D.x i) t)^2
def A₀ (D : Plan) := ∑ i,D.w i*(D.x i*(D.x i-1)/2)
def B₀ (D : Plan) := ∑ i,D.w i*(1-(D.x i)^2)
def C₀ (D : Plan) := ∑ i,D.w i*(D.x i*(D.x i+1)/2)

theorem expansion (A B C t : ℝ) :
    poly A B C t = A+B+C + 2*(A-2*B+3*C)*t +
        (-A+8*B-27*C)*t^3 + (A+16*B+81*C)/4*t^4 := by
  unfold poly W
  ring

theorem exactFit (t : ℝ) :
    poly (5/10) (4/10) (1/10) t = 1+15/4*t^4 := by rw [expansion];ring

theorem strictFit (t : ℝ) (hn : t ≠ 0) :
    1 < poly (5/10) (4/10) (1/10) t := by
  rw [exactFit]
  linarith only [sq_pos_of_ne_zero (pow_ne_zero 2 hn)]

theorem initial {a b c : ℝ}
    (h : ∀ t : ℝ, 0 < t → t ≤ 1 → 0 ≤ a+b*t^2+c*t^3) : 0 ≤ a := by
  by_contra! k
  let d := 1+|a|+|b|+|c|
  have hd : 0 < d := by unfold d;positivity
  let t := -a/d
  have he : t*d= -a := div_mul_cancel₀ _ hd.ne'
  have ht : 0 < t := div_pos (neg_pos.mpr k) hd
  have hu : t ≤ 1 := by
    apply (div_le_iff₀ hd).mpr
    unfold d
    linarith only [neg_le_abs a, abs_nonneg b,abs_nonneg c]
  have u : t^2 ≤ t := by nlinarith
  have v : t^3 ≤ t := by linarith only [u,mul_le_mul_of_nonneg_right u ht.le]
  have b' : b*t^2 ≤ |b| * t := le_trans
    (mul_le_mul_of_nonneg_right (le_abs_self _) (sq_nonneg t))
    (mul_le_mul_of_nonneg_left u (abs_nonneg b))
  have c' : c*t^3 ≤ |c| * t := le_trans
    (mul_le_mul_of_nonneg_right (le_abs_self _) (pow_nonneg ht.le 3))
    (mul_le_mul_of_nonneg_left v (abs_nonneg c))
  have w : |b| * t+|c| * t < t*d := by
    conv_rhs => unfold d
    linarith only [mul_nonneg ht.le (abs_nonneg a),ht]
  linarith only [he,w,b',c',h t ht hu]

theorem odd {a b c : ℝ}
    (h : ∀ t, X t → 0 ≤ a*t+b*t^3+c*t^4) : a=0 ∧ b=0 := by
  have l : 0 ≤ a := by
    apply initial (b:=b) (c:=c)
    intro t ht hu
    apply nonneg_of_mul_nonneg_left _ ht
    linarith only [h t ⟨by linarith,hu⟩]
  have z : 0 ≤ -a := by
    apply initial (b:= -b) (c:=c)
    intro t ht hu
    apply nonneg_of_mul_nonneg_left _ ht
    linarith only [h (-t) ⟨by linarith,by linarith⟩]
  have ha : a=0 := by linarith
  subst a
  have lin : ∀ t, X t → 0 < t → 0 ≤ b+c*t := by
    intro t hx hp
    apply nonneg_of_mul_nonneg_left _ (pow_pos hp 3)
    linarith only [h t hx]
  have lin' : ∀ t, X t → 0 < t → 0 ≤ -b+c*t := by
    intro t hx hp
    apply nonneg_of_mul_nonneg_left _ (pow_pos hp 3)
    obtain ⟨e,f⟩ := hx
    linarith only [h (-t) ⟨by linarith,by linarith⟩]
  have b1 : 0 ≤ b := by
    apply initial (b:=c) (c:=0)
    intro t ht hu
    have j := lin (t^2) (by unfold X; constructor <;> nlinarith) (pow_pos ht 2)
    linarith
  have b2 : 0 ≤ -b := by
    apply initial (b:=c) (c:=0)
    intro t ht hu
    have j := lin' (t^2) (by unfold X; constructor <;> nlinarith) (pow_pos ht 2)
    linarith
  exact ⟨rfl,by linarith⟩

theorem force {A B C : ℝ} (h : A+B+C=1) (g : ∀ t, X t → 1 ≤ poly A B C t) :
    A=5/10 ∧ B=4/10 ∧ C=1/10 := by
  have e := odd (a:=2*(A-2*B+3*C)) (b:= -A+8*B-27*C) (c:=(A+16*B+81*C)/4)
    (by
      intro t ht
      have q := g t ht
      rw [expansion] at q
      linarith only [q,h])
  exact ⟨by linarith, by linarith, by linarith⟩

theorem deficit (x : ℝ) : 1 - (r3 x 0)^2 = 4*x^2*(1-x^2) := by
  unfold r3 W
  ring

theorem restrictSites (D : Plan) (h : 1 ≤ ev D 0) (i : Fin D.n) :
    D.w i=0 ∨ D.x i=0 ∨ D.x i=1 ∨ D.x i= -1 := by
  have e : ∀ j ∈ (univ : Finset (Fin D.n)), 0 ≤ D.w j*(1-(r3 (D.x j) 0)^2) := by
    intro j _
    rw [deficit]
    obtain ⟨l,u⟩ := D.inside j
    exact mul_nonneg (D.nonneg j) (mul_nonneg (by positivity) (by nlinarith))
  have q := single_le_sum e (mem_univ i)
  simp_rw [mul_sub,mul_one] at q
  rw [sum_sub_distrib,D.prob] at q
  have b : D.w i*(1-(r3 (D.x i) 0)^2)=0 := by
    have pos := e i (mem_univ i)
    unfold ev at h
    linarith only [pos,q,h]
  rw [deficit,show 1-(D.x i)^2=(1-D.x i)*(1+D.x i) by ring] at b
  rcases mul_eq_zero.mp b with u|u
  · exact Or.inl u
  rcases mul_eq_zero.mp u with v|v
  · exact Or.inr (Or.inl (by nlinarith))
  rcases mul_eq_zero.mp v with w|w
  · exact Or.inr (Or.inr (Or.inl (by linarith)))
  exact Or.inr (Or.inr (Or.inr (by linarith)))

theorem everyPlan (D : Plan) (h : ∀ t, X t → 1 ≤ ev D t) :
    A₀ D=5/10 ∧ B₀ D=4/10 ∧ C₀ D=1/10 := by
  apply force
  · unfold A₀ B₀ C₀
    rw [← sum_add_distrib,← sum_add_distrib]
    refine Eq.trans ?_ D.prob
    apply sum_congr rfl
    intro i _
    ring
  intro t ht
  apply le_trans (h t ht)
  unfold poly ev A₀ B₀ C₀
  rw [sum_mul,sum_mul,sum_mul,← sum_add_distrib,← sum_add_distrib]
  apply sum_le_sum
  intro i _
  rcases restrictSites D (h 0 (by unfold X;norm_num)) i with e|e|e|e <;>
    rw [e] <;> unfold r3 <;> exact le_of_eq (by ring)

def triple : Plan where
  n := 3
  x := ![-1,0,1]
  w := ![5/10,4/10,1/10]
  inside := by norm_num [Fin.forall_fin_succ,X]
  nonneg := by norm_num [Fin.forall_fin_succ]
  prob := by norm_num [Fin.sum_univ_succ]

theorem attains (t : ℝ) : ev triple t = 1+15/4*t^4 := by
  unfold ev triple
  simp [Fin.sum_univ_succ,r3,W]
  ring

theorem allUpper (D : Plan) : ev D 0 ≤ 1 := by
  unfold ev
  refine le_trans ?_ D.prob.le
  apply sum_le_sum
  intro i _
  have e : (r3 (D.x i) 0)^2 ≤ 1 := by
    obtain ⟨l,u⟩ := D.inside i
    rw [← sub_nonneg, deficit]
    exact mul_nonneg (by positivity) (by nlinarith)
  exact mul_le_of_le_one_right (D.nonneg i) e

#print axioms attains
#print axioms allUpper
#print axioms expansion
#print axioms exactFit
#print axioms strictFit
#print axioms initial
#print axioms odd
#print axioms force
#print axioms deficit
#print axioms restrictSites
#print axioms everyPlan
end ThreeSites
