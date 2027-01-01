import FWDistanceCut

noncomputable section
namespace FWDistance
open Finset
set_option maxHeartbeats 1500000

def reassoc {X Y Z : Type} (A : Avg X) (B : X → Avg Y) (f : X → Y → Z) : Avg Z where
  ev g := A.ev fun x => (B x).ev fun y => g (f x y)
  const c := by simp only [Avg.const]
  add g h := by simp only [Avg.add]
  mul c g := by simp only [Avg.mul]
  mono h := A.mono fun x => (B x).mono fun _ => h _

def loss (r : ℕ) (u y : ℝ) := if r=1 then y else u*(1/2:ℝ)^r

def payoff {I : Type} {r : ℕ} (i j : I) (x y : ℝ) (w : I → Fin r) : ℝ :=
  (if w i = w j then y else 0) - x

def combine {I : Type} {r : ℕ} (x : I → ℝ) (z : ℝ) (w : I → Fin r) (i : I) : Fin (r+1) :=
  if z<x i then 0 else (w i).succ

theorem split_payoff {I : Type} {r : ℕ} (_hr : 1≤r)
    (x : I → ℝ) (hx : ∀ i, 0≤x i) (z : ℝ) (hz : 0≤z)
    (A : Avg (I → Fin r)) (i j : I)
    (hyp : A.ev (payoff i j (min (x i) z) (min (x j) z)) ≤ loss r z (min (x j) z)) :
    A.ev (fun w => payoff i j (x i) (x j) (combine x z w))
      ≤ x j * before (x i) z - x i * before (x j) z +
        (if r=1 then x j*(1-before (x j) z) else z*(1/2:ℝ)^r) := by
  have hp : 0≤z*(1/2:ℝ)^r := by positivity
  by_cases hi : z<x i
  · by_cases hj : z<x j
    · simp only [payoff,combine,before,if_pos hi,if_pos hj,if_true,A.const]
      split <;> linarith
    · have zns (v : Fin r) : (0 : Fin (r+1)) ≠ v.succ := (Fin.succ_ne_zero v).symm
      simp only [payoff,combine,before,if_pos hi,if_neg hj,zns,if_false,A.const]
      split <;> linarith [hx i,hx j]
  · by_cases hj : z<x j
    · simp only [payoff,combine,before,if_neg hi,if_pos hj,Fin.succ_ne_zero,if_false,A.const]
      split <;> linarith [hx j]
    · rw [min_eq_left (le_of_not_gt hi), min_eq_left (le_of_not_gt hj)] at hyp
      simp only [payoff,combine,before,if_neg hi,if_neg hj,Fin.succ_inj,
        mul_zero,sub_zero,zero_add,mul_one,loss] at *
      exact hyp


theorem loss_step {r : ℕ} (hr : 1≤r) {u x y : ℝ} (hu : 0<u)
    (A : Avg ℝ) (d : A.ev (fun z => z) ≤ u/2)
    (p : u * A.ev (before x) = x) (q : u * A.ev (before y) = y) :
    A.ev (fun z => y * before x z - x * before y z +
        (if r=1 then y*(1-before y z) else z*(1/2:ℝ)^r)) ≤ loss (r+1) u y := by
  have hneq : r+1 ≠ 1 := by omega
  have hcancel : A.ev (fun z => y * before x z - x * before y z) = 0 := by
    rw [A.sub, A.mul, A.mul]
    apply mul_left_cancel₀ hu.ne'
    rw [mul_zero]
    linear_combination y*p - x*q
  rw [A.add,hcancel,zero_add,loss,if_neg hneq]
  by_cases h : r=1
  · simp only [h,if_true]
    rw [A.mul,A.sub,A.const]
    apply le_of_mul_le_mul_left _ hu
    nlinarith only [sq_nonneg (u-2*y),congrArg (fun x => y*x) q]
  · simp only [if_neg h]
    have e : A.ev (fun z => z*(1/2:ℝ)^r) = (1/2:ℝ)^r*A.ev (fun z => z) := by
      simpa only [mul_comm] using A.mul ((1/2:ℝ)^r) (fun z => z)
    rw [e,pow_succ]
    have h0 := mul_le_mul_of_nonneg_left d (by positivity : 0≤(1/2:ℝ)^r)
    linarith

