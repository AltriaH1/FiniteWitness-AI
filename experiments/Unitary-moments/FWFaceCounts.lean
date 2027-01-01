import FWFaceReflection

noncomputable section
namespace FWFace
open Finset
set_option maxHeartbeats 1100000

/-- A supporting line for the low-remainder case. -/
theorem count_bound {k r a b : ℕ} (h : 2*r < k)
    (t : a+b ≤ k) (s : a+b=k → b≤r) :
    ((k:ℝ)-1-r)*a+((k:ℝ)-r)*b ≤ ((k:ℝ)-1)*((k:ℝ)-r) := by
  have g : 0 ≤ (k:ℝ) - 1 - r := by
    have z : (1:ℝ)+r ≤ k := by exact_mod_cast (show 1+r ≤ k by omega)
    linarith
  by_cases e : a+b=k
  · have f : (a:ℝ)+b=k := by exact_mod_cast e
    have u : (b:ℝ)≤r := by exact_mod_cast s e
    nlinarith [congrArg (fun x : ℝ => ((k:ℝ)-1-r)*x) f]
  · have u : (a:ℝ)+b+1 ≤ k := by exact_mod_cast (show a+b+1≤k by omega)
    have v : (b:ℝ)+1≤k := by exact_mod_cast (show b+1≤k by omega)
    nlinarith [mul_nonneg g (show (0:ℝ)≤k-((a:ℝ)+b+1) by linarith)]

