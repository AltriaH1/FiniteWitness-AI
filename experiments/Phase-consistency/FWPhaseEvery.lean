import FWPhaseTail

/-! For each integer m≥1. Inputs are the pair-correlations of unit phases,
with only the scalar parts needed by the witness retained. -/
noncomputable section
namespace FWPhase
open Finset

def tailD (m : ℕ) : ℝ := if m=1 then 41/50 else 37/50
def tailB (m : ℕ) : ℝ := if m=1 then 1 else 41/50-1/(25*(m:ℝ)^2)
def tailR (m : ℕ) : ℝ :=
  if m=1 then 0 else ((m:ℝ)*tailB m-1)/((m:ℝ)-1)

theorem parameters (m : ℕ) (hm : 1≤m) :
    (0<(m:ℝ)) ∧ 1≤(m:ℝ)^2 ∧ 0≤tailR m ∧
    (1+((m:ℝ)-1)*tailR m)/(m:ℝ) = tailB m ∧
    tailD m≤1 ∧ 1/40≤(m:ℝ)^2*(2*tailD m-3/4*tailB m-173/200) := by
  have e : (1:ℝ) ≤ m := by exact_mod_cast hm
  have p : 0<(m:ℝ) := by linarith
  have l : 1≤(m:ℝ)^2 := by nlinarith
  refine ⟨p,l,?_⟩
  by_cases u : m=1
  · subst m
    norm_num [tailR,tailB,tailD]
  · have lt : (1:ℝ)<m := by exact_mod_cast lt_of_le_of_ne hm (Ne.symm u)
    have q : (2:ℝ)≤m := by
      have t : 2≤m := Nat.succ_le_of_lt (lt_of_le_of_ne hm (Ne.symm u))
      exact_mod_cast t
    have hb : 1/2≤tailB m := by
      unfold tailB
      rw [if_neg u]
      have ub : 1/(25*(m:ℝ)^2)≤1/25 := by
        apply one_div_le_one_div_of_le (by norm_num)
        linarith
      linarith
    unfold tailR
    rw [if_neg u]
    refine ⟨?_,?_,?_⟩
    · apply div_nonneg _ (by linarith)
      nlinarith [mul_nonneg (sub_nonneg.mpr q) (sub_nonneg.mpr hb)]
    · have hx : (m:ℝ)-1≠0 := by linarith
      field_simp
    · unfold tailD tailB
      rw [if_neg u,if_neg u]
      exact many_values _ l

theorem no_phase_law {Ω : Type*} [Fintype Ω] {m : ℕ} (hm : 1≤m)
    (p : Ω → ℝ) (a b t v : Ω → V) (w : Ω → Fin m → V) (r ε : ℝ)
    (hp : ∀ i, 0≤p i) (hn : ∑ i, p i=1)
    (hr : 2*r^2=1)
    (ha : ∀ i, sq (a i)=1) (hb : ∀ i, sq (b i)=1) (ht : ∀ i, sq (t i)=1)
    (hv : ∀ i, sq (v i)=1) (hw : ∀ i j, sq (w i j)=1)
    (he : 0≤ε) (he' : ε*(m:ℝ)^4≤1/262144)
    (hab : avg p (fun i => dot (a i) (turn (b i)))=0)
    (hoz : avg p (fun i => dot (a i) (b i))=0)
    (hta : avg p (fun i => dot (t i) (a i))=r*(1-ε))
    (htb : avg p (fun i => dot (t i) (turn (b i)))=r*(1-ε))
    (hva : avg p (fun i => dot (v i) (a i))=2/5*(1-ε))
    (hvb : avg p (fun i => dot (v i) (b i))=2/5*(1-ε))
    (hwa : ∀ j, avg p (fun i => dot (w i j) (a i))=0)
    (hwb : ∀ j, avg p (fun i => dot (w i j) (b i))=0)
    (hwv : ∀ j, avg p (fun i => dot (w i j) (v i))=tailD m*(1-ε))
    (hww : ∀ j k, j≠k → avg p (fun i => dot (w i j) (w i k))=tailR m*(1-ε)) :
    False := by
  obtain ⟨pm,sm,hR,hB,hd,hg⟩:=parameters m hm
  let u : Ω → V := fun i => meanV (w i)
  have hu : ∀ i, sq (u i)≤1 := fun i => disk (w i) (hw i) pm
  have huu := mean_power p w _ _ hn pm he hR hw hww
  rw [hB] at huu
  have huA := mean_moment p w a _ pm hwa
  have huB := mean_moment p w b _ pm hwb
  have huv := mean_moment p w v _ pm hwv
  have ef : ε*((m:ℝ)^2)^2≤1/262144 := by
    rw [← pow_mul]
    exact he'
  exact incompatible p a b t u v r _ _ _ ε hp hn hr ha hb ht hu hv
    sm hd he ef hg hab hoz hta htb (pair_moment p a b v _ hva hvb)
    (pair_moment p a b u _ huA huB) huv huu

#print axioms parameters
#print axioms no_phase_law

end FWPhase
