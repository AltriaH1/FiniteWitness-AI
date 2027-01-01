import FWBatchProjection

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 2000000
variable {ι : Type} [Fintype ι]

def action (A : ι → ι → ℝ) (x : ι → ℝ) (i : ι) := ∑ j, A i j*x j

def walk (A : ι → ι → ℝ) (x : ι → ℝ) : ℕ → ι → ℝ
  | 0 => x
  | s+1 => action A (walk A x s)

/-- A local bound controls a power on entries that cannot reach outside
the region. No matrix norm of the remote part enters. -/
theorem walk_bound (A : ι → ι → ℝ) (height : ι → ℕ)
    {R : ℝ} (hr : 0≤R) {m : ℕ}
    (band : ∀ i j, A i j ≠ 0 → height j ≤ height i+1)
    (rows : ∀ i, height i<m → ∑ j, |A i j| ≤ R)
    (x : ι → ℝ) (hx : ∀ j, |x j|≤1) (s : ℕ) (i : ι) (reach : height i+s≤m) :
    |walk A x s i| ≤ R^s := by
  induction s generalizing i with
  | zero => simpa [walk] using hx i
  | succ s ih =>
    rw [walk, action]
    calc
      _ ≤ ∑ j, |A i j * walk A x s j| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ j, |A i j| * R^s := by
        apply sum_le_sum
        intro j _
        by_cases e : A i j = 0
        · simp [e]
        · have step := band i j e
          rw [abs_mul]
          exact mul_le_mul_of_nonneg_left (ih j (by omega)) (abs_nonneg _)
      _ ≤ R^(s+1) := by
        rw [← sum_mul,pow_succ']
        exact mul_le_mul_of_nonneg_right (rows i (by omega)) (by positivity)

variable [DecidableEq ι]

def point (i j : ι) : ℝ := if j=i then 1 else 0

structure Spectrum (A : ι → ι → ℝ) where
  eigen : ι → ℝ
  val : ι → ι → ℝ
  pos : ∀ l, 0 ≤ eigen l
  row : ∀ i j, ∑ l, val j l * val i l = point i j
  col : ∀ k l, ∑ j, val j k * val j l = point k l
  apply : ∀ i l, ∑ j, A i j * val j l = eigen l * val i l

variable {A : ι → ι → ℝ} (V : Spectrum A)

theorem eigenwalk (s : ℕ) (i j : ι) :
    walk A (point i) s j = ∑ l, (V.eigen l)^s * V.val i l * V.val j l := by
  induction s generalizing j with
  | zero =>
    simp only [walk,pow_zero,one_mul]
    rw [← V.row i j]
    apply sum_congr rfl
    intro _ _
    exact mul_comm _ _
  | succ s ih =>
    rw [walk,action]
    simp_rw [ih,mul_sum]
    rw [sum_comm]
    apply sum_congr rfl
    intro l _
    calc
      _ = (V.eigen l)^s * V.val i l * ∑ t, A j t * V.val t l := by
        rw [mul_sum]
        apply sum_congr rfl
        intro t _
        ring
      _ = _ := by rw [V.apply,pow_succ]; ring

def low (T : Finset ι) (i j : ι) := ∑ l ∈ T, V.val i l * V.val j l

theorem low_sq (T : Finset ι) (j : ι) :
    ∑ i, (low V T i j)^2 = low V T j j := by
  have coef (l : ι) (hl : l ∈ T) :
      ∑ i, V.val i l * low V T i j = V.val j l := by
    simp only [low,mul_sum,← mul_assoc]
    rw [sum_comm]
    simp_rw [← sum_mul,V.col]
    simp [point,ite_mul,hl]
  calc
    _ = ∑ i, ∑ l ∈ T, V.val j l * (V.val i l * low V T i j) := by
      apply sum_congr rfl
      intro i _
      rw [sq]
      conv_lhs => lhs; unfold low
      rw [sum_mul]
      apply sum_congr rfl
      intro l _
      ring
    _ = low V T j j := by
      rw [sum_comm]
      apply sum_congr rfl
      intro l hl
      rw [← mul_sum,coef l hl]

theorem spectral_tail (T : Finset ι) {L : ℝ} (hl : 0≤L)
    (outside : ∀ l, l ∉ T → L≤V.eigen l) (s : ℕ) (j : ι) :
    L^s * (1-low V T j j) ≤ walk A (point j) s j := by
  classical
  have em : ∑ l ∈ Tᶜ, V.val j l * V.val j l = 1-low V T j j := by
    apply eq_sub_iff_add_eq.mpr
    rw [add_comm, low, sum_add_sum_compl, V.row, point,if_pos rfl]
  rw [← em,mul_sum,eigenwalk V]
  calc
    _ ≤ ∑ l ∈ Tᶜ, (V.eigen l)^s * V.val j l * V.val j l := by
      apply sum_le_sum
      intro l hv
      rw [mul_assoc ((V.eigen l)^s)]
      exact mul_le_mul_of_nonneg_right
        (pow_le_pow_left₀ hl (outside l (mem_compl.mp hv)) s) (mul_self_nonneg _)
    _ ≤ _ := by
      apply sum_le_sum_of_subset_of_nonneg (subset_univ _)
      intro i _ _
      rw [mul_assoc]
      exact mul_nonneg (pow_nonneg (V.pos i) _) (mul_self_nonneg _)

/-- From local row sums and an orthogonal eigenbasis to exact interpolation
in the low eigenspace, with a uniform bound outside the selected set. -/
theorem spectral_interpolation {σ : Type} [Fintype σ] (r : σ → ι)
    (inj : Function.Injective r) (T : Finset ι) (height : ι → ℕ)
    {m s : ℕ} {R L ε : ℝ} (hr : 0≤R) (hl : 0<L) (he : 0≤ε)
    (band : ∀ i j, A i j ≠ 0 → height j ≤ height i+1)
    (rows : ∀ i, height i<m → ∑ j, |A i j| ≤ R)
    (outside : ∀ l, l ∉ T → L≤V.eigen l)
    (reach : ∀ j, height (r j)+s≤m)
    (powers : R^s ≤ L^s*ε^2)
    (cutoff : Fintype.card σ * ε ≤ 1/2)
    (v : σ → ℝ) (hv : ∀ j, |v j| ≤ 1) :
    ∃ x : σ → ℝ,
      (∀ j, readColumns (fun i l => low V T i (r l)) x (r j)=v j) ∧
      ∀ i, (∀ j, i≠r j) →
        |readColumns (fun k l => low V T k (r l)) x i| ≤ 2*Fintype.card σ*ε := by
  apply interpolation r inj _ he cutoff _ v hv
  intro j
  rw [projection_leakage r (fun i l => low V T i (r l)) j (low_sq V T (r j))]
  apply le_of_mul_le_mul_left _ (pow_pos hl s)
  have coord (i : ι) : |point (r j) i|≤1 := by unfold point; split <;> simp
  have a := spectral_tail V T hl.le outside s (r j)
  have b := walk_bound A height hr band rows _ coord s (r j) (reach j)
  exact a.trans ((le_abs_self _).trans (b.trans powers))

#print axioms walk_bound
#print axioms eigenwalk
#print axioms low_sq
#print axioms spectral_tail
#print axioms spectral_interpolation

end FWBatch
