import FWBatchSpectrum

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 2400000

/-- The matrix of the angular momentum double commutator on diagonals. -/
def east (n : ℕ) (i : Fin (n+1)) : ℝ := (i.val+1:ℝ)*(n-i.val:ℝ)
def west (n : ℕ) (i : Fin (n+1)) : ℝ := (i.val:ℝ)*(n+1-i.val:ℝ)

def angular (n : ℕ) (i j : Fin (n+1)) : ℝ :=
  (if i=j then east n i+west n i else 0) -
  (if j.val=i.val+1 then east n i else 0) -
  (if j.val+1=i.val then west n i else 0)

theorem one_entry {ι : Type} [Fintype ι] (f : ι → ℕ) (hf : Function.Injective f)
    (m : ℕ) (a : ℝ) (ha : 0≤a) :
    ∑ j, (if f j=m then a else 0) ≤ a := by
  classical
  by_cases h : ∃ j, f j=m
  · obtain ⟨j,rfl⟩ := h
    have c (i : ι) : (if f i=f j then a else 0) = if i=j then a else 0 := by
      by_cases e : i=j
      · simp [e]
      · simp [hf.ne e,e]
    simp_rw [c]
    simp
  · push_neg at h
    simpa [h] using ha

theorem angular_band (n : ℕ) (i j : Fin (n+1)) (h : angular n i j ≠ 0) :
    j.val ≤ i.val+1 := by
  by_contra! he
  have x : i≠j := by
    intro u
    rw [u] at he
    omega
  simp [angular,x,show j.val≠i.val+1 by omega,show j.val+1≠i.val by omega] at h

def rowCap (n m : ℕ) : ℝ := 4*m*(n-m:ℝ)+2*n

theorem angular_sum {n m : ℕ} (hm : 2*m≤n) (i : Fin (n+1)) (hi : i.val<m) :
    ∑ j, |angular n i j| ≤ rowCap n m := by
  have z : (i.val:ℝ) ≤ n := by exact_mod_cast (show i.val≤n by omega)
  have e : 0≤east n i := mul_nonneg (by positivity) (by linarith)
  have w : 0≤west n i := mul_nonneg (by positivity) (by linarith)
  have h (j : Fin (n+1)) : |angular n i j| ≤
      (if i=j then east n i+west n i else 0) +
      (if j.val=i.val+1 then east n i else 0) +
      (if j.val+1=i.val then west n i else 0) := by
    unfold angular
    split_ifs <;> rw [abs_le] <;> constructor <;> linarith
  apply le_trans (sum_le_sum (s:=univ) (fun j _ => h j))
  rw [sum_add_distrib,sum_add_distrib]
  have e1 := one_entry (fun j : Fin (n+1) => j.val)
    (fun _ _ a => Fin.ext a) (i.val+1) _ e
  have w1 := one_entry (fun j : Fin (n+1) => j.val+1)
    (fun _ _ a => Fin.ext (Nat.add_right_cancel a)) i.val _ w
  have diag : ∑ j, (if i=j then east n i+west n i else 0) = east n i+west n i := by simp
  rw [diag]
  have a : (i.val:ℝ)≤m := by exact_mod_cast hi.le
  have b : (2:ℝ)*m≤n := by exact_mod_cast hm
  have l := mul_nonneg (sub_nonneg.mpr a) (show 0≤(n:ℝ)-m-i.val by linarith)
  apply le_trans (add_le_add (add_le_add le_rfl e1) w1)
  unfold east west rowCap
  nlinarith only [l]

def firstSites {n K : ℕ} (hk : K≤n) (j : Fin K) : Fin (n+1) :=
  ⟨j.val,by omega⟩

def lowDegrees (n h : ℕ) : Finset (Fin (n+1)) := univ.filter (fun i => i.val<h)

/-- The signed edge interpolant for the concrete spin operator. The
orthonormal eigenbasis and its eigenvalues enter as explicit hypotheses. -/
theorem angular_interpolant {n K m s h : ℕ} {ε : ℝ}
    (V : Spectrum (angular n))
    (eigs : ∀ j, V.eigen j=(j.val:ℝ)*(j.val+1:ℝ))
    (hk : K≤n) (hh : 0<h) (hm : 2*m≤n) (hs : K+s≤m)
    (he : 0≤ε) (small : K*ε≤1/2)
    (budget : (rowCap n m)^s ≤ ((h:ℝ)*(h+1:ℝ))^s*ε^2)
    (v : Fin K → ℝ) (hv : ∀ j, |v j|≤1) :
    ∃ x : Fin K → ℝ,
      (∀ j, readColumns (fun i l => low V (lowDegrees n h) i (firstSites hk l))
        x (firstSites hk j)=v j) ∧
      ∀ i : Fin (n+1), K ≤ i.val →
        |readColumns (fun u l => low V (lowDegrees n h) u (firstSites hk l)) x i| ≤
          2*K*ε := by
  have inj : Function.Injective (firstSites hk) :=
    by
      intro a b e
      have u := congrArg (fun z : Fin (n+1) => z.val) e
      exact Fin.ext u
  have bound : 0≤rowCap n m := by
    have d : 0≤(n:ℝ)-m := sub_nonneg.mpr (by exact_mod_cast (show m≤n by omega))
    unfold rowCap
    positivity
  have outside (j : Fin (n+1)) (x : j∉lowDegrees n h) :
      (h:ℝ)*(h+1:ℝ) ≤ V.eigen j := by
    simp [lowDegrees] at x
    rw [eigs]
    have z : (h:ℝ) ≤ j.val := by exact_mod_cast x
    exact mul_le_mul z (by linarith) (by positivity) (by positivity)
  have d (j : Fin K) : (firstSites hk j).val+s≤m := by
    change j.val+s≤m
    omega
  have f := spectral_interpolation V (firstSites hk) inj (lowDegrees n h)
    Fin.val bound (by positivity) he (angular_band n) (angular_sum hm) outside d budget
    (by simpa using small) v hv
  obtain ⟨x,p,q⟩ := f
  refine ⟨x,p,?_⟩
  intro i hi
  have hne (j : Fin K) : i≠firstSites hk j := by
    intro e
    rw [e] at hi
    change K≤j.val at hi
    omega
  simpa using q i hne

#print axioms one_entry
#print axioms angular_band
#print axioms angular_sum
#print axioms angular_interpolant

end FWBatch
