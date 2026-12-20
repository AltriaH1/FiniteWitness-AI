/-
FiniteWitness-AI. Integer recovery from pair levels for optimal forest prices.
Lean 4.22.0 and Std. Compile Forest and Hierarchy first. Orientation is ignored.
-/
import Hierarchy

namespace ForestWitness
set_option maxHeartbeats 900000

variable {V : Type} {G F : List (Edge V)} {vs : List V}
variable {k : Nat} {p q : Int} {x : V → Int} {K : Edge V → Int}

def Covers (vs : List V) (F : List (Edge V)) :=
  ∀ e ∈ F, e.1 ∈ vs ∧ e.2 ∈ vs

theorem split_length (s : List V) (b : V → Bool) :
    (s.filter b).length + (s.filter (fun x => !(b x))).length = s.length := by
  induction s with
  | nil => rfl
  | cons v s ih =>
    cases h : b v <;> simp only [List.filter_cons,h,Bool.not_true,Bool.not_false,
      Bool.false_eq_true,if_false,if_true,List.length_cons] <;> omega

theorem edge_bound (N : Nat) (small : F.length ≤ N) (hf : Forest F)
    (inside : Covers vs F) (nonempty : 0 < vs.length) : F.length < vs.length := by
  induction N generalizing F vs with
  | zero => omega
  | succ N ih =>
    cases F with
    | nil => exact nonempty
    | cons e T =>
      obtain ⟨nd,cuts⟩ := forest_iff.mp hf
      obtain ⟨hne,ht⟩ := List.nodup_cons.mp nd
      obtain ⟨b,breaks,rest⟩ := cuts e List.mem_cons_self
      have tail : Forest T := by
        refine forest_iff.mpr ⟨ht,?_⟩
        intro a ha
        obtain ⟨c,d,f⟩ := cuts a (List.mem_cons_of_mem e ha)
        exact ⟨c,d,fun i hi => f i (List.mem_cons_of_mem e hi)⟩
      have flat : ∀ f ∈ T, b f.1 = b f.2 := by
        intro f hf
        exact rest f (List.mem_cons_of_mem _ hf) (fun eq => hne (eq ▸ hf))
      obtain ⟨h1,h2⟩ := inside e List.mem_cons_self
      have both : 0 < (vs.filter b).length ∧ 0 < (vs.filter (fun v => !(b v))).length := by
        unfold Flat at breaks
        cases r : b e.1 with
        | false =>
          have s : b e.2 = true := by cases h : b e.2 <;> simp_all
          exact ⟨List.length_pos_of_mem (List.mem_filter.mpr ⟨h2,s⟩),
            List.length_pos_of_mem (List.mem_filter.mpr ⟨h1,by simp [r]⟩)⟩
        | true =>
          have s : b e.2 = false := by cases h : b e.2 <;> simp_all
          exact ⟨List.length_pos_of_mem (List.mem_filter.mpr ⟨h1,r⟩),
            List.length_pos_of_mem (List.mem_filter.mpr ⟨h2,by simp [s]⟩)⟩
      have bound : ∀ c : V → Bool, (∀ f ∈ T, c f.1 = c f.2) →
          0 < (vs.filter c).length →
          (T.filter (fun f => c f.1)).length < (vs.filter c).length := by
        intro c hc pos
        have len := List.length_filter_le (fun f : Edge V => c f.1) T
        apply ih (by simp only [List.length_cons] at small; omega) (thin tail _) _ pos
        intro f h
        obtain ⟨mem,yes⟩ := List.mem_filter.mp h
        obtain ⟨a,d⟩ := inside f (List.mem_cons_of_mem _ mem)
        exact ⟨List.mem_filter.mpr ⟨a,yes⟩,List.mem_filter.mpr ⟨d,(hc f mem).symm.trans yes⟩⟩
      have u := bound b flat both.1
      have v := bound (fun i => !(b i)) (fun f h => congrArg Bool.not (flat f h)) both.2
      have r := split_length vs b
      have s := split_length T (fun f => b f.1)
      change (T.filter (fun f => !(b f.1))).length < (vs.filter fun i => !(b i)).length at v
      simp only [List.length_cons]
      omega

def weight (k : Nat) (x : V → Int) (e : Edge V) := (k : Int) - x e.1 - x e.2

def lower (x : V → Int) (b : V → Bool) (i : V) := x i - if b i then 1 else 0

