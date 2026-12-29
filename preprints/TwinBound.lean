import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! Direct exclusion at the two opposite sites, independent of any root
finder, implicit function theorem or interval code. The scaled directional
cosine s is 2 r times the cosine to the first site. Thus s changes sign
at the other site. The coordinate x is observer radius / distance.
All constants in this file are rational. -/
namespace TwinBound
noncomputable section
set_option maxHeartbeats 3000000

def r : ℝ := 1750/1751
def c : ℝ := 1-r^2
def d : ℝ := 1+r^2
def z : ℝ := 707309/1000000
def X : ℝ := 10111777286/10000000
def a : ℝ := 3538563/10000000
def b : ℝ := 886158/10000000
def force (x : ℝ) := (x+c*x^3)/2
def tide (x : ℝ) := (3*x+(6*c-4)*x^3+3*c^2*x^5)/8
def P : ℝ := z^3*(1+3*c*z^2)/4
def Q : ℝ := z^3*(3+(18*c-12)*z^2+15*c^2*z^4)/16
def C : ℝ := force z + P * (1/z^2-d)
def D : ℝ := tide z + Q * (1/z^2-d)
def site (x s : ℝ) : Prop :=
  1/2 ≤ x ∧ -2 ≤ s ∧ s ≤ 2 ∧ x^2*(d-s) = 1

def h (x : ℝ) := x + z/2
def k (x : ℝ) := x^3+2*z*x^2+3*z^2*x+3*z^3/2
def m (x : ℝ) :=
  x^5+2*z*x^4+3*z^2*x^3+4*z^3*x^2+5*z^4*x+5*z^5/2
def gap (x : ℝ) := 4-6*c-3*c^2*(x^2+2*z^2)

theorem kernels {x : ℝ} (hx : 1/2 ≤ x) (hb : x ≤ 980) :
    3*h x + (6*c-4)*k x + 3*c^2*m x ≤ 0 := by
  have hp : 0 ≤ x := by linarith
  have hz : 0 ≤ z := by norm_num [z]
  have hh : 0 ≤ h x := by unfold h; positivity
  have g : m x ≤ (x^2+2*z^2)*k x := by
    have hid : (x^2+2*z^2)*k x - m x =
        2*z^2*x^3 + 3*z^3*x^2/2 + z^4*x + z^5/2 := by unfold k m; ring
    apply sub_nonneg.mp
    rw [hid]
    positivity
  have f : (x^2+3*z^2)*h x ≤ k x := by
    have hid : k x - (x^2+3*z^2)*h x = 3*z*x^2/2 := by unfold h k; ring
    apply sub_nonneg.mp
    rw [hid]
    positivity
  have out : 3*h x ≤ gap x * k x := by
    by_cases hs : x ≤ 5
    · have hu := pow_le_pow_left₀ hp hs 2
      have lb : 3 ≤ gap x := by
        norm_num [gap,z,c,r]
        norm_num at hu
        linarith only [hu]
      have hk : h x ≤ k x := by
        have e : 1 ≤ x^2+3*z^2 := by norm_num [z]; nlinarith [sq_nonneg x]
        exact le_trans (by simpa using mul_le_mul_of_nonneg_right e hh) f
      exact mul_le_mul lb hk hh (by linarith)
    · have hu := pow_le_pow_left₀ hp hb 2
      have lb : 1/5 ≤ gap x := by
        norm_num [gap,z,c,r]
        norm_num at hu
        linarith only [hu]
      have hk : 25*h x ≤ k x := by
        have e : 25 ≤ x^2+3*z^2 := by nlinarith [sq_nonneg z]
        exact (mul_le_mul_of_nonneg_right e hh).trans f
      have big := mul_le_mul lb hk (by positivity) (by linarith)
      linarith only [big,hh]
  have cut := mul_le_mul_of_nonneg_left g (show 0 ≤ 3*c^2 by positivity)
  unfold gap at out
  linarith only [out, cut]

