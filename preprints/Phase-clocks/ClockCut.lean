/- Exact impossibility of a nontrivial independent sum when a prime
number of total charge values has a uniform distribution. All real
weights, no assumptions of integrality or symmetry on the two laws. -/
import ClockDigits
import ClockOrbit

noncomputable section
namespace ClockCut
set_option maxHeartbeats 2500000
open ClockDigits

def conv (f g : ℕ → ℝ) (i : ℕ) : ℝ :=
  ∑ j ∈ Finset.range (i+1), f j * g (i-j)

def rev (a : ℕ) (f : ℕ → ℝ) (i : ℕ) : ℝ :=
  if i ≤ a then f (a-i) else 0

structure Block (a : ℕ) (f : ℕ → ℝ) : Prop where
  nonneg : ∀ i, 0 ≤ f i
  stop : ∀ i, a < i → f i=0

variable {a b n : ℕ} {f g : ℕ → ℝ}

theorem reflect_block (h : Block a f) : Block a (rev a f) := by
  constructor
  · intro i
    unfold rev
    split
    · exact h.nonneg _
    · exact le_rfl
  · intro i hi
    simp [rev, Nat.not_le.mpr hi]

theorem conv_comm (f g : ℕ → ℝ) (i : ℕ) : conv f g i = conv g f i := by
  unfold conv
  refine Finset.sum_bij' (fun j _ => i-j) (fun j _ => i-j) ?_ ?_ ?_ ?_ ?_
  all_goals intro j hj
  all_goals have h : j < i+1 := Finset.mem_range.mp hj
  · exact Finset.mem_range.mpr (show i-j < i+1 by omega)
  · exact Finset.mem_range.mpr (show i-j < i+1 by omega)
  · change i-(i-j)=j
    omega
  · change i-(i-j)=j
    omega
  · rw [show i-(i-j)=j by omega, mul_comm]

theorem restricted (u : Block a f) (v : Block b g) (i : ℕ) :
    conv f g i =
      ∑ j ∈ (Finset.range (i+1)).filter (fun t => t ≤ a ∧ i-t ≤ b), f j*g (i-j) := by
  symm
  refine Finset.sum_subset (Finset.filter_subset _ _) ?_
  intro j hj0 h
  simp only [Finset.mem_filter,Finset.mem_range] at *
  by_cases hj : a < j
  · rw [u.stop _ hj,zero_mul]
  · rw [v.stop _ (by omega),mul_zero]

theorem reverse_law (u : Block a f) (v : Block b g) (i : ℕ) (hi : i ≤ a+b) :
    conv (rev a f) (rev b g) i = conv f g (a+b-i) := by
  rw [restricted (reflect_block u) (reflect_block v), restricted u v]
  refine Finset.sum_bij' (fun j _ => a-j) (fun j _ => a-j) ?_ ?_ ?_ ?_ ?_
  all_goals intro j hj
  all_goals simp only [Finset.mem_filter, Finset.mem_range] at hj
  · simp only [Finset.mem_filter, Finset.mem_range]
    omega
  · simp only [Finset.mem_filter, Finset.mem_range]
    omega
  · change a-(a-j)=j
    omega
  · change a-(a-j)=j
    omega
  · simp only [rev,if_pos hj.2.1,if_pos hj.2.2]
    rw [show b-(i-j)=a+b-i-(a-j) by omega]

theorem last_coeff (u : Block a f) (v : Block b g) :
    conv f g (a+b) = f a * g b := by
  unfold conv
  rw [Finset.sum_eq_single a]
  · rw [Nat.add_sub_cancel_left]
  · intro j _ hj
    rcases lt_or_gt_of_ne hj with h|h
    · rw [v.stop _ (by omega),mul_zero]
    · rw [u.stop _ h,zero_mul]
  · simp only [Finset.mem_range]; omega

theorem head_bound (u : Block a f) (v : Block b g) (g0 : g 0=1)
    (law : ∀ i, i ≤ a+b → conv f g i=1) : f a ≤ 1 := by
  have h := law a (by omega)
  have t : f a*g (a-a) ≤ conv f g a := by
    exact Finset.single_le_sum (f:=fun j => f j*g (a-j))
      (fun j _ => mul_nonneg (u.nonneg j) (v.nonneg _)) (Finset.mem_range.mpr (by omega))
  simpa [h,g0] using t

