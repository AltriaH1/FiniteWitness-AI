import FWPhaseParityTriple

/-! The two four-label phase tests are evaluated at noisy unit phases.
The bound uses only one linear combination of first and second moments. -/
noncomputable section
namespace FWPhase
set_option maxHeartbeats 1200000

def oneCost (x y z w a b : ℝ) :=
  (-1/5+x+z/5-2*w/5-a)^2+(-2/5+y+2*z/5+w/5-b)^2

def twoCost (x y z w c d : ℝ) :=
  (-3/10+4*x/5-2*y/5+z/2+w/2-c)^2+(1/10+2*x/5+4*y/5-z/2+w/2-d)^2

theorem two_weight_bounds (r s t : ℝ) :
    (r+s+t)^2 ≤ 4*r^2+2*s^2+4*t^2 ∧
    (r+s+t)^2 ≤ 6*r^2+2*s^2+3*t^2 := by
  constructor
  · nlinarith only [sq_nonneg (r+t-s),sq_nonneg (r-t)]
  · nlinarith only [sq_nonneg (r+t-s),sq_nonneg (2*r-t)]

theorem transfer_cost (r s a b : ℝ)
    (hw : r^2+s^2≤4) (ht : a^2+b^2=1) :
    (r^2+s^2-1)^2 ≤ 9*((r-a)^2+(s-b)^2) := by
  have sa : (r+a)^2+(s+b)^2≤9 := by
    nlinarith only [hw,ht,sq_nonneg (r-2*a),sq_nonneg (s-2*b)]
  have id : (r^2+s^2-1)^2+((r+a)*(s-b)-(s+b)*(r-a))^2 =
      ((r+a)^2+(s+b)^2)*((r-a)^2+(s-b)^2) := by
    rw [← ht]
    ring
  exact (le_add_of_nonneg_right (sq_nonneg _)).trans
    (id.le.trans (mul_le_mul_of_nonneg_right sa (by positivity)))

theorem transfer_one (x y z w a b : ℝ)
    (hu : x^2+y^2=1) (hv : z^2+w^2=1) (ht : a^2+b^2=1) :
    (testOne x y z w)^2 ≤ 9*oneCost x y z w a b := by
  have r := (two_weight_bounds (-1/5) x (z/5-2*w/5)).1
  have s := (two_weight_bounds (-2/5) y (2*z/5+w/5)).1
  unfold testOne oneCost
  apply transfer_cost _ _ _ _ _ ht
  nlinarith only [r,s,hu,hv]

theorem transfer_two (x y z w a b : ℝ)
    (hu : x^2+y^2=1) (hv : z^2+w^2=1) (ht : a^2+b^2=1) :
    (testTwo x y z w)^2 ≤ 9*twoCost x y z w a b := by
  have r := (two_weight_bounds (-3/10) (4*x/5-2*y/5) (z/2+w/2)).2
  have s := (two_weight_bounds (1/10) (2*x/5+4*y/5) (-z/2+w/2)).2
  unfold testTwo twoCost
  apply transfer_cost _ _ _ _ _ ht
  nlinarith only [r,s,hu,hv]

theorem quadruple_rounding (x y z w a b c d : ℝ)
    (hu : x^2+y^2=1) (hv : z^2+w^2=1)
    (hh : a^2+b^2=1) (ht : c^2+d^2=1) :
    |(x+z-1)-signChoice (x+z-1)| ≤
      28800*(oneCost x y z w a b+twoCost x y z w c d)+2*testF x y z w := by
  refine (phase_rounding x y z w hu hv).trans ?_
  linarith only [transfer_one x y z w a b hu hv hh,transfer_two x y z w c d hu hv ht]

#print axioms two_weight_bounds
#print axioms transfer_cost
#print axioms transfer_one
#print axioms transfer_two
#print axioms quadruple_rounding

end FWPhase
