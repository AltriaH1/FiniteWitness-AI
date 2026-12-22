/-
Elimination of a common state and a measurement in the Schur-product
representation for rotation boxes. PSD is defined by a finite Gram
representation over C. Indices and the outcome alphabet are arbitrary
finite types. No strict positivity of populations is assumed.
-/
import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
noncomputable section
namespace SpinGram
open scoped ComplexConjugate
set_option maxHeartbeats 1600000

abbrev Mat (ι : Type) := ι → ι → ℂ
variable {ι α : Type}

def PSD (A : Mat ι) : Prop :=
  ∃ (β : Type) (_ : Fintype β) (X : β → ι → ℂ), ∀ i j,
    A i j = ∑ k, conj (X k i) * X k j

theorem schur {A B : Mat ι} (ha : PSD A) (hb : PSD B) :
    PSD (fun i j => A i j * B i j) := by
  obtain ⟨β,hβ,X,hX⟩ := ha
  obtain ⟨γ,hγ,Y,hY⟩ := hb
  refine ⟨β × γ,inferInstance,fun p i => X p.1 i * Y p.2 i,?_⟩
  intro i j
  simp only [hX,hY,Fintype.sum_prod_type,Finset.sum_mul,Finset.mul_sum,map_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro x _
  apply Finset.sum_congr rfl
  intro y _
  ring

theorem psd_add {A B : Mat ι} (ha : PSD A) (hb : PSD B) :
    PSD (fun i j => A i j + B i j) := by
  obtain ⟨β,hβ,X,hX⟩ := ha
  obtain ⟨γ,hγ,Y,hY⟩ := hb
  refine ⟨β ⊕ γ,inferInstance,Sum.elim X Y,?_⟩
  intro i j
  simp [Fintype.sum_sum_type,hX,hY]

theorem entry (z : ℂ) : (conj z * z).re = z.re^2+z.im^2 := by
  simp [Complex.mul_re]
  ring

theorem diag_pos {A : Mat ι} (ha : PSD A) (i : ι) :
    0 ≤ (A i i).re ∧ ((A i i).re : ℂ) = A i i := by
  obtain ⟨β,hβ,X,hX⟩ := ha
  constructor
  · rw [hX,Complex.re_sum]
    exact Finset.sum_nonneg fun _ _ => by rw [entry];positivity
  · apply Complex.ext
    · simp
    · simp [hX,Complex.im_sum,Complex.mul_im,mul_comm]

theorem null_line {A : Mat ι} (ha : PSD A) {i : ι} (h : (A i i).re = 0) (j : ι) :
    A j i = 0 ∧ A i j = 0 := by
  obtain ⟨β,hβ,X,hX⟩ := ha
  rw [hX,Complex.re_sum] at h
  have z : ∀ b, X b i = 0 := by
    intro b
    have q := (Finset.sum_eq_zero_iff_of_nonneg
      (fun k (_ : k ∈ Finset.univ) => show 0 ≤ (conj (X k i) * X k i).re by
         rw [entry]; positivity)).mp h b (Finset.mem_univ _)
    rw [entry] at q
    apply Complex.ext
    · simp only [Complex.zero_re]
      nlinarith [sq_nonneg (X b i).im]
    · simp only [Complex.zero_im]
      nlinarith [sq_nonneg (X b i).re]
  simp [hX,z]

theorem gram_one (a : ι → ℝ) : PSD (fun i j => (a i : ℂ) * (a j : ℂ)) := by
  refine ⟨Unit,inferInstance,fun _ i => (a i : ℂ),?_⟩
  intro i j
  simp

variable [Fintype ι] [DecidableEq ι] [Fintype α]

def density (A : Mat ι) : Prop :=
  PSD A ∧ (∑ i, A i i) = 1

def measurement (E : α → Mat ι) : Prop :=
  (∀ a, PSD (E a)) ∧ ∀ i j, ∑ a, E a i j = if i=j then 1 else 0

def physical (Q : α → Mat ι) : Prop :=
  ∃ (A : Mat ι) (E : α → Mat ι), density A ∧ measurement E ∧
    ∀ a i j, Q a i j = A i j * E a i j

def lifted (Q : α → Mat ι) : Prop :=
  ∃ p : ι → ℝ, (∀ i, 0 ≤ p i) ∧ ∑ i, p i = 1 ∧
    (∀ a, PSD (Q a)) ∧ ∀ i j, (∑ a, Q a i j) = if i=j then (p i : ℂ) else 0

theorem forward {Q : α → Mat ι} (h : physical Q) : lifted Q := by
  obtain ⟨A,E,⟨hA,htr⟩,⟨hE,hI⟩,eq⟩ := h
  refine ⟨fun i => (A i i).re,fun i => (diag_pos hA i).1,?_,?_,?_⟩
  · simpa [Complex.re_sum] using congrArg Complex.re htr
  · intro a
    rw [show Q a = fun i j => A i j * E a i j from funext fun i => funext (eq a i)]
    exact schur hA (hE a)
  · intro i j
    simp only [eq,← Finset.mul_sum,hI]
    by_cases h : i=j
    · subst j
      simpa using (diag_pos hA i).2.symm
    · simp [h]

omit [Fintype ι] in
theorem vanishes {Q : α → Mat ι} {p : ι → ℝ}
    (hq : ∀ a, PSD (Q a))
    (hs : ∀ i j, (∑ a, Q a i j) = if i=j then (p i : ℂ) else 0)
    {i : ι} (hi : p i = 0) (a : α) (j : ι) : Q a i j = 0 ∧ Q a j i = 0 := by
  have h : (∑ a, (Q a i i).re) = 0 := by rw [← Complex.re_sum,hs];simp [hi]
  have zz := (Finset.sum_eq_zero_iff_of_nonneg
    (fun k _ => (diag_pos (hq k) i).1)).mp h a (Finset.mem_univ _)
  exact (null_line (hq a) zz j).symm

def pop (p : ι → ℝ) (i : ι) : ℂ := (Real.sqrt (p i) : ℂ)

omit [Fintype ι] [DecidableEq ι] in
theorem pop_sq {p : ι → ℝ} (hp : ∀ i, 0 ≤ p i) (i : ι) :
    pop p i * pop p i = (p i : ℂ) := by
  unfold pop
  rw [← Complex.ofReal_mul,Real.mul_self_sqrt (hp i)]

omit [Fintype ι] [DecidableEq ι] in
theorem pop_ne {p : ι → ℝ} (hp : ∀ i, 0 ≤ p i) {i : ι} (hi : p i ≠ 0) :
    pop p i ≠ 0 := fun h => hi (by
      have e := pop_sq hp i
      simpa [h] using e.symm)

def extra [DecidableEq α] (p : ι → ℝ) (a0 a : α) (i j : ι) : ℂ :=
  if a=a0 ∧ p i=0 ∧ i=j then 1 else 0

omit [Fintype α] in
theorem extra_psd [DecidableEq α] (p : ι → ℝ) (a0 a : α) : PSD (extra p a0 a) := by
  refine ⟨ι,inferInstance,fun k i => if k=i ∧ a=a0 ∧ p i=0 then 1 else 0,?_⟩
  intro i j
  rw [Finset.sum_eq_single i]
  · by_cases e : i=j
    · subst j
      by_cases q : a=a0 ∧ p i=0 <;> simp [extra,q]
    · simp [e,extra]
  · intro k _ ne
    simp [ne]
  · simp

theorem realize [Nonempty α] {Q : α → Mat ι} (p : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hn : ∑ i, p i = 1) (hq : ∀ a, PSD (Q a))
    (hs : ∀ i j, (∑ a, Q a i j) = if i=j then (p i : ℂ) else 0) :
    ∃ E : α → Mat ι, density (fun i j => pop p i * pop p j) ∧ measurement E ∧
      ∀ a i j, Q a i j = (pop p i * pop p j) * E a i j := by
  classical
  let a0 := Classical.choice (inferInstance : Nonempty α)
  let B : Mat ι := fun i j => (pop p i)⁻¹ * (pop p j)⁻¹
  let E : α → Mat ι := fun a i j => B i j * Q a i j + extra p a0 a i j
  have hB : PSD B := by
    simpa only [B,pop,Complex.ofReal_inv] using gram_one (fun i => (Real.sqrt (p i))⁻¹)
  refine ⟨E,⟨gram_one (fun i => Real.sqrt (p i)),?_⟩,⟨?_,?_⟩,?_⟩
  · simp only [pop_sq hp,← Complex.ofReal_sum,hn,Complex.ofReal_one]
  · exact fun a => psd_add (schur hB (hq a)) (extra_psd p a0 a)
  · intro i j
    simp only [E,Finset.sum_add_distrib,← Finset.mul_sum,hs]
    by_cases e : i=j
    · subst j
      by_cases hi : p i=0
      · simp [extra,hi]
      · have x := pop_ne hp hi
        simp only [extra,hi, and_false, false_and, if_false, if_true,Finset.sum_const_zero, add_zero,B,← pop_sq hp]
        field_simp
    · simp [extra,e]
  · intro a i j
    by_cases hi : p i=0
    · simp [pop,hi,(vanishes hq hs hi a j).1]
    by_cases hj : p j=0
    · simp [pop,hj,(vanishes hq hs hj a i).2]
    have x := pop_ne hp hi
    have y := pop_ne hp hj
    simp [E,B,extra,hi]
    field_simp

theorem backward [Nonempty α] {Q : α → Mat ι} (h : lifted Q) : physical Q := by
  obtain ⟨p,hp,hn,hq,hs⟩ := h
  obtain ⟨E,hA,hE,eq⟩ := realize p hp hn hq hs
  exact ⟨_,E,hA,hE,eq⟩

theorem exact_lift [Nonempty α] (Q : α → Mat ι) : physical Q ↔ lifted Q :=
  ⟨forward,backward⟩

def response (Q : α → Mat ι) (z : ι → ℂ) (a : α) : ℂ :=
  ∑ i, ∑ j, conj (z i) * Q a i j * z j

theorem exact_data [Nonempty α] {τ : Type} (z : τ → ι → ℂ) (y : τ → α → ℂ) :
    (∃ Q : α → Mat ι, physical Q ∧ ∀ t a, response Q (z t) a = y t a) ↔
    (∃ Q : α → Mat ι, lifted Q ∧ ∀ t a, response Q (z t) a = y t a) := by
  simp only [exact_lift]

#print axioms schur
#print axioms psd_add
#print axioms diag_pos
#print axioms null_line
#print axioms gram_one
#print axioms forward
#print axioms vanishes
#print axioms realize
#print axioms backward
#print axioms exact_data
#print axioms exact_lift
end SpinGram
