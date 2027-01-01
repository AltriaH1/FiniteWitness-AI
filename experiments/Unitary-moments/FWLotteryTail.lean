import FWLotteryCosts

noncomputable section
namespace FWLottery
open Finset
set_option maxHeartbeats 1200000

variable {S T : Finset ℕ} {f : ℕ → ℝ} {d D m a b g n l : ℕ} {v c : ℝ}

/-- Choose a count of b in order to make the total length l agree with d modulo g. -/
theorem add_step (pos : 0<g) (hlt : l≤d)
    (hd : l ≡ d [MOD Nat.gcd g b]) :
    ∃ n : ℕ, (n+1)*Nat.gcd g b≤g ∧ l+b*n ≡ d [MOD g] := by
  obtain ⟨n,h,nm⟩ := gcd_step pos ((Nat.modEq_iff_dvd' hlt).mp hd)
  have u := (Nat.ModEq.refl l).add nm
  rw [Nat.add_sub_of_le hlt] at u
  exact ⟨n,h,u⟩

theorem split_sum (h : b ∈ T) (f : ℕ → ℝ) (c : ℝ) :
    ∑ a ∈ T, (c-f a) =
      ∑ a ∈ T.erase b, (f b-f a) + T.card*(c-f b) := by
  calc
    _ = ∑ a ∈ T, ((f b-f a)+(c-f b)) := by
        apply Finset.sum_congr rfl
        intro a _
        ring
    _ = _ := by
      rw [sum_add_distrib, ← add_sum_erase _ _ h]
      simp [mul_sub]

theorem add_cost (ts : T ⊆ S) (hb : b ∈ T) (hfb : f b ≤ c)
    (ac : Ach S f l v)
    (h1 : (S.card:ℝ)*(f b*l - v) ≤ d * ∑ i ∈ T.erase b, (f b-f i))
    (h2 : S.card*(l+b*n) ≤ T.card*d) :
    ∃ v : ℝ, Ach S f (l+b*n) v ∧
      (S.card:ℝ)*(c*(↑(l+b*n):ℝ) - v) ≤ d * ∑ i ∈ T, (c-f i) := by
  refine ⟨_,ac.add (single_ach (ts hb) f n),?_⟩
  have k : (S.card:ℝ)*(↑(l+b*n):ℝ) ≤ (T.card:ℝ)*d := by exact_mod_cast h2
  rw [split_sum hb]
  have w := mul_le_mul_of_nonneg_right k (sub_nonneg.mpr hfb)
  push_cast at *
  linarith

theorem tail (hl : ∀ a ∈ S, Large D a)
    (hm : m ∈ S) (hd : m ∣ d) (hD : (D-1)*(D-1)≤d)
    (ts : T ⊆ S) (pos : 0<g) (small : 2*g≤D)
    (div : ∀ a ∈ S, a ∉ T → g ∣ a)
    (hf : ∀ a ∈ T, f a ≤ c) :
    ∃ l : ℕ, ∃ v : ℝ, Ach S f l v ∧ l ≤ D*(g-1) ∧ l ≡ d [MOD g] ∧
       (S.card:ℝ)*(c*l - v) ≤ d * ∑ i ∈ T, (c-f i) := by
  induction T using Finset.strongInductionOn generalizing g c with
  | _ T ih =>
    by_cases h : g ∣ d
    · refine ⟨0,0,empty_ach _ _,Nat.zero_le _,(Nat.modEq_zero_iff_dvd.mpr h).symm,?_⟩
      have : 0 ≤ ∑ i ∈ T, (c-f i) := sum_nonneg fun a ha => sub_nonneg.mpr (hf a ha)
      simpa using (mul_nonneg (Nat.cast_nonneg (α:=ℝ) d) this)
    have tm : m ∈ T := by
      by_contra k
      exact h (dvd_trans (div m hm k) hd)
    obtain ⟨b,hb,fb⟩ := exists_max_image T f ⟨_,tm⟩
    let j := Nat.gcd g b
    have jg : j∣g := Nat.gcd_dvd_left _ _
    have jle : j≤g := Nat.le_of_dvd pos jg
    have jp : 0<j := Nat.gcd_pos_of_pos_left b pos
    have div' : ∀ a ∈ S, a ∉ T.erase b → j ∣ a := by
      intro a ha ht
      by_cases ab : a=b
      · subst a
        exact Nat.gcd_dvd_right _ _
      · exact dvd_trans jg (div a ha (fun hm => ht (mem_erase.mpr ⟨ab,hm⟩)))
    obtain ⟨l,v,ac,le,me,cst⟩ := ih (T.erase b) (erase_ssubset hb) (g:=j) (c:=f b)
      (Subset.trans (erase_subset b T) ts) jp (by omega) div'
      (fun a h => fb a (mem_erase.mp h).2)
    have ld : l≤d := by
      apply le_trans le
      apply le_trans _ hD
      have e : D-1+1=D := by omega
      nlinarith [Nat.mul_le_mul_left D (show j-1+2≤D by omega)]
    obtain ⟨n,hn,mod⟩ := add_step (b:=b) pos ld me
    have len : l+b*n ≤ D*(g-1) := by
      have bD := (hl b (ts hb)).2
      have step : j-1+n≤g-1 := by
        change (n+1)*j≤g at hn
        nlinarith [show j-1+1=j by omega,show g-1+1=g by omega]
      nlinarith [Nat.mul_le_mul_left D step, Nat.mul_le_mul_right n bD]
    have bound := (Nat.mul_le_mul_left S.card len).trans (bound_tail pos small hD ts tm hl div)
    obtain ⟨w,aw,bw⟩ := add_cost ts hb (hf b hb) ac cst bound
    exact ⟨_,w,aw,len,mod,bw⟩

#print axioms add_step
#print axioms split_sum
#print axioms add_cost
#print axioms tail

end FWLottery
