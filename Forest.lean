/-
FiniteWitness-AI. Maximum forests, filtered paths and transitive constraints.
Lean 4.22.0, Std only. Each ordered pair in the edge list denotes an
undirected edge. Loops are allowed in the ambient list. Chosen forests
cannot have loops or parallel edges. Integer weights may be negative.
-/
import Std

namespace ForestWitness
set_option maxHeartbeats 900000

variable {V : Type}
abbrev Edge (V : Type) := V × V

/-- Reachability by finite walks of allowed edges, in either direction. -/
inductive Walk (F : List (Edge V)) (keep : Edge V → Prop) : V → V → Prop
  | nil (x : V) : Walk F keep x x
  | step (e : Edge V) (mem : e ∈ F) (ok : keep e) : Walk F keep e.1 e.2
  | rev {x y : V} : Walk F keep x y → Walk F keep y x
  | join {x y z : V} : Walk F keep x y → Walk F keep y z → Walk F keep x z

def Flat (b : V → Bool) (e : Edge V) : Prop := b e.1 = b e.2

def Extends (F : List (Edge V)) (keep : Edge V → Prop) (b : V → Bool) : Prop :=
  ∀ e ∈ F, keep e → Flat b e

theorem walk_iff {F : List (Edge V)} {keep : Edge V → Prop} {x y : V} :
    Walk F keep x y ↔ (∀ b : V → Bool, Extends F keep b → b x = b y) := by
  constructor
  · intro h b hb
    induction h with
    | nil => rfl
    | step e mem ok => exact hb e mem ok
    | rev _ ih => exact ih.symm
    | join _ _ ih ik => exact ih.trans ik
  · intro all
    classical
    let b := fun z => decide (Walk F keep x z)
    have hb : Extends F keep b := by
      intro e he ok
      change decide (Walk F keep x e.1) = decide (Walk F keep x e.2)
      apply Bool.eq_iff_iff.mpr
      simp only [decide_eq_true_eq]
      exact ⟨fun h => h.join (.step e he ok), fun h => h.join (.rev (.step e he ok))⟩
    have h := all b hb
    have hx : b x = true := by exact decide_eq_true (.nil x)
    exact of_decide_eq_true (h.symm.trans hx)

/-- The usual bridge definition of acyclicity. -/
def Forest (F : List (Edge V)) : Prop :=
  F.Nodup ∧ ∀ e ∈ F, ¬ Walk F (fun f => f ≠ e) e.1 e.2

theorem forest_iff {F : List (Edge V)} :
    Forest F ↔ F.Nodup ∧ ∀ e ∈ F, ∃ b : V → Bool,
      ¬Flat b e ∧ Extends F (fun f => f ≠ e) b := by
  classical
  constructor
  · rintro ⟨nd,acyc⟩
    refine ⟨nd,fun e he => ?_⟩
    apply Classical.byContradiction
    intro no
    apply acyc e he
    apply walk_iff.mpr
    intro b hb
    exact Classical.byContradiction (fun h => no ⟨b,h,hb⟩)
  · rintro ⟨nd,cuts⟩
    refine ⟨nd,fun e he h => ?_⟩
    obtain ⟨b,cross,hb⟩ := cuts e he
    exact cross (walk_iff.mp h b hb)

def flip (b c : V → Bool) (x : V) : Bool := Bool.xor (b x) (c x)

theorem flip_same {b c : V → Bool} {e : Edge V} (h : Flat c e) :
    Flat (flip b c) e ↔ Flat b e := by
  unfold Flat flip at *
  rw [h]
  cases b e.1 <;> cases b e.2 <;> cases c e.2 <;> decide

theorem flip_two {b c : V → Bool} {e : Edge V} (h : ¬Flat b e) (g : ¬Flat c e) :
    Flat (flip b c) e := by
  unfold Flat flip at *
  generalize b e.1 = a, b e.2 = d, c e.1 = p, c e.2 = q at *
  cases a <;> cases d <;> cases p <;> cases q <;> simp_all

