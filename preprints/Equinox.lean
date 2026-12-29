import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Module.Prod

/-!
Local algebra for the two kinds of reversals, transverse rejection and
shadow timing. Inputs called rates here are algebraic jet coordinates.
No numerical derivative, ephemeris, or fit is certified by these lemmas.
-/
namespace Equinox
set_option maxHeartbeats 1800000
abbrev V := ℝ × ℝ × ℝ
def dot (u v : V) : ℝ := u.1*v.1 + u.2.1*v.2.1 + u.2.2*v.2.2
def cr (u v : V) : V :=
  (u.2.1*v.2.2-u.2.2*v.2.1, u.2.2*v.1-u.1*v.2.2, u.1*v.2.1-u.2.1*v.1)
def tr (x y z : V) : ℝ := dot (cr x y) z
def lengthSq3 (x : V) : ℝ := dot x x

theorem dotScale (u v : V) (k : ℝ) :
    dot u (k • v) = k * dot u v := by
  simp [dot]
  ring

theorem dotSum (u v w : V) :
    dot u (v+w) = dot u v + dot u w := by
  simp [dot]
  ring

theorem lagrange (s u a b : V) :
    dot (cr s u) (cr a b) = dot s a * dot u b - dot s b * dot u a := by
  simp [dot,cr]
  ring

theorem throwRadial (s a : V) (k : ℝ) :
    cr s (a + k • s) = cr s a := by
  ext <;> simp [cr] <;> ring

theorem turnProduct (s b u w : V) (f g : ℝ) :
    g • cr s b + f • (cr u b + cr s w) =
      cr (g • s + f • u) b + cr (f • s) w := by
  ext <;> simp [cr] <;> ring

theorem squareDistance (s b : V) (e : ℝ) (hs : dot s s = 1) (hb : dot b b = 1) :
    lengthSq3 (b - e • s) - 1 = e * (e - 2 * dot s b) := by
  have q : lengthSq3 (b - e • s) = dot b b - 2*e*dot s b + e^2*dot s s := by
    simp [lengthSq3,dot]
    ring
  rw [q,hs,hb]
  ring

theorem angleCondition (s b : V) (e : ℝ) (he : 0 < e) (hs : dot s s = 1) (hb : dot b b = 1) :
    lengthSq3 (b - e • s) = 1 ↔ 2 * dot s b = e := by
  rw [← sub_eq_zero, squareDistance s b e hs hb]
  rw [mul_eq_zero, or_iff_right (ne_of_gt he), sub_eq_zero, eq_comm]

theorem distanceRate (u e g h : ℝ) (hu : 2*u = e) :
    (-3/2 : ℝ) * (2*e*h - 2*h*u - 2*e*g) = 3*e*(g-h/2) := by
  rw [← hu]
  ring

theorem inferLine (s b : V) (g e : ℝ) (hs : dot s s = 1) (h : 2*dot s b = e) :
    cr s (g • cr s b) = g • ((e/2) • s - b) := by
  have t : cr s (g • cr s b) = g • (dot s b • s - dot s s • b) := by
    ext <;> simp [dot,cr] <;> ring
  rw [t, hs, one_smul, show dot s b = e/2 by linarith]

