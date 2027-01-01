import FWPhaseParityGram

/-! Polynomial certificate for the two phase tests.
The variables a,b and c,d give homogeneous half-angle coordinates. -/
noncomputable section
namespace FWPhase
set_option maxHeartbeats 2000000

def parN (a b c d : ℝ) := (a^2+b^2)*(c^2+d^2)
def parX (a b c d : ℝ) := a^2*c^2 - b^2*c^2 - a^2*d^2 - 3*b^2*d^2
def parF (a b c d : ℝ) := 4*b*d*(a*c+b*d)
def parA (a b c d : ℝ) :=
  8/5 * (b^2*d^2+b^2*c*d-2*a*b*d^2+a*b*c*d-a^2*c*d)
def parB (a b c d : ℝ) :=
  2/5 * (4*b^2*d^2-7*b^2*c*d+8*a*b*d^2+4*a*b*c*d-4*a*b*c^2+5*a^2*c*d)
def parCost (a b c d : ℝ) :=
  3200*((parA a b c d)^2+(parB a b c d)^2)+2*parF a b c d*parN a b c d

theorem hom_below (a b c d : ℝ) :
    parCost a b c d - ((parN a b c d)^2-(parX a b c d)^2) =
    4*parityBelow (a*b*c^2) (a^2*c*d) (a*b*c*d) (b^2*c*d) (a*b*d^2) (b^2*d^2) := by
  unfold parCost parN parX parA parB parF parityBelow
  ring

theorem hom_above (a b c d : ℝ) :
    parCost a b c d + ((parN a b c d)^2-(parX a b c d)^2) =
    4*parityAbove (a*b*c^2) (a^2*c*d) (a*b*c*d) (b^2*c*d) (a*b*d^2) (b^2*d^2) := by
  unfold parCost parN parX parA parB parF parityAbove
  ring

theorem hom_control (a b c d : ℝ) :
    |(parN a b c d)^2-(parX a b c d)^2| ≤ parCost a b c d := by
  have z := hom_below a b c d
  have w := hom_above a b c d
  have f := parityBelow_nonneg (a*b*c^2) (a^2*c*d) (a*b*c*d) (b^2*c*d) (a*b*d^2) (b^2*d^2)
  have g := parityAbove_nonneg (a*b*c^2) (a^2*c*d) (a*b*c*d) (b^2*c*d) (a*b*d^2) (b^2*d^2)
  exact abs_le.mpr ⟨by linarith only [w,g],by linarith only [z,f]⟩

#print axioms hom_below
#print axioms hom_above
#print axioms hom_control

end FWPhase
