import FWFaceUnits

noncomputable section
namespace FWFace
open Finset
set_option maxHeartbeats 1300000
variable {I : Type} [Fintype I] [DecidableEq I] {m : I → ℕ}

structure Scale (m : I → ℕ) where
  s : I → ℂ
  n : I → ℂ
  c : ℂ
  sr : ∀ i, star (s i) = s i
  nr : ∀ i, star (n i) = n i
  cr : star c = c
  cp : 1+c ≠ 0
  tp : 1+2*c ≠ 0
  kp : (Fintype.card (Labels m):ℂ)*c^2 = 1
  sn : ∀ i, n i * s i = 1
  nn : ∀ i, n i * n i = (m i:ℂ)

variable (t : Scale m)

def Scale.B (j : Labels m) := t.s j.1 • E j.1 j.2.1 j.2.2
def Scale.v (j : Labels m) := if j.2.1 = j.2.2 then t.c * t.n j.1 else 0

omit [DecidableEq I] in
theorem Scale.sq (i : I) : (m i:ℂ)*(t.s i*t.s i)=1 := by
  rw [← t.nn i,show t.n i * t.n i * (t.s i*t.s i) = (t.n i*t.s i)*(t.n i*t.s i) by ring,
    t.sn,one_mul]

theorem Scale.mid : ∑ j, t.v j • t.B j = t.c • (1:Blocks m) := by
  simp only [Fintype.sum_sigma,Fintype.sum_prod_type,v,B]
  simp only [ite_smul,zero_smul,Fintype.sum_ite_eq]
  simp only [smul_smul,mul_assoc,t.sn,mul_one]
  simp_rw [← smul_sum]
  rw [E_total]

omit [DecidableEq I] in
theorem Scale.norm : ∑ j, t.v j * t.v j = 1 := by
  have h (i : I) : t.c * t.n i * (t.c * t.n i) = (m i:ℂ) * t.c^2 := by
    rw [← t.nn i]; ring
  simp only [Fintype.sum_sigma,Fintype.sum_prod_type,v,ite_mul,mul_ite,if_true,
    zero_mul,mul_zero,Fintype.sum_ite_eq,h,sum_const,card_univ,
    Fintype.card_fin,nsmul_eq_mul]
  have p := t.kp
  simp only [Fintype.card_sigma,Fintype.card_prod,Fintype.card_fin,Nat.cast_sum,
    Nat.cast_mul,sum_mul,mul_assoc] at p
  exact p

theorem Scale.right : ∑ j, t.B j * star (t.B j) = 1 := by
  simp only [Fintype.sum_sigma,Fintype.sum_prod_type,B,star_smul,t.sr,E_star,smul_mul_assoc,
    mul_smul_comm,smul_smul,E_mul,if_true,sum_const,card_univ,Fintype.card_fin]
  rw [← E_total m]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro a _
  rw [← Nat.cast_smul_eq_nsmul ℂ,smul_smul,t.sq,one_smul]

theorem Scale.switch {Z : Type} [AddCommMonoid Z] (g : Blocks m → Blocks m → Z) :
    ∑ i, g (star (t.B i)) (t.B i) = ∑ i, g (t.B i) (star (t.B i)) := by
  simp only [Fintype.sum_sigma,Fintype.sum_prod_type,B,star_smul,t.sr,E_star]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]

theorem Scale.left : ∑ j, star (t.B j) * t.B j = 1 := by
  exact (t.switch (· * ·)).trans t.right

theorem Scale.full (x : Blocks m) :
    ∃ a : Labels m → ℂ, ∑ i, a i • t.B i = x := by
  refine ⟨fun j => x j.1 j.2.1 j.2.2 * t.n j.1,?_⟩
  simp only [Fintype.sum_sigma,Fintype.sum_prod_type,B,smul_smul,mul_assoc,t.sn,mul_one,
    block_sum]

def Scale.row : Row (Labels m) (Blocks m) where
  B := t.B
  v := t.v
  c := t.c
  vr := by
    intro i
    unfold v
    split
    · rw [star_mul,t.cr,t.nr,mul_comm]
    · exact star_zero ℂ
  cr := t.cr
  cp := t.cp
  tp := t.tp
  kp := t.kp
  norm := t.norm
  middle := t.mid
  left := t.left
  right := t.right
  full := t.full


