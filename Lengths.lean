/-
FiniteWitness-AI. Auxiliary lemmas for the paper on jet lengths.
Only Std is required. These are discrete statements, not a formalization
of the analytic or scheme-theoretic comparison with thresholds.
-/
import Std

namespace Lengths

/-- On a path, at any grid resolution, the forest expression separates
    into a baseline, endpoint terms and nonnegative edge excesses. -/
def edgePart (k a : Nat) : List Nat → Nat
  | [] => 0
  | b :: bs => (k - (a+b)) + edgePart k b bs

def excess (k a : Nat) : List Nat → Nat
  | [] => 0
  | b :: bs => (a+b-k) + excess k b bs

def endpoint (a : Nat) : List Nat → Nat
  | [] => a
  | b :: bs => endpoint b bs

def compatible (k a : Nat) : List Nat → Prop
  | [] => True
  | b :: bs => a+b ≤ k ∧ compatible k b bs

def cost (k a : Nat) (bs : List Nat) : Nat :=
  2*(a+bs.sum) + edgePart k a bs

theorem path_identity (k a : Nat) (bs : List Nat) :
    cost k a bs = bs.length*k + a + endpoint a bs + excess k a bs := by
  unfold cost
  induction bs generalizing a with
  | nil => simp [edgePart, endpoint, excess]; omega
  | cons b bs ih =>
    have h := ih b
    simp only [List.length_cons, List.sum_cons, endpoint, excess, edgePart, Nat.succ_mul]
    omega

theorem zero_excess (k a : Nat) (bs : List Nat) :
    excess k a bs = 0 ↔ compatible k a bs := by
  induction bs generalizing a with
  | nil => simp [excess, compatible]
  | cons b bs ih =>
    rw [excess, compatible, ← ih b]
    omega

theorem path_minimizers (k a : Nat) (bs : List Nat) :
    cost k a bs = bs.length*k ↔ a = 0 ∧ endpoint a bs = 0 ∧ compatible k a bs := by
  rw [path_identity, ← zero_excess]
  omega

theorem path_bound (k a : Nat) (bs : List Nat) :
    bs.length*k ≤ cost k a bs := by
  rw [path_identity]
  omega

/-- Each forest is represented by the list of its edge endpoints, with
    repetitions. Rows accepts any family, so there is no graph hypothesis. -/
abbrev Rows (V : Type) := List V → Prop

def weight {V : Type} (g : V → Nat) : List V → Nat
  | [] => 0
  | b :: bs => g b + weight g bs

theorem weight_add {V : Type} (g h : V → Nat) (v : List V) :
    weight (fun i => g i + h i) v = weight g v + weight h v := by
  induction v with
  | nil => rfl
  | cons b bs ih => simp only [weight, ih]; omega

/-- Scaled epigraph at a target p/q. For an endpoint list e,
    e.length/2 is its edge count. If p/q is the minimum then the
    positive lengths satisfying Grid are exactly the grid contacts. -/
def Grid {V : Type} (vs : List V) (rows : Rows V) (p q k : Nat) : Prop :=
  ∃ x : V → Nat, (∀ i, x i ≤ k) ∧ ∀ e, rows e →
    q * (2 * weight x vs + (e.length/2) * k) ≤ p*k + q * weight x e

theorem grid_add {V : Type} {vs : List V} {r : Rows V} {p q j k : Nat}
    (u : Grid vs r p q j) (v : Grid vs r p q k) : Grid vs r p q (j+k) := by
  obtain ⟨a, ha, ea⟩ := u
  obtain ⟨b, hb, eb⟩ := v
  refine ⟨fun i => a i + b i, fun i => Nat.add_le_add (ha i) (hb i), ?_⟩
  intro e he
  have h1 := ea e he
  have h2 := eb e he
  simp only [weight_add, Nat.mul_add] at h1 h2 ⊢
  omega

/-- A sharp integer row and a Bézout identity for p/q force q | k.
    a*p = b*q + 1 is available for coprime p,q and p>0. -/
