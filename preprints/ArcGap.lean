/- 
Arithmetic certificate for the finite example in the accompanying paper.
Only Lean core is needed. For x = 1 + h/b the first two entries represent
b^j T_j(x) and b^j D_j(x), D_j = 1+2 sum_{i=1}^j T_i. The third entry
accumulates squares of the second entries. It is used for b=1 only.
The quadrature, arc and Fourier estimates are proved in the paper.
-/

namespace ArcGap

set_option maxRecDepth 8192
set_option maxHeartbeats 5000000

structure State where
  t : Nat
  d : Nat
  s : Nat

def chain (h b : Nat) : Nat → State
  | 0 => ⟨1,1,1⟩
  | i+1 =>
    let z := chain h b i
    let t := b * z.t + h * z.d
    let d := b * z.d + 2 * t
    ⟨t,d,z.s + d*d⟩

def C := (chain 2 1 256).t
def S := (chain 2 1 256).s
def T := (chain 2 1 513).t
def B := (chain 1 8 256).t

-- m = 1/(16 C²), interval contains the ratio 2S/C².
theorem endpoint :
    1000 < 16*C^2 ∧ 1200*C^2 < 200*S ∧ 200*S < 1202*C^2 := by decide +kernel

-- 1+m < 2. Both convolution error bounds are below 1/1000.
theorem smoothing :
    1000*2*513*514*1027*T < 10^500 ∧
    1000*2*514*515*4*C^2 < 10^500 := by decide +kernel

-- 1 - 12.02/16 - 1/1000 > 6/25.
-- (2n-1)*2*(2n+1)*(1001/1000)/(6/25) < 10^7.
theorem small :
    100*16*1000*25 > 1202*1000*25 + 100*16*25 + 6*100*16*1000 ∧
    1025*2*1027*1001*25 < 10^7*1000*6 := by decide +kernel

-- Signed test before smoothing: 63/640 - 285/2560.
-- Second test before smoothing: 63/160.
theorem margins :
    63*4*1000 + 11*2560 < 285*1000 ∧ 63*1000 + 160 < 400*160 := by decide +kernel

theorem large : 10^109 * 8^512 < B^2 := by decide +kernel

#print axioms endpoint
#print axioms smoothing
#print axioms small
#print axioms margins
#print axioms large

end ArcGap
