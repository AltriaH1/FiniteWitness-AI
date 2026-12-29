import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite parts of the lifted metric inversion, the single-pair defect, and
the algebraic end of a vanishing-order estimate. Differential identities
and order hypotheses are inputs, as are nonzero denominators. -/
namespace PairProfile
noncomputable section
set_option maxHeartbeats 2000000
variable {I J : Type} [Fintype I]

theorem logEdge (p s r k z : ℝ) (hs : s ≠ 0) (hz : z = -(p*k*r)/s) :
    p*(k*r) + z*s = 0 := by
  rw [hz]
  field_simp
  ring

theorem eliminate (p a b c d : ℝ)
    (h : p*a+b=0) (g : p*c+d=0) :
    a*d-c*b=0 := by
  have hb : b = -(p*a) := by linarith
  have hd : d = -(p*c) := by linarith
  rw [hb,hd]
  ring

theorem readExponent (a b p : ℝ) (ha : a ≠ 0) (h : p*a+b=0) :
    -b/a = p := by
  field_simp
  linarith

theorem allRows (a b : J → ℝ) (k : J) (ha : a k ≠ 0)
    (h : ∀ i, a k*b i-a i*b k=0) :
    ∀ j, (-b k/a k)*a j+b j=0 := by
  intro j
  field_simp
  linarith [h j]

theorem polarProduct (a b x y : ℝ) :
    (a*x+b*y)^2=a^2*x^2+2*a*b*x*y+b^2*y^2 := by
  ring

theorem liftedRows (a b x : I → ℝ) :
    (∑ i, a i*x i)*(∑ j, b j*x j)=∑ i, ∑ j, a i*b j*(x i*x j) := by
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem pivot (x : J → ℝ) (m : J → J → ℝ) (c : ℝ) (k : J)
    (hm : ∀ i j, m i j=c*x i*x j) (hc : c ≠ 0) (hk : x k ≠ 0) :
    ∀ j, m k j/m k k=x j/x k := by
  intro j
  rw [hm,hm]
  field_simp
  ring

theorem rankOne (x y : J → ℝ) (a : ℝ) (k : J) (hx : x k ≠ 0) (hy : y k ≠ 0)
    (h : ∀ i j, y i*y j=a*(x i*x j)) :
    ∀ j, y j/y k=x j/x k := by
  intro j
  apply (div_eq_div_iff hy hx).mpr
  apply mul_left_cancel₀ hy
  calc
    y k*(y j*x k) = (y k*y j)*x k := by ring
    _ = a*(x k*x j)*x k := by rw [h]
    _ = x j*(a*(x k*x k)) := by ring
    _ = x j*(y k*y k) := by rw [h]
    _ = y k*(x j*y k) := by ring

theorem generalDefect (p m k s r z : ℝ) :
    (p-2)*(-m*k*r)-2*m*(k+s*z)*r = -m*(p*k+2*s*z)*r := by
  ring

theorem powerDefect (p q m k s r z : ℝ) (h : 2*s*z=-q*k) :
    -m*(p*k+2*s*z)*r=m*(q-p)*k*r := by
  rw [h]
  ring

theorem singleDefect (m k r p : I → ℝ) (c : ℝ) (a : I)
    (h : ∀ i, i ≠ a → p i=c) :
    (∑ i, m i*(p i-c)*k i*r i)=m a*(p a-c)*k a*r a := by
  classical
  apply Finset.sum_eq_single a
  · intro i _ hia
    simp [h i hia]
  · simp

theorem readAtTurn (a b p : ℝ) (hb : b ≠ 0) (h : a-(4-p)*b=0) :
    4-a/b=p := by
  field_simp
  linarith

theorem repeatedRadius (r s a b p : ℝ) (h : r-(4-p)*a=s-(4-p)*b)
    (hab : a-b ≠ 0) :
    4-(r-s)/(a-b)=p := by
  field_simp
  linarith

theorem backgroundAmbiguity (s k z u v p : ℝ) (h : p*u+2*s*v=0) :
    p*(k+u)+2*s*(z+v)=p*k+2*s*z := by
  linarith

theorem uniqueShape (a c r x y : ℝ) (hc : c ≠ 0) (h : x ≠ y)
    (u : a-c*r*x/2=0) (v : a-c*r*y/2=0) :
    a=0 ∧ r=0 := by
  have e : c*r*(x-y)=0 := by linarith
  have z : c*r=0 := (mul_eq_zero.mp e).resolve_right (sub_ne_zero.mpr h)
  have t : r=0 := (mul_eq_zero.mp z).resolve_left hc
  rw [t] at u
  exact ⟨by simpa using u,t⟩

theorem affineLabel (a b c d x y : ℝ)
    (h : a=x*c) (g : b=x*d) (h2 : a=y*c) (hc : c ≠ 0) :
    a*d-b*c=0 ∧ x=y := by
  constructor
  · rw [h,g]
    ring
  · exact mul_right_cancel₀ hc (h.symm.trans h2)

theorem columnOrder (r k : ℝ) :
    (k+1)+2*(r-1-k)=2*r-1-k := by
  ring

theorem degreeSum (r : ℝ) :
    r*(2*r-1)-r*(r-1)/2=(3*r^2-r)/2 := by
  ring

theorem multiplicityBound (r m e : ℝ) (h : m-r+1 ≤ (3*r^2-r)/2)
    (hr : 0 ≤ r) (he : r ≤ 2*e) :
    m ≤ 6*e^2+e-1 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr he) (show 0 ≤ 2*e+r by linarith)]

end
end PairProfile
