/-
Dual bounds for weighted rotation measurements. Matrices are finite
complex Gram matrices, as in SpinGram. We use the bilinear pairing
sum_ij Re(A_ij B_ij). Put the transpose on one matrix for Tr(A B).
-/
import SpinGram
noncomputable section
namespace SpinGram
open scoped ComplexConjugate
set_option maxHeartbeats 1800000

variable {ι : Type} [Fintype ι]
def pairing (A B : Mat ι) : ℝ := ∑ i, ∑ j, (A i j * B i j).re

theorem pos_total {A : Mat ι} (h : PSD A) :
    0 ≤ ∑ i, ∑ j, (A i j).re := by
  obtain ⟨β,hβ,X,hX⟩ := h
  have he : (∑ i, ∑ j, A i j) =
      ∑ k, conj (∑ i, X k i) * (∑ j, X k j) := by
    simp only [hX,map_sum]
    simp_rw [Finset.sum_mul,Finset.mul_sum]
    conv_lhs =>
      arg 2
      ext i
      rw [Finset.sum_comm]
    rw [Finset.sum_comm]
  simp only [← Complex.re_sum]
  rw [he,Complex.re_sum]
  exact Finset.sum_nonneg fun _ _ => by rw [entry]; positivity

theorem pos_pair {A B : Mat ι} (ha : PSD A) (hb : PSD B) :
    0 ≤ pairing A B := pos_total (schur ha hb)

theorem pairing_add (A B C : Mat ι) : pairing (A+B) C = pairing A C + pairing B C := by
  simp only [pairing,Pi.add_apply,add_mul,Complex.add_re,Finset.sum_add_distrib]
theorem pairing_sub (A B C : Mat ι) : pairing (A-B) C = pairing A C - pairing B C := by
  simp only [pairing,Pi.sub_apply,sub_mul,Complex.sub_re,Finset.sum_sub_distrib]
theorem pairing_add' (A B C : Mat ι) : pairing C (A+B) = pairing C A + pairing C B := by
  simp only [pairing,Pi.add_apply,mul_add,Complex.add_re,Finset.sum_add_distrib]
theorem pairing_sub' (A B C : Mat ι) : pairing C (A-B) = pairing C A - pairing C B := by
  simp only [pairing,Pi.sub_apply,mul_sub,Complex.sub_re,Finset.sum_sub_distrib]

theorem dual {D R P X : Mat ι}
    (dp : PSD (D+R)) (dm : PSD (D-R)) (hp : PSD (P+X)) (hm : PSD (P-X)) :
    |pairing R X| ≤ pairing D P := by
  have a := pos_pair dp hp
  have b := pos_pair dm hm
  have c := pos_pair dp hm
  have d := pos_pair dm hp
  simp only [pairing_add,pairing_sub,pairing_add',pairing_sub'] at a b c d
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem diagonal_cost [DecidableEq ι] (D : Mat ι) (p : ι → ℝ) :
    pairing D (fun i j => if i=j then (p i : ℂ) else 0) = ∑ i, (D i i).re * p i := by
  unfold pairing
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.sum_eq_single i]
  · simp [Complex.mul_re]
  · intro j _ ne
    simp [Ne.symm ne]
  · simp

theorem flat_bound [DecidableEq ι] {D R X : Mat ι} {p : ι → ℝ} {b : ℝ}
    (hn : ∑ i, p i = 1) (hq : ∀ i, 0 ≤ p i) (hd : ∀ i, (D i i).re ≤ b)
    (dp : PSD (D+R)) (dm : PSD (D-R))
    (hp : PSD ((fun i j => if i=j then (p i : ℂ) else 0)+X))
    (hm : PSD ((fun i j => if i=j then (p i : ℂ) else 0)-X)) :
    |pairing R X| ≤ b := by
  have h := dual dp dm hp hm
  rw [diagonal_cost] at h
  refine h.trans ((Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (hd i) (hq i)).trans ?_)
  rw [← Finset.mul_sum,hn,mul_one]

theorem corner {u v a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hm : 0 ≤ b-v) (hp : 0 ≤ b+v) {r : ℝ}
    (h1 : r^2 ≤ (a+u)*(b+v)) (h2 : r^2 ≤ (a-u)*(b-v)) :
    r^2 ≤ a*b := by
  by_cases t : b=0
  · have : v=0 := by linarith
    simpa [this,t] using h1
  apply le_of_mul_le_mul_left _ (lt_of_le_of_ne hb (Ne.symm t))
  nlinarith only [mul_le_mul_of_nonneg_left h1 hm,mul_le_mul_of_nonneg_left h2 hp,
    mul_nonneg ha (sq_nonneg v)]

theorem product_cap {p q a b : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (h1 : p+q ≤ 1) (h2 : a+b ≤ 1) :
    (p*a)*(q*b) ≤ (1/4)^2 := by
  have x : p*q ≤ 1/4 := by nlinarith [sq_nonneg (p-q)]
  have y : a*b ≤ 1/4 := by nlinarith [sq_nonneg (a-b)]
  nlinarith only [mul_le_mul x y (mul_nonneg ha hb) (by norm_num)]

theorem seven {z r s : ℝ} (hz : |z| ≤ 0.197)
    (hr : r^2 ≤ (1/4)^2) (hs : s=z+2*0.514*r) : |s| ≤ 0.454 := by
  have x := abs_le.mp hz
  apply abs_le.mpr
  constructor <;> nlinarith

theorem budget {s y : ℝ} (h : |s| ≤ 0.454) (e : |y-s| ≤ 0.05) :
    |y| ≤ 0.504 := by
  obtain ⟨h1,h2⟩ := abs_le.mp h
  obtain ⟨e1,e2⟩ := abs_le.mp e
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem conv_limit {s a b m d e c : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b ≤ 1)
    (hm : m ≤ c) (hd : s*d+(1-s)*m ≤ c) (he : (1-s)*e+s*m ≤ c) :
    (a*s)*d+(b*(1-s))*e+(1-a*s-b*(1-s))*m ≤ c := by
  nlinarith only [mul_le_mul_of_nonneg_left hd ha,mul_le_mul_of_nonneg_left he hb,
    mul_le_mul_of_nonneg_left hm (sub_nonneg.mpr hab)]

#print axioms pos_total
#print axioms pos_pair
#print axioms dual
#print axioms diagonal_cost
#print axioms flat_bound
#print axioms corner
#print axioms product_cap
#print axioms seven
#print axioms budget
#print axioms conv_limit
end SpinGram