theorem exclusion (u : Block a f) (v : Block b g) (f0 : f 0=1)
    (gb : g b=1) (law : ∀ i, i ≤ a+b → conv f g i=1)
    (i : ℕ) (hi : 1 ≤ i) : f i * rev b g i=0 := by
  unfold rev
  split
  · rename_i h
    have hb := law b (by omega)
    unfold conv at hb
    rw [← Finset.add_sum_erase _ _ (Finset.mem_range.mpr (Nat.zero_lt_succ b))] at hb
    simp only [Nat.sub_zero,f0,gb,one_mul] at hb
    have le : f i*g (b-i) ≤ ∑ j ∈ (Finset.range (b+1)).erase 0, f j*g (b-j) :=
      Finset.single_le_sum (f:=fun j => f j*g (b-j))
        (fun j _ => mul_nonneg (u.nonneg _) (v.nonneg _))
        (Finset.mem_erase.mpr ⟨by omega,Finset.mem_range.mpr (by omega)⟩)
    linarith [mul_nonneg (u.nonneg i) (v.nonneg (b-i))]
  · rw [mul_zero]

theorem peel (i : ℕ) (hi : 1 ≤ i) (f0 : f 0=1) (g0 : g 0=1) :
    conv f g i=f i+g i+middle f g i := by
  unfold conv middle
  rw [Finset.sum_range_succ, ← Finset.sum_range_add_sum_Ico _ hi]
  simp [f0,g0,add_comm,add_assoc]

theorem two_weights (ha : 1 ≤ a) (h0 : f 0=1) (h1 : f a=1)
    (le : a ≤ n) : 2 ≤ weight n f := by
  unfold weight
  have sub : ({0,a} : Finset ℕ) ⊆ (Finset.range (n+1)).filter (fun i => f i=1) := by
    intro k hk
    simp only [Finset.mem_insert,Finset.mem_singleton] at hk
    rcases hk with rfl|rfl <;> exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega),by assumption⟩
  have q := Finset.card_le_card sub
  simpa [show 0≠a by omega] using q

