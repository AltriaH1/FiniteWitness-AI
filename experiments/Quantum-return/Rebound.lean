/-
Sharp initial bound for affine readouts with a bounded dip in the
background. The index type denotes times strictly after preparation.
A preorder allows several settings with a common order coordinate.
-/
import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
noncomputable section
namespace Rebound
set_option maxHeartbeats 1300000
variable {ι : Type*} [Preorder ι]

def hit (l u r b g : ℝ) : Prop :=
  ∃ p : ℝ, 0 ≤ p ∧ p ≤ r ∧ l ≤ b + p*g ∧ b+p*g ≤ u

theorem responds {l u r b g : ℝ} (hlu : l ≤ u) (hr : 0 ≤ r) (hg : 0 ≤ g) :
    hit l u r b g ↔ b ≤ u ∧ l ≤ b+r*g := by
  constructor
  · rintro ⟨p,hp,pr,lc,cu⟩
    constructor
    · linarith [mul_nonneg hp hg]
    · linarith [mul_le_mul_of_nonneg_right pr hg]
  · rintro ⟨bu,lc⟩
    by_cases h : l ≤ b
    · exact ⟨0,le_rfl,hr,by simpa using h,by simpa using bu⟩
    have gp : 0 < g := by
      by_contra! hi
      have : g = 0 := le_antisymm hi hg
      simp [this] at lc
      exact h lc
    have eq : b + (l-b)/g*g = l := by rw [div_mul_cancel₀ _ gp.ne']; ring
    exact ⟨(l-b)/g,div_nonneg (by linarith) hg,
           (div_le_iff₀ gp).mpr (by linarith),eq.ge,eq.le.trans hlu⟩

def past (u : ι → ℝ) (i : ι) : ℝ := sInf {z : ℝ | ∃ k, k ≤ i ∧ u k = z}

theorem past_le {u : ι → ℝ} (hu : ∀ i, 0 ≤ u i) {i j : ι} (h : i ≤ j) :
    past u j ≤ u i := by
  apply csInf_le
  · refine ⟨0,?_⟩
    rintro _ ⟨k,_,rfl⟩
    exact hu k
  · exact ⟨i,h,rfl⟩

theorem le_past {u : ι → ℝ} {x : ℝ} {i : ι} (h : ∀ k, k ≤ i → x ≤ u k) :
    x ≤ past u i := by
  apply le_csInf
  · exact ⟨u i,i,le_rfl,rfl⟩
  · rintro _ ⟨k,hk,rfl⟩
    exact h k hk

theorem past_anti {u : ι → ℝ} (hu : ∀ i, 0 ≤ u i) {i j : ι} (h : i ≤ j) :
    past u j ≤ past u i :=
  le_past fun _ hk => past_le hu (hk.trans h)

def possible (a r c d : ℝ) (l u : ι → ℝ) : Prop :=
  ∃ b g : ℝ, ∃ B G : ι → ℝ,
    0 ≤ b ∧ 0 ≤ g ∧ b+g ≤ 1 ∧ hit a 1 r b g ∧
    (∀ i, 0 ≤ B i ∧ 0 ≤ G i ∧ B i+G i ≤ 1 ∧ G i ≤ c*(1-b) ∧ hit (l i) (u i) 1 (B i) (G i)) ∧
    ∀ i j, i ≤ j → min b (B j) ≤ B i+d

def strong (a r c d : ℝ) (l u : ι → ℝ) : Prop :=
  ∃ b g w : ℝ, ∃ B : ι → ℝ,
    0 ≤ b ∧ 0 ≤ g ∧ b+g = 1 ∧ hit a a r b g ∧ 0 ≤ w ∧ w ≤ c*g ∧
    (∀ i, 0 ≤ B i ∧ B i ≤ b ∧ B i+w ≤ 1 ∧ hit (l i) (u i) 1 (B i) w) ∧
    ∀ i j, i ≤ j → B j ≤ B i+d

def cuts (a r c d : ℝ) (l u : ι → ℝ) : Prop :=
  ∀ i j, i ≤ j → (1-r)*(l j-u i-d) ≤ c*(1-a)

variable {a r c d : ℝ} {l u : ι → ℝ}
theorem necessary (hr : 0 ≤ r) (hr1 : r ≤ 1) (hc : 1 ≤ c)
    (h : possible a r c d l u) : cuts a r c d l u := by
  obtain ⟨b,g,B,G,_,hg,bg,⟨p,hp,pr,ha,_⟩,ok,valley⟩ := h
  have ab : (1-r)*(1-b) ≤ 1-a := by
    nlinarith only [ha,mul_le_mul_of_nonneg_right pr hg,
      mul_le_mul_of_nonneg_left (show g ≤ 1-b by linarith) hr]
  intro i j ij
  obtain ⟨_,gi,_,_,pi,hpi,_,_,hi⟩ := ok i
  obtain ⟨_,gj,bj,gjc,pj,_,hpj,hj,_⟩ := ok j
  have ui : B i ≤ u i := by linarith [mul_nonneg hpi gi]
  have lj : l j ≤ B j+G j := by linarith [mul_le_mul_of_nonneg_right hpj gj]
  have vv : l j-u i-d ≤ c*(1-b) := by
    rcases min_le_iff.mp (valley i j ij) with t|t
    · nlinarith only [t,ui,lj,bj,
        mul_le_mul_of_nonneg_right hc (show 0 ≤ 1-b by linarith)]
    · linarith
  calc
    _ ≤ (1-r)*(c*(1-b)) := mul_le_mul_of_nonneg_left vv (by linarith)
    _ = c*((1-r)*(1-b)) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left ab (by linarith)

theorem width (ha : 0 ≤ a) (ha1 : a ≤ 1) (hr : 0 ≤ r)
    (hc : 1 ≤ c) (hl : ∀ i, l i ≤ 1) (hu : ∀ i, 0 ≤ u i) (hd : 0 ≤ d)
    (h : cuts a r c d l u) :
    ∃ g : ℝ, 1-a ≤ g ∧ g ≤ 1 ∧ (1-r)*g ≤ 1-a ∧
    ∀ i j, i ≤ j → l j-u i-d ≤ c*g := by
  by_cases t : 1-r ≤ 1-a
  · exact ⟨1,by linarith,le_rfl,by linarith,
        fun i j _ => by linarith [hl j,hu i]⟩
  have hp : 0 < 1-r := by linarith
  refine ⟨(1-a)/(1-r),?_,?_,?_,?_⟩
  · rw [le_div_iff₀ hp]
    nlinarith
  · rw [div_le_iff₀ hp]
    linarith
  · rw [mul_div_cancel₀ _ hp.ne']
  · intro i j ij
    rw [← mul_div_assoc,le_div_iff₀ hp,mul_comm]
    exact h i j ij

theorem sufficient (ha : 0 ≤ a) (ha1 : a ≤ 1) (hr : 0 ≤ r)
    (hc : 1 ≤ c) (hd : 0 ≤ d) (hu : ∀ i, 0 ≤ u i)
    (hlu : ∀ i, l i ≤ u i) (hl : ∀ i, l i ≤ 1)
    (h : cuts a r c d l u) : strong a r c d l u := by
  obtain ⟨g,ga,g1,gr,gw⟩ := width ha ha1 hr hc hl hu hd h
  have hg : 0 ≤ g := by linarith
  let w := min 1 (c*g)
  have w1 : w ≤ 1 := min_le_left _ _
  have w2 : w ≤ c*g := min_le_right _ _
  have wg : g ≤ w := le_min g1 (by nlinarith)
  have hw : 0 ≤ w := hg.trans wg
  let B := fun i => min (1-w) (min (u i) (past u i+d))
  refine ⟨1-g,g,w,B,by linarith,hg,by ring,?_,hw,w2,?_,?_⟩
  · exact (responds le_rfl hr hg).mpr ⟨by linarith,by linarith⟩
  · intro i
    have pb : 0 ≤ past u i := le_past fun k _ => hu k
    have bl : B i ≤ 1-w := min_le_left _ _
    refine ⟨le_min (by linarith) (le_min (hu i) (by linarith)),
      by linarith,by linarith,(responds (hlu i) zero_le_one hw).mpr ⟨?_,?_⟩⟩
    · exact (min_le_right _ _).trans (min_le_left _ _)
    · have lo : l i-w-d ≤ past u i := by
        apply le_past
        intro k ki
        have : l i-u k-d ≤ w := le_min (by linarith [hl i,hu k]) (gw k i ki)
        linarith
      have bv : l i-w ≤ B i := le_min (by linarith [hl i]) (le_min (by linarith [hlu i]) (by linarith))
      linarith
  · intro i j ij
    have jb : B j ≤ 1-w := min_le_left _ _
    have jp : B j ≤ past u j+d := (min_le_right _ _).trans (min_le_right _ _)
    have bd : B j-d ≤ B i := le_min (by linarith) (le_min
      (by linarith [past_le hu ij]) (by linarith [past_anti hu ij]))
    linarith

theorem relax (ab : a ≤ 1) (h : strong a r c d l u) : possible a r c d l u := by
  obtain ⟨b,g,w,B,hb,hg,bg,⟨p,hp,pr,pa,ap⟩,hw,wc,good,down⟩ := h
  refine ⟨b,g,B,fun _ => w,hb,hg,bg.le,⟨p,hp,pr,pa,ap.trans ab⟩,?_,?_⟩
  · intro i
    obtain ⟨hb',_,hw',hit'⟩ := good i
    exact ⟨hb',hw,hw',by rwa [show 1-b=g by linarith],hit'⟩
  · exact fun i j ij => (min_le_right _ _).trans (down i j ij)

theorem exact_projection (ha : 0 ≤ a) (ha1 : a ≤ 1) (hr : 0 ≤ r) (hr1 : r ≤ 1)
    (hc : 1 ≤ c) (hd : 0 ≤ d) (hu : ∀ i, 0 ≤ u i)
    (hlu : ∀ i, l i ≤ u i) (hl : ∀ i, l i ≤ 1) :
    possible a r c d l u ↔ cuts a r c d l u :=
  ⟨necessary hr hr1 hc,fun h => relax ha1 (sufficient ha ha1 hr hc hd hu hlu hl h)⟩

#print axioms responds
#print axioms necessary
#print axioms width
#print axioms sufficient
#print axioms relax
#print axioms exact_projection
end Rebound
