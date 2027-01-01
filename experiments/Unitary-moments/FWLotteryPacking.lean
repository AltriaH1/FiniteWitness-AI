import FWLotterySeparation

noncomputable section
namespace FWLottery
open Finset
set_option maxHeartbeats 1200000

variable {S U : Finset ℕ} {f w : ℕ → ℝ} {d D : ℕ} {B : ℝ}

theorem from_cap (dp : 0<d) (mass : ∑ i ∈ S, w i=1)
    (pay : ∀ (f : ℕ → ℝ) (B : ℝ), Cap S f d B → ∑ i ∈ S, w i*f i ≤ B) :
    ∃ y ∈ convexHull ℝ (Packs S d), ∀ a ∈ S, y a=d*w a := by
  let x := fun i => (d:ℝ)*w i
  have ns : (Packs S d).Nonempty := by
    by_contra n
    have h : Cap S (fun _ => 1) d 0 := by
      intro v ac
      obtain ⟨z,hz,-⟩ := (packs_iff _ _ _ _).mp ac
      exact False.elim (n ⟨_,hz⟩)
    have e := pay _ _ h
    simp [mass] at e
    linarith
  have hull := (finite_packs S d).isCompact_convexHull
  obtain ⟨y,hy,hy'⟩ := hull.exists_isMinOn (ns.mono (subset_convexHull ℝ _))
    (err_continuous S x).continuousOn
  let f := fun i => x i-y i
  let p := ∑ i ∈ S, y i * f i
  have dp' : 0<(d:ℝ) := by exact_mod_cast dp
  have bnd : Cap S f d (p/d) := by
    intro v ac
    obtain ⟨z,hz,rfl⟩ := (packs_iff _ _ _ _).mp ac
    have k := nearest (convex_convexHull ℝ _) hy hy' z (subset_convexHull ℝ _ hz)
    simp_rw [sub_mul] at k
    rw [sum_sub_distrib] at k
    rw [mul_div_cancel₀ _ dp'.ne']
    exact sub_nonpos.mp k
  have xp : ∑ i ∈ S, x i*f i ≤ p := by
    have h := (le_div_iff₀ dp').mp (pay _ _ bnd)
    rw [sum_mul] at h
    apply le_trans _ h
    apply sum_le_sum
    intro i _
    dsimp [x]
    exact le_of_eq (by ring)
  have diff : ∑ i ∈ S, (x i-y i)^2 ≤ 0 := by
    calc
      _ = ∑ i ∈ S, (x i*f i-y i*f i) := sum_congr rfl fun i _ => by dsimp [f]; ring
      _ = (∑ i ∈ S, x i*f i) - ∑ i ∈ S, y i*f i := sum_sub_distrib _ _
      _ ≤ 0 := sub_nonpos.mpr xp
  refine ⟨y,hy,?_⟩
  intro a ha
  have e := (single_le_sum (f:=fun i => (x i-y i)^2) (fun i _ => sq_nonneg _) ha).trans diff
  change y a=x a
  nlinarith [sq_nonneg (x a-y a)]

theorem sum_ach {l : ℕ → ℕ} {v : ℕ → ℝ}
    (ha : ∀ j ∈ U, Ach S f (l j) (v j)) :
    Ach S f (∑ j ∈ U, l j) (∑ j ∈ U, v j) := by
  induction U using Finset.induction_on with
  | empty => simpa using empty_ach S f
  | @insert a t h ih =>
    rw [sum_insert h,sum_insert h]
    exact (ha a (mem_insert_self _ _)).add (ih (fun i hi => ha i (mem_insert_of_mem hi)))

theorem transfer (p : ℕ → ℕ) (ps : ∀ i ∈ S, i ∣ p i) (hs : ∀ i ∈ S, 0≤w i)
    (cap : Cap S f d B) :
    ∃ g : ℕ → ℝ, Cap (S.image p) g d B ∧
      ∑ i ∈ S, w i * f i ≤ ∑ j ∈ S.image p, (∑ i ∈ S, if p i=j then w i else 0)*g j := by
  classical
  let M := fun j => S.filter (fun i => p i=j)
  have pick (j : ℕ) : ∃ a : ℕ, j ∈ S.image p →
      a ∈ M j ∧ ∀ i ∈ M j, f i ≤ f a := by
    by_cases h : j ∈ S.image p
    · obtain ⟨i,hi,e⟩ := mem_image.mp h
      obtain ⟨a,ha,fa⟩ := exists_max_image (M j) f ⟨i,mem_filter.mpr ⟨hi,e⟩⟩
      exact ⟨a,fun _ => ⟨ha,fa⟩⟩
    · exact ⟨0,fun u => False.elim (h u)⟩
  choose a ha using pick
  let g := fun j => f (a j)
  refine ⟨g,?_,?_⟩
  · rintro v ⟨n,eq,e⟩
    apply cap
    rw [← eq,← e]
    apply sum_ach
    intro j h
    obtain ⟨ai,aj⟩ := mem_filter.mp (ha j h).1
    have div := ps (a j) ai
    rw [aj] at div
    exact pure_ach ai f (dvd_mul_of_dvd_left div _)
  · simp_rw [sum_mul]
    rw [sum_comm (s:=S.image p)]
    apply sum_le_sum
    intro i h
    rw [sum_eq_single_of_mem (p i) (mem_image_of_mem p h)]
    · simp
      exact mul_le_mul_of_nonneg_left ((ha (p i) (mem_image_of_mem p h)).2 i
        (mem_filter.mpr ⟨h,rfl⟩)) (hs i h)
    · intro j _ ne
      simp [Ne.symm ne]

/-- Exact integer packing for the original unpadded support with no assumption
on ratios, rationality, number of sizes or positivity of each individual weight. -/
theorem fixed_size (hD : 2≤D) (hl : ∀ a ∈ S, 0<a ∧ a≤D)
    (pw : ∀ a ∈ S, 0≤w a) (mass : ∑ i ∈ S, w i=1) :
    ∃ d : ℕ, 0<d ∧ d≤D*(D-1) ∧
      ∃ y ∈ convexHull ℝ (Packs S d), ∀ a ∈ S, y a=d*w a := by
  let p := fun i => i*(D/i)
  let u := fun j => ∑ i ∈ S, if p i=j then w i else 0
  have pad (i : ℕ) (h : i ∈ S) : Large D (p i) ∧ i ∣ p i :=
    pad_large (hl i h).1 (hl i h).2
  have lg : ∀ j ∈ S.image p, Large D j := by
    intro j h
    obtain ⟨i,hi,rfl⟩ := mem_image.mp h
    exact (pad i hi).1
  have up : ∀ j ∈ S.image p, 0≤u j := by
    intro j _
    apply sum_nonneg
    intro i h
    split <;> first | exact pw i h | exact le_rfl
  have mu : ∑ j ∈ S.image p, u j = 1 := by
    unfold u
    rw [sum_comm,← mass]
    apply sum_congr rfl
    intro i h
    simp [mem_image_of_mem p h]
  obtain ⟨d,dp,de,pay⟩ := dual_packing hD lg up mu
  refine ⟨d,dp,de,from_cap dp mass ?_⟩
  intro f B cap
  obtain ⟨g,cg,e⟩ := transfer p (fun i h => (pad i h).2) pw cap
  exact e.trans (pay g B cg)

#print axioms from_cap
#print axioms sum_ach
#print axioms transfer
#print axioms fixed_size

end FWLottery
