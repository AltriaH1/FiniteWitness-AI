import Mathlib.Data.Real.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
namespace FWH
/-! Cost of the pilot, matched contrasts and a conditional numerical example.
All inputs in the numerical example are hypothetical channel data. -/

theorem lab_tap {a u : ℝ} (ha : u < a) (hu : 0 < u) :
    let f := (a-u)/(a*(1+u))
    0 < f ∧ f < 1 ∧ a*(1-f)/(1+f*a) = u := by
  have hp : 0 < a := by linarith
  dsimp
  have hf : 0 < (a-u)/(a*(1+u)) := div_pos (by linarith) (by positivity)
  refine ⟨hf, (div_lt_one (by positivity)).2 (by nlinarith), ?_⟩
  apply (div_eq_iff (by positivity : (1+(a-u)/(a*(1+u))*a) ≠ 0)).2
  field_simp
  ring

theorem lab_seed {B z : ℝ} (hb : 1 < B) (hz : 1 ≤ z) (ht : z < B) :
    B-(B^2-1)/(B+(B-z)/(B*z-1))=1/z := by
  have hp : 0 < B := by linarith
  have hq : 0 < z := by linarith
  have hr : 0 < B*z-1 := by nlinarith
  have hu : 0 < B-z := by linarith
  have hm : B+(B-z)/(B*z-1) ≠ 0 := by positivity
  have he : (B^2-1)/(B+(B-z)/(B*z-1))=B-1/z := by
    rw [div_eq_iff hm]
    field_simp
    ring
  rw [he]
  ring

theorem lab_poles {u v a b d : ℝ} (ht : 0 < a+b)
    (h1 : ∀ c : ℝ, 2*c*d-c^2*a ≤ u) (h2 : ∀ c : ℝ, 2*c*d-c^2*b ≤ v) :
    d^2/((a+b)/2) ≤ (u+v)/2 := by
  have h := add_le_add (h1 (2*d/(a+b))) (h2 (2*d/(a+b)))
  have he : 2*(2*d/(a+b))*d-(2*d/(a+b))^2*a+
            (2*(2*d/(a+b))*d-(2*d/(a+b))^2*b) = 2*(d^2/((a+b)/2)) := by
    field_simp
    ring
  rw [he] at h
  linarith

theorem lab_one_pole {s r x y z w L M : ℝ} (hs : 0 ≤ s) (hr : 0 ≤ r)
    (hx : L ≤ (x+y)/2) (hz : M ≤ (z+w)/2) (h : 1 < s*L+r*M) :
    1 < s*x+r*z ∨ 1 < s*y+r*w := by
  by_contra! h0
  linarith [mul_le_mul_of_nonneg_left hx hs, mul_le_mul_of_nonneg_left hz hr,
    h0.1,h0.2]

theorem lab_linear {c d t : ℝ} (ht : 0 < t) :
    2*c*d-c^2*t ≤ d^2/t := by
  rw [le_div_iff₀ ht]
  nlinarith [sq_nonneg (d-c*t)]

theorem lab_response {u : ℝ} (hu : 0 < u) :
    let p := 1/(1+u)
    let q := u/(1+u)^2
    4*p*q/(p+q)=4*u/((1+u)*(1+2*u)) := by
  dsimp
  field_simp
  ring

theorem lab_finite {u W a : ℝ} (hu : 0 < u) (ha : 0 < a) :
    0 < (4*u*W/((1+u)*(1+2*u))-4*u)/(8*a) ↔ (1+u)*(1+2*u) < W := by
  rw [lt_div_iff₀ (by positivity), zero_mul, sub_pos, lt_div_iff₀ (by positivity)]
  constructor
  · intro h
    exact lt_of_mul_lt_mul_left h (by positivity)
  · intro h
    exact mul_lt_mul_of_pos_left h (by positivity)

theorem lab_three {U V x y t : ℝ} (ha : 0 ≤ x) (hb : 0 ≤ y)
    (hx : x ≤ U) (hy : y ≤ x+V) :
    t-(U^2+(U+V)^2)/2 ≤ t-(x^2+y^2)/2 := by
  nlinarith [sq_le_sq₀ ha (ha.trans hx) |>.2 hx,
    sq_le_sq₀ hb (show 0 ≤ U+V by linarith) |>.2 (by linarith)]

theorem lab_table {h v d : ℝ} (hh : h^2 = (102756/100000000))
    (hv : v^2 = (509229/100000000)) (hd : d^2 = (266538/100000000)) :
    h+v ≤ (103416/1000000) ∧ 2*d ≤ (103255/1000000) := by
  have h1 : h ≤ (320556/10000000) := by nlinarith
  have h2 : v ≤ (713603/10000000) := by nlinarith
  constructor <;> nlinarith

theorem lab_example {x y : ℝ}
    (hx : (8597/10000)-((103416/1000000)^2+((103416/1000000)+(103255/1000000))^2)/2 ≤ x)
    (hy : (85358015/100000000) ≤ y) :
    let u : ℝ := 1/32
    let W := (3/4)*(x^2+y^2)/(8597/10000)
    (207/100000) < (4*u*W/((1+u)*(1+2*u))-4*u)/8 := by
  have hx' : (832995/1000000) ≤ x := by linarith
  dsimp
  have h1 := mul_self_le_mul_self (by norm_num) hx'
  have h2 := mul_self_le_mul_self (by norm_num) hy
  field_simp
  nlinarith
#print axioms lab_tap
#print axioms lab_seed
#print axioms lab_poles
#print axioms lab_one_pole
#print axioms lab_linear
#print axioms lab_response
#print axioms lab_finite
#print axioms lab_three
#print axioms lab_table
#print axioms lab_example
end FWH
