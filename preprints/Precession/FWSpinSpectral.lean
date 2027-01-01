import FWSpinGraph

noncomputable section
namespace FWSpin

open Finset

theorem energy_zero {I : Type} [Fintype I] {x : I → ℝ} (h : energy x ≤ 0) (i : I) :
    x i = 0 := by
  have hi : (x i)^2 ≤ energy x := single_le_sum (fun j _ => sq_nonneg (x j)) (mem_univ i)
  exact sq_eq_zero_iff.mp (le_antisymm (hi.trans h) (sq_nonneg _))

theorem act_combine {I : Type} [Fintype I] (A : I → I → ℝ) (x y : I → ℝ)
    (c : ℝ) (i : I) : act A (fun j => x j - c*y j) i = act A x i - c*act A y i := by
  unfold act
  rw [mul_sum, ← sum_sub_distrib]
  exact sum_congr rfl fun _ _ => by ring

theorem act_scalar {I : Type} [Fintype I] (A : I → I → ℝ) (x : I → ℝ)
    (c : ℝ) (i : I) : act A (fun j => c*x j) i = c*act A x i := by
  unfold act
  rw [mul_sum]
  exact sum_congr rfl fun _ _ => by ring

theorem vanish_low {l : ℕ} {x : Idx l → ℝ} {t : ℝ} (ht : t < 1)
    (h : ∀ i, act (L l) x i = t*x i) (i : Idx l) : x i = 0 := by
  have hf := graph_floor l x
  have hs : (∑ i, x i * act (L l) x i) = t * energy x := by
    unfold energy
    rw [mul_sum]
    refine sum_congr rfl fun j _ => ?_
    rw [h]
    ring
  apply energy_zero _ i
  apply le_of_mul_le_mul_left _ (sub_pos.mpr ht)
  linarith only [hf,hs]

/-- The eigenvector equations of the full doubled spin use the same symmetric J
    on both sides in the reversed basis. -/
def EigPair (l : ℕ) (x y : Idx l → ℝ) (t : ℝ) : Prop :=
  (∀ i, act (J l) x i = t * y i) ∧ (∀ i, act (J l) y i = t * x i)

theorem spectral_parts {l : ℕ} {x y : Idx l → ℝ} {t e : ℝ}
    (h : EigPair l x y t) (he : e^2 = 1) (i : Idx l) :
    act (L l) (fun j => x j - e*act (U l) y j) i =
      -e*t * (x i - e*act (U l) y i) := by
  have h1 : act (J l) x = fun j => t*y j := funext h.1
  have h2 : act (U l) (act (U l) y) = y := funext (U_apply l y)
  rw [act_combine, L_apply_rev _ x, h1, act_scalar, L_apply, h2, h.2]
  linarith only [congrArg (fun v => v*t*act (U l) y i) he]

theorem polar_sign {l : ℕ} {x y : Idx l → ℝ} {t e : ℝ}
    (h : EigPair l x y t) (he : e^2 = 1) (ht : 0 ≤ e*t) (i : Idx l) :
    act (U l) y i = e*x i := by
  have hz : x i - e*act (U l) y i = 0 :=
    vanish_low (t := -e*t) (by linarith only [ht]) (spectral_parts h he) i
  linarith only [congrArg (fun z => e*z) hz, congrArg (fun v => v*act (U l) y i) he]

theorem spin_gap {l : ℕ} {x y : Idx l → ℝ} {t : ℝ}
    (h : EigPair l x y t) (hl : -1 < t) (hu : t < 1) (i : Idx l) : x i = 0 := by
  have ha : x i - 1*act (U l) y i = 0 :=
    vanish_low (t := -(1:ℝ)*t) (by linarith only [hl])
      (spectral_parts h (by norm_num : (1:ℝ)^2=1)) i
  have hb : x i - (-1)*act (U l) y i = 0 :=
    vanish_low (t := -(-1:ℝ)*t) (by linarith only [hu])
      (spectral_parts h (by norm_num : (-1:ℝ)^2=1)) i
  linarith only [ha,hb]

#print axioms energy_zero
#print axioms act_combine
#print axioms act_scalar
#print axioms vanish_low
#print axioms spectral_parts
#print axioms polar_sign
#print axioms spin_gap

end FWSpin
