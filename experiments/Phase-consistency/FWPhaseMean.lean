import FWPhasePoint

/-! Weighted finite laws. No independence or symmetry is assumed. -/
noncomputable section
namespace FWPhase
open Finset

variable {Ω : Type*} [Fintype Ω]

def avg (p f : Ω → ℝ) := ∑ i, p i*f i

theorem avg_add (p f g : Ω → ℝ) : avg p (fun i => f i+g i)=avg p f+avg p g := by
  simp only [avg,mul_add,Finset.sum_add_distrib]

theorem avg_sub (p f g : Ω → ℝ) : avg p (fun i => f i-g i)=avg p f-avg p g := by
  simp only [avg,mul_sub,Finset.sum_sub_distrib]

theorem avg_scale (p f : Ω → ℝ) (t : ℝ) : avg p (fun i => t*f i)=t*avg p f := by
  unfold avg
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem avg_const (p : Ω → ℝ) (hp : ∑ i, p i=1) (t : ℝ) :
    avg p (fun _ => t)=t := by
  unfold avg
  rw [← Finset.sum_mul,hp,one_mul]

theorem avg_le (p f g : Ω → ℝ) (hp : ∀ i, 0≤p i) (le : ∀ i, f i≤g i) :
    avg p f≤avg p g := by
  exact Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (le i) (hp i))

theorem avg_point (p : Ω → ℝ) (a b t u v : Ω → V) (r h : ℝ)
    (hp : ∀ i, 0≤p i) (hn : ∑ i, p i=1)
    (hr : 2*r^2=1) (hh : 0<h)
    (ha : ∀ i, sq (a i)=1) (hb : ∀ i, sq (b i)=1) (ht : ∀ i, sq (t i)=1)
    (hu : ∀ i, sq (u i)≤1) (hv : ∀ i, sq (v i)=1) :
    gap (avg p fun i => dot (u i) (v i)) (avg p fun i => sq (u i))
      (avg p fun i => dot (a i) (b i))
      (avg p fun i => dot (v i) (pair (a i) (b i)))
      (avg p fun i => dot (u i) (pair (a i) (b i))) ≤
    7/3*(h*avg p (fun i => dev r (a i) (b i) (t i))+1/h) := by
  have e := avg_le p _ _ hp fun i =>
    point r h (a i) (b i) (t i) (u i) (v i) hr hh (ha i) (hb i) (ht i) (hu i) (hv i)
  unfold gap at e ⊢
  simp only [avg_add,avg_sub,avg_scale,avg_const p hn] at e
  exact e

theorem avg_dev (p : Ω → ℝ) (a b t : Ω → V) (r ε : ℝ)
    (hn : ∑ i, p i=1) (hr : 2*r^2=1)
    (ha : ∀ i, sq (a i)=1) (hb : ∀ i, sq (b i)=1) (ht : ∀ i, sq (t i)=1)
    (hab : avg p (fun i => dot (a i) (turn (b i)))=0)
    (hta : avg p (fun i => dot (t i) (a i))=r*(1-ε))
    (htb : avg p (fun i => dot (t i) (turn (b i)))=r*(1-ε)) :
    avg p (fun i => dev r (a i) (b i) (t i))=2*ε := by
  have e : (fun i => dev r (a i) (b i) (t i)) =
      fun i => 2+dot (a i) (turn (b i))-2*r*(dot (t i) (a i)+dot (t i) (turn (b i))) :=
    funext fun i => dev_expand r (a i) (b i) (t i) hr (ha i) (hb i) (ht i)
  rw [e]
  simp only [avg_add,avg_sub,avg_scale,avg_const p hn,hab,hta,htb]
  linear_combination (2*ε-2)*hr

#print axioms avg_add
#print axioms avg_sub
#print axioms avg_scale
#print axioms avg_const
#print axioms avg_le
#print axioms avg_point
#print axioms avg_dev

end FWPhase