theorem positiveSlope (s b u : V) (g e r k : ℝ) (hs : dot s s = 1) (hu : dot s u = 0) :
    dot (r^2 • cr s u) ((3*k*e*g) • cr s b) =
      3*k*r^2*e*dot u b*g := by
  have q : ∀ (x y : V) (a : ℝ), dot (a • x) y = a * dot x y := by
    intros
    simp [dot]
    ring
  have hu' : dot u s = 0 := by
    calc
      dot u s = dot s u := by simp [dot]; ring
      _ = 0 := hu
  rw [q, dotScale, lagrange, hs, hu']
  ring

theorem positiveTest (d h a : ℝ) (ha : 0 < a) (hh : h^2 < d^2) :
    0 < a*d*(d+h) := by
  rw [mul_assoc]
  apply mul_pos ha
  nlinarith [sq_nonneg (d+h)]

theorem onAxis (s u w : V) (a : ℝ) (hs : dot s s = 1) (hu : dot s u = 0) :
    dot (cr s u) (cr u (a • s) + cr s w) = dot u w - a * dot u u := by
  have hu' : dot u s = 0 := by
    calc
      dot u s = dot s u := by simp [dot]; ring
      _ = 0 := hu
  rw [dotSum, lagrange, lagrange, dotScale, dotScale, hs, hu, hu']
  ring

theorem forwardTest (d h k : ℝ) (hk : 0 < k) (hd : h < d) :
    k * (h-d) < 0 := by
  exact mul_neg_of_pos_of_neg hk (sub_neg.mpr hd)

theorem backwardTest (d h k : ℝ) (hk : k < 0) (hd : -d < h) :
    k * (h+d) < 0 := by
  exact mul_neg_of_neg_of_pos hk (by linarith)

theorem shadowReject (s w E F : V) (a g : ℝ) :
    tr s (g • w + F) (a • w + E) - g * tr s w E =
      tr s F (a • w + E) := by
  simp [tr,dot,cr]
  ring

theorem squareCross (x y : V) :
    lengthSq3 (cr x y) = lengthSq3 x * lengthSq3 y - (dot x y)^2 := by
  rw [lengthSq3, lagrange]
  have h : dot y x = dot x y := by simp [dot]; ring
  rw [h]
  unfold lengthSq3
  ring

theorem lengthPos (x : V) :
    0 ≤ lengthSq3 x := by
  simp [lengthSq3,dot]
  nlinarith [sq_nonneg x.1, sq_nonneg x.2.1, sq_nonneg x.2.2]

theorem rejectionBound (s w E F : V) (a g : ℝ) (hs : lengthSq3 s = 1) :
    (tr s (g • w + F) (a • w + E) - g * tr s w E)^2 ≤
      lengthSq3 F * lengthSq3 (a • w + E) := by
  rw [shadowReject]
  let y := a • w + E
  have h := lengthPos (cr (cr s F) y)
  rw [squareCross, squareCross, hs] at h
  unfold tr
  change (dot (cr s F) y)^2 ≤ lengthSq3 F * lengthSq3 y
  nlinarith [mul_nonneg (sq_nonneg (dot s F)) (lengthPos y)]

theorem rejectSecond (s w E F : V) (a g e h : ℝ) (hs : lengthSq3 s = 1)
    (ht : lengthSq3 (a • w + E) ≤ e^2) (hf : lengthSq3 F ≤ h^2) :
    (tr s (g • w + F) (a • w + E) - g * tr s w E)^2 ≤ h^2 * e^2 := by
  exact (rejectionBound s w E F a g hs).trans
    (mul_le_mul hf ht (lengthPos _) (sq_nonneg _))

theorem recoverAtMinimum (s T U : V)
    (h : dot s T = 0) (k : dot U T = 0) :
    (tr s U T)^2 = lengthSq3 (cr s U) * lengthSq3 T := by
  have b : cr (cr s U) T = dot s T • U - dot U T • s := by
    ext <;> simp [cr,dot] <;> ring
  have a := squareCross (cr s U) T
  rw [b,h,k,zero_smul,zero_smul,sub_zero] at a
  have z : lengthSq3 0 = 0 := by simp [lengthSq3,dot]
  rw [z] at a
  unfold tr
  linarith

theorem apparentMinimum (u v : V) (d t : ℝ) (r : dot u v + d*lengthSq3 v = 0) :
    lengthSq3 (u + t • v) - lengthSq3 (u + d • v) = (t - d)^2 * lengthSq3 v := by
  have f : ∀ s : ℝ, lengthSq3 (u + s • v) = lengthSq3 u + 2*s*dot u v + s^2*lengthSq3 v := by
    intro s
    simp [lengthSq3,dot]
    ring
  rw [f,f,show dot u v = -(d*lengthSq3 v) by linarith]
  ring

theorem adjustedMinimum (u v : V) (r h : ℝ) (hu : dot u v = 0) :
    dot u (r • v - h • u) = -h * lengthSq3 u := by
  have a : dot u (r • v - h • u) = r * dot u v - h*dot u u := by
    simp [dot]
    ring
  rw [a,hu]
  unfold lengthSq3
  ring

end Equinox
