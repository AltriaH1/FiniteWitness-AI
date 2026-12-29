import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Momentum inequalities after the analytic weak identities have been supplied.
The vectors may stand for functions in a real L2 space. The module does not
assume that the observed paths satisfy the model. -/
namespace WeakBalance
noncomputable section
set_option maxHeartbeats 3000000
variable {I E : Type} [Fintype I] [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem floorMass (m h : I → ℝ) (s : ℝ)
    (hm : ∀ i, 0 ≤ m i) (h1 : ∑ i, m i=1) (hs : ∀ i, s ≤ h i) :
    s ≤ ∑ i, m i*h i := by
  calc
    s = (∑ i, m i)*s := by rw [h1, one_mul]
    _ = ∑ i, m i*s := Finset.sum_mul _ _ _
    _ ≤ ∑ i, m i*h i := Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hs i) (hm i)

theorem cancelEdges (f : I → I → ℝ) (anti : ∀ i j, f i j = -f j i) :
    (∑ i, ∑ j, f i j)=0 := by
  have t : (∑ i, ∑ j, f i j)=-(∑ i, ∑ j, f i j) := by
    calc
      _ = ∑ i, ∑ j, -f j i := by
        apply Finset.sum_congr rfl
        intro i _
        apply Finset.sum_congr rfl
        intro j _
        exact anti i j
      _ = -(∑ i, ∑ j, f i j) := by
        simp only [Finset.sum_neg_distrib]
        rw [Finset.sum_comm]
  linarith

theorem frameFreedom (m h : I → ℝ) (h1 : ∑ i, m i=1) :
    (∑ i, m i*(h i-∑ j, m j*h j))=0 := by
  simp only [mul_sub, Finset.sum_sub_distrib]
  rw [← Finset.sum_mul, h1, one_mul, sub_self]

theorem weakDecomposition (y f v e x t b d : ℝ)
    (h : y=e+f-v+x+t+b) (g : f=v) (u : b= -d) :
    y-t=(e-d)+x := by
  linarith

theorem cs (a b : E) :
    inner ℝ a b ≤ ‖a‖*‖b‖ := by
  exact (le_abs_self _).trans (abs_real_inner_le_norm _ _)

theorem squareGate (x y : ℝ) (h : x^2 ≤ y^2) (hy : 0 ≤ y) :
    x ≤ y := by
  by_contra! z
  have t := mul_pos (sub_pos.mpr z) (show 0<x+y by linarith)
  nlinarith

theorem dragOrthogonal (a b : E) (h : inner ℝ a b=0) :
    ‖a-b‖^2=‖a‖^2+‖b‖^2 := by
  rw [norm_sub_sq_real, h]
  ring

theorem dragBound (a b : E) (v t : ℝ)
    (ort : inner ℝ a b=0) (hv : ‖b‖ ≤ v)
    (ht : ‖a‖^2+v^2=t^2) (pos : 0 ≤ t) :
    ‖a-b‖ ≤ t := by
  apply squareGate _ _ _ pos
  rw [dragOrthogonal a b ort, ← ht]
  nlinarith [norm_nonneg b]

theorem oneScore (a b w e f : E) (d q k t : ℝ)
    (hd : ‖e‖ ≤ d) (hf : ‖f‖ ≤ k*d+q) (ht : ‖a-b‖ ≤ t) :
    inner ℝ (a-b) e+inner ℝ w f ≤ (t+k*‖w‖)*d+‖w‖*q := by
  have h1 := (cs (a-b) e).trans (mul_le_mul ht hd (norm_nonneg e) ((norm_nonneg _).trans ht))
  have h2 := (cs w f).trans (mul_le_mul_of_nonneg_left hf (norm_nonneg w))
  linarith

