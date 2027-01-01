import FWBatchHahn

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 2400000

/-- The alternating perturbation of each retained angular eigenvector
vanishes upon summing over any h hidden positions. -/
theorem hide_shape {l h : ℕ} (n i : ℕ) (hl : l<h) :
    hide h (fun j => (-1:ℝ)^j * shape n l j) i = 0 := by
  have e (j : ℕ) : (-1:ℝ)^j * shape n l j =
      ∑ k ∈ range (l+1), nc n l k * basis k j := by
    rw [shape,mul_sum]
    apply sum_congr rfl
    intro k _
    unfold basis chooseR
    ring
  simp_rw [e]
  rw [hide_finset (range (l+1)) (fun k j => nc n l k * basis k j)]
  apply sum_eq_zero
  intro k hk
  have z := mem_range.mp hk
  rw [hide_scale,hide_kills h k i (by omega),mul_zero]

def trial (n h : ℕ) (j : Fin (n+1)) (i : ℕ) : ℝ :=
  ∑ l ∈ lowDegrees n h,
      normal n j l / Real.sqrt (lengthSq n l.val) * shape n l.val i

theorem trial_eq (n h : ℕ) (i j : Fin (n+1)) :
    trial n h j i.val =
      low (angularSpectrum n) (lowDegrees n h) i j := by
  unfold trial low
  apply sum_congr rfl
  intro l _
  simp only [angularSpectrum,normal]
  ring

theorem hide_trial (n h i : ℕ) (j : Fin (n+1)) :
    hide h (fun t => (-1:ℝ)^t * trial n h j t) i = 0 := by
  let c := fun l => normal n j l / Real.sqrt (lengthSq n l.val)
  have e (t : ℕ) : (-1:ℝ)^t * trial n h j t =
      ∑ l ∈ lowDegrees n h, c l * ((-1:ℝ)^t * shape n l.val t) := by
    rw [trial,mul_sum]
    apply sum_congr rfl
    intro l _
    exact mul_left_comm _ _ _
  simp_rw [e]
  rw [hide_finset (lowDegrees n h)
    (fun l t => c l * ((-1:ℝ)^t * shape n l.val t))]
  apply sum_eq_zero
  intro l hl
  rw [hide_scale,hide_shape n i (mem_filter.mp hl).2,mul_zero]

/-- No spectral assumptions. Any bounded initial profile has exactly
zero alternating marginal after h erasures. The remaining sites obey
a uniform leakage bound from the local row cap alone. -/
theorem angular_profile {n K m s h : ℕ} {ε : ℝ}
    (hk : K≤n) (hh : 0<h) (hm : 2*m≤n) (hs : K+s≤m)
    (he : 0≤ε) (small : K*ε≤1/2)
    (budget : (rowCap n m)^s ≤ ((h:ℝ)*(h+1:ℝ))^s*ε^2)
    (v : Fin K → ℝ) (hv : ∀ j, |v j|≤1) :
    ∃ f : ℕ → ℝ, (∀ j : Fin K, f j.val=v j) ∧
      (∀ i, K ≤ i → i≤n → |f i| ≤ 2*K*ε) ∧
      (∀ i, hide h (fun j => (-1:ℝ)^j * f j) i = 0) := by
  obtain ⟨x,l,r⟩ := angular_interpolant (angularSpectrum n) (fun _ => rfl)
    hk hh hm hs he small budget v hv
  let f := fun i => ∑ j, trial n h (firstSites hk j) i * x j
  have grid (i : Fin (n+1)) : f i.val =
      readColumns (fun u j => low (angularSpectrum n) (lowDegrees n h) u
        (firstSites hk j)) x i := by
    simp only [f,trial_eq,readColumns]
  refine ⟨f,fun j => (grid (firstSites hk j)).trans (l j),?_,?_⟩
  · intro i hi hi'
    have e := grid ⟨i,by omega⟩
    change f i = _ at e
    rw [e]
    exact r _ hi
  · intro i
    have e (t : ℕ) : (-1:ℝ)^t * f t =
        ∑ j, x j * ((-1:ℝ)^t * trial n h (firstSites hk j) t) := by
      unfold f
      rw [mul_sum]
      apply sum_congr rfl
      intro j _
      ring
    simp_rw [e]
    rw [hide_finset univ (fun j t => x j * ((-1:ℝ)^t * trial n h (firstSites hk j) t))]
    apply sum_eq_zero
    intro j _
    rw [hide_scale,hide_trial,mul_zero]

