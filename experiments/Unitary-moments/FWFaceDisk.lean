import FWFaceMoves

noncomputable section
namespace FWProbe
open Finset
set_option maxHeartbeats 1100000
variable {ι : Type} [Fintype ι] [DecidableEq ι]

def disk (z : ι → V) := ∀ i, sq (z i) ≤ 1

theorem finish (F : Frame ι) (z : ι → V) (hz : disk z) (s : Finset ι) :
    ∃ y : ι → V, disk y ∧ score F z ≤ score F y ∧ ∀ i ∈ s, sq (y i) = 1 := by
  induction s using Finset.induction_on with
  | empty => exact ⟨z,hz,le_rfl,by simp⟩
  | @insert i s hi ih =>
    obtain ⟨x,hx,hg,hf⟩ := ih
    obtain ⟨y,hy,he⟩ := fill_one F x i (1-sq (x i)) (sub_nonneg.mpr (hx i))
    refine ⟨y,?_,hg.trans hy,?_⟩
    · intro k
      rw [he]
      by_cases e : k=i
      · subst k
        simp
      · simpa [e] using hx k
    · intro k hk
      rw [he]
      rcases mem_insert.mp hk with h|h
      · subst k
        simp
      · have he' : k ≠ i := by rintro rfl; exact hi h
        simp [he',hf k h]

theorem disk_bound (F : Frame ι) (K : ℝ)
    (top : ∀ z, (∀ i, sq (z i)=1) → score F z ≤ K)
    (z : ι → V) (hz : disk z) : score F z ≤ K := by
  obtain ⟨y,_,h,hy⟩ := finish F z hz univ
  exact h.trans (top y (fun i => hy i (mem_univ i)))

structure Edge (ι : Type) where
  i : ι
  j : ι
  ne : i ≠ j
  w : ℝ
  pos : 0 ≤ w

def mass : List (Edge ι) → ℝ
  | [] => 0
  | e::t => e.w + mass t

def charge : List (Edge ι) → ι → ℝ
  | [], _ => 0
  | e::t, k => charge t k + if k=e.i ∨ k=e.j then e.w else 0

omit [Fintype ι] in
theorem charge_nn (E : List (Edge ι)) (k : ι) : 0 ≤ charge E k := by
  induction E with
  | nil => exact le_rfl
  | cons e t ih =>
    rw [charge]
    exact add_nonneg ih (by split; exact e.pos; exact le_rfl)

def residual (z : ι → V) (E : List (Edge ι)) (i : ι) :=
  max 0 (sq (z i)+charge E i-1)

def total (z : ι → V) (E : List (Edge ι)) := ∑ i, residual z E i

theorem full_drop {p q r w u : ℝ} (h : 0 ≤ r) (h₁ : u ≤ w) (h₂ : p+u=1)
    (h₃ : q=p+u) : max 0 (p+(r+w)-1) = max 0 (q+r-1) + (w-u) := by
  rw [max_eq_right (by linarith : 0 ≤ p+(r+w)-1),max_eq_right (by linarith : 0 ≤ q+r-1)]
  ring_nf
  linarith

theorem edge_step (F : Frame ι) (z : ι → V) (hz : disk z)
    (e : Edge ι) (t : List (Edge ι)) :
    ∃ y : ι → V, disk y ∧
      score F z + 2*e.w + 2*total y t ≤ score F y + 2*total z (e::t) := by
  let u := min e.w (min (1-sq (z e.i)) (1-sq (z e.j)))
  have hu : 0 ≤ u := le_min e.pos
    (le_min (sub_nonneg.mpr (hz e.i)) (sub_nonneg.mpr (hz e.j)))
  have hw : u ≤ e.w := min_le_left _ _
  have hu₁ : u ≤ 1-sq (z e.i) := (min_le_right _ _).trans (min_le_left _ _)
  have hu₂ : u ≤ 1-sq (z e.j) := (min_le_right _ _).trans (min_le_right _ _)
  obtain ⟨y,hy,he⟩ := fill_pair F z e.i e.j e.ne u hu
  have hsmall (k : ι) : residual y t k ≤ residual z (e::t) k := by
    unfold residual
    apply max_le_max le_rfl
    rw [he,charge]
    by_cases h : k=e.i ∨ k=e.j <;> simp only [h,ite_true,ite_false] <;> linarith
  have htotal : total y t + (e.w-u) ≤ total z (e::t) := by
    rcases eq_or_lt_of_le hw with h|h
    · rw [h,sub_self,add_zero]
      exact sum_le_sum (fun i _ => hsmall i)
    have hf : ∃ k, (k=e.i ∨ k=e.j) ∧ sq (z k)+u=1 := by
      have hc : u = min (1-sq (z e.i)) (1-sq (z e.j)) := by
        dsimp [u] at h ⊢
        exact min_eq_right (by by_contra! hn; rw [min_eq_left hn.le] at h; exact lt_irrefl _ h)
      rcases le_total (1-sq (z e.i)) (1-sq (z e.j)) with hj|hj
      · rw [min_eq_left hj] at hc
        exact ⟨e.i,Or.inl rfl,by linarith⟩
      · rw [min_eq_right hj] at hc
        exact ⟨e.j,Or.inr rfl,by linarith⟩
    obtain ⟨k,hk,hs⟩ := hf
    have ha : residual z (e::t) k = residual y t k + (e.w-u) := by
      unfold residual
      rw [charge,if_pos hk]
      exact full_drop (charge_nn t k) hw hs (by rw [he,if_pos hk])
    unfold total
    rw [← add_sum_erase univ _ (mem_univ k),← add_sum_erase univ (residual z (e::t)) (mem_univ k),ha]
    have ho := sum_le_sum (s := univ.erase k) (fun i _ => hsmall i)
    linarith
  refine ⟨y,?_,by linarith⟩
  intro k
  rw [he]
  split
  · next hk =>
    rcases hk with hk|hk <;> rw [hk] <;> linarith
  · exact (add_zero _).le.trans (hz k)

theorem disk_round (F : Frame ι) (K : ℝ)
    (top : ∀ z, (∀ i, sq (z i)=1) → score F z ≤ K)
    (z : ι → V) (hz : disk z) (E : List (Edge ι)) :
    score F z + 2*mass E ≤ K + 2*total z E := by
  induction E generalizing z with
  | nil =>
    have h := disk_bound F K top z hz
    have hg : 0 ≤ total z [] := sum_nonneg (fun _ _ => le_max_left _ _)
    rw [mass]
    linarith
  | cons e t ih =>
    obtain ⟨y,hy,he⟩ := edge_step F z hz e t
    have ht := ih y hy
    rw [mass]
    linarith

/-- Each edge pays for two squared lengths. -/
theorem sum_charge (E : List (Edge ι)) : ∑ i, charge E i = 2*mass E := by
  induction E with
  | nil => simp [charge,mass]
  | cons e t ih =>
    have h (k : ι) : (if k=e.i ∨ k=e.j then e.w else 0) =
        (if k=e.i then e.w else 0) + (if k=e.j then e.w else 0) := by
      by_cases eq : k=e.i
      · subst k
        simp [e.ne]
      · simp [eq]
    simp only [charge,h,mass,sum_add_distrib,Fintype.sum_ite_eq',ih]
    ring

/-- Use the leakage of the remaining columns to cover any overfilled vertices. -/
theorem apply_disk (F : Frame ι) (K : ℝ)
    (top : ∀ z, (∀ i, sq (z i)=1) → score F z ≤ K)
    (z : ι → V) (hz : disk z) (E : List (Edge ι))
    (u : ι → ℝ) (hu : ∀ k, 0 ≤ u k)
    (hc : ∀ k, charge E k ≤ 1-sq (z k) + u k) :
    score F z + ∑ i, charge E i ≤ K + 2*∑ i, u i := by
  have hh : total z E ≤ ∑ i, u i := by
    apply Finset.sum_le_sum
    intro k _
    exact max_le (hu k) (by linarith [hc k])
  rw [sum_charge]
  linarith [disk_round F K top z hz E]

/-- Diagonal scores p and q on the selected column and on the other columns.
    Off-diagonal sectors contribute at most the total transition mass.
    The unused positive terms are retained to record stability. -/
theorem with_penalty (F : Frame ι) (K : ℝ)
    (top : ∀ z, (∀ i, sq (z i)=1) → score F z ≤ K)
    (z : ι → V) (hz : disk z) (E : List (Edge ι))
    (u : ι → ℝ) (hu : ∀ k, 0 ≤ u k)
    (hc : ∀ k, charge E k ≤ 1-sq (z k) + u k)
    (p q r extra beta M : ℝ)
    (hp : p ≤ score F z - beta*extra)
    (hq : q ≤ beta*(M-∑ i, u i))
    (hr : r ≤ ∑ i, charge E i) :
    p+q+r + beta*extra + (beta-2)*(∑ i, u i) ≤ K + beta*M := by
  have h := apply_disk F K top z hz E u hu hc
  linarith

theorem six_bound (F : Frame ι)
    (top : ∀ z, (∀ i, sq (z i)=1) → score F z ≤ 12)
    (z : ι → V) (hz : disk z) (E : List (Edge ι))
    (u : ι → ℝ) (hu : ∀ k, 0 ≤ u k)
    (hc : ∀ k, charge E k ≤ 1-sq (z k) + u k)
    (p q r extra d : ℝ) (he : 0 ≤ extra)
    (hp : p ≤ score F z - Real.sqrt 5*extra)
    (hq : q ≤ Real.sqrt 5*(6*(d-1)-∑ i, u i))
    (hr : r ≤ ∑ i, charge E i) :
    p+q+r ≤ 12 + 6*Real.sqrt 5*(d-1) := by
  have h := with_penalty F 12 top z hz E u hu hc p q r extra
    (Real.sqrt 5) (6*(d-1)) hp hq hr
  have hs : 2 ≤ Real.sqrt 5 := by
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5),Real.sqrt_nonneg 5]
  have hn : 0 ≤ ∑ i, u i := sum_nonneg (fun i _ => hu i)
  linarith [mul_nonneg (sub_nonneg.mpr hs) hn,mul_nonneg (Real.sqrt_nonneg 5) he]

#print axioms finish
#print axioms disk_bound
#print axioms charge_nn
#print axioms full_drop
#print axioms edge_step
#print axioms disk_round
#print axioms sum_charge
#print axioms apply_disk
#print axioms with_penalty
#print axioms six_bound

end FWProbe
