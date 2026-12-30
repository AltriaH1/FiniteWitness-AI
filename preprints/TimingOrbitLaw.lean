import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp



/-!
A signed identity for opposite aliases on any common set of contacts.
The weight is evaluated only at the reference. All sums are real; a
dynamical model for the observatory is not assumed.
-/
namespace OrbitLaw
noncomputable section
open Finset
set_option maxHeartbeats 1000000

variable {ι : Type*} [Fintype ι]

def avg (w x : ι → ℝ) : ℝ := ∑ i, w i * x i

def clock (f v c t : ℝ) : ℝ := f*t + c*v*t^2

def motion (f v c : ℝ) (s d : ι → ℝ) : ι → ℝ :=
  fun i => clock f v c (s i + d i)

/-- Effect of clock changes after annihilating the first two time moments. -/
theorem moments (w s d : ι → ℝ) (f v c : ℝ)
    (hs : avg w s = 0) (hs2 : avg w (fun i => (s i)^2) = 0) :
    avg w (motion f v c s d) =
      f * avg w d + v * avg w (fun i => 2*c*s i*d i) +
      v * avg w (fun i => c*(d i)^2) := by
  calc
    _ = f * avg w s + (c*v) * avg w (fun i => (s i)^2) +
        f * avg w d + v * avg w (fun i => 2*c*s i*d i) +
        v * avg w (fun i => c*(d i)^2) := by
      simp only [avg,mul_sum,← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      simp only [motion,clock]
      ring
    _ = _ := by rw [hs,hs2];ring

/-- Normalization on the sphere: the chord has a signed radial part.
Here r is the squared chord length and p the dot product. -/
theorem chord (r p : ℝ) (h : r = 1 + 1 - 2*p) : p - 1 = -r/2 := by linarith

def budget (w s d : ι → ℝ) (f v c f₀ v₀ α r : ℝ) : ℝ :=
  α*f/(2*f₀)*r - (v - f*v₀/f₀) * avg w (fun i => 2*c*s i*d i) -
  v * avg w (fun i => c*(d i)^2)

/-- Reference normal applied to a single chord. -/
theorem one_branch (w s d : ι → ℝ) (f v c f₀ v₀ α r : ℝ) (hf : f₀ ≠ 0)
    (hs : avg w s = 0) (hs2 : avg w (fun i => (s i)^2) = 0)
    (hn : f₀ * avg w d + v₀ * avg w (fun i => 2*c*s i*d i) = -α*r/2) :
    - avg w (motion f v c s d) = budget w s d f v c f₀ v₀ α r := by
  rw [moments w s d f v c hs hs2]
  unfold budget
  field_simp
  have he := congrArg (fun z : ℝ => f*f₀*z) hn
  dsimp only at he
  linarith only [he]

/-- Intercepts and common target values drop out. -/
theorem cancel (w j goal plus minus : ι → ℝ) (ap am hp hm : ℝ)
    (hw : ∑ i, w i = 0) (hj : avg w j = 1)
    (he : ∀ i, goal i - plus i = ap + j i * hp)
    (hl : ∀ i, goal i + minus i = am + j i * hm) :
    hp - hm = -avg w plus - avg w minus := by
  have eq : -avg w plus - avg w minus =
      (ap - am) * (∑ i, w i) + (hp-hm) * avg w j := by
    simp only [avg,mul_sum,← sum_add_distrib,← sum_neg_distrib,← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    have hh : -plus i - minus i = ap - am + j i * (hp - hm) := by
      linarith [he i,hl i]
    calc
      _ = w i * (-plus i - minus i) := by ring
      _ = _ := by rw [hh];ring
  rw [eq,hw,hj]
  ring

/-- The full split. Unlike a common target, the signed reference clock
itself has opposite signs; its average is zero by the moment hypotheses. -/
theorem alias_split (w j m s dp dm : ι → ℝ)
    (fp vp fm vm c f₀ v₀ α rp rm ap am hp hm : ℝ)
    (hf : f₀ ≠ 0) (hw : ∑ i, w i = 0) (hj : avg w j = 1)
    (hs : avg w s = 0) (hs2 : avg w (fun i => (s i)^2) = 0)
    (np : f₀ * avg w dp + v₀ * avg w (fun i => 2*c*s i*dp i) = -α*rp/2)
    (nm : f₀ * avg w dm + v₀ * avg w (fun i => 2*c*s i*dm i) = -α*rm/2)
    (ep : ∀ i, m i + clock f₀ v₀ c (s i) - motion fp vp c s dp i = ap + j i * hp)
    (em : ∀ i, m i - clock f₀ v₀ c (s i) + motion fm vm c s dm i = am + j i * hm) :
    hp-hm = budget w s dp fp vp c f₀ v₀ α rp + budget w s dm fm vm c f₀ v₀ α rm := by
  let diff (x : ι → ℝ) := fun i => x i - clock f₀ v₀ c (s i)
  have remove (x : ι → ℝ) : avg w (diff x) = avg w x := by
    calc
      _ = avg w x - f₀ * avg w s - (c*v₀)*avg w (fun i => (s i)^2) := by
        simp only [avg,mul_sum,← sum_sub_distrib]
        apply sum_congr rfl
        intro i _
        simp only [diff,clock]
        ring
      _ = _ := by rw [hs,hs2];ring
  have eq := cancel w j m (diff (motion fp vp c s dp)) (diff (motion fm vm c s dm))
    ap am hp hm hw hj (fun i => by simp only [diff];linarith [ep i])
      (fun i => by simp only [diff];linarith [em i])
  rw [remove,remove] at eq
  rw [← one_branch w s dp fp vp c f₀ v₀ α rp hf hs hs2 np,
      ← one_branch w s dm fm vm c f₀ v₀ α rm hf hs hs2 nm]
  linarith

end
end OrbitLaw
