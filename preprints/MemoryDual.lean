import MemoryGrid
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
A dual certificate on a continuum, using the integer table in MemoryGrid.
Only the adjacent endpoints and one cross term per edge need checking.
-/

noncomputable section
namespace MemoryDual
open MemoryGrid
set_option maxHeartbeats 3000000
set_option maxRecDepth 4096

def X (p : Knot) : ℝ := p.1 / 1000000000000
def V (p : Knot) : ℝ := p.2 / 1000000000000000000000000
def b : ℝ := 138048369962 / 1000000000000
def S : ℝ := 386094517479036807499947 / 1000000000000000000000000
def L (q x v y w : ℝ) : ℝ :=
  q*(x+y) + 2*b*x*y + (1-x)*w + (1-y)*v

theorem decode (q r s : Knot) (h : valid q r s = true) :
    L (X q) (X r) (V r) (X s) (V s) ≤ 2 * V q := by
  simp only [valid,decide_eq_true_eq] at h
  have h' : (1000000000000:ℝ)*q.1*((r.1:ℝ)+s.1) + 2*138048369962*r.1*s.1 +
      1000000000000*((r.2:ℝ)+s.2) ≤ 2*1000000000000*q.2 + (r.1:ℝ)*s.2 + (s.1:ℝ)*r.2 := by
    exact_mod_cast h
  unfold L X V b
  linarith only [h']

theorem check_edge {q r s : Knot} (hq : q ∈ nodes) (he : (r,s) ∈ pairs) :
    L (X q) (X r) (V r) (X r) (V r) ≤ 2*V q ∧
    L (X q) (X r) (V r) (X s) (V s) ≤ 2*V q ∧
    L (X q) (X s) (V s) (X s) (V s) ≤ 2*V q := by
  have a := List.all_eq_true.mp gridCheck q hq
  unfold row at a
  have z := List.all_eq_true.mp a (r,s) he
  simp only [Bool.and_eq_true] at z
  exact ⟨decode q r r z.1.1, decode q r s z.1.2, decode q s s z.2⟩

theorem bracket (p : Knot) (ts : List Knot) (x : ℝ)
    (h₁ : X p ≤ x) (h₂ : x ≤ X last) :
    ∃ r s, (r,s) ∈ links p ts ∧ X r ≤ x ∧ x ≤ X s ∧
      r ∈ p::(ts ++ [last]) ∧ s ∈ p::(ts ++ [last]) := by
  induction ts generalizing p with
  | nil => exact ⟨p,last,by simp [links],h₁,h₂,by simp,by simp⟩
  | cons t ts ih =>
    rcases le_total x (X t) with f|f
    · exact ⟨p,t,by simp [links],h₁,f,by simp,by simp⟩
    · obtain ⟨r,s,h,hr,hs,a,c⟩ := ih t f
      exact ⟨r,s,List.mem_cons_of_mem _ h,hr,hs,
        List.mem_cons_of_mem _ a,List.mem_cons_of_mem _ c⟩

theorem blend {x y z : ℝ} (a : x ≤ y) (c : y ≤ z) :
    ∃ t : ℝ, 0 ≤ t ∧ t ≤ 1 ∧ y = (1-t)*x + t*z := by
  rcases lt_or_eq_of_le (a.trans c) with h|h
  · have d := sub_pos.mpr h
    refine ⟨(y-x)/(z-x), div_nonneg (sub_nonneg.mpr a) d.le,
      (div_le_iff₀ d).mpr (by linarith), ?_⟩
    have j := div_mul_cancel₀ (y-x) d.ne'
    linarith only [j]
  · exact ⟨0,le_rfl,by norm_num,by linarith⟩

theorem interpolate {t q z x y v w : ℝ} (a : 0 ≤ t) (c : t ≤ 1)
    (xx : L q x v x v ≤ 2*z) (xy : L q x v y w ≤ 2*z)
    (yy : L q y w y w ≤ 2*z) :
    q*((1-t)*x+t*y)+b*((1-t)*x+t*y)^2+
      (1-((1-t)*x+t*y))*((1-t)*v+t*w) ≤ z := by
  unfold L at xx xy yy
  have p := mul_le_mul_of_nonneg_left xx (sq_nonneg (1-t))
  have r := mul_le_mul_of_nonneg_left xy (mul_nonneg a (sub_nonneg.mpr c))
  have s := mul_le_mul_of_nonneg_left yy (sq_nonneg t)
  linarith only [p,r,s]

def charge : List Knot → ℝ → ℝ
  | [], _ => 0
  | p::ps, x => max (X p*x + S - V p) (charge ps x)

theorem charge_pos (ns : List Knot) (x : ℝ) : 0 ≤ charge ns x := by
  induction ns with
  | nil => exact le_rfl
  | cons p ps ih => exact le_trans ih (le_max_right _ _)

theorem charge_mono (ns : List Knot) : Monotone (charge ns) := by
  intro x y h
  induction ns with
  | nil => exact le_rfl
  | cons p ps ih =>
    have hp : 0 ≤ X p := by unfold X; positivity
    exact max_le_max (sub_le_sub_right (add_le_add_right (mul_le_mul_of_nonneg_left h hp) S) _) ih

theorem charge_mem {ns : List Knot} {p : Knot} (hp : p ∈ ns) (y : ℝ) :
    X p*y + S - V p ≤ charge ns y := by
  induction ns with
  | nil => simp at hp
  | cons t ts ih =>
    rcases List.mem_cons.mp hp with h|h
    · subst t; exact le_max_left _ _
    · exact le_trans (ih h) (le_max_right _ _)

theorem charge_bound {ns : List Knot} {x c : ℝ} (hc : 0 ≤ c)
    (h : ∀ p ∈ ns, X p*x + S - V p ≤ c) : charge ns x ≤ c := by
  induction ns with
  | nil => exact hc
  | cons p ps ih =>
    exact max_le (h p List.mem_cons_self)
      (ih fun t a => h t (List.mem_cons_of_mem _ a))

def g := charge nodes

theorem dual_step (x y : ℝ) (hx : 0 ≤ x) (hx' : x ≤ 1) :
    b*x^2 + (1-x)*x*y ≤ S*x + (1-x)*g y - g x := by
  have a : X first ≤ x := by simpa [X,first] using hx
  have c : x ≤ X last := by simpa [X,last] using hx'
  obtain ⟨r,s,he,hr,hs,ar,as'⟩ := bracket first inner x a c
  obtain ⟨t,ht,h1,eq⟩ := blend hr hs
  let v := (1-t)*V r+t*V s
  have bound (p : Knot) (hp : p ∈ nodes) :
      X p*x+b*x^2+(1-x)*v ≤ V p := by
    obtain ⟨l,m,n⟩ := check_edge hp he
    rw [eq]
    exact interpolate ht h1 l m n
  have start := bound first first_mem
  have e0 : X first = 0 := by norm_num [X,first]
  have e1 : V first = S := rfl
  rw [e0,e1] at start
  have upper : g x ≤ S-b*x^2-(1-x)*v := by
    apply charge_bound (by linarith only [start])
    intro p hp
    linarith only [bound p hp]
  have lower : x*y+S-v ≤ g y := by
    have h := mul_le_mul_of_nonneg_left (charge_mem (ns:=nodes) (p:=r) ar y)
      (sub_nonneg.mpr h1)
    have k := mul_le_mul_of_nonneg_left (charge_mem (ns:=nodes) (p:=s) as' y) ht
    unfold g v
    rw [eq]
    linarith only [h,k]
  have low := mul_le_mul_of_nonneg_left lower (sub_nonneg.mpr hx')
  linarith only [low,upper]

#print axioms decode
#print axioms check_edge
#print axioms bracket
#print axioms blend
#print axioms interpolate
#print axioms charge_pos
#print axioms charge_mono
#print axioms charge_mem
#print axioms charge_bound
#print axioms dual_step
end MemoryDual