theorem insert {F : List (Edge V)} {a : Edge V} (h : Forest F)
    (b : V → Bool) (cross : ¬ Flat b a) (old : ∀ e ∈ F, Flat b e) :
    Forest (a :: F) := by
  obtain ⟨nd,cuts⟩ := forest_iff.mp h
  apply forest_iff.mpr
  refine ⟨List.nodup_cons.mpr ⟨fun ha => cross (old a ha),nd⟩, ?_⟩
  intro e he
  rcases List.mem_cons.mp he with eq | mem
  · subst e
    refine ⟨b,cross,?_⟩
    intro f hf ne
    exact old f ((List.mem_cons.mp hf).resolve_left ne)
  · obtain ⟨c,hc,rest⟩ := cuts e mem
    by_cases ac : Flat c a
    · refine ⟨c,hc,?_⟩
      intro f hf ne
      rcases List.mem_cons.mp hf with eq | hf
      · exact eq.symm ▸ ac
      · exact rest f hf ne
    · refine ⟨flip c b,fun z => hc ((flip_same (old e mem)).mp z),?_⟩
      intro f hf ne
      rcases List.mem_cons.mp hf with eq | hf
      · subst f
        exact flip_two ac cross
      · exact (flip_same (old f hf)).mpr (rest f hf ne)

theorem drop [DecidableEq V] {F : List (Edge V)} (a : Edge V) (h : Forest F) :
    Forest (F.erase a) := by
  obtain ⟨nd,cuts⟩ := forest_iff.mp h
  refine forest_iff.mpr ⟨nd.erase _,?_⟩
  intro e he
  obtain ⟨b,cross,rest⟩ := cuts e (List.mem_of_mem_erase he)
  exact ⟨b,cross, fun f hf => rest f (List.mem_of_mem_erase hf)⟩

def score (w : Edge V → Int) (F : List (Edge V)) := (F.map w).sum

theorem score_perm {A B : List (Edge V)} (w : Edge V → Int) (h : A.Perm B) :
    score w A = score w B := by
  induction h with
  | nil => rfl
  | cons e _ ih => simp only [score,List.map_cons,List.sum_cons] at *; omega
  | swap a b s => simp only [score,List.map_cons,List.sum_cons]; omega
  | trans _ _ ih ik => exact ih.trans ik

def Best (G F : List (Edge V)) (w : Edge V → Int) : Prop :=
  Forest F ∧ F ⊆ G ∧ ∀ H, Forest H → H ⊆ G → score w H ≤ score w F

theorem cheap_flat {G F : List (Edge V)} {w : Edge V → Int}
    (best : Best G F w) {a e : Edge V} (ha : a ∈ G) (he : e ∈ F) (cheap : w e < w a)
    (b : V → Bool) (h : Extends F (fun f => f ≠ e) b) : Flat b a := by
  classical
  by_cases p : Flat b a
  · exact p
  have ins : Forest (a :: F.erase e) := by
    apply insert (drop e best.1) b p
    intro f hf
    have ne : f ≠ e := by
      intro eq
      subst f
      exact best.1.1.not_mem_erase hf
    exact h f (List.mem_of_mem_erase hf) ne
  have upper := best.2.2 _ ins (List.cons_subset.mpr
    ⟨ha,List.Subset.trans List.erase_subset best.2.1⟩)
  have total := score_perm w (List.perm_cons_erase he)
  simp only [score, List.map_cons, List.sum_cons] at upper total
  omega

