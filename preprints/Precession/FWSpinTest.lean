import FWSpinAverage

noncomputable section
namespace FWSpin

open Finset

def size (N : ℕ) (x : ℕ → ℂ) : ℝ := ∑ i ∈ range (N+1), ‖x i‖ ^ 2

def probability (s N : ℕ) (x : ℕ → ℂ) : ℝ := (1 + average s N x / size N x)/2

def optimal (s : ℕ) : ℝ := (1 + B s)/2

theorem size_parts (N : ℕ) (x : ℕ → ℂ) : size N x = mass N (xr x) + mass N (xi x) := by
  unfold size mass xr xi
  rw [← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [Complex.sq_norm, Complex.normSq_apply, sq, sq]

theorem spin_ceiling {s : ℕ} (hs : 1 ≤ s) {N : ℕ} {x : ℕ → ℂ} (hx : 0 < size N x) :
    probability s N x ≤ optimal s := by
  have h : average s N x ≤ B s * size N x := by
    rw [average_eq, size_parts, mul_add]
    exact add_le_add (maximum hs N _) (maximum hs N _)
  rw [probability, optimal]
  linarith only [(div_le_iff₀ hx).mpr h]

theorem other_spins {s N : ℕ} (hs : 1 ≤ s) (h : N ≠ K s)
    {x : ℕ → ℂ} (hx : 0 < size N x) :
    probability s N x - 1/2 ≤ 999/1000 * (optimal s - 1/2) := by
  have ht : average s N x ≤ 999/1000 * B s * size N x := by
    rw [average_eq, size_parts, mul_add]
    exact add_le_add (uniform_gap hs h _) (uniform_gap hs h _)
  rw [probability, optimal]
  linarith only [(div_le_iff₀ hx).mpr ht]

theorem winner_number {s N : ℕ} (hs : 1 ≤ s) {x : ℕ → ℂ} (hx : 0 < size N x)
    (he : probability s N x = optimal s) : N = K s := by
  by_contra h
  have ht := other_spins hs h hx
  rw [he, optimal] at ht
  linarith only [B_pos s, ht]

theorem winner_parts (s : ℕ) (x : ℕ → ℂ) (hx : 0 < size (K s) x) :
    probability s (K s) x = optimal s ↔
    (xr x 0 = (-1:ℝ)^s*xr x (K s) ∧ mass (2*s) (xr x) = xr x 0^2) ∧
    (xi x 0 = (-1:ℝ)^s*xi x (K s) ∧ mass (2*s) (xi x) = xi x 0^2) := by
  have h : probability s (K s) x = optimal s ↔ average s (K s) x = B s * size (K s) x := by
    rw [probability, optimal, ← div_eq_iff hx.ne']
    constructor <;> intro h <;> linarith only [h]
  rw [h, average_eq, size_parts, K, form_odd, form_odd, ← winner_iff, ← winner_iff]
  constructor
  · intro he
    have hr := odd_top s (xr x)
    have hi := odd_top s (xi x)
    constructor <;> linarith only [he,hr,hi]
  · rintro ⟨hr,hi⟩
    rw [hr,hi,mul_add]

theorem empty_middle (n : ℕ) (x : ℕ → ℝ) :
    mass n x = x 0^2 ↔ ∀ i, 0 < i → i ≤ n → x i = 0 := by
  rw [mass, sum_range_succ', add_eq_right]
  constructor
  · intro h i hl hu
    have hlt : i-1 < n := by omega
    have hle : x (i-1+1)^2 ≤ ∑ j ∈ range n, x (j+1)^2 :=
      single_le_sum (fun j _ => sq_nonneg (x (j+1))) (mem_range.mpr hlt)
    rw [Nat.sub_add_cancel hl, h] at hle
    exact sq_eq_zero_iff.mp (le_antisymm hle (sq_nonneg _))
  · intro h
    apply sum_eq_zero
    intro i hi
    rw [h _ (by omega) (mem_range.mp hi), zero_pow (by decide : 2 ≠ 0)]

theorem equality_iff {s N : ℕ} (hs : 1 ≤ s) {x : ℕ → ℂ} (hx : 0 < size N x) :
    probability s N x = optimal s ↔ N = K s ∧
    x 0 = (-1:ℂ)^s * x (K s) ∧ ∀ i, 0 < i → i < K s → x i = 0 := by
  by_cases h : N = K s
  · subst N
    rw [and_iff_right rfl, winner_parts s x hx, empty_middle, empty_middle]
    have hr : (-1:ℂ)^s * x (K s) = (((-1:ℝ)^s:ℝ):ℂ) * x (K s) := by push_cast; rfl
    rw [hr, Complex.ext_iff]
    simp only [Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, zero_mul,
      sub_zero, add_zero, xr, xi]
    constructor
    · rintro ⟨⟨he,hu⟩,⟨hf,hv⟩⟩
      refine ⟨⟨he,hf⟩,fun i hi hl => ?_⟩
      exact Complex.ext (hu i hi (Nat.le_of_lt_succ hl)) (hv i hi (Nat.le_of_lt_succ hl))
    · rintro ⟨⟨he,hf⟩,hzero⟩
      refine ⟨⟨he,?_⟩,⟨hf,?_⟩⟩ <;> intro i hi hl <;>
        rw [hzero i hi (Nat.lt_succ_of_le hl)] <;> rfl
  · exact iff_of_false (fun he => h (winner_number hs hx he)) (fun he => h he.1)

def extremal (s i : ℕ) : ℂ := cat s i

theorem extremal_size (s : ℕ) : size (K s) (extremal s) = 2 := by
  rw [size_parts, show xr (extremal s) = cat s by funext i; simp [xr,extremal], cat_mass]
  simp [mass,xi,extremal]

theorem attainable {s : ℕ} (hs : 1 ≤ s) :
    probability s (K s) (extremal s) = optimal s := by
  have hpos : 0 < size (K s) (extremal s) := by rw [extremal_size]; norm_num
  rw [equality_iff hs hpos]
  have ht := (K_nat s).ne'
  refine ⟨rfl, ?_, ?_⟩
  · simp [extremal, cat, ht]
    rw [← sq, ← pow_mul, mul_comm s, pow_mul]
    norm_num
  · intro i hi hl
    simp [extremal,cat,hi.ne',hl.ne]

#print axioms size_parts
#print axioms spin_ceiling
#print axioms other_spins
#print axioms winner_number
#print axioms winner_parts
#print axioms empty_middle
#print axioms equality_iff
#print axioms extremal_size
#print axioms attainable

end FWSpin
