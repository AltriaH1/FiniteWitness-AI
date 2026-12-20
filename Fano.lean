/-
FiniteWitness-AI. Arithmetic of the five-dimensional example for
H. Liu, arXiv:2608.03434v3, Question 4.6. Lean 4.22 + Std.
The hypotheses relating these computations to weighted projective
spaces are mathematical input (loc. cit., Proposition 2.4).
-/
import Std

namespace FiniteWitness.Fano
set_option maxHeartbeats 2500000
set_option maxRecDepth 6144

/-- The number of integers from 1 through n coprime to m. -/
def units (m : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => units m n + if Nat.gcd m (n+1) = 1 then 1 else 0

def phi (m : Nat) := units m m

theorem period (m n : Nat) : units m (m+n) = phi m + units m n := by
  induction n with
  | zero => simp [units,phi]
  | succ n ih =>
    rw [←Nat.add_assoc, units, ih, Nat.add_assoc m, Nat.gcd_self_add_right, units]
    omega

theorem blocks (m b : Nat) : units m (m*b) = phi m * b := by
  induction b with
  | zero => simp [units]
  | succ n ih =>
    rw [Nat.mul_succ, Nat.add_comm, period, ih, Nat.mul_succ]
    omega

def PrimeTest (p : Nat) := 1 < p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

/-- Bounded trial division. The index i tests i+2. -/
def checkDivisors (p : Nat) : Nat → Bool
  | 0 => true
  | i+1 => checkDivisors p i && decide (p % (i+2) ≠ 0)

theorem test_sound (p i : Nat) (h : checkDivisors p i = true) :
    ∀ d, d ∣ p → d < i+2 → d ≤ 1 := by
  induction i with
  | zero => intros; omega
  | succ i ih =>
    rw [checkDivisors,Bool.and_eq_true_iff,decide_eq_true_eq] at h
    intro d hd lt
    by_cases e : d = i+2
    · subst d; exact False.elim (h.2 (Nat.mod_eq_zero_of_dvd hd))
    exact ih h.1 d hd (by omega)

theorem trial (p a : Nat) (hp : 1 < p) (ha : p < (a+2)*(a+2))
    (h : checkDivisors p a = true) : PrimeTest p := by
  refine ⟨hp,fun d hd => ?_⟩
  have z := test_sound p a h
  obtain ⟨q,hq⟩ := hd
  have u : d ≠ 0 := by intro hv; rw [hv,Nat.zero_mul] at hq;omega
  have v : q ≠ 0 := by intro hv; rw [hv,Nat.mul_zero] at hq;omega
  by_cases w : d < a+2
  · have := z d ⟨q,hq⟩ w; omega
  by_cases y : q < a+2
  · have t := z q ⟨d,hq.trans (Nat.mul_comm _ _)⟩ y
    have : q = 1 := by omega
    rw [this,Nat.mul_one] at hq; omega
  have l := Nat.mul_le_mul (Nat.le_of_not_lt w) (Nat.le_of_not_lt y)
  omega

/-- Sieve out multiples of p from the integers coprime to m. -/
theorem sieve (p m : Nat) (hp : PrimeTest p) (hc : Nat.gcd m p = 1) (n : Nat) :
    units (p*m) n + units m (n/p) = units m n := by
  have u := hp.1
  induction n with
  | zero => simp [units]
  | succ n ih =>
    rw [units,units]
    by_cases h : p ∣ n+1
    · have big : Nat.gcd (p*m) (n+1) ≠ 1 := by
        have dh := Nat.dvd_gcd (Nat.dvd_mul_right p m) h
        intro w
        rw [w] at dh
        have := Nat.le_of_dvd (by decide : 0 < 1) dh
        omega
      have cut : Nat.gcd m (n+1) = Nat.gcd m (n/p+1) := by
        have g : p*(n/p+1) = n+1 := by
          rw [←Nat.succ_div_of_dvd h, Nat.mul_div_cancel' h]
        exact (congrArg (Nat.gcd m) g.symm).trans
          (Nat.gcd_mul_right_right_of_gcd_eq_one hc)
      rw [if_neg big, Nat.succ_div_of_dvd h, units, cut]
      omega
    · have small : Nat.gcd p (n+1) = 1 := by
        rcases hp.2 _ (Nat.gcd_dvd_left p (n+1)) with t | t
        · exact t
        have bad := Nat.gcd_dvd_right p (n+1)
        rw [t] at bad
        contradiction
      rw [Nat.succ_div_of_not_dvd h, Nat.gcd_mul_right_left_of_gcd_eq_one small]
      omega

theorem append_prime (m p v : Nat) (hv : phi m = v) (hp : PrimeTest p)
    (hc : Nat.gcd m p = 1) : phi (p*m) = v*(p-1) := by
  have u := hp.1
  have t := sieve p m hp hc (p*m)
  rw [Nat.mul_div_cancel_left m (by omega), Nat.mul_comm p m, blocks] at t
  rw [Nat.mul_comm m p] at t
  change phi (p*m) + phi m = phi m * p at t
  rw [hv] at t
  rw [Nat.mul_sub, Nat.mul_one]
  omega

theorem phi_1806 : phi 1806 = 504 := by
  have h0 : phi 1 = 1 := by decide
  have h1 := append_prime 1 2 1 h0 (trial _ 0 (by decide) (by decide) (by decide)) (by decide)
  have h2 := append_prime 2 3 1 h1 (trial _ 0 (by decide) (by decide) (by decide)) (by decide)
  have h3 := append_prime 6 7 2 h2 (trial _ 1 (by decide) (by decide) (by decide)) (by decide)
  exact append_prime 42 43 12 h3 (trial _ 5 (by decide) (by decide) (by decide)) (by decide)

theorem phi_index : phi 6514242 = 1817424 :=
  append_prime 1806 3607 504 phi_1806
    (trial _ 59 (by decide) (by decide) (by decide +kernel)) (by decide)

theorem phi_bound : phi (1806*(2*1806-1)) = 1729728 := by
  have h := append_prime 1806 23 504 phi_1806
    (trial _ 3 (by decide) (by decide) (by decide)) (by decide)
  exact append_prime 41538 157 11088 h
    (trial _ 11 (by decide) (by decide) (by decide)) (by decide)

#print axioms sieve
#print axioms phi_index
#print axioms phi_bound

def weights : List Nat := [3257121,2171414,930606,151494,1804,1803]
def formed (w : List Nat) := ∀ i, i < w.length → (w.eraseIdx i).foldl Nat.gcd 0 = 1
def ageNum (w : List Nat) (k : Nat) := (w.map fun a => (a*k) % w.sum).sum

theorem well_formed : formed weights := by
  have test : (List.range weights.length).all
      (fun i => decide ((weights.eraseIdx i).foldl Nat.gcd 0 = 1)) = true := by decide +kernel
  intro i hi
  exact of_decide_eq_true (List.all_eq_true.mp test i (List.mem_range.mpr hi))

theorem combine {a b n : Nat} (h : Nat.gcd b a = 1) (u : a ∣ n) (v : b ∣ n) :
    a*b ∣ n := by
  obtain ⟨q,rfl⟩ := u
  have g := Nat.dvd_gcd_mul_iff_dvd_mul.mpr v
  rw [h,Nat.one_mul] at g
  exact Nat.mul_dvd_mul_left _ g

theorem maxes (a b c d e f : Nat) (u : a < 2) (v : b < 3)
    (w : c < 7) (z : d < 43) (t : e < 6514242) (y : f < 6514242)
    (h : 5*6514242 ≤ 3257121*a + (2171414*b + (930606*c + (151494*d + (e + (f + 0)))))) :
    a = 1 ∧ b = 2 ∧ c = 6 ∧ d = 42 ∧ 6510636 ≤ e := by omega

theorem first_four (k : Nat) (h : 5*6514242 ≤ ageNum weights k) :
    1806 ∣ k+1 ∧ 6510636 ≤ (1804*k)%6514242 := by
  change 5*6514242 ≤ 3257121*k%6514242 + (2171414*k%6514242 +
    (930606*k%6514242 + (151494*k%6514242 + (1804*k%6514242 +
    (1803*k%6514242 + 0))))) at h
  have r1 : 3257121*k%6514242 = 3257121*(k%2) := Nat.mul_mod_mul_left _ k 2
  have r2 : 2171414*k%6514242 = 2171414*(k%3) := Nat.mul_mod_mul_left _ k 3
  have r3 : 930606*k%6514242 = 930606*(k%7) := Nat.mul_mod_mul_left _ k 7
  have r4 : 151494*k%6514242 = 151494*(k%43) := Nat.mul_mod_mul_left _ k 43
  rw [r1,r2,r3,r4] at h
  obtain ⟨x1,x2,x3,x4,x5⟩ := maxes _ _ _ _ _ _
    (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide))
    (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide))
    (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide)) h
  clear r1 r2 r3 r4 h
  have h1 : 2 ∣ k+1 := by omega
  have h2 : 3 ∣ k+1 := by omega
  have h3 : 7 ∣ k+1 := by omega
  have h4 : 43 ∣ k+1 := by omega
  have h5 : 6 ∣ k+1 := combine (by decide) h1 h2
  have h6 : 42 ∣ k+1 := combine (by decide) h5 h3
  exact ⟨combine (by decide) h6 h4, x5⟩

