import FWPhaseMean

/-! Uniform exclusion, including a positive amount of white noise.
s is the square of the number of exchangeable tail labels. -/
noncomputable section
namespace FWPhase
open Finset

theorem budget (s d β t ε : ℝ)
    (hs : 1≤s) (hd : d≤1) (ht : t≤β)
    (he : 0≤ε) (hw : ε*s^2≤1/262144)
    (hg : 1/40≤s*(2*d-3/4*β-173/200)) :
    7/3*(256*s*(2*ε)+1/(256*s)) <
    gap (d*(1-ε)) t 0 (2/5*(1-ε)) 0 := by
  have sp : 0<s := by linarith
  have l : ε*s≤1/262144 := le_trans
    (mul_le_mul_of_nonneg_left (show s≤s^2 by nlinarith) he) hw
  have q := mul_le_mul_of_nonneg_right hd (mul_nonneg he sp.le)
  have k := mul_le_mul_of_nonneg_left ht sp.le
  have j : s*(7/3*(256*s*(2*ε)+1/(256*s))) =
      7/3*(512*ε*s^2+1/256) := by
    field_simp
    ring
  apply lt_of_mul_lt_mul_left _ sp.le
  rw [j]
  unfold gap
  linarith

theorem five_values :
    (41/50 : ℝ) ≤ 1 ∧ 1/40 ≤ 1*(2*(41/50)-3/4*1-173/200) := by norm_num

theorem many_values (s : ℝ) (hs : 1≤s) :
    (37/50 : ℝ) ≤ 1 ∧ 1/40 ≤ s*(2*(37/50)-3/4*(41/50-1/(25*s))-173/200) := by
  have hp : 0<s := by linarith
  refine ⟨by norm_num,?_⟩
  have e : s*(2*(37/50)-3/4*(41/50-1/(25*s))-173/200)=3/100 := by
    field_simp
    ring
  rw [e]
  norm_num

variable {Ω : Type*} [Fintype Ω]

theorem incompatible (p : Ω → ℝ) (a b t u v : Ω → V) (r s d β ε : ℝ)
    (hp : ∀ i, 0≤p i) (hn : ∑ i, p i=1)
    (hr : 2*r^2=1)
    (ha : ∀ i, sq (a i)=1) (hb : ∀ i, sq (b i)=1) (ht : ∀ i, sq (t i)=1)
    (hu : ∀ i, sq (u i)≤1) (hv : ∀ i, sq (v i)=1)
    (hs : 1≤s) (hd : d≤1)
    (he : 0≤ε) (hw : ε*s^2≤1/262144)
    (hg : 1/40≤s*(2*d-3/4*β-173/200))
    (hab : avg p (fun i => dot (a i) (turn (b i)))=0)
    (hoz : avg p (fun i => dot (a i) (b i))=0)
    (hta : avg p (fun i => dot (t i) (a i))=r*(1-ε))
    (htb : avg p (fun i => dot (t i) (turn (b i)))=r*(1-ε))
    (hvg : avg p (fun i => dot (v i) (pair (a i) (b i)))=2/5*(1-ε))
    (hug : avg p (fun i => dot (u i) (pair (a i) (b i)))=0)
    (huv : avg p (fun i => dot (u i) (v i))=d*(1-ε))
    (huu : avg p (fun i => sq (u i))≤β) : False := by
  have e := avg_dev p a b t r ε hn hr ha hb ht hab hta htb
  have w := avg_point p a b t u v r (256*s) hp hn hr (by linarith) ha hb ht hu hv
  rw [e,hoz,hvg,hug,huv] at w
  exact (not_lt.mpr w) (budget s d β _ ε hs hd huu he hw hg)

#print axioms budget
#print axioms five_values
#print axioms many_values
#print axioms incompatible

end FWPhase