theorem tangent {x s : ℝ} (hs : site x s) (hb : x ≤ 980) :
    a+P*s ≤ force x ∧ tide x ≤ b+Q*s := by
  obtain ⟨hx,_,_,eq⟩ := hs
  have hp : 0 < x := by linarith
  have hx2 : 0 < x^2 := by positivity
  have hz : 0 < z := by norm_num [z]
  have hc : 0 < c := by norm_num [c,r]
  have lo : a ≤ C := by norm_num [a,C,force,P,z,c,r,d]
  have hi : D ≤ b := by norm_num [b,D,tide,Q,z,c,r,d]
  have exchange : x^2*s = d*x^2-1 := by linarith only [eq]
  have f0 : x^2*C + P*(d*x^2-1) =
      x^2*force x - (x-z)^2*(h x+c*k x)/2 := by
    unfold C P force h k
    norm_num [z]
    ring
  have g0 : x^2*D + Q*(d*x^2-1) =
      x^2*tide x - (x-z)^2*(3*h x+(6*c-4)*k x+3*c^2*m x)/8 := by
    unfold D Q tide h k m
    norm_num [z]
    ring
  rw [← exchange] at f0 g0
  constructor
  · have pos : 0 ≤ (x-z)^2*(h x+c*k x)/2 := by unfold h k; positivity
    apply le_of_mul_le_mul_left _ hx2
    linarith only [mul_le_mul_of_nonneg_left lo hx2.le, f0, pos]
  · have neg := mul_nonpos_of_nonneg_of_nonpos (sq_nonneg (x-z)) (kernels hx hb)
    apply le_of_mul_le_mul_left _ hx2
    linarith only [mul_le_mul_of_nonneg_left hi hx2.le, g0, neg]

theorem ordinary {x s : ℝ} (hs : site x s) (hb : x ≤ 980) :
    tide x ≤ 1/2 := by
  have hq : Q ≤ 0 := by norm_num [Q,z,c,r]
  have he : b-2*Q ≤ 1/2 := by norm_num [b,Q,z,c,r]
  have h := mul_le_mul_of_nonpos_left hs.2.1 hq
  linarith only [h,he,(tangent hs hb).2]

theorem increasing {x y : ℝ} (hx : 0 ≤ x) (hy : x ≤ y) :
    force x ≤ force y := by
  have hc : 0 ≤ c := by norm_num [c,r]
  have h := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx hy 3) hc
  unfold force
  linarith only [h,hy]

def excess (x : ℝ) := tide x - 2*force x
def poly (t : ℝ) :=
    excess 980
    + ((-5-3*(2*c+4)*980^2+15*c^2*980^4)/8)*t
    + ((-3*(2*c+4)*980+30*c^2*980^3)/8)*t^2
    + ((-(2*c+4)+30*c^2*980^2)/8)*t^3
    + ((15*c^2*980)/8)*t^4 + (3*c^2/8)*t^5

theorem translated (x : ℝ) : excess x = poly (x-980) := by
  unfold poly excess tide force
  ring

theorem steep {x : ℝ} (hx : 980 ≤ x) (he : x ≤ X) :
    tide x - 2*force x ≤ tide X - 2*force X := by
  change excess x ≤ excess X
  rw [translated x, translated X]
  have hp : 0 ≤ x-980 := by linarith
  have hu : x-980 ≤ X-980 := by linarith
  unfold poly
  repeat' apply add_le_add
  all_goals first
    | exact le_rfl
    | exact mul_le_mul_of_nonneg_left hu (by norm_num [c,r])
    | exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hp hu _) (by norm_num [c,r])

