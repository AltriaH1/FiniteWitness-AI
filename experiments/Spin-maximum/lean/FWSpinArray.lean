import FWSpinChain

noncomputable section
namespace FWSpin

open Finset

abbrev Arr := ℕ → ℕ → ℝ
def op (N : ℕ) (A : Arr) (x : ℕ → ℝ) (i : ℕ) : ℝ :=
  ∑ j ∈ range (N+1), A i j * x j
def form (N : ℕ) (A : Arr) (x : ℕ → ℝ) : ℝ :=
  ∑ i ∈ range (N+1), x i * op N A x i
def pin (s : ℕ) (A : Arr) : Arr :=
  fun i j => if i ≡ j [MOD K s] then A i j else 0

def evenSite {l : ℕ} (i : Idx l) := 2*i.val
def oddSite {l : ℕ} (j : Idx l) := 2*(l-j.val)+1

def oddS (l : ℕ) : Arr := fun i j =>
  if i%2 = j%2 then 0 else
  (-1:ℝ)^(i/2) * (-1:ℝ)^(j/2) *
    (if i%2 = 0 then kernel l (i/2) (l-j/2) else kernel l (j/2) (l-i/2))

structure Encodes (l : ℕ) (A : Arr) (V : Idx l → Idx l → ℝ) : Prop where
  ee : ∀ i j : Idx l, A (evenSite i) (evenSite j) = 0
  oo : ∀ i j : Idx l, A (oddSite i) (oddSite j) = 0
  eo : ∀ i j : Idx l, A (evenSite i) (oddSite j) =
    (-1:ℝ)^i.val * (-1:ℝ)^(l-j.val) * V i j
  oe : ∀ i j : Idx l, A (oddSite j) (evenSite i) = A (evenSite i) (oddSite j)

theorem odd_encodes (l : ℕ) : Encodes l (oddS l) (U l) := by
  constructor <;> intro i j
  · unfold evenSite oddS
    rw [if_pos (by omega)]
  · unfold oddSite oddS
    rw [if_pos (by omega)]
  · unfold evenSite oddSite oddS
    have h := Nat.le_of_lt_succ j.isLt
    rw [if_neg (by omega), if_pos (by omega),
      show 2*i.val/2 = i.val by omega, show (2*(l-j.val)+1)/2 = l-j.val by omega,
      Nat.sub_sub_self h, U]
  · unfold evenSite oddSite oddS
    rw [if_neg (by omega), if_neg (by omega), if_neg (by omega), if_pos (by omega),
      mul_comm ((-1:ℝ)^((2*(l-j.val)+1)/2))]

theorem pin_encodes (l s : ℕ) : Encodes l (pin s (oddS l)) (filtered l s) := by
  have h := odd_encodes l
  constructor <;> intro i j <;> unfold pin
  · rw [h.ee]
    simp
  · rw [h.oo]
    simp
  · rw [h.eo, filtered, evenSite, oddSite, mul_ite, mul_zero]
  · rw [h.oe]
    by_cases he : evenSite i ≡ oddSite j [MOD K s]
    · rw [if_pos he.symm, if_pos he]
    · rw [if_neg (fun he' => he (Nat.ModEq.symm he')), if_neg he]

theorem even_odd_sum (l : ℕ) (f : ℕ → ℝ) :
    ∑ i ∈ range (2*l+1+1), f i =
    (∑ i : Idx l, f (evenSite i)) + ∑ j : Idx l, f (oddSite j) := by
  unfold evenSite oddSite
  rw [show 2*l+1+1 = 2*(l+1) by omega, parity_split,
    Fin.sum_univ_eq_sum_range (fun i => f (2*i)) (l+1),
    Fin.sum_univ_eq_sum_range (fun j => f (2*(l-j)+1)) (l+1),
    mirror l (fun j => f (2*j+1))]

theorem op_even {l : ℕ} {A : Arr} {V : Idx l → Idx l → ℝ}
    (h : Encodes l A V) (x : ℕ → ℝ) (i : Idx l) :
    op (2*l+1) A x (evenSite i) = (-1:ℝ)^i.val * act V (right l x) i := by
  rw [op, even_odd_sum]
  simp_rw [h.ee, zero_mul, sum_const_zero, zero_add]
  rw [act, mul_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [h.eo, right, oddSite]
  ring

theorem op_odd {l : ℕ} {A : Arr} {V : Idx l → Idx l → ℝ}
    (h : Encodes l A V) (x : ℕ → ℝ) (j : Idx l) :
    op (2*l+1) A x (oddSite j) =
      (-1:ℝ)^(l-j.val) * act (fun b a => V a b) (left l x) j := by
  rw [op, even_odd_sum]
  simp_rw [h.oo, zero_mul, sum_const_zero, add_zero]
  rw [act, mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [h.oe, h.eo, left, evenSite]
  ring

theorem op_form {l : ℕ} {A : Arr} {V : Idx l → Idx l → ℝ}
    (h : Encodes l A V) (x : ℕ → ℝ) :
    form (2*l+1) A x = 2 * ∑ i, left l x i * act V (right l x) i := by
  rw [form, even_odd_sum]
  conv_rhs => rw [two_mul]
  congr 1
  · refine sum_congr rfl fun i _ => ?_
    rw [op_even h, left, evenSite]
    ring
  · have ht : ∀ j, x (oddSite j) * op (2*l+1) A x (oddSite j) =
        right l x j * act (fun b a => V a b) (left l x) j := by
      intro j
      rw [op_odd h, right, oddSite]
      ring
    simp_rw [ht, act, mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring

theorem pin_odd_form (l s : ℕ) (x : ℕ → ℝ) :
    form (2*l+1) (pin s (oddS l)) x = oddForm s l x := op_form (pin_encodes l s) x

theorem odd_spectral {l : ℕ} {x : ℕ → ℝ} {t e : ℝ} (h : Eigen (2*l+1) x t)
    (he : e^2=1) (ht : 0 ≤ e*t) {i : ℕ} (hi : i ≤ 2*l+1) :
    op (2*l+1) (oddS l) x i = e*x i := by
  have hp := X_odd h
  by_cases ha : i%2 = 0
  · let a : Idx l := ⟨i/2, by omega⟩
    have hx : i = evenSite a := by change i = 2*(i/2); omega
    rw [hx, op_even (odd_encodes l), polar_sign hp he ht, left, evenSite]
    have hr : ((-1:ℝ)^a.val)^2=1 := by rw [← pow_mul, mul_comm a.val, pow_mul]; norm_num
    linarith only [congrArg (fun z => z*e*x (2*a.val)) hr]
  · let a : Idx l := ⟨l-i/2, by omega⟩
    have hx : i = oddSite a := by change i = 2*(l-(l-i/2))+1; omega
    have hr : ((-1:ℝ)^(l-a.val))^2=1 := by
      rw [← pow_mul, mul_comm (l-a.val), pow_mul]
      norm_num
    have hrp : EigPair l (right l x) (left l x) t := ⟨hp.2,hp.1⟩
    rw [hx, op_odd (odd_encodes l), show (fun b c => U l c b) = U l from
      funext fun b => funext fun c => U_sym c b, polar_sign hrp he ht, right, oddSite]
    linarith only [congrArg (fun z => z*e*x (2*(l-a.val)+1)) hr]

#print axioms odd_encodes
#print axioms pin_encodes
#print axioms even_odd_sum
#print axioms op_even
#print axioms op_odd
#print axioms op_form
#print axioms pin_odd_form
#print axioms odd_spectral

end FWSpin
