import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.Calculus.InverseFunctionTheorem.FDeriv
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Data.Fin.VecNotation
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Topology.Order.IntermediateValue

/-!
# Local gravity readings for point sources

FiniteWitness-AI. Companion to https://clawrxiv.io/abs/2612.03022.
Lean 4.22.0 and Mathlib. The full proofs of the geometric and generic lower bounds
are in the paper. This file collects only the formal components listed in Section 30.
For the separate modules, integer computations and checker, see Gravity-probes.zip.
-/

-- TwoTides.lean
namespace TwoTides
noncomputable section
set_option maxHeartbeats 1000000
variable {V I J : Type*} [Fintype I] [Fintype J]

/-- A positive finite family of directional readings with one common unit
    normal and one isolating test per source. No coordinate basis is needed. -/
structure Scene (V I : Type*) (g : V → V → ℝ) where
  w : I → ℝ
  f : I → V → ℝ
  pos : ∀ i, 0 < w i
  normal : V
  unit : g normal normal = 1
  zero : ∀ i, f i normal = 0
  probe : I → V
  one : ∀ i, f i (probe i) = 1
  off : ∀ i j, j ≠ i → f j (probe i) = 0
  tr : ℝ
  h : V → ℝ

variable {g : V → V → ℝ}
namespace Scene
variable (A : Scene V I g) (B : Scene V J g)

def second (x y : V) := ∑ i, A.w i * A.f i x * A.f i y
def third (x y z : V) := ∑ i, A.w i * A.f i x * A.f i y * A.f i z
def q (x y : V) := 3 * A.second x y - g x y * A.tr
def o (x y z : V) := 5 * A.third x y z - g x y * A.h z - g x z * A.h y - g y z * A.h x

theorem second_probe (i : I) (v : V) :
    A.second (A.probe i) v = A.w i * A.f i v := by
  unfold second
  rw [Finset.sum_eq_single i]
  · simp [A.one]
  · intro j _ h
    simp [A.off i j h]
  · simp

theorem third_probe (i : I) (y z : V) :
    A.third (A.probe i) y z = A.w i * A.f i y * A.f i z := by
  unfold third
  rw [Finset.sum_eq_single i]
  · simp [A.one]
  · intro j _ h
    simp [A.off i j h]
  · simp

theorem swap2 (x y : V) : A.second x y = A.second y x := by
  unfold second
  apply Finset.sum_congr rfl
  intros
  ring

theorem swap3 (x y z : V) : A.third x y z = A.third y x z := by
  unfold third
  apply Finset.sum_congr rfl
  intros
  ring

theorem trace_le (eq : A.q = B.q) : A.tr ≤ B.tr := by
  have H : A.q A.normal A.normal = B.q A.normal A.normal := by rw [eq]
  have hn : 0 ≤ B.second A.normal A.normal := by
    apply Finset.sum_nonneg
    intro i _
    rw [mul_assoc]
    exact mul_nonneg (B.pos i).le (mul_self_nonneg _)
  have z : A.second A.normal A.normal = 0 := by simp [second, A.zero]
  simp only [q, z, A.unit] at H
  linarith

theorem restore2 (eq : A.q = B.q) : A.second = B.second := by
  have ht := le_antisymm (A.trace_le B eq) (B.trace_le A eq.symm)
  funext x y
  have H : A.q x y = B.q x y := by rw [eq]
  unfold q at H
  rw [ht] at H
  linarith

