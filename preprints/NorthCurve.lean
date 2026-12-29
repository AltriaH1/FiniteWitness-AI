import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-! Two parts of the reading-error theorem. The input to the first
part is a derivative enclosure for the active graph over the full
interval. The input to the second part is a list of charge inequalities
for a hypothetical fit. The Newtonian estimates are separate. -/
namespace NorthCurve
open Set
noncomputable section
set_option maxHeartbeats 900000

theorem chord {f p q : ℝ → ℝ} {y : ℝ}
    (hy : 0 < y) (hz : y < 1) (a : f 0 = 0) (b : f 1 = 0)
    (h : ∀ t ∈ Icc (0:ℝ) 1, HasDerivAt f (p t) t)
    (k : ∀ t ∈ Ioo (0:ℝ) 1, HasDerivAt p (q t) t) :
    ∃ t ∈ Ioo (0:ℝ) 1, f y / (y*(1-y)) = -(q t)/2 := by
  let c := f y / (y*(1-y))
  let g := fun x => f x - c*(x*(1-x))
  let d := fun x => p x - c*(1-2*x)
  have hg (x : ℝ) (hx : x ∈ Icc (0:ℝ) 1) : HasDerivAt g (d x) x := by
    have dx := hasDerivAt_id' x
    have e := (h x hx).sub ((dx.mul ((hasDerivAt_const x (1:ℝ)).sub dx)).const_mul c)
    convert e using 1
    dsimp [d]
    ring
  have hd (x : ℝ) (hx : x ∈ Ioo (0:ℝ) 1) : HasDerivAt d (q x+2*c) x := by
    have dx := hasDerivAt_id' x
    have e := (k x hx).sub (((hasDerivAt_const x (1:ℝ)).sub (dx.const_mul 2)).const_mul c)
    convert e using 1
    ring
  have cg : ContinuousOn g (Icc (0:ℝ) 1) :=
    fun x hx => (hg x hx).continuousAt.continuousWithinAt
  have e0 : g 0 = 0 := by simp [g,a]
  have e1 : g 1 = 0 := by simp [g,b]
  have ey : g y = 0 := by
    have ny : y*(1-y) ≠ 0 := mul_ne_zero hy.ne' (sub_pos.mpr hz).ne'
    exact sub_eq_zero.mpr (div_mul_cancel₀ (f y) ny).symm
  obtain ⟨u,hu,du⟩ := exists_hasDerivAt_eq_zero (f':=d) hy
    (cg.mono (fun _ hx => ⟨hx.1,hx.2.trans hz.le⟩)) (e0.trans ey.symm)
    (fun x hx => hg x ⟨hx.1.le,(hx.2.trans hz).le⟩)
  obtain ⟨v,hv,dv⟩ := exists_hasDerivAt_eq_zero (f':=d) hz
    (cg.mono (fun _ hx => ⟨hy.le.trans hx.1,hx.2⟩)) (ey.trans e1.symm)
    (fun x hx => hg x ⟨(hy.trans hx.1).le,hx.2.le⟩)
  have inc (x : ℝ) (hx : x ∈ Icc u v) : x ∈ Ioo (0:ℝ) 1 :=
    ⟨hu.1.trans_le hx.1, hx.2.trans_lt hv.2⟩
  have cd : ContinuousOn d (Icc u v) :=
    fun x hx => (hd x (inc x hx)).continuousAt.continuousWithinAt
  obtain ⟨t,ht,dt⟩ := exists_hasDerivAt_eq_zero (f':=fun x => q x+2*c)
    (hu.2.trans hv.1) cd (du.trans dv.symm)
    (fun x hx => hd x (inc x ⟨hx.1.le,hx.2.le⟩))
  refine ⟨t,inc t ⟨ht.1.le,ht.2.le⟩,?_⟩
  change c = -(q t)/2
  linarith only [dt]

theorem frontier {R p q : ℝ → ℝ} {U D y lo hi : ℝ}
    (hy : 0 < y) (hz : y < 1) (hD : 0 < D) (b : R D = 0)
    (h : ∀ t ∈ Icc (0:ℝ) D, HasDerivAt R (p t) t)
    (k : ∀ t ∈ Ioo (0:ℝ) D, HasDerivAt p (q t) t)
    (bound : ∀ t ∈ Ioo (0:ℝ) D,
      lo < -(U^2*D^2*q t)/(2*(R 0)^2) ∧ -(U^2*D^2*q t)/(2*(R 0)^2) < hi) :
    let z := U^2*(R (y*D)-(1-y)*R 0)/((R 0)^2*y*(1-y))
    lo < z ∧ z < hi := by
  let C := U^2/(R 0)^2
  let f := fun t => C*(R (t*D)-(1-t)*R 0)
  let g := fun t => C*(p (t*D)*D+R 0)
  let j := fun t => C*(q (t*D)*D*D)
  have a : f 0 = 0 := by simp [f]
  have e : f 1 = 0 := by simp [f,b]
  have df (t : ℝ) (ht : t ∈ Icc (0:ℝ) 1) : HasDerivAt f (g t) t := by
    have v : t*D ∈ Icc (0:ℝ) D :=
      ⟨mul_nonneg ht.1 hD.le, mul_le_of_le_one_left hD.le ht.2⟩
    have dx := hasDerivAt_id' t
    have u := (h _ v).comp t (dx.mul_const D)
    have w := (u.sub (((hasDerivAt_const t (1:ℝ)).sub dx).mul_const (R 0))).const_mul C
    convert w using 1
    dsimp [g]
    ring
  have dg (t : ℝ) (ht : t ∈ Ioo (0:ℝ) 1) : HasDerivAt g (j t) t := by
    have v : t*D ∈ Ioo (0:ℝ) D :=
      ⟨mul_pos ht.1 hD, mul_lt_of_lt_one_left hD ht.2⟩
    have u := (k _ v).comp t ((hasDerivAt_id' t).mul_const D)
    have w := (((u.mul_const D).add_const (R 0))).const_mul C
    convert w using 1
    dsimp [j]
    ring
  obtain ⟨t,ht,hc⟩ := chord hy hz a e df dg
  have v := bound (t*D) ⟨mul_pos ht.1 hD, mul_lt_of_lt_one_left hD ht.2⟩
  have eq : U^2*(R (y*D)-(1-y)*R 0)/((R 0)^2*y*(1-y)) =
      -(U^2*D^2*q (t*D))/(2*(R 0)^2) := by
    calc
      _ = f y / (y*(1-y)) := by dsimp [f,C]; simp only [div_eq_mul_inv, mul_inv]; ring
      _ = -(j t)/2 := hc
      _ = _ := by dsimp [j,C]; simp only [div_eq_mul_inv, mul_inv]; ring
  dsimp only
  rw [eq]
  exact v

theorem price_identity {L₁ L₂ T₁ T₂ d e r : ℝ}
    (v : T₁*d = -1) (a : T₂*d^2+T₁*e = 0)
    (b : r = L₂*d^2+L₁*e) : r = (L₂-(L₁/T₁)*T₂)/T₁^2 := by
  have hn : T₁ ≠ 0 := by intro h; rw [h,zero_mul] at v; norm_num at v
  have he : d = -1/T₁ := (eq_div_iff hn).mpr (by rw [mul_comm]; exact v)
  have hx : e = -(T₂*d^2)/T₁ := (eq_div_iff hn).mpr (by rw [mul_comm]; linarith only [a])
  rw [b,hx,he]
  field_simp
  ring

theorem absorb {E Y M X H L : ℝ}
    (hy : 0 ≤ Y) (hm : 0 ≤ M) (hx : 0 ≤ X)
    (cost : 0.028*0.24*Y-0.034*H + 0.26*M + X/2 - L ≤ -2*E)
    (cap : L ≤ 0.00032*(Y+M+X)+0.002*X)
    (signed : H ≤ 6.75*(M+X)) :
    0.006*Y+0.029*(M+X) ≤ -2*E := by
  linarith only [hy,hm,hx,cost,cap,signed]

#print axioms NorthCurve.chord
#print axioms NorthCurve.frontier
#print axioms NorthCurve.price_identity
#print axioms NorthCurve.absorb
end
end NorthCurve
