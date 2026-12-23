/-
The coefficient step behind the arithmetic phase-clock obstruction.
f,g are two factors scaled to constant term one. h,k are the
corresponding degree reversals, extended by zero as necessary.
The normalized convolution equations and two disjointness conditions
are explicit assumptions. Their derivation is in the paper.
-/
import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
noncomputable section
namespace ClockDigits
set_option maxHeartbeats 1500000

def Bit (v : ℝ) : Prop := v = 0 ∨ v = 1

def middle (f g : ℕ → ℝ) (i : ℕ) : ℝ :=
  ∑ j ∈ Finset.Ico 1 i, f j * g (i-j)

theorem bit_product {x y : ℝ} (hx : Bit x) (hy : Bit y) : Bit (x*y) := by
  rcases hx with rfl|rfl
  · exact Or.inl (zero_mul y)
  · simpa using hy

theorem integral_sum {ι : Type} {s : Finset ι} {w : ι → ℝ}
    (h : ∀ i ∈ s, Bit (w i)) : (∑ i ∈ s, w i) = 0 ∨ 1 ≤ ∑ i ∈ s, w i := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hh := ih (fun i hi => h i (Finset.mem_insert_of_mem hi))
    rw [Finset.sum_insert ha]
    rcases h a (Finset.mem_insert_self _ _) with e|e <;> rcases hh with t|t
    · exact Or.inl (by linarith)
    · exact Or.inr (by linarith)
    · exact Or.inr (by linarith)
    · exact Or.inr (by linarith)

theorem mirror_step {x y u v t : ℝ} (x0 : 0 ≤ x) (y0 : 0 ≤ y)
    (u0 : 0 ≤ u) (v0 : 0 ≤ v) (a : x+y+t=1) (b : u+v+t=1)
    (xv : x*v=0) (yu : y*u=0) (ht : t=0 ∨ 1≤t) :
    Bit x ∧ Bit y ∧ x=u ∧ y=v := by
  rcases ht with t0|t1
  · have eq : x=u := by nlinarith [congrArg (fun a => a*x) b,congrArg (fun a => a*u) a]
    have ev : y=v := by linarith
    rcases mul_eq_zero.mp xv with q|q
    · exact ⟨Or.inl q,Or.inr (by linarith),eq,ev⟩
    · exact ⟨Or.inr (by linarith),Or.inl (by linarith),eq,ev⟩
  · exact ⟨Or.inl (by linarith),Or.inl (by linarith),by linarith,by linarith⟩

structure Pair (n : ℕ) (f g h k : ℕ → ℝ) : Prop where
  base : f 0=1 ∧ g 0=1 ∧ h 0=1 ∧ k 0=1
  pos : ∀ i, i ≤ n → 0≤f i ∧ 0≤g i ∧ 0≤h i ∧ 0≤k i
  law : ∀ i, 1 ≤ i → i ≤ n → f i+g i+middle f g i=1
  rev : ∀ i, 1 ≤ i → i ≤ n → h i+k i+middle h k i=1
  disjoint : ∀ i, 1 ≤ i → i ≤ n → f i*k i=0 ∧ g i*h i=0

theorem rigidity {n : ℕ} {f g h k : ℕ → ℝ} (p : Pair n f g h k) (i : ℕ)
    (hi : i ≤ n) : Bit (f i) ∧ Bit (g i) ∧ f i=h i ∧ g i=k i := by
  induction i using Nat.strong_induction_on with
  | h i ih =>
    by_cases hz : i=0
    · subst i
      obtain ⟨a,b,c,d⟩ := p.base
      exact ⟨Or.inr a,Or.inr b,a.trans c.symm,b.trans d.symm⟩
    have hz' : 1 ≤ i := by omega
    obtain ⟨x,y,u,v⟩ := p.pos i hi
    have heq : middle f g i = middle h k i := by
      unfold middle
      refine Finset.sum_congr rfl ?_
      intro j hj
      have e := Finset.mem_Ico.mp hj
      rw [(ih j e.2 (by omega)).2.2.1,(ih (i-j) (by omega) (by omega)).2.2.2]
    have b := p.rev i hz' hi
    rw [← heq] at b
    refine mirror_step x y u v (p.law i hz' hi) b (p.disjoint i hz' hi).1 (p.disjoint i hz' hi).2 ?_
    apply integral_sum
    intro j hj
    have e := Finset.mem_Ico.mp hj
    exact bit_product (ih j e.2 (by omega)).1 (ih (i-j) (by omega) (by omega)).2.1

theorem endpoints {x y : ℝ} (a : 0 ≤ x) (b : 0 ≤ y)
    (c : x ≤ 1) (d : y ≤ 1) (e : x*y=1) : x=1 ∧ y=1 := by
  constructor <;> nlinarith

def weight (n : ℕ) (f : ℕ → ℝ) : ℕ :=
  ((Finset.range (n+1)).filter fun i => f i = 1).card

theorem count {n : ℕ} {f : ℕ → ℝ} (a : ∀ i, i ≤ n → Bit (f i)) :
    (∑ i ∈ Finset.range (n+1), f i) = (weight n f : ℝ) := by
  classical
  calc
    _ = ∑ i ∈ Finset.range (n+1), (if f i = 1 then (1 : ℝ) else 0) := by
      refine Finset.sum_congr rfl ?_
      intro j hj
      have r := Finset.mem_range.mp hj
      rcases a j (by omega) with h|h <;> simp [h]
    _ = _ := by rw [← Finset.sum_filter]; simp [weight]

theorem no_split {n : ℕ} {f g h k : ℕ → ℝ} (p : Pair n f g h k)
    (mass : (∑ i ∈ Finset.range (n+1), f i)*(∑ i ∈ Finset.range (n+1), g i)=((n+1 : ℕ) : ℝ))
    (left : 2 ≤ weight n f) (right : 2 ≤ weight n g)
    (pr : ∀ a b : ℕ, 2 ≤ a → 2 ≤ b → a*b ≠ n+1) : False := by
  rw [count (n:=n) (f:=f) (fun i hi => (rigidity p i hi).1),
      count (n:=n) (f:=g) (fun i hi => (rigidity p i hi).2.1)] at mass
  exact pr _ _ left right (by exact_mod_cast mass)

theorem seven_prime : ∀ a b : ℕ, 2 ≤ a → 2 ≤ b → a*b ≠ 7 := by
  intro a b ha hb h
  have h1 : 2*a ≤ 7 := by nlinarith
  have h2 : 2*b ≤ 7 := by nlinarith
  have aa : a=2 ∨ a=3 := by omega
  rcases aa with rfl|rfl <;> omega

#print axioms bit_product
#print axioms integral_sum
#print axioms mirror_step
#print axioms rigidity
#print axioms endpoints
#print axioms count
#print axioms no_split
#print axioms seven_prime
end ClockDigits
