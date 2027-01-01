import FWFaceScale

noncomputable section
namespace FWFace
open Finset
open scoped Matrix
set_option maxHeartbeats 1300000
variable {I D R : Type} [Fintype I] [DecidableEq I] {m : I → ℕ}
    [Fintype D] [DecidableEq R]

variable (t : Scale m) (L : Blocks m →ₗ[ℂ] Matrix D R ℂ)

/-- The restricted joint operation is isometric on its occupied input columns. -/
def Columns : Prop :=
  ∀ j k, ∑ i, (L (t.row.U i j))ᴴ * L (t.row.U i k) =
    if j=k then (1:Matrix R R ℂ) else 0

def entry (u v : R) : Blocks m →ₗ[ℂ] Blocks m →ₗ[ℂ] ℂ :=
  LinearMap.mk₂ ℂ (fun x y => ((L (star x))ᴴ * L y) u v)
    (by intro x y w; simp only [star_add,map_add,Matrix.conjTranspose_add,Matrix.add_mul,
        Matrix.add_apply])
    (by intro a x y; simp only [star_smul,map_smul,Matrix.conjTranspose_smul,star_star,
        Matrix.smul_mul,Matrix.smul_apply])
    (by intro x y w; simp only [map_add,Matrix.mul_add,Matrix.add_apply])
    (by intro a x y; simp only [map_smul,Matrix.mul_smul,Matrix.smul_apply])

theorem entry_columns (h : Columns t L) (u v : R) (j k : Labels m) :
    ∑ i, entry L u v (t.row.U j i) (t.row.U i k) =
      if j=k then (1:Matrix R R ℂ) u v else 0 := by
  have e := congrArg (fun X : Matrix R R ℂ => X u v) (h j k)
  change ∑ i, ((L (star (t.row.U j i)))ᴴ * L (t.row.U i k)) u v = _
  simp only [t.row.mirror]
  by_cases p : j=k <;> simpa only [Matrix.sum_apply,p,if_true,if_false,Matrix.zero_apply] using e

/-- The two rigidity identities hold for any complex rectangular implementation. -/
theorem implementation (hk : Fintype.card (Labels m) ≠ 2) (h : Columns t L) :
    (L 1)ᴴ * L 1 = 1 ∧
    ∀ x y : Blocks m, (L x)ᴴ * L y = (L 1)ᴴ * L (star x * y) := by
  constructor
  · ext u v
    have e := t.identity (entry L u v) _ hk (entry_columns t L h u v)
    change ((L (star 1))ᴴ * L 1) u v = _ at e
    rwa [star_one] at e
  · intro x y
    ext u v
    have e := t.rigid (entry L u v) _ hk (entry_columns t L h u v) (star x) y
    change ((L (star (star x)))ᴴ * L y) u v =
      ((L (star 1))ᴴ * L (star x*y)) u v at e
    rwa [star_one,star_star] at e

theorem canonical_implementation (hm : ∀ i, 0 < m i)
    (hk : 3 ≤ Fintype.card (Labels m))
    (h : Columns (Scale.canonical m hm (by omega)) L) :
    (L 1)ᴴ * L 1 = 1 ∧
    ∀ x y : Blocks m, (L x)ᴴ * L y = (L 1)ᴴ * L (star x * y) :=
  implementation _ L (by omega) h

theorem same_rows (hk : Fintype.card (Labels m) ≠ 2) (h : Columns t L)
    (i : I) (a b c d : Fin (m i)) :
    (L (E i a b))ᴴ * L (E i c d) =
      if a=c then (L 1)ᴴ * L (E i b d) else 0 := by
  rw [(implementation t L hk h).2,E_star,E_mul]
  split <;> simp

theorem cross_rows (hk : Fintype.card (Labels m) ≠ 2) (h : Columns t L)
    {i j : I} (e : i ≠ j) (a b : Fin (m i)) (c d : Fin (m j)) :
    (L (E i a b))ᴴ * L (E j c d) = 0 := by
  rw [(implementation t L hk h).2,E_star,E_cross _ _ _ _ e,map_zero,Matrix.mul_zero]

#print axioms entry_columns
#print axioms implementation
#print axioms canonical_implementation
#print axioms same_rows
#print axioms cross_rows

end FWFace