/-- Cancel all crossings of a cut along edges cheaper than a,
while preserving its values as a cut on noncheap edges and on a. -/
theorem clean {G F : List (Edge V)} {w : Edge V → Int} (best : Best G F w)
    {a : Edge V} (ha : a ∈ G) (b : V → Bool) (hs : Extends F (fun f => w a ≤ w f) b)
    (xs : List (Edge V)) (sub : xs ⊆ F) :
    ∃ c : V → Bool, (Flat c a ↔ Flat b a) ∧
      (∀ e ∈ xs, Flat c e) ∧ Extends F (fun f => w a ≤ w f) c := by
  induction xs with
  | nil => exact ⟨b,Iff.rfl,by simp,hs⟩
  | cons e xs ih =>
    obtain ⟨he,s⟩ := List.cons_subset.mp sub
    obtain ⟨c,agree,ok,hi⟩ := ih s
    by_cases keep : Flat c e
    · refine ⟨c,agree,?_,hi⟩
      intro f hf
      rcases List.mem_cons.mp hf with h | h
      · exact h.symm ▸ keep
      · exact ok f h
    have less : w e < w a := by
      have : ¬ w a ≤ w e := fun z => keep (hi e he z)
      omega
    obtain ⟨d,cross,hd⟩ := (forest_iff.mp best.1).2 e he
    have same := cheap_flat best ha he less d hd
    refine ⟨flip c d,(flip_same same).trans agree,?_,?_⟩
    · intro f hf
      by_cases eq : f = e
      · subst f
        exact flip_two keep cross
      · have rest := (List.mem_cons.mp hf).resolve_left eq
        exact (flip_same (hd f (s rest) eq)).mpr (ok f rest)
    · intro f hf high
      have ne : f ≠ e := by
        intro eq
        subst f
        omega
      exact (flip_same (hd f hf ne)).mpr (hi f hf high)

/-- Every positive edge in the graph, whether selected or not,
has a path of at least its weight in *each* maximum-weight forest. -/
theorem bottleneck {G F : List (Edge V)} {w : Edge V → Int} (best : Best G F w)
    {a : Edge V} (ha : a ∈ G) (pos : 0 < w a) :
    Walk F (fun f => w a ≤ w f) a.1 a.2 := by
  apply walk_iff.mpr
  intro b hb
  obtain ⟨c,agree,ok,_⟩ := clean best ha b hb F (fun _ h => h)
  apply agree.mp
  apply Classical.byContradiction
  intro cross
  have z := best.2.2 _ (insert best.1 c cross ok) (List.cons_subset.mpr ⟨ha,best.2.1⟩)
  simp only [score,List.map_cons,List.sum_cons] at z
  omega

#print axioms walk_iff
#print axioms insert
#print axioms bottleneck

def cap (w : Edge V → Int) (e : Edge V) : Int := ↑(w e).natAbs

theorem cap_ge (G : List (Edge V)) (w : Edge V → Int) : 0 ≤ score (cap w) G := by
  induction G with
  | nil => simp [score]
  | cons a G ih =>
    simp only [score,List.map_cons,List.sum_cons,cap] at *
    omega

theorem cap_bound {F : List (Edge V)} {G : List (Edge V)} (w : Edge V → Int)
    (nd : F.Nodup) (sub : F ⊆ G) : score w F ≤ score (cap w) G := by
  classical
  induction F generalizing G with
  | nil => exact cap_ge G w
  | cons a F ih =>
    obtain ⟨ha,hF⟩ := List.cons_subset.mp sub
    obtain ⟨absent,nodup⟩ := List.nodup_cons.mp nd
    have rest : F ⊆ G.erase a := by
      intro x hx
      have ne : x ≠ a := by
        rintro rfl
        exact absent hx
      exact (List.mem_erase_of_ne ne).mpr (hF hx)
    have t := ih nodup rest
    have total := score_perm (cap w) (List.perm_cons_erase ha)
    have z : w a ≤ cap w a := Int.le_natAbs
    simp only [score,List.map_cons,List.sum_cons] at total t ⊢
    omega

theorem best_exists (G : List (Edge V)) (w : Edge V → Int) :
    ∃ F, Best G F w := by
  have aux : ∀ n : Nat, ∀ F, Forest F → F ⊆ G →
      score (cap w) G - score w F ≤ ↑n → ∃ J, Best G J w := by
    intro n
    induction n with
    | zero =>
      intro F hf sub gap
      refine ⟨F,hf,sub,?_⟩
      intro H hh hs
      have z := cap_bound w hh.1 hs
      omega
    | succ n ih =>
      intro F hf sub gap
      by_cases h : ∃ H, Forest H ∧ H ⊆ G ∧ score w F < score w H
      · obtain ⟨H,hh,hs,lt⟩ := h
        exact ih H hh hs (by omega)
      · refine ⟨F,hf,sub,?_⟩
        intro H hh hs
        have z : ¬score w F < score w H := fun lt => h ⟨H,hh,hs,lt⟩
        omega
  have h : Forest ([] : List (Edge V)) := by simp [Forest]
  exact aux (score (cap w) G).toNat [] h (by simp) (by simp [score]; omega)

