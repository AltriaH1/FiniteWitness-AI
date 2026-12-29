/- Exact arithmetic for the latitude example in degree 128.
Only Lean core. No normalization by floating point. See the paper for
the passage from spherical moments to these finite inequalities. -/
namespace Latitude

set_option maxRecDepth 8192
set_option maxHeartbeats 5000000

-- 7! times the binomial coefficient (n choose 7), zero for n < 7.
def b (n : Nat) : Int :=
  Int.ofNat (n*(n-1)*(n-2)*(n-3)*(n-4)*(n-5)*(n-6))

-- 7! times [z^(124-i)] (1+z+...+z^31)^8, for i = 0,...,125.
def c (i : Nat) : Int :=
  b (131-i) - 8*b (99-i) + 28*b (67-i) - 56*b (35-i)

-- Coefficients for squared chord = 2 - z - z^(-1).
def q (i : Nat) : Int :=
  2*c i - c (i+1) - c (if i = 0 then 1 else i-1)

structure Pair where
  num : Int
  den : Int

-- Add both signs of each even frequency. The mean of cos(2j theta)
-- against (sin theta)/2 on [0,pi] is -1/(4j^2-1) for j >= 1.
def partialSum : Nat → Pair
  | 0 => ⟨q 0, 1⟩
  | k+1 =>
    let a := partialSum k
    let d := Int.ofNat (4*(k+1)^2 - 1)
    ⟨a.num*d - 2*q (2*(k+1))*a.den, a.den*d⟩

def A := (partialSum 62).num
def D := (partialSum 62).den * 5040 * 32^8

theorem degrees : 4*(32-1)+1 ≤ 128 ∧ 32+2*48 = 128 ∧ 64 ≤ 128 := by
  decide +kernel

-- The gap is 1/(2(32^2-1)) - 1/(2(4*32^2-1)).
theorem node : 0 < 2*(32^2-1) ∧ 2*(32^2-1) < 2*(4*32^2-1) ∧
    3*49^2*1000 = 4*1800750 := by decide +kernel

theorem fractions : 0 < D ∧
    A*117352327852550368913489078357355847006282275450375 =
      D*216835603013409233432249953175250628122546602 := by decide +kernel

-- The chord threshold is sqrt(4 a A/D), a=1/1000.
theorem cap : 85^2*250*D < A*10^12 ∧ A*10^12 < 86^2*250*D := by decide +kernel

-- More than N/4 nodes in this cap with N > 1800750.
theorem packing : 1341^2 < 1800750 ∧
    4*86*10^9 < 257*(1341-2)*10^6 := by decide +kernel

#print axioms Latitude.degrees
#print axioms Latitude.node
#print axioms Latitude.fractions
#print axioms Latitude.cap
#print axioms Latitude.packing
end Latitude