theorem row_divisor {p q k m a b : Nat}
    (tight : p*k = q*m) (bezout : a*p = b*q + 1) : q ∣ k := by
  have h : q*(b*k) + k = q*(a*m) := by
    calc
      q*(b*k) + k = (b*q+1)*k := by
        rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm b q, Nat.mul_assoc]
      _ = (a*p)*k := by rw [bezout]
      _ = q*(a*m) := by rw [Nat.mul_assoc, tight, Nat.mul_left_comm a q m]
  refine ⟨a*m-b*k, ?_⟩
  rw [Nat.mul_sub]
  omega

/-- Equating the two residuals of a gate with zero slack price at z
    forces addition. All residuals are compared after moving negative
    terms across the equality; no truncated subtraction is used. -/
theorem gate {a b z c t : Nat} (slack : z = 0)
    (exchange : t + z + c = t + a + b) : c = a+b := by omega

theorem split {a b c hub k : Nat}
    (e₁ : hub+a = k) (e₂ : hub+b = k) (e₃ : hub+c = k) :
    a = b ∧ b = c := by omega

inductive Circuit (V : Type)
  | port (i : V)
  | add (left right : Circuit V)

def evaluate {V : Type} (x : V → Nat) : Circuit V → Nat
  | .port i => x i
  | .add l r => evaluate x l + evaluate x r

/-- A derivation records a local exchange at every internal vertex. -/
inductive Derives {V : Type} (x : V → Nat) (k : Nat) : Circuit V → Nat → Prop
  | input (i : V) (ok : x i ≤ k) : Derives x k (.port i) (x i)
  | step {l r : Circuit V} {a b z c : Nat}
      (left : Derives x k l a) (right : Derives x k r b)
      (slack : z = 0) (exch : k+z+c = k+a+b) (cap : c ≤ k) :
      Derives x k (.add l r) c

theorem circuit_exact {V : Type} {x : V → Nat} {k v : Nat} {t : Circuit V} :
    Derives x k t v ↔ evaluate x t = v ∧ v ≤ k := by
  constructor
  · intro h
    induction h with
    | input i ok => exact ⟨rfl,ok⟩
    | step left right slack exch cap hl hr =>
      rw [evaluate, hl.1, hr.1]
      exact ⟨(gate slack exch).symm,cap⟩
  · intro h
    induction t generalizing v with
    | port i =>
      obtain ⟨rfl, ok⟩ := h
      exact Derives.input i ok
    | add l r hl hr =>
      rw [evaluate] at h
      exact Derives.step (hl ⟨rfl,by omega⟩) (hr ⟨rfl,by omega⟩)
        (z:=0) rfl (by omega) h.2

def can47 (k : Nat) := ∃ a b : Nat, k = 4*a + 7*b

theorem gap : ¬ can47 17 := by
  rintro ⟨a,b,h⟩
  omega

theorem all_later (k : Nat) (h : 18 ≤ k) : can47 k := by
  have r : k % 4 = 0 ∨ k % 4 = 1 ∨ k % 4 = 2 ∨ k % 4 = 3 := by omega
  rcases r with e|e|e|e
  · exact ⟨k/4,0,by omega⟩
  · exact ⟨(k-21)/4,3,by omega⟩
  · exact ⟨(k-14)/4,2,by omega⟩
  · exact ⟨(k-7)/4,1,by omega⟩

theorem first_multiple (d : Nat) :
    (∃ a : Nat, d = d*a) ∧ ∀ k : Nat, 0 < k → (∃ a : Nat, k = d*a) → d ≤ k := by
  refine ⟨⟨1,by simp⟩, ?_⟩
  rintro k hk ⟨a,rfl⟩
  cases a with
  | zero => simp at hk
  | succ a => rw [Nat.mul_succ]; omega

theorem large :
    (3:Nat)^20 = 3486784401 ∧
    ∀ k : Nat, 0 < k → (∃ a : Nat, k = 3^20*a) → 3486784401 ≤ k := by
  have hd : (3:Nat)^20 = 3486784401 := by decide
  exact ⟨hd,hd ▸ (first_multiple 3486784401).2⟩

#print axioms path_identity
#print axioms path_minimizers
#print axioms grid_add
#print axioms row_divisor
#print axioms circuit_exact
#print axioms gap
#print axioms all_later
#print axioms large
end Lengths
