import SaddleDesign

/-!
# Counting sites from contact and dimension estimates

All quantities are integers. Theorem upper assumes the analytic and
linear-algebraic estimates proved in the paper. Its output says
m ≤ 2p+1-ceil(p/k) without any division. The other direction determines
an admissible effective degree e and largest part h for the construction.
-/
namespace SiteCount

theorem upper (p k s m R q l d : ℤ)
    (hs : 1 ≤ s) (hk : s ≤ k) (hq : 0 ≤ q)
    (degree : 2*p=R+l) (saving : R ≤ 2*s*(q+1))
    (kernel : m ≤ R-q+d) (evalDim : d ≤ s-1)
    (polDim : d ≤ l) (extra : 2 ≤ l → d ≤ l-1) :
    p ≤ k*(2*p+1-m) := by
  have bound : l ≤ 2*s*(l-d)+1 := by
    by_cases h : 2 ≤ l
    · have e : 0 ≤ (s-1)*(l-d-1) :=
        mul_nonneg (by linarith) (by linarith only [extra h])
      have a : 0 ≤ s*(l-d) := mul_nonneg (by linarith) (by linarith)
      linarith only [a,e,evalDim]
    · have h' : l ≤ 1 := by omega
      have a : 0 ≤ s*(l-d) := mul_nonneg (by linarith) (by linarith)
      linarith only [h',a]
  have H : 2*p ≤ 2*(s*(q+1+(l-d)))+1 := by
    linarith only [degree,saving,bound]
  have H' : p ≤ s*(q+1+(l-d)) := by omega
  apply le_trans H'
  exact mul_le_mul hk (by linarith only [degree,kernel])
    (by linarith only [hq,polDim]) (by linarith only [hs,hk])

theorem lower (p k m : ℤ) (hk : 1 ≤ k) (hp : 1 ≤ p)
    (hm : 2 ≤ m) (cap : p ≤ k*(2*p+1-m)) :
    ∃ e h : ℤ, 1 ≤ e ∧ e ≤ p ∧ 1 ≤ h ∧ h ≤ e ∧ e ≤ k*h ∧ m=2*e+1-h := by
  by_cases H : m ≤ p+1
  · have a : 0 ≤ (k-1)*(m-1) := mul_nonneg (by linarith) (by linarith)
    exact ⟨m-1,m-1,by linarith,by linarith,by linarith,le_rfl,by linarith,by ring⟩
  have hpos : 1 ≤ 2*p+1-m := by
    by_contra hn
    have e : 2*p+1-m ≤ 0 := by omega
    linarith only [hp,cap,mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ k by linarith) e]
  exact ⟨p,2*p+1-m,hp,le_rfl,hpos,by linarith,cap,by ring⟩

#print axioms upper
#print axioms lower
end SiteCount
