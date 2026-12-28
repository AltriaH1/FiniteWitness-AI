import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

noncomputable section
namespace FoldedSky
set_option maxHeartbeats 1400000

/- Parameter q = tan(p/2) including the antipode. -/
theorem finite_root (S : Finset (Option ℝ)) (hc : 2 ≤ S.card) :
    ∃ r : ℝ, some r ∈ S := by
  by_contra h
  have all (x : Option ℝ) (hx : x ∈ S) : x=none := by
    cases x with
    | none => rfl
    | some t => exact (h ⟨t,hx⟩).elim
  have : S.card ≤ 1 := Finset.card_le_one.mpr fun x hx y hy =>
    (all x hx).trans (all y hy).symm
  omega

def q0 (a : ℝ) : Option ℝ → ℝ
  | none => a
  | some _ => a

theorem zeros0 (a : ℝ) (S : Finset (Option ℝ)) (hc : 1 ≤ S.card)
    (hz : ∀ x ∈ S, q0 a x=0) : a=0 := by
  obtain ⟨x,hx⟩ := Finset.card_pos.mp (by omega : 0 < S.card)
  specialize hz x hx
  cases x <;> exact hz

def q1 (a b : ℝ) : Option ℝ → ℝ
  | none => a
  | some x => (a*x+b)

theorem zeros1 (a b : ℝ) (S : Finset (Option ℝ)) (hc : 2 ≤ S.card)
    (hz : ∀ x ∈ S, q1 a b x=0) : a=0 ∧ b=0 := by
  obtain ⟨r,hr⟩ := finite_root S (by omega)
  have hs := hz (some r) hr
  simp only [q1] at hs
  have sm : 1 ≤ (S.erase (some r)).card := by
    have := Finset.card_erase_of_mem hr
    omega
  have hn : ∀ x ∈ S.erase (some r), q0 a x=0 := by
    intro x hx
    obtain ⟨hne,hh⟩ := Finset.mem_erase.mp hx
    have h0 := hz x hh
    cases x with
    | none => exact h0
    | some x =>
      have neq : x ≠ r := fun hxr => hne (congrArg some hxr)
      refine (mul_eq_zero.mp (show (x-r)*q0 a (some x)=0 from ?_)).resolve_left (sub_ne_zero.mpr neq)
      simp only [q1,q0] at h0 ⊢
      linear_combination h0-hs
  have lower := zeros0 a (S.erase (some r)) sm hn
  simp [lower] at hs
  exact ⟨lower,hs⟩

def q2 (a b c : ℝ) : Option ℝ → ℝ
  | none => a
  | some x => ((a*x+b)*x+c)

theorem zeros2 (a b c : ℝ) (S : Finset (Option ℝ)) (hc : 3 ≤ S.card)
    (hz : ∀ x ∈ S, q2 a b c x=0) : a=0 ∧ b=0 ∧ c=0 := by
  obtain ⟨r,hr⟩ := finite_root S (by omega)
  have hs := hz (some r) hr
  simp only [q2] at hs
  have sm : 2 ≤ (S.erase (some r)).card := by
    have := Finset.card_erase_of_mem hr
    omega
  have hn : ∀ x ∈ S.erase (some r), q1 a (a*r+b) x=0 := by
    intro x hx
    obtain ⟨hne,hh⟩ := Finset.mem_erase.mp hx
    have h0 := hz x hh
    cases x with
    | none => exact h0
    | some x =>
      have neq : x ≠ r := fun hxr => hne (congrArg some hxr)
      refine (mul_eq_zero.mp (show (x-r)*q1 a (a*r+b) (some x)=0 from ?_)).resolve_left (sub_ne_zero.mpr neq)
      simp only [q2,q1] at h0 ⊢
      linear_combination h0-hs
  have lower := zeros1 a (a*r+b) (S.erase (some r)) sm hn
  obtain ⟨ha,hb⟩ := lower
  simp [ha] at hb
  simp [ha,hb] at hs
  exact ⟨ha,hb,hs⟩

def q3 (a b c d : ℝ) : Option ℝ → ℝ
  | none => a
  | some x => (((a*x+b)*x+c)*x+d)