theorem conflict {n w x : ℝ} (hn : n ≤ 914354) (hw : 1 ≤ w)
    (hx : 980 ≤ x)
    (hf : w*force x+(n-w)*a-2*P*w ≤ n)
    (hg : n ≤ w*tide x+(n-w)*b-2*Q*w) : False := by
  have hp : 0 ≤ w := by linarith only [hw]
  have upper : x ≤ X := by
    by_contra! bad
    have he := mul_le_mul_of_nonneg_left (increasing (show 0 ≤ X by norm_num [X]) bad.le) hp
    have hf' : w*force X+(n-w)*a-2*P*w ≤ n := by linarith only [he,hf]
    norm_num [force,X,c,r,P,z,a] at hf'
    linarith only [hf',hn,hw]
  have ht := mul_le_mul_of_nonneg_left (steep hx upper) hp
  have hb : n*(2*a-b-1) ≤ w*(tide X - 2*force X + 2*a-b+4*P-2*Q) := by
    linarith only [ht,hf,hg]
  norm_num [a,b,P,Q,z,X,force,tide,c,r] at hb
  linarith only [hb,hn,hw]

variable {ι : Type*} [Fintype ι]
open Finset

theorem certificate (w x s : ι → ℝ)
    (h : ∀ i, site (x i) (s i)) (hw : ∀ i, 1 ≤ w i)
    (hm : 0 < ∑ i, w i) (hn : ∑ i, w i ≤ 914354)
    (hs : 0 ≤ ∑ i, w i*s i)
    (hf : ∑ i, w i * force (x i) ≤ ∑ i, w i)
    (hg : ∑ i, w i ≤ ∑ i, w i * tide (x i)) : False := by
  classical
  have wp (i : ι) : 0 ≤ w i := by linarith only [hw i]
  have nonneg (i : ι) : 0 ≤ w i * force (x i) := by
    have hx : 0 ≤ x i := by linarith only [(h i).1]
    have hc : 0 ≤ c := by norm_num [c,r]
    unfold force
    exact mul_nonneg (wp i) (by positivity)
  have exists_high : ∃ i, 980 < x i := by
    by_contra! lo
    have ht := sum_le_sum (s := univ) (fun i _ =>
      mul_le_mul_of_nonneg_left (ordinary (h i) (lo i)) (wp i))
    rw [← sum_mul] at ht
    linarith only [hm,hg,ht]
  obtain ⟨i,hi⟩ := exists_high
  let S := univ.erase i
  have rem (f : ι → ℝ) : ∑ j ∈ S, f j = (∑ j, f j)-f i :=
    eq_sub_of_add_eq (sum_erase_add univ f (mem_univ i))
  have high (j : ι) (u : 980 ≤ x j) : 500000 ≤ w j * force (x j) := by
    have e : 500000 ≤ force (x j) :=
      le_trans (by norm_num [force,c,r]) (increasing (by norm_num) u)
    simpa using mul_le_mul (hw j) e (by norm_num) (wp j)
  have low (j : ι) (hj : j ∈ S) : x j ≤ 980 := by
    by_contra! hh
    have e := single_le_sum (f := fun k => w k*force (x k)) (fun k _ => nonneg k) hj
    rw [rem] at e
    linarith only [e,high j hh.le,high i hi.le,hf,hn]
  have lower := sum_le_sum (s := S) (fun j hj =>
    mul_le_mul_of_nonneg_left (tangent (h j) (low j hj)).1 (wp j))
  have upper := sum_le_sum (s := S) (fun j hj =>
    mul_le_mul_of_nonneg_left (tangent (h j) (low j hj)).2 (wp j))
  have id1 (j : ι) : w j * (a + P * s j) = w j*a+P*(w j*s j) := by ring
  have id2 (j : ι) : w j * (b + Q * s j) = w j*b+Q*(w j*s j) := by ring
  simp only [id1,id2,sum_add_distrib,← sum_mul,← mul_sum,rem] at lower upper
  have aux : -2*w i ≤ (∑ j, w j*s j) - w i*s i := by
    linarith only [hs,mul_le_mul_of_nonneg_left (h i).2.2.1 (wp i)]
  have e := mul_le_mul_of_nonneg_left aux (show 0 ≤ P by norm_num [P,z,c,r])
  have t := mul_le_mul_of_nonpos_left aux (show Q ≤ 0 by norm_num [Q,z,c,r])
  apply conflict hn (hw i) hi.le
  · linarith only [lower,e,hf]
  · linarith only [upper,t,hg]

theorem floor_obstruction (w x y s : ι → ℝ)
    (h1 : ∀ i, site (x i) (s i)) (h2 : ∀ i, site (y i) (-s i))
    (hw : ∀ i, 1 ≤ w i) (hm : 0 < ∑ i, w i)
    (f1 : ∑ i, w i * force (x i) ≤ ∑ i, w i)
    (g1 : ∑ i, w i ≤ ∑ i, w i * tide (x i))
    (f2 : ∑ i, w i * force (y i) ≤ ∑ i, w i)
    (g2 : ∑ i, w i ≤ ∑ i, w i * tide (y i)) :
    914354 < ∑ i, w i := by
  by_contra! hn
  by_cases k : 0 ≤ ∑ i, w i*s i
  · exact certificate w x s h1 hw hm hn k f1 g1
  · apply certificate w y (fun i => -s i) h2 hw hm hn _ f2 g2
    simp only [mul_neg, sum_neg_distrib]
    linarith only [k]

theorem impossible (N : ℕ) (hn : 0 < N)
    (x y s : Fin N → ℝ)
    (h1 : ∀ i, site (x i) (s i)) (h2 : ∀ i, site (y i) (-s i))
    (f1 : ∑ i, force (x i) ≤ N) (g1 : (N:ℝ) ≤ ∑ i, tide (x i))
    (f2 : ∑ i, force (y i) ≤ N) (g2 : (N:ℝ) ≤ ∑ i, tide (y i)) :
    914354 < N := by
  have h := floor_obstruction (fun _ => 1) x y s h1 h2 (fun _ => le_rfl)
    (by simp [hn]) (by simpa using f1) (by simpa using g1)
    (by simpa using f2) (by simpa using g2)
  simpa using h

#print axioms TwinBound.impossible
#print axioms TwinBound.floor_obstruction
#print axioms TwinBound.tangent
#print axioms TwinBound.conflict
end
end TwinBound
