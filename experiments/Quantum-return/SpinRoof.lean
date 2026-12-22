/-
Finite consequences used in the two detector models. The concurrence
input below is the inequality from the restricted family of Schmidt
minors. The proof from amplitudes to that input is in the paper.
-/
import SpinDual
noncomputable section
namespace SpinGram
set_option maxHeartbeats 1800000

/-- Scalar part of the pure-state lower bound. -/
theorem four_blocks {u v x y z c : ℝ} (bounded : u^2+v^2+x^2+y^2 ≤ 1)
    (corner : z ≤ u*v) (minors : 2*(u*v-x*y) ≤ c) : 4*z-1 ≤ c := by
  nlinarith [sq_nonneg (u-v),sq_nonneg (x-y)]

/-- Sum the bounds on a finite ensemble. -/
theorem ensemble_bound {ι : Type} [Fintype ι] {p c z : ι → ℝ} {a : ℝ}
    (pos : ∀ i, 0 ≤ p i) (norm : ∑ i, p i = 1)
    (vis : a ≤ ∑ i, p i * (2*z i))
    (lower : ∀ i, 4*z i-1 ≤ c i) :
    2*a-1 ≤ ∑ i, p i * c i := by
  have h : (∑ i, p i * (4*z i-1)) ≤ ∑ i, p i * c i :=
    Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (lower i) (pos i)
  have e : (∑ i, p i * (4*z i-1)) = 2*(∑ i, p i*(2*z i))-1 := by
    simp_rw [mul_sub,mul_one,Finset.sum_sub_distrib]
    rw [norm,Finset.mul_sum]
    congr 1
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [e] at h
  linarith

/-- Mixture budget for a curve of highest amplitude a, lower
total l, full-cat weight h and paired amplitude q. -/
theorem mix_weights {a l : ℝ} (ha : 0 ≤ a) (hl : 0 ≤ l) (hs : a+l ≤ 1) :
    let h := max 0 (2*a-1)
    let q := min a (1-a)
    0 ≤ h ∧ 0 ≤ q ∧ h+q=a ∧ 0 ≤ min l q ∧
    min l q ≤ q ∧ min l q ≤ l ∧ h+2*q+(l-min l q) ≤ 1 := by
  dsimp only
  have hp : 0 ≤ min a (1-a) := le_min ha (by linarith)
  refine ⟨le_max_left _ _,hp,?_,le_min hl hp,min_le_right _ _,min_le_left _ _,?_⟩
  · rcases le_total a (1-a) with m|m
    · rw [min_eq_left m,max_eq_left (by linarith : 2*a-1 ≤ 0)]
      ring
    · rw [min_eq_right m,max_eq_right (by linarith : 0 ≤ 2*a-1)]
      ring
  · rcases le_total a (1-a) with m|m
    · rw [min_eq_left m,max_eq_left (by linarith : 2*a-1 ≤ 0)]
      rcases le_total l a with w|w
      · rw [min_eq_left w]
        linarith
      · rw [min_eq_right w]
        linarith
    · rw [min_eq_right m,max_eq_right (by linarith : 0 ≤ 2*a-1),
        min_eq_left (by linarith : l ≤ 1-a)]
      linarith

/-- Degree two Bernstein rule for an affine combination of costs. -/
theorem bernstein_pair {p q x y u v b t : ℝ} (ht : 0 ≤ t) (hu : t ≤ 1)
    (left : p*x+(1-p)*y ≤ b) (right : q*u+(1-q)*v ≤ b)
    (cross : p*u+(1-p)*v+(q*x+(1-q)*y) ≤ 2*b) :
    ((1-t)*p+t*q)*((1-t)*x+t*u) +
      (1-((1-t)*p+t*q))*((1-t)*y+t*v) ≤ b := by
  have z := sub_nonneg.mpr hu
  nlinarith only [mul_le_mul_of_nonneg_left left (sq_nonneg (1-t)),
    mul_le_mul_of_nonneg_left right (sq_nonneg t),
    mul_le_mul_of_nonneg_left cross (mul_nonneg z ht)]

/-- Extension from any adjacent endpoints to the convolution cost. -/
theorem two_charges {ι : Type} [Fintype ι] {w x y : ι → ℝ} {t b : ℝ}
    (hw : ∀ i, 0 ≤ w i) (hn : ∑ i, w i = 1)
    (h : ∀ i, t*x i+(1-t)*y i ≤ b) :
    (∑ i, w i*(t*x i+(1-t)*y i)) ≤ b := by
  calc
    _ ≤ ∑ i, w i*b := Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (h i) (hw i)
    _ = b := by rw [← Finset.sum_mul,hn,one_mul]

/-- Mixed interior mass in the small block. -/
theorem interior_mix {s a b x y z u : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (ht : a+b=1)
    (he : s*x+(1-s)*y ≤ u) (hi : z ≤ u) :
    (a*s)*x+(a*(1-s))*y+b*z ≤ u := by
  nlinarith only [mul_le_mul_of_nonneg_left he ha,mul_le_mul_of_nonneg_left hi hb,
    congrArg (fun t : ℝ => t*u) ht]

/-- Support of the lower-frequency ball plus capped highest line. -/
theorem capped_support {l a t u v : ℝ}
    (hu : 0 ≤ u) (ha : 0 ≤ a) (hs : a+l ≤ 1) (ht : a ≤ t) :
    l*u+a*v ≤ u+t*max 0 (v-u) := by
  rcases le_total v u with h|h
  · rw [max_eq_left (by linarith : v-u ≤ 0)]
    nlinarith [mul_le_mul_of_nonneg_left h ha,
      mul_le_mul_of_nonneg_right hs hu]
  · rw [max_eq_right (sub_nonneg.mpr h)]
    nlinarith [mul_le_mul_of_nonneg_right ht (sub_nonneg.mpr h),
      mul_le_mul_of_nonneg_right hs hu]

#print axioms four_blocks
#print axioms ensemble_bound
#print axioms mix_weights
#print axioms bernstein_pair
#print axioms two_charges
#print axioms interior_mix
#print axioms capped_support
end SpinGram
