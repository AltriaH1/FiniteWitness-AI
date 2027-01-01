import FWLotteryDual
import Mathlib.Analysis.Convex.Topology
import Mathlib.Analysis.Convex.Combination

noncomputable section
namespace FWLottery
open Finset
set_option maxHeartbeats 1200000
variable {S : Finset ℕ} {x y : ℕ → ℝ} {d : ℕ}

/-- Unnormalised dimensions allocated to each size in an actual packing. -/
def Packs (S : Finset ℕ) (d : ℕ) : Set (ℕ → ℝ) :=
  {x | ∃ n : ℕ → ℕ, ∑ a ∈ S, a*n a = d ∧ x = fun a =>
      if a ∈ S then ((a*n a : ℕ):ℝ) else 0}

theorem finite_packs (S : Finset ℕ) (d : ℕ) : (Packs S d).Finite := by
  let L : (↥S → Fin (d+1)) → ℕ → ℝ :=
    fun p a => if h : a ∈ S then ((p ⟨a,h⟩).val:ℝ) else 0
  apply (Set.finite_range L).subset
  rintro x ⟨n,hs,rfl⟩
  have bnd (i : ↥S) : i.val*n i.val<d+1 := by
    have v : i.val*n i.val≤∑ a ∈ S, a*n a := single_le_sum (f:=fun a => a*n a)
      (fun _ _ => Nat.zero_le _) i.property
    omega
  refine ⟨fun i => ⟨i.val*n i.val,bnd i⟩,?_⟩
  funext j
  by_cases h : j ∈ S <;> simp [L,h]

theorem packs_iff (S : Finset ℕ) (d : ℕ) (f : ℕ → ℝ) (v : ℝ) :
    Ach S f d v ↔ ∃ x ∈ Packs S d, ∑ a ∈ S, x a*f a = v := by
  constructor
  · rintro ⟨n,hs,rfl⟩
    refine ⟨_,⟨n,hs,rfl⟩,?_⟩
    exact sum_congr rfl fun a ha => by simp [ha]
  · rintro ⟨x,⟨n,hs,rfl⟩,rfl⟩
    refine ⟨n,hs,?_⟩
    exact sum_congr rfl fun a ha => by simp [ha]

def err (S : Finset ℕ) (x y : ℕ → ℝ) := ∑ i ∈ S, (x i-y i)^2

theorem err_continuous (S : Finset ℕ) (x : ℕ → ℝ) :
    Continuous (fun y => err S x y) := by
  unfold err
  exact continuous_finset_sum _ fun i _ => (continuous_const.sub (continuous_apply i)).pow 2

theorem err_segment (S : Finset ℕ) (x y z : ℕ → ℝ) (t : ℝ) :
    err S x ((1-t) • y+t • z) =
       err S x y + t^2*err S z y-2*t*∑ i ∈ S, (z i-y i)*(x i-y i) := by
  unfold err
  rw [mul_sum,mul_sum,← sum_add_distrib,← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  simp [Pi.add_apply,Pi.smul_apply,smul_eq_mul]
  ring

theorem one_sided {E u : ℝ}
    (_nn : 0≤E) (h : ∀ t : ℝ, 0≤t → t≤1 → 0≤t^2*E-2*t*u) :
    u≤0 := by
  by_contra! pos
  by_cases hu : E≤u
  · have := h 1 zero_le_one le_rfl
    linarith
  have ep : 0<E := by linarith
  have p : 0<u/E := div_pos pos ep
  have k := h (u/E) p.le ((div_le_one ep).mpr (by linarith))
  have e : (u/E)^2*E=(u/E)*u := by field_simp; ring
  rw [e] at k
  linarith [mul_pos p pos]

theorem nearest {C : Set (ℕ → ℝ)} (hc : Convex ℝ C) (hy : y ∈ C)
    (h : IsMinOn (err S x) C y) (z : ℕ → ℝ) (hz : z ∈ C) :
    ∑ i ∈ S, (z i-y i)*(x i-y i) ≤ 0 := by
  apply one_sided (E:=err S z y) (sum_nonneg fun i _ => sq_nonneg _)
  intro t ht ht'
  have h0 : err S x y ≤ err S x ((1-t) • y+t • z) :=
    h (hc hy hz (sub_nonneg.mpr ht') ht (by ring))
  rw [err_segment] at h0
  linarith

#print axioms finite_packs
#print axioms packs_iff
#print axioms err_continuous
#print axioms err_segment
#print axioms one_sided
#print axioms nearest

end FWLottery