theorem thin {F : List (Edge V)} (h : Forest F) (p : Edge V → Bool) :
    Forest (F.filter p) := by
  obtain ⟨nd,cuts⟩ := forest_iff.mp h
  refine forest_iff.mpr ⟨nd.sublist List.filter_sublist,?_⟩
  intro e he
  obtain ⟨b,z,c⟩ := cuts e (List.mem_filter.mp he).1
  exact ⟨b,z,fun f hf => c f (List.mem_filter.mp hf).1⟩

def positive (w : Edge V → Int) (e : Edge V) : Bool := decide (0 < w e)

theorem prune (w : Edge V → Int) (F : List (Edge V)) :
    score w F ≤ score w (F.filter (positive w)) := by
  induction F with
  | nil => exact Int.le_refl _
  | cons e F ih =>
    simp only [score,List.filter_cons,List.map_cons,List.sum_cons] at ih ⊢
    split
    · simp only [List.map_cons,List.sum_cons]
      omega
    · rename_i b
      simp [positive] at b
      omega

theorem positive_best (G : List (Edge V)) (w : Edge V → Int) :
    ∃ F, Best G F w ∧ ∀ e ∈ F, 0 < w e := by
  obtain ⟨B,h⟩ := best_exists G w
  refine ⟨B.filter (positive w),⟨thin h.1 _,?_,?_⟩,?_⟩
  · intro e he
    exact h.2.1 (List.mem_filter.mp he).1
  · intro J hj sub
    exact Int.le_trans (h.2.2 _ hj sub) (prune w B)
  · intro e he
    exact of_decide_eq_true (List.mem_filter.mp he).2

theorem selected_nonneg {G F : List (Edge V)} {w : Edge V → Int} (h : Best G F w)
    {a : Edge V} (ha : a ∈ F) : 0 ≤ w a := by
  classical
  have z := h.2.2 _ (drop a h.1) (List.Subset.trans List.erase_subset h.2.1)
  have total := score_perm w (List.perm_cons_erase ha)
  simp only [score,List.map_cons,List.sum_cons] at z total
  omega

theorem map_walk {F H : List (Edge V)} {p q : Edge V → Prop} {x y : V}
    (h : Walk F p x y) (f : ∀ e ∈ F, p e → Walk H q e.1 e.2) : Walk H q x y := by
  induction h with
  | nil => exact .nil _
  | step e mem ok => exact f e mem ok
  | rev _ ih => exact .rev ih
  | join _ _ ih ik => exact .join ih ik

/-- All positive levels have the same components before and after thinning. -/
theorem same_levels {G F : List (Edge V)} {w : Edge V → Int} (h : Best G F w)
    {k : Int} (hk : 0 < k) (x y : V) :
    Walk G (fun f => k ≤ w f) x y ↔ Walk F (fun f => k ≤ w f) x y := by
  constructor
  · intro p
    apply map_walk p
    intro e he ok
    exact map_walk (bottleneck h he (Int.lt_of_lt_of_le hk ok))
      (fun f hf large => .step f hf (Int.le_trans ok large))
  · intro p
    exact map_walk p (fun f hf large => .step f (h.2.1 hf) large)

theorem transfer {G F : List (Edge V)} {w : Edge V → Int} (h : Best G F w)
    (R : Int → V → V → Prop) (eqv : ∀ n, Equivalence (R n))
    (weaken : ∀ n m, 0 < n → n ≤ m → ∀ x y, R m x y → R n x y) :
    (∀ e ∈ G, 0 < w e → R (w e) e.1 e.2) ↔ (∀ e ∈ F, 0 < w e → R (w e) e.1 e.2) := by
  constructor
  · exact fun ok e he => ok e (h.2.1 he)
  · intro ok a ha pos
    have aux : ∀ x y, Walk F (fun f => w a ≤ w f) x y → R (w a) x y := by
      intro x y p
      induction p with
      | nil x => exact (eqv _).refl x
      | step e mem ge =>
        exact weaken _ _ pos ge _ _ (ok e mem (Int.lt_of_lt_of_le pos ge))
      | rev _ ih => exact (eqv _).symm ih
      | join _ _ ih ik => exact (eqv _).trans ih ik
    exact aux _ _ (bottleneck h ha pos)

