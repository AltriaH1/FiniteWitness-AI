import FWPhaseGap

/-! The witness uses the mean of all tail entries. Derive every bound on
that mean from pair moments plus pointwise unit lengths. -/
noncomputable section
namespace FWPhase
open Finset

variable {Ω : Type*} [Fintype Ω] {m : ℕ}

def meanV (x : Fin m → V) : V :=
  ((∑ i, (x i).1)/(m:ℝ),(∑ i, (x i).2)/(m:ℝ))

theorem mean_dot (x : Fin m → V) (v : V) :
    dot (meanV x) v=(∑ i, dot (x i) v)/(m:ℝ) := by
  unfold dot meanV
  dsimp
  rw [Finset.sum_add_distrib,← Finset.sum_mul,← Finset.sum_mul]
  ring

theorem sym_dot (v w : V) : dot v w=dot w v := by
  unfold dot
  ring

theorem sq_mean (x : Fin m → V) :
    sq (meanV x)=(∑ i, ∑ j, dot (x i) (x j))/(m:ℝ)^2 := by
  unfold sq
  rw [mean_dot]
  have e (i : Fin m) : dot (x i) (meanV x) = (∑ j, dot (x i) (x j))/(m:ℝ) := by
    rw [sym_dot,mean_dot]
    simp_rw [sym_dot _ (x i)]
  simp_rw [e]
  simp only [div_eq_mul_inv,← Finset.sum_mul]
  ring

theorem disk (x : Fin m → V) (hx : ∀ i, sq (x i)=1) (hm : 0<(m:ℝ)) :
    sq (meanV x) ≤ 1 := by
  rw [sq_mean, div_le_iff₀ (by positivity : 0 < (m:ℝ)^2)]
  calc
    _ ≤ ∑ _i : Fin m, ∑ _j : Fin m, (1:ℝ) :=
      Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ =>
        (dot_bounds _ _ (hx i) (hx j)).2
    _ = _ := by simp [pow_two]

theorem pair_dot (a b v : V) :
    dot v (pair a b)=(dot v a+dot v b)/2 := by
  unfold dot pair
  dsimp
  ring

theorem pair_moment (p : Ω → ℝ) (a b v : Ω → V) (r : ℝ)
    (ha : avg p (fun i => dot (v i) (a i))=r)
    (hb : avg p (fun i => dot (v i) (b i))=r) :
    avg p (fun i => dot (v i) (pair (a i) (b i)))=r := by
  have e : (fun i => dot (v i) (pair (a i) (b i))) =
      fun i => (1/2:ℝ)*(dot (v i) (a i)+dot (v i) (b i)) := by
    funext i
    rw [pair_dot]
    ring
  rw [e,avg_scale,avg_add,ha,hb]
  ring

theorem avg_sum {ι : Type*} [Fintype ι] (p : Ω → ℝ) (x : Ω → ι → ℝ) :
    avg p (fun i => ∑ j, x i j) = ∑ j, avg p (fun i => x i j) := by
  unfold avg
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]

theorem mean_moment (p : Ω → ℝ) (w : Ω → Fin m → V) (v : Ω → V) (r : ℝ)
    (hm : 0<(m:ℝ)) (hw : ∀ j, avg p (fun i => dot (w i j) (v i))=r) :
    avg p (fun i => dot (meanV (w i)) (v i))=r := by
  have e : (fun i => dot (meanV (w i)) (v i)) =
      fun i => (1/(m:ℝ))*(∑ j, dot (w i j) (v i)) := by
    funext i
    rw [mean_dot]
    ring
  rw [e,avg_scale,avg_sum]
  simp_rw [hw]
  simp
  field_simp

theorem mean_power (p : Ω → ℝ) (w : Ω → Fin m → V) (r ε : ℝ)
    (hn : ∑ i, p i=1) (hm : 0<(m:ℝ)) (he : 0≤ε) (hr : 0≤r)
    (hw : ∀ i j, sq (w i j)=1)
    (hh : ∀ j k, j≠k → avg p (fun i => dot (w i j) (w i k))=r*(1-ε)) :
    avg p (fun i => sq (meanV (w i))) ≤ (1+((m:ℝ)-1)*r)/(m:ℝ) := by
  have e : (fun i => sq (meanV (w i))) =
      fun i => (1/(m:ℝ)^2)*(∑ j, ∑ k, dot (w i j) (w i k)) := by
    funext i
    rw [sq_mean]
    ring
  have step (j k : Fin m) : avg p (fun i => dot (w i j) (w i k)) ≤
      r+(if k=j then 1-r else 0) := by
    by_cases u : k=j
    · subst k
      change avg p (fun i => sq (w i j)) ≤ _
      simp only [hw,avg_const p hn,if_true]
      linarith
    · rw [if_neg u,hh _ _ (Ne.symm u)]
      nlinarith [mul_nonneg hr he]
  rw [e,avg_scale,avg_sum]
  simp_rw [avg_sum]
  calc
    _ ≤ (1/(m:ℝ)^2)*(∑ j : Fin m, ∑ k : Fin m, (r+(if k=j then 1-r else 0))) :=
      mul_le_mul_of_nonneg_left
        (Finset.sum_le_sum fun j _ => Finset.sum_le_sum fun k _ => step j k)
        (by positivity)
    _ = _ := by
      simp [Finset.sum_add_distrib]
      field_simp
      ring

#print axioms mean_dot
#print axioms sym_dot
#print axioms sq_mean
#print axioms disk
#print axioms pair_dot
#print axioms pair_moment
#print axioms avg_sum
#print axioms mean_moment
#print axioms mean_power

end FWPhase
