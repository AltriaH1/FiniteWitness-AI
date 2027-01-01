import FWSpinSites

noncomputable section
namespace FWSpin

open Finset

/-- Gather the entries with a fixed shifted residue. The vacant first entry is zero. -/
def pull {M : ℕ} (s m l : ℕ) (x : Idx M → ℝ) (a : Idx l) : ℝ := by
  classical
  exact ∑ i, if At s m a.val i.val then x i else 0

theorem pull_at {M s m l : ℕ} (x : Idx M → ℝ) {a : Idx l} {i : Idx M}
    (h : At s m a.val i.val) : pull s m l x a = x i := by
  classical
  unfold pull
  rw [sum_eq_single_of_mem i (mem_univ _), if_pos h]
  exact fun j _ hj => if_neg fun hj' => hj (Fin.ext (hit_unique hj' h))

theorem pull_none {M s m l : ℕ} (x : Idx M → ℝ) {a : Idx l}
    (h : ¬ ∃ i : Idx M, At s m a.val i.val) : pull s m l x a = 0 := by
  classical
  exact sum_eq_zero fun i _ => if_neg fun hi => h ⟨i,hi⟩

theorem pull_square {M : ℕ} (s m l : ℕ) (x : Idx M → ℝ) (a : Idx l) :
    pull s m l (fun i => x i ^ 2) a = pull s m l x a ^ 2 := by
  by_cases he : ∃ i : Idx M, At s m a.val i.val
  · obtain ⟨i,hi⟩ := he
    rw [pull_at _ hi, pull_at _ hi]
  · rw [pull_none _ he, pull_none _ he, zero_pow (by decide : 2 ≠ 0)]

theorem pull_sum {M s l m n : ℕ} (h : Aligned M s l m n) (x : Idx M → ℝ) :
    ∑ a, pull s m l x a = ∑ i, if res s i.val = m then x i else 0 := by
  classical
  unfold pull
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  by_cases hi : res s i.val = m
  · obtain ⟨a,ha⟩ := res_hit h i hi
    rw [if_pos hi, sum_eq_single_of_mem a (mem_univ _), if_pos ha]
    exact fun b _ hb => if_neg fun hb' => hb (Fin.ext (hit_index hb' ha))
  · rw [if_neg hi]
    exact sum_eq_zero fun a _ => if_neg fun ha => hi (hit_res h.2.1 ha)

def portion {M : ℕ} (s m : ℕ) (x : Idx M → ℝ) : ℝ :=
  ∑ i, if res s i.val = m then x i ^ 2 else 0

theorem pull_energy {M s l m n : ℕ} (h : Aligned M s l m n) (x : Idx M → ℝ) :
    energy (pull s m l x) = portion s m x := by
  unfold energy portion
  rw [← pull_sum h]
  exact sum_congr rfl fun a _ => (pull_square s m l x a).symm

abbrev Label (M s : ℕ) := Fin (min (K s) (M+s+1))

theorem label_aligned {M s : ℕ} (m : Label M s) :
    Aligned M s (spanLen M s m.val) m.val (other M s m.val) :=
  aligned (Nat.lt_min.mp m.isLt).1 (Nat.le_of_lt_succ (Nat.lt_min.mp m.isLt).2)

def partner {M s : ℕ} (m : Label M s) : Label M s :=
  ⟨other M s m.val, lt_min (Nat.mod_lt _ (K_nat _))
    (Nat.lt_succ_of_le (le_trans (Nat.mod_le _ _) (Nat.sub_le _ _)))⟩

theorem partner_twice (M s : ℕ) : Function.Involutive (@partner M s) := by
  intro m
  have h := label_aligned m
  apply Fin.ext
  change (M+s-other M s m.val) % K s = m.val
  rw [show M+s-other M s m.val = K s*spanLen M s m.val + m.val from by
      have := h.1; omega, Nat.mul_add_mod, Nat.mod_eq_of_lt h.2.1]

theorem sum_parts {M : ℕ} (s : ℕ) (x : Idx M → ℝ) :
    ∑ m : Label M s, portion s m.val x = energy x := by
  unfold portion energy
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  have hr : res s i.val < min (K s) (M+s+1) :=
    lt_min (Nat.mod_lt _ (K_nat _)) (lt_of_le_of_lt (Nat.mod_le _ _) (by
      have := i.isLt; omega))
  let r : Label M s := ⟨_,hr⟩
  rw [sum_eq_single_of_mem r (mem_univ _), if_pos (show res s i.val = r.val from rfl)]
  exact fun m _ hm => if_neg fun he => hm (Fin.ext he.symm)

theorem sum_partners {M : ℕ} (s : ℕ) (x : Idx M → ℝ) :
    ∑ m : Label M s, portion s (partner m).val x = energy x := by
  let e := Function.Involutive.toPerm (@partner M s) (partner_twice M s)
  exact (Equiv.sum_comp e (fun m : Label M s => portion s m.val x)).trans (sum_parts s x)

#print axioms pull_at
#print axioms pull_none
#print axioms pull_square
#print axioms pull_sum
#print axioms pull_energy
#print axioms label_aligned
#print axioms partner_twice
#print axioms sum_parts
#print axioms sum_partners

end FWSpin
