/-
FiniteWitness-AI. Lean 4.22.0, Lean standard distribution only.
The fractional path packing of equation (4), arXiv:2304.13299v2.
Weights are natural numerators over an arbitrary common positive
denominator d. This includes every nonnegative rational assignment.
A mask selects vertices 0,...,10. Field e4_10 denotes the edge {4,10}.
The empty set is given the vacuous inequality 0 <= 0.
-/
import Std

namespace Eleven

set_option maxHeartbeats 6000000
set_option maxRecDepth 8192

structure Edges where
  e0_2 : Nat
  e0_5 : Nat
  e0_6 : Nat
  e0_8 : Nat
  e1_8 : Nat
  e2_6 : Nat
  e2_9 : Nat
  e3_6 : Nat
  e3_7 : Nat
  e4_7 : Nat
  e4_8 : Nat
  e4_10 : Nat
  e5_7 : Nat

structure Mask where
  m0 : Bool
  m1 : Bool
  m2 : Bool
  m3 : Bool
  m4 : Bool
  m5 : Bool
  m6 : Bool
  m7 : Bool
  m8 : Bool
  m9 : Bool
  m10 : Bool

def total (w : Edges) : Nat :=
  w.e0_2 + w.e0_5 + w.e0_6 + w.e0_8 + w.e1_8 + w.e2_6 + w.e2_9 + w.e3_6 + w.e3_7 + w.e4_7 + w.e4_8 + w.e4_10 + w.e5_7

def degrees (w : Edges) (d : Nat) : Prop :=
  w.e0_2 + w.e0_5 + w.e0_6 + w.e0_8 ≤ 2*d ∧
  w.e1_8 ≤ 2*d ∧
  w.e0_2 + w.e2_6 + w.e2_9 ≤ 2*d ∧
  w.e3_6 + w.e3_7 ≤ 2*d ∧
  w.e4_7 + w.e4_8 + w.e4_10 ≤ 2*d ∧
  w.e0_5 + w.e5_7 ≤ 2*d ∧
  w.e0_6 + w.e2_6 + w.e3_6 ≤ 2*d ∧
  w.e3_7 + w.e4_7 + w.e5_7 ≤ 2*d ∧
  w.e0_8 + w.e1_8 + w.e4_8 ≤ 2*d ∧
  w.e2_9 ≤ 2*d ∧
  w.e4_10 ≤ 2*d

def bit (b : Bool) : Nat := if b then 1 else 0

def size (m : Mask) : Nat :=
  bit m.m0 + bit m.m1 + bit m.m2 + bit m.m3 + bit m.m4 + bit m.m5 + bit m.m6 + bit m.m7 + bit m.m8 + bit m.m9 + bit m.m10

def within (w : Edges) (m : Mask) : Nat :=
  (if m.m0 && m.m2 then w.e0_2 else 0) +
  (if m.m0 && m.m5 then w.e0_5 else 0) +
  (if m.m0 && m.m6 then w.e0_6 else 0) +
  (if m.m0 && m.m8 then w.e0_8 else 0) +
  (if m.m1 && m.m8 then w.e1_8 else 0) +
  (if m.m2 && m.m6 then w.e2_6 else 0) +
  (if m.m2 && m.m9 then w.e2_9 else 0) +
  (if m.m3 && m.m6 then w.e3_6 else 0) +
  (if m.m3 && m.m7 then w.e3_7 else 0) +
  (if m.m4 && m.m7 then w.e4_7 else 0) +
  (if m.m4 && m.m8 then w.e4_8 else 0) +
  (if m.m4 && m.m10 then w.e4_10 else 0) +
  (if m.m5 && m.m7 then w.e5_7 else 0)

def valid (w : Edges) (d : Nat) (m : Mask) : Prop :=
  within w m ≤ (size m - 1) * d

def feasible (w : Edges) (d : Nat) : Prop :=
  0 < d ∧ degrees w d ∧ ∀ m, valid w d m

/-- Upper certificate for arbitrary numerator variables, with no denominator bound. -/
theorem upper (w : Edges) (d : Nat) (h : feasible w d) : 3 * total w ≤ 28*d := by
  obtain ⟨_, hd, hs⟩ := h
  unfold degrees at hd
  obtain ⟨v0, _, v2, _, v4, _, v6, v7, v8, _, _⟩ := hd
  have s0 := hs ⟨true, false, true, true, false, true, true, true, false, true, false⟩
  simp [valid, within, size, bit] at s0
  have s1 := hs ⟨false, true, false, false, false, false, false, false, true, false, false⟩
  simp [valid, within, size, bit] at s1
  have s2 := hs ⟨false, false, false, false, true, false, false, false, false, false, true⟩
  simp [valid, within, size, bit] at s2
  have s3 := hs ⟨true, false, false, false, false, true, false, false, false, false, false⟩
  simp [valid, within, size, bit] at s3
  have s4 := hs ⟨false, false, false, true, false, false, true, false, false, false, false⟩
  simp [valid, within, size, bit] at s4
  have s5 := hs ⟨false, false, true, false, false, false, false, false, false, true, false⟩
  simp [valid, within, size, bit] at s5
  unfold total
  omega

def witness : Edges := ⟨1, 3, 1, 1, 3, 2, 3, 3, 3, 1, 2, 3, 2⟩

def both (f : Bool → Bool) : Bool := f false && f true

theorem project {f : Bool → Bool} (h : both f = true) (b : Bool) : f b = true := by
  have t := Bool.and_eq_true_iff.mp h
  cases b
  · exact t.1
  · exact t.2

def checkSet (m : Mask) : Bool :=
  decide (within witness m ≤ (size m - 1) * 3)

def cube : Bool :=
  both fun b0 => both fun b1 => both fun b2 =>
  both fun b3 => both fun b4 => both fun b5 =>
  both fun b6 => both fun b7 => both fun b8 =>
  both fun b9 => both fun b10 => 
  checkSet ⟨b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10⟩

/-- Reduction in the kernel over all 2^11 masks. -/
theorem checked : cube = true := by decide +kernel

theorem lower : feasible witness 3 := by
  refine ⟨by decide, ?_, ?_⟩
  · unfold degrees
    decide
  · intro m
    have h0 := checked
    unfold cube at h0
    have h1 := project h0 m.m0
    have h2 := project h1 m.m1
    have h3 := project h2 m.m2
    have h4 := project h3 m.m3
    have h5 := project h4 m.m4
    have h6 := project h5 m.m5
    have h7 := project h6 m.m6
    have h8 := project h7 m.m7
    have h9 := project h8 m.m8
    have h10 := project h9 m.m9
    have h11 := project h10 m.m10

    unfold checkSet at h11
    unfold valid
    exact of_decide_eq_true h11

theorem optimum :
    (feasible witness 3 ∧ total witness = 28) ∧
    (∀ w d, feasible w d → 3 * total w ≤ 28*d) :=
  ⟨⟨lower, by decide⟩, upper⟩

theorem power_mod (n : Nat) : 2^n % 3 = 1 ∨ 2^n % 3 = 2 := by
  induction n with
  | zero => decide
  | succ n ih => rw [Nat.pow_succ]; omega

/-- The only possible value 28/3 has no expression m / 2^n. -/
theorem not_dyadic (m n : Nat) : 28 * 2^n ≠ 3*m := by
  have h := power_mod n
  omega

#print axioms optimum
#print axioms not_dyadic
end Eleven
