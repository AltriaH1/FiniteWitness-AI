import FWBatchGap

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 1800000

def size (n k : ℕ) := 2^k*3^(n-k)

def weight (n : ℕ) (a : ℕ → ℕ) := ∑ i ∈ range (n+1), a i * size n i

def skips (K : ℕ) (a : ℕ → ℕ) := ∑ i ∈ (range K).erase 0, a i

theorem size_floor {n k : ℕ} (hk : k≤n) : 2^n ≤ size n k := by
  calc
    _ = 2^k*2^(n-k) := by rw [← pow_add, Nat.add_sub_of_le hk]
    _ ≤ _ := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by decide : 2≤3) _)

theorem top_room (n : ℕ) (a : ℕ → ℕ) : a 0 * 3^n ≤ weight n a := by
  have h := single_le_sum (s:=range (n+1)) (f:=fun i => a i * size n i)
    (fun i _ => Nat.zero_le _) (show 0 ∈ range (n+1) by simp)
  simpa [size,weight] using h

theorem skips_zero {K n : ℕ} (a : ℕ → ℕ) (h : skips K a=0) :
    2^K ∣ weight n a - a 0*3^n := by
  classical
  have h0 : 0 ∈ range (n+1) := by simp
  have x : weight n a - a 0*3^n =
      ∑ i ∈ (range (n+1)).erase 0, a i * size n i := by
    rw [weight,← add_sum_erase _ _ h0]
    simp [size]
  rw [x]
  apply dvd_sum
  intro i hi
  by_cases ki : K≤i
  · exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left (pow_dvd_pow 2 ki) _) _
  · have h1 : i≠0 := (mem_erase.mp hi).1
    have h2 := single_le_sum (s:=(range K).erase 0) (f:=a) (fun j _ => Nat.zero_le _)
      (mem_erase.mpr ⟨h1, mem_range.mpr (Nat.lt_of_not_ge ki)⟩)
    rw [show a i=0 from Nat.eq_zero_of_le_zero (h2.trans (le_of_eq h)), zero_mul]
    exact dvd_zero _

theorem skip_weight {n K : ℕ} (a : ℕ → ℕ) (hk : K≤n) :
    (skips K a : ℝ) * 2^n ≤ ∑ i ∈ (range K).erase 0, (a i : ℝ)*size n i := by
  have z : skips K a * 2^n ≤ ∑ i ∈ (range K).erase 0, a i * size n i := by
    rw [skips,sum_mul]
    apply sum_le_sum
    intro i hi
    exact Nat.mul_le_mul_left _ (size_floor (le_trans (mem_range.mp (mem_erase.mp hi).2).le hk))
  exact_mod_cast z

variable {ι : Type} (S : Finset ι) (w : ι → ℝ) (a : ι → ℕ → ℕ)

def loads (K : ℕ) := ∑ i ∈ S, w i * (skips K (a i) : ℝ)

def topMean := ∑ i ∈ S, w i * (a i 0 : ℝ)

theorem gap_expectation {n K : ℕ} (hk : K≤n) (hw : ∀ i ∈ S, 0≤w i) :
    loads S w a K * 2^n ≤
      ∑ i ∈ S, w i * (∑ j ∈ (range K).erase 0, (a i j : ℝ)*size n j) := by
  rw [loads,sum_mul]
  apply sum_le_sum
  intro i hi
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left (skip_weight (a i) hk) (hw i hi)

