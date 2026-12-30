import SaddleDesign

/-!
# A low-order contact test, by explicit inequalities
No derivative libraries are required. The two test directions use
the same symmetric interval. Used by SevenSites.
-/
noncomputable section
namespace ContactOrder
set_option maxHeartbeats 1800000

def Bounded (f : ℝ → ℝ) :=
  ∃ M : ℝ, 0 ≤ M ∧ ∀ x : ℝ, |x| ≤ 1 → |f x| ≤ M

theorem base (a : ℝ) : Bounded (fun _ => a) :=
  ⟨|a|, abs_nonneg a, fun _ _ => le_rfl⟩

theorem step (a : ℝ) {f : ℝ → ℝ} (hf : Bounded f) :
    Bounded (fun x => a + x*f x) := by
  obtain ⟨M,hm,fb⟩ := hf
  refine ⟨|a| + M, add_nonneg (abs_nonneg a) hm, ?_⟩
  intro x hx
  apply le_trans (abs_add_le _ _)
  rw [abs_mul]
  exact add_le_add le_rfl (le_trans (mul_le_of_le_one_left (abs_nonneg _) hx) (fb x hx))

theorem reflect {f : ℝ → ℝ} (hf : Bounded f) :
    Bounded (fun x => f (-x)) := by
  obtain ⟨M,hm,fb⟩ := hf
  exact ⟨M,hm,fun x hx => fb (-x) (by rwa [abs_neg])⟩

theorem intercept {a : ℝ} {f : ℝ → ℝ} (hf : Bounded f)
    (test : ∀ x : ℝ, 0 < x → x ≤ 1 → 0 ≤ a+x*f x) : 0 ≤ a := by
  obtain ⟨M,hm,fb⟩ := hf
  by_contra! hn
  let D := 1+M+|a|
  have hd : 0 < D := by unfold D; positivity
  let t := -a/D
  have ht : 0 < t := div_pos (neg_pos.mpr hn) hd
  have hu : t ≤ 1 := by
    apply (div_le_iff₀ hd).mpr
    unfold D
    linarith only [hm,neg_le_abs a]
  have hf' : f t < D := by
    have h := le_trans (le_abs_self _) (fb t (by rwa [abs_of_pos ht]))
    unfold D
    linarith only [h,abs_nonneg a]
  have he : t*D = -a := div_mul_cancel₀ _ hd.ne'
  linarith only [test t ht hu, he, mul_lt_mul_of_pos_left hf' ht]

theorem contact {a b c : ℝ} {g : ℝ → ℝ} (hg : Bounded g)
    (h : ∀ x : ℝ, |x| ≤ 1 → 0 ≤ a*x + b*x^2 + c*x^3 + x^4*g x) :
    a=0 ∧ 0 ≤ b ∧ (b=0 → c=0) := by
  have e : 0 ≤ a := by
    apply intercept (step b (step c hg))
    intro x hx hu
    apply nonneg_of_mul_nonneg_left _ hx
    linarith only [h x (by rwa [abs_of_pos hx])]
  have f : 0 ≤ -a := by
    apply intercept (step b (step (-c) (reflect hg)))
    intro x hx hu
    apply nonneg_of_mul_nonneg_left _ hx
    linarith only [h (-x) (by rwa [abs_neg, abs_of_pos hx])]
  have a0 : a=0 := by linarith
  subst a
  have bp : 0 ≤ b := by
    apply intercept (step c hg)
    intro x hx hu
    apply nonneg_of_mul_nonneg_left _ (pow_pos hx 2)
    linarith only [h x (by rwa [abs_of_pos hx])]
  refine ⟨rfl,bp,?_⟩
  intro b0
  subst b
  have l : 0 ≤ c := by
    apply intercept hg
    intro x hx hu
    apply nonneg_of_mul_nonneg_left _ (pow_pos hx 3)
    linarith only [h x (by rwa [abs_of_pos hx])]
  have u : 0 ≤ -c := by
    apply intercept (reflect hg)
    intro x hx hu
    apply nonneg_of_mul_nonneg_left _ (pow_pos hx 3)
    linarith only [h (-x) (by rwa [abs_neg,abs_of_pos hx])]
  linarith

def tail (d e f g k x : ℝ) := d+x*(e+x*(f+x*(g+x*k)))
theorem tail_bound (d e f g k : ℝ) : Bounded (tail d e f g k) :=
  step d (step e (step f (step g (base k))))

#print axioms base
#print axioms step
#print axioms reflect
#print axioms intercept
#print axioms contact
#print axioms tail_bound
end ContactOrder