/-- Every positive input with age at least 5 is one step before a full period. -/
theorem forbidden (k : Nat) (h : 5*6514242 ≤ ageNum weights k) : 6514242 ∣ k+1 := by
  obtain ⟨d,b⟩ := first_four k h
  have e : 1806 ∣ 1804*(k+1) := Nat.dvd_trans d (Nat.dvd_mul_left _ _)
  have g := Nat.mod_add_div (1804*k) 6514242
  have s : 6514242 ∣ 1804*(k+1) := by omega
  have m : 3607 ∣ 1804*(k+1) := Nat.dvd_trans (by decide : 3607 ∣ 6514242) s
  have y := Nat.dvd_gcd_mul_iff_dvd_mul.mpr m
  rw [show Nat.gcd 3607 1804 = 1 by decide, Nat.one_mul] at y
  exact combine (by decide) d y

theorem age_test (k : Nat) (lo : 2 ≤ k) (hi : k ≤ weights.sum - 2) :
    ageNum weights k < 5*weights.sum := by
  rw [show weights.sum = 6514242 by decide] at hi ⊢
  apply Nat.lt_of_not_ge
  intro h
  have t := Nat.le_of_dvd (by omega : 0 < k+1) (forbidden k h)
  omega

theorem end_of_period (k : Nat) (hi : k < 6514242) :
    ageNum weights k = 5*6514242 ↔ k = 6514241 := by
  constructor
  · intro h
    have t := Nat.le_of_dvd (by omega : 0 < k+1) (forbidden k (Nat.le_of_eq h.symm))
    omega
  · intro h
    subst k
    decide +kernel

def y : Nat → Nat
  | 0 => 0
  | 1 => 1
  | i + 2 => y (i+1) * (y (i+1) + 1)

/-- Arithmetic statement of the counterexample, including both totients and the age criterion. -/
theorem counterexample :
    weights.length = 6 ∧ (∀ a ∈ weights, 0 < a) ∧ formed weights ∧
    (∀ k, 2 ≤ k → k ≤ weights.sum - 2 → ageNum weights k ≠ 5*weights.sum) ∧
    weights.sum = 6514242 ∧ phi weights.sum = 1817424 ∧
    phi (y 5*(2*y 5-1)) = 1729728 ∧ phi (y 5*(2*y 5-1)) < phi weights.sum := by
  refine ⟨by decide, ?_, well_formed, fun k lo hi => Nat.ne_of_lt (age_test k lo hi),
    by decide, phi_index, phi_bound, ?_⟩
  · simp [weights]
  · change phi (1806*(2*1806-1)) < phi 6514242
    rw [phi_bound,phi_index]
    decide

#print axioms well_formed
#print axioms first_four
#print axioms forbidden
#print axioms age_test
#print axioms end_of_period
#print axioms counterexample
end FiniteWitness.Fano