def value (vs : List V) (k : Nat) (p q : Int) (x : V → Int) (F : List (Edge V)) :=
  p * (vs.map x).sum + q * score (weight k x) F

/-- The price coefficient is p/q. Admissible prices have no upper bound. -/
def Optimal (vs : List V) (G : List (Edge V)) (k : Nat) (p q : Int)
    (x : V → Int) (F : List (Edge V)) : Prop :=
  (∀ i, 0 ≤ x i) ∧ Best G F (weight k x) ∧ ∀ y, (∀ i, 0 ≤ y i) →
    ∀ T, Best G T (weight k y) → value vs k p q x F ≤ value vs k p q y T

def Reach (G : List (Edge V)) (k : Nat) (x : V → Int) :=
  Walk G (fun e => 0 ≤ weight k x e)

theorem price_change (vs : List V) (x : V → Int) (b : V → Bool) :
    (vs.map (lower x b)).sum = (vs.map x).sum - ((vs.filter b).length : Int) := by
  induction vs with
  | nil => simp
  | cons i vs ih =>
    cases he : b i <;> simp only [List.map_cons,List.sum_cons,List.filter_cons,he,
      Bool.false_eq_true,if_false,if_true,List.length_cons,ih] <;> simp [lower,he] <;> omega

theorem score_change (k : Nat) (x : V → Int) (b : V → Bool) (T : List (Edge V))
    (used : ∀ e ∈ T, 0 < weight k (lower x b) e)
    (flat : ∀ e ∈ T, 0 ≤ weight k x e → Flat b e) :
    score (weight k (lower x b)) T =
      score (weight k x) T + 2 * ((T.filter (fun e => b e.1)).length : Int) ∧
      (∀ e ∈ T, Flat b e) := by
  induction T with
  | nil => simp [score]
  | cons e T ih =>
    obtain ⟨old,all⟩ := ih (fun f h => used f (List.mem_cons_of_mem _ h))
      (fun f h => flat f (List.mem_cons_of_mem _ h))
    have same : Flat b e := by
      have h := used e List.mem_cons_self
      by_cases ok : 0 ≤ weight k x e
      · exact flat e List.mem_cons_self ok
      unfold weight lower at *
      unfold Flat
      cases s : b e.1 <;> cases r : b e.2 <;> simp [s,r] at h ⊢ <;> omega
    refine ⟨?_,?_⟩
    · simp only [score,List.map_cons,List.sum_cons,List.filter_cons] at old ⊢
      unfold Flat at same
      cases s : b e.1 <;> simp [weight,lower,← same,s] at old ⊢ <;> omega
    · intro f h
      rcases List.mem_cons.mp h with rfl | h
      · exact same
      · exact all f h

theorem margin {n m : Int} (hq : 0 < q) (hp : 2*q*(n-1) < p*n)
    (hm : 0 < m) (le : m ≤ n) : 2*q*(m-1) < p*m := by
  by_cases h : p ≤ 2*q
  · have f := Int.mul_le_mul_of_nonneg_left le (show 0 ≤ 2*q-p by omega)
    rw [Int.sub_mul,Int.sub_mul] at f
    rw [Int.mul_sub, Int.mul_one] at hp ⊢
    omega

  · have f := Int.mul_le_mul_of_nonneg_left (show 0 ≤ m by omega) (show 0 ≤ p-2*q by omega)
    rw [Int.sub_mul,Int.sub_mul] at f
    rw [Int.mul_sub,Int.mul_one]
    omega

