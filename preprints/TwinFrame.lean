import TwinBound
import Mathlib.Data.Real.Sqrt
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.FieldSimp

/-! Exact existence of a paired rule at the next integer by two
one-dimensional intermediate value arguments. All cosines are scaled
by 2r. Coordinates along a second, perpendicular axis vanish for the
same pair of particles. -/
namespace TwinFit
open TwinBound Set
noncomputable section
set_option maxHeartbeats 3400000

def L : ℝ := 1011177725/1000000
def H : ℝ := 1011177750/1000000
def A : ℝ := 9/10
def B : ℝ := 14/10
def E : ℝ := 1 / Real.sqrt d
def s (x : ℝ) := d-1/x^2
def y (x : ℝ) := 1 / Real.sqrt (d+s x)
def F (x : ℝ) := force x + force (y x)
def G (x : ℝ) := tide x + tide (y x)
def need (x : ℝ) := 914355 - 914351 * force E - F x

theorem reciprocal {x : ℝ} (hx : 0 < x) :
    0 < 1 / Real.sqrt x ∧ (1 / Real.sqrt x)^2*x=1 := by
  constructor
  · positivity
  · rw [div_pow,Real.sq_sqrt hx.le,one_pow,div_mul_cancel₀ _ hx.ne']

theorem basic {x : ℝ} (hx : A ≤ x) :
    0 < x ∧ 0 < s x ∧ s x < d ∧ x^2*(d-s x)=1 := by
  have hp : 0 < x := lt_of_lt_of_le (by norm_num [A]) hx
  have he := pow_le_pow_left₀ (by norm_num [A] : 0 ≤ A) hx 2
  have ht : 1/x^2 ≤ 5/4 := by
    apply (div_le_iff₀ (by positivity : 0 < x^2)).2
    norm_num [A] at he
    linarith only [he]
  refine ⟨hp, ?_, ?_, ?_⟩
  · have hd : 5/4 < d := by norm_num [d,r]
    unfold s
    linarith only [ht,hd]
  · exact sub_lt_self _ (by positivity)
  · unfold s
    rw [sub_sub_cancel, mul_one_div_cancel (by positivity : x^2 ≠ 0)]

theorem far {x : ℝ} (hx : A ≤ x) :
    1/2 ≤ y x ∧ y x ≤ 61/100 ∧ (y x)^2 * (d+s x) = 1 := by
  obtain ⟨hp,hp',_,_⟩ := basic hx
  have hd : 199/100 < d ∧ d < 2 := by norm_num [d,r]
  have hv : 1/x^2 ≤ 5/4 := by
    apply (div_le_iff₀ (by positivity : 0 < x^2)).2
    have he := pow_le_pow_left₀ (by norm_num [A] : 0 ≤ A) hx 2
    norm_num [A] at he
    linarith only [he]
  have hb : 273/100 ≤ d+s x ∧ d+s x ≤ 4 := by
    unfold s
    constructor <;> linarith [show 0 < 1/x^2 by positivity]
  have ht : 0 < y x ∧ (y x)^2 * (d+s x) = 1 := reciprocal (by linarith)
  have lo := mul_le_mul_of_nonneg_left hb.1 (sq_nonneg (y x))
  have hi := mul_le_mul_of_nonneg_left hb.2 (sq_nonneg (y x))
  refine ⟨?_,?_,ht.2⟩
  · by_contra! e
    have z := mul_pos (sub_pos.mpr e) (show 0 < 1/2 + y x by linarith [ht.1])
    linarith only [z,ht.2,hi]
  · nlinarith only [lo,ht.2]

theorem pair {x : ℝ} (hx : A ≤ x) (hu : x ≤ H) :
    site x (s x) ∧ site (y x) (-s x) ∧ 0 < s x ∧ s x < 2*r := by
  obtain ⟨hp,hp',hup,eq⟩ := basic hx
  obtain ⟨hf,_,eq'⟩ := far hx
  have ha : s x < 2*r := by
    change d-1/x^2 < 2*r
    have ht : d-2*r < 1/x^2 := by
      rw [lt_div_iff₀ (by positivity : 0 < x^2)]
      have he := pow_le_pow_left₀ hp.le hu 2
      norm_num [H] at he
      norm_num [d,r]
      linarith only [he]
    linarith only [ht]
  have he : d ≤ 2 := by norm_num [d,r]
  exact ⟨⟨le_trans (by norm_num [A]) hx,by linarith,by linarith,eq⟩,
    ⟨hf,by linarith,by linarith,by rw [sub_neg_eq_add]; exact eq'⟩,hp',ha⟩

theorem base : site E 0 ∧ 7073087251/10000000000 ≤ E ∧
    E ≤ 7073087252/10000000000 := by
  have hd : 0 < d := by norm_num [d,r]
  have h : 0 < E ∧ E^2*d=1 := reciprocal hd
  have l : 7073087251/10000000000 ≤ E := by
    by_contra! bad
    have e := pow_le_pow_left₀ h.1.le bad.le 2
    have eq := h.2
    norm_num [d,r] at eq
    linarith only [e,eq]
  have u : E ≤ 7073087252/10000000000 := by
    by_contra! bad
    have e := pow_le_pow_left₀ (by norm_num) bad.le 2
    have eq := h.2
    norm_num [d,r] at eq
    linarith only [e,eq]
  exact ⟨⟨by linarith,by norm_num,by norm_num,by rw [sub_zero];exact h.2⟩,l,u⟩

end
end TwinFit
