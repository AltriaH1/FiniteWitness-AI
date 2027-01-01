import FWIEnergy

/-! Exact equality conditions on the support. The input matrix is the
matrix of squared line overlaps of a weighted complex projective 2-design.
A row-distance identity proves the relevant partition without a rank count. -/
namespace FWI
open scoped BigOperators
variable {I : Type*} [Fintype I]

structure Rows (I : Type*) [Fintype I] (m : ℝ) where
  p : I → ℝ
  L : I → I → ℝ
  dim : 1 < m
  pos : ∀ i, 0 < p i
  mass : ∑ i, p i = 1
  symm : ∀ i j, L i j = L j i
  diag : ∀ i, L i i = 1
  mean : ∀ i, ∑ j, p j * L i j = 1/m
  pair : ∀ i j, ∑ a, p a * (L i a * L j a) = (1+L i j)/(m*(m+1))

variable {m : ℝ} (R : Rows I m)

theorem row_two (i : I) :
    ∑ a, R.p a * (R.L i a)^2 = 2/(m*(m+1)) := by
  simp only [sq,R.pair,R.diag]
  norm_num

theorem weight (k : ℝ) (i : I) (hk : 0 < k)
    (h : ∀ j, i ≠ j → R.L i j = 0 ∨ R.L i j = 1/k) :
    (k-1)*R.p i = k*(2/(m*(m+1)))-1/m := by
  classical
  have he : ∀ a, k*(R.p a*(R.L i a)^2)-R.p a*R.L i a =
      if i=a then (k-1)*R.p i else 0 := by
    intro a
    by_cases hi : i=a
    · subst a
      simp [R.diag]
      ring
    · rw [if_neg hi]
      rcases h a hi with h0|h1
      · simp [h0]
      · rw [h1]
        field_simp
        ring
  rw [← row_two R i,← R.mean i, Finset.mul_sum,← Finset.sum_sub_distrib]
  simp only [he, Finset.sum_ite_eq,Finset.mem_univ,if_true]

theorem weight_mub (h : ∀ i j, i ≠ j → R.L i j = 0 ∨ R.L i j = 1/m) (i : I) :
    R.p i = 1/(m*(m+1)) := by
  have hm := R.dim
  have hm' : 0 < m := by linarith
  apply mul_left_cancel₀ (show m-1 ≠ 0 by linarith)
  rw [weight R m i hm' (h i)]
  field_simp
  ring

theorem weight_sic (h : ∀ i j, i ≠ j → R.L i j = 0 ∨ R.L i j = 1/(m+1)) (i : I) :
    R.p i = 1/m^2 := by
  have hm := R.dim
  have hm' : 0 < m := by linarith
  apply mul_left_cancel₀ (show m+1-1 ≠ 0 by linarith)
  rw [weight R (m+1) i (by positivity) (h i)]
  field_simp
  ring

theorem row_distance (i j : I) (hij : R.L i j = 0) :
    ∑ a, R.p a * (R.L i a-R.L j a)^2 = 2/(m*(m+1)) := by
  have h : ∀ a, R.p a * (R.L i a-R.L j a)^2 =
      R.p a*(R.L i a)^2+R.p a*(R.L j a)^2-2*(R.p a*(R.L i a*R.L j a)) := by
    intro a
    ring
  simp only [h,Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,
    row_two,R.pair,hij]
  ring

theorem identical_outside (h : ∀ i j, i ≠ j → R.L i j = 0 ∨ R.L i j = 1/m)
    (i j : I) (hij : R.L i j=0) (a : I) (hi : i ≠ a) (hj : j ≠ a) :
    R.L i a = R.L j a := by
  classical
  have ht : i ≠ j := by
    intro ht
    subst j
    rw [R.diag] at hij
    norm_num at hij
  let f := fun x => R.p x * (R.L i x-R.L j x)^2 -
      (if i=x then R.p i else 0) - (if j=x then R.p j else 0)
  have hn : ∀ x, 0 ≤ f x := by
    intro x
    unfold f
    by_cases hi : i=x
    · subst x
      simp [R.diag,R.symm j i,hij,ht.symm]
    by_cases hj : j=x
    · subst x
      simp [R.diag,hij,ht]
    simp only [if_neg hi,if_neg hj,sub_zero]
    exact mul_nonneg (R.pos x).le (sq_nonneg _)
  have hz : ∑ x, f x = 0 := by
    unfold f
    rw [Finset.sum_sub_distrib,Finset.sum_sub_distrib,row_distance R i j hij]
    simp only [Finset.sum_ite_eq,Finset.mem_univ,if_true,weight_mub R h]
    ring
  have he := (Finset.sum_eq_zero_iff_of_nonneg (fun x _ => hn x)).mp hz a (Finset.mem_univ a)
  unfold f at he
  simp only [if_neg hi,if_neg hj,sub_zero] at he
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp he).resolve_left (R.pos a).ne'))

theorem class_transitive (h : ∀ i j, i ≠ j → R.L i j = 0 ∨ R.L i j = 1/m)
    {i j a : I} (hij : i=j ∨ R.L i j=0) (hja : j=a ∨ R.L j a=0) :
    i=a ∨ R.L i a=0 := by
  rcases hij with rfl|ho
  · exact hja
  rcases hja with rfl|hz
  · exact .inr ho
  by_cases he : i=a
  · exact .inl he
  have ht : j ≠ a := by
    intro hj
    subst a
    rw [R.diag] at hz
    norm_num at hz
  exact .inr ((identical_outside R h i j ho a he ht).trans hz)

#print axioms row_two
#print axioms weight
#print axioms weight_mub
#print axioms weight_sic
#print axioms row_distance
#print axioms identical_outside
#print axioms class_transitive

end FWI
