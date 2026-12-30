import DepthQuant

/-! Put the constant, geometric estimates and log-mass identities
together. This file proves the strict inequalities on the relevant
binomial ratios. -/
noncomputable section
namespace Depth
open Real
set_option maxHeartbeats 3000000

theorem cancel_logs {t c : ℝ} (hr : Root t c) (n b k : ℝ) :
    (-k * log (t/(1+t)) - (n-b-k) * log (1-t/(1+t))) -
      (-(b-1)*log (1-t) - (n+k-1)*log (1-(1-t))) =
      base t (b-c*n) := by
  obtain ⟨ht,hu,_⟩ := t_basic hr
  have hp : 0 < 1+t := by positivity
  have hq : 0 < 1-t := by linarith
  have he : 1-t/(1+t) = 1/(1+t) := by field_simp
  unfold base
  rw [he, log_div ht.ne' hp.ne', log_div one_ne_zero hp.ne', log_one,
    show 1-(1-t)=t by ring, log_div hp.ne' hq.ne', log_mul ht.ne' hq.ne']
  linear_combination n*hr.vanishes

theorem log_ratio {t c n b : ℝ} {u v x y : ℕ}
    (hr : Root t c) (hu : 0 < u) (hv : 0 < v) (hx : 0 < x) (hy : 0 < y)
    (ev : (v:ℝ) = n-b-u) (ex : (x:ℝ) = b-1) (ey : (y:ℝ) = n+u-1) :
    log (((u+v).choose u : ℝ) / (x+y).choose x) =
      base t (b-c*n) + log (spread x y / spread u v)/2 +
      (loss x y (1-t) - loss u v (t/(1+t))) + (corr u v - corr x y) := by
  have h1 : 0 < ((u+v).choose u : ℝ) :=
    by exact_mod_cast Nat.choose_pos (by omega : u ≤ u+v)
  have h2 : 0 < ((x+y).choose x : ℝ) :=
    by exact_mod_cast Nat.choose_pos (by omega : x ≤ x+y)
  obtain ⟨ht,ht',hp,hp',_⟩ := t_basic hr
  have hs : 0 < spread x y := by unfold spread; positivity
  have hs' : 0 < spread u v := by unfold spread; positivity
  have he := cancel_logs hr n b u
  rw [← ev, ← ex, ← ey] at he
  rw [log_div h1.ne' h2.ne', choose_log hu hv hp (by linarith),
      choose_log hx hy (show 0 < 1-t by linarith) (by linarith), log_div hs.ne' hs'.ne']
  linarith

theorem local_ratio {t c n b : ℝ} {u v x y : ℕ}
    (hr : Root t c) (hn : 64 ≤ n)
    (ev : (v:ℝ) = n-b-u) (ex : (x:ℝ) = b-1) (ey : (y:ℝ) = n+u-1)
    (h : Upper (b-c*n) (u-n*(t-1/2)) ∨ Lower (b-c*n) (u-n*(t-1/2))) :
    (Upper (b-c*n) (u-n*(t-1/2)) →
       ((u+v).choose u : ℝ) / (x+y).choose x < 12/13) ∧
    (Lower (b-c*n) (u-n*(t-1/2)) →
       1 < ((u+v).choose u : ℝ) / (x+y).choose x) := by
  have box := enclose_counts hr hn h
  rw [← ev, ← ex, ← ey] at box
  obtain ⟨hu,hv,hx,hy⟩ := counts_positive box
  have pu : 0 < (u:ℝ) := by linarith
  have pv : 0 < (v:ℝ) := by linarith
  have px : 0 < (x:ℝ) := by linarith
  have py : 0 < (y:ℝ) := by linarith
  have un : 0 < u := by exact_mod_cast pu
  have vn : 0 < v := by exact_mod_cast pv
  have xn : 0 < x := by exact_mod_cast px
  have yn : 0 < y := by exact_mod_cast py
  have h1 : 0 < ((u+v).choose u : ℝ) :=
    by exact_mod_cast Nat.choose_pos (by omega : u ≤ u+v)
  have h2 : 0 < ((x+y).choose x : ℝ) :=
    by exact_mod_cast Nat.choose_pos (by omega : x ≤ x+y)
  have hq := div_pos h1 h2
  have he := log_ratio hr un vn xn yn ev ex ey
  have hrm := abs_le.mp (correction_bounds hu hv hx hy)
  have hspr := spread_log (spreads box).1 (spreads box).2
  obtain ⟨ht,ht',hp,hp',hw,hq'⟩ := t_basic hr
  have hpu : t/(1+t) < 1 := by linarith
  constructor
  · intro hh
    have hd := tight_A hr hh
    rw [← ex, ← ey] at hd
    have h3 := small_A hn px py ht ht' hq' box.l0 hd
    have h4 := (cost_bounds pu pv hp hpu).1
    have h5 := (base_bounds hr).1 _ hh.1
    have h6 := log_le_sub_one_of_pos (inv_pos.mpr hq)
    rw [log_inv] at h6
    have hx' : (13:ℝ)/12 < 1 / (((u+v).choose u : ℝ) / (x+y).choose x) := by
      rw [one_div]
      linarith
    rw [lt_div_iff₀ hq] at hx'
    linarith
  · intro hh
    have hd := tight_C hr hh
    have hm := m_low hr hn hh
    rw [← ev] at hd hm
    have h3 := small_C hn pu pv hp hpu hw hm hd
    have h4 := (cost_bounds px py (show 0 < 1-t by linarith) (by linarith)).1
    have h5 := (base_bounds hr).2 _ hh.2.1
    apply (log_lt_log_iff zero_lt_one hq).mp
    rw [log_one]
    linarith

#print axioms cancel_logs
#print axioms log_ratio
#print axioms local_ratio
end Depth
