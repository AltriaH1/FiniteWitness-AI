import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FunProp

/-! Two-channel minimax on real spaces.
A direct proof of the two-form lemma used in the response-radius argument.
The input is a vector space, which may already include any linear constraints.
No finite dimension or attainment of the outer optimization is assumed here. -/
namespace TwoCosts
open Set
noncomputable section
set_option maxHeartbeats 3000000
variable {E U V H : Type} [AddCommGroup E] [Module ℝ E]
    [NormedAddCommGroup U] [InnerProductSpace ℝ U]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [NormedAddCommGroup H] [InnerProductSpace ℝ H]

def IsQuad (f : E → ℝ) : Prop :=
  ∀ (x y : E) (a b : ℝ), f (a • x + b • y) =
    a^2 * f x + b^2 * f y + a*b*(f (x+y)-f x-f y)

theorem normSq (T : E →ₗ[ℝ] U) :
    IsQuad (fun x => ‖T x‖^2) := by
  intro x y a b
  simp only [map_add, map_smul, norm_add_sq_real, real_inner_smul_left,
    real_inner_smul_right, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  ring

theorem subScaled (f g : E → ℝ) (a : ℝ) (hf : IsQuad f) (hg : IsQuad g) :
    IsQuad (fun x => f x - a*g x) := by
  intro x y b c
  dsimp
  rw [hf x y, hg x y]
  ring

theorem scaleLaw (f : E → ℝ) (hf : IsQuad f) (x : E) (s : ℝ) :
    f (s • x) = s^2 * f x := by
  simpa using hf x x s 0

theorem rotate (f : E → ℝ) (hf : IsQuad f) (x y : E) (a b : ℝ) :
    f (a • x + b • y) + f ((-b) • x + a • y) = (a^2+b^2)*(f x+f y) := by
  rw [hf x y, hf x y]
  ring

theorem balancePoint (f g : E → ℝ) (hf : IsQuad f) (hg : IsQuad g)
    (x y : E) (he : f x + f y = g x + g y) :
    ∃ t : ℝ, f ((1-t) • x + t • y) = g ((1-t) • x + t • y) := by
  let h : ℝ → ℝ := fun t => f ((1-t) • x + t • y)-g ((1-t) • x + t • y)
  have hc : Continuous h := by
    have ht : h = fun t : ℝ => (1-t)^2 * (f x-g x) + t^2 * (f y-g y) +
        (1-t)*t*(f (x+y)-f x-f y-(g (x+y)-g x-g y)) := by
      funext t
      dsimp [h]
      rw [hf x y, hg x y]
      ring
    rw [ht]
    fun_prop
  have ha : h 0 + h 1 = 0 := by
    simp [h]
    linarith
  have hz : (0 : ℝ) ∈ h '' Icc 0 1 := by
    rcases le_total (h 0) 0 with hv|hv
    · exact intermediate_value_Icc (by norm_num : (0:ℝ) ≤ 1) hc.continuousOn
        ⟨hv, by linarith⟩
    · exact intermediate_value_Icc' (by norm_num : (0:ℝ) ≤ 1) hc.continuousOn
        ⟨by linarith, hv⟩
  obtain ⟨t, _, heq⟩ := hz
  exact ⟨t, sub_eq_zero.mp heq⟩

theorem diagonal (f g : E → ℝ) (hf : IsQuad f) (hg : IsQuad g)
    (h : ∀ x, 0 ≤ f x ∨ 0 ≤ g x) (x y : E) (he : f x + f y = g x + g y) :
    0 ≤ f x + f y := by
  obtain ⟨t, ha⟩ := balancePoint f g hf hg x y he
  have p := rotate f hf x y (1-t) t
  have q := rotate g hg x y (1-t) t
  rw [← he] at q
  have ht : 0 < (1-t)^2+t^2 := by nlinarith [sq_nonneg (1-2*t)]
  have hn : 0 ≤ ((1-t)^2+t^2)*(f x+f y) := by
    rcases h ((1-t) • x + t • y) with h₁|h₁ <;>
      rcases h ((-t) • x + (1-t) • y) with h₂|h₂ <;> linarith
  exact nonneg_of_mul_nonneg_right hn ht

theorem pairGate (f g : E → ℝ) (hf : IsQuad f) (hg : IsQuad g)
    (h : ∀ x, 0 ≤ f x ∨ 0 ≤ g x) (x y : E) (hx : g x < 0) (hy : f y < 0) :
    -g x/(f x-g x) ≤ g y/(g y-f y) := by
  have a : 0 < f x - g x := sub_pos.mpr (hx.trans_le ((h x).resolve_right (not_le.mpr hx)))
  have b : 0 < g y - f y := sub_pos.mpr (hy.trans_le ((h y).resolve_left (not_le.mpr hy)))
  let r := Real.sqrt ((g y-f y)/(f x-g x))
  have hr : r^2 * (f x-g x) = g y-f y := by
    rw [show r^2 = (g y-f y)/(f x-g x) from Real.sq_sqrt (div_pos b a).le]
    exact div_mul_cancel₀ _ a.ne'
  have hs : f (r • x) + f y = g (r • x) + g y := by
    rw [scaleLaw f hf, scaleLaw g hg]
    linarith
  have hp := diagonal f g hf hg h (r • x) y hs
  rw [hs, scaleLaw g hg] at hp
  apply (div_le_div_iff₀ a b).mpr
  rw [← hr]
  nlinarith only [mul_nonneg hp a.le]

theorem yuan (f g : E → ℝ) (hf : IsQuad f) (hg : IsQuad g)
    (h : ∀ x, 0 ≤ f x ∨ 0 ≤ g x) :
    ∃ t : ℝ, 0 ≤ t ∧ t ≤ 1 ∧ ∀ x, 0 ≤ t*f x+(1-t)*g x := by
  let S : Set ℝ := {t | t=0 ∨ ∃ x, g x<0 ∧ t= -g x/(f x-g x)}
  have hz : (0:ℝ) ∈ S := Or.inl rfl
  have hn : S.Nonempty := ⟨0,hz⟩
  have hu : ∀ b ∈ S, b ≤ 1 := by
    rintro b (rfl|⟨x,hx,rfl⟩)
    · norm_num
    · have hp := (h x).resolve_right (not_le.mpr hx)
      apply (div_le_iff₀ (by linarith : 0 < f x-g x)).mpr
      linarith
  have lo := le_csSup (show BddAbove S from ⟨1,hu⟩) hz
  have hi := csSup_le hn hu
  refine ⟨sSup S,lo,hi,?_⟩
  intro x
  by_cases hx : g x < 0
  · have hp := (h x).resolve_right (not_le.mpr hx)
    have a := le_csSup (show BddAbove S from ⟨1,hu⟩)
      (show -g x/(f x-g x) ∈ S from Or.inr ⟨x,hx,rfl⟩)
    have b := (div_le_iff₀ (by linarith : 0 < f x-g x)).mp a
    linarith
  · have hgx : 0 ≤ g x := le_of_not_gt hx
    by_cases k : f x < 0
    · have hp : 0 < g x-f x := by linarith
      have hz' : sSup S ≤ g x/(g x-f x) := by
        apply csSup_le hn
        rintro b (rfl|⟨y,hy,rfl⟩)
        · exact div_nonneg hgx hp.le
        · exact pairGate f g hf hg h y x hy k
      have a := (le_div_iff₀ hp).mp hz'
      linarith
    · exact add_nonneg (mul_nonneg lo (le_of_not_gt k))
        (mul_nonneg (sub_nonneg.mpr hi) hgx)

theorem sharedCost (P : E →ₗ[ℝ] U) (Q : E →ₗ[ℝ] V) (A : E →ₗ[ℝ] H)
    (r : ℝ) (h : ∀ x, r^2 * ‖A x‖^2 ≤ max (‖P x‖^2) (‖Q x‖^2)) :
    ∃ t : ℝ, 0 ≤ t ∧ t ≤ 1 ∧ ∀ x, r^2 * ‖A x‖^2 ≤
      t*‖P x‖^2 + (1-t)*‖Q x‖^2 := by
  have m := normSq A
  obtain ⟨t,lo,hi,hs⟩ := yuan _ _ (subScaled _ _ (r^2) (normSq P) m)
    (subScaled _ _ (r^2) (normSq Q) m)
    (fun x => by simpa only [sub_nonneg, le_max_iff] using h x)
  refine ⟨t,lo,hi,fun x => ?_⟩
  have e := hs x
  linarith

/- A third squared term need not have such a common weight. -/
theorem threePointwise (x y : ℝ) :
    3*x^2+y^2 ≤ max (4*x^2) (max ((x+y)^2) ((x-y)^2)) := by
  rw [le_max_iff, le_max_iff]
  by_cases h : y^2 ≤ x^2
  · left
    linarith
  · right
    have z := mul_nonneg (sq_nonneg x) (sub_nonneg.mpr (le_of_not_ge h))
    by_cases a : x^2 ≤ x*y
    · left
      linarith
    · right
      have e : -x*y ≥ x^2 := by
        by_contra! c
        have own := mul_pos (sub_pos.mpr (lt_of_not_ge a)) (show 0<x^2+x*y by linarith)
        nlinarith
      linarith

theorem threeUniform (r t u v : ℝ) (hs : t+u+v=1)
    (h : ∀ x y : ℝ, r*(3*x^2+y^2) ≤ t*(4*x^2)+u*((x+y)^2)+v*((x-y)^2)) :
    3*r ≤ 2 := by
  linarith [h 1 0,h 0 1]

end
end TwoCosts