def agree {A : Type} (labels : V → Nat → A) (n : Int) (x y : V) :=
  ∀ j : Nat, ↑j < n → labels x j = labels y j

/-- For order k and vertex orders a, a chord imposes no extra coefficient
comparisons beyond the forest selected at weights k-a(x)-a(y). -/
theorem prefix_iff {A : Type} {G F : List (Edge V)} (a : V → Nat) (k : Nat)
    (h : Best G F (fun e => (k : Int) - a e.1 - a e.2)) (labels : V → Nat → A) :
    (∀ e ∈ G, ∀ j, j + a e.1 + a e.2 < k → labels e.1 j = labels e.2 j) ↔
    (∀ e ∈ F, ∀ j, j + a e.1 + a e.2 < k → labels e.1 j = labels e.2 j) := by
  have eqv : ∀ n, Equivalence (agree labels n) := by
    intro n
    exact ⟨fun _ _ _ => rfl, fun z j t => (z j t).symm,
           fun z z' j t => (z j t).trans (z' j t)⟩
  have trans := transfer h (agree labels) eqv
    (fun _ _ _ le _ _ H j hj => H j (Int.lt_of_lt_of_le hj le))
  constructor
  · intro p e he
    exact p e (h.2.1 he)
  · intro p e he j hj
    have q := trans.mpr (fun f hf _ l hl => p f hf l (by omega))
    exact q e he (by omega) j (by omega)

#print axioms positive_best
#print axioms same_levels
#print axioms transfer
#print axioms prefix_iff

section Shared

variable {I : Type}

/-- We work in a common integer scale. The two affine identities say
that the weight vector and optimum at the reference index o are a
strictly interior mixture of their values at i and a partner j. -/
structure AffineFamily (G : List (Edge V)) (w : I → Edge V → Int)
    (p : I → Int) (o : I) : Prop where
  bound : ∀ i F, Forest F → F ⊆ G → score (w i) F ≤ p i
  tight : ∃ B, Forest B ∧ B ⊆ G ∧ score (w o) B = p o
  interior : ∀ i, ∃ (j : I) (m n : Int), 0 < m ∧ 0 < n ∧
    (∀ e ∈ G, (m+n)*w o e = m*w i e + n*w j e) ∧
    (m+n)*p o = m*p i + n*p j

theorem score_affine {G F : List (Edge V)}
    (sub : F ⊆ G) (w u v : Edge V → Int) (m n : Int)
    (h : ∀ e ∈ G, (m+n)*w e = m*u e + n*v e) :
    (m+n)*score w F = m*score u F + n*score v F := by
  induction F with
  | nil => simp [score]
  | cons a F ih =>
    obtain ⟨ha,hf⟩ := List.cons_subset.mp sub
    have z := ih hf
    have q := h a ha
    simp only [score,List.map_cons,List.sum_cons,Int.mul_add] at z ⊢
    omega

theorem affine_gap (m n a b c d : Int) (hm : 0 < m) (hn : 0 < n)
    (ha : a ≤ b) (hc : c ≤ d) (h : m*a+n*c = m*b+n*d) : a = b := by
  have q := Int.mul_le_mul_of_nonneg_left hc (Int.le_of_lt hn)
  by_cases e : a = b
  · exact e
  · have z := Int.mul_pos hm (show 0 < b-a by omega)
    rw [Int.mul_sub] at z
    omega

theorem best_throughout {G F : List (Edge V)} {w : I → Edge V → Int}
    {p : I → Int} {o : I} (h : AffineFamily G w p o) (b : Best G F (w o)) (i : I) :
    Best G F (w i) ∧ score (w i) F = p i := by
  obtain ⟨B,hb,sub,tight⟩ := h.tight
  have top : score (w o) F = p o := by
    have hi := h.bound o F b.1 b.2.1
    have lo := b.2.2 B hb sub
    omega
  obtain ⟨j,m,n,hm,hn,linear,opt⟩ := h.interior i
  have eq := score_affine b.2.1 (w o) (w i) (w j) m n linear
  rw [top,opt] at eq
  have atI := affine_gap _ _ _ _ _ _ hm hn
    (h.bound i F b.1 b.2.1) (h.bound j F b.1 b.2.1) eq.symm
  refine ⟨⟨b.1,b.2.1,?_⟩,atI⟩
  intro J hj sj
  rw [atI]
  exact h.bound i J hj sj

