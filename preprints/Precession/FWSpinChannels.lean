import FWSpinChain
import FWSpinDelete

noncomputable section
namespace FWSpin

theorem head_X {N i : ℕ} (hi : i ≤ N) (x : ℕ → ℝ) :
    headDel (N+1) (X (N+1) x) i =
      X N (headDel (N+1) x) i + tailDel x i := by
  have ht : (i:ℝ) ≤ N := by exact_mod_cast hi
  have h0 : 0 ≤ (N:ℝ)-i := sub_nonneg.mpr ht
  have h1 : 0 ≤ (N:ℝ)+1-i := by linarith only [ht]
  unfold headDel tailDel X
  push_cast
  simp_rw [Real.sqrt_mul (by positivity : (0:ℝ) ≤ i+1),
    Real.sqrt_mul (by positivity : (0:ℝ) ≤ i)]
  rw [show (N:ℝ)+1-(i+1) = N-i by ring]
  by_cases he : i = 0
  · subst i
    simp
    ring_nf
    simp [Real.sq_sqrt]
    rw [Real.sq_sqrt (by positivity : (0:ℝ) ≤ 1+N)]
    ring
  rw [Nat.cast_sub (by omega : 1 ≤ i), Nat.cast_one,
    show (N:ℝ)+1-(i-1)=N+1+1-i by ring]
  have v := congrArg (fun z : ℝ => z * Real.sqrt ((i:ℝ)+1) * x (i+1)) (Real.sq_sqrt h0)
  have w := congrArg (fun z : ℝ => z * Real.sqrt ((i:ℝ)+1) * x (i+1)) (Real.sq_sqrt h1)
  linarith only [v,w]

theorem tail_X {N i : ℕ} (_hi : i ≤ N) (x : ℕ → ℝ) :
    tailDel (X (N+1) x) i =
      X N (tailDel x) i + headDel (N+1) x i := by
  unfold headDel tailDel X
  push_cast
  simp_rw [Real.sqrt_mul (by positivity : (0:ℝ) ≤ i+1),
    Real.sqrt_mul (by positivity : (0:ℝ) ≤ i+1+1), Real.sqrt_mul (by positivity : (0:ℝ) ≤ i)]
  rw [show (N:ℝ)+1-(i+1)=N-i by ring,
    show (N:ℝ)+1+1-(i+1)=N+1-i by ring]
  by_cases he : i = 0
  · subst i
    simp
    ring
  rw [Nat.cast_sub (by omega : 1 ≤ i), Nat.cast_one,
    show (i:ℝ)-1+1=i by ring, Nat.sub_add_cancel (by omega : 1 ≤ i)]
  have v := congrArg (fun z : ℝ => z * Real.sqrt ((N:ℝ)+1-i) * x i)
    (Real.sq_sqrt (by positivity : (0:ℝ) ≤ i))
  have w := congrArg (fun z : ℝ => z * Real.sqrt ((N:ℝ)+1-i) * x i)
    (Real.sq_sqrt (by positivity : (0:ℝ) ≤ i+1))
  linarith only [v,w]

def channel (N : ℕ) (x : ℕ → ℝ) (e : ℝ) (i : ℕ) :=
  headDel N x i + e * tailDel x i

theorem channel_X {N : ℕ} {x : ℕ → ℝ} {t e : ℝ} (h : Eigen (N+1) x t)
    (he : e^2 = 1) : Eigen N (channel (N+1) x e) (t-e) := by
  intro i hi
  have h0 : headDel (N+1) (X (N+1) x) i = t * headDel (N+1) x i := by
    rw [headDel, headDel, h _ (by omega)]
    ring
  have h1 : tailDel (X (N+1) x) i = t * tailDel x i := by
    rw [tailDel, tailDel, h _ (by omega)]
    ring
  rw [head_X hi] at h0
  rw [tail_X hi] at h1
  have hr : X N (channel (N+1) x e) i =
      X N (headDel (N+1) x) i + e * X N (tailDel x) i := by
    unfold X channel
    ring
  rw [hr, channel]
  linarith only [h0, congrArg (fun v => e*v) h1,
    congrArg (fun v => v*tailDel x i) he]