theorem color_bound {I : Type} [Fintype I] (r : ℕ) (hr : 1≤r)
    (u : ℝ) (hu : 0≤u) (x : I → ℝ) (hx : ∀ i, 0≤x i ∧ x i≤u) :
    ∃ A : Avg (I → Fin r), ∀ i j,
    A.ev (payoff i j (x i) (x j)) ≤ loss r u (x j) := by
  classical
  induction r,hr using Nat.le_induction generalizing u x with
  | base =>
    refine ⟨pureAvg (fun _ => 0), fun i j => ?_⟩
    change payoff i j (x i) (x j) (fun _ : I => (0 : Fin 1)) ≤ loss 1 u (x j)
    simp [loss,payoff,(hx i).1]
  | succ r hr ih =>
    by_cases hz : u=0
    · refine ⟨pureAvg (fun _ => 0), fun i j => ?_⟩
      have e : ∀ i, x i = 0 := fun i => le_antisymm (by linarith [(hx i).2]) (hx i).1
      simp [pureAvg,loss,payoff,e,hz]
    obtain ⟨A,m,d,v⟩ := cuts_exist (univ.image x) u hu (by
      intro a ha
      rcases mem_image.mp ha with ⟨i,_,rfl⟩
      exact hx i)
    have hv (i) : u * A.ev (before (x i)) = x i := v _ (mem_image_of_mem _ (mem_univ i))
    have next_avg (z : ℝ) : ∃ B : Avg (I → Fin r), 0≤z → ∀ i j,
        B.ev (payoff i j (min (x i) z) (min (x j) z)) ≤ loss r z (min (x j) z) := by
      by_cases z0 : 0≤z
      · obtain ⟨B,hB⟩ := ih z z0 (fun i => min (x i) z)
          (fun i => ⟨le_min (hx i).1 z0,min_le_right _ _⟩)
        exact ⟨B,fun _ => hB⟩
      · exact ⟨pureAvg (fun _ => ⟨0,hr⟩),fun h => False.elim (z0 h)⟩
    choose B hB using next_avg
    refine ⟨reassoc A B (combine x),fun i j => ?_⟩
    refine le_trans ?_ (loss_step hr (lt_of_le_of_ne hu (Ne.symm hz)) A d (hv i) (hv j))
    exact m _ _ (fun z z0 _ => split_payoff hr x (fun i => (hx i).1) z z0 (B z) i j (hB z z0 i j))

/-- A single choice of colors on average controls any matrix of
nonnegative transition weights. The weights need not sum to one. -/
theorem universal_colors {I : Type} [Fintype I] (r : ℕ) (hr : 2≤r)
    (x : I → ℝ) (hx : ∀ i, 0≤x i ∧ x i≤1) :
    ∃ A : Avg (I → Fin r), ∀ W : I → I → ℝ, (∀ i j, 0≤W i j) →
      A.ev (fun c => ∑ i, ∑ j, W i j * payoff i j (x i) (x j) c)
        ≤ (∑ i, ∑ j, W i j) * (1/2:ℝ)^r := by
  obtain ⟨A,hA⟩ := color_bound r (by omega) 1 (by norm_num) x hx
  refine ⟨A,fun W hW => ?_⟩
  rw [A.sum _ (fun i c => ∑ j, W i j * payoff i j (x i) (x j) c), Finset.sum_mul]
  apply sum_le_sum
  intro i _
  rw [A.sum _ (fun j c => W i j * payoff i j (x i) (x j) c), Finset.sum_mul]
  apply sum_le_sum
  intro j _
  rw [A.mul]
  have h := hA i j
  rw [loss, if_neg (by omega),one_mul] at h
  exact mul_le_mul_of_nonneg_left h (hW i j)

/-- The tester can mix its main effect with a return-to-input test
in a fixed ratio. This works for every competitor simultaneously. -/
theorem tester_advantage {I : Type} [Fintype I]
    (r : ℕ) (hr : 2≤r) (x : I → ℝ) (hx : ∀ i, 0≤x i ∧ x i≤1) :
    ∃ A : Avg (I → Fin r), ∀ (W : I → I → ℝ) (D : ℝ) (g : (I → Fin r) → ℝ),
      (∀ i j, 0≤W i j) →
      (∀ c, D/2 - (∑ i, ∑ j, W i j * payoff i j (x i) (x j) c) ≤ g c) →
      D/(2*(1+(1/2:ℝ)^r)) ≤
        (A.ev g + (1/2:ℝ)^r*(∑ i, ∑ j, W i j))/(1+(1/2:ℝ)^r) := by
  obtain ⟨A,hA⟩ := universal_colors r hr x hx
  refine ⟨A,fun W D g hW hg => ?_⟩
  have h := A.mono (f := fun c => D/2 - (∑ i, ∑ j, W i j * payoff i j (x i) (x j) c))
    (g := g) hg
  rw [A.sub,A.const] at h
  rw [← div_div, div_le_div_iff_of_pos_right (by positivity)]
  linarith only [h,hA W hW]

#print axioms split_payoff
#print axioms loss_step
#print axioms color_bound
#print axioms universal_colors
#print axioms tester_advantage

end FWDistance
