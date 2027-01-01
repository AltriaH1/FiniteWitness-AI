import FWSpinCenter
import Mathlib.Data.Nat.ModEq

noncomputable section
namespace FWSpin

def res (s i : ℕ) := (i+s) % K s
def spanLen (M s m : ℕ) := (M+s-m) / K s
def other (M s m : ℕ) := (M+s-m) % K s

def Aligned (M s l m n : ℕ) : Prop :=
  M+s = K s*l + m+n ∧ m < K s ∧ n < K s

def At (s m a i : ℕ) : Prop := i+s = K s*a+m

theorem K_nat (s : ℕ) : 0 < K s := by unfold K; omega

theorem aligned {M s m : ℕ} (hm : m < K s) (ht : m ≤ M+s) :
    Aligned M s (spanLen M s m) m (other M s m) := by
  have hp := Nat.mod_add_div (M+s-m) (K s)
  exact ⟨by unfold spanLen other; omega, hm, Nat.mod_lt _ (K_nat s)⟩

theorem aligned_symm {M s l m n : ℕ} (h : Aligned M s l m n) : Aligned M s l n m := by
  obtain ⟨h,hm,hn⟩ := h
  exact ⟨by omega,hn,hm⟩

theorem sub_position {M s l m n a i : ℕ} (h : Aligned M s l m n)
    (ha : a ≤ l) (hit : At s m a i) : M-i = K s*(l-a)+n := by
  rw [Nat.mul_sub_left_distrib]
  have he := h.1
  have hle := Nat.mul_le_mul_left (K s) ha
  unfold At at hit
  omega

theorem hit_unique {s m a i j : ℕ} (hi : At s m a i) (hj : At s m a j) :
    i = j := by unfold At at *; omega

theorem hit_index {s m a b i : ℕ} (ha : At s m a i) (hb : At s m b i) :
    a = b := by
  apply Nat.eq_of_mul_eq_mul_left (K_nat s)
  unfold At at *
  omega

theorem hit_res {s m a i : ℕ} (hm : m < K s) (hit : At s m a i) : res s i = m := by
  rw [res, hit, Nat.mul_add_mod, Nat.mod_eq_of_lt hm]

theorem res_hit {M s l m n : ℕ} (h : Aligned M s l m n) (i : Idx M)
    (hi : res s i.val = m) : ∃ a : Idx l, At s m a.val i.val := by
  have he := Nat.mod_add_div (i.val+s) (K s)
  unfold res at hi
  have hc := h.1
  have hn := h.2.2
  have ha : (i.val+s) / K s < l+1 := by
    by_contra! hge
    have ht := Nat.mul_le_mul_left (K s) hge
    rw [Nat.mul_succ] at ht
    have hi' := i.isLt
    omega
  exact ⟨⟨_,ha⟩, by change i.val+s = K s*((i.val+s)/K s)+m; omega⟩

theorem hit_exists {M s l m n : ℕ} (h : Aligned M s l m n)
    (a : Idx l) (ha : s ≤ K s*a.val+m) : ∃ i : Idx M, At s m a.val i.val := by
  have ht := Nat.mul_le_mul_left (K s) (Nat.le_of_lt_succ a.isLt)
  have hc := h.1
  have hi : K s*a.val+m-s < M+1 := by omega
  exact ⟨⟨_,hi⟩, Nat.sub_add_cancel ha⟩

theorem cancel_two {s a b : ℕ} (h : 2*a ≡ 2*b [MOD K s]) : a ≡ b [MOD K s] := by
  have he := h.mul_left (s+1)
  rw [← Nat.mul_assoc, ← Nat.mul_assoc, show (s+1)*2 = K s+1 by unfold K; omega,
    Nat.add_mul, Nat.add_mul, Nat.one_mul, Nat.one_mul] at he
  unfold Nat.ModEq at *
  rwa [Nat.mul_add_mod, Nat.mul_add_mod] at he

theorem phase_iff {M s i j : ℕ} (hi : i ≤ M) (hj : j ≤ M) :
    (2*i ≡ 2*(M-j)+1 [MOD K s]) ↔ (j+s ≡ M-i [MOD K s]) := by
  have h1 : 2*i+2*j+2*s = 2*(j+s)+2*i := by omega
  have h2 : 2*(M-j)+1+2*j+2*s = (K s)*1 + (2*(M-i)+2*i) := by unfold K; omega
  constructor
  · intro h
    have he := (h.add_right (2*j)).add_right (2*s)
    rw [h1, h2, Nat.ModEq, Nat.mul_add_mod] at he
    exact cancel_two (Nat.ModEq.add_right_cancel' (2*i) he)
  · intro h
    have he := (h.mul_left 2).add_right (2*i)
    apply Nat.ModEq.add_right_cancel' (2*j)
    apply Nat.ModEq.add_right_cancel' (2*s)
    rw [h1, h2, Nat.ModEq, Nat.mul_add_mod]
    exact he

theorem phase_at {M s l m n a i j : ℕ} (h : Aligned M s l m n)
    (ha : a ≤ l) (hit : At s m a i) (hi : i ≤ M) (hj : j ≤ M) :
    (2*i ≡ 2*(M-j)+1 [MOD K s]) ↔ res s j = n := by
  rw [phase_iff hi hj, sub_position h ha hit, Nat.ModEq, Nat.mul_add_mod,
    Nat.mod_eq_of_lt h.2.2, res]

#print axioms K_nat
#print axioms aligned
#print axioms aligned_symm
#print axioms sub_position
#print axioms hit_unique
#print axioms hit_index
#print axioms hit_res
#print axioms res_hit
#print axioms hit_exists
#print axioms cancel_two
#print axioms phase_iff
#print axioms phase_at

end FWSpin
