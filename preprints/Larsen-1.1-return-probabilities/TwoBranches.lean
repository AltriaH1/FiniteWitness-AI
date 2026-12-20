import Std

/-!
The finite-action argument in "Hearing a finite random walk on the integers".
No classification or primitivity assumption. Does not formalize the analytic
passage from return probabilities to equal normalized data, or meromorphic
extension of the resulting lift.
-/
namespace TwoBranches

/-- A transitive action, with left multiplication for composition of loops.
Only the action laws needed below are stipulated. -/
structure Cover (G X : Type) [Mul G] [Inv G] where
  move : G → X → X
  compose : ∀ g h x, move (g*h) x = move g (move h x)
  undo : ∀ g x, move g⁻¹ (move g x) = x
  reachable : ∀ x y, ∃ g, move g x = y
  b : X
  a : X
  distinct : b ≠ a
  color : X → Int

variable {G X Y : Type} [Mul G] [Inv G]
variable (P : Cover G X) (Q : Cover G Y)

theorem injects (g : G) {x y : X} (h : P.move g x = P.move g y) : x = y := by
  have e := congrArg (P.move g⁻¹) h
  simpa only [P.undo] using e

def D (g : G) : Int := P.color (P.move g P.b) - P.color (P.move g P.a)

def Pinch (t : G) : Prop :=
  P.color P.b = 1 ∧ P.color P.a = 0 ∧
  P.move t P.b = P.a ∧ P.move t P.a = P.b ∧
  ∀ x, x ≠ P.b → x ≠ P.a → P.color (P.move t x) = P.color x

open Classical in
noncomputable def mark (x : X) : Int :=
  if x = P.b then 1 else if x = P.a then -1 else 0

theorem single_jump {t : G} (h : Pinch P t) (x : X) :
    P.color x - P.color (P.move t x) = mark P x := by
  obtain ⟨hb, ha, tb, ta, rest⟩ := h
  by_cases xb : x = P.b
  · simp [xb, mark, tb, hb, ha]
  by_cases xa : x = P.a
  · simp [mark, xa, P.distinct.symm, ta, hb, ha]
  simp [mark, xb, xa, rest x xb xa]

theorem double_jump {t : G} (h : Pinch P t) (g : G) :
    D P g - D P (t*g) = mark P (P.move g P.b) - mark P (P.move g P.a) := by
  simp only [D, P.compose, ← single_jump P h]
  omega

theorem detects {t : G} (h : Pinch P t) (g : G) :
    0 < D P g - D P (t*g) ↔ P.move g P.b = P.b ∨ P.move g P.a = P.a := by
  have sep : P.move g P.b ≠ P.move g P.a := fun eq =>
    P.distinct (injects P g eq)
  rw [double_jump P h g]
  unfold mark
  grind

/-- A point stabilizer contained in a union of two point stabilizers lies
inside one of them. The same fixed point works for *every* loop. -/
theorem one_point
    (h : ∀ g, P.move g P.b = P.b → Q.move g Q.b = Q.b ∨ Q.move g Q.a = Q.a) :
    ∃ y, (y = Q.b ∨ y = Q.a) ∧ ∀ g, P.move g P.b = P.b → Q.move g y = y := by
  by_cases allb : ∀ g, P.move g P.b = P.b → Q.move g Q.b = Q.b
  · exact ⟨Q.b, Or.inl rfl, allb⟩
  refine ⟨Q.a, Or.inr rfl, ?_⟩
  intro k hk
  by_cases ka : Q.move k Q.a = Q.a
  · exact ka
  have kb := (h k hk).resolve_right ka
  exfalso
  apply allb
  intro g hg
  by_cases gb : Q.move g Q.b = Q.b
  · exact gb
  have ga := (h g hg).resolve_left gb
  have prod : P.move (g*k) P.b = P.b := by rw [P.compose, hk, hg]
  rcases h (g*k) prod with eq | eq
  · rwa [Q.compose, kb] at eq
  · rw [Q.compose] at eq
    exact False.elim (ka (injects Q g (eq.trans ga.symm)))

theorem common_stabilizer {t : G}
    (hp : Pinch P t) (hq : Pinch Q t) (data : ∀ g, D P g = D Q g) :
    ∃ y, (y = Q.b ∨ y = Q.a) ∧ ∀ g, P.move g P.b = P.b → Q.move g y = y := by
  apply one_point P Q
  intro g fixed
  apply (detects Q hq g).mp
  rw [← data g, ← data (t*g)]
  exact (detects P hp g).mpr (Or.inl fixed)

