import TwinFrame

namespace TwinFit
open TwinBound Set
noncomputable section
set_option maxHeartbeats 3400000

theorem param {a b : ℝ} (ha : a ∈ Icc A B) (hb : b ∈ Icc A B) (hle : a ≤ b) :
    y a - y b ≤ 3/5 * (b-a) := by
  obtain ⟨ha1,ha2,hea⟩ := far ha.1
  obtain ⟨hb1,hb2,heb⟩ := far hb.1
  obtain ⟨_,_,_,ea⟩ := basic ha.1
  obtain ⟨_,_,_,eb⟩ := basic hb.1
  have h1 : ((y a)^2 - (y b)^2) = (s b-s a)*(y a)^2*(y b)^2 := by
    linarith only [congrArg (fun z : ℝ => z*(y b)^2) hea,
      congrArg (fun z : ℝ => z*(y a)^2) heb]
  have h2 : (s b-s a)*a^2*b^2 = b^2-a^2 := by
    linarith only [congrArg (fun z : ℝ => z*b^2) ea,
      congrArg (fun z : ℝ => z*a^2) eb]
  have hid : (y a-y b)*((y a+y b)*(a^2*b^2)) = (b-a)*((a+b)*((y a)^2*(y b)^2)) := by
    linarith only [congrArg (fun z : ℝ => z*(a^2*b^2)) h1,
      congrArg (fun z : ℝ => z*((y a)^2*(y b)^2)) h2]
  have ap : 0 ≤ a := (show 0 ≤ A by norm_num [A]).trans ha.1
  have bp : 0 ≤ b := ap.trans hle
  have lo : (9/10)^2*((9/10)^2) ≤ (y a+y b)*(a^2*b^2) := by
    have h := mul_le_mul (pow_le_pow_left₀ (by norm_num [A] : 0 ≤ A) ha.1 2)
      (pow_le_pow_left₀ (by norm_num [A] : 0 ≤ A) hb.1 2) (by positivity) (by positivity)
    simpa [A] using mul_le_mul (show 1 ≤ y a + y b by linarith) h (by positivity) (by linarith)
  have yu := mul_le_mul (pow_le_pow_left₀ (by linarith : 0 ≤ y a) ha2 2)
      (pow_le_pow_left₀ (by linarith : 0 ≤ y b) hb2 2) (by positivity) (by positivity)
  have hi := mul_le_mul (add_le_add ha.2 hb.2) yu (by positivity) (by norm_num [B])
  have hcross : (a+b)*((y a)^2*(y b)^2) ≤ 3/5*((y a+y b)*(a^2*b^2)) := by
    norm_num [B] at hi
    linarith only [hi,lo]
  apply le_of_mul_le_mul_right _ (show 0 < (y a+y b)*(a^2*b^2) by linarith only [lo])
  rw [hid]
  linarith only [mul_le_mul_of_nonneg_left hcross (sub_nonneg.mpr hle)]

theorem forceL {a b : ℝ} (ha : 0 ≤ a) (hle : a ≤ b) :
    (b-a)/2 ≤ force b - force a := by
  have h := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ha hle 3)
    (show 0 ≤ c by norm_num [c,r])
  unfold force
  linarith only [h]

theorem forceU {a b : ℝ} (ha : 0 ≤ a) (hle : a ≤ b) (hb : b ≤ 1) :
    force b - force a ≤ (b-a)*(51/100) := by
  have hc : 0 ≤ c := by norm_num [c,r]
  have ha' : a ≤ 1 := hle.trans hb
  have hh : b^2 + a*b + a^2 ≤ 3 := by
    have h1 := pow_le_pow_left₀ ha ha' 2
    have h2 := pow_le_pow_left₀ (ha.trans hle) hb 2
    nlinarith only [h1,h2,sq_nonneg (a-b)]
  have e := mul_le_mul_of_nonneg_left hh (sub_nonneg.mpr hle)
  have v := mul_le_mul_of_nonneg_left e hc
  have z := mul_le_mul_of_nonneg_left (show c ≤ 1/500 by norm_num [c,r]) (sub_nonneg.mpr hle)
  unfold force
  linarith only [v,z,hle]

theorem slope {a b : ℝ} (ha : a ∈ Icc A B) (hb : b ∈ Icc A B) (hle : a ≤ b) :
    b - a ≤ 6 * (F b - F a) := by
  have h := forceL (show 0 ≤ a from le_trans (by norm_num [A]) ha.1) hle
  have hz := param ha hb hle
  have hl := far ha.1
  have hu := far hb.1
  unfold F
  rcases le_total (y a) (y b) with her|her
  · have hh := increasing (show 0 ≤ y a by linarith) her
    linarith only [h,hh,hle]
  · have hh := forceU (by linarith : 0 ≤ y b) her (by linarith)
    linarith only [h,hh,hz,hle]

theorem close {a b : ℝ} (ha : a ∈ Icc A B) (hb : b ∈ Icc A B) :
    dist a b ≤ 6 * dist (F a) (F b) := by
  rw [Real.dist_eq,Real.dist_eq]
  rcases le_total a b with h|h
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    linarith only [slope ha hb h,neg_le_abs (F a-F b)]
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    linarith only [slope hb ha h,le_abs_self (F a-F b)]

end
end TwinFit