theorem zeros3 (a b c d : ℝ) (S : Finset (Option ℝ)) (hc : 4 ≤ S.card)
    (hz : ∀ x ∈ S, q3 a b c d x=0) : a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  obtain ⟨r,hr⟩ := finite_root S (by omega)
  have hs := hz (some r) hr
  simp only [q3] at hs
  have sm : 3 ≤ (S.erase (some r)).card := by
    have := Finset.card_erase_of_mem hr
    omega
  have hn : ∀ x ∈ S.erase (some r), q2 a (a*r+b) ((a*r+b)*r+c) x=0 := by
    intro x hx
    obtain ⟨hne,hh⟩ := Finset.mem_erase.mp hx
    have h0 := hz x hh
    cases x with
    | none => exact h0
    | some x =>
      have neq : x ≠ r := fun hxr => hne (congrArg some hxr)
      refine (mul_eq_zero.mp (show (x-r)*q2 a (a*r+b) ((a*r+b)*r+c) (some x)=0 from ?_)).resolve_left (sub_ne_zero.mpr neq)
      simp only [q3,q2] at h0 ⊢
      linear_combination h0-hs
  have lower := zeros2 a (a*r+b) ((a*r+b)*r+c) (S.erase (some r)) sm hn
  obtain ⟨ha,hb,hc⟩ := lower
  simp [ha] at hb
  simp [ha,hb] at hc
  simp [ha,hb,hc] at hs
  exact ⟨ha,hb,hc,hs⟩

def q4 (a b c d e : ℝ) : Option ℝ → ℝ
  | none => a
  | some x => ((((a*x+b)*x+c)*x+d)*x+e)

theorem zeros4 (a b c d e : ℝ) (S : Finset (Option ℝ)) (hc : 5 ≤ S.card)
    (hz : ∀ x ∈ S, q4 a b c d e x=0) : a=0 ∧ b=0 ∧ c=0 ∧ d=0 ∧ e=0 := by
  obtain ⟨r,hr⟩ := finite_root S (by omega)
  have hs := hz (some r) hr
  simp only [q4] at hs
  have sm : 4 ≤ (S.erase (some r)).card := by
    have := Finset.card_erase_of_mem hr
    omega
  have hn : ∀ x ∈ S.erase (some r), q3 a (a*r+b) ((a*r+b)*r+c) (((a*r+b)*r+c)*r+d) x=0 := by
    intro x hx
    obtain ⟨hne,hh⟩ := Finset.mem_erase.mp hx
    have h0 := hz x hh
    cases x with
    | none => exact h0
    | some x =>
      have neq : x ≠ r := fun hxr => hne (congrArg some hxr)
      refine (mul_eq_zero.mp (show (x-r)*q3 a (a*r+b) ((a*r+b)*r+c) (((a*r+b)*r+c)*r+d) (some x)=0 from ?_)).resolve_left (sub_ne_zero.mpr neq)
      simp only [q4,q3] at h0 ⊢
      linear_combination h0-hs
  have lower := zeros3 a (a*r+b) ((a*r+b)*r+c) (((a*r+b)*r+c)*r+d) (S.erase (some r)) sm hn
  obtain ⟨ha,hb,hc,hd⟩ := lower
  simp [ha] at hb
  simp [ha,hb] at hc
  simp [ha,hb,hc] at hd
  simp [ha,hb,hc,hd] at hs
  exact ⟨ha,hb,hc,hd,hs⟩

def co : Option ℝ → ℝ
  | none => -1
  | some x => (1-x^2)/(1+x^2)
def si : Option ℝ → ℝ
  | none => 0
  | some x => 2*x/(1+x^2)

theorem on_circle (q : Option ℝ) : co q ^ 2 + si q ^ 2 = 1 := by
  cases q with
  | none => norm_num [co, si]
  | some x =>
    simp only [co, si]
    have hd : (1:ℝ)+x^2 ≠ 0 := by positivity
    field_simp
    ring

theorem covers_circle (c s : ℝ) (hc : c^2+s^2=1) :
    ∃ q, co q=c ∧ si q=s := by
  by_cases h : 1+c=0
  · have hv : c = -1 := by linarith
    subst c
    have hs : s=0 := by nlinarith
    exact ⟨none, rfl, hs.symm⟩
  · refine ⟨some (s/(1+c)),?_,?_⟩
    · simp only [co]
      have hz : 1+(s/(1+c))^2 ≠ 0 := by positivity
      apply (div_eq_iff hz).mpr
      field_simp
      linear_combination -(1+c)*hc
    · simp only [si]
      have hz : 1+(s/(1+c))^2 ≠ 0 := by positivity
      apply (div_eq_iff hz).mpr
      field_simp
      linear_combination -s*(1+c)*hc