/-- On a fiber the common stabilizer gives a single-valued onto map of covers. -/
theorem lift_of_fixed (y : Y) (fixed : ∀ g, P.move g P.b = P.b → Q.move g y = y) :
    ∃ f : X → Y, f P.b = y ∧ (∀ g x, f (P.move g x) = Q.move g (f x)) ∧
    (∀ z, ∃ x, f x = z) := by
  let u : X → G := fun x => Classical.choose (P.reachable P.b x)
  have pick (x : X) : P.move (u x) P.b = x := Classical.choose_spec (P.reachable P.b x)
  let f (x : X) := Q.move (u x) y
  have apply_move (g : G) : f (P.move g P.b) = Q.move g y := by
    let k := u (P.move g P.b)
    have e : P.move (g⁻¹*k) P.b = P.b := by
      rw [P.compose, show P.move k P.b = P.move g P.b from pick _, P.undo]
    have r := fixed (g⁻¹*k) e
    rw [Q.compose] at r
    exact injects Q g⁻¹ (r.trans (Q.undo g y).symm)
  refine ⟨f, fixed _ (pick P.b), ?_, ?_⟩
  · intro g x
    have w := apply_move (g * u x)
    rw [P.compose, pick x, Q.compose] at w
    exact w
  · intro z
    obtain ⟨g, hg⟩ := Q.reachable y z
    exact ⟨P.move g P.b, (apply_move g).trans hg⟩

theorem factor {t : G} (hp : Pinch P t) (hq : Pinch Q t)
    (data : ∀ g, D P g = D Q g) :
    ∃ f : X → Y, (f P.b = Q.b ∨ f P.b = Q.a) ∧
      (∀ g x, f (P.move g x) = Q.move g (f x)) ∧ (∀ z, ∃ x, f x = z) := by
  obtain ⟨y, pos, stab⟩ := common_stabilizer P Q hp hq data
  obtain ⟨f, base, act, onto⟩ := lift_of_fixed P Q y stab
  exact ⟨f, by rw [base]; exact pos, act, onto⟩

/-- The gcd step, assuming support inclusion from the substitution. -/
theorem primitive_units (s : Int → Prop) (r : Int)
    (unitGcd : ∀ d : Int, (∀ i, s i → d ∣ i) → d.natAbs = 1)
    (support : ∀ i, s i → ∃ j : Int, i = r * j) :
    r = 1 ∨ r = -1 := by
  have key := unitGcd r support
  omega

/-- A map commuting with the action is determined by one value. -/
theorem determined (u : X → X)
    (comm : ∀ g x, u (P.move g x) = P.move g (u x)) (base : u P.b = P.b) :
    ∀ x, u x = x := by
  intro x
  obtain ⟨g, hg⟩ := P.reachable P.b x
  rw [← hg, comm, base]

theorem square_fixes {t : G} (hp : Pinch P t) (u : X → X)
    (comm : ∀ g x, u (P.move g x) = P.move g (u x))
    (pos : u P.b = P.b ∨ u P.b = P.a) : ∀ x, u (u x) = x := by
  apply determined P (fun x => u (u x))
  · intro g x
    rw [comm, comm]
  · obtain ⟨_, _, tb, ta, _⟩ := hp
    rcases pos with e | e
    · simp only [e]
    · rw [e, ← tb, comm, e, ta]

/-- Even without a finiteness hypothesis the map here is a bijection.
In the analytic application a one-way lift already suffices. -/
theorem bijection {t : G} (hp : Pinch P t) (hq : Pinch Q t)
    (data : ∀ g, D P g = D Q g) :
    ∃ f : X → Y, (f P.b = Q.b ∨ f P.b = Q.a) ∧
      (∀ g x, f (P.move g x) = Q.move g (f x)) ∧
      (∀ x x', f x = f x' → x = x') ∧ (∀ z, ∃ x, f x = z) := by
  obtain ⟨f, fb, fc, onto⟩ := factor P Q hp hq data
  obtain ⟨v, vb, vc, _⟩ := factor Q P hq hp (fun g => (data g).symm)
  have pos : v (f P.b) = P.b ∨ v (f P.b) = P.a := by
    rcases fb with e | e
    · rw [e]
      exact vb
    · rw [e, ← hq.2.2.1, vc]
      rcases vb with s | s
      · exact Or.inr (by rw [s, hp.2.2.1])
      · exact Or.inl (by rw [s, hp.2.2.2.1])
  have sq := square_fixes P hp (fun x => v (f x)) (by
    intro g x
    dsimp
    rw [fc, vc]) pos
  refine ⟨f, fb, fc, ?_, onto⟩
  intro x y h
  calc
    x = v (f (v (f x))) := (sq x).symm
    _ = v (f (v (f y))) := by rw [h]
    _ = y := sq y

/-- Twice the local Wronskian estimates give the simultaneous bound.
The analytic estimates and divisor formula are hypotheses here. -/
theorem cutoff (N r K j zeroInf finiteCost : Int)
    (dim : r ≤ N - 2)
    (inf : r*(r+1) + 2*K + 2*r - N ≤ zeroInf)
    (fin : finiteCost ≤ 2*r*N - N - 2*j - 2)
    (divisor : zeroInf ≤ finiteCost) :
    2*(K+j+1) ≤ (N-1)*(N-2) := by
  have ident : (N-1)*(N-2) - (2*r*N - r*(r+1) - 2*r) =
      (N-r-2)*(N-r-1) := by grind
  have nonneg := Int.mul_nonneg (show 0 ≤ N-r-2 by omega) (show 0 ≤ N-r-1 by omega)
  omega

#print axioms bijection
#print axioms cutoff
#print axioms detects
#print axioms common_stabilizer
#print axioms lift_of_fixed
#print axioms factor
#print axioms primitive_units

end TwoBranches