theorem alternating_abs (j : ℕ) : |(-1:ℝ)^j|=1 := by simp

theorem attenuate (η x : ℝ) (h1 : η≤1) (hx : |x|≤1) :
    η ≤ 1+(1-η)*x ∧ 1+(1-η)*x ≤ 2-η := by
  obtain ⟨l,r⟩ := abs_le.mp hx
  have a := mul_le_mul_of_nonneg_left l (sub_nonneg.mpr h1)
  have b := mul_le_mul_of_nonneg_left r (sub_nonneg.mpr h1)
  constructor <;> linarith

/-- Word densities relative to the uniform law. Positions 1 through K-1
have the exact positive floor η. The all-zero word is unchanged. -/
theorem positive_edge {n K m s h : ℕ} {ε η : ℝ}
    (hp : 0<K) (hk : K≤n) (hh : 0<h) (hm : 2*m≤n) (hs : K+s≤m)
    (he : 0≤ε) (small : K*ε≤1/2)
    (budget : (rowCap n m)^s ≤ ((h:ℝ)*(h+1:ℝ))^s*ε^2)
    (h0 : 0<η) (h1 : η≤1) :
    ∃ w : ℕ → ℝ, w 0=1 ∧ (∀ i, 0 < i → i<K → w i=η) ∧
        (∀ i, i≤n → 0 < w i ∧ η≤w i ∧ w i≤2-η) ∧
        (∀ i, K ≤ i → i≤n → |w i-1|≤2*K*ε) ∧
        (∀ i, hide h w i=2^h) := by
  let v := fun j : Fin K => if j.val=0 then (0:ℝ) else -(-1:ℝ)^j.val
  have hv (j : Fin K) : |v j|≤1 := by
    unfold v
    split <;> simp
  obtain ⟨f,l,r,e⟩ := angular_profile hk hh hm hs he small budget v hv
  let w := fun j => 1+(1-η)*((-1:ℝ)^j*f j)
  have a : w 0=1 := by
    have u : f 0=0 := l ⟨0,hp⟩
    simp [w,u]
  have b (i : ℕ) (hi : 0 < i) (hj : i<K) : w i=η := by
    have u : f i = -(-1:ℝ)^i := by simpa [v,hi.ne'] using l ⟨i,hj⟩
    have p : ((-1:ℝ)^i)^2=1 := by rw [← pow_mul,mul_comm,pow_mul]; norm_num
    unfold w
    rw [u,mul_neg,← sq,p]
    ring
  refine ⟨w,a,b,?_,?_,?_⟩
  · intro i hi
    suffices out : η≤w i ∧ w i≤2-η from ⟨h0.trans_le out.1,out⟩
    apply attenuate η _ h1
    rw [abs_mul,alternating_abs,one_mul]
    by_cases j : i<K
    · exact le_trans (le_of_eq (congrArg abs (l ⟨i,j⟩))) (hv _)
    · exact le_trans (r i (by omega) hi) (by linarith)
  · intro i hi hj
    unfold w
    rw [add_sub_cancel_left,abs_mul,abs_mul,alternating_abs,one_mul,
      abs_of_nonneg (sub_nonneg.mpr h1)]
    exact le_trans (mul_le_of_le_one_left (abs_nonneg (f i)) (by linarith)) (r i hi hj)
  · intro i
    unfold w
    rw [hide_add,hide_const,hide_scale,e,mul_zero,add_zero,mul_one]

#print axioms hide_shape
#print axioms trial_eq
#print axioms hide_trial
#print axioms angular_profile
#print axioms alternating_abs
#print axioms attenuate
#print axioms positive_edge

end FWBatch