theorem shared_normal (eq : A.q = B.q) (j : J) : B.f j A.normal = 0 := by
  have z : B.second A.normal A.normal = 0 := by
    rw [← A.restore2 B eq]
    simp [second, A.zero]
  have nn : ∀ k ∈ Finset.univ, 0 ≤ B.w k * B.f k A.normal * B.f k A.normal := by
    intro k _
    rw [mul_assoc]
    exact mul_nonneg (B.pos k).le (mul_self_nonneg _)
  unfold second at z
  have t := (Finset.sum_eq_zero_iff_of_nonneg nn).mp z j (Finset.mem_univ j)
  simpa [mul_eq_zero, (B.pos j).ne'] using t

theorem restore3 (eq : A.q = B.q) (eo : A.o = B.o) : A.third = B.third := by
  have e (x : V) : A.o A.normal A.normal x = B.o A.normal A.normal x := by rw [eo]
  have h (x : V) := e x
  simp only [o, third, A.zero, A.shared_normal B eq, mul_zero, zero_mul,
    Finset.sum_const_zero, A.unit] at h
  have hn : A.h A.normal = B.h A.normal := by
    have l := h A.normal
    rw [A.unit] at l
    linarith
  have hh : A.h = B.h := by
    funext x
    have l := h x
    rw [hn] at l
    linarith
  funext x y z
  have l : A.o x y z = B.o x y z := by rw [eo]
  unfold o at l
  rw [hh] at l
  linarith

/-- A mixed pair of probes isolates one atom on each side. -/
theorem match_atom (eq : A.q = B.q) (eo : A.o = B.o) (i : I) :
    ∃ j, A.f i = B.f j ∧ A.w i = B.w j := by
  have e2 := A.restore2 B eq
  have e3 := A.restore3 B eq eo
  obtain ⟨j,hj⟩ : ∃ j, B.f j (A.probe i) ≠ 0 := by
    by_contra! h
    have z : B.second (A.probe i) (A.probe i) = 0 := by simp [second, h]
    rw [← e2, A.second_probe, A.one, mul_one] at z
    exact (A.pos i).ne' z
  have mix : A.w i * A.f i (B.probe j) = B.w j * B.f j (A.probe i) := by
    rw [← A.second_probe, e2, B.swap2, B.second_probe]
  have same : A.f i = B.f j := by
    funext x
    have l : A.third (A.probe i) (B.probe j) x = B.third (A.probe i) (B.probe j) x := by rw [e3]
    rw [A.third_probe, B.swap3, B.third_probe, mix] at l
    exact mul_left_cancel₀ (mul_ne_zero (B.pos j).ne' hj) l
  refine ⟨j,same,?_⟩
  have h1 := A.one i
  rw [same] at h1
  simpa [same, B.one, h1] using mix

theorem identify (eq : A.q = B.q) (eo : A.o = B.o) :
    Set.range (fun i => (A.f i,A.w i)) = Set.range (fun j => (B.f j,B.w j)) := by
  apply Set.Subset.antisymm
  · rintro _ ⟨i,rfl⟩
    obtain ⟨j,h,k⟩ := A.match_atom B eq eo i
    exact ⟨j,by simp [h,k]⟩
  · rintro _ ⟨j,rfl⟩
    obtain ⟨i,h,k⟩ := B.match_atom A eq.symm eo.symm j
    exact ⟨i,by simp [h,k]⟩

end Scene
end
end TwoTides

-- TideCone.lean
namespace TideCone
noncomputable section
set_option maxHeartbeats 1200000
/-- Values of a binary cubic on the axes and two diagonals, after
    restoring the planar trace. -/
def cubic (a b c d x y : ℝ) : ℝ :=
  a*x^3 + 3*b*x^2*y + 3*c*x*y^2 + d*y^3

theorem plane_four (a b c d A B C D : ℝ)
    (hx : cubic a b c d 1 0 = cubic A B C D 1 0)
    (hy : cubic a b c d 0 1 = cubic A B C D 0 1)
    (hp : cubic a b c d 1 1 = cubic A B C D 1 1)
    (hm : cubic a b c d 1 (-1) = cubic A B C D 1 (-1)) :
    a=A ∧ b=B ∧ c=C ∧ d=D := by
  unfold cubic at *
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem trace_inverse (a b c d : ℝ) :
    let A := 2*a-3*c
    let B := 4*b-d
    let C := 4*c-a
    let D := 2*d-3*b
    A+C=a+c ∧ B+D=b+d ∧
    5*a=A+3*(A+C) ∧ 5*b=B+(B+D) ∧
    5*c=C+(A+C) ∧ 5*d=D+3*(B+D) := by
  dsimp only
  constructor
  · ring
  constructor
  · ring
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

def defect (a b c d : ℝ) := a*c+b*d-b^2-c^2

theorem cone (a b c d : ℝ) :
    c*(a-c)-b*(b-d) = defect a b c d := by
  unfold defect
  ring

theorem perpendicular (x y u v : ℝ) :
    defect (u*x^3-v*y^3) (u*x*x*y+v*y*y*x)
      (u*x*y*y-v*y*x*x) (u*y^3+v*x^3) = 0 := by
  unfold defect
  ring

/-- Matrix lines on the rank-one cone. The two translates differ
    by the prescribed matrix for every t. -/
theorem chords (a b c d t : ℝ) :
    a*(c*t)-(a*t)*c = 0 ∧
    0*(c*t-d)-(a*t-b)*0 = 0 ∧
    a*t-(a*t-b)=b ∧ c*t-(c*t-d)=d := by
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

/-- Unnormalized directional evaluation of a harmonic cubic. -/
def reading (a b c d e f g x y z : ℝ) :=
  a*(x^3-3*x*z^2) + b*(3*y*(x^2-z^2)) + c*z*(3*x^2-z^2) +
  d*(3*x*(y^2-z^2)) + e*(6*x*y*z) + f*(y^3-3*y*z^2) + g*z*(3*y^2-z^2)

theorem six_kernel (a b c d e f g : ℝ)
    (r1 : reading a b c d e f g 0 1 1 = 0)
    (r2 : reading a b c d e f g 1 (-1) (-1) = 0)
    (r3 : reading a b c d e f g 1 (-1) 1 = 0)
    (r4 : reading a b c d e f g 1 0 (-1) = 0)
    (r5 : reading a b c d e f g 1 0 1 = 0)
    (r6 : reading a b c d e f g 1 1 1 = 0) :
    a= -3*b ∧ c= -b ∧ d=2*b ∧ e= -b ∧ f= -3*b ∧ g= -2*b := by
  unfold reading at *
  repeat' apply And.intro
  all_goals linarith
end
end TideCone

-- BoundedRay.lean
namespace TideCone
noncomputable section
set_option maxHeartbeats 1500000

/-- Ratio of the two positive quadratic eigenvalues is w in (0,1].
    A known nonzero multiplier is removed from each reading. -/
def level (w b d : ℝ) := 2*w*d-3*b
def ray (w t a b c d : ℝ) :=
  (2*w*t^3-5*t)*a + (12*w*t^2-5)*b + (10*w*t-3*w^2*t^3)*c - 3*w^2*t^2*d

theorem gap (w L b B : ℝ) (hw : 0 < 3-2*w) (hne : b ≠ B)
    (lb : b*((3-2*w)*b+L)=0) (lB : B*((3-2*w)*B+L)=0) :
    |L| = (3-2*w)*|b-B| := by
  have e : (3-2*w)*(b+B)+L=0 := by
    apply (mul_eq_zero.mp (show (b-B)*((3-2*w)*(b+B)+L)=0 by
      linear_combination lb-lB)).resolve_left (sub_ne_zero.mpr hne)
  have hg : |L| = (3-2*w)*|b+B| := by
    rw [show L = -((3-2*w)*(b+B)) by linarith, abs_neg, abs_mul, abs_of_pos hw]
  have z : b=0 ∨ B=0 := by
    rcases mul_eq_zero.mp lb with h | h
    · exact Or.inl h
    · right
      have h1 : (3-2*w)*B = 0 := by linarith
      exact (mul_eq_zero.mp h1).resolve_left hw.ne'
  rcases z with z | z
  · simpa [z] using hg
  · simpa [z] using hg

theorem tilt_bounds (w t : ℝ) (hw : 0 < w) (hw1 : w ≤ 1)
    (ht : 0 < t) (ht1 : t ≤ 1/4) :
    0 < 10*t-4*w*t^3 ∧ 10*t-4*w*t^3 ≤ 10*t ∧ 9 ≤ 10-15*w*t^2 := by
  have h : w*t^2 ≤ 1/16 := by
    have h1 := mul_le_mul_of_nonneg_right hw1 (sq_nonneg t)
    nlinarith
  have z := mul_le_mul_of_nonneg_right h ht.le
  constructor
  · nlinarith
  constructor
  · have q : 0 ≤ w*t^3 := by positivity
    linarith
  · linarith

theorem bounded_branch (w t M a b d A B D : ℝ)
    (hw : 0 < w) (hw1 : w ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1/4)
    (ha : |a| ≤ M) (hA : |A| ≤ M)
    (ca : defect a b 0 d = 0) (cA : defect A B 0 D = 0)
    (hl : level w b d = level w B D)
    (small : level w b d = 0 ∨ 4*M*t*(3-2*w) ≤ |level w b d|)
    (hr : ray w t a b 0 d = ray w t A B 0 D) :
    a=A ∧ b=B ∧ d=D := by
  have hw2 : 0 < 3-2*w := by linarith
  obtain ⟨hp,hp1,hq⟩ := tilt_bounds w t hw hw1 ht ht1
  have he : (10*t-4*w*t^3)*(a-A)=(10-15*w*t^2)*(B-b) := by
    unfold ray at hr
    unfold level at hl
    linear_combination -2*hr - 3*w*t^2*hl
  have hb : b = B := by
    by_contra hne
    have h1 : b*((3-2*w)*b+level w b d) = 0 := by
      unfold level
      unfold defect at ca
      linear_combination 2*w*ca
    have h2 : B*((3-2*w)*B+level w b d) = 0 := by
      rw [hl]
      unfold level
      unfold defect at cA
      linear_combination 2*w*cA
    have g := gap _ _ _ _ hw2 hne h1 h2
    have hn := abs_pos.mpr (sub_ne_zero.mpr hne)
    have hg : 4*M*t ≤ |b-B| := by
      rcases small with s | s
      · rw [s,abs_zero] at g
        exact False.elim ((mul_pos hw2 hn).ne g)
      · apply le_of_mul_le_mul_left _ hw2
        rw [← g,mul_comm (3-2*w)]
        exact s
    have hm : |a-A| ≤ 2*M := by linarith [abs_sub a A]
    have hy := congrArg abs he
    rw [abs_mul,abs_mul,abs_of_pos hp,abs_of_pos (show 0 < 10-15*w*t^2 by linarith),
        abs_sub_comm B b] at hy
    have upper := mul_le_mul hp1 hm (abs_nonneg _) (by positivity)
    have lower := mul_le_mul_of_nonneg_right hq hn.le
    nlinarith only [upper,lower,hy,hg,hn]
  rw [hb,sub_self,mul_zero] at he
  have h : a-A=0 := (mul_eq_zero.mp he).resolve_left hp.ne'
  have hd : d=D := by
    rw [hb] at hl
    unfold level at hl
    apply sub_eq_zero.mp
    apply (mul_eq_zero.mp (show w*(d-D)=0 by linarith)).resolve_left hw.ne'
  exact ⟨sub_eq_zero.mp h,hb,hd⟩

theorem pivot_branch (w a b c d A B D : ℝ) (hw : 0 < w) (hc : c ≠ 0)
    (ha : defect a b c d = 0) (hA : defect A B c D = 0)
    (hl : level w b d = level w B D)
    (h : b=B) : a=A ∧ d=D := by
  subst B
  unfold level at hl
  have hd : d=D := by
    apply sub_eq_zero.mp
    exact (mul_eq_zero.mp (show w*(d-D)=0 by linarith)).resolve_left hw.ne'
  subst D
  unfold defect at ha hA
  refine ⟨sub_eq_zero.mp ?_,rfl⟩
  exact (mul_eq_zero.mp (show (a-A)*c=0 by linarith)).resolve_right hc
end
end TideCone

-- ThreeMap.lean
noncomputable section
namespace ThreeMap
open Filter Topology
abbrev X := Fin 12 → ℝ
set_option maxHeartbeats 1000000
set_option maxRecDepth 4096

/-- Five quadratic and seven cubic coordinates per atom. The inputs are
    weight and reciprocal position. Both tensors are symmetric trace-free. -/
def atom {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : Fin 12 → K :=
  let r := x*x + y*y + z*z
  ![w*(3*x*x-r), w*(3*y*y-r), w*(3*x*y), w*(3*x*z), w*(3*y*z),
    w*(5*x*x*x-3*x*r), w*(5*x*x*y-y*r), w*(5*x*x*z-z*r),
    w*(5*x*y*y-x*r), w*(5*x*y*z), w*(5*y*y*y-3*y*r), w*(5*y*y*z-z*r)]

def measure {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (p : Fin 12 → K) (i : Fin 12) : K :=
  atom (p 0) (p 1) (p 2) (p 3) i + atom (p 4) (p 5) (p 6) (p 7) i +
  atom (p 8) (p 9) (p 10) (p 11) i

def F (p : X) : X := measure p
def pos : X := ![1,2,1,0, 1,0,2,1, 1,1,0,2]
def neg : X := ![1,0,-1,-2, 1,-2,0,-1, 1,-1,-2,0]
def obs : X := ![0,0,6,6,6, 0,5,-5,-5,0,0,5]

@[simp] theorem pos_0 : pos 0 = 1 := rfl
@[simp] theorem pos_1 : pos 1 = 2 := rfl
@[simp] theorem pos_2 : pos 2 = 1 := rfl
@[simp] theorem pos_3 : pos 3 = 0 := rfl
@[simp] theorem pos_4 : pos 4 = 1 := rfl
@[simp] theorem pos_5 : pos 5 = 0 := rfl
@[simp] theorem pos_6 : pos 6 = 2 := rfl
@[simp] theorem pos_7 : pos 7 = 1 := rfl
@[simp] theorem pos_8 : pos 8 = 1 := rfl
@[simp] theorem pos_9 : pos 9 = 1 := rfl
@[simp] theorem pos_10 : pos 10 = 0 := rfl
@[simp] theorem pos_11 : pos 11 = 2 := rfl
@[simp] theorem neg_0 : neg 0 = 1 := rfl
@[simp] theorem neg_1 : neg 1 = 0 := rfl
@[simp] theorem neg_2 : neg 2 = (-1) := rfl
@[simp] theorem neg_3 : neg 3 = (-2) := rfl
@[simp] theorem neg_4 : neg 4 = 1 := rfl
@[simp] theorem neg_5 : neg 5 = (-2) := rfl
@[simp] theorem neg_6 : neg 6 = 0 := rfl
@[simp] theorem neg_7 : neg 7 = (-1) := rfl
@[simp] theorem neg_8 : neg 8 = 1 := rfl
@[simp] theorem neg_9 : neg 9 = (-1) := rfl
@[simp] theorem neg_10 : neg 10 = (-2) := rfl
@[simp] theorem neg_11 : neg 11 = 0 := rfl

theorem positive_image : F pos = obs := by
  funext i
  fin_cases i <;> norm_num [F,measure,atom,obs]
theorem negative_image : F neg = obs := by
  funext i
  fin_cases i <;> norm_num [F,measure,atom,obs]

structure Germ (p : X) where
  f : X → ℝ
  d : X →L[ℝ] ℝ
  good : HasStrictFDerivAt f d p

namespace Germ
variable {p : X}
instance (n : ℕ) : OfNat (Germ p) n :=
  ⟨⟨fun _ => (n:ℝ),0,hasStrictFDerivAt_const _ _⟩⟩
instance : Add (Germ p) :=
  ⟨fun a b => ⟨a.f + b.f,a.d + b.d,a.good.add b.good⟩⟩
instance : Sub (Germ p) :=
  ⟨fun a b => ⟨a.f - b.f,a.d - b.d,a.good.sub b.good⟩⟩
instance : Mul (Germ p) :=
  ⟨fun a b => ⟨a.f * b.f,a.f p • b.d + b.f p • a.d,a.good.mul b.good⟩⟩
def coord (p : X) (i : Fin 12) : Germ p :=
  ⟨fun x => x i,ContinuousLinearMap.proj i,hasStrictFDerivAt_apply i p⟩

@[simp] theorem ca (i : Fin 12) (x : X) : (coord p i).f x = x i := rfl
@[simp] theorem cd (i : Fin 12) (v : X) : (coord p i).d v = v i := rfl
@[simp] theorem addval (a b : Germ p) (x : X) : (a+b).f x = a.f x + b.f x := rfl
@[simp] theorem subval (a b : Germ p) (x : X) : (a-b).f x = a.f x - b.f x := rfl
@[simp] theorem mulval (a b : Germ p) (x : X) : (a*b).f x = a.f x * b.f x := rfl
@[simp] theorem addder (a b : Germ p) (v : X) : (a+b).d v = a.d v + b.d v := rfl
@[simp] theorem subder (a b : Germ p) (v : X) : (a-b).d v = a.d v - b.d v := rfl
@[simp] theorem mulder (a b : Germ p) (v : X) :
    (a*b).d v = a.f p * b.d v + b.f p * a.d v := rfl
@[simp] theorem f3 (x : X) : (3 : Germ p).f x = 3 := by change ((3:ℕ):ℝ) = _; norm_num
@[simp] theorem f5 (x : X) : (5 : Germ p).f x = 5 := by change ((5:ℕ):ℝ) = _; norm_num
@[simp] theorem d3 (v : X) : (3 : Germ p).d v = 0 := rfl
@[simp] theorem d5 (v : X) : (5 : Germ p).d v = 0 := rfl
end Germ

def DF (p : X) : X →L[ℝ] X :=
  ContinuousLinearMap.pi (fun i => (measure (Germ.coord p) i).d)

theorem strict (p : X) : HasStrictFDerivAt F (DF p) p := by
  have eq : F = (fun x i => (measure (Germ.coord p) i).f x) := by
    funext x i
    fin_cases i <;> simp [F,measure,atom]
  rw [eq]
  exact hasStrictFDerivAt_pi.mpr (fun i => (measure (Germ.coord p) i).good)

theorem onto (p : X) (h : ∀ v : X, DF p v = 0 → v = 0) :
    map F (𝓝 p) = 𝓝 (F p) := by
  apply (strict p).map_nhds_eq_of_surj
  apply LinearMap.range_eq_top.mpr
  apply LinearMap.injective_iff_surjective.mp
  intro u v he
  exact sub_eq_zero.mp (h (u-v) (by rw [map_sub]; exact sub_eq_zero.mpr he))

end ThreeMap
end

-- ThreeKernels.lean
noncomputable section
namespace ThreeMap
set_option maxHeartbeats 5000000
set_option maxRecDepth 4096

@[simp] theorem atom_0 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 0 = w*(3*x*x-(x*x + y*y + z*z)) := by rfl
@[simp] theorem atom_1 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 1 = w*(3*y*y-(x*x + y*y + z*z)) := by rfl
@[simp] theorem atom_2 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 2 = w*(3*x*y) := by rfl
@[simp] theorem atom_3 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 3 = w*(3*x*z) := by rfl
@[simp] theorem atom_4 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 4 = w*(3*y*z) := by rfl
@[simp] theorem atom_5 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 5 = w*(5*x*x*x-3*x*(x*x + y*y + z*z)) := by rfl
@[simp] theorem atom_6 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 6 = w*(5*x*x*y-y*(x*x + y*y + z*z)) := by rfl
@[simp] theorem atom_7 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 7 = w*(5*x*x*z-z*(x*x + y*y + z*z)) := by rfl
@[simp] theorem atom_8 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 8 = w*(5*x*y*y-x*(x*x + y*y + z*z)) := by rfl
@[simp] theorem atom_9 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 9 = w*(5*x*y*z) := by rfl
@[simp] theorem atom_10 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 10 = w*(5*y*y*y-3*y*(x*x + y*y + z*z)) := by rfl
@[simp] theorem atom_11 {K : Type} [Add K] [Sub K] [Mul K] [OfNat K 3] [OfNat K 5]
    (w x y z : K) : atom w x y z 11 = w*(5*y*y*z-z*(x*x + y*y + z*z)) := by rfl

theorem pos_row0 (v : X) :
    DF pos v 0 = 7 * v 0 + 8 * v 1 - 2 * v 2 - 5 * v 4 - 4 * v 6 - 2 * v 7 - 2 * v 8 + 4 * v 9 - 4 * v 11 := by
  norm_num [DF,measure]
  ring

theorem pos_row1 (v : X) :
    DF pos v 1 = -2 * v 0 - 4 * v 1 + 4 * v 2 + 7 * v 4 + 8 * v 6 - 2 * v 7 - 5 * v 8 - 2 * v 9 - 4 * v 11 := by
  norm_num [DF,measure]
  ring

theorem pos_row2 (v : X) :
    DF pos v 2 = 6 * v 0 + 3 * v 1 + 6 * v 2 + 6 * v 5 + 3 * v 10 := by
  norm_num [DF,measure]
  ring

theorem pos_row3 (v : X) :
    DF pos v 3 = 6 * v 3 + 3 * v 5 + 6 * v 8 + 6 * v 9 + 3 * v 11 := by
  norm_num [DF,measure]
  ring

theorem pos_row4 (v : X) :
    DF pos v 4 = 3 * v 3 + 6 * v 4 + 3 * v 6 + 6 * v 7 + 6 * v 10 := by
  norm_num [DF,measure]
  ring

theorem pos_row5 (v : X) :
    DF pos v 5 = 10 * v 0 + 21 * v 1 - 12 * v 2 - 15 * v 5 - 10 * v 8 - 6 * v 9 - 12 * v 11 := by
  norm_num [DF,measure]
  ring

theorem pos_row6 (v : X) :
    DF pos v 6 = 15 * v 0 + 16 * v 1 + 13 * v 2 - 10 * v 4 - 13 * v 6 - 4 * v 7 := by
  norm_num [DF,measure]
  ring

theorem pos_row7 (v : X) :
    DF pos v 7 = 15 * v 3 - 5 * v 4 - 4 * v 6 - 7 * v 7 + 16 * v 9 - 8 * v 11 := by
  norm_num [DF,measure]
  ring

theorem pos_row8 (v : X) :
    DF pos v 8 = -8 * v 1 + 16 * v 2 + 15 * v 5 - 5 * v 8 - 7 * v 9 - 4 * v 11 := by
  norm_num [DF,measure]
  ring

theorem pos_row9 (v : X) :
    DF pos v 9 = 10 * v 3 + 10 * v 5 + 10 * v 10 := by
  norm_num [DF,measure]
  ring

theorem pos_row10 (v : X) :
    DF pos v 10 = -10 * v 0 - 12 * v 1 - 6 * v 2 + 10 * v 4 + 21 * v 6 - 12 * v 7 - 15 * v 10 := by
  norm_num [DF,measure]
  ring

theorem pos_row11 (v : X) :
    DF pos v 11 = 15 * v 4 + 16 * v 6 + 13 * v 7 - 10 * v 8 - 4 * v 9 - 13 * v 11 := by
  norm_num [DF,measure]
  ring

theorem pos_kernel (v : X) (hv : DF pos v = 0) : v = 0 := by
  have e0 := congrFun hv 0
  rw [pos_row0, Pi.zero_apply] at e0
  have e1 := congrFun hv 1
  rw [pos_row1, Pi.zero_apply] at e1
  have e2 := congrFun hv 2
  rw [pos_row2, Pi.zero_apply] at e2
  have e3 := congrFun hv 3
  rw [pos_row3, Pi.zero_apply] at e3
  have e4 := congrFun hv 4
  rw [pos_row4, Pi.zero_apply] at e4
  have e5 := congrFun hv 5
  rw [pos_row5, Pi.zero_apply] at e5
  have e6 := congrFun hv 6
  rw [pos_row6, Pi.zero_apply] at e6
  have e7 := congrFun hv 7
  rw [pos_row7, Pi.zero_apply] at e7
  have e8 := congrFun hv 8
  rw [pos_row8, Pi.zero_apply] at e8
  have e9 := congrFun hv 9
  rw [pos_row9, Pi.zero_apply] at e9
  have e10 := congrFun hv 10
  rw [pos_row10, Pi.zero_apply] at e10
  have e11 := congrFun hv 11
  rw [pos_row11, Pi.zero_apply] at e11
  funext i
  fin_cases i
  · have aux : (810 : ℝ) * v 0 = 0 := by
      linear_combination -160 * e0 - 590 * e1 + 395 * e2 - 545 * e3 + 555 * e4 + 31 * e5 + 12 * e6 + 197 * e7 + 72 * e8 - 135 * e9 + 211 * e10 - 67 * e11
    change v 0 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 1 = 0 := by
      linear_combination 660 * e0 + 1440 * e1 - 1100 * e2 + 1420 * e3 - 1130 * e4 - 78 * e5 + 84 * e6 - 576 * e7 - 156 * e8 + 351 * e9 - 438 * e10 + 156 * e11
    change v 1 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 2 = 0 := by
      linear_combination -420 * e0 + 270 * e1 + 175 * e2 + 85 * e3 - 665 * e4 - 69 * e5 + 102 * e6 + 27 * e7 - 228 * e8 + 108 * e9 - 159 * e10 + 183 * e11
    change v 2 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 3 = 0 := by
      linear_combination -240 * e0 - 900 * e1 - 20 * e2 - 830 * e3 + 850 * e4 - 60 * e5 + 300 * e6 + 270 * e7 + 60 * e8 + 81 * e9 + 390 * e10 + 30 * e11
    change v 3 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (810 : ℝ) * v 4 = 0 := by
      linear_combination 590 * e0 + 430 * e1 - 545 * e2 + 555 * e3 + 395 * e4 + 67 * e5 - 72 * e6 - 211 * e7 + 264 * e8 - 135 * e9 - 41 * e10 - 199 * e11
    change v 4 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 5 = 0 := by
      linear_combination 900 * e0 + 660 * e1 - 830 * e2 + 850 * e3 - 20 * e4 - 30 * e5 - 60 * e6 - 390 * e7 + 240 * e8 + 81 * e9 - 120 * e10 - 90 * e11
    change v 5 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 6 = 0 := by
      linear_combination -1440 * e0 - 780 * e1 + 1420 * e2 - 1130 * e3 - 1100 * e4 - 156 * e5 + 156 * e6 + 438 * e7 - 732 * e8 + 351 * e9 + 78 * e10 + 522 * e11
    change v 6 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 7 = 0 := by
      linear_combination -270 * e0 - 690 * e1 + 85 * e2 - 665 * e3 + 175 * e4 - 183 * e5 + 228 * e6 + 159 * e7 - 156 * e8 + 108 * e9 + 159 * e10 + 261 * e11
    change v 7 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (810 : ℝ) * v 8 = 0 := by
      linear_combination -430 * e0 + 160 * e1 + 555 * e2 + 395 * e3 - 545 * e4 + 199 * e5 - 264 * e6 + 41 * e7 - 12 * e8 - 135 * e9 - 197 * e10 - 31 * e11
    change v 8 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 9 = 0 := by
      linear_combination 690 * e0 + 420 * e1 - 665 * e2 + 175 * e3 + 85 * e4 - 261 * e5 + 156 * e6 - 159 * e7 - 102 * e8 + 108 * e9 - 27 * e10 + 69 * e11
    change v 9 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 10 = 0 := by
      linear_combination -660 * e0 + 240 * e1 + 850 * e2 - 20 * e3 - 830 * e4 + 90 * e5 - 240 * e6 + 120 * e7 - 300 * e8 + 81 * e9 - 270 * e10 + 60 * e11
    change v 10 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 11 = 0 := by
      linear_combination 780 * e0 - 660 * e1 - 1130 * e2 - 1100 * e3 + 1420 * e4 - 522 * e5 + 732 * e6 - 78 * e7 - 84 * e8 + 351 * e9 + 576 * e10 + 78 * e11
    change v 11 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)

theorem neg_row0 (v : X) :
    DF neg v 0 = -5 * v 0 + 2 * v 2 + 4 * v 3 + 7 * v 4 - 8 * v 5 + 2 * v 7 - 2 * v 8 - 4 * v 9 + 4 * v 10 := by
  norm_num [DF,measure]
  ring

theorem neg_row1 (v : X) :
    DF neg v 1 = -2 * v 0 - 4 * v 2 + 4 * v 3 - 5 * v 4 + 4 * v 5 + 2 * v 7 + 7 * v 8 + 2 * v 9 - 8 * v 10 := by
  norm_num [DF,measure]
  ring

theorem neg_row2 (v : X) :
    DF neg v 2 = -3 * v 1 - 6 * v 6 + 6 * v 8 - 6 * v 9 - 3 * v 10 := by
  norm_num [DF,measure]
  ring

theorem neg_row3 (v : X) :
    DF neg v 3 = -6 * v 1 + 6 * v 4 - 3 * v 5 - 6 * v 7 - 3 * v 11 := by
  norm_num [DF,measure]
  ring

theorem neg_row4 (v : X) :
    DF neg v 4 = 6 * v 0 - 6 * v 2 - 3 * v 3 - 3 * v 6 - 6 * v 11 := by
  norm_num [DF,measure]
  ring

theorem neg_row5 (v : X) :
    DF neg v 5 = -15 * v 1 - 10 * v 4 + 21 * v 5 - 12 * v 7 + 10 * v 8 - 6 * v 9 - 12 * v 10 := by
  norm_num [DF,measure]
  ring

theorem neg_row6 (v : X) :
    DF neg v 6 = 5 * v 0 - 7 * v 2 - 4 * v 3 + 15 * v 6 + 16 * v 9 - 8 * v 10 := by
  norm_num [DF,measure]
  ring

theorem neg_row7 (v : X) :
    DF neg v 7 = 10 * v 0 - 4 * v 2 - 13 * v 3 - 15 * v 4 + 16 * v 5 + 13 * v 7 := by
  norm_num [DF,measure]
  ring

theorem neg_row8 (v : X) :
    DF neg v 8 = 10 * v 4 - 13 * v 5 - 4 * v 7 - 15 * v 8 + 13 * v 9 + 16 * v 10 := by
  norm_num [DF,measure]
  ring

theorem neg_row9 (v : X) :
    DF neg v 9 = 10 * v 1 + 10 * v 6 + 10 * v 11 := by
  norm_num [DF,measure]
  ring

theorem neg_row10 (v : X) :
    DF neg v 10 = 10 * v 0 - 6 * v 2 - 12 * v 3 - 15 * v 6 - 10 * v 8 - 12 * v 9 + 21 * v 10 := by
  norm_num [DF,measure]
  ring

theorem neg_row11 (v : X) :
    DF neg v 11 = 16 * v 2 - 8 * v 3 + 5 * v 4 - 4 * v 5 - 7 * v 7 + 15 * v 11 := by
  norm_num [DF,measure]
  ring

theorem neg_kernel (v : X) (hv : DF neg v = 0) : v = 0 := by
  have e0 := congrFun hv 0
  rw [neg_row0, Pi.zero_apply] at e0
  have e1 := congrFun hv 1
  rw [neg_row1, Pi.zero_apply] at e1
  have e2 := congrFun hv 2
  rw [neg_row2, Pi.zero_apply] at e2
  have e3 := congrFun hv 3
  rw [neg_row3, Pi.zero_apply] at e3
  have e4 := congrFun hv 4
  rw [neg_row4, Pi.zero_apply] at e4
  have e5 := congrFun hv 5
  rw [neg_row5, Pi.zero_apply] at e5
  have e6 := congrFun hv 6
  rw [neg_row6, Pi.zero_apply] at e6
  have e7 := congrFun hv 7
  rw [neg_row7, Pi.zero_apply] at e7
  have e8 := congrFun hv 8
  rw [neg_row8, Pi.zero_apply] at e8
  have e9 := congrFun hv 9
  rw [neg_row9, Pi.zero_apply] at e9
  have e10 := congrFun hv 10
  rw [neg_row10, Pi.zero_apply] at e10
  have e11 := congrFun hv 11
  rw [neg_row11, Pi.zero_apply] at e11
  funext i
  fin_cases i
  · have aux : (810 : ℝ) * v 0 = 0 := by
      linear_combination 160 * e0 - 430 * e1 + 555 * e2 - 545 * e3 + 395 * e4 + 197 * e5 + 12 * e6 + 31 * e7 + 264 * e8 + 135 * e9 - 199 * e10 - 41 * e11
    change v 0 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 1 = 0 := by
      linear_combination -240 * e0 + 660 * e1 - 850 * e2 + 830 * e3 + 20 * e4 - 270 * e5 - 300 * e6 + 60 * e7 - 240 * e8 + 81 * e9 + 90 * e10 + 120 * e11
    change v 1 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 2 = 0 := by
      linear_combination -420 * e0 - 690 * e1 + 665 * e2 - 85 * e3 - 175 * e4 - 27 * e5 - 102 * e6 + 69 * e7 + 156 * e8 + 108 * e9 - 261 * e10 - 159 * e11
    change v 2 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 3 = 0 := by
      linear_combination 660 * e0 - 780 * e1 + 1130 * e2 - 1420 * e3 + 1100 * e4 + 576 * e5 - 84 * e6 + 78 * e7 + 732 * e8 + 351 * e9 - 522 * e10 - 78 * e11
    change v 3 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (810 : ℝ) * v 4 = 0 := by
      linear_combination 430 * e0 + 590 * e1 - 545 * e2 + 395 * e3 + 555 * e4 + 41 * e5 - 264 * e6 + 199 * e7 + 72 * e8 + 135 * e9 - 67 * e10 + 211 * e11
    change v 4 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 5 = 0 := by
      linear_combination 780 * e0 + 1440 * e1 - 1420 * e2 + 1100 * e3 + 1130 * e4 + 78 * e5 - 732 * e6 + 522 * e7 + 156 * e8 + 351 * e9 - 156 * e10 + 438 * e11
    change v 5 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 6 = 0 := by
      linear_combination -660 * e0 - 900 * e1 + 830 * e2 + 20 * e3 - 850 * e4 - 120 * e5 + 240 * e6 - 90 * e7 - 60 * e8 + 81 * e9 - 30 * e10 - 390 * e11
    change v 6 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 7 = 0 := by
      linear_combination 690 * e0 + 270 * e1 - 85 * e2 - 175 * e3 + 665 * e4 + 159 * e5 - 156 * e6 + 261 * e7 + 228 * e8 + 108 * e9 - 183 * e10 + 159 * e11
    change v 7 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (810 : ℝ) * v 8 = 0 := by
      linear_combination -590 * e0 - 160 * e1 + 395 * e2 + 555 * e3 - 545 * e4 - 211 * e5 - 72 * e6 + 67 * e7 - 12 * e8 + 135 * e9 - 31 * e10 - 197 * e11
    change v 8 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 9 = 0 := by
      linear_combination -270 * e0 + 420 * e1 - 175 * e2 + 665 * e3 - 85 * e4 - 159 * e5 - 228 * e6 + 183 * e7 + 102 * e8 + 108 * e9 - 69 * e10 + 27 * e11
    change v 9 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 10 = 0 := by
      linear_combination -1440 * e0 - 660 * e1 + 1100 * e2 + 1130 * e3 - 1420 * e4 - 438 * e5 - 156 * e6 + 156 * e7 + 84 * e8 + 351 * e9 - 78 * e10 - 576 * e11
    change v 10 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)
  · have aux : (2430 : ℝ) * v 11 = 0 := by
      linear_combination 900 * e0 + 240 * e1 + 20 * e2 - 850 * e3 + 830 * e4 + 390 * e5 + 60 * e6 + 30 * e7 + 300 * e8 + 81 * e9 - 60 * e10 + 270 * e11
    change v 11 = 0
    exact (mul_eq_zero.mp aux).resolve_left (by norm_num)

end ThreeMap
end

-- ThreeOpen.lean
noncomputable section
namespace ThreeMap
open Filter Topology
set_option maxHeartbeats 1000000
set_option maxRecDepth 4096

def volume (p : X) : ℝ :=
  p 1 * (p 6 * p 11 - p 7 * p 10) -
  p 2 * (p 5 * p 11 - p 7 * p 9) +
  p 3 * (p 5 * p 10 - p 6 * p 9)

/-- A scaled xxxy component of the fourth degree harmonic. -/
def nextAtom (w x y z : ℝ) : ℝ := w*x*y*(7*x*x-3*(x*x+y*y+z*z))
def fourth (p : X) : ℝ :=
  nextAtom (p 0) (p 1) (p 2) (p 3) + nextAtom (p 4) (p 5) (p 6) (p 7) +
  nextAtom (p 8) (p 9) (p 10) (p 11)

/-- Each atom has positive weight. The three reciprocal positions are
    independent and on one side of x+y+z=0. The next measurement has
    a prescribed sign. -/
def Room (s : ℝ) : Set X :=
  {p | 0 < p 0 ∧ 0 < p 4 ∧ 0 < p 8 ∧
   0 < s * (p 1 + p 2 + p 3) ∧ 0 < s * (p 5 + p 6 + p 7) ∧
   0 < s * (p 9 + p 10 + p 11) ∧ 0 < s * volume p ∧ 0 < s * fourth p}

theorem open_room (s : ℝ) : IsOpen (Room s) := by
  unfold Room volume fourth nextAtom
  simp only [Set.setOf_and]
  repeat' apply IsOpen.inter
  all_goals apply isOpen_lt <;> fun_prop

theorem fourth_sign : fourth pos = 26 ∧ fourth neg = -16 := by
  norm_num [fourth,nextAtom]

theorem split_neighborhoods {U V : Set X} (hu : U ∈ 𝓝 pos) (hv : V ∈ 𝓝 neg) :
    F '' U ∩ F '' V ∈ 𝓝 obs := by
  apply Filter.inter_mem
  · have h := Filter.image_mem_map (m := F) hu
    rw [onto pos pos_kernel, positive_image] at h
    exact h
  · have h := Filter.image_mem_map (m := F) hv
    rw [onto neg neg_kernel, negative_image] at h
    exact h

theorem robust_ambiguity :
    ∀ᶠ y in 𝓝 obs, (∃ p ∈ Room 1, F p = y) ∧ (∃ q ∈ Room (-1), F q = y) := by
  have hp : pos ∈ Room 1 := by
    norm_num [Room,volume,fourth_sign.1]
  have hn : neg ∈ Room (-1) := by
    norm_num [Room,volume,fourth_sign.2]
  exact split_neighborhoods ((open_room 1).mem_nhds hp) ((open_room (-1)).mem_nhds hn)

end ThreeMap
end

-- Quartic.lean
noncomputable section
namespace ThreeMap
open Set
set_option maxHeartbeats 7000000
set_option maxRecDepth 6000

def zonal (d b : ℝ) : ℝ := 35*d^4-30*b*d^2+3*b^2

def readAtom (u v w x y z : ℝ) : ℝ :=
  zonal (u*x+v*y+w*z) ((u^2+v^2+w^2)*(x^2+y^2+z^2))

def orderFour (a : X) (x y z : ℝ) : ℝ :=
  a 0 * readAtom (a 1) (a 2) (a 3) x y z +
  a 4 * readAtom (a 5) (a 6) (a 7) x y z +
  a 8 * readAtom (a 9) (a 10) (a 11) x y z

theorem planes (x y z : ℝ) :
    orderFour pos x y z - orderFour neg x y z =
    840*(x-y)*(x-z)*(y-z)*(x+y+z) := by
  norm_num [orderFour,readAtom,zonal]
  ring

def layer (t x y z : ℝ) : ℝ :=
  readAtom (t+2) (t-1) (t-1) x y z +
  readAtom (t-1) (t+2) (t-1) x y z +
  readAtom (t-1) (t-1) (t+2) x y z

def cubicRoot (t : ℝ) : ℝ := 2*t^3+2*t^2-10*t-3

theorem layers (t x y z : ℝ) :
    2*(layer t x y z - t*layer 1 x y z) =
    3*(t-1)*cubicRoot t*zonal (x+y+z) (3*(x^2+y^2+z^2)) := by
  unfold layer readAtom zonal cubicRoot
  ring

theorem layer_witness :
    ∃ t : ℝ, 19/10 ≤ t ∧ t ≤ 2 ∧ cubicRoot t = 0 ∧
      ∀ x y z : ℝ, layer t x y z = t*layer 1 x y z := by
  have hc : Continuous cubicRoot := by unfold cubicRoot; fun_prop
  have hr : (0:ℝ) ∈ Icc (cubicRoot (19/10)) (cubicRoot 2) := by
    norm_num [Set.mem_Icc,cubicRoot]
  obtain ⟨t,ht,he⟩ := intermediate_value_Icc (show (19:ℝ)/10 ≤ 2 by norm_num) hc.continuousOn hr
  refine ⟨t,ht.1,ht.2,he,?_⟩
  intro x y z
  have h := layers t x y z
  rw [he] at h
  linarith only [h]

end ThreeMap
end

#print axioms TwoTides.Scene.identify
#print axioms TwoTides.Scene.restore2
#print axioms TwoTides.Scene.restore3
#print axioms TideCone.plane_four
#print axioms TideCone.trace_inverse
#print axioms TideCone.cone
#print axioms TideCone.perpendicular
#print axioms TideCone.chords
#print axioms TideCone.six_kernel
#print axioms TideCone.gap
#print axioms TideCone.tilt_bounds
#print axioms TideCone.bounded_branch
#print axioms TideCone.pivot_branch
#print axioms ThreeMap.strict
#print axioms ThreeMap.positive_image
#print axioms ThreeMap.negative_image
#print axioms ThreeMap.onto
#print axioms ThreeMap.pos_kernel
#print axioms ThreeMap.neg_kernel
#print axioms ThreeMap.robust_ambiguity
#print axioms ThreeMap.fourth_sign
#print axioms ThreeMap.split_neighborhoods
#print axioms ThreeMap.planes
#print axioms ThreeMap.layers
#print axioms ThreeMap.layer_witness
