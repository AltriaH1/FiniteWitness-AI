import FWSpinOrthogonal
import FWSpinPadding
import FWSpinScaled

noncomputable section
namespace FWSpin

def target (s : ℕ) : ℝ := (999/1000 * C s)^2
def cost (s m : ℕ) : ℝ := loCap s m * hiCap s m

theorem cost_pos (s m : ℕ) : 0 < cost s m :=
  mul_pos (loCap_positive _ _) (hiCap_positive _ _)

theorem cost_le (s m : ℕ) : cost s m ≤ 1 := by
  unfold cost loCap hiCap
  split_ifs <;> first | omega | norm_num

theorem cost_five {s m : ℕ} (hs : 2 ≤ s) (hm : m ≠ s) : cost s m ≤ 5/8 := by
  unfold cost loCap hiCap
  split_ifs <;> first | omega | norm_num

theorem cost_three {m : ℕ} (hm : m ≠ 1) : cost 1 m ≤ 3/4 := by
  unfold cost loCap hiCap
  split_ifs <;> first | omega | norm_num

theorem cost_small {m : ℕ} (hm : 1 < m) : cost 1 m ≤ 29/40 := by
  unfold cost loCap hiCap
  split_ifs <;> first | omega | norm_num

theorem cost_bound {s m n : ℕ} (hs : 1 ≤ s) (hm : m ≠ s)
    (hex : ¬(s = 1 ∧ m = 0 ∧ n = 1)) : cost s m * cost s n * K s ≤ target s := by
  rcases hs.eq_or_lt with h | h
  · subst s
    have hx : cost 1 m * cost 1 n ≤ 29/40 := by
      by_cases hn : n = 1
      · have hp : 1 < m := by omega
        exact (mul_le_of_le_one_right (cost_pos _ _).le (cost_le _ _)).trans (cost_small hp)
      · apply (mul_le_mul (cost_three hm) (cost_three hn) (cost_pos _ _).le (by norm_num)).trans
        norm_num
    apply (mul_le_mul_of_nonneg_right hx (K_pos _).le).trans
    norm_num [target, C]
  · apply le_trans _ (C_margin s hs).le
    apply mul_le_mul_of_nonneg_right _ (K_pos s).le
    exact (mul_le_of_le_one_right (cost_pos _ _).le (cost_le _ _)).trans (cost_five h hm)

theorem ordinary {s m n : ℕ} (hs : 1 ≤ s) (hm : m ≤ 2*s) (hn : n ≤ 2*s)
    (h : m ≠ s) (hex : ¬(s = 1 ∧ m = 0 ∧ n = 1)) (l : ℕ) :
    Bound (U l) (diag s l m n) (diag s l n m) (target s) := by
  have hm0 := (loCap_positive s m).le
  have hn0 := (hiCap_positive s n).le
  refine cap_product (U_contract l) (by positivity)
    (diag_cap hs hn l m) (diag_cap hs hm l n) ?_
  apply le_trans _ (cost_bound hs h hex)
  unfold cost
  have hsq := Real.sq_sqrt (K_pos s).le
  apply le_of_eq
  calc
    _ = loCap s m * hiCap s m * (loCap s n * hiCap s n) * Real.sqrt (K s)^2 := by ring
    _ = _ := by rw [hsq]