/-- One actual list of edges works for all prices, even at the boundary.
A positive edge at the reference point may have zero weight elsewhere. -/
theorem common_forest {G : List (Edge V)} {w : I → Edge V → Int}
    {p : I → Int} {o : I} (h : AffineFamily G w p o) :
    ∃ F, (∀ e ∈ F, 0 < w o e) ∧
      ∀ i, Best G F (w i) ∧ score (w i) F = p i ∧
        (∀ e ∈ F, 0 ≤ w i e) ∧
        (∀ k : Int, 0 < k → ∀ x y,
          Walk G (fun f => k ≤ w i f) x y ↔ Walk F (fun f => k ≤ w i f) x y) := by
  obtain ⟨F,b,pos⟩ := positive_best G (w o)
  refine ⟨F,pos,?_⟩
  intro i
  obtain ⟨bi,eq⟩ := best_throughout h b i
  exact ⟨bi,eq,fun _ he => selected_nonneg bi he,
         fun _ hk x y => same_levels bi hk x y⟩

theorem tie_everywhere {G : List (Edge V)} {w : I → Edge V → Int}
    {p : I → Int} {o : I} (h : AffineFamily G w p o)
    {a e : Edge V} (ha : a ∈ G) (he : e ∈ G)
    (order : ∀ i, w i a ≤ w i e) (tie : w o a = w o e) (i : I) :
    w i a = w i e := by
  obtain ⟨j,m,n,hm,hn,linear,_⟩ := h.interior i
  have z := linear a ha
  rw [tie,linear e he] at z
  exact affine_gap _ _ _ _ _ _ hm hn (order i) (order j) z.symm

#print axioms common_forest
#print axioms tie_everywhere
end Shared

section Rows

/-- Offsets on forest edges are freely specifiable. The assumptions hold
for the additive group of any field, also in positive characteristic.
The proof only uses associativity and solvability of d + x = y. -/
theorem realize {A : Type} [Zero A] [Add A]
    (assoc : ∀ x y z : A, (x + y) + z = x + (y + z))
    (move : ∀ x y : A, ∃ d, d + x = y)
    {F : List (Edge V)} (h : Forest F) (target : Edge V → Nat → A) :
    ∃ label : V → Nat → A, ∀ e ∈ F, ∀ j,
      label e.1 j = label e.2 j + target e j := by
  classical
  induction F with
  | nil => exact ⟨fun _ _ => 0,by simp⟩
  | cons e F ih =>
    obtain ⟨nd,all⟩ := forest_iff.mp h
    obtain ⟨absent,nodup⟩ := List.nodup_cons.mp nd
    have tail : Forest F := by
      refine forest_iff.mpr ⟨nodup,?_⟩
      intro f hf
      obtain ⟨b,hb,ok⟩ := all f (List.mem_cons_of_mem e hf)
      exact ⟨b,hb,fun g hg => ok g (List.mem_cons_of_mem _ hg)⟩
    obtain ⟨x,prior⟩ := ih tail
    obtain ⟨b,sep,cut⟩ := all e List.mem_cons_self
    have adjust (j : Nat) := move (x e.1 j) (x e.2 j + target e j)
    let d := fun j => Classical.choose (adjust j)
    refine ⟨fun v j => if b v = b e.1 then d j + x v j else x v j,?_⟩
    intro f hf j
    rcases List.mem_cons.mp hf with eq | old
    · subst f
      have no : b e.2 ≠ b e.1 := fun z => sep z.symm
      simp only [if_true,if_neg no]
      exact Classical.choose_spec (adjust j)
    · have ne : f ≠ e := by
        rintro rfl
        exact absent old
      have eq : b f.1 = b f.2 := cut f (List.mem_cons_of_mem _ old) ne
      simp only [eq]
      split
      · rw [assoc, prior f old j]
      · exact prior f old j

