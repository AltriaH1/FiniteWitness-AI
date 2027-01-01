import FWLotteryBase

noncomputable section
namespace FWLottery
open Finset
set_option maxHeartbeats 1200000

/-- The integer constraint produced by the determinant of the loop. -/
def Allowed (p q d r : ℕ) : Prop :=
  r ≤ d ∧ p*q ∣ q*r+p*(d-r)

theorem ranks {p q d r : ℕ} (hp : Nat.Coprime p q) (h : Allowed p q d r) :
    p ∣ r ∧ q ∣ d-r := by
  have hr : p ∣ q*r+p*(d-r) := dvd_trans (Nat.dvd_mul_right p q) h.2
  have hs : q ∣ q*r+p*(d-r) := dvd_trans (Nat.dvd_mul_left q p) h.2
  apply And.intro
  · apply hp.dvd_of_dvd_mul_left
    rw [add_comm] at hr
    exact (Nat.dvd_add_iff_right (Nat.dvd_mul_right p (d-r))).mpr hr
  · apply hp.symm.dvd_of_dvd_mul_left
    exact (Nat.dvd_add_iff_right (Nat.dvd_mul_right q r)).mpr hs

theorem rank_unique_le {p q d r s : ℕ} (hp : Nat.Coprime p q) (hd : d < p*q)
    (hr : Allowed p q d r) (hs : Allowed p q d s) (hrs : r ≤ s) : r=s := by
  have dp : p ∣ s-r := Nat.dvd_sub (ranks hp hs).1 (ranks hp hr).1
  have dq : q ∣ s-r := by
    rw [show s-r = (d-r)-(d-s) by have := hs.1; omega]
    exact Nat.dvd_sub (ranks hp hr).2 (ranks hp hs).2
  have hm := hp.mul_dvd_of_dvd_of_dvd dp dq
  have h := hs.1
  by_contra hne
  have := Nat.le_of_dvd (show 0<s-r by omega) hm
  omega

theorem rank_unique {p q d r s : ℕ} (hp : Nat.Coprime p q) (hd : d < p*q)
    (hr : Allowed p q d r) (hs : Allowed p q d s) : r=s := by
  rcases le_total r s with h|h
  · exact rank_unique_le hp hd hr hs h
  · exact (rank_unique_le hp hd hs hr h).symm

theorem rank_unfair {p q d r : ℕ} (hp : Nat.Coprime p q) (hd : d < p*q)
    (pos : 0 < d) (hr : Allowed p q d r) : 2*r≠d := by
  intro he
  obtain ⟨a,b⟩ := ranks hp hr
  rw [show d-r=r by omega] at b
  have := Nat.le_of_dvd (show 0<r by omega) (hp.mul_dvd_of_dvd_of_dvd a b)
  omega

/-- Even an arbitrary finite mixture cannot achieve the observed mean flag.
The rank condition is required only on the positive support. -/
theorem rank_obstruction {ι : Type*} {p q d : ℕ} (hp : Nat.Coprime p q) (hd : d < p*q)
    (pos : 0 < d) (S : Finset ι) (r : ι → ℕ) (w : ι → ℝ)
    (mass : ∑ i ∈ S, w i = 1)
    (ha : ∀ i ∈ S, Allowed p q d (r i)) :
    ∑ i ∈ S, w i * (2 * (r i : ℝ)) ≠ (d:ℝ) := by
  have ns : S.Nonempty := by
    by_contra h
    simp [Finset.not_nonempty_iff_eq_empty.mp h] at mass
  obtain ⟨a,h⟩ := ns
  have k : ∑ i ∈ S, w i * (2 * (r i : ℝ)) = 2*(r a : ℝ) := by
    calc
      _ = ∑ i ∈ S, w i * (2*(r a : ℝ)) := by
        apply sum_congr rfl
        intro i hi
        rw [rank_unique hp hd (ha i hi) (ha a h)]
      _ = _ := by rw [← sum_mul,mass,one_mul]
  rw [k]
  exact_mod_cast rank_unfair hp hd pos (ha a h)

theorem consecutive {D : ℕ} (hD : 2≤D) : Nat.Coprime (D-1) D := by
  have e : D=(D-1)+1 := by omega
  conv => rhs; rw [e]
  rw [Nat.coprime_self_add_right]
  exact Nat.coprime_one_right _

#print axioms ranks
#print axioms rank_unique_le
#print axioms rank_unique
#print axioms rank_unfair
#print axioms rank_obstruction
#print axioms consecutive

end FWLottery
