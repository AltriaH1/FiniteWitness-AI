import FWFBound

/-! The following identities isolate the scalar part of the sharp
phase-free envelope. The three Fourier expectations and their cyclic
alignment are derived algebraically in the manuscript. -/

namespace FWF

theorem phase_disk (P S x y : ℝ) (circ : y^2 = 3*(S^2-x^2))
    (y0 : 0 ≤ y) (other : x+y ≤ 2*P) :
    3*(S^2-P^2) ≤ (2*x-P)^2 := by
  linarith only [circ, mul_nonneg (show 0 ≤ 2*P-x-y by linarith)
    (show 0 ≤ 2*P-x+y by linarith)]

theorem upper_phase (P S x : ℝ) (hi : x ≤ S) :
    (P+x)/3 ≤ (P+S)/3 := by linarith

theorem lower_phase (P S x y r : ℝ) (h : P ≤ S) (lo : S ≤ 2*x)
    (circ : y^2 = 3*(S^2-x^2)) (y0 : 0 ≤ y) (other : x+y ≤ 2*P)
    (rad : 12*r^2 = S^2-P^2) : P/2+r ≤ (P+x)/3 := by
  have e : (6*r)^2 ≤ (2*x-P)^2 := by
    linarith [phase_disk P S x y circ y0 other]
  have d := le_of_sq_le_sq e (show 0 ≤ 2*x-P by linarith)
  linarith

theorem lower_small (P S x : ℝ) (lo : S ≤ 2*x) :
    (2*P+S)/6 ≤ (P+x)/3 := by linarith

theorem from_S_alone (P S x y : ℝ) (hi : S ≤ 2*P) (lo : S ≤ 2*x)
    (circ : y^2 = 3*(S^2-x^2)) (y0 : 0 ≤ y) (other : x+y ≤ 2*P) :
    S/2 ≤ (P+x)/3 := by
  by_cases w : S ≤ P
  · linarith
  · have b : (3*(S-P))^2 ≤ (2*x-P)^2 := by
      linarith only [phase_disk P S x y circ y0 other,
        mul_nonneg (show 0 ≤ S-P by linarith) (show 0 ≤ 2*P-S by linarith)]
    have c := le_of_sq_le_sq b (show 0 ≤ 2*x-P by linarith)
    linarith

theorem extremal_arc (P S r : ℝ) (rp : 0 ≤ r)
    (rad : 12*r^2=S^2-P^2) (p : P ≤ S) (s : S ≤ 2*P) :
    let x := P/2+3*r
    let y := 2*P-x
    0 ≤ y ∧ S ≤ 2*x ∧ x ≤ S ∧ y^2=3*(S^2-x^2) ∧
        x+y=2*P ∧ (P+x)/3=P/2+r := by
  have a : (2*r)^2 ≤ P^2 := by nlinarith [mul_nonneg (show 0 ≤ 2*P-S by linarith) (show 0 ≤ 2*P+S by linarith)]
  have b : (S-P)^2 ≤ (6*r)^2 := by nlinarith [mul_nonneg (show 0 ≤ 2*P-S by linarith) (show 0 ≤ S-P by linarith)]
  have c : (6*r)^2 ≤ (2*S-P)^2 := by linarith [sq_nonneg (S-2*P)]
  have ra := le_of_sq_le_sq a (by linarith)
  have rb := le_of_sq_le_sq b (by linarith)
  have rc := le_of_sq_le_sq c (by linarith)
  dsimp only
  exact ⟨by linarith, by linarith, by linarith, by linarith, by ring, by ring⟩

theorem penalty (P S r : ℝ) (rad : 12*r^2=S^2-P^2) :
    6*((P+S)/3-(P/2+r))*(2*S-P+6*r)=(2*P-S)^2 := by linarith

#print axioms phase_disk
#print axioms upper_phase
#print axioms lower_phase
#print axioms lower_small
#print axioms from_S_alone
#print axioms extremal_arc
#print axioms penalty

end FWF
