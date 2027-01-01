import FWBatchAngular
import FWBatchMarginal

noncomputable section
namespace FWBatch
open Finset
set_option maxHeartbeats 1900000

theorem angular_symmetric (n : ℕ) (i j : Fin (n+1)) :
    angular n i j = angular n j i := by
  by_cases h : i=j
  · rw [h]
  have g (x y : Fin (n+1)) (u : y.val=x.val+1) : east n x=west n y := by
    unfold east west
    rw [u,Nat.cast_add,Nat.cast_one]
    ring
  unfold angular
  rw [if_neg h,if_neg (Ne.symm h)]
  by_cases a : j.val=i.val+1
  · rw [g i j a,if_pos a,if_pos a.symm,if_neg (show j.val+1≠i.val by omega),
      if_neg (show i.val≠j.val+1 by omega)]
    ring
  by_cases b : i.val=j.val+1
  · rw [g j i b,if_pos b,if_pos b.symm,if_neg a,if_neg (Ne.symm a)]
    ring
  rw [if_neg a,if_neg b,if_neg (Ne.symm a),if_neg (Ne.symm b)]

theorem angular_action (n : ℕ) (i : Fin (n+1)) (f : ℕ → ℝ) :
    ∑ j, angular n i j * f j.val =
      east n i * (f i.val - f (i.val+1)) +
      west n i * (f i.val - f (i.val-1)) := by
  have right :
      ∑ j : Fin (n+1), (if j.val=i.val+1 then east n i else 0)*f j.val =
        east n i * f (i.val+1) := by
    by_cases h : i.val=n
    · simp [east,h]
    let k : Fin (n+1) := ⟨i.val+1,by omega⟩
    have a (j : Fin (n+1)) : j.val=i.val+1 ↔ j=k :=
      ⟨fun e => Fin.ext e,fun e => by rw [e]⟩
    simp [a,ite_mul,k]
  have left :
      ∑ j : Fin (n+1), (if j.val+1=i.val then west n i else 0)*f j.val =
        west n i * f (i.val-1) := by
    by_cases h : i.val=0
    · simp [west,h]
    let k : Fin (n+1) := ⟨i.val-1,by omega⟩
    have a (j : Fin (n+1)) : j.val+1=i.val ↔ j=k := by
      have hk : k.val=i.val-1 := rfl
      rw [Fin.ext_iff]
      omega
    simp [a,ite_mul,k]
  simp only [angular,sub_mul,sum_sub_distrib]
  rw [right,left]
  simp [ite_mul]
  ring

def chooseR (k i : ℕ) : ℝ := i.choose k

theorem choose_back (k i : ℕ) :
    (i:ℝ)*(chooseR (k+1) i - chooseR (k+1) (i-1)) =
      (k+1:ℝ) * chooseR (k+1) i := by
  cases i with
  | zero => simp [chooseR]
  | succ j =>
    have h := congrArg Nat.cast (α:=ℕ) (β:=ℝ) (Nat.succ_mul_choose_eq j k)
    push_cast at h
    simp only [chooseR,Nat.succ_sub_one,Nat.cast_succ]
    simp only [Nat.choose_succ_succ,Nat.cast_add] at h ⊢
    linarith

theorem choose_raise (k i : ℕ) :
    (k+1:ℝ)*chooseR (k+1) i = ((i:ℝ)-k)*chooseR k i := by
  unfold chooseR
  by_cases h : k ≤ i
  · have z := congrArg Nat.cast (α:=ℕ) (β:=ℝ) (Nat.choose_succ_right_eq i k)
    rw [Nat.cast_mul,Nat.cast_mul,Nat.cast_sub h,Nat.cast_add,Nat.cast_one] at z
    linarith
  · simp [Nat.choose_eq_zero_of_lt (show i<k by omega),
      Nat.choose_eq_zero_of_lt (show i<k+1 by omega)]

