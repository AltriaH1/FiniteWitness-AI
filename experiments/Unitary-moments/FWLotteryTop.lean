import FWLotteryTail

noncomputable section
namespace FWLottery
open Finset
set_option maxHeartbeats 1200000

variable {S T : Finset ℕ} {f : ℕ → ℝ} {d D m a b g n l : ℕ} {v B : ℝ}

/-- Bound on all payoffs at a fixed dimension, in units per dimension. -/
def Cap (S : Finset ℕ) (f : ℕ → ℝ) (d : ℕ) (B : ℝ) : Prop :=
  ∀ v, Ach S f d v → v ≤ d * B

theorem Cap.pure (cap : Cap S f d B) (dp : 0<d)
    (ha : a ∈ S) (hd : a ∣ d) : f a ≤ B := by
  have := cap _ (pure_ach ha f hd)
  exact le_of_mul_le_mul_left this (by exact_mod_cast dp : (0:ℝ)<d)

theorem fill (ha : a ∈ S) (ac : Ach S f l v) (le : l≤d) (me : l ≡ d [MOD a]) :
    Ach S f d (v+((d:ℝ)-l)*f a) := by
  have step := ac.add (pure_ach ha f ((Nat.modEq_iff_dvd' le).mp me))
  rw [Nat.add_sub_of_le le, Nat.cast_sub le] at step
  exact step

theorem Cap.pair (cap : Cap S f d B) (dp : 0<d) (ma : m ∈ S) (aa : a ∈ S)
    (p : 0<a) (fit : a≤d/m) (div : m ∣ d) (fm : f m≤f a) :
    f a + f m ≤ 2*B := by
  let K := d/m
  let t := K%a
  have e : m*K=d := Nat.mul_div_cancel' div
  have r : t+a*(K/a)=K := Nat.mod_add_div _ _
  have lt : t<a := Nat.mod_lt _ p
  have h : a ≤ a*(K/a) := by
    have z := Nat.mul_le_mul_left a ((Nat.le_div_iff_mul_le p).mpr (show 1*a≤K by simpa using fit))
    simpa using z
  have half : 2*(m*t)≤d := by
    have j : 2*t≤K := by omega
    nlinarith [Nat.mul_le_mul_left m j]
  have du : (m*t) ≡ d [MOD a] := by
    have z := (Nat.mod_modEq K a).mul_left m
    rwa [e] at z
  have hh := cap _ (fill aa (single_ach ma f t) (by omega : m*t≤d) du)
  have h1 : 2*(↑(m*t):ℝ)≤d := by exact_mod_cast half
  apply le_of_mul_le_mul_left _ (by exact_mod_cast dp : (0:ℝ)<d)
  linarith [mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr fm)]

theorem Cap.coprime (cap : Cap S f d B) (dp : 0<d) (aa : a ∈ S) (bb : b ∈ S)
    (p : 0<a) (cop : Nat.Coprime a b) (fit : (a-1)*b≤d)
    (fb : f b≤f a) : f b≤B := by
  obtain ⟨n,hn,me⟩ := coprime_step p cop d
  have le : b*n≤d := by
    rw [mul_comm]
    exact (Nat.mul_le_mul_right b (show n≤a-1 by omega)).trans fit
  have h := cap _ (fill aa (single_ach bb f n) le me)
  have p' : (↑(b*n):ℝ)≤d := by exact_mod_cast le
  apply le_of_mul_le_mul_left _ (by exact_mod_cast dp : (0:ℝ)<d)
  linarith [mul_nonneg (sub_nonneg.mpr p') (sub_nonneg.mpr fb)]

theorem chain_length (hl : l≤D*(g-1)) (hn : (n+1)*g≤a)
    (hg : 2≤g) (hg' : 2*g≤a) (ha : a≤D) (hb : b≤D) :
    2*(l+b*n)≤D*D := by
  have k : 2*(g-1+n)≤D := by
    by_cases h : n=0
    · omega
    · nlinarith [show 1≤n by omega,show g-1+1=g by omega,
        Nat.mul_le_mul (show 1≤n by omega) hg]
  nlinarith [Nat.mul_le_mul_left D k,Nat.mul_le_mul_right n hb]

theorem tail_share (hD : 3*D*D≤4*d) (le : 2*l≤D*D) (k : 3≤S.card)
    (aa : a ∈ S) : S.card*l≤(S.erase a).card*d := by
  have e : (S.erase a).card+1=S.card := by rw [card_erase_add_one aa]
  have t : 3*l≤2*d := by nlinarith
  have j : l≤d := by omega
  nlinarith [Nat.mul_le_mul_left S.card t,
    Nat.mul_le_mul_right (d-l) k, show d-l+l=d by omega,
    congrArg (fun u => S.card*u) (show d-l+l=d by omega),
    congrArg (fun u => u*d) e]

theorem cost_cap (cap : Cap S f d B) (dp : 0<d) (aa : a ∈ S)
    (ac : Ach S f l v) (le : l≤d) (me : l ≡ d [MOD a])
    (loss : (S.card:ℝ)*(f a*l-v) ≤ d*∑ i ∈ S.erase a, (f a-f i)) :
    ∑ i ∈ S, f i ≤ S.card * B := by
  have bound := cap _ (fill aa ac le me)
  have e : ∑ i ∈ S.erase a, (f a-f i) =
      S.card*f a-∑ i ∈ S, f i := by
    have hh := split_sum aa f (f a)
    simp only [sub_self,mul_zero,add_zero] at hh
    rw [← hh,sum_sub_distrib]
    simp
  rw [e] at loss
  apply le_of_mul_le_mul_left _ (by exact_mod_cast dp : (0:ℝ)<d)
  linarith only [loss,mul_le_mul_of_nonneg_left bound (Nat.cast_nonneg (α:=ℝ) S.card)]

#print axioms Cap.pure
#print axioms fill
#print axioms Cap.pair
#print axioms Cap.coprime
#print axioms chain_length
#print axioms tail_share
#print axioms cost_cap

end FWLottery
