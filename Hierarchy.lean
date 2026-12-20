/-
FiniteWitness-AI. Recovery of the optimum from noisy pairwise levels.
Compile Forest.lean to Forest.olean first. Lean 4.22.0 with Std.
-/
import Forest

namespace ForestWitness
set_option maxHeartbeats 700000
variable {V : Type} {G H F P T : List (Edge V)} {w u : Edge V → Int} {d : Int}

/-- Any edge of H above the uncertainty d represents a walk in G,
    allowed to lose at most d in its least edge weight. -/
def Supported (H : List (Edge V)) (u : Edge V → Int)
    (G : List (Edge V)) (w : Edge V → Int) (d : Int) : Prop :=
  ∀ e ∈ H, d < u e → Walk G (fun f => u e - d ≤ w f) e.1 e.2

theorem forest_perm (hf : Forest F) (h : F.Perm P) : Forest P := by
  obtain ⟨nd,cuts⟩ := forest_iff.mp hf
  refine forest_iff.mpr ⟨nd.perm h,?_⟩
  intro e he
  obtain ⟨b,bad,rest⟩ := cuts e (h.symm.subset he)
  exact ⟨b,bad,fun f hf => rest f (h.symm.subset hf)⟩

theorem crossing {x y : V} {keep : Edge V → Prop} (p : Walk G keep x y)
    (b : V → Bool) (change : b x ≠ b y) :
    ∃ e ∈ G, keep e ∧ ¬ Flat b e := by
  classical
  apply Classical.byContradiction
  intro no
  apply change
  exact walk_iff.mp p b (fun e he ok => Classical.byContradiction
    (fun bad => no ⟨e,he,ok,bad⟩))

theorem supported_walk (s : Supported H u G w d) {x y : V}
    {t : Int} (td : d < t) (p : Walk H (fun f => t ≤ u f) x y) :
    Walk G (fun f => t - d ≤ w f) x y := by
  apply map_walk p
  intro e he ge
  apply map_walk (s e he (by omega))
  intro f hf ok
  exact .step f hf (by omega)

/-- Exchange a measured edge for a physical edge across the same cut.
The list T consists of measurements still to be treated, P of physical
edges already inserted. Dropping measurements of weight at most d is safe. -/
theorem exchange_bound (best : Best G F w) (s : Supported H u G w d)
    (sub : T ⊆ H) (hs : P ⊆ G) (ok : Forest (T ++ P)) :
    score u T + score w P ≤ score w F + (T.length : Int) * d := by
  induction T generalizing P with
  | nil =>
    have k := best.2.2 P (by simpa using ok) hs
    simpa [score] using k
  | cons e T ih =>
    obtain ⟨he,ts⟩ := List.cons_subset.mp sub
    change Forest (e :: (T ++ P)) at ok
    obtain ⟨nd,cuts⟩ := forest_iff.mp ok
    obtain ⟨notmem,ndt⟩ := List.nodup_cons.mp nd
    have tail : Forest (T ++ P) := by
      apply forest_iff.mpr
      refine ⟨ndt,?_⟩
      intro a ha
      obtain ⟨b,z,rest⟩ := cuts a (List.mem_cons_of_mem _ ha)
      exact ⟨b,z,fun f hf => rest f (List.mem_cons_of_mem _ hf)⟩
    simp only [score, List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add,
      Int.natCast_one, Int.add_mul, Int.one_mul]
    by_cases small : u e ≤ d
    · have k := ih ts hs tail
      unfold score at k
      omega
    obtain ⟨b,bad,rest⟩ := cuts e List.mem_cons_self
    obtain ⟨f,hf,large,cross⟩ := crossing (s e he (by omega)) b bad
    have add : Forest (f :: (T ++ P)) := by
      apply insert tail b cross
      intro a ha
      apply rest a (List.mem_cons_of_mem _ ha)
      intro eq
      exact notmem (eq ▸ ha)
    have k := ih ts (List.cons_subset.mpr ⟨hf,hs⟩) (forest_perm add List.perm_middle.symm)
    simp only [score,List.map_cons,List.sum_cons] at k
    omega

theorem score_error (best : Best G F w) (s : Supported H u G w d)
    (hf : Forest T) (sub : T ⊆ H) :
    score u T ≤ score w F + (T.length : Int) * d := by
  have k := exchange_bound best s sub (P := []) (by simp) (by simpa using hf)
  simpa [score] using k

theorem noisy_recovery (p : Best G F w) (q : Best H T u)
    (left : Supported H u G w d) (right : Supported G w H u d) :
    -((F.length : Int) * d) ≤ score u T - score w F ∧
    score u T - score w F ≤ (T.length : Int) * d := by
  have a := score_error p left q.1 q.2.1
  have b := score_error q right p.1 p.2.1
  omega