theorem ray_estimates {d z b M R E δ : ℝ} (d0 : 0<d) (d1 : 2*d≤R*M)
    (m0 : 2≤M) (r0 : 0<R) (e0 : d+1<E) (c : 0<δ) (c1 : δ≤1)
    (top : z*R*M=d*δ) (gap : b*M*E≤d*δ) :
    z≤1/2 ∧ b<1/2 ∧ (d+1)*b<R*z := by
  have m : 0<M := by linarith
  have t : 0<E := by linarith
  have u : d*δ≤d := mul_le_of_le_one_right d0.le c1
  have small : z≤1/2 := by
    apply le_of_mul_le_mul_right _ (show 0<R*M by positivity)
    nlinarith only [top,d1,u]
  have light : b<1/2 := by
    apply lt_of_mul_lt_mul_right _ (show 0≤M*E by positivity)
    have := mul_le_mul_of_nonneg_right m0 t.le
    nlinarith only [gap,this,u,e0]
  refine ⟨small,light,?_⟩
  apply lt_of_mul_lt_mul_right _ (show 0≤M*E by positivity)
  have l := mul_le_mul_of_nonneg_left gap (show 0≤d+1 by positivity)
  have r := mul_lt_mul_of_pos_left e0 (show 0<d*δ by positivity)
  calc
    _ = (d+1)*(b*M*E) := by ring
    _ ≤ _ := l
    _ = d*δ*(d+1) := by ring
    _ < _ := r
    _ = _ := by rw [← top]; ring

/-- Exact packing lower bound along an entire positive ray. The inputs are
the mean occupied dimension at level zero and a bound on the mean occupied
dimension at the skipped levels, each expressed without division. -/
theorem ray_lower {n K d : ℕ} {δ : ℝ} (hK : K<n) (hd : 0<d)
    (d0 : 0<δ) (d1 : δ≤1)
    (hw : ∀ i ∈ S, 0≤w i) (sw : ∑ i ∈ S, w i=1)
    (fits : ∀ i ∈ S, weight n (a i)=d)
    (top : topMean S w a * 3^n * 2^n = d*δ)
    (gap : (∑ i ∈ S, w i * (∑ j ∈ (range K).erase 0, (a i j : ℝ)*size n j)) * 8^n ≤ d*δ) :
    2^K * 3^n ≤ d := by
  by_contra! he
  have hdt : 2*d ≤ 3^n*2^n := by
    calc
      _ ≤ 2*(2^K*3^n) := Nat.mul_le_mul_left 2 he.le
      _ = 3^n*2^(K+1) := by rw [pow_succ]; ring
      _ ≤ _ := Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hK)
  have h8 : d+1<8^n := by
    have u : d+1 ≤ 2^K*3^n := he
    have v : 2^K ≤ 2^n := Nat.pow_le_pow_right (by decide) hK.le
    calc
      _ ≤ _ := u
      _ ≤ 2^n*3^n := Nat.mul_le_mul_right _ v
      _ = 6^n := by rw [← mul_pow]; norm_num
      _ < _ := Nat.pow_lt_pow_left (by decide) (by omega)
  have m : 2≤(2:ℕ)^n := by
    simpa using Nat.pow_le_pow_right (by decide : 0<2) (show 1≤n by omega)
  have g : loads S w a K * 2^n * 8^n ≤ d*δ := by
    exact le_trans (mul_le_mul_of_nonneg_right (gap_expectation S w a hK.le hw)
        (by positivity)) gap
  obtain ⟨u,v,t⟩ := ray_estimates (M:=(2:ℝ)^n) (R:=(3:ℝ)^n) (E:=(8:ℝ)^n) (show (0:ℝ)<d by exact_mod_cast hd) (by exact_mod_cast hdt)
    (by exact_mod_cast m) (by positivity) (by exact_mod_cast h8) d0 d1 top g
  have bad : 2^K*3^n ≤ d := by
    apply binary_gap S w (fun i => a i 0) (fun i => skips K (a i)) hw sw
    · intro i hi
      exact le_trans (top_room n (a i)) (le_trans (le_of_eq (fits i hi)) (Nat.le_add_right _ _))
    · intro i hi h0
      rw [← fits i hi]
      exact skips_zero (a i) h0
    · exact u
    · exact v
    · exact t
  exact he.not_ge bad

#print axioms size_floor
#print axioms top_room
#print axioms skips_zero
#print axioms skip_weight
#print axioms gap_expectation
#print axioms ray_estimates
#print axioms ray_lower

end FWBatch