def shell (k : ℕ) : ℝ := k*(k+1:ℝ)
def lowering (n k : ℕ) : ℝ := (k+1:ℝ)*(n-k:ℝ)

theorem angular_newton (n k : ℕ) (i : Fin (n+1)) :
    ∑ j, angular n i j * chooseR (k+1) j.val =
      shell (k+1)*chooseR (k+1) i.val - lowering n k * chooseR k i.val := by
  rw [angular_action]
  have z : chooseR (k+1) (i.val+1) = chooseR k i.val + chooseR (k+1) i.val := by
    simp [chooseR,Nat.choose_succ_succ']
  rw [z]
  unfold east west shell lowering
  push_cast
  linear_combination ((n:ℝ)+1-i.val) * choose_back k i.val +
    ((n:ℝ)-1-i.val-k) * choose_raise k i.val

theorem angular_zero (n : ℕ) (i : Fin (n+1)) :
    ∑ j, angular n i j * chooseR 0 j.val = 0 := by
  rw [angular_action]
  simp [chooseR]

def nc (n l : ℕ) : ℕ → ℝ
  | 0 => 1
  | k+1 => (shell k-shell l)*nc n l k/lowering n k

theorem coefficient_step (n l k : ℕ) (hk : k<n) :
    nc n l (k+1)*lowering n k = (shell k-shell l)*nc n l k := by
  have b : 0 < (n:ℝ)-k := sub_pos.mpr (by exact_mod_cast hk)
  have p : 0 < lowering n k := by unfold lowering; positivity
  rw [nc,div_mul_cancel₀ _ p.ne']

def shape (n l i : ℕ) : ℝ := ∑ k ∈ range (l+1), nc n l k * chooseR k i

theorem shape_zero (n l : ℕ) : shape n l 0=1 := by
  rw [shape,sum_range_succ']
  simp [chooseR,nc]

theorem shape_eigen (n l : ℕ) (hl : l≤n) (i : Fin (n+1)) :
    ∑ j, angular n i j * shape n l j.val = shell l * shape n l i.val := by
  have u (k : ℕ) :
      ∑ j, angular n i j * (nc n l k * chooseR k j.val) =
      nc n l k * (∑ j, angular n i j * chooseR k j.val) := by
    rw [mul_sum]
    apply sum_congr rfl
    intro j _
    ring
  let T := fun k => (shell k-shell l)*nc n l k * chooseR k i.val
  have gap (k : ℕ) (hk : k<l) :
      nc n l (k+1) * (∑ j, angular n i j * chooseR (k+1) j.val)
        - shell l * (nc n l (k+1) * chooseR (k+1) i.val) = T (k+1)-T k := by
    rw [angular_newton]
    unfold T
    linear_combination -chooseR k i.val * coefficient_step n l k (by omega)
  have head : nc n l 0 * (∑ j, angular n i j * chooseR 0 j.val)
      - shell l * (nc n l 0 * chooseR 0 i.val) = T 0 := by
    rw [angular_zero]
    simp [T,shell,mul_assoc]
  simp only [shape,mul_sum]
  rw [sum_comm]
  simp_rw [u]
  apply sub_eq_zero.mp
  rw [← sum_sub_distrib,sum_range_succ',head]
  have rest : (∑ k ∈ range l, (nc n l (k+1) * (∑ j, angular n i j * chooseR (k+1) j.val)
        - shell l * (nc n l (k+1) * chooseR (k+1) i.val))) =
      ∑ k ∈ range l, (T (k+1)-T k) := by
    exact sum_congr rfl (fun k h => gap k (mem_range.mp h))
  rw [rest,sum_range_sub,sub_add_cancel]
  simp [T]

#print axioms angular_symmetric
#print axioms angular_action
#print axioms choose_back
#print axioms choose_raise
#print axioms angular_newton
#print axioms angular_zero
#print axioms coefficient_step
#print axioms shape_zero
#print axioms shape_eigen

end FWBatch
