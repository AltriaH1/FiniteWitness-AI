import FWLotteryBase

noncomputable section
namespace FWLottery
open Finset
set_option maxHeartbeats 1200000

/-- A feasible packing of length d, with total linear payoff v. -/
def Ach (S : Finset ℕ) (f : ℕ → ℝ) (d : ℕ) (v : ℝ) : Prop :=
  ∃ n : ℕ → ℕ, ∑ a ∈ S, a*n a = d ∧ ∑ a ∈ S, ((a*n a : ℕ):ℝ)*f a = v

variable {S T : Finset ℕ} {f : ℕ → ℝ} {d D m a b g n : ℕ} {v : ℝ}

theorem empty_ach (S : Finset ℕ) (f : ℕ → ℝ) : Ach S f 0 0 := by
  exact ⟨fun _ => 0,by simp,by simp⟩

theorem single_ach (ha : a ∈ S) (f : ℕ → ℝ) (n : ℕ) :
    Ach S f (a*n) ((↑(a*n):ℝ)*f a) := by
  refine ⟨fun j => if j=a then n else 0,?_,?_⟩
  · rw [Finset.sum_eq_single_of_mem a ha] <;> simp_all
  · rw [Finset.sum_eq_single_of_mem a ha] <;> simp_all

theorem pure_ach (ha : a ∈ S) (f : ℕ → ℝ) (h : a ∣ d) :
    Ach S f d (d*f a) := by
  obtain ⟨n,rfl⟩ := h
  exact single_ach ha f n

theorem Ach.add {l : ℕ} {u : ℝ} (hv : Ach S f d v) (hu : Ach S f l u) :
    Ach S f (d+l) (v+u) := by
  obtain ⟨n,rfl,rfl⟩ := hv
  obtain ⟨k,rfl,rfl⟩ := hu
  refine ⟨fun a => n a+k a,?_,?_⟩
  · simp [mul_add,sum_add_distrib]
  · simp [mul_add,add_mul,sum_add_distrib]

theorem Ach.extend {U : Finset ℕ} (hv : Ach S f d v) (hs : S ⊆ U) :
    Ach U f d v := by
  obtain ⟨n,rfl,rfl⟩ := hv
  refine ⟨fun a => if a ∈ S then n a else 0,?_,?_⟩
  · rw [← Finset.sum_subset hs (f:=fun a => a*(if a ∈ S then n a else 0))
        (by intro x _ h; simp[h])]
    exact sum_congr rfl fun x hx => by simp [hx]
  · rw [← Finset.sum_subset hs (f:=fun a => ((a*(if a ∈ S then n a else 0) : ℕ):ℝ)*f a)
        (by intro x _ h; simp[h])]
    exact sum_congr rfl fun x hx => by simp [hx]

theorem bound_prefix (pos : 0<g) (small : 2*g≤D)
    (hl : ∀ a ∈ S, Large D a) (ha : ∀ a ∈ S, g ∣ a) :
    (S.card+1)*g ≤ D := by
  have p : 2≤D/g := (Nat.le_div_iff_mul_le pos).mpr small
  have aux (a : ℕ) (h : a ∈ S) : g*(a/g)=a ∧ 2≤a/g ∧ a/g≤D/g := by
    have e := Nat.mul_div_cancel' (ha a h)
    refine ⟨e,?_,Nat.div_le_div_right (hl a h).2⟩
    have h1 := (hl a h).1
    by_contra! t
    have y := Nat.mul_le_mul_left g (show a/g≤1 by omega)
    simp only [mul_one] at y
    omega
  have card : S.card≤(range (D/g-1)).card := by
    apply Finset.card_le_card_of_injOn (fun a => a/g-2)
    · intro a h
      obtain ⟨-,h1,h2⟩ := aux a h
      exact mem_range.mpr (by dsimp; omega)
    · intro a ha b hb eq
      obtain ⟨ea,ha',-⟩ := aux a ha
      obtain ⟨eb,hb',-⟩ := aux b hb
      change a/g-2=b/g-2 at eq
      rw [show a/g=b/g by omega] at ea
      omega
  rw [card_range] at card
  exact (Nat.le_div_iff_mul_le pos).mp (by omega)

theorem bound_tail (pos : 0<g) (small : 2*g≤D) (hd : (D-1)*(D-1)≤d)
    (ts : T ⊆ S) (tm : m ∈ T) (hl : ∀ a ∈ S, Large D a)
    (ha : ∀ a ∈ S, a ∉ T → g ∣ a) :
    S.card*(D*(g-1)) ≤ T.card*d := by
  have card := bound_prefix (S:=S \ T) pos small
    (fun a h => hl a (mem_sdiff.mp h).1)
    (fun a h => ha a (mem_sdiff.mp h).1 (mem_sdiff.mp h).2)
  have c : 0<T.card := Finset.card_pos.mpr ⟨_,tm⟩
  have eq : (S \ T).card+T.card=S.card := by rw [card_sdiff_add_card_eq_card ts]
  have c2 : S.card*g ≤ T.card*D := by
    have e : S.card ≤ T.card*((S \ T).card+1) := by nlinarith
    exact (Nat.mul_le_mul_right _ e).trans (by rw [mul_assoc]; exact Nat.mul_le_mul_left _ card)
  have step : D*(D*(g-1)) ≤ g*d := by
    have t1 : D-1+1=D := by omega
    have t2 : g-1+1=g := by omega
    nlinarith [Nat.mul_le_mul_left g hd, Nat.mul_le_mul_left D small,
      congrArg (fun x => D*(D*x)) t2,
      congrArg (fun x => g*(x*x)) t1]
  apply Nat.le_of_mul_le_mul_right _ pos
  calc
    _ = S.card*g*(D*(g-1)) := by ring
    _ ≤ T.card*D*(D*(g-1)) := Nat.mul_le_mul_right _ c2
    _ ≤ _ := by rw [mul_assoc T.card D]; nlinarith [Nat.mul_le_mul_left T.card step]

#print axioms empty_ach
#print axioms single_ach
#print axioms pure_ach
#print axioms Ach.add
#print axioms Ach.extend
#print axioms bound_prefix
#print axioms bound_tail

end FWLottery
