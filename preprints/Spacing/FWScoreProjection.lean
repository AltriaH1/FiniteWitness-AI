import Mathlib.Data.Fintype.Prod
import FWExactTags

open Finset
noncomputable section
namespace Prism

variable {γ δ : Type}

def cellMean (A : Finset γ) (p u : γ → ℝ) :=
  (∑ x ∈ A, p x*u x) / (∑ x ∈ A, p x)

def cellInfo (A : Finset γ) (p u : γ → ℝ) :=
  (∑ x ∈ A, p x*u x)^2 / (∑ x ∈ A, p x)

/-- The squared scalar product with a normalized reference amplitude. -/
theorem overlap_identity (A : Finset γ) (b u : γ → ℝ) (z : ℝ)
    (hz : z^2 = ∑ x ∈ A, (b x)^2) :
    (∑ x ∈ A, (b x*u x)*(b x/z))^2 = cellInfo A (fun x => b x^2) u := by
  have h (x : γ) : (b x*u x)*(b x/z) = b x^2*u x / z := by ring
  simp_rw [h]
  unfold cellInfo
  simp_rw [div_eq_mul_inv]
  rw [← sum_mul, mul_pow, inv_pow, hz]

theorem cell_expansion (A : Finset γ) (p u : γ → ℝ) (a : ℝ) :
    ∑ x ∈ A, p x*(u x-a)^2 =
    (∑ x ∈ A, p x*u x^2) - (∑ x ∈ A, p x*u x)*(2*a) +
      (∑ x ∈ A, p x)*a^2 := by
  rw [sum_mul, sum_mul, ← sum_sub_distrib, ← sum_add_distrib]
  exact sum_congr rfl (fun x _ => by ring)

theorem cell_decomposition (A : Finset γ) (p u : γ → ℝ)
    (hp : 0 < ∑ x ∈ A, p x) (a : ℝ) :
    ∑ x ∈ A, p x*(u x-a)^2 =
    (∑ x ∈ A, p x*u x^2) - cellInfo A p u +
      (∑ x ∈ A, p x) * (a-cellMean A p u)^2 := by
  rw [cell_expansion]
  unfold cellMean cellInfo
  field_simp
  ring

theorem constant_mean (A : Finset γ) (p u : γ → ℝ)
    (hp : 0 < ∑ x ∈ A, p x) {a : ℝ} (hu : ∀ x ∈ A, u x = a) :
    cellMean A p u = a := by
  unfold cellMean
  rw [div_eq_iff hp.ne', mul_comm, sum_mul]
  exact sum_congr rfl (fun x hx => by rw [hu x hx])

variable [Fintype γ] [DecidableEq δ]

def box (f : γ → δ) (y : δ) := univ.filter (fun x => f x = y)
def retained (f : γ → δ) (p u : γ → ℝ) :=
  ∑ y ∈ univ.image f, cellInfo (box f y) p u

theorem box_pos {p : γ → ℝ} (hp : ∀ x, 0 < p x) {f : γ → δ}
    {y : δ} (hy : y ∈ univ.image f) : 0 < ∑ x ∈ box f y, p x := by
  obtain ⟨x,hx,h⟩ := mem_image.mp hy
  exact sum_pos (fun i _ => hp i) ⟨x,mem_filter.mpr ⟨hx,h⟩⟩

theorem overall_sum (f : γ → δ) (v : γ → ℝ) :
    (∑ y ∈ univ.image f, ∑ x ∈ box f y, v x) = ∑ x, v x :=
  sum_fiberwise_of_maps_to (g := f) (fun _ hx => mem_image_of_mem f hx) v

theorem info_loss {p : γ → ℝ} (hp : ∀ x, 0 < p x) (f : γ → δ) (u : γ → ℝ) :
    (∑ x, p x*u x^2) - retained f p u =
      ∑ x, p x*(u x-cellMean (box f (f x)) p u)^2 := by
  unfold retained
  rw [← overall_sum f (fun x => p x*u x^2), ← sum_sub_distrib,
      ← overall_sum f (fun x => p x*(u x-cellMean (box f (f x)) p u)^2)]
  refine sum_congr rfl ?_
  intro y hy
  have h := cell_decomposition (box f y) p u (box_pos hp hy) (cellMean (box f y) p u)
  rw [sub_self, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero] at h
  rw [← h]
  refine sum_congr rfl ?_
  intro x hx
  rw [(mem_filter.mp hx).2]

theorem info_le {p : γ → ℝ} (hp : ∀ x, 0 < p x) (f : γ → δ) (u : γ → ℝ) :
    retained f p u ≤ ∑ x, p x*u x^2 := by
  apply sub_nonneg.mp
  rw [info_loss hp f u]
  exact sum_nonneg (fun i _ => mul_nonneg (hp i).le (sq_nonneg _))

theorem info_eq_iff {p : γ → ℝ} (hp : ∀ x, 0 < p x) (f : γ → δ) (u : γ → ℝ) :
    retained f p u = (∑ x, p x*u x^2) ↔ ∀ x y, f x = f y → u x = u y := by
  rw [eq_comm, ← sub_eq_zero, info_loss hp f u]
  rw [sum_eq_zero_iff_of_nonneg (fun i _ => mul_nonneg (hp i).le (sq_nonneg _))]
  constructor
  · intro hz
    have h (x : γ) : u x = cellMean (box f (f x)) p u :=
      sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp (hz x (mem_univ x))).resolve_left
        (hp x).ne'))
    intro x y he
    rw [h x, h y, he]
  intro hu x hx
  have hm : cellMean (box f (f x)) p u = u x :=
    constant_mean _ p u (box_pos hp (mem_image_of_mem f hx))
      (fun i hi => hu i x (mem_filter.mp hi).2)
  rw [hm, sub_self, zero_pow (by decide : 2 ≠ 0), mul_zero]

variable {α : Type} [Fintype α] [DecidableEq α]

def reading {S : Finset α} (tag : Fin (S.card+1) → δ)
    (x : Fin (S.card+1) × Finset α) := (tag x.1, x.1.val+x.2.card)

def readingScore (S : Finset α) (x : Fin (S.card+1) × Finset α) := project S.card x.2

/-- With full support and a positive number of added fair bits, preserving
the energy of the projected score is equivalent to an injective tag. -/
theorem exact_info {S : Finset α} (hS : S.card < Fintype.card α)
    (tag : Fin (S.card+1) → δ) {p : (Fin (S.card+1) × Finset α) → ℝ}
    (hp : ∀ x, 0 < p x) :
    retained (reading (S := S) tag) p (readingScore S) =
    (∑ x, p x*readingScore S x^2) ↔ Function.Injective tag := by
  rw [info_eq_iff hp, ← recover_iff hS tag]
  constructor
  · intro hu i j ht X Y hz
    exact hu (i,X) (j,Y) (Prod.ext ht hz)
  rintro hr ⟨i,X⟩ ⟨j,Y⟩ hf
  exact hr i j (congrArg Prod.fst hf) X Y (congrArg Prod.snd hf)

#print axioms overlap_identity
#print axioms cell_expansion
#print axioms cell_decomposition
#print axioms constant_mean
#print axioms box_pos
#print axioms overall_sum
#print axioms info_loss
#print axioms info_le
#print axioms info_eq_iff
#print axioms exact_info

end Prism
