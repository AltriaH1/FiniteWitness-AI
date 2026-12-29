import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Consequences of a real quadratic envelope. The envelope itself and
the gravity model are proved separately. All constants are rational. -/
namespace NorthRecord
noncomputable section
set_option maxHeartbeats 1700000

def quad (a b c t : ℝ) := a*t^2+b*t+c
def event (a b c t : ℝ) (k : ℤ) : Prop :=
  2*(k:ℝ)+1-0.21045 ≤ quad a b c t ∧ quad a b c t ≤ 2*(k:ℝ)+1+0.00045

theorem envelope {a b c t y : ℝ} {k : ℤ}
    (lo : 2*(k:ℝ)+1-0.21 ≤ y) (hi : y ≤ 2*(k:ℝ)+1)
    (a1 : quad a b c t - 0.00045 ≤ y)
    (a2 : y ≤ quad a b c t + 0.00045) : event a b c t k :=
  ⟨by linarith only [lo,a2], by linarith only [hi,a1]⟩

def near (v r : ℝ) : Prop := ∃ m : ℤ, (m:ℝ)-r ≤ v ∧ v ≤ (m:ℝ)+r

theorem equally {a b c x d : ℝ} {i j k : ℤ}
    (p : event a b c x i) (q : event a b c (x+d) j)
    (t : event a b c (x+2*d) k) : near (a*d^2) 0.211 := by
  have h : quad a b c x - 2*quad a b c (x+d)+quad a b c (x+2*d) = 2*(a*d^2) := by
    unfold quad
    ring
  refine ⟨i-2*j+k, ?_, ?_⟩ <;> push_cast <;>
    linarith only [p.1,p.2,q.1,q.2,t.1,t.2,h]

theorem unequally {a b c x d : ℝ} {i j k : ℤ}
    (p : event a b c x i) (q : event a b c (x+d) j)
    (t : event a b c (x+3*d) k) : near (3*a*d^2) 0.317 := by
  have h : 2*quad a b c x - 3*quad a b c (x+d)+quad a b c (x+3*d) = 6*(a*d^2) := by
    unfold quad
    ring
  refine ⟨2*i-3*j+k, ?_, ?_⟩ <;> push_cast <;>
    linarith only [p.1,p.2,q.1,q.2,t.1,t.2,h]

lemma separated (v : ℝ) (k : ℤ)
    (l : (k:ℝ)+0.211 < v) (r : v < (k:ℝ)+1-0.211) : ¬near v 0.211 := by
  rintro ⟨m,a,b⟩
  rcases le_or_gt m k with hm | hm
  · have e : (m:ℝ) ≤ (k:ℝ) := by exact_mod_cast hm
    linarith only [l,b,e]
  · have e : k+1 ≤ m := by omega
    have f : (k:ℝ)+1 ≤ m := by exact_mod_cast e
    linarith only [r,a,f]

theorem forbidden {a b c x : ℝ} {d : ℝ}
    (lo : 0.2977045 ≤ a) (hi : a ≤ 0.2977046)
    (gap : d = 1 ∨ d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 ∨ d = 7 ∨ d = 10)
    (i j k : ℤ) :
    ¬(event a b c x i ∧ event a b c (x+d) j ∧ event a b c (x+2*d) k) := by
  rintro ⟨p,q,t⟩
  have z := equally p q t
  suffices h : ¬near (a*d^2) 0.211 from h z
  rcases gap with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · apply separated _ 0 <;> norm_num <;> linarith
  · apply separated _ 2 <;> norm_num <;> linarith
  · apply separated _ 4 <;> norm_num <;> linarith
  · apply separated _ 7 <;> norm_num <;> linarith
  · apply separated _ 10 <;> norm_num <;> linarith
  · apply separated _ 14 <;> norm_num <;> linarith
  · apply separated _ 29 <;> norm_num <;> linarith

/-- Neighboring winning levels must agree after removing the drift. -/
theorem same_level {p q : ℝ} {i j : ℤ}
    (a : 2*(i:ℝ)+1-0.21 ≤ p) (b : p ≤ 2*(i:ℝ)+1)
    (c : 2*(j:ℝ)+1-0.21 ≤ q) (d : q ≤ 2*(j:ℝ)+1)
    (l : p-q ≤ 1.72) (r : q-p ≤ 1.72) : i = j := by
  by_contra h
  have u : i+1 ≤ j ∨ j+1 ≤ i := by omega
  rcases u with u|u
  · have e : (i:ℝ)+1 ≤ j := by exact_mod_cast u
    linarith only [b,c,r,e]
  · have e : (j:ℝ)+1 ≤ i := by exact_mod_cast u
    linarith only [a,d,l,e]

/-- The convexity hypotheses are the three chord bounds on a fixed
parity class. Here g is the common dephased winning level. -/
theorem exclusions {A B C D E U V W g t u v : ℝ}
    (hA : A ≤ g) (hC : C ≤ g) (hE : E ≤ g)
    (ct : 0 ≤ t ∧ t ≤ 1) (cu : 0 ≤ u ∧ u ≤ 1) (cv : 0 ≤ v ∧ v ≤ 1)
    (ab : B ≤ (1-t)*A+t*C) (cd : D ≤ (1-u)*C+u*E)
    (uw : V ≤ (1-v)*U+v*W)
    (miss1 : B ≤ g → U ≤ g) (miss2 : D ≤ g → W ≤ g) :
    V ≤ g := by
  have chord {a b z w : ℝ} (x : a ≤ g) (y : b ≤ g) (p : 0 ≤ w ∧ w ≤ 1)
      (r : z ≤ (1-w)*a+w*b) : z ≤ g := by
    linarith only [r,mul_le_mul_of_nonneg_left x (sub_nonneg.mpr p.2),
      mul_le_mul_of_nonneg_left y p.1]
  exact chord (miss1 (chord hA hC ct ab)) (miss2 (chord hC hE cu cd)) cv uw

/-- If every disjoint witness were spoiled, select one changed bit
from each. Their distinctness would violate the Hamming budget. -/
theorem disjoint_support {ι : Type*} (w bad : Finset ι) (f : ι → ι)
    (hinj : Set.InjOn f ↑w) (size : bad.card < w.card) :
    ∃ i ∈ w, f i ∉ bad := by
  classical
  by_contra h
  have sub : w.image f ⊆ bad := by
    intro j hj
    rcases Finset.mem_image.mp hj with ⟨i,hi,rfl⟩
    by_contra t
    exact h ⟨i,hi,t⟩
  have hb := Finset.card_le_card sub
  rw [Finset.card_image_of_injOn hinj] at hb
  exact (Nat.not_le.mpr size) hb

#print axioms NorthRecord.equally
#print axioms NorthRecord.unequally
#print axioms NorthRecord.forbidden
#print axioms NorthRecord.same_level
#print axioms NorthRecord.exclusions
#print axioms NorthRecord.disjoint_support
end
end NorthRecord
