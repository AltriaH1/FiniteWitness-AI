import ArcGap

/-! Bounds used for approximate moments of order 514.
All comparisons use integers only. This file does not formalize the integration
or the implication from a negative integral to the presence of a node. -/

namespace ArcGap
set_option maxRecDepth 8192
set_option maxHeartbeats 5000000

def D254 := (chain 2 1 254).t

theorem scale :
    22*10^390 < C^2 ∧ C^2 < 23*10^390 ∧ 25*D254 < C := by decide +kernel

-- For m = 1/(16 C²), 2m + 514*10^(-500) < 10^(-392).
theorem coarse :
    10^500 + 514*8*C^2 < 10^108*8*C^2 := by decide +kernel

-- 15/8 * (2 C + D254)² < 8 C², and convolution cost < 1/1000.
theorem coefficient :
    15*(2*C+D254)^2 < 64*C^2 ∧ 1000*2*514*515*8*C^2 < 10^500 := by decide +kernel

-- Arc integral 5*(5/32)/2 - 1/8 = 17/64.
-- Spike magnitude ≥ (15/8)*4/16 = 30/64.
-- 13/64 > 1/1000 + (1001/1000) * 8 * 23/1000.
theorem sign :
    5*5 = 17+8 ∧ 15*4*64 = 30*8*16 ∧
    64*(1000+1001*8*23) < 13*1000*1000 := by decide +kernel

-- 9/16 + 1/1000 + 23/1000 < 1, and ratio of sizes > 10^106.
theorem precision :
    9*1000 + 24*16 < 16*1000 ∧ 516*10^106 < 10^109 := by decide +kernel

#print axioms scale
#print axioms coarse
#print axioms coefficient
#print axioms sign
#print axioms precision
end ArcGap
