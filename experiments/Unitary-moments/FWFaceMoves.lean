import FWFacePlane

noncomputable section
namespace FWProbe
open Finset
set_option maxHeartbeats 900000
variable {ι : Type} [Fintype ι]

structure Frame (ι : Type) where
  C : ι → ι → ℝ
  symm : ∀ i j, C i j = C j i
  hollow : ∀ i, C i i = 0
  sign : ∀ i j, i ≠ j → C i j*C i j = 1

def score (F : Frame ι) (z : ι → V) : ℝ :=
  ∑ i, ∑ j, F.C i j * ip (z i) (z j)

def slope (F : Frame ι) (z v : ι → V) : ℝ :=
  ∑ i, ∑ j, F.C i j * (ip (z i) (v j) + ip (v i) (z j))

theorem along (F : Frame ι) (z v : ι → V) (t : ℝ) :
    score F (fun i => step (z i) (v i) t) =
    score F z + slope F z v*t + score F v*t^2 := by
  simp only [score,slope,step_ip,mul_add,← mul_assoc,sum_add_distrib,sum_mul,add_mul]

variable [DecidableEq ι]

def single (i : ι) (v : V) (k : ι) : V := if k=i then v else 0

def pair (F : Frame ι) (i j : ι) (v : V) (k : ι) : V :=
  if k=i then v else if k=j then scale (F.C i j) v else 0

theorem single_score (F : Frame ι) (i : ι) (v : V) :
    score F (single i v) = 0 := by
  have f (x : V) (k : ι) : ip (single i v k) x = if k=i then ip v x else 0 := by
    by_cases h : k=i <;> simp [single,h,zero_ip]
  have j (k : ι) (x : V) : ip x (single i v k) = if k=i then ip x v else 0 := by
    by_cases h : k=i <;> simp [single,h,ip_zero]
  simp only [score,j,f,mul_ite,mul_zero,Fintype.sum_ite_eq',F.hollow,zero_mul]

theorem pair_score (F : Frame ι) (i j : ι) (h : i ≠ j) (v : V) :
    score F (pair F i j v) = 2*sq v := by
  let u := scale (F.C i j) v
  let w := pair F i j v
  have wi : w i = v := by simp [w,pair]
  have wj : w j = u := by simp [w,pair,h.symm,u]
  have f (k : ι) (x : V) : ip x (w k) =
      (if k=i then ip x v else 0) + (if k=j then ip x u else 0) := by
    by_cases e : k=i
    · subst k
      simp [wi,h]
    by_cases a : k=j
    · subst k
      simp [wj,h.symm]
    simp [w,pair,e,a,ip_zero]
  have g (k : ι) (x : V) : ip (w k) x =
      (if k=i then ip v x else 0) + (if k=j then ip u x else 0) := by
    rw [ip_comm,f,ip_comm x v,ip_comm x u]
  have e : F.C i j * ip v u = sq v := pair_ip _ (F.sign i j h)
  change score F w = _
  unfold score
  simp only [f,g,mul_add,mul_ite,mul_zero,sum_add_distrib,Fintype.sum_ite_eq',
    F.hollow,zero_mul,add_zero,zero_add]
  rw [F.symm j i,ip_comm u v,e]
  ring

theorem fill_one (F : Frame ι) (z : ι → V) (i : ι) (u : ℝ) (hu : 0 ≤ u) :
    ∃ y : ι → V, score F z ≤ score F y ∧
      ∀ k, sq (y k) = sq (z k) + if k=i then u else 0 := by
  let v : V := (1,0)
  have hv : 0 < sq v := by norm_num [sq,v,ip]
  obtain ⟨t,ht,he⟩ := choose_step _ (ip (z i) v) u (slope F z (single i v)) hv hu
  refine ⟨fun k => step (z k) (single i v k) t,?_,?_⟩
  · rw [along,single_score]
    linarith
  · intro k
    by_cases e : k=i
    · subst k
      simp only [single,ite_true,step_sq,he]
    · simp [single,e,zero_step]

theorem fill_pair (F : Frame ι) (z : ι → V) (i j : ι) (h : i ≠ j) (u : ℝ)
    (hu : 0 ≤ u) : ∃ y : ι → V, score F z + 2*u ≤ score F y ∧
      ∀ k, sq (y k) = sq (z k) + if k=i ∨ k=j then u else 0 := by
  obtain ⟨v,hv,hn⟩ := normal (z i) (z j) (F.C i j)
  obtain ⟨t,ht,he⟩ := choose_step _ (ip (z i) v) u
    (slope F z (pair F i j v) - 4*ip (z i) v) hv hu
  refine ⟨fun k => step (z k) (pair F i j v k) t,?_,?_⟩
  · rw [along,pair_score _ _ _ h]
    linarith
  · intro k
    by_cases e : k=i
    · subst k
      simp [pair,step_sq,he]
    by_cases a : k=j
    · subst k
      simp only [pair,if_neg h.symm, ite_true,step_sq,scale_norm _ (F.sign i j h),
        ← hn,he,or_true]
    simp [e,a,pair,zero_step]

#print axioms along
#print axioms single_score
#print axioms pair_score
#print axioms fill_one
#print axioms fill_pair

end FWProbe
