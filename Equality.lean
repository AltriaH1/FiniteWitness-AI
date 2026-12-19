/-
Weak duality and complementary slackness for a finite ensemble.
A list fs may repeat objects, so clearing denominators represents
arbitrary rational probabilities. A vertex cap of two per object
is imposed only on the aggregate degrees. The theorem does not
require integral LP duality or an algorithm for finding optima.
-/
import Std

namespace Ensemble
set_option maxHeartbeats 900000

def mass {I : Type} (xs : List I) (f : I → Nat) : Nat :=
  (xs.map f).sum

theorem distrib {I : Type} (xs : List I) (f g : I → Nat) :
    mass xs (fun i => f i + g i) = mass xs f + mass xs g := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih =>
    simp only [mass,List.map_cons,List.sum_cons] at ih ⊢
    omega

theorem scale {I : Type} (xs : List I) (c : Nat) (f : I → Nat) :
    mass xs (fun i => c * f i) = c * mass xs f := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih =>
    simp only [mass,List.map_cons,List.sum_cons,Nat.mul_add] at ih ⊢
    rw [ih]

theorem constant {I : Type} (xs : List I) (c : Nat) :
    mass xs (fun _ => c) = xs.length * c := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih =>
    simp only [mass,List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul] at ih ⊢
    omega

theorem swap {I J : Type} (xs : List I) (ys : List J) (f : I → J → Nat) :
    mass xs (fun i => mass ys (f i)) = mass ys (fun j => mass xs (fun i => f i j)) := by
  induction xs with
  | nil =>
    change 0 = mass ys (fun _ => 0)
    rw [constant,Nat.mul_zero]
  | cons a xs ih =>
    change mass ys (f a) + mass xs (fun i => mass ys (f i)) =
      mass ys (fun j => f a j + mass xs (fun i => f i j))
    rw [distrib,ih]

theorem equality {I : Type} (xs : List I) (f g : I → Nat)
    (h : ∀ i ∈ xs, f i ≤ g i) :
    mass xs f ≤ mass xs g ∧
    (mass xs f = mass xs g → ∀ i ∈ xs, f i = g i) := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih =>
    have ha := h a (by simp)
    obtain ⟨hb,hb'⟩ := ih (fun i hi => h i (by simp [hi]))
    change f a + mass xs f ≤ g a + mass xs g ∧
      (f a + mass xs f = g a + mass xs g → ∀ i ∈ a :: xs, f i = g i)
    refine ⟨by omega, ?_⟩
    intro t i hi
    rcases List.mem_cons.mp hi with eq | rest
    · rw [eq]; omega
    · exact hb' (by omega) i rest

/-- A primal distribution and a scaled dual certificate. At equality
all sampled objects maximize residual size if the residual bound also
holds for every candidate. Any positive price forces a saturated load. -/
theorem duality {V F : Type} (vs : List V) (fs : List F)
    (deg : F → V → Nat) (size : F → Nat) (x : V → Nat) (k y : Nat)
    (feasible : ∀ i ∈ vs, mass fs (fun f => deg f i) ≤ 2 * fs.length)
    (bound : ∀ f ∈ fs, k * size f ≤ y + mass vs (fun i => x i * deg f i)) :
    k * mass fs size ≤ fs.length * (y + 2 * mass vs x) ∧
    (k * mass fs size = fs.length * (y + 2 * mass vs x) →
      (∀ f ∈ fs, k * size f = y + mass vs (fun i => x i * deg f i)) ∧
      (∀ i ∈ vs, 0 < x i → mass fs (fun f => deg f i) = 2 * fs.length)) := by
  have d : ∀ i ∈ vs, mass fs (fun f => x i * deg f i) ≤ (2 * fs.length) * x i := by
    intro i hi
    rw [scale, Nat.mul_comm (2*fs.length)]
    exact Nat.mul_le_mul_left _ (feasible i hi)
  obtain ⟨h₁,t₁⟩ := equality fs _ _ bound
  obtain ⟨h₂,t₂⟩ := equality vs _ _ d
  have hswap := swap fs vs (fun f i => x i * deg f i)
  rw [scale, distrib, constant, hswap] at h₁ t₁
  rw [scale] at h₂ t₂
  have expand : fs.length * (y + 2 * mass vs x) =
      fs.length * y + 2 * fs.length * mass vs x := by
    rw [Nat.mul_add,Nat.mul_comm 2 fs.length,Nat.mul_assoc]
  rw [expand]
  refine ⟨by omega, ?_⟩
  intro t
  refine ⟨t₁ (by omega), ?_⟩
  intro i hi pos
  have z := t₂ (by omega) i hi
  rw [scale,Nat.mul_comm (2*fs.length)] at z
  exact Nat.eq_of_mul_eq_mul_left pos z

#print axioms duality
end Ensemble
