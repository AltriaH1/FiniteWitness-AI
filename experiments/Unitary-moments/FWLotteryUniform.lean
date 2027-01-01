import FWLotteryTop

noncomputable section
namespace FWLottery
open Finset
set_option maxHeartbeats 1200000

variable {S T : Finset ℕ} {f : ℕ → ℝ} {d D m a b g n l : ℕ} {v B : ℝ}

theorem cost_chain (cap : Cap S f (width D m) B) (hD : 2≤D)
    (hl : ∀ a ∈ S, Large D a) (hm : m ∈ S)
    (aa : a ∈ S) (bb : b ∈ S.erase a)
    (fa : ∀ i ∈ S, f i≤f a) (fb : ∀ i ∈ S.erase a, f i≤f b)
    (k : 3≤S.card) (hg : 1<Nat.gcd a b) :
    ∑ i ∈ S, f i ≤ S.card * B := by
  let g := Nat.gcd a b
  let d := width D m
  have hb := (mem_erase.mp bb).2
  have ab := (mem_erase.mp bb).1.symm
  have hd := width_est hD (hl m hm)
  have ag : 2*g ≤ a := split_modulus (hl a aa) (hl b hb) ab
  have sm : 2*g≤D := ag.trans (hl a aa).2
  let R := (S.erase a).erase b
  have rs : R ⊆ S := (erase_subset _ _).trans (erase_subset _ _)
  have dv : ∀ i ∈ S, i ∉ R → g ∣ i := by
    intro i h hi
    by_cases t : i=b
    · subst i
      exact Nat.gcd_dvd_right _ _
    by_cases u : i=a
    · subst i
      exact Nat.gcd_dvd_left _ _
    exact False.elim (hi (mem_erase.mpr ⟨t,mem_erase.mpr ⟨u,h⟩⟩))
  obtain ⟨l,v,ac,le,me,cst⟩ := tail hl hm hd.2.2.2 hd.1 rs (by omega : 0<g) sm dv
    (fun i h => fb i (mem_erase.mp h).2)
  have p : 0<a := by have := hl a aa; unfold Large at this; omega
  have d3 : 3*D*D ≤ 4*d :=
    width_three (small_coprime (hl a aa) (hl b hb) ab hg) (hl m hm)
  have ld : l≤d := by
    have t : D*(g-1) ≤ D*g := Nat.mul_le_mul_left D (by omega)
    nlinarith [Nat.mul_le_mul_left D sm]
  obtain ⟨n,hn,mod⟩ := add_step (b:=b) p ld me
  have len := chain_length le hn hg ag (hl a aa).2 (hl b hb).2
  have ld' : l+b*n≤d := by nlinarith
  obtain ⟨w,aw,bw⟩ := add_cost (erase_subset a S) bb (fa b hb) ac cst (tail_share d3 len k aa)
  exact cost_cap cap hd.2.2.1 aa aw ld' mod bw

theorem pair_average (aa : a ∈ S) (hm : m ∈ S) (ne : a≠m)
    (pair : f a + f m ≤ 2*B) (rem : ∀ i ∈ S.erase a, f i≤B) :
    ∑ i ∈ S, f i ≤ S.card * B := by
  have me := mem_erase.mpr ⟨Ne.symm ne,hm⟩
  have aux : ∑ i ∈ (S.erase a).erase m, f i ≤ ((S.erase a).erase m).card*B := by
    simpa using sum_le_sum (s:=(S.erase a).erase m)
      (fun i h => rem i (mem_erase.mp h).2)
  have e : ((S.erase a).erase m).card+1+1=S.card := by
    rw [card_erase_add_one me,card_erase_add_one aa]
  rw [← add_sum_erase _ _ aa, ← add_sum_erase _ _ me, ← e]
  push_cast
  linarith

theorem uniform_limit (cap : Cap S f (width D m) B) (hD : 2≤D)
    (hl : ∀ a ∈ S, Large D a) (hm : m ∈ S) :
    ∑ i ∈ S, f i ≤ S.card * B := by
  obtain ⟨a,aa,fa⟩ := exists_max_image S f ⟨_,hm⟩
  have hd := width_est hD (hl m hm)
  have mB := cap.pure hd.2.2.1 hm hd.2.2.2
  by_cases ne : a=m
  · subst a
    simpa using sum_le_sum (s:=S) (fun i hi => (fa i hi).trans mB)
  have hm' : m ∈ S.erase a := mem_erase.mpr ⟨Ne.symm ne,hm⟩
  obtain ⟨b,bb,fb⟩ := exists_max_image (S.erase a) f ⟨_,hm'⟩
  have ap : 0<a := by have := (hl a aa).1; omega
  have fit : a≤width D m/m := by
    have mp : 0<m := by have := (hl m hm).1; omega
    rw [Nat.le_div_iff_mul_le mp]
    rw [mul_comm a m]
    exact Nat.mul_le_mul_left m (width_divisor hD (hl m hm) (hl a aa) ne)
  have pair := cap.pair hd.2.2.1 hm aa ap fit hd.2.2.2 (fa m hm)
  by_cases bm : b=m
  · subst b
    exact pair_average aa hm ne pair fun i h => (fb i h).trans mB
  have hb := (mem_erase.mp bb).2
  have ab := (mem_erase.mp bb).1.symm
  have gp : 0<Nat.gcd a b := Nat.gcd_pos_of_pos_left _ ap
  by_cases big : 1<Nat.gcd a b
  · have t : 0<((S.erase a).erase b).card :=
      card_pos.mpr ⟨m,mem_erase.mpr ⟨Ne.symm bm,hm'⟩⟩
    have e1 := card_erase_add_one bb
    have e2 := card_erase_add_one aa
    exact cost_chain cap hD hl hm aa bb fa fb (by omega) big
  have cop : Nat.Coprime a b := by change Nat.gcd a b = 1; omega
  have bB := cap.coprime hd.2.2.1 aa hb ap cop
    ((pair_product (hl a aa) (hl b hb) ab).trans hd.1) (fa b hb)
  exact pair_average aa hm ne pair fun i h => (fb i h).trans bB

#print axioms cost_chain
#print axioms pair_average
#print axioms uniform_limit

end FWLottery
