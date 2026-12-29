import NorthRecord

/-! A small verified checker for the rational interval cuts.
Each branch is justified by an integer witness falling on one of
two sides. No numerical oracle or native code is used to certify a tree. -/
namespace NorthCut
open NorthRecord
noncomputable section
set_option maxHeartbeats 2000000

abbrev RatPair := ℕ × ℕ
def bound (u : RatPair) : ℝ := u.1 / (u.2:ℝ)
def leTest (u v : RatPair) : Bool :=
  decide (0 < u.2 ∧ 0 < v.2 ∧ u.1 * v.2 ≤ v.1 * u.2)
def ltTest (u v : RatPair) : Bool :=
  decide (0 < u.2 ∧ 0 < v.2 ∧ u.1 * v.2 < v.1 * u.2)

lemma leSound {u v : RatPair} (h : leTest u v = true) :
    bound u ≤ bound v := by
  unfold leTest at h
  obtain ⟨i,j,k⟩ := of_decide_eq_true h
  have l : 0 < (u.2:ℝ) := by exact_mod_cast i
  have r : 0 < (v.2:ℝ) := by exact_mod_cast j
  exact (div_le_div_iff₀ l r).2 (by exact_mod_cast k)

lemma ltSound {u v : RatPair} (h : ltTest u v = true) :
    bound u < bound v := by
  unfold ltTest at h
  obtain ⟨i,j,k⟩ := of_decide_eq_true h
  have l : 0 < (u.2:ℝ) := by exact_mod_cast i
  have r : 0 < (v.2:ℝ) := by exact_mod_cast j
  exact (div_lt_div_iff₀ l r).2 (by exact_mod_cast k)

inductive Tree where
  | stop
  | cut (q r k : ℕ) (left right : Tree)

def check (tests : List RatPair) (targetL targetR : RatPair) :
    Tree → RatPair → RatPair → Bool
  | .stop, lo, hi => ltTest hi lo || (leTest targetL lo && leTest hi targetR)
  | .cut q r k left right, lo, hi =>
    decide ((q,r) ∈ tests ∧ 0 < q ∧ r ≤ 1000) &&
    (check tests targetL targetR left lo (1000*k+r,1000*q) &&
     check tests targetL targetR right (1000*(k+1)-r,1000*q) hi)

def allowed (a : ℝ) (v : RatPair) : Prop :=
  near (v.1*a) ((v.2:ℝ)/1000)

lemma branch {q r k : ℕ} (a : ℝ) (p : 0 < q) (h : r ≤ 1000)
    (z : allowed a (q,r)) :
    a ≤ bound (1000*k+r,1000*q) ∨
    bound (1000*(k+1)-r,1000*q) ≤ a := by
  have d : 0 < ((1000*q:ℕ):ℝ) := by positivity
  have hr : r ≤ 1000*(k+1) := by omega
  change near ((q:ℝ)*a) ((r:ℝ)/1000) at z
  obtain ⟨m,b,c⟩ := z
  rcases le_or_gt m (k:ℤ) with e|e
  · left
    apply (le_div_iff₀ d).2
    have f : (m:ℝ) ≤ k := by exact_mod_cast e
    push_cast
    linarith only [c,f]
  · right
    apply (div_le_iff₀ d).2
    have he : (k:ℤ)+1 ≤ m := by omega
    have f : (k:ℝ)+1 ≤ m := by exact_mod_cast he
    rw [Nat.cast_sub hr]
    push_cast
    linarith only [b,f]

theorem sound {a : ℝ} {tests : List RatPair} {L R : RatPair} (t : Tree)
    (input : ∀ i ∈ tests, allowed a i) {lo hi : RatPair}
    (ok : check tests L R t lo hi = true)
    (x : bound lo ≤ a) (y : a ≤ bound hi) : bound L ≤ a ∧ a ≤ bound R := by
  induction t generalizing lo hi with
  | stop =>
    simp only [check,Bool.or_eq_true,Bool.and_eq_true] at ok
    rcases ok with no | ⟨l,r⟩
    · exact ((not_lt_of_ge (le_trans x y)) (ltSound no)).elim
    · exact ⟨le_trans (leSound l) x,le_trans y (leSound r)⟩
  | cut q r k l rtree il ir =>
    simp only [check,Bool.and_eq_true] at ok
    obtain ⟨e,u,v⟩ := of_decide_eq_true ok.1
    rcases branch (k:=k) a u v (input _ e) with h|h
    · exact il ok.2.1 x h
    · exact ir ok.2.2 h y

#print axioms NorthCut.sound
end
end NorthCut
