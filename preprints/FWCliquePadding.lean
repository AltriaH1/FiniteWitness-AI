import FWCliqueChain

/-! A new satellite seeing exactly j vertices of the core and no
other satellite contributes 2^j cliques. Splitting such a term
buys one additional vertex without changing the clique count. -/
namespace CliqueRange
set_option maxHeartbeats 1600000

def coins : List ℕ → ℕ
  | [] => 0
  | i::P => 2^i + coins P

def capped (m : ℕ) (P : List ℕ) := ∀ i ∈ P, i ≤ m

theorem raise_all (P : List ℕ) (a : ℕ) :
    coins (P.map (·+a)) = 2^a * coins P := by
  induction P with
  | nil => simp [coins]
  | cons i P ih =>
    rw [List.map_cons,coins,ih,coins,pow_add,Nat.mul_comm (2^i),Nat.mul_add]

theorem raised_cap {m : ℕ} {P : List ℕ} (h : capped m P) (a : ℕ) :
    capped (m+a) (P.map (·+a)) := by
  intro j hj
  obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hj
  exact Nat.add_le_add_right (h _ hi) _

theorem one_more {P : List ℕ} {m : ℕ} (h : capped m P) (pos : P.length < coins P) :
    ∃ Q, capped m Q ∧ Q.length = P.length+1 ∧ coins Q = coins P := by
  induction P with
  | nil => simp [coins] at pos
  | cons i P ih =>
    have hp : capped m P := fun x hx => h x (List.mem_cons_of_mem _ hx)
    have hi := h i (by simp)
    cases i with
    | zero =>
      rw [List.length_cons,coins,pow_zero] at pos
      obtain ⟨Q,hq,he,hc⟩ := ih hp (by omega)
      refine ⟨0::Q, ?_,by simp [he],by simp [coins,hc]⟩
      intro j hj
      rcases List.mem_cons.mp hj with rfl|hj
      · exact Nat.zero_le _
      · exact hq j hj
    | succ i =>
      refine ⟨i::i::P, ?_,rfl,?_⟩
      · intro j hj
        simp only [List.mem_cons] at hj
        rcases hj with h'|h'|h'
        · omega
        · omega
        · exact hp j h'
      · rw [coins,coins,coins,pow_succ]
        omega

theorem split_to_size {P : List ℕ} {m s : ℕ} (h : capped m P) (hs : P.length ≤ s)
    (hc : s ≤ coins P) : ∃ Q, capped m Q ∧ Q.length = s ∧ coins Q = coins P := by
  induction s, hs using Nat.le_induction with
  | base => exact ⟨P,h,rfl,rfl⟩
  | succ s _ ih =>
    obtain ⟨R,hr,he,hn⟩ := ih (by omega)
    obtain ⟨Q,hq,he',hn'⟩ := one_more hr (by omega)
    exact ⟨Q,hq,by omega,hn'.trans hn⟩

theorem short_list {p N : ℕ} (h : N < 3*2^p) :
    ∃ P, capped p P ∧ P.length ≤ p+2 ∧ coins P = N := by
  induction p generalizing N with
  | zero =>
    have t : N = 0 ∨ N = 1 ∨ N = 2 := by rw [pow_zero,Nat.mul_one] at h; omega
    rcases t with rfl|rfl|rfl
    · exact ⟨[],by simp [capped],by decide,rfl⟩
    · exact ⟨[0],by simp [capped],by decide,rfl⟩
    · exact ⟨[0,0],by simp [capped],by decide,rfl⟩
  | succ p ih =>
    rw [pow_succ] at h
    obtain ⟨P,hp,hl,he⟩ := ih (N := N/2) (by omega)
    have co := raise_all P 1
    rw [pow_one,he] at co
    have cap := raised_cap hp 1
    rcases Nat.mod_two_eq_zero_or_one N with m|m
    · exact ⟨P.map (·+1),cap,by rw [List.length_map]; omega,by omega⟩
    · refine ⟨0::(P.map (·+1)),?_,by rw [List.length_cons,List.length_map]; omega,?_⟩
      · intro j hj
        rcases List.mem_cons.mp hj with rfl|hj
        · exact Nat.zero_le _
        · exact cap j hj
      · rw [coins,pow_zero]
        omega

theorem exact_slots {a m s N : ℕ} (ha : a ≤ m) (h : N < 3*2^m)
    (hd : 2^a ∣ N) (hl : m-a+2 ≤ s) (hs : s ≤ N) :
    ∃ Q, capped m Q ∧ Q.length = s ∧ coins Q = N := by
  obtain ⟨k,e⟩ := hd
  have hk : k < 3*2^(m-a) := by
    suffices 2^a * k < 2^a * (3*2^(m-a)) by exact Nat.lt_of_mul_lt_mul_left this
    rw [← e,← mul_assoc, Nat.mul_comm (2^a), mul_assoc, ← pow_add, Nat.add_sub_of_le ha]
    exact h
  obtain ⟨P,hp,ht,hn⟩ := short_list hk
  have hc := raised_cap hp a
  rw [Nat.sub_add_cancel ha] at hc
  have he := raise_all P a
  rw [hn,← e] at he
  obtain ⟨Q,hq,he',hn'⟩ := split_to_size hc
    (by rw [List.length_map]; exact le_trans ht hl) (he.symm ▸ hs)
  exact ⟨Q,hq,he',hn'.trans he⟩

#print axioms raise_all
#print axioms raised_cap
#print axioms one_more
#print axioms split_to_size
#print axioms short_list
#print axioms exact_slots

end CliqueRange
