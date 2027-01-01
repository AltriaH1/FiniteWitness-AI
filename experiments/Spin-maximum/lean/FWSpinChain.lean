import FWSpinSpectral
import FWSpinScores

noncomputable section
namespace FWSpin

/-- Physical coordinates in increasing down-spin number. The missing links
    vanish, so no extension beyond the range 0,...,N is specified. -/
def X (N : ℕ) (x : ℕ → ℝ) (k : ℕ) : ℝ :=
  Real.sqrt (((k:ℝ)+1)*(N-k : ℝ)) * x (k+1) +
  Real.sqrt ((k:ℝ)*(N+1-k : ℝ)) * x (k-1)

def Eigen (N : ℕ) (x : ℕ → ℝ) (t : ℝ) : Prop :=
  ∀ i ≤ N, X N x i = t*x i

theorem left_up (l : ℕ) (x : ℕ → ℝ) (i : Idx l) :
    up l i * right l x (rev l i) =
    (-1:ℝ)^i.val * (Real.sqrt ((((2*i.val:ℕ):ℝ)+1)*(((2*l+1:ℕ):ℝ)-(2*i.val:ℕ))) *
      x (2*i.val+1)) := by
  have h := Nat.le_of_lt_succ i.isLt
  rw [right, up_value, show l-(rev l i).val = i.val from Nat.sub_sub_self h,
    Nat.cast_sub h]
  push_cast
  rw [show 2*((l:ℝ)-i.val)+1 = 2*l+1-2*i.val by ring]
  ring

theorem left_dn (l : ℕ) (x : ℕ → ℝ) (i : Idx l) :
    dn l i * right l x (back l i) =
    -((-1:ℝ)^i.val * (Real.sqrt (((2*i.val:ℕ):ℝ)*(((2*l+1:ℕ):ℝ)+1-(2*i.val:ℕ))) *
      x (2*i.val-1))) := by
  by_cases h0 : i.val = 0
  · simp [dn,h0]
  have h := Nat.le_of_lt_succ i.isLt
  have ht : (-1:ℝ)^i.val = (-1)^(i.val-1) * (-1) := by
    rw [← pow_succ, Nat.sub_add_cancel (by omega)]
  rw [right, dn_value, show l-(back l i).val = i.val-1 from Nat.sub_sub_self (by omega),
    Nat.cast_sub h, ht, show 2*(i.val-1)+1 = 2*i.val-1 by omega]
  push_cast
  rw [show 2*((l:ℝ)-i.val)+2 = 2*l+1+1-2*i.val by ring]
  ring

theorem X_left (l : ℕ) (x : ℕ → ℝ) (i : Idx l) :
    act (J l) (right l x) i = left l (X (2*l+1) x) i := by
  rw [J_apply, left_up, left_dn, left, X]
  ring

theorem right_up (l : ℕ) (x : ℕ → ℝ) (i : Idx l) :
    up l i * left l x (rev l i) =
    (-1:ℝ)^(l-i.val) * (Real.sqrt (((2*(l-i.val)+1:ℕ):ℝ)*
      (((2*l+1:ℕ):ℝ)+1-(2*(l-i.val)+1:ℕ))) * x (2*(l-i.val)+1-1)) := by
  have h := Nat.le_of_lt_succ i.isLt
  rw [left, up_value, show (rev l i).val = l-i.val from rfl, Nat.add_sub_cancel]
  push_cast
  rw [Nat.cast_sub h, show 2*(l:ℝ)+1+1-(2*(l-i.val)+1) = 2*i.val+1 by ring,
    mul_comm (2*(i.val:ℝ)+1)]
  ring

theorem right_dn (l : ℕ) (x : ℕ → ℝ) (i : Idx l) :
    dn l i * left l x (back l i) =
    -((-1:ℝ)^(l-i.val) * (Real.sqrt ((((2*(l-i.val)+1:ℕ):ℝ)+1)*
      (((2*l+1:ℕ):ℝ)-(2*(l-i.val)+1:ℕ))) * x (2*(l-i.val)+1+1))) := by
  by_cases h0 : i.val = 0
  · simp [dn,h0]
  have h := Nat.le_of_lt_succ i.isLt
  rw [left, dn_value, show (back l i).val = l-i.val+1 from by
    change l-(i.val-1) = _; omega, pow_succ,
    show 2*(l-i.val+1) = 2*(l-i.val)+1+1 by omega]
  push_cast
  rw [Nat.cast_sub h, show 2*(l:ℝ)+1-(2*(l-i.val)+1) = 2*i.val by ring,
    show 2*((l:ℝ)-i.val)+1+1 = 2*(l-i.val)+2 by ring, mul_comm (2*(i.val:ℝ))]
  ring

theorem X_right (l : ℕ) (x : ℕ → ℝ) (i : Idx l) :
    act (J l) (left l x) i = right l (X (2*l+1) x) i := by
  rw [J_apply, right_up, right_dn, right, X]
  ring

theorem X_odd {l : ℕ} {x : ℕ → ℝ} {t : ℝ} (h : Eigen (2*l+1) x t) :
    EigPair l (left l x) (right l x) t := by
  constructor
  · intro i
    have hi := i.isLt
    rw [X_right, right, h _ (by omega), right]
    ring
  · intro i
    have hi := i.isLt
    rw [X_left, left, h _ (by omega), left]
    ring

theorem odd_vanish {l : ℕ} {x : ℕ → ℝ} {t : ℝ} (h : Eigen (2*l+1) x t)
    (hl : -1 < t) (ht : t < 1) {i : ℕ} (hi : i ≤ 2*l+1) : x i = 0 := by
  have hp := X_odd h
  by_cases he : i%2 = 0
  · let a : Idx l := ⟨i/2, by omega⟩
    have hh := spin_gap hp hl ht a
    rw [left, show 2*a.val = i by change 2*(i/2) = i; omega] at hh
    exact (mul_eq_zero.mp hh).resolve_left (by positivity)
  · let a : Idx l := ⟨l-i/2, by omega⟩
    have hh := spin_gap (show EigPair l (right l x) (left l x) t from ⟨hp.2,hp.1⟩) hl ht a
    rw [right, show 2*(l-a.val)+1 = i by change 2*(l-(l-i/2))+1 = i; omega] at hh
    exact (mul_eq_zero.mp hh).resolve_left (by positivity)

#print axioms left_up
#print axioms left_dn
#print axioms X_left
#print axioms right_up
#print axioms right_dn
#print axioms X_right
#print axioms X_odd
#print axioms odd_vanish

end FWSpin
