import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! An exact swap-sector calculation with four boundary states.
    Products and the two closures are given as explicit sums.
    It suffices to propagate one column difference. -/
noncomputable section
namespace Spectrum
open Finset
open scoped Classical
set_option maxHeartbeats 1600000
set_option maxRecDepth 3000


inductive Rail | nil | top | bot | full
open Rail
variable {R : Type} [CommRing R]

abbrev Kernel (A : Type) := Rail → Rail → A

def catRail (T U : Kernel R) : Kernel R := fun x y =>
  T x nil * U nil y + T x top * U top y +
  T x bot * U bot y + T x full * U full y

def gapRail (T : Kernel R) : R :=
  (T nil nil + T top top + T bot bot + T full full) -
  (T nil nil + T top bot + T bot top + T full full)

def oddRail (T : Kernel R) (a : R) : Prop :=
  T nil top - T nil bot = 0 ∧
  T top top - T top bot = a ∧
  T bot top - T bot bot = -a ∧
  T full top - T full bot = 0

theorem rail_close {T : Kernel R} {a : R} (h : oddRail T a) :
    gapRail T = 2 * a := by
  rcases h with ⟨_, ht, hb, _⟩
  unfold gapRail
  calc
    _ = (T top top - T top bot) - (T bot top - T bot bot) := by ring
    _ = _ := by rw [ht, hb]; ring

theorem rail_push (T : Kernel R) {U : Kernel R} {b : R}
    (h : oddRail U b) (x : Rail) :
    catRail T U x top - catRail T U x bot = (T x top - T x bot)*b := by
  rcases h with ⟨hn, ht, hb, hf⟩
  unfold catRail
  calc
    _ = T x nil * (U nil top - U nil bot) +
        T x top * (U top top - U top bot) +
        T x bot * (U bot top - U bot bot) +
        T x full * (U full top - U full bot) := by ring
    _ = _ := by rw [hn, ht, hb, hf]; ring

theorem rail_mul {T U : Kernel R} {a b : R}
    (h : oddRail T a) (k : oddRail U b) :
    oddRail (catRail T U) (a*b) := by
  rcases h with ⟨hn, ht, hb, hf⟩
  unfold oddRail
  simp only [rail_push T k, hn, ht, hb, hf, zero_mul, neg_mul, and_self]

def weightRail (z : R) : Rail → R
  | nil => 1
  | top | bot => z
  | full => z*z

def upRail : Rail → Bool
  | top | full => true
  | _ => false

def downRail : Rail → Bool
  | bot | full => true
  | _ => false

def directRail (z : R) : Kernel R := fun x y =>
  if (upRail x && upRail y) || (downRail x && downRail y) then 0
  else weightRail z x

theorem rail_link (z : R) : oddRail (directRail z) (-z) := by
  simp [oddRail, directRail, upRail, downRail, weightRail]

def guardRail (T : Kernel R) : Kernel R := fun x y =>
  match x with
  | nil => T nil y
  | _ => 0

theorem rail_guard {T : Kernel R} {a : R} (h : oddRail T a) :
    oddRail (guardRail T) 0 := by
  simp [guardRail, oddRail, h.1]

def bitRail (t : Bool) : R := if t then 1 else 0

def siteRail (z : R) (x y : Bool) : R :=
  if x || y then 1 else 1+z

/-- Two midpoint sites, or one blocker if the external bit is clear. -/
def branchRail (z : R) (t a b c d : Bool) : R :=
  siteRail z a c * siteRail z b d + (if t then 0 else z)

def unitRail (z : R) (X Y : Bool) : Kernel R := fun x y =>
  weightRail z x *
  branchRail z X (upRail x) (downRail x) (upRail y) (downRail y) *
  branchRail z Y (upRail x) (downRail x) (downRail y) (upRail y)

theorem rail_unit (z : R) (X Y : Bool) :
    oddRail (unitRail z X Y) (z^3 * (bitRail X - bitRail Y)) := by
  cases X <;> cases Y <;>
    simp [oddRail, unitRail, bitRail, weightRail, branchRail,
          siteRail, upRail, downRail] <;>
    constructor <;> ring

def stepRail (z : R) (p : Bool × Bool) : Kernel R :=
  catRail (unitRail z p.1 p.2) (directRail z)

def stepValue (z : R) (p : Bool × Bool) : R :=
  -(z^4)*(bitRail p.1 - bitRail p.2)

theorem rail_step (z : R) (p : Bool × Bool) :
    oddRail (stepRail z p) (stepValue z p) := by
  have h := rail_mul (rail_unit z p.1 p.2) (rail_link z)
  have e : z^3*(bitRail p.1-bitRail p.2)*(-z) = stepValue z p := by
    unfold stepValue; ring
  rw [e] at h
  exact h

def lineRail (z : R) (p : Bool × Bool) : List (Bool × Bool) → Kernel R
  | [] => stepRail z p
  | q::l => catRail (stepRail z p) (lineRail z q l)

def lineValue (z : R) (p : Bool × Bool) : List (Bool × Bool) → R
  | [] => stepValue z p
  | q::l => stepValue z p * lineValue z q l

theorem rail_chain (z : R) (p : Bool × Bool) (l : List (Bool × Bool)) :
    oddRail (lineRail z p l) (lineValue z p l) := by
  induction l generalizing p with
  | nil => exact rail_step z p
  | cons q l ih => exact rail_mul (rail_step z p) (ih q)

theorem rail_difference (z : R) (p : Bool × Bool) (l : List (Bool × Bool)) :
    gapRail (lineRail z p l) = 2 * lineValue z p l :=
  rail_close (rail_chain z p l)

#print axioms rail_close
#print axioms rail_push
#print axioms rail_mul
#print axioms rail_link
#print axioms rail_guard
#print axioms rail_unit
#print axioms rail_step
#print axioms rail_chain
#print axioms rail_difference

end Spectrum
