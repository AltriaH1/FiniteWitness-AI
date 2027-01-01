import FWBatchPacking
import FWBatchProfile
import Mathlib.Data.Nat.Choose.Sum

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 2100000

theorem hide_more (k h : ℕ) (f : ℕ → ℝ) : hide (k+h) f = hide k (hide h f) := by
  induction h generalizing f with
  | zero => rfl
  | succ h ih =>
    rw [Nat.add_succ,hide,ih,hide]

theorem binomial_mass (n : ℕ) (w : ℕ → ℝ) :
    ∑ j ∈ range (n+1), (n.choose j:ℝ)*w j = hide n w 0 := by
  induction n generalizing w with
  | zero => simp [hide]
  | succ n ih =>
    rw [hide,← ih]
    simp only [mul_add,sum_add_distrib]
    exact Finset.sum_choose_succ_mul (fun j _ => w j) n

theorem word_mass_bound {n h : ℕ} (hn : h≤n) (w : ℕ → ℝ)
    (hw : ∀ i, hide h w i=2^h) :
    (∑ j ∈ range (n+1), (n.choose j:ℝ)*w j) = 2^n := by
  rw [binomial_mass]
  have eq := hide_more (n-h) h w
  rw [Nat.sub_add_cancel hn] at eq
  rw [eq,show hide h w=fun _ => 2^h from funext hw,hide_const,
    ← pow_add,Nat.sub_add_cancel hn]

/-- A finite distribution over integer allocations with prescribed mean
fractions. The probabilities per word are w(j)/2^n for j ones. -/
structure FitsLaw (n d : ℕ) (w : ℕ → ℝ) where
  len : ℕ
  prob : Fin len → ℝ
  count : Fin len → ℕ → ℕ
  nonneg : ∀ i, 0≤prob i
  mass : ∑ i, prob i=1
  fits : ∀ i, weight n (count i)=d
  mean : ∀ j, j≤n →
    (∑ i, prob i * ((count i j:ℝ) * size n j)) * 2^n =
        d * (n.choose j:ℝ) * w j

theorem hidden_cost {n K d : ℕ} {w : ℕ → ℝ}
    (hk : K<n) (hd : 0<d) (top : w 0=1)
    (gap : ∀ j, 0<j → j<K → w j=1/8^n) (P : FitsLaw n d w) :
    2^K*3^n ≤ d := by
  apply ray_lower univ P.prob P.count (δ:=1) hk hd (by norm_num) le_rfl
    (fun i _ => P.nonneg i) P.mass (fun i _ => P.fits i)
  · rw [topMean,sum_mul]
    simpa [size,top,mul_assoc] using P.mean 0 (Nat.zero_le _)
  · let I := (range K).erase 0
    have sub : I⊆range (n+1) := by
      intro j hj
      have z := mem_range.mp (mem_erase.mp hj).2
      exact mem_range.mpr (by omega)
    have cap : ∑ j ∈ I, (n.choose j:ℝ) ≤ 2^n := by
      have g := sum_le_sum_of_subset_of_nonneg (f:=fun j => (n.choose j:ℝ))
        sub (fun _ _ _ => by positivity)
      apply le_trans g
      change ∑ i ∈ range (n+1), (n.choose i:ℝ) ≤ 2^n
      exact le_of_eq (by exact_mod_cast Nat.sum_range_choose n)
    apply le_of_mul_le_mul_right _ (by positivity : (0:ℝ)<2^n)
    simp only [mul_sum]
    rw [sum_comm,mul_right_comm,sum_mul,sum_mul]
    calc
      _ = ∑ j ∈ I, (d:ℝ)*(n.choose j:ℝ) := by
        apply sum_congr rfl
        intro j hj
        have a := (mem_erase.mp hj).1
        have b := mem_range.mp (mem_erase.mp hj).2
        rw [P.mean j (by omega),gap j (by omega) b]
        field_simp
      _ ≤ _ := by
        rw [← mul_sum,mul_one]
        exact mul_le_mul_of_nonneg_left cap (by positivity)

/-- Finite quantitative lower bound in the abstract packing experiment.
Only numerical inequalities remain as hypotheses. -/
theorem spin_to_cost {n K m s h : ℕ} {ε : ℝ}
    (hp : 0<K) (hk : K<n) (hh : 0<h) (hn : h≤n)
    (hm : 2*m≤n) (hs : K+s≤m)
    (he : 0≤ε) (small : K*ε≤1/2)
    (budget : (rowCap n m)^s ≤ ((h:ℝ)*(h+1:ℝ))^s*ε^2) :
    ∃ w : ℕ → ℝ, (∑ j ∈ range (n+1), (n.choose j:ℝ)*w j) = 2^n ∧
      (∀ i, i≤n → 0 < w i) ∧ (∀ i, hide h w i = 2^h) ∧
      w 0=1 ∧ (∀ i, 0 < i → i<K → w i=1/8^n) ∧
      (∀ i, K ≤ i → i≤n → |w i-1|≤2*K*ε) ∧
      (∀ d, 0<d → FitsLaw n d w → 2^K*3^n ≤ d) := by
  have unit : (1:ℝ)≤8^n := one_le_pow₀ (by norm_num)
  obtain ⟨w,top,gap,pos,r,e⟩ := positive_edge (η:=1/8^n) hp hk.le hh hm hs
    he small budget (by positivity) ((div_le_iff₀ (by positivity)).mpr (by simpa using unit))
  exact ⟨w,word_mass_bound hn w e,fun i hi => (pos i hi).1,e,top,gap,r,
    fun _ hd => hidden_cost hk hd top gap⟩

theorem half_batch_4096 :
    ∃ w : ℕ → ℝ,
      (∀ i, i≤4096 → 0 < w i) ∧ (∀ i, hide 2048 w i=2^2048) ∧ w 0=1 ∧
      (∀ d, 0<d → FitsLaw 4096 d w → 2^128*3^4096 ≤ d) := by
  obtain ⟨w,_,p,e,t,_,_,u⟩ :=
    spin_to_cost (n:=4096) (h:=2048) (K:=128) (m:=190) (s:=62) (ε:=1/256)
      (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
      (by norm_num) (by norm_num) (by norm_num [rowCap])
  exact ⟨w,p,e,t,u⟩

#print axioms hide_more
#print axioms binomial_mass
#print axioms word_mass_bound
#print axioms hidden_cost
#print axioms spin_to_cost
#print axioms half_batch_4096

end FWBatch
