import FWBatchGap

namespace FWBatch
set_option maxHeartbeats 900000

def roundUp (m x : ℕ) : ℕ := ((x+m-1)/m)*m

theorem roundUp_min {m x y : ℕ} (hm : 0<m) (hxy : x≤y) (hd : m∣y) :
    roundUp m x ≤ y := by
  obtain ⟨k,rfl⟩ := hd
  have h : (x+m-1)/m < k+1 := by
    rw [Nat.div_lt_iff_lt_mul hm, Nat.add_mul, one_mul, mul_comm k m]
    omega
  rw [roundUp,mul_comm m k]
  exact Nat.mul_le_mul_right m (by omega)

theorem roundUp_ge {m x : ℕ} (hm : 0<m) : x ≤ roundUp m x := by
  have h := Nat.mod_lt (x+m-1) hm
  have e := Nat.div_add_mod (x+m-1) m
  rw [roundUp,mul_comm]
  omega

/-- Running dimension just before item j. The last entry is x(n+1). -/
structure Run (p q n : ℕ) where
  x : ℕ → ℕ
  a : ℕ → ℕ
  zero : x 0 = 0
  step : ∀ i, i ≤ n → x (i+1) = x i + p^i*q^(n-i)*a i

variable {p q n : ℕ} (u : Run p q n)

theorem increasing {i j : ℕ} (h : i≤j) (hj : j≤n+1) : u.x i ≤ u.x j := by
  induction j, h using Nat.le_induction with
  | base => exact le_rfl
  | succ j h ih =>
    rw [u.step j (by omega)]
    exact le_trans (ih (by omega)) (Nat.le_add_right _ _)

theorem prefix_p {k j : ℕ} (h : k≤j) (hj : j≤n+1) (hj' : p^k∣u.x j) :
    p^k ∣ u.x k := by
  induction j, h using Nat.le_induction with
  | base => exact hj'
  | succ j h ih =>
    rw [u.step j (by omega)] at hj'
    have e : p^k ∣ p^j*q^(n-j)*u.a j :=
      dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (pow_dvd_pow p h) _) _
    apply ih (by omega)
    exact (Nat.dvd_add_iff_left e).mpr hj'

theorem prefix_q {k j : ℕ} (hk : k≤n) (hj : j≤k+1) :
    q^(n-k) ∣ u.x j := by
  induction j with
  | zero => rw [u.zero]; exact dvd_zero _
  | succ j ih =>
    rw [u.step j (by omega)]
    apply dvd_add (ih (by omega))
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right
      (pow_dvd_pow q (show n-k≤n-j by omega)) _) _

def barrier (p q n g : ℕ) : ℕ → ℕ
  | 0 => p^g*q^n
  | j+1 => if j<g then p^g*q^n else
      roundUp (p^(j+1)*q^(n-j)) (barrier p q n g j)

theorem initial_barrier (p q n g : ℕ) : barrier p q n g g = p^g*q^n := by
  cases g with
  | zero => rfl
  | succ g => simp [barrier]

/-- A full-support or sparse mixture furnishes two branches. One gives
p^m | d, while this branch has a positive prefix at g consisting only
of level zero. The conclusion is the full finite carry lower bound. -/
theorem carry_prefix (hp : 0<p) (hq : 0<q) (cop : Nat.Coprime p q)
    {g m : ℕ} (hg : g≤m) (hm : m≤n) (hd : p^m ∣ u.x (n+1))
    (top : q^n ∣ u.x g) (pos : 0 < u.x g) :
    barrier p q n g m ≤ u.x m := by
  induction m, hg using Nat.le_induction with
  | base =>
    rw [initial_barrier]
    have he := prefix_p u (show g≤n+1 by omega) le_rfl hd
    exact Nat.le_of_dvd pos (((cop.pow_left g).pow_right n).mul_dvd_of_dvd_of_dvd he top)
  | succ m h ih =>
    rw [barrier,if_neg (Nat.not_lt.mpr h)]
    have hi := ih (by omega) (dvd_trans (pow_dvd_pow p (Nat.le_succ m)) hd)
    apply roundUp_min (by positivity) (le_trans hi (increasing u (Nat.le_succ m) (by omega)))
    apply ((cop.pow_left (m+1)).pow_right (n-m)).mul_dvd_of_dvd_of_dvd
    · exact prefix_p u (by omega) le_rfl hd
    · exact prefix_q u (by omega) le_rfl

theorem carry_lower (hp : 0<p) (hq : 0<q) (cop : Nat.Coprime p q)
    {g m : ℕ} (hg : g≤m) (hm : m≤n) (hd : p^m ∣ u.x (n+1))
    (top : q^n ∣ u.x g) (pos : 0 < u.x g) :
    barrier p q n g m ≤ u.x (n+1) := by
  exact le_trans (carry_prefix u hp hq cop hg hm hd top pos)
    (increasing u (by omega) le_rfl)

#print axioms roundUp_min
#print axioms roundUp_ge
#print axioms increasing
#print axioms prefix_p
#print axioms prefix_q
#print axioms initial_barrier
#print axioms carry_prefix
#print axioms carry_lower

end FWBatch
