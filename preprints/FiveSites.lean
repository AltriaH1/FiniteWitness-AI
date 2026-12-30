import ContactOrder

/-!
# A regular design with positive curvature but no four-site optimum
The five rows and their first contact supply a finite certificate once
the Chebyshev support restriction has been applied.
-/
noncomputable section
open ContactOrder
namespace FiveSites
set_option maxHeartbeats 4300000

def r (u w v t : ℝ) := 5+v*t+(u-5+1/200)*t^2+(w-v)*t^3
def L (A B C D E t : ℝ) :=
    A*(r 4 (-3) (-2) t)^2 +
    B*(r 3 4 8 t)^2 +
    C*(r 3 4 3 t)^2 +
    D*(r 4 (-3) (-5) t)^2 +
    E*(r 5 0 (-3) t)^2
def M (t : ℝ) := 5-4/3*t^2+4/9*t^3
def score (A B C D E : ℝ) := -2*A+8*B+3*C-5*D-3*E
def J (t : ℝ) := -(21/20) ≤ t ∧ t ≤ 21/20

theorem envelope (x : ℝ) :
    1-(8*x^4-8*x^2+1)^2 = 16*x^2*(1-x^2)*(2*x^2-1)^2 := by ring

theorem attains (t : ℝ) :
    L (2/9) (1/9) (3/9) (2/9) (1/9) t =
      25 + 38/9*t^2*(t^2-1)^2 + t^2*M t/100 + t^4/40000 := by
  unfold L r M
  ring

theorem strict (t : ℝ) (ht : J t) (hz : t ≠ 0) :
    25 + t^2/50 < L (2/9) (1/9) (3/9) (2/9) (1/9) t := by
  rw [attains]
  obtain ⟨l,h⟩ := ht
  have a : 2 < M t := by
    unfold M
    have g : t^2 ≤ (21/20 : ℝ)^2 := by nlinarith
    linarith only [g,mul_le_mul_of_nonneg_right l (sq_nonneg t)]
  linarith only [mul_lt_mul_of_pos_left a (sq_pos_of_ne_zero hz),
    mul_nonneg (sq_nonneg t) (sq_nonneg (t^2-1)),sq_nonneg (t^2)]

theorem expansion (A B C D E t : ℝ) :
    L A B C D E t - 25*(A+B+C+D+E) =
    10*score A B C D E*t +
    (-238000*A+1762000*B-438000*C+602000*D+362000*E)/40000*t^2 +
    (-240800*A-2876800*B-78800*C+1198000*D+1198800*E)/40000*t^3 +
    t^4 * tail
      ((199601*A-2400799*B+399201*C-760399*D-719999*E)/40000)
      ((79600*A+638400*B-159600*C-159200*D+1200*E)/40000)
      ((40000*A+640000*B+40000*C+160000*D+360000*E)/40000) 0 0 t := by
  unfold L score tail r
  ring

theorem critical {A B C D E : ℝ} (mass : A+B+C+D+E=1)
    (h : ∀ t, J t → 25 ≤ L A B C D E t) : score A B C D E=0 := by
  have k := contact
    (a:=10*score A B C D E)
    (b:=(-238000*A+1762000*B-438000*C+602000*D+362000*E)/40000)
    (c:=(-240800*A-2876800*B-78800*C+1198000*D+1198800*E)/40000)
    (tail_bound
      ((199601*A-2400799*B+399201*C-760399*D-719999*E)/40000)
      ((79600*A+638400*B-159600*C-159200*D+1200*E)/40000)
      ((40000*A+640000*B+40000*C+160000*D+360000*E)/40000) 0 0) (by
        intro t ht
        rw [← expansion,mass]
        obtain ⟨l,u⟩ := abs_le.mp ht
        linarith only [h t ⟨by linarith only [l],by linarith only [u]⟩])
  linarith only [k.1]

theorem required {A B C D E : ℝ} (mass : A+B+C+D+E=1)
    (h : ∀ t, J t → 25 ≤ L A B C D E t) :
    18/100 < A ∧ 9/100 < B ∧ 27/100 < C ∧ 12/100 < D ∧ 3/100 < E := by
  have s := critical mass h
  unfold score at s
  have h1 := h (-21/20) (by unfold J;norm_num)
  have h2 := h (-20/20) (by unfold J;norm_num)
  have h3 := h (-19/20) (by unfold J;norm_num)
  have h4 := h (19/20) (by unfold J;norm_num)
  have h5 := h (20/20) (by unfold J;norm_num)
  have h6 := h (21/20) (by unfold J;norm_num)
  norm_num [L,r] at h1 h2 h3 h4 h5 h6
  refine ⟨?_,?_,?_,?_,?_⟩
  · linarith only [mass,s,h2,h3,h6]
  · linarith only [mass,s,h3,h5,h6]
  · linarith only [mass,s,h1,h4,h5]
  · linarith only [mass,s,h1,h2,h4]
  · linarith only [mass,s,h2,h3,h6]

#print axioms envelope
#print axioms attains
#print axioms strict
#print axioms expansion
#print axioms critical
#print axioms required
end FiveSites
