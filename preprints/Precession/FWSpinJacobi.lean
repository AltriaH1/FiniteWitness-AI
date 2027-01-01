import FWSpinRoot

noncomputable section
namespace FWSpin

open Finset

/-- The cross part of twice the x angular momentum in the rephased, reversed basis. -/
def J (l : ℕ) (i j : Idx l) : ℝ :=
  (if i.val+j.val = l then up l i else 0) -
  (if i.val+j.val = l+1 then dn l i else 0)

theorem J_sym (l : ℕ) (i j : Idx l) : J l i j = J l j i := by
  have hi := i.isLt
  have hj := j.isLt
  rw [J, J, Nat.add_comm j.val]
  congr 1
  · split
    next h =>
      rw [up_value, up_value, show l-i.val = j.val by omega,
        show l-j.val = i.val by omega, mul_comm]
    next => rfl
  · split
    next h =>
      rw [dn_value, dn_value, Nat.cast_sub (by omega : i.val ≤ l),
        Nat.cast_sub (by omega : j.val ≤ l)]
      congr 1
      have he : (i.val : ℝ) + j.val = l+1 := by exact_mod_cast h
      rw [show (l:ℝ) = i.val+j.val-1 by linarith only [he]]
      ring
    next => rfl

theorem J_apply (l : ℕ) (x : Idx l → ℝ) (i : Idx l) :
    act (J l) x i = up l i * x (rev l i) - dn l i * x (back l i) := by
  unfold act J
  simp_rw [sub_mul, ite_mul, zero_mul]
  rw [sum_sub_distrib]
  have hi := i.isLt
  congr 1
  · rw [sum_eq_single_of_mem (rev l i) (mem_univ _), if_pos (by
      change i.val + (l-i.val) = l; omega)]
    intro j _ hj
    exact if_neg fun h => hj (Fin.ext (by change j.val = l-i.val; omega))
  · by_cases h0 : i.val = 0
    · simp [dn, h0]
    · rw [sum_eq_single_of_mem (back l i) (mem_univ _), if_pos (by
        change i.val + (l-(i.val-1)) = l+1; omega)]
      intro j _ hj
      exact if_neg fun h => hj (Fin.ext (by change j.val = l-(i.val-1); omega))

theorem J_root (l : ℕ) (i : Idx l) : act (J l) (u l) i = u l i := by
  rw [J_apply, up, dn, div_mul_cancel₀ _ (u_pos _ _).ne', div_mul_cancel₀ _ (u_pos _ _).ne']
  ring

def L (l : ℕ) (i j : Idx l) : ℝ := act (J l) (U l j) i

theorem L_formula (l : ℕ) (i j : Idx l) :
    L l i j = u l i * u l j *
      ((2*i.val+1 : ℝ) / (2*i.val+1-2*j.val) - 2*i.val / (2*i.val-1-2*j.val)) := by
  have h := Nat.le_of_lt_succ i.isLt
  have hr : U l j (rev l i) = u l j * u l (rev l i) / den j.val i.val := by
    rw [U, kernel, show l-(rev l i).val = i.val from Nat.sub_sub_self h]
    rfl
  have ha : up l i * U l j (rev l i) =
      u l i * u l j * ((2*i.val+1 : ℝ) / (2*i.val+1-2*j.val)) := by
    rw [hr, up, den]
    have h1 := u_pos l (rev l i)
    have h2 := den_ne j.val i.val
    unfold den at h2
    field_simp
    ring
  rw [L, J_apply, ha, mul_sub]
  congr 1
  by_cases h0 : i.val = 0
  · simp [dn,h0]
  have hb : U l j (back l i) = u l j * u l (back l i) / (2*i.val-1-2*j.val) := by
    rw [U, kernel, show l-(back l i).val = i.val-1 from Nat.sub_sub_self (by omega), den,
      Nat.cast_sub (by omega : 1 ≤ i.val), Nat.cast_one,
      show 2*((i.val:ℝ)-1)+1 = 2*i.val-1 by ring]
    rfl
  rw [hb, dn]
  have h1 := u_pos l (back l i)
  have h2 := den_ne j.val (i.val-1)
  rw [den, Nat.cast_sub (by omega : 1 ≤ i.val), Nat.cast_one,
    show 2*((i.val:ℝ)-1)+1 = 2*i.val-1 by ring] at h2
  field_simp
  ring

theorem L_value (l : ℕ) (i j : Idx l) :
    L l i j = u l i * u l j * ((2*i.val+2*j.val+1:ℝ)/(1-4*((i.val:ℝ)-j.val)^2)) := by
  rw [L_formula]
  congr 1
  have a := den_ne j.val i.val
  have b := den_ne i.val j.val
  unfold den at a b
  rw [show 1-4*((i.val:ℝ)-j.val)^2 =
      (2*i.val+1-2*j.val)*(2*j.val+1-2*i.val:ℝ) by ring,
    show 2*(i.val:ℝ)-1-2*j.val = -(2*j.val+1-2*i.val:ℝ) by ring, div_neg]
  field_simp
  ring

theorem L_sym (l : ℕ) (i j : Idx l) : L l i j = L l j i := by
  rw [L_value, L_value, mul_comm (u l i), add_comm (2*(i.val:ℝ)) (2*j.val),
    sub_sq_comm (i.val:ℝ)]

theorem L_negative (l : ℕ) (i j : Idx l) (h : i ≠ j) : L l i j < 0 := by
  have ht : 1 ≤ ((i.val:ℝ)-j.val)^2 := by
    rcases lt_or_gt_of_ne (show i.val ≠ j.val from fun he => h (Fin.ext he)) with ht | ht
    · have hx : (i.val:ℝ) + 1 ≤ j.val := by exact_mod_cast (Nat.succ_le_of_lt ht)
      rw [sub_sq_comm]
      exact le_trans (by norm_num : (1:ℝ) ≤ 1^2)
        (pow_le_pow_left₀ (by norm_num) (by linarith only [hx]) 2)
    · have hx : (j.val:ℝ) + 1 ≤ i.val := by exact_mod_cast (Nat.succ_le_of_lt ht)
      exact le_trans (by norm_num : (1:ℝ) ≤ 1^2)
        (pow_le_pow_left₀ (by norm_num) (by linarith only [hx]) 2)
  rw [L_value]
  exact mul_neg_of_pos_of_neg (mul_pos (u_pos _ _) (u_pos _ _))
    (div_neg_of_pos_of_neg (by positivity) (by linarith only [ht]))

theorem L_apply (l : ℕ) (x : Idx l → ℝ) (i : Idx l) :
    act (L l) x i = act (J l) (act (U l) x) i := by
  unfold L act
  simp_rw [sum_mul, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun j _ => sum_congr rfl fun k _ => ?_
  rw [U_sym k j, mul_assoc]

theorem L_apply_rev (l : ℕ) (x : Idx l → ℝ) (i : Idx l) :
    act (L l) x i = act (U l) (act (J l) x) i := by
  change (∑ j, L l i j * x j) = _
  simp_rw [L_sym l i]
  unfold L act
  simp_rw [sum_mul, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun j _ => sum_congr rfl fun k _ => ?_
  rw [J_sym l k j]
  ring

theorem L_root (l : ℕ) (i : Idx l) : act (L l) (u l) i = u l i := by
  rw [L_apply, show act (U l) (u l) = u l from funext (U_root l), J_root]

#print axioms J_sym
#print axioms J_apply
#print axioms J_root
#print axioms L_formula
#print axioms L_value
#print axioms L_sym
#print axioms L_negative
#print axioms L_apply
#print axioms L_apply_rev
#print axioms L_root

end FWSpin
