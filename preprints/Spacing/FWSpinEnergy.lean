import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

noncomputable section

namespace Prism

/-- One link of the symmetric spin recurrence. -/
def energy (l a u v : ℝ) := a^2 * (u^2+v^2) - l*a*u*v

def potential (l a : ℝ) := a^2 - l^2/4

theorem link_left (l a u v : ℝ) :
    energy l a u v = (a*v-l*u/2)^2 + potential l a*u^2 := by
  unfold energy potential
  ring

theorem link_right (l a u v : ℝ) :
    energy l a u v = (a*u-l*v/2)^2 + potential l a*v^2 := by
  unfold energy potential
  ring

theorem potential_difference (l a b : ℝ) :
    potential l a - potential l b = a^2-b^2 := by
  unfold potential
  ring

theorem spin_difference (l a b u v w : ℝ) (h : a*w + b*u = l*v) :
    energy l a v w - energy l b u v = (a^2-b^2)*v^2 := by
  calc
    _ = (a^2-b^2)*v^2 + (a*w-b*u)*(a*w+b*u-l*v) := by
      unfold energy
      ring
    _ = _ := by rw [h, sub_self, mul_zero, add_zero]

theorem cube_link (N r n g d l a : ℝ)
    (hd : d*(N-d) = n*g) (hl : l = N-2*d) (ha : a^2 = (r+1)*(N-r)) :
    potential l a = n*g + N/2 + 1/4 - (r-(N-1)/2)^2 := by
  unfold potential
  rw [ha, hl, ← hd]
  ring

theorem cube_drop (N r a b : ℝ)
    (ha : a^2 = (r+1)*(N-r)) (hb : b^2 = r*(N-r+1)) :
    a^2-b^2 = N-2*r := by
  rw [ha, hb]
  ring

theorem balance_left (l a u v : ℝ) :
    potential l a * u^2 ≤ energy l a u v := by
  rw [link_left]
  exact le_add_of_nonneg_left (sq_nonneg _)

theorem balance_right (l a u v : ℝ) :
    potential l a * v^2 ≤ energy l a u v := by
  rw [link_right]
  exact le_add_of_nonneg_left (sq_nonneg _)

/-- On the right, energy decreases and its ratio to positive potential increases. -/
theorem ratio_step (l a b u v w : ℝ) (h : a*w+b*u=l*v) (ht : a^2 ≤ b^2)
    (hp : 0 < potential l a) (hq : 0 < potential l b) :
    energy l a v w ≤ energy l b u v ∧
    energy l b u v / potential l b ≤ energy l a v w / potential l a := by
  have he := spin_difference l a b u v w h
  constructor
  · apply sub_nonpos.mp
    rw [he]
    exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr ht) (sq_nonneg _)
  rw [div_le_div_iff₀ hq hp]
  apply sub_nonneg.mp
  have hi : energy l a v w * potential l b - energy l b u v * potential l a =
      (b^2-a^2)*(energy l b u v-potential l b*v^2) := by
    rw [sub_eq_iff_eq_add.mp he]
    unfold potential
    ring
  rw [hi]
  exact mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr (balance_right _ _ _ _))

def flux (l a u v : ℝ) := (a*v-l*u/2)*u

theorem local_sum (l a b u v w : ℝ) (h : b*w+a*u=l*v) :
    energy l a u v =
      potential l a * (u^2+v^2) - l/2 * (flux l a u v - flux l b v w) := by
  have hw : b*w = l*v-a*u := eq_sub_of_add_eq h
  unfold flux energy potential
  rw [hw]
  ring

theorem flux_control (l a u v : ℝ) (hp : 0 ≤ potential l a) :
    potential l a * (flux l a u v)^2 ≤ (energy l a u v)^2 := by
  rw [link_left]
  unfold flux
  have hh : 0 ≤ (a*v-l*u/2)^2*(potential l a*u^2) :=
    mul_nonneg (sq_nonneg _) (mul_nonneg hp (sq_nonneg _))
  nlinarith only [hh, sq_nonneg ((a*v-l*u/2)^2), sq_nonneg (potential l a*u^2)]

theorem scale_peak (n g : ℝ) (hn : 0 < n) (hg : 0 < g) :
    n^2*g/(n+g)^2 ≤ n/4 := by
  rw [div_le_iff₀ (by positivity)]
  nlinarith [mul_nonneg hn.le (sq_nonneg (n-g))]

#print axioms link_left
#print axioms link_right
#print axioms potential_difference
#print axioms spin_difference
#print axioms cube_link
#print axioms cube_drop
#print axioms balance_left
#print axioms balance_right
#print axioms ratio_step
#print axioms local_sum
#print axioms flux_control
#print axioms scale_peak

end Prism