def residual (D E C U K : ℝ) (q : Option ℝ) :=
  (D+E*co q+C*si q)^2+U*co q^2-K

theorem pullback (D E C U K : ℝ) (q : Option ℝ)
    (hf : residual D E C U K q=0) :
    q4 ((D-E)^2+U-K) (4*C*(D-E))
      (2*(D^2-E^2)+4*C^2-2*U-2*K)
      (4*C*(D+E)) ((D+E)^2+U-K) q=0 := by
  cases q with
  | none =>
    simp only [residual,co,si,q4] at hf ⊢
    linear_combination hf
  | some x =>
    simp only [residual,co,si,q4] at hf ⊢
    have hd : 1+x^2 ≠ 0 := by positivity
    field_simp at hf
    linear_combination hf

theorem five (D E C U K : ℝ) (S : Finset (Option ℝ)) (hc : 5 ≤ S.card)
    (hne : C ≠ 0) (hz : ∀ q ∈ S, residual D E C U K q=0) :
    D=0 ∧ E=0 ∧ U=C^2 ∧ K=C^2 := by
  obtain ⟨a,b,c,d,_⟩ := zeros4 _ _ _ _ _ S hc
    (fun q hq => pullback D E C U K q (hz q hq))
  have hr : 4*C ≠ 0 := mul_ne_zero (by norm_num) hne
  have hsub := (mul_eq_zero.mp b).resolve_left hr
  have hadd := (mul_eq_zero.mp d).resolve_left hr
  have hD : D=0 := by linarith
  have hE : E=0 := by linarith
  subst D E
  exact ⟨rfl,rfl,by linarith,by linarith⟩

/- The second coordinate stores the square of the unsigned tilt. -/
def sees (a b g k : ℝ) (r : ℝ × ℝ) : Prop :=
  ∃ c s : ℝ, c^2+s^2=1 ∧ r.1=a+b*c+g*s ∧ r.2=(k*c)^2
def raw (A B C h : ℝ) (q : Option ℝ) :=
  (A+B*co q+C*si q,(h*co q)^2)

theorem lifts (A B C h : ℝ) (r : ℝ × ℝ) (hr : sees A B C h r) :
    ∃ q, raw A B C h q=r := by
  obtain ⟨c,s,hc,ht,hy⟩ := hr
  obtain ⟨q,hq,hw⟩ := covers_circle c s hc
  refine ⟨q,Prod.ext ?_ ?_⟩
  · simp only [raw,hq,hw,ht]
  · simp only [raw,hq,hy]

theorem sides (A B C h a b g k : ℝ) (hk : k ≠ 0)
    (q : Option ℝ) (hr : sees a b g k (raw A B C h q)) :
    residual (A-a) (B-b*h/k) C ((g*h/k)^2) (g^2) q=0 ∨
    residual (A-a) (B+b*h/k) C ((g*h/k)^2) (g^2) q=0 := by
  obtain ⟨c,s,hc,ht,hy⟩ := hr
  simp only [raw] at ht hy
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp hy with hp|hm
  · left
    have he : A-a+(B-b*h/k)*co q+C*si q=g*s := by
      field_simp
      linear_combination k*ht-b*hp
    have hu : g*h/k*co q=g*c := by
      field_simp
      linear_combination g*hp
    unfold residual
    rw [he,← mul_pow,hu]
    linear_combination g^2*hc
  · right
    have he : A-a+(B+b*h/k)*co q+C*si q=g*s := by
      field_simp
      linear_combination k*ht+b*hm
    have hu : g*h/k*co q= -(g*c) := by
      field_simp
      linear_combination g*hm
    unfold residual
    rw [he,← mul_pow,hu]
    linear_combination g^2*hc