/-- Canonical real coefficients for an arbitrary list of positive block sizes. -/
def Scale.canonical (m : I → ℕ) (hm : ∀ i, 0 < m i) (hk : 0 < Fintype.card (Labels m)) :
    Scale m where
  s i := ((Real.sqrt (m i):ℝ):ℂ)⁻¹
  n i := ((Real.sqrt (m i):ℝ):ℂ)
  c := ((Real.sqrt (Fintype.card (Labels m)):ℝ):ℂ)⁻¹
  sr := by intro i; simp
  nr := by intro i; simp
  cr := by simp
  cp := by
    let x := Real.sqrt (Fintype.card (Labels m))
    have h : 1+x⁻¹ ≠ 0 := by unfold x; positivity
    exact_mod_cast h
  tp := by
    let x := Real.sqrt (Fintype.card (Labels m))
    have h : 1+2*x⁻¹ ≠ 0 := by unfold x; positivity
    exact_mod_cast h
  kp := by
    rw [inv_pow,← Complex.ofReal_pow,Real.sq_sqrt (by positivity),Complex.ofReal_natCast,
      mul_inv_cancel₀ (by exact_mod_cast hk.ne')]
  sn := by
    intro i
    have h : 0 < Real.sqrt (m i) := Real.sqrt_pos.mpr (by exact_mod_cast hm i)
    exact mul_inv_cancel₀ (by exact_mod_cast h.ne')
  nn := by
    intro i
    rw [← pow_two,← Complex.ofReal_pow,Real.sq_sqrt (by positivity),Complex.ofReal_natCast]

variable (G : Blocks m →ₗ[ℂ] Blocks m →ₗ[ℂ] ℂ)
theorem Scale.move (x y : Blocks m) :
    ∑ j, G (x*t.B j) (star (t.B j)*y) =
    ∑ j, G (t.B j) (star (t.B j)*(x*y)) := by
  simp only [Fintype.sum_sigma,Fintype.sum_prod_type,B,star_smul,t.sr,E_star]
  apply sum_congr rfl
  intro i _
  rw [sum_comm,sum_comm (f := fun a b => G (t.s i • E i a b) ((t.s i • E i b a)*(x*y)))]
  apply sum_congr rfl
  intro b _
  simp only [mul_smul_comm,smul_mul_assoc,← mul_assoc (E _ _ _) x y, E_times x,times_E x,
    sum_mul,smul_sum,map_sum,map_smul,LinearMap.sum_apply,LinearMap.smul_apply,smul_eq_mul,
    mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro a _
  apply sum_congr rfl
  intro u _
  ring

def Scale.average : Blocks m →ₗ[ℂ] ℂ where
  toFun x := ∑ j, G (t.B j) (star (t.B j)*x)
  map_add' x y := by simp only [mul_add,map_add,sum_add_distrib]
  map_smul' z x := by
    simp only [mul_smul_comm,map_smul,RingHom.id_apply,smul_sum]

theorem Scale.twirl (x y : Blocks m) :
    ∑ j, G (x*t.B j) (star (t.B j)*y) = t.average G (x*y) := t.move G x y

variable (z : ℂ)

def Scale.form (eq : ∀ j k, ∑ i, G (t.row.U j i) (t.row.U i k) = if j=k then z else 0) :
    Form t.row where
  G := G
  h := t.average G
  z := z
  iso := eq
  tw := t.twirl G
  swap := t.switch (fun x y => G x y)

theorem Scale.rigid (hk : Fintype.card (Labels m) ≠ 2)
    (eq : ∀ j k, ∑ i, G (t.row.U j i) (t.row.U i k) = if j=k then z else 0)
    (x y : Blocks m) : G x y = G 1 (x*y) := by
  have h : (Fintype.card (Labels m):ℂ) ≠ 2 := by exact_mod_cast hk
  exact (t.form G z eq).rigid h x y

theorem Scale.identity (hk : Fintype.card (Labels m) ≠ 2)
    (eq : ∀ j k, ∑ i, G (t.row.U j i) (t.row.U i k) = if j=k then z else 0) :
    G 1 1 = z := by
  have h : (Fintype.card (Labels m):ℂ) ≠ 2 := by exact_mod_cast hk
  exact (t.form G z eq).fixed h

#print axioms Scale.sq
#print axioms Scale.mid
#print axioms Scale.norm
#print axioms Scale.right
#print axioms Scale.switch
#print axioms Scale.left
#print axioms Scale.full
#print axioms Scale.move
#print axioms Scale.twirl
#print axioms Scale.rigid
#print axioms Scale.identity

end FWFace