theorem exceptional (l : ℕ) :
    Bound (U l) (diag 1 l 0 1) (diag 1 l 1 0) (target 1) := by
  have hk : (K 1 : ℝ) = 3 := by norm_num
  cases l with
  | zero =>
    refine cap_product (U_contract 0) (a := 0) le_rfl ?_
      (diag_cap (by decide : 1 ≤ 1) (by decide : 0 ≤ 2*1) 0 1) ?_
    · intro i
      rw [diag_sq, show i.val = 0 by have := i.isLt; omega,
        low_negative (by decide : 0 < 1), zero_mul]
    · rw [zero_mul]
      exact sq_nonneg _
  | succ l =>
    let p : Idx (l+1) := ⟨1, by omega⟩
    let a := 3/4 * Real.sqrt (K 1)
    let c := Real.sqrt (K 1)
    have hc : 0 < c := Real.sqrt_pos.mpr (K_pos _)
    have ha : 0 < a := mul_pos (by norm_num) hc
    refine scaled_caps (U_contract (l+1)) p 0 (w := 7/8) (z := 3/4)
      (y := (999/1000)^2) ha hc (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) ?_ ?_ ?_ ?_ ?_ ?_
    · unfold a c target
      rw [mul_assoc _ _ (Real.sqrt (K 1)), mul_assoc (3/4 : ℝ), Real.mul_self_sqrt (K_pos _).le, hk]
      norm_num [C, Real.mul_self_sqrt (K_pos 1).le]
    · simpa [a, loCap, hiCap] using
        diag_cap (by decide : 1 ≤ 1) (by decide : 1 ≤ 2*1) (l+1) 0 p
    · intro i hi
      have hp : i.val ≠ 1 := fun h => hi (Fin.ext h)
      have hb : low 1 0 i.val ≤ 21/32 := by
        by_cases h : i.val = 0
        · rw [h, low_negative (by decide : 0 < 1)]
          norm_num
        rw [low]
        split
        · exact B_except (by omega) (by rw [show K 1 = 3 from rfl, add_zero])
        · norm_num
      rw [diag_sq]
      apply le_trans (mul_le_mul hb (H_cap 1 (l+1-i.val)) (high_pos 1 1 _).le (by norm_num))
      unfold a
      exact le_of_eq (by ring)
    · simpa [c, loCap, hiCap] using
        diag_cap (by decide : 1 ≤ 1) (by decide : 0 ≤ 2*1) (l+1) 1 (0 : Idx (l+1))
    · intro i hi
      have hp : 1 ≤ i.val := by
        have hn : i.val ≠ 0 := fun h => hi (Fin.ext h)
        omega
      have hb := low_tail (by decide : 1 ≤ 1) le_rfl hp
      rw [show K 1 = 3 from rfl, B_3] at hb
      rw [diag_sq]
      have hh := high_cap (by decide : 0 ≤ 2*1) (l+1-i.val)
      rw [hiCap, if_pos (by decide), one_mul] at hh
      exact mul_le_mul (hb.trans (by norm_num)) hh (high_pos _ _ _).le (by norm_num)
    · exact kernel_one_bound l

theorem away {s m n : ℕ} (hs : 1 ≤ s) (hm : m ≤ 2*s) (hn : n ≤ 2*s)
    (h : m ≠ s) (l : ℕ) :
    Bound (U l) (diag s l m n) (diag s l n m) (target s) := by
  by_cases hex : s = 1 ∧ m = 0 ∧ n = 1
  · rcases hex with ⟨rfl, rfl, rfl⟩
    exact exceptional l
  exact ordinary hs hm hn h hex l

theorem off_center {s m n : ℕ} (hs : 1 ≤ s) (hm : m ≤ 2*s) (hn : n ≤ 2*s)
    (h : m ≠ s ∨ n ≠ s) (l : ℕ) :
    Bound (U l) (diag s l m n) (diag s l n m) (target s) := by
  rcases h with h | h
  · exact away hs hm hn h l
  have hsym : (fun j i => U l i j) = U l := funext fun j => funext fun i => U_sym i j
  have hv := bound_reverse (show 0 ≤ target s from sq_nonneg _) (away hs hn hm h l)
  rwa [hsym] at hv

#print axioms cost_pos
#print axioms cost_le
#print axioms cost_five
#print axioms cost_three
#print axioms cost_small
#print axioms cost_bound
#print axioms ordinary
#print axioms exceptional
#print axioms away
#print axioms off_center

end FWSpin