theorem recover (A B C h a b g k : ℝ) (hh : 0 < h) (hk : 0 < k) (hne : C ≠ 0)
    (he : A-a=0 ∧ B-b*h/k=0 ∧ (g*h/k)^2=C^2 ∧ g^2=C^2) :
    A=a ∧ h=k ∧ B=b ∧ C^2=g^2 := by
  obtain ⟨ha,hb,hu,hg⟩ := he
  have hs : h^2=k^2 := by
    field_simp at hu
    apply mul_left_cancel₀ (pow_ne_zero 2 hne)
    linear_combination hu - h^2*hg
  have eq : h=k := by nlinarith
  subst h
  rw [mul_div_cancel_right₀ b hk.ne'] at hb
  exact ⟨sub_eq_zero.mp ha,rfl,sub_eq_zero.mp hb,hg.symm⟩

theorem nine_params (A B C h a b g k : ℝ) (hh : 0 < h) (hk : 0 < k) (hne : C ≠ 0)
    (S : Finset (Option ℝ)) (hc : 9 ≤ S.card)
    (hz : ∀ q ∈ S, sees a b g k (raw A B C h q)) :
    A=a ∧ h=k ∧ B^2=b^2 ∧ C^2=g^2 := by
  classical
  let J := (g*h/k)^2
  let p := fun q => residual (A-a) (B-b*h/k) C J (g^2) q=0
  let v := fun q => residual (A-a) (B+b*h/k) C J (g^2) q=0
  have incl : S ⊆ S.filter p ∪ S.filter v := by
    intro q hq
    rcases sides A B C h a b g k hk.ne' q (hz q hq) with hn|hn
    · exact Finset.mem_union.mpr (Or.inl (Finset.mem_filter.mpr ⟨hq, hn⟩))
    · exact Finset.mem_union.mpr (Or.inr (Finset.mem_filter.mpr ⟨hq, hn⟩))
  have sum := le_trans (Finset.card_le_card incl) (Finset.card_union_le _ _)
  by_cases l : 5 ≤ (S.filter p).card
  · have h1 := five (A-a) (B-b*h/k) C J (g^2) (S.filter p) l hne
      (fun _ hx => (Finset.mem_filter.mp hx).2)
    obtain ⟨ea,eh,eb,eg⟩ := recover A B C h a b g k hh hk hne h1
    exact ⟨ea,eh,congrArg (fun t : ℝ => t^2) eb,eg⟩
  · have m : 5 ≤ (S.filter v).card := by omega
    have h2 := five (A-a) (B+b*h/k) C J (g^2) (S.filter v) m hne
      (fun _ hx => (Finset.mem_filter.mp hx).2)
    rw [show B+b*h/k=B-(-b)*h/k by ring] at h2
    obtain ⟨ea,eh,eb,eg⟩ := recover A B C h a (-b) g k hh hk hne h2
    exact ⟨ea,eh,by rw [eb,neg_sq],eg⟩

theorem nine (A B C h a b g k : ℝ) (hh : 0 < h) (hk : 0 < k) (hne : C ≠ 0)
    (R : Finset (ℝ × ℝ)) (hc : 9 ≤ R.card)
    (leftFit : ∀ r ∈ R, sees A B C h r)
    (rightFit : ∀ r ∈ R, sees a b g k r) :
    A=a ∧ h=k ∧ B^2=b^2 ∧ C^2=g^2 := by
  classical
  have lift : ∀ r : ↥R, ∃ q, raw A B C h q=r.val := fun r =>
    lifts A B C h r.val (leftFit r.val r.property)
  let f : ↥R → Option ℝ := fun r => Classical.choose (lift r)
  have eq (r : ↥R) : raw A B C h (f r)=r.val := Classical.choose_spec (lift r)
  let S := R.attach.image f
  have sub : R ⊆ S.image (raw A B C h) := by
    intro r hr
    let i : ↥R := ⟨r,hr⟩
    exact Finset.mem_image.mpr ⟨f i,Finset.mem_image.mpr ⟨i,Finset.mem_attach R i,rfl⟩,eq i⟩
  have size : 9 ≤ S.card :=
    le_trans (le_trans hc (Finset.card_le_card sub)) Finset.card_image_le
  apply nine_params A B C h a b g k hh hk hne S size
  intro q hq
  obtain ⟨i,_,hi⟩ := Finset.mem_image.mp hq
  rw [← hi,eq]
  exact rightFit i.val i.property

end FoldedSky
end
#print axioms FoldedSky.finite_root
#print axioms FoldedSky.zeros0
#print axioms FoldedSky.zeros1
#print axioms FoldedSky.zeros2
#print axioms FoldedSky.zeros3
#print axioms FoldedSky.zeros4
#print axioms FoldedSky.on_circle
#print axioms FoldedSky.covers_circle
#print axioms FoldedSky.pullback
#print axioms FoldedSky.five
#print axioms FoldedSky.lifts
#print axioms FoldedSky.sides
#print axioms FoldedSky.recover
#print axioms FoldedSky.nine_params
#print axioms FoldedSky.nine
