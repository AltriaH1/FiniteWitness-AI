import ContactOrder

/-!
# Seven sites, two quartic contacts
All seven row functions are scaled by ten, so the optimal loss is
scaled by one hundred. The passage to the seven sites uses Chebyshev
interpolation, as explained in the paper. The envelope identity and
the entire subsequent row problem are checked here.
-/
noncomputable section
open ContactOrder
namespace SevenSites
set_option maxHeartbeats 3800000

def T (x : ℝ) := 32*x^6-48*x^4+18*x^2-1
def U (x : ℝ) := 32*x^5-32*x^3+6*x

theorem envelope {a d : ℝ} (hd : d^2 = 1-a^2) (x : ℝ) :
    ((T x+d*U x)^2 + (T x-d*U x)^2)/2 = 1-(a^2-x^2)*(U x)^2 := by
  have e := congrArg (fun y : ℝ => y*(U x)^2) hd
  unfold T U at *
  linarith only [e]

def row (u v z b c t : ℝ) := u+v*t+(t^2-1)*(z+b*t+c*(t^2-1))
def L (A B C D E F G t : ℝ) :=
    A * (row 8 (-6) (-9) 6 0 t)^2 +
    B * (row 8 6 (-9) (-6) 0 t)^2 +
    C * (row 10 0 (-1) 2 0 t)^2 +
    D * (row 10 0 3 (-6) (-3) t)^2 +
    E * (row 10 0 (-4) 2 0 t)^2 +
    F * (row 10 0 4 (-2) (-2) t)^2 +
    G * (row 10 0 7 4 (-5) t)^2

theorem attains (t : ℝ) :
    L (1/10) (1/10) (2/10) (2/10) (1/10) (1/10) (2/10) t =
      100 + 36/5*(t^2-1)^4 := by
  unfold L row
  ring

theorem dual (A B C D E F G : ℝ) :
    L A B C D E F G 1 + L A B C D E F G (-1) = 200*(A+B+C+D+E+F+G) := by
  unfold L row
  ring

theorem rightJet (A B C D E F G x : ℝ) :
    L A B C D E F G (1+x) - L A B C D E F G (1) =
      (-48*A-672*B+40*C-120*D-80*E+80*F+440*G) * x +
      (180*A-180*B+104*C-504*D+56*E-184*F+464*G) * x^2 +
      (-192*A+1128*B+60*C-36*D+24*E-280*F-364*G) * x^3 +
      x^4 * tail
      (-63*A+1017*B+33*C+885*D-12*E-20*F-803*G)
      (108*A+324*B+20*C+1008*D+8*E+184*F-188*G)
      (36*A+36*B+4*C+486*D+4*E+140*F+266*G)
      (108*D+40*F+160*G)
      (9*D+4*F+25*G) x := by
  unfold L row tail
  ring

theorem leftJet (A B C D E F G x : ℝ) :
    L A B C D E F G (-1+x) - L A B C D E F G (-1) =
      (672*A+48*B+120*C-360*D+240*E-240*F-120*G) * x +
      (-180*A+180*B-104*C+504*D-56*E+184*F-464*G) * x^2 +
      (-1128*A+192*B-44*C-204*D-200*E+72*F+780*G) * x^3 +
      x^4 * tail
      (1017*A-63*B+73*C-195*D+148*E-180*F+237*G)
      (-324*A-108*B-28*C+216*D-40*E+72*F-1140*G)
      (36*A+36*B+4*C-18*D+4*E+28*F+826*G)
      (-36*D-24*F-240*G)
      (9*D+4*F+25*G) x := by
  unfold L row tail
  ring

theorem necessary {A B C D E F G : ℝ}
    (mass : A+B+C+D+E+F+G=1)
    (h : ∀ t : ℝ, -2 ≤ t → t ≤ 2 → 100 ≤ L A B C D E F G t) :
    A=1/10 ∧ B=1/10 ∧ C=2/10 ∧ D=2/10 ∧ E=1/10 ∧ F=1/10 ∧ G=2/10 := by
  have eq := dual A B C D E F G
  rw [mass] at eq
  have hp := h 1 (by norm_num) (by norm_num)
  have hm := h (-1) (by norm_num) (by norm_num)
  have p := contact
    (a := (-48*A-672*B+40*C-120*D-80*E+80*F+440*G))
    (b := (180*A-180*B+104*C-504*D+56*E-184*F+464*G))
    (c := (-192*A+1128*B+60*C-36*D+24*E-280*F-364*G))
    (tail_bound
      (-63*A+1017*B+33*C+885*D-12*E-20*F-803*G)
      (108*A+324*B+20*C+1008*D+8*E+184*F-188*G)
      (36*A+36*B+4*C+486*D+4*E+140*F+266*G)
      (108*D+40*F+160*G)
      (9*D+4*F+25*G)) (by
      intro x hx
      rw [← rightJet]
      obtain ⟨l,u⟩ := abs_le.mp hx
      linarith only [eq,hp,hm,h (1+x) (by linarith only [l]) (by linarith only [u])])
  have m := contact
    (a := (672*A+48*B+120*C-360*D+240*E-240*F-120*G))
    (b := (-180*A+180*B-104*C+504*D-56*E+184*F-464*G))
    (c := (-1128*A+192*B-44*C-204*D-200*E+72*F+780*G))
    (tail_bound
      (1017*A-63*B+73*C-195*D+148*E-180*F+237*G)
      (-324*A-108*B-28*C+216*D-40*E+72*F-1140*G)
      (36*A+36*B+4*C-18*D+4*E+28*F+826*G)
      (-36*D-24*F-240*G)
      (9*D+4*F+25*G)) (by
      intro x hx
      rw [← leftJet]
      obtain ⟨l,u⟩ := abs_le.mp hx
      linarith only [eq,hp,hm,h (-1+x) (by linarith only [l]) (by linarith only [u])])
  obtain ⟨p1,p2,p3⟩ := p
  obtain ⟨m1,m2,m3⟩ := m
  have pp : (180*A-180*B+104*C-504*D+56*E-184*F+464*G)=0 := by linarith only [p2,m2]
  have mm : (-180*A+180*B-104*C+504*D-56*E+184*F-464*G)=0 := by linarith only [pp]
  have e1 := p3 pp
  have e2 := m3 mm
  have ab : A=B := by
    have s : L A B C D E F G 1 = L A B C D E F G (-1) := by linarith only [hp,hm,eq]
    unfold L row at s
    linarith only [s]
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;>
    linarith only [mass,ab,p1,m1,pp,e1,e2]

#print axioms envelope
#print axioms attains
#print axioms dual
#print axioms rightJet
#print axioms leftJet
#print axioms necessary
end SevenSites