def glue (N : ℕ) (y z : ℕ → ℝ) (i : ℕ) : ℝ :=
  Real.sqrt ((N : ℝ)-i) * y i + Real.sqrt i * z (i-1)

theorem glue_id {N i : ℕ} (hi : i ≤ N) (x : ℕ → ℝ) :
    glue N (headDel N x) (tailDel x) i = (N:ℝ) * x i := by
  unfold glue headDel tailDel
  have ht : (i:ℝ) ≤ N := by exact_mod_cast hi
  rw [← mul_assoc, Real.mul_self_sqrt (sub_nonneg.mpr ht)]
  by_cases h : i = 0
  · simp [h]
  rw [Nat.cast_sub (by omega : 1 ≤ i), Nat.cast_one, sub_add_cancel,
    Nat.sub_add_cancel (by omega : 1 ≤ i), ← mul_assoc (Real.sqrt (i:ℝ)),
    Real.mul_self_sqrt (by positivity)]
  ring

theorem glue_cross (N i : ℕ) (x : ℕ → ℝ) :
    glue N (tailDel x) (headDel N x) i = X N x i := by
  unfold glue tailDel headDel X
  rw [Real.sqrt_mul (by positivity : (0:ℝ) ≤ i+1),
    Real.sqrt_mul (by positivity : (0:ℝ) ≤ i)]
  by_cases h : i = 0
  · simp [h]
  rw [Nat.cast_sub (by omega : 1 ≤ i), Nat.cast_one,
    show (N:ℝ)-(i-1) = N+1-i by ring]
  ring

theorem glue_congr {N i : ℕ} {a b y z : ℕ → ℝ} (hi : i ≤ N)
    (h1 : ∀ k < N, a k = y k) (h2 : ∀ k < N, b k = z k) :
    glue N a b i = glue N y z i := by
  unfold glue
  congr 1
  · rcases hi.eq_or_lt with h | h
    · simp [h]
    · rw [h1 i h]
  · by_cases h : i = 0
    · simp [h]
    · rw [h2 _ (by omega)]

theorem glue_scale (N i : ℕ) (a b : ℕ → ℝ) (e : ℝ) :
    glue N (fun k => e*a k) (fun k => e*b k) i = e * glue N a b i := by
  unfold glue
  ring

theorem even_vanish {l : ℕ} {x : ℕ → ℝ} {t e : ℝ} (h : Eigen (2*l+2) x t)
    (he : e^2 = 1) (ht : 0 < e*t) (hu : e*t < 2)
    {i : ℕ} (hi : i ≤ 2*l+2) : x i = 0 := by
  have hv : ∀ k < 2*l+2, channel (2*l+2) x e k = 0 := by
    intro k hk
    have h1 : -1 < t-e ∧ t-e < 1 := by
      rcases (sq_eq_one_iff.mp he) with h | h <;> rcases h with rfl <;>
        constructor <;> linarith only [ht,hu]
    exact odd_vanish (channel_X (N := 2*l+1) h he) h1.1 h1.2 (Nat.le_of_lt_succ hk)
  have ht1 : ∀ k < 2*l+2, tailDel x k = -e*headDel (2*l+2) x k := by
    intro k hk
    have u := hv k hk
    unfold channel at u
    linarith only [congrArg (fun z => e*z) u, congrArg (fun z => z*tailDel x k) he]
  have ht2 : ∀ k < 2*l+2, headDel (2*l+2) x k = -e*tailDel x k := by
    intro k hk
    have u := hv k hk
    unfold channel at u
    linarith only [u]
  have hd := glue_congr hi ht1 ht2
  rw [glue_cross, glue_scale, glue_id hi, h i hi] at hd
  have hne : t + e*((2*l+2:ℕ):ℝ) ≠ 0 := by
    intro hh
    have hpos : 0 < ((2*l+2:ℕ):ℝ) := by positivity
    linarith only [congrArg (fun z => e*z) hh,
      congrArg (fun z => z*((2*l+2:ℕ):ℝ)) he, ht, hpos]
  apply mul_left_cancel₀ hne
  linarith only [hd]

#print axioms head_X
#print axioms tail_X
#print axioms channel_X
#print axioms glue_id
#print axioms glue_cross
#print axioms glue_congr
#print axioms glue_scale
#print axioms even_vanish

end FWSpin
