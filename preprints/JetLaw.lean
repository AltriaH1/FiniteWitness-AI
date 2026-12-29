import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

/-!
Algebraic part of the inverse problem for two untimed bearings.
The kinematic projection and smoothness arguments are in the paper.
Here p is the exponent on separation in the vector law.
-/

namespace JetLaw

open Real

/-- Strict tangent estimate at any chosen real argument. -/
theorem tangent (x t : ℝ) (ht : t ≠ 0) :
    (t + 1) * exp x < exp (t+x) := by
  rw [exp_add]
  exact mul_lt_mul_of_pos_right (add_one_lt_exp ht) (exp_pos x)

/-- Different positive powers give different ratios at the anchor. -/
theorem strictGap (p q l : ℝ) (hp : 0 < p) (hpq : p < q) (hl : l ≠ 0) :
    p * (1 - exp (-q*l)) < q * (1 - exp (-p*l)) := by
  have A := tangent (-p*l) (p*l) (mul_ne_zero hp.ne' hl)
  have B := tangent (-p*l) ((p-q)*l)
    (mul_ne_zero (sub_ne_zero.mpr hpq.ne) hl)
  rw [show p*l + -p*l = 0 by ring, exp_zero] at A
  rw [show (p-q)*l + -p*l = -q*l by ring] at B
  have u := mul_lt_mul_of_pos_left A (sub_pos.mpr hpq)
  have v := mul_lt_mul_of_pos_left B hp
  linarith only [u, v]

theorem uniquePower (p q l : ℝ) (hp : 0 < p) (hq : 0 < q) (hl : l ≠ 0)
    (he : p * (1 - exp (-q*l)) = q * (1 - exp (-p*l))) : p = q := by
  rcases lt_trichotomy p q with h | h | h
  · exact False.elim ((strictGap p q l hp h hl).ne he)
  · exact h
  · exact False.elim ((strictGap q p l hq h hl).ne he.symm)

/-- Without division by either exponential difference. -/
theorem exponent (p q l U V : ℝ) (hp : 0 < p) (hq : 0 < q)
    (hl : l ≠ 0) (hv : V ≠ 0)
    (ha : U * (1 - exp (-p*l)) = V * p)
    (hb : U * (1 - exp (-q*l)) = V * q) : p = q := by
  apply uniquePower p q l hp hq hl
  apply mul_left_cancel₀ hv
  rw [← mul_assoc, ← mul_assoc, ← ha, ← hb]
  ring

/-- A vanishing projected force gives the dimensionless range. -/
theorem anchor (c z : ℝ) (hz : 0 < z) (h : 1 + z^2 - 2*z*c = 1) : z = 2*c := by
  apply mul_left_cancel₀ hz.ne'
  linarith

theorem slope (z c ell dc dz dd : ℝ) (h : z = 2*c)
    (hv : dz = z * ell) (hs : 2*dd = 2*z*dz - 2*dz*c - 2*z*dc) :
    dd = z * (c*ell - dc) := by
  rw [hv, h] at hs
  rw [h]
  linarith

/-- Common inverse powers of the three separations enter linearly.
    J,K are the two off-diagonal entries after division by the clock factor. -/
theorem difference (h j k X Y D : ℝ) (hj : j ≠ 0) (hk : k ≠ 0) :
    (-(h+j)*X - k*D) - (-(h+k)*Y - j*D) =
    (1+h/j)*(j*(D-X)) - (1+h/k)*(k*(D-Y)) := by
  field_simp
  ring

theorem radialClock (r R w dr dR dw : ℝ) :
    (dr + r^2 + w*r) - (dR + R^2 + w*R) =
    ((2*dr+dw)-(2*dR+dw))/2 + ((2*r+w)^2-(2*R+w)^2)/4 := by
  ring

/-- Cross-multiplied third- and fourth-order identities at one anchor. -/
theorem ratios (a b x y B C z D P Q : ℝ) (hB : B ≠ 0) (hz : z ≠ 0) (hD : D ≠ 0)
    (h1 : a*B = z*P) (h2 : x*B = z*P)
    (h3 : a*C - b*z^2*D = z*Q) (h4 : x*C - y*z^2*D = z*Q) :
    a = x ∧ b = y := by
  have ha : a = x := mul_right_cancel₀ hB (h1.trans h2.symm)
  refine ⟨ha, ?_⟩
  rw [← ha] at h4
  apply mul_right_cancel₀ (pow_ne_zero 2 hz)
  apply mul_right_cancel₀ hD
  linarith only [h3,h4]

theorem recoverScale (p L w V W : ℝ) (hV : V = -p*L - 2*w) (hW : W = 2*L + w) :
    V + 2*W = (4-p)*L := by
  rw [hV,hW]
  ring

theorem regularScale (p L H L' H' : ℝ) (hp : p ≠ 4)
    (hf : -p*L - 2*H = -p*L' - 2*H') (hg : 2*L+H = 2*L'+H') :
    L = L' ∧ H = H' := by
  have hL : L = L' := by
    apply mul_left_cancel₀ (sub_ne_zero.mpr (Ne.symm hp))
    linarith
  exact ⟨hL, by linarith⟩

theorem exceptionalScale (L H s : ℝ) :
    -4*(L+s) - 2*(H-2*s) = -4*L - 2*H ∧
    2*(L+s)+(H-2*s) = 2*L+H := by
  constructor <;> ring

end JetLaw