theorem agg_bound {α : Type} [Fintype α] {w : α → ℝ} {x y : α → ℝ}
    (hw : ∀ i, 0 ≤ w i) (s : ∑ i, w i = 1) (a b d : ℝ)
    (e : ∀ i, a*x i+b*y i≤d) :
    a*(∑ i, w i*x i) + b*(∑ i, w i*y i) ≤ d := by
  calc
    _ = ∑ i, w i*(a*x i+b*y i) := by
      rw [mul_sum,mul_sum,← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      ring
    _ ≤ ∑ i, w i*d := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (e i) (hw i)
    _ = d := by rw [← sum_mul,s,one_mul]

theorem weighted_agm {A B u v h : ℝ} (a : 0 ≤ A) (b : 0 ≤ B)
    (hu : 0 < u) (hv : 0 < v) (e : u*A+v*B ≤ h) :
    u*v*(4*A*B) ≤ h^2 := by
  have t : 0 ≤ u*A+v*B := by positivity
  nlinarith [mul_nonneg (sub_nonneg.mpr e) (show 0≤h+(u*A+v*B) by linarith),
    sq_nonneg (u*A-v*B)]

/-- Exact arithmetic behind the low-remainder bound. -/
theorem low_agm {k r A B : ℝ} (h : 2*r+1 ≤ k) (h1 : k ≥ 2) (hr : 0 ≤ r)
    (a : 0 ≤ A) (b : 0 ≤ B)
    (s : (k-1-r)*A+(k-r)*B ≤ (k-1)*(k-r)) :
    4*A*B ≤ k^2-(k-2*r) := by
  have u : 0 < k-1-r := by linarith
  have v : 0 < k-r := by linarith
  have e := weighted_agm a b u v s
  apply le_of_mul_le_mul_left _ (mul_pos u v)
  calc
    _ ≤ ((k-1)*(k-r))^2 := e
    _ ≤ (k-1-r)*(k-r)*(k^2-(k-2*r)) := by
      have p := mul_nonneg (mul_nonneg hr (show 0≤k-2*r-1 by linarith)) v.le
      linarith only [show ((k-1)*(k-r))^2 + r*(k-2*r-1)*(k-r) =
        (k-1-r)*(k-r)*(k^2-(k-2*r)) by ring, p]

theorem strict_gain {P k j : ℝ} (u : 0 < P) (v : 2*k < P) (t : 0 < j) :
    P^2*(k^2-j) < (P*k-j)^2 := by
  have h := mul_pos (mul_pos u (sub_pos.mpr v)) t
  linarith only [show (P*k-j)^2 - P^2*(k^2-j) = P*(P-2*k)*j+j^2 by ring,h,sq_nonneg j]

theorem high_agm {A B k P t : ℝ} (a : 0 ≤ A) (b : 0 ≤ B) (e : A+B ≤ k)
    (hp : 0<P) (ht : 0≤t) :
    P^2*(4*A*B) ≤ (P*k+t)^2 ∧
    (P^2*(4*A*B) = (P*k+t)^2 → t=0 ∧ A=B ∧ A+B=k) := by
  have i : 0 ≤ A+B := by linarith
  have j := mul_le_mul_of_nonneg_left e hp.le
  have u : 0 ≤ P*(A+B) := by positivity
  have z : P^2*(4*A*B) + (P*(A-B))^2 = (P*(A+B))^2 := by ring
  have q := sq_le_sq' (show -(P*k+t)≤P*(A+B) by linarith) (show P*(A+B)≤P*k+t by linarith)
  constructor
  · linarith [sq_nonneg (P*(A-B))]
  intro f
  have l : P*(A-B)=0 := by nlinarith [sq_nonneg (P*(A-B))]
  have n : A=B := sub_eq_zero.mp ((mul_eq_zero.mp l).resolve_left hp.ne')
  have c : P*(A+B)=P*k+t := by
    nlinarith [sq_nonneg (P*(A+B)-(P*k+t))]
  exact ⟨by linarith,n,mul_left_cancel₀ hp.ne' (by linarith)⟩


theorem count_raw {p d k r a b : ℕ} (u : d=p*k+r) (v : r<p) (h : p*a+(p+1)*b≤d) :
    a+b≤k ∧ (a+b=k → b≤r) := by
  have e : p*(a+b)+b≤p*k+r := by nlinarith
  constructor
  · by_contra! z
    have g := Nat.mul_le_mul_left p (show k+1≤a+b by omega)
    rw [Nat.mul_add,mul_one] at g
    omega
  · intro z; rw [z] at e; omega

theorem count_le {p d k r : ℕ} (u : d=p*k+r) (h : d<p*(p+1)) : k ≤ p := by
  by_contra! z
  have e := Nat.mul_le_mul_left p (show p+1 ≤ k by omega)
  omega

/-- Mean integer counts, allowing arbitrary unused slots and real probabilities. -/
theorem fair_mean {p d : ℕ} (hp : 2≤p) (hd : 0<d) (h : d<p*(p+1))
    {α : Type} [Fintype α] (w : α → ℝ) (a b : α → ℕ)
    (hw : ∀ i, 0≤w i) (mass : ∑ i, w i = 1)
    (fit : ∀ i, p*a i+(p+1)*b i≤d) :
    let A := ∑ i, w i*(a i:ℝ)
    let B := ∑ i, w i*(b i:ℝ)
    let P := 2*(p:ℝ)+1
    P^2*(4*A*B) ≤ (2*(d:ℝ))^2 ∧
    (P^2*(4*A*B) = (2*(d:ℝ))^2 → (2*p+1) ∣ d ∧ A=B) := by
  intro A B P
  let k := d/p
  let r := d%p
  have u : d=p*k+r := (Nat.div_add_mod d p).symm
  have v : r<p := Nat.mod_lt d (by omega)
  have q := count_le u h
  have e := fun i => count_raw u v (fit i)
  have ha : 0≤A := sum_nonneg fun i _ => mul_nonneg (hw i) (by positivity)
  have hb : 0≤B := sum_nonneg fun i _ => mul_nonneg (hw i) (by positivity)
  have hP : 0<P := by unfold P; positivity
  have hd' : 0<(d:ℝ) := by exact_mod_cast hd
  have e1 : (d:ℝ)=p*(k:ℝ)+r := by exact_mod_cast u
  have e2 : 2*(k:ℝ)<P := by
    have z : (k:ℝ)≤p := by exact_mod_cast q
    unfold P; linarith
  by_cases e3 : k≤2*r
  · have e4 : A+B≤k := by
      have s := agg_bound (x:=fun i => (a i:ℝ)) (y:=fun i => (b i:ℝ)) hw mass 1 1 k
        (by intro i; simp only [one_mul]; exact_mod_cast (e i).1)
      simpa only [one_mul] using s
    have e5 : (k:ℝ)≤2*r := by exact_mod_cast e3
    have z := high_agm ha hb e4 hP (sub_nonneg.mpr e5)
    rw [show P*k+(2*(r:ℝ)-k)=2*d by unfold P; nlinarith] at z
    refine ⟨z.1,fun E => ?_⟩
    obtain ⟨g,g',_⟩ := z.2 E
    have t : k=2*r := by exact_mod_cast (sub_eq_zero.mp g).symm
    refine ⟨⟨r,?_⟩,g'⟩
    rw [u,t]
    ring
  have e4 : 2*r<k := by omega
  have z : P^2*(4*A*B) < (2*(d:ℝ))^2 := by
    by_cases t : k=1
    · have b0 (i : α) : b i = 0 := by
        obtain ⟨j,l⟩ := e i
        omega
      have B0 : B=0 := by simp [B,b0]
      rw [B0,mul_zero,mul_zero]
      positivity
    have j1 : 2*(r:ℝ)+1≤k := by exact_mod_cast (show 2*r+1≤k by omega)
    have j2 : (2:ℝ)≤k := by exact_mod_cast (show 2≤k by omega)
    have j3 := agg_bound (x:=fun i => (a i:ℝ)) (y:=fun i => (b i:ℝ)) hw mass
      ((k:ℝ)-1-r) ((k:ℝ)-r) (((k:ℝ)-1)*(k-r:ℝ))
      (fun i => count_bound e4 (e i).1 (e i).2)
    have j4 := low_agm j1 j2 (by positivity) ha hb j3
    have j5 := strict_gain hP e2 (show (0:ℝ)<k-2*(r:ℝ) by linarith)
    rw [show P*k-((k:ℝ)-2*r)=2*d by unfold P; nlinarith] at j5
    exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left j4 (sq_nonneg P)) j5
  exact ⟨z.le,fun E => (z.ne E).elim⟩

theorem balanced (p r : ℕ) :
    p*r + (p+1)*r = (2*p+1)*r ∧
    (2*(p:ℝ)+1)^2*(4*r*r) = (2*((2*(p:ℝ)+1)*r))^2 := by
  constructor <;> ring

#print axioms count_bound
#print axioms agg_bound
#print axioms weighted_agm
#print axioms low_agm
#print axioms strict_gain
#print axioms high_agm
#print axioms count_raw
#print axioms count_le
#print axioms fair_mean
#print axioms balanced

end FWFace