/-- Every component of the zero and positive residual graph has a zero price. -/
theorem anchor (all : ∀ i, i ∈ vs) (opt : Optimal vs G k p q x F)
    (hq : 0 < q) (hp : 2*q*((vs.length : Int)-1) < p*(vs.length : Int)) (i : V) :
    ∃ j, Reach G k x i j ∧ x j = 0 := by
  classical
  apply Classical.byContradiction
  intro no
  let b := fun j => decide (Reach G k x i j)
  have r : ∀ j, b j = true ↔ Reach G k x i j := fun _ => decide_eq_true_iff
  have pos : 0 < (vs.filter b).length :=
    List.length_pos_of_mem (List.mem_filter.mpr ⟨all i,(r i).mpr (.nil i)⟩)
  have ok : ∀ j, 0 ≤ lower x b j := by
    intro j
    have h := opt.1 j
    unfold lower
    by_cases m : b j = true
    · have g : x j ≠ 0 := fun eq => no ⟨j,(r j).mp m,eq⟩
      rw [if_pos m]
      omega
    · rw [if_neg m]
      omega
  have stay : ∀ e ∈ G, 0 ≤ weight k x e → Flat b e := by
    intro e mem h
    apply Bool.eq_iff_iff.mpr
    rw [r,r]
    exact ⟨fun f => f.join (.step e mem h),fun f => f.join (.rev (.step e mem h))⟩
  obtain ⟨T,best,used⟩ := positive_best G (weight k (lower x b))
  obtain ⟨sc,flat⟩ := score_change k x b T used (fun e he => stay e (best.2.1 he))
  let U := T.filter (fun e => b e.1)
  have inside : Covers (vs.filter b) U := by
    intro e he
    obtain ⟨mem,h⟩ := List.mem_filter.mp he
    exact ⟨List.mem_filter.mpr ⟨all _,h⟩,List.mem_filter.mpr ⟨all _,(flat e mem).symm.trans h⟩⟩
  have num : U.length < (vs.filter b).length :=
    edge_bound U.length (Nat.le_refl _) (thin best.1 _) inside pos
  have l := List.length_filter_le b vs
  have gap := margin hq hp (m := (vs.filter b).length) (by omega) (by omega)
  have est := opt.2.1.2.2 T best.1 best.2.1
  have rel : score (weight k (lower x b)) T ≤
      score (weight k x) F + 2 * (((vs.filter b).length : Int) - 1) := by
    change score (weight k (lower x b)) T = score (weight k x) T + 2 * (U.length : Int) at sc
    omega
  have scq := Int.mul_le_mul_of_nonneg_left rel (show 0 ≤ q by omega)
  rw [Int.mul_add,← Int.mul_assoc,Int.mul_comm q 2] at scq
  have cost := opt.2.2 (lower x b) ok T best
  unfold value at cost
  rw [price_change,Int.mul_sub] at cost
  omega

theorem chosen_level {w : Edge V → Int} (best : Best G F w)
    (lev : Levels G w k K) (limit : ∀ e ∈ G, w e ≤ (k : Int))
    {e : Edge V} (he : e ∈ F) (pos : 0 < w e) : w e = K e := by
  have low := (lev e (w e) pos).mpr ⟨limit e (best.2.1 he),.step e (best.2.1 he) (Int.le_refl _)⟩
  by_cases high : w e < K e
  · obtain ⟨_,path⟩ := (lev e (K e) (by omega)).mp (Int.le_refl _)
    have g := (same_levels best (k:=K e) (by omega) e.1 e.2).mp path
    apply False.elim
    apply best.1.2 e he
    apply map_walk g
    intro f hf big
    exact .step f hf (fun eq => by subst f; omega)
  · omega

def Active (F : List (Edge V)) (k : Nat) (x : V → Int) (e : Edge V) :=
  weight k x e = 0 ∨ (e ∈ F ∧ 0 < weight k x e)

/-- Replace positive portions of the route by a walk on the optimum forest. -/
theorem anchor_path (all : ∀ i, i ∈ vs) (opt : Optimal vs G k p q x F)
    (hq : 0 < q) (hp : 2*q*((vs.length : Int)-1) < p*(vs.length : Int)) (i : V) :
    ∃ j, Walk G (Active F k x) i j ∧ x j = 0 := by
  obtain ⟨j,r,pin⟩ := anchor all opt hq hp i
  refine ⟨j,?_,pin⟩
  apply map_walk r
  intro e mem h
  by_cases z : weight k x e = 0
  · exact .step e mem (.inl z)
  have pos : 0 < weight k x e := by omega
  apply map_walk (bottleneck opt.2.1 mem pos)
  intro f hf big
  exact .step f (opt.2.1.2.1 hf) (.inr ⟨hf,by omega⟩)

theorem walk_rule {P : Edge V → Prop} {i j : V} (w : Walk G P i j) (D : V → Prop)
    (step : ∀ e ∈ G, P e → (D e.1 ↔ D e.2)) : D i ↔ D j := by
  induction w with
  | nil => exact Iff.rfl
  | step e mem good => exact step e mem good
  | rev _ ih => exact ih.symm
  | join _ _ ih ig => exact ih.trans ig

/-- Any divisor of k and of all observed pair levels divides every optimal
    price. Only levels on the selected positive forest are actually needed. -/
