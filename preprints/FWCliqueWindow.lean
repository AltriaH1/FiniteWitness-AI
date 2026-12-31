import FWCliqueBlend

/-! Pass from the weighted description inequality to an interval of
cover degrees. Its two endpoints are allowed to vary at every step. -/
namespace CliqueRange
open Finset
set_option maxHeartbeats 2000000

variable {α : Type}

def weight (S : Finset α) (a : α → ℕ) (n : ℕ) := ∑ x ∈ S, 2^(n-a x)
def atLevel (S : Finset α) (a : α → ℕ) (i : ℕ) := (S.filter (fun x => a x ≤ i)).card

theorem level_identity (S : Finset α) (a : α → ℕ) {n : ℕ} (ha : ∀ x ∈ S, a x ≤ n) :
    blend n (atLevel S a) = weight S a n := by
  have eq : atLevel S a = (fun i => ∑ x ∈ S, if a x ≤ i then 1 else 0) := by
    funext i
    rw [atLevel,card_filter]
  rw [eq,blend_sum S (fun x i => if a x ≤ i then 1 else 0),weight]
  exact sum_congr rfl (fun x hx => blend_level (ha x hx))

theorem heavy_window (S : Finset α) (a : α → ℕ) {n B J D : ℕ}
    (ha : ∀ x ∈ S, a x ≤ n) (fee : J * (2^n*(B+2)) ≤ D * weight S a n) :
    ∃ i ≤ n, J * (B+2*i) ≤ D * atLevel S a i := by
  by_contra! bad
  have h := blend_strict (f := fun i => D * atLevel S a i)
    (g := fun i => J * (B+2*i)) bad
  rw [blend_scale n D (atLevel S a),blend_scale n J (fun i => B+2*i),
      level_identity S a ha] at h
  exact (not_lt.mpr fee) (h.trans_le (Nat.mul_le_mul_left J (blend_width n B)))

theorem window_square (j b A : ℕ) :
    (j-A)^2 ≤ (j-b-A)^2 + 2*((j-A)*b) := by
  by_cases inRange : b+A ≤ j
  · have hx : j-A = j-b-A+b := by omega
    rw [hx]
    nlinarith
  have h : j-A ≤ b := by omega
  nlinarith [Nat.mul_le_mul_left (j-A) h]

def Requires (M : ℕ → ℕ) (D A j : ℕ) :=
  ∃ b : ℕ, 0 < b ∧ (j-A)*b ≤ D*(M j - M (j-b))

theorem disjoint_cost (M : ℕ → ℕ) {D A H : ℕ} (mono : Monotone M)
    (need : ∀ j ≤ H, A < j → Requires M D A j) :
    (H-A)^2 ≤ 2*D*M H := by
  induction H using Nat.strong_induction_on with
  | h j ih =>
    by_cases hj : A < j
    · obtain ⟨b,hb,c⟩ := need j (by omega) hj
      have z := ih (j-b) (by omega) (fun l hl => need l (by omega))
      have u := mono (Nat.sub_le j b)
      have t := window_square j b A
      have q := Nat.mul_le_mul_left 2 c
      rw [← Nat.mul_assoc 2 D,Nat.mul_sub] at q
      have r := Nat.mul_le_mul_left (2*D) u
      omega
    · have he : j-A = 0 := by omega
      simp [he]

theorem weighted_cost (M : ℕ → ℕ) {D A H : ℕ} (mono : Monotone M)
    (spec : ∀ j ≤ H, A < j →
      ∃ (S : Finset α) (a : α → ℕ) (B : ℕ), 0 < B ∧ (∀ x ∈ S, a x ≤ j) ∧
        (∀ i ≤ j, atLevel S a i ≤ M j - M (j-(B+2*i))) ∧
        (j-A) * (2^j*(B+2)) ≤ D * weight S a j) :
    (H-A)^2 ≤ 2*D*M H := by
  apply disjoint_cost M mono
  intro j hj ha
  obtain ⟨S,a,B,hb,hl,hc,hw⟩ := spec j hj ha
  obtain ⟨i,hi,ht⟩ := heavy_window S a hl hw
  exact ⟨B+2*i,by omega,ht.trans (Nat.mul_le_mul_left D (hc i hi))⟩

#print axioms level_identity
#print axioms heavy_window
#print axioms window_square
#print axioms disjoint_cost
#print axioms weighted_cost

end CliqueRange
