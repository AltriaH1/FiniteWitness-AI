import Torque

/-!
Identities for the reverse implication. This module checks the local
differential step when the scalar normalizer has the indicated derivative
and value. Global interpolation is a separate smooth construction.
-/
namespace Gate
open Torque
open Filter Topology
set_option maxHeartbeats 2500000

theorem multRate {X : ℝ → V} {p : V} {t a : ℝ} {f : ℝ → ℝ}
    (b : Rate X p t) (c : HasDerivAt f a t) :
    Rate (fun y => f y • X y) (a • X t + f t • p) t := by
  exact ⟨c.mul b.one, c.mul b.two, c.mul b.three⟩

theorem removeSlope (x y : V) (c a : ℝ) :
    cr (c • x) (a • x + c • y) = c^2 • cr x y := by
  ext <;> simp [cr] <;> ring

theorem sweep (W Y B : V) (m : ℝ) :
    cr (cr W Y) (cr (m • Y) Y + cr W B) = vol W Y B • W := by
  have z : cr (m • Y) Y = 0 := by ext <;> simp [cr] <;> ring
  rw [z,zero_add,doubleCross]

theorem liftIdentity (W Y B : V) (m h g : ℝ)
    (e : g^2 * vol W Y B = 1) :
    cr (g • cr W Y) (h • cr W Y + g • (cr (m • Y) Y + cr W B)) = W := by
  rw [removeSlope,sweep,← mul_smul,e,one_smul]

def lift (W Y : ℝ → V) (g : ℝ → ℝ) (t : ℝ) : V :=
  g t • cr (W t) (Y t)

theorem liftAt {W Y : ℝ → V} {B : V} {t m h : ℝ} {g : ℝ → ℝ}
    (a : Rate W (m • Y t) t) (b : Rate Y B t)
    (c : HasDerivAt g h t) (e : g t ^ 2 * vol (W t) (Y t) B = 1) :
    ∃ u : V, Rate (lift W Y g) u t ∧ cr (lift W Y g t) u = W t := by
  exact ⟨_, multRate (crossRate a b) c, liftIdentity (W t) (Y t) B m h (g t) e⟩

theorem tripleFlip (L x v a j : V) :
    vol (L - cr x v) (-cr x a) (-(cr v a + cr x j)) =
      dot L (turn x v a j) - (vol x v a)^2 := by
  rw [← square x v a j]
  simp [vol,dot,turn,cr]
  ring

theorem reverseValue (L x v a j : V) (g : ℝ)
    (e : g^2 * (dot L (turn x v a j) - (vol x v a)^2) = 1) :
    g^2 * vol (L - cr x v) (-cr x a) (-(cr v a + cr x j)) = 1 := by
  rw [tripleFlip,e]

theorem markedValue (x q v w : V) (c b : ℝ) :
    dot (cr x v + cr q w)
      (cr (c • cr x q) (b • cr x q + c • (cr v q + cr x w))) =
      c^2 * ((vol x q v)^2 + (vol x q w)^2) := by
  rw [removeSlope, ← planeMomentum]
  simp [dot]
  ring

theorem positiveMark (x q v w : V) (c b : ℝ) (n : c ≠ 0)
    (a : vol x q v ≠ 0 ∨ vol x q w ≠ 0) :
    0 < dot (cr x v + cr q w)
      (cr (c • cr x q) (b • cr x q + c • (cr v q + cr x w))) := by
  rw [markedValue]
  apply mul_pos (sq_pos_of_ne_zero n)
  rcases a with h | h
  · exact add_pos_of_pos_of_nonneg (sq_pos_of_ne_zero h) (sq_nonneg _)
  · exact add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_ne_zero h)

theorem movingLoss (x v a j q w b h u z : V)
    (p : cr x a + cr q b = u)
    (r : cr v a + cr x j + (cr w b + cr q h) = z) :
    dot (cr q w) (cr (cr x a - u) (cr v a + cr x j - z)) = (vol q w b)^2 := by
  rw [← p,← r,sub_add_cancel_left,sub_add_cancel_left,crDoubleNeg]
  exact square q w b h

end Gate