/-- The positive integer levels encode exact pairwise bottleneck values. -/
def Levels (G : List (Edge V)) (w : Edge V → Int) (M : Nat) (K : Edge V → Int) : Prop :=
  ∀ e : Edge V, ∀ n : Int, 0 < n →
    (n ≤ K e ↔ n ≤ (M : Int) ∧ Walk G (fun f => n ≤ w f) e.1 e.2)

variable {M : Nat}

/-- A cap is essential on the diagonal because the empty walk is allowed.
Every graph admits these levels, even when the vertex type is infinite. -/
theorem levels_exist (G : List (Edge V)) (w : Edge V → Int) (M : Nat) :
    ∃ K, Levels G w M K ∧ ∀ e, 0 ≤ K e ∧ K e ≤ (M : Int) := by
  classical
  induction M with
  | zero =>
    refine ⟨fun _ => 0,?_,?_⟩
    · intro e n pos
      simp only [Int.natCast_zero]
      constructor
      · intro bad
        omega
      · intro bad
        exact bad.1
    · intro e
      simp
  | succ m ih =>
    obtain ⟨K,l,bound⟩ := ih
    let C := ((m+1 : Nat) : Int)
    let p := fun e : Edge V => Walk G (fun f => C ≤ w f) e.1 e.2
    refine ⟨(fun e => if p e then C else K e),?_,?_⟩
    · intro e n pos
      dsimp only
      by_cases h : p e
      · rw [if_pos h]
        constructor
        · intro hn
          refine ⟨hn,?_⟩
          exact map_walk h (fun f hf ge => .step f hf (Int.le_trans hn ge))
        · exact And.left
      · rw [if_neg h]
        rw [l e n pos]
        constructor
        · rintro ⟨le,walk⟩
          exact ⟨by omega,walk⟩
        · rintro ⟨le,walk⟩
          have ne : n ≠ C := by
            intro eq
            rw [eq] at walk
            exact h walk
          unfold C at ne
          exact ⟨by omega,walk⟩
    · intro e
      have k := bound e
      dsimp only
      split
      · unfold C
        omega
      · omega

theorem levels_ultra {K : Edge V → Int} (h : Levels G w M K)
    (x y z : V) (n : Int) (pos : 0 < n) (a : n ≤ K (x,y)) (b : n ≤ K (y,z)) :
    n ≤ K (x,z) := by
  obtain ⟨le,fst⟩ := (h (x,y) n pos).mp a
  exact (h (x,z) n pos).mpr ⟨le,fst.join ((h (y,z) n pos).mp b).2⟩

/-- Simultaneous accuracy on H suffices. H may be a complete edge list.
List the physical edges with matching ordered pairs in H. -/
theorem recover_levels {K : Edge V → Int} (levels : Levels G w M K)
    (capG : ∀ e ∈ G, w e ≤ (M : Int))
    (inc : G ⊆ H) (err : ∀ e ∈ H, K e - d ≤ u e ∧ u e ≤ K e + d)
    (hd : 0 ≤ d) (p : Best G F w) (q : Best H T u) :
    -((F.length : Int) * d) ≤ score u T - score w F ∧
    score u T - score w F ≤ (T.length : Int) * d := by
  apply noisy_recovery p q
  · intro e he ge
    have k := (err e he).2
    exact ((levels e (u e - d) (by omega)).mp (by omega)).2
  · intro e he ge
    have k := (err e (inc he)).1
    have a := (levels e (w e) (by omega)).mpr ⟨capG e he,.step e he (Int.le_refl _)⟩
    exact .step e (inc he) (by omega)

/-- Exact graph recovery concerns scores, not the identity of the graph. -/
theorem exact_score (capG : ∀ e ∈ G, w e ≤ (M : Int)) (inc : G ⊆ H) :
    ∃ K F T, Levels G w M K ∧ Best G F w ∧ Best H T K ∧ score w F = score K T := by
  obtain ⟨K,lv,_⟩ := levels_exist G w M
  obtain ⟨P,hp⟩ := best_exists G w
  obtain ⟨S,hs⟩ := best_exists H K
  refine ⟨K,P,S,lv,hp,hs,?_⟩
  have a := recover_levels (d := 0) lv capG inc (by intros; omega) (by omega) hp hs
  simp only [Int.mul_zero] at a
  omega

#print axioms supported_walk
#print axioms exchange_bound
#print axioms noisy_recovery
#print axioms levels_exist
#print axioms levels_ultra
#print axioms recover_levels
#print axioms exact_score
end ForestWitness