theorem combine (m y b d : I → ℝ) (s c g : ℝ)
    (hm : ∀ i, 0 ≤ m i) (h1 : ∑ i, m i=1) (hs : ∀ i, s ≤ y i)
    (hg : ∑ i, m i*b i ≤ g) (h : ∀ i, y i ≤ c*d i+b i) :
    s ≤ c*(∑ i, m i*d i)+g := by
  calc
    s ≤ ∑ i, m i*y i := floorMass m y s hm h1 hs
    _ ≤ ∑ i, (c*(m i*d i)+m i*b i) := by
      apply Finset.sum_le_sum
      intro i _
      exact (mul_le_mul_of_nonneg_left (h i) (hm i)).trans_eq (by ring)
    _ ≤ _ := by rw [Finset.sum_add_distrib, ← Finset.mul_sum]; linarith

theorem distanceFloor (s d c g e : ℝ) (hc : 0<c) (bound : s ≤ c*(d+e)+g) :
    (s-g)/c-e ≤ d := by
  apply (sub_le_iff_le_add).2
  apply (div_le_iff₀ hc).2
  linarith

theorem twoChannels (a b x y d s : ℝ)
    (ha : a^2+b^2=d^2) (hx : x^2+y^2 ≤ s^2)
    (hd : 0 ≤ d) (hs : 0 ≤ s) :
    a*x+b*y ≤ d*s := by
  apply squareGate _ _ _ (mul_nonneg hd hs)
  have t := mul_le_mul_of_nonneg_left hx (sq_nonneg d)
  calc
    (a*x+b*y)^2 ≤ (a^2+b^2)*(x^2+y^2) := by nlinarith [sq_nonneg (a*y-b*x)]
    _ ≤ (d*s)^2 := by rw [ha, mul_pow]; exact t

theorem dualUpper (a b w x y z : E) (d s : ℝ)
    (h : ‖a‖^2+‖b‖^2=d^2) (p : ‖x‖^2+‖y‖^2 ≤ s^2)
    (q : ‖z‖ ≤ s) (hd : 0 ≤ d) :
    inner ℝ a x+inner ℝ b y+inner ℝ w z ≤ (d+‖w‖)*s := by
  have hs := (norm_nonneg z).trans q
  have t := twoChannels ‖a‖ ‖b‖ ‖x‖ ‖y‖ d s h p hd hs
  have e := mul_le_mul_of_nonneg_left q (norm_nonneg w)
  linarith [cs a x, cs b y, cs w z]

theorem cap (m h : I → ℝ) (s c d : ℝ)
    (hm : ∀ i, 0 ≤ m i) (h1 : ∑ i, m i=1) (hs : ∀ i, s ≤ h i)
    (hd : 0<d) (hc : ∑ i, m i*h i ≤ d*c) :
    s/d ≤ c := by
  apply (div_le_iff₀ hd).2
  linarith [floorMass m h s hm h1 hs]

theorem integratedIdentity (a v p q d k u : ℝ)
    (h : a=v+d*p+k*q+u) (hu : u=0) :
    a=v+d*p+k*q := by
  linarith

theorem affineRemoval (v m u a b : ℝ) :
    v-2*a*m-2*b*u+a^2+a*b+b^2/3 =
    v-m^2-3*(2*u-m)^2+(a+b/2-m)^2+(b-6*(2*u-m))^2/12 := by
  ring

theorem splitGap (x y a : ℝ) (ha : a ≠ 0) (hb : 1-a ≠ 0) :
    x^2/(1-a)+y^2/a-(x+y)^2=(a*x-(1-a)*y)^2/(a*(1-a)) := by
  field_simp
  ring

theorem inverseTest (e x r b : ℝ) (h : x ≤ b+e*x) (he : e<1) (hr : b ≤ r) :
    x ≤ r/(1-e) := by
  apply (le_div_iff₀ (by linarith : 0<1-e)).2
  linarith

theorem repair (a b m d : ℝ) (h : b-a ≤ m*d) :
    b-m*d ≤ a := by
  linarith

theorem correctedBound (s a t q r d l : ℝ)
    (h : s ≤ a-t) (g : a ≤ q*d+r+t) (hq : 0<q)
    (hl : l ≤ (s-r)/q) :
    l ≤ d := by
  apply hl.trans
  apply (div_le_iff₀ hq).2
  linarith

end
end WeakBalance
