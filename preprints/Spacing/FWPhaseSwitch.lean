import FWPhaseArc
import FWFourteen

open Set
noncomputable section
namespace Prism

set_option maxHeartbeats 1800000

/-- Only spacings one and five can attain the largest acceptance probability. -/
theorem other_gaps14 {x : ℝ} (hx : 0 ≤ x) (hy : x ≤ 1)
    {h : ℕ} (ha : 2 ≤ h) (hb : h ≤ 4) : accept14 h x < accept14 5 x := by
  have h25 : 0 ≤ x^25 := pow_nonneg hx _
  have hh : h=2 ∨ h=3 ∨ h=4 := by omega
  unfold accept14
  rw [coeff14_5.1,coeff14_5.2]
  rcases hh with h|h|h
  · subst h
    rw [coeff14_2.1,coeff14_2.2]
    norm_num
    linarith only [h25,pow_nonneg hx 4]
  · subst h
    rw [coeff14_3.1,coeff14_3.2]
    norm_num
    linarith only [h25,pow_nonneg hx 9]
  subst h
  rw [coeff14_4.1,coeff14_4.2]
  norm_num
  have h9 := pow_le_pow_of_le_one hx hy (show 9 ≤ 16 by decide)
  have hu : x^9 ≤ 1 := by simpa using pow_le_pow_of_le_one hx hy (show 0 ≤ 9 by decide)
  have hd : x^16 - x^25 ≤ 1/4 := by
    linarith only [mul_nonneg (sub_nonneg.mpr h9) (sub_nonneg.mpr hu),
      sq_nonneg (x^9-1/2)]
  linarith only [h25,hd]

def bias14 : ℝ := 65319920421787/106367863738368 - 8/15
def gain14 : ℝ := 9832592375/98125335552
def change14 := arc bias14 gain14 (2/15)

theorem change_formula (x : ℝ) :
    change14 x = accept14 5 x - accept14 1 x := by
  unfold change14 arc bias14 gain14 accept14
  rw [coeff14_5.1, coeff14_5.2, coeff14_1.1, coeff14_1.2]
  norm_num
  ring

theorem transitions14 :
    ∃ l r : ℝ, l ∈ Ioo (60571148/100000000) (60571149/100000000) ∧
      r ∈ Ioo (97162164/100000000) (97162165/100000000) ∧
      change14 l = 0 ∧ change14 r = 0 := by
  have con : Continuous change14 := arc_continuous _ _ _
  have lower : (0:ℝ) ∈ Ioo (change14 (60571149/100000000)) (change14 (60571148/100000000)) := by
    norm_num [change14, arc, bias14, gain14, mem_Ioo]
  have higher : (0:ℝ) ∈ Ioo (change14 (97162164/100000000)) (change14 (97162165/100000000)) := by
    norm_num [change14, arc, bias14, gain14, mem_Ioo]
  obtain ⟨l,hl,hl'⟩ := intermediate_value_Ioo'
    (show (60571148:ℝ)/100000000 ≤ 60571149/100000000 by norm_num) con.continuousOn lower
  obtain ⟨r,hr,hr'⟩ := intermediate_value_Ioo
    (show (97162164:ℝ)/100000000 ≤ 97162165/100000000 by norm_num) con.continuousOn higher
  exact ⟨l,r,hl,hr,hl',hr'⟩

def sole14 (h : ℕ) (x : ℝ) :=
  ∀ j : ℕ, 1 ≤ j → j ≤ 5 → h ≠ j → accept14 j x < accept14 h x

theorem first14 {x : ℝ} (hx : 0 ≤ x) (hy : x ≤ 1) (hn : change14 x < 0) :
    sole14 1 x := by
  rw [change_formula] at hn
  have h := sub_neg.mp hn
  intro j a b c
  by_cases e : j=5
  · rwa [e]
  exact (other_gaps14 hx hy (by omega) (by omega)).trans h

theorem fifth14 {x : ℝ} (hx : 0 ≤ x) (hy : x ≤ 1) (hn : 0 < change14 x) :
    sole14 5 x := by
  rw [change_formula] at hn
  intro j a b c
  by_cases e : j=1
  · rw [e]
    exact sub_pos.mp hn
  exact other_gaps14 hx hy (by omega) (by omega)

/-- A complete classification over the continuous visibility range.
At the two ties, other_gaps14 excludes every remaining gap. -/
theorem switch14 :
    ∃ l r : ℝ, l ∈ Ioo (60571148/100000000) (60571149/100000000) ∧
      r ∈ Ioo (97162164/100000000) (97162165/100000000) ∧
      accept14 5 l = accept14 1 l ∧ accept14 5 r = accept14 1 r ∧
      (∀ x ∈ Ico 0 l, sole14 5 x) ∧ (∀ x ∈ Ioo l r, sole14 1 x) ∧
      (∀ x ∈ Ioc r 1, sole14 5 x) := by
  obtain ⟨l,r,hl,hr,h₀,h₁⟩ := transitions14
  have hp : 0 < l := by linarith [hl.1]
  have hq : r < 1 := by linarith [hr.2]
  have hs : l < r := by linarith [hl.2,hr.1]
  have hb : 0 < gain14 := by norm_num [gain14]
  obtain ⟨a,b,c⟩ := arc_regions hb hp hs h₀ h₁
  rw [change_formula] at h₀ h₁
  refine ⟨l,r,hl,hr,sub_eq_zero.mp h₀,sub_eq_zero.mp h₁,?_,?_,?_⟩
  · intro x hx
    exact fifth14 hx.1 (hx.2.trans (hs.trans hq)).le (a x hx.1 hx.2)
  · intro x hx
    exact first14 (hp.trans hx.1).le (hx.2.trans hq).le (b x hx.1 hx.2)
  intro x hx
  exact fifth14 ((hp.trans hs).trans hx.1).le hx.2 (c x hx.1)

#print axioms other_gaps14
#print axioms change_formula
#print axioms transitions14
#print axioms first14
#print axioms fifth14
#print axioms switch14

end Prism
