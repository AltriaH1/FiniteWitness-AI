import FWPhasePlane

noncomputable section
namespace FWPhase

theorem close_term (a b v : V) (ha : sq a=1) (hb : sq b=1)
    (hv : sq v ≤ 1) :
    ((1-dot a b)*dot v (pair a b))^2 ≤ (dot a (turn b))^2 := by
  have u := cs v (pair a b)
  have w := mul_le_mul_of_nonneg_right hv (sq_pos (pair a b))
  have t := le_trans u w
  rw [one_mul,pair_norm a b ha hb] at t
  have p := mul_le_mul_of_nonneg_left t (sq_nonneg (1-dot a b))
  have l := lgr a b
  rw [ha,hb] at l
  have z : (1-dot a b)*(1+dot a b)=(dot a (turn b))^2 := by nlinarith
  rw [mul_pow]
  apply le_trans p
  calc
    _ = ((1-dot a b)/2)*((1-dot a b)*(1+dot a b)) := by ring
    _ ≤ _ := by
      rw [z]
      have c := (dot_bounds a b ha hb).1
      exact mul_le_of_le_one_left (sq_nonneg _) (by linarith)

theorem young_est (x d h : ℝ) (hh : 0<h) (hc : x^2≤25/4*d) :
    x ≤ 5/4*(h*d+1/h) := by
  have a := mul_le_mul_of_nonneg_left hc (sq_nonneg h)
  apply le_of_mul_le_mul_left _ hh
  have b : h*(5/4*(h*d+1/h))=5/4*(h^2*d+1) := by
    field_simp
    ring
  rw [b]
  nlinarith [sq_nonneg (h*x-5/2)]

theorem lower_part (u v : V) (hv : sq v=1) :
    dot u v ≤ (1+sq u)/2 := by
  have h : sq (u-v)=sq u+sq v-2*dot u v := by
    unfold sq dot
    simp only [Prod.fst_sub,Prod.snd_sub]
    ring
  nlinarith [sq_pos (u-v)]

theorem upper_part (u v g : V) (hv : sq v=1) (hg : sq g≤1) :
    dot u v ≤ 3/8*sq u+82/75-16/15*dot v g+4/5*dot u g := by
  let f := v-(4/5 : ℝ) • g
  have a : sq f = sq v-8/5*dot v g+16/25*sq g := by
    unfold f sq dot
    simp only [Prod.fst_sub,Prod.snd_sub,Prod.smul_fst,Prod.smul_snd,smul_eq_mul]
    ring
  have b : sq ((3:ℝ) • u-(4:ℝ) • f) =
      9*sq u+16*sq f-24*dot u f := by
    unfold sq dot
    simp only [Prod.fst_sub,Prod.snd_sub,Prod.smul_fst,Prod.smul_snd,smul_eq_mul]
    ring
  have c : dot u f = dot u v-4/5*dot u g := by
    unfold f dot
    simp only [Prod.fst_sub,Prod.snd_sub,Prod.smul_fst,Prod.smul_snd,smul_eq_mul]
    ring
  have d := sq_pos ((3:ℝ) • u-(4:ℝ) • f)
  rw [b,c,a,hv] at d
  linarith

def gap (x y z k w : ℝ) : ℝ :=
  2*x-3/4*y-5/8*(1-z)-82/75*(1+z)+32/15*k-8/5*w

theorem plain_bound (a b u v : V) (ha : sq a=1) (hb : sq b=1)
    (hu : sq u≤1) (hv : sq v=1) :
    gap (dot u v) (sq u) (dot a b) (dot v (pair a b)) (dot u (pair a b)) ≤
    16/15*((1-dot a b)*dot v (pair a b))-4/5*((1-dot a b)*dot u (pair a b)) := by
  obtain ⟨d,e⟩:=dot_bounds a b ha hb
  have hg : sq (pair a b) ≤ 1 := by rw [pair_norm a b ha hb]; linarith
  have p := mul_le_mul_of_nonneg_left (upper_part u v (pair a b) hv hg)
    (show 0≤1+dot a b by linarith)
  have q := mul_le_mul_of_nonneg_left (lower_part u v hv) (sub_nonneg.mpr e)
  have r := mul_le_mul_of_nonneg_left hu (sub_nonneg.mpr e)
  unfold gap
  linarith

theorem point (r h : ℝ) (a b t u v : V) (hr : 2*r^2=1) (hh : 0<h)
    (ha : sq a=1) (hb : sq b=1) (ht : sq t=1) (hu : sq u≤1) (hv : sq v=1) :
    gap (dot u v) (sq u) (dot a b) (dot v (pair a b)) (dot u (pair a b)) ≤
    7/3*(h*dev r a b t+1/h) := by
  have p := cross_cost r a b t hr ha hb ht
  have v1 := young_est _ _ _ hh ((close_term a b v ha hb hv.le).trans p)
  have u1 := (close_term a b u ha hb hu).trans p
  have u2 := young_est (-((1-dot a b)*dot u (pair a b))) _ _ hh (by rw [neg_sq]; exact u1)
  have e := plain_bound a b u v ha hb hu hv
  linarith

#print axioms close_term
#print axioms young_est
#print axioms lower_part
#print axioms upper_part
#print axioms plain_bound
#print axioms point

end FWPhase
