import FWIRows

/-! Consequences of the one-body moment equations on a finite support.
A candidate equality configuration here has distinct rays as its indices. -/
namespace FWI
open scoped BigOperators
variable {I : Type*} [Fintype I] {m : ℝ}

theorem mass_count (p : I → ℝ) (t : ℝ) (ht : 0 < t)
    (h : ∑ i, p i=1) (hw : ∀ i, p i=1/t) :
    (Fintype.card I : ℝ) = t := by
  simp only [hw,Finset.sum_const,Finset.card_univ,nsmul_eq_mul] at h
  field_simp at h
  linarith


variable (R : Rows I m)

theorem mub_size (h : ∀ i j, i ≠ j → R.L i j = 0 ∨ R.L i j = 1/m) :
    (Fintype.card I : ℝ)=m*(m+1) := by
  have hm : 0 < m := by linarith [R.dim]
  exact mass_count R.p _ (by positivity) R.mass (weight_mub R h)

theorem sic_size (h : ∀ i j, i ≠ j → R.L i j = 0 ∨ R.L i j = 1/(m+1)) :
    (Fintype.card I : ℝ)=m^2 := by
  have hm : 0 < m := by linarith [R.dim]
  exact mass_count R.p _ (by positivity) R.mass (weight_sic R h)

theorem sic_offdiag (h : ∀ i j, i ≠ j → R.L i j = 0 ∨ R.L i j = 1/(m+1))
    (i j : I) (hij : i ≠ j) : R.L i j=1/(m+1) := by
  classical
  have hm := R.dim
  have hm' : 0 < m := by linarith
  let f := fun a => R.p a*((if i=a then 1 else 1/(m+1))-R.L i a)
  have he : ∀ a, f a = (if i=a then (1-1/(m+1))*R.p i else 0)+
      1/(m+1)*R.p a-R.p a*R.L i a := by
    intro a
    unfold f
    by_cases hi : i=a
    · subst a
      simp
      ring
    · rw [if_neg hi,if_neg hi]
      ring
  have hn : ∀ a, 0 ≤ f a := by
    intro a
    unfold f
    apply mul_nonneg (R.pos a).le
    by_cases hi : i=a
    · subst a; simp [R.diag]
    rw [if_neg hi]
    rcases h i a hi with ha|ha
    · rw [ha,sub_zero]; positivity
    · rw [ha,sub_self]
  have hz : ∑ a, f a=0 := by
    simp only [he,Finset.sum_add_distrib,Finset.sum_sub_distrib,Finset.sum_ite_eq,
      Finset.mem_univ,if_true,← Finset.mul_sum,R.mass,R.mean]
    rw [weight_sic R h]
    field_simp
    ring
  have hj := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ => hn a)).mp hz j (Finset.mem_univ j)
  unfold f at hj
  rw [if_neg hij] at hj
  exact (sub_eq_zero.mp ((mul_eq_zero.mp hj).resolve_left (R.pos j).ne')).symm

noncomputable def partners (R : Rows I m) (i : I) : Finset I := by
  classical
  exact Finset.univ.filter (fun j => i=j ∨ R.L i j=0)

theorem mub_class_size (h : ∀ i j, i ≠ j → R.L i j = 0 ∨ R.L i j = 1/m) (i : I) :
    ((partners R i).card : ℝ) = m := by
  classical
  have hm : 0 < m := by linarith [R.dim]
  have he : ∀ j, (if i=j ∨ R.L i j=0 then (1:ℝ) else 0) =
      1-m*R.L i j+(if i=j then m else 0) := by
    intro j
    by_cases hi : i=j
    · subst j; simp [R.diag]
    rcases h i j hi with hz|hz
    · simp [hz,hi]
    · have ht : (1:ℝ)/m ≠ 0 := by positivity
      simp only [hi,hz,ht,or_self,if_false]
      field_simp
  have hsum : (∑ j, R.L i j)=m+1 := by
    have e := R.mean i
    simp only [weight_mub R h,← Finset.mul_sum] at e
    field_simp at e
    nlinarith
  unfold partners
  have hh := Finset.sum_filter (s:=Finset.univ) (p:=fun j => i=j ∨ R.L i j=0) (fun _ => (1:ℝ))
  simp only [Finset.sum_const,nsmul_eq_mul,mul_one,he,Finset.sum_add_distrib,
     Finset.sum_sub_distrib,← Finset.mul_sum,hsum,Finset.sum_ite_eq,
     Finset.mem_univ,if_true,Finset.card_univ,mub_size R h] at hh
  linarith

#print axioms mass_count
#print axioms mub_size
#print axioms sic_size
#print axioms sic_offdiag
#print axioms mub_class_size

end FWI