def rows (F : List (Edge V)) (w : Edge V → Int) : List (Edge V × Nat) :=
  F.flatMap (fun e => (List.range (w e).toNat).map (fun j => (e,j)))

theorem in_rows {F : List (Edge V)} {w : Edge V → Int} {e : Edge V} {j : Nat} :
    (e,j) ∈ rows F w ↔ e ∈ F ∧ (j : Int) < w e := by
  simp only [rows,List.mem_flatMap,List.mem_map,List.mem_range,Prod.mk.injEq]
  constructor
  · rintro ⟨f,hf,l,lt,eq,ej⟩
    subst f
    subst l
    exact ⟨hf,by omega⟩
  · rintro ⟨he,lt⟩
    exact ⟨e,he,j,by omega,rfl,rfl⟩

theorem distinct {F : List (Edge V)} (h : F.Nodup) (w : Edge V → Int) :
    (rows F w).Nodup := by
  induction F with
  | nil => simp [rows]
  | cons e F ih =>
    obtain ⟨ne,nd⟩ := List.nodup_cons.mp h
    unfold rows
    rw [List.flatMap_cons,List.nodup_append]
    refine ⟨?_,ih nd,?_⟩
    · rw [List.nodup_iff_pairwise_ne,List.pairwise_map]
      simpa using (List.nodup_iff_pairwise_ne.mp
        (List.nodup_range (n := (w e).toNat)))
    · intro a ha b hb eq
      subst b
      obtain ⟨j,_,rfl⟩ := List.mem_map.mp ha
      exact ne (in_rows.mp hb).1

theorem row_count {F : List (Edge V)} {w : Edge V → Int}
    (h : ∀ e ∈ F, 0 ≤ w e) :
    ((rows F w).length : Int) = score w F := by
  induction F with
  | nil => simp [rows,score]
  | cons a F ih =>
    have z := ih (fun f hf => h f (List.mem_cons_of_mem _ hf))
    have q := h a List.mem_cons_self
    simp only [rows,score,List.flatMap_cons,List.map_cons,List.length_append,List.sum_cons,
        List.length_map,List.length_range] at z ⊢
    omega

/-- These are exactly as many independent difference checks as the
best positive weight. They suffice for all the graph's prefix equalities.
The field chart reduction is an additional step in the manuscript. -/
theorem row_certificate {A : Type} [Zero A] [Add A]
    (assoc : ∀ x y z : A, (x + y) + z = x + (y + z))
    (move : ∀ x y : A, ∃ d, d + x = y)
    (G : List (Edge V)) (a : V → Nat) (k : Nat) :
    let w := fun e : Edge V => (k : Int) - a e.1 - a e.2
    ∃ F, Best G F w ∧ (rows F w).Nodup ∧ ((rows F w).length : Int) = score w F ∧
      (∀ x : V → Nat → A, (∀ e ∈ G, ∀ j, j + a e.1 + a e.2 < k → x e.1 j = x e.2 j) ↔
        (∀ e j, (e,j) ∈ rows F w → x e.1 j = x e.2 j)) ∧
      (∀ target : Edge V → Nat → A, ∃ x : V → Nat → A,
        ∀ e j, (e,j) ∈ rows F w → x e.1 j = x e.2 j + target e j) := by
  intro w
  obtain ⟨F,h,pos⟩ := positive_best G w
  refine ⟨F,h,distinct h.1.1 w,row_count (fun e he => Int.le_of_lt (pos e he)),?_,?_⟩
  · intro x
    rw [prefix_iff a k h x]
    constructor
    · intro left e j mem
      obtain ⟨he,lt⟩ := in_rows.mp mem
      unfold w at lt
      exact left e he j (by omega)
    · intro right e he j lt
      exact right e j (in_rows.mpr ⟨he,by unfold w; omega⟩)
  · intro target
    obtain ⟨x,done⟩ := realize assoc move h.1 target
    exact ⟨x,fun e j mem => done e (in_rows.mp mem).1 j⟩

#print axioms realize
#print axioms row_certificate
end Rows
end ForestWitness
