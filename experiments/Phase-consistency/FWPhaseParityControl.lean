import FWPhaseParityPoly

/-! A uniform pointwise error bound on the whole phase torus.
Write u=x+i y and v=z+i w in the reference phase. -/
noncomputable section
namespace FWPhase
set_option maxHeartbeats 1200000

def testF (x y z w : ℝ) := 1-x-z+x*z+y*w

def testOne (x y z w : ℝ) :=
  (-1/5+x+z/5-2*w/5)^2+(-2/5+y+2*z/5+w/5)^2-1

def testTwo (x y z w : ℝ) :=
  (-3/10+4*x/5-2*y/5+z/2+w/2)^2+(1/10+2*x/5+4*y/5-z/2+w/2)^2-1

theorem testOne_eq (x y z w : ℝ) (hu : x^2+y^2=1) (hv : z^2+w^2=1) :
    5*testOne x y z w = 2*testF x y z w-4*y+4*(y*z-x*w) := by
  unfold testOne testF
  linear_combination 5*hu+hv

theorem testTwo_eq (x y z w : ℝ) (hu : x^2+y^2=1) (hv : z^2+w^2=1) :
    5*testTwo x y z w = 2*testF x y z w+2*y-w-6*(y*z-x*w) := by
  unfold testTwo testF
  linear_combination 4*hu+(5/2)*hv

theorem circle_half (x y : ℝ) (h : x^2+y^2=1) :
    ∃ a b : ℝ, a^2+b^2=1 ∧ x=a^2-b^2 ∧ y=2*a*b := by
  have h0 : 0 ≤ 1+x := by nlinarith [sq_nonneg y]
  rcases eq_or_lt_of_le h0 with he | ht
  · exact ⟨0,1,by norm_num,by linarith,by nlinarith⟩
  let a := Real.sqrt ((1+x)/2)
  have ha : a^2=(1+x)/2 := Real.sq_sqrt (by linarith)
  have hp : 0<a := Real.sqrt_pos.2 (by linarith)
  let b := y/(2*a)
  have hb : b^2=(1-x)/2 := by
    unfold b
    field_simp
    nlinarith [congrArg (fun q : ℝ => q*x) ha]
  refine ⟨a,b,by linarith,by linarith,?_⟩
  unfold b
  field_simp

theorem phase_control (x y z w : ℝ) (hu : x^2+y^2=1) (hv : z^2+w^2=1) :
    |1-(x+z-1)^2| ≤
      3200*((testOne x y z w)^2+(testTwo x y z w)^2)+2*testF x y z w := by
  obtain ⟨a,b,h1,hx,hy⟩ := circle_half x y hu
  obtain ⟨c,d,h2,hz,hw⟩ := circle_half z w hv
  have hN : parN a b c d=1 := by unfold parN; rw [h1,h2,one_mul]
  have hX : x+z-1=parX a b c d := by
    rw [hx,hz]
    unfold parX
    linear_combination (2*d^2)*h1+(1-a^2+b^2)*h2
  have hF : testF x y z w=parF a b c d := by
    unfold testF parF
    rw [hx,hy,hz,hw]
    linear_combination (-2*d^2)*h1+(a^2-b^2-1)*h2
  have hA : testOne x y z w=parA a b c d := by
    have h := testOne_eq x y z w hu hv
    rw [hF,hx,hy,hz,hw] at h
    unfold parF at h
    rw [hx,hy,hz,hw]
    unfold parA
    linear_combination h/5+(8*a*b/5)*h2
  have hB : testTwo x y z w=parB a b c d := by
    have h := testTwo_eq x y z w hu hv
    rw [hF,hx,hy,hz,hw] at h
    unfold parF at h
    rw [hx,hy,hz,hw]
    unfold parB
    linear_combination h/5-(4*a*b/5)*h2+(2*c*d/5)*h1
  have h := hom_control a b c d
  unfold parCost at h
  rw [hN,one_pow,mul_one] at h
  rw [hX,hA,hB,hF]
  exact h

def signChoice (z : ℝ) : ℝ := if 0 ≤ z then 1 else -1

theorem signChoice_mem (z : ℝ) : signChoice z = 1 ∨ signChoice z = -1 := by
  unfold signChoice
  split <;> simp

theorem signChoice_err (z : ℝ) : |z-signChoice z| ≤ |1-z^2| := by
  have h : |z-signChoice z| = |(|z|-1)| := by
    unfold signChoice
    split
    · next h => rw [abs_of_nonneg h]
    · next h =>
        rw [abs_of_neg (lt_of_not_ge h),show -z-1= -(z - -1) by ring,abs_neg]
  rw [h,show 1-z^2= -((|z|-1)*(1+|z|)) by nlinarith [sq_abs z],abs_neg,abs_mul]
  exact le_mul_of_one_le_right (abs_nonneg _) (by
    rw [abs_of_nonneg (by positivity : (0:ℝ)≤1+|z|)]
    linarith [abs_nonneg z])

theorem phase_rounding (x y z w : ℝ) (hu : x^2+y^2=1) (hv : z^2+w^2=1) :
    |(x+z-1)-signChoice (x+z-1)| ≤
      3200*((testOne x y z w)^2+(testTwo x y z w)^2)+2*testF x y z w :=
  (signChoice_err _).trans (phase_control x y z w hu hv)

#print axioms testOne_eq
#print axioms testTwo_eq
#print axioms circle_half
#print axioms phase_control
#print axioms signChoice_mem
#print axioms signChoice_err
#print axioms phase_rounding

end FWPhase