theorem unit_obstruction (u : Block a f) (v : Block b g)
    (ha : 1 ≤ a) (hb : 1 ≤ b)
    (f0 : f 0=1) (g0 : g 0=1)
    (law : ∀ i, i ≤ a+b → conv f g i=1)
    (mass : (∑ i ∈ Finset.range (a+b+1), f i)*(∑ i ∈ Finset.range (a+b+1), g i)
      =((a+b+1 : ℕ) : ℝ))
    (pr : ∀ x y : ℕ, 2 ≤ x → 2 ≤ y → x*y ≠ a+b+1) : False := by
  have law' : ∀ i, i ≤ b+a → conv g f i=1 := by
    intro i hi
    rw [conv_comm,law i (by omega)]
  have aux : f a*g b=1 := by rw [←last_coeff u v, law _ le_rfl]
  obtain ⟨fa,gb⟩ := endpoints (u.nonneg a) (v.nonneg b)
    (head_bound u v g0 law) (head_bound v u f0 law') aux
  have h0 : rev a f 0=1 := by simp [rev,fa]
  have k0 : rev b g 0=1 := by simp [rev,gb]
  have t : Pair (a+b) f g (rev a f) (rev b g) := by
    refine ⟨⟨f0,g0,h0,k0⟩,?_,?_,?_,?_⟩
    · intro i _
      exact ⟨u.nonneg i,v.nonneg i,(reflect_block u).nonneg i,(reflect_block v).nonneg i⟩
    · intro i hi hi'
      rw [←peel i hi f0 g0,law i hi']
    · intro i hi hi'
      rw [←peel i hi h0 k0,reverse_law u v i hi', law _ (by omega)]
    · intro i hi _
      exact ⟨exclusion u v f0 gb law i hi,exclusion v u g0 fa law' i hi⟩
  exact no_split t mass (two_weights ha f0 fa (by omega)) (two_weights hb g0 gb (by omega)) pr

def scale (f : ℕ → ℝ) (i : ℕ) : ℝ := f i / f 0

theorem scaled (u : Block a f) : Block a (scale f) := by
  constructor
  · intro i
    exact div_nonneg (u.nonneg i) (u.nonneg 0)
  · intro i hi
    simp [scale,u.stop i hi]

theorem normalized (u : Block a f) (v : Block b g)
    (ha : 1 ≤ a) (hb : 1 ≤ b)
    (uf : ∑ i ∈ Finset.range (a+b+1), f i=1)
    (vg : ∑ i ∈ Finset.range (a+b+1), g i=1)
    (uniform : ∀ i, i ≤ a+b → conv f g i*((a+b+1 : ℕ) : ℝ)=1)
    (pr : ∀ x y : ℕ, 2 ≤ x → 2 ≤ y → x*y ≠ a+b+1) : False := by
  have d := uniform 0 (by omega)
  simp only [conv,zero_add,Finset.range_one,Finset.sum_singleton,Nat.sub_zero] at d
  have fz : f 0 ≠ 0 := by intro h; simp [h] at d
  have gz : g 0 ≠ 0 := by intro h; simp [h] at d
  have nz : ((a+b+1 : ℕ) : ℝ) ≠ 0 := by intro h; simp [h] at d
  have law : ∀ i, i ≤ a+b → conv (scale f) (scale g) i=1 := by
    intro i hi
    have e : conv f g i=f 0*g 0 := mul_right_cancel₀ nz ((uniform i hi).trans d.symm)
    unfold conv scale
    simp_rw [div_mul_div_comm,div_eq_mul_inv]
    rw [←Finset.sum_mul,← div_eq_mul_inv]
    exact (div_eq_one_iff_eq (mul_ne_zero fz gz)).mpr e
  apply unit_obstruction (scaled u) (scaled v) ha hb (div_self fz) (div_self gz) law _ pr
  unfold scale
  simp only [div_eq_mul_inv,← Finset.sum_mul,uf,vg]
  rw [←div_eq_mul_inv,←div_eq_mul_inv,div_mul_div_comm,one_mul,
    div_eq_iff (mul_ne_zero fz gz),mul_comm]
  exact d.symm

theorem vanish_obstruction (u : Block a f) (v : Block b g)
    (ha : 1 ≤ a) (hb : 1 ≤ b)
    (uf : ∑ i ∈ Finset.range (a+b+1), f i=1)
    (vg : ∑ i ∈ Finset.range (a+b+1), g i=1)
    (z : Fin (a+b+1) → ℂ)
    (unity : ∀ i, z i^(a+b+1)=1) (nz : ∀ i, z i≠0) (inj : Function.Injective z)
    (total : ∑ i : Fin (a+b+1), conv f g i=1)
    (vanish : ∀ j, 0<j → j<a+b+1 → ∑ i : Fin (a+b+1), (conv f g i : ℂ)*z i^j=0)
    (pr : ∀ x y : ℕ, 2 ≤ x → 2 ≤ y → x*y ≠ a+b+1) : False := by
  apply normalized u v ha hb uf vg _ pr
  intro i hi
  exact ClockOrbit.forced_population (q:=a+b+1) (by omega) z
      (fun k => conv f g k.val) unity nz inj total vanish ⟨i,by omega⟩

theorem forty_one_prime : ∀ a b : ℕ, 2 ≤ a → 2 ≤ b → a*b ≠ 41 := by
  intro a b ha hb e
  have h : a ≤ 6 ∨ b ≤ 6 := by
    by_contra t
    have h1 : ¬ a ≤ 6 := fun z => t (Or.inl z)
    have h2 : ¬ b ≤ 6 := fun z => t (Or.inr z)
    have := Nat.mul_le_mul (show 7 ≤ a by omega) (show 7 ≤ b by omega)
    omega
  rcases h with h|h
  · have aa : a=2 ∨ a=3 ∨ a=4 ∨ a=5 ∨ a=6 := by omega
    rcases aa with rfl|rfl|rfl|rfl|rfl <;> omega
  · have aa : b=2 ∨ b=3 ∨ b=4 ∨ b=5 ∨ b=6 := by omega
    rcases aa with rfl|rfl|rfl|rfl|rfl <;> omega

#print axioms reflect_block
#print axioms conv_comm
#print axioms restricted
#print axioms reverse_law
#print axioms last_coeff
#print axioms head_bound
#print axioms exclusion
#print axioms peel
#print axioms two_weights
#print axioms unit_obstruction
#print axioms scaled
#print axioms normalized
#print axioms vanish_obstruction
#print axioms forty_one_prime
end ClockCut