theorem recover_grid (all : ∀ i, i ∈ vs) (opt : Optimal vs G k p q x F)
    (hq : 0 < q) (hp : 2*q*((vs.length : Int)-1) < p*(vs.length : Int))
    (lev : Levels G (weight k x) k K) (d : Int) (hk : d ∣ (k : Int))
    (grid : ∀ e ∈ F, 0 < weight k x e → d ∣ K e) (i : V) : d ∣ x i := by
  obtain ⟨j,r,pin⟩ := anchor_path all opt hq hp i
  have bound : ∀ e ∈ G, weight k x e ≤ (k : Int) := by
    intro e _
    have u := opt.1 e.1
    have v := opt.1 e.2
    unfold weight
    omega
  apply (walk_rule r (fun a => d ∣ x a) ?_).mpr (by rw [pin]; exact Int.dvd_zero d)
  intro e _ good
  have hw : d ∣ weight k x e := by
    rcases good with z | ⟨he,pos⟩
    · rw [z]
      exact Int.dvd_zero d
    · rw [chosen_level opt.2.1 lev bound he pos]
      exact grid e he pos
  have h := Int.dvd_sub hk hw
  unfold weight at h
  constructor
  · intro m
    have y := Int.dvd_sub h m
    rw [show (k : Int) - (k - x e.1 - x e.2) - x e.1 = x e.2 by omega] at y
    exact y
  · intro m
    have y := Int.dvd_sub h m
    rw [show (k : Int) - (k - x e.1 - x e.2) - x e.2 = x e.1 by omega] at y
    exact y

/-- Either a pair level is zero or capped, or a selected edge has that weight. -/
theorem level_source {w : Edge V → Int} (best : Best G F w)
    (lev : Levels G w k K) (e : Edge V) (nonneg : 0 ≤ K e) :
    K e = 0 ∨ K e = (k : Int) ∨ ∃ f ∈ F, w f = K e := by
  by_cases z : K e = 0
  · exact .inl z
  right
  have pos : 0 < K e := by omega
  obtain ⟨cap,path⟩ := (lev e (K e) pos).mp (Int.le_refl _)
  by_cases top : K e = (k : Int)
  · exact .inl top
  right
  apply Classical.byContradiction
  intro absent
  have up : K e + 1 ≤ K e := by
    apply (lev e (K e+1) (by omega)).mpr
    refine ⟨by omega,?_⟩
    apply map_walk ((same_levels best pos e.1 e.2).mp path)
    intro f hf big
    have ne : w f ≠ K e := fun eq => absent ⟨f,hf,eq⟩
    exact .step f (best.2.1 hf) (by omega)
  omega

/-- Exact equivalence, including disconnected graphs and boundary optima. -/
theorem grid_iff (all : ∀ i, i ∈ vs) (opt : Optimal vs G k p q x F)
    (hq : 0 < q) (hp : 2*q*((vs.length : Int)-1) < p*(vs.length : Int))
    (lev : Levels G (weight k x) k K) (nn : ∀ e, 0 ≤ K e)
    (d : Int) (hk : d ∣ (k : Int)) :
    (∀ i, d ∣ x i) ↔ (∀ e, d ∣ K e) := by
  constructor
  · intro h e
    rcases level_source opt.2.1 lev e (nn e) with zero | cap | ⟨f,_,eq⟩
    · rw [zero]
      exact Int.dvd_zero d
    · rw [cap]
      exact hk
    · rw [← eq]
      exact Int.dvd_sub (Int.dvd_sub hk (h f.1)) (h f.2)
  · exact fun h => recover_grid all opt hq hp lev d hk (fun e _ _ => h e)

theorem grid_two (all : ∀ i, i ∈ vs) (opt : Optimal vs G k 2 1 x F)
    (lev : Levels G (weight k x) k K) (nn : ∀ e, 0 ≤ K e)
    (d : Int) (hk : d ∣ (k : Int)) :
    (∀ i, d ∣ x i) ↔ (∀ e, d ∣ K e) :=
  grid_iff all opt (by decide) (by omega) lev nn d hk

#print axioms edge_bound
#print axioms score_change
#print axioms anchor
#print axioms chosen_level
#print axioms anchor_path
#print axioms recover_grid
#print axioms level_source
#print axioms grid_iff
#print axioms grid_two

end ForestWitness
