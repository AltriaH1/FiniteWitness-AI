/-
A Hamiltonian-free, three-reading inequality for a drifting affine
instrument. The assumptions and time indices are explicit. subadditive
slack in the two interpolations is allowed in 'stable'. No observations
at index 4 are used. All quantities here are probabilities.
-/
import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
noncomputable section
namespace AffineWitness

theorem gain {a m b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (h : m^2 ≤ a*b) :
    12*m ≤ 9*a+4*b := by
  by_contra! g
  have gt : (9*a+4*b)^2 < (12*m)^2 :=
    pow_lt_pow_left₀ g (by positivity) (by decide)
  nlinarith only [gt,h,sq_nonneg (9*a-4*b)]

theorem bias {a m b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (h : m^3 ≤ a^2*b) :
    3*m ≤ 2*a+b := by
  by_contra! g
  have gt : (2*a+b)^3 < (3*m)^3 :=
    pow_lt_pow_left₀ g (by positivity) (by decide)
  have h2 : 0 ≤ (a-b)^2*(8*a+b) := by positivity
  nlinarith only [gt,h,h2]

theorem stable {x y z g G b B u v s t k : ℝ}
    (hx : x ≤ 1-g/4) (hy : b ≤ y) (hz : z ≤ u+v)
    (hg : 12*u ≤ 9*g+4*G+12*s)
    (hb : 3*v ≤ 2*b+B+3*t) (hc : G+B ≤ 1+k) :
    9*x-2*y+3*z ≤ 10+3*s+3*t+k := by
  linarith

theorem floor {x y z g G b B u v p : ℝ}
    (hg : 0 ≤ g) (hG : 0 ≤ G) (hb : 0 ≤ b) (hB : 0 ≤ B)
    (h0 : x ≤ 1-(1-p)*g) (h1 : b ≤ y) (h2 : z ≤ u+v)
    (hc : G+B ≤ 1) (hm : u^2 ≤ g*G) (hn : v^3 ≤ b^2*B)
    (hp : p ≤ 1) :
    (1-p)*(12*z-8*y-4) ≤ 9*(1-x) := by
  have h3 : 12*z-8*y-4 ≤ 9*g := by
    linarith [gain hg hG hm,bias hb hB hn]
  nlinarith only [h0,mul_le_mul_of_nonneg_left h3 (sub_nonneg.mpr hp)]

theorem witness {x y z g G b B u v p : ℝ}
    (hg : 0 ≤ g) (hG : 0 ≤ G) (hb : 0 ≤ b) (hB : 0 ≤ B)
    (h0 : x ≤ 1-(1-p)*g) (h1 : b ≤ y) (h2 : z ≤ u+v)
    (hc : G+B ≤ 1) (hm : u^2 ≤ g*G) (hn : v^3 ≤ b^2*B)
    (hp : p ≤ 3/4) : 9*x-2*y+3*z ≤ 10 := by
  have hx : x ≤ 1-g/4 := by nlinarith only [h0,mul_le_mul_of_nonneg_right hp hg]
  linarith [gain hg hG hm,bias hb hB hn]

theorem equality (a : ℝ) :
    9*(1-(4/9*(1-a))/4)-2*a+3*(2/3*(1-a)+a) = 10 := by ring

#print axioms gain
#print axioms bias
#print axioms stable
#print axioms floor
#print axioms witness
#print axioms equality
end AffineWitness
