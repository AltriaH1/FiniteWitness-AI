/-
FiniteWitness-AI. The addition of optimal grid contacts. Lean 4.22.0, Std.
When two observed integer matrices are added, a new widest-path closure is
needed. The proofs use only a fixed graph and a homogeneous lower bound.
-/
import Anchor

namespace ForestWitness
set_option maxHeartbeats 900000
variable {V : Type} {G F H T D : List (Edge V)}
variable {k l : Nat} {p q r : Int} {x y : V → Int} {w u K J M : Edge V → Int}
variable {vs : List V}

def plus {A : Type} (f g : A → Int) (i : A) := f i + g i

theorem walk_value {P : Edge V → Prop} {a b : V} (h : Walk F P a b) (c : V → Int)
    (ok : ∀ e ∈ F, P e → c e.1 = c e.2) : c a = c b := by
  induction h with
  | nil => rfl
  | step e mem yes => exact ok e mem yes
  | rev _ ih => exact ih.symm
  | join _ _ ih ig => exact ih.trans ig

/-- The path intersection property, without assuming that walks are simple. -/
theorem intersect_walk {P Q : Edge V → Prop} (hf : Forest F) {a b : V}
    (left : Walk F P a b) (right : Walk F Q a b) : Walk F (fun e => P e ∧ Q e) a b := by
  classical
  apply walk_iff.mpr
  intro color flat
  let z := fun v => if color v then (1:Int) else 0
  let f := fun e : Edge V => fun _ : Nat => if P e then z e.1 - z e.2 else 0
  obtain ⟨a',h⟩ := realize Int.add_assoc (fun x y => ⟨y-x,by omega⟩) hf f
  have m := walk_value left (fun v => z v - a' v 0) (by
    intro e mem yes
    have eq := h e mem 0
    simp only [f,if_pos yes] at eq
    dsimp only
    omega)
  have n := walk_value right (fun v => a' v 0) (by
    intro e mem yes
    have eq := h e mem 0
    by_cases p : P e
    · have same : z e.1 = z e.2 := by
        have t := flat e mem ⟨p,yes⟩
        unfold Flat at t
        simp [z,t]
      simp [f,p,same] at eq
      exact eq
    · simpa [f,p] using eq)
  dsimp only at m n
  have eq : z a = z b := by omega
  cases h1 : color a <;> cases h2 : color b <;> simp [z,h1,h2] at eq ⊢

theorem lift_level (best : Best G F w) (levels : Levels G w k K) (e : Edge V)
    (joined : Walk F (fun _ => True) e.1 e.2) :
    Walk F (fun f => K e ≤ w f) e.1 e.2 := by
  by_cases z : 0 < K e
  · exact (same_levels best z e.1 e.2).mp ((levels e (K e) z).mp (Int.le_refl _)).2
  · apply map_walk joined
    intro f mem _
    have g := selected_nonneg best mem
    exact .step f mem (by omega)

theorem raw_walk (a : Best G F w) (b : Best G F u)
    (cw : Levels G w k K) (cu : Levels G u l J) (e : Edge V)
    {n : Int} (pos : 0 < n) (ok : n ≤ plus K J e) :
    Walk G (fun f => n ≤ plus w u f) e.1 e.2 := by
  unfold plus at ok
  have hit : Walk F (fun _ => True) e.1 e.2 := by
    by_cases left : 0 < K e
    · exact map_walk ((same_levels a left e.1 e.2).mp ((cw e (K e) left).mp
        (Int.le_refl _)).2) (fun f mem _ => .step f mem True.intro)
    · have right : 0 < J e := by omega
      exact map_walk ((same_levels b right e.1 e.2).mp ((cu e (J e) right).mp
        (Int.le_refl _)).2) (fun f mem _ => .step f mem True.intro)
  apply map_walk (intersect_walk a.1 (lift_level a cw e hit) (lift_level b cu e hit))
  intro f mem h
  exact .step f (a.2.1 mem) (by unfold plus; omega)

theorem edge_le_level (cw : Levels G w k K) (cap : ∀ e ∈ G, w e ≤ (k : Int))
    (zero : ∀ e, 0 ≤ K e) {e : Edge V} (h : e ∈ G) : w e ≤ K e := by
  by_cases pos : 0 < w e
  · exact (cw e (w e) pos).mpr ⟨cap e h,.step e h (Int.le_refl _)⟩
  · have g := zero e
    omega

/-- H can be the complete list of observed pairs. There is no graph
    input in the formula for the product of the two observations. -/
theorem angular_sum (a : Best G F w) (b : Best G F u) (inc : G ⊆ H)
    (cw : Levels G w k K) (cu : Levels G u l J)
    (nw : ∀ e, 0 ≤ K e) (nu : ∀ e, 0 ≤ J e)
    (bw : ∀ e ∈ G, w e ≤ (k : Int)) (bu : ∀ e ∈ G, u e ≤ (l : Int)) :
    Levels G (plus w u) (k+l) M ↔ Levels H (plus K J) (k+l) M := by
  have iff : ∀ (e : Edge V) (n : Int), 0 < n →
      (Walk G (fun f => n ≤ plus w u f) e.1 e.2 ↔
       Walk H (fun f => n ≤ plus K J f) e.1 e.2) := by
    intro e n pos
    constructor
    · intro path
      apply map_walk path
      intro f mem ok
      have left := edge_le_level cw bw nw mem
      have right := edge_le_level cu bu nu mem
      exact .step f (inc mem) (by unfold plus at *; omega)
    · intro path
      exact map_walk path (fun f _ ok => raw_walk a b cw cu f pos ok)
  constructor
  · intro h e n pos
    rw [h e n pos,iff e n pos]
  · intro h e n pos
    rw [h e n pos,iff e n pos]

theorem add_weight (k l : Nat) (x y : V → Int) :
    weight (k+l) (plus x y) = plus (weight k x) (weight l y) := by
  funext i
  simp only [plus,weight]
  omega

theorem score_add (F : List (Edge V)) (w u : Edge V → Int) :
    score (plus w u) F = score w F + score u F := by
  induction F with
  | nil => simp [score]
  | cons e F ih => simp only [score,List.map_cons,List.sum_cons,plus] at *; omega

theorem price_add (vs : List V) (x y : V → Int) :
    (vs.map (plus x y)).sum = (vs.map x).sum + (vs.map y).sum := by
  induction vs with
  | nil => simp
  | cons v vs ih => simp only [List.map_cons,List.sum_cons,plus] at *; omega

theorem cost_add (vs : List V) (k l : Nat) (p q : Int) (x y : V → Int) (T : List (Edge V)) :
    value vs (k+l) p q (plus x y) T = value vs k p q x T + value vs l p q y T := by
  unfold value
  rw [add_weight,score_add,price_add,Int.mul_add,Int.mul_add]
  omega

/-- Scale p,q by a common integer to clear the denominator of the bound r. -/
def Bound (vs : List V) (G : List (Edge V)) (p q r : Int) : Prop :=
  ∀ (k : Nat) (x : V → Int) (T : List (Edge V)), (∀ i, 0 ≤ x i) →
    Best G T (weight k x) → r*(k : Int) ≤ value vs k p q x T

def Contact (vs : List V) (G : List (Edge V)) (k : Nat) (p q r : Int)
    (x : V → Int) (T : List (Edge V)) : Prop :=
  (∀ i, 0 ≤ x i) ∧ Best G T (weight k x) ∧ value vs k p q x T = r*(k : Int)

theorem optimum (bd : Bound vs G p q r) (a : Contact vs G k p q r x F) :
    Optimal vs G k p q x F :=
  ⟨a.1,a.2.1,fun y h T b => by rw [a.2.2]; exact bd k y T h b⟩

theorem tight_cost (a : Contact vs G k p q r x F) (hq : 0 < q)
    (hf : Forest T) (sub : T ⊆ G) :
    value vs k p q x T ≤ r*(k : Int) ∧
    (value vs k p q x T = r*(k : Int) → Contact vs G k p q r x T) := by
  have up := a.2.1.2.2 T hf sub
  have eq := a.2.2
  unfold value at *
  constructor
  · have u := Int.mul_le_mul_of_nonneg_left up (Int.le_of_lt hq)
    omega
  · intro h
    refine ⟨a.1,⟨hf,sub,?_⟩,h⟩
    intro D hd mem
    have d := a.2.1.2.2 D hd mem
    by_cases lo : score (weight k x) T < score (weight k x) F
    · have z := Int.mul_lt_mul_of_pos_left lo hq
      omega
    · omega

/-- Any maximum forest for the sum is common to both contacts. -/
theorem contact_add (bd : Bound vs G p q r) (a : Contact vs G k p q r x F)
    (b : Contact vs G l p q r y D) (hq : 0 < q)
    (best : Best G T (weight (k+l) (plus x y))) :
    Contact vs G (k+l) p q r (plus x y) T ∧
    Contact vs G k p q r x T ∧ Contact vs G l p q r y T := by
  have nn : ∀ i, 0 ≤ plus x y i := fun i => Int.add_nonneg (a.1 i) (b.1 i)
  have low := bd (k+l) (plus x y) T nn best
  obtain ⟨u,h⟩ := tight_cost a hq best.1 best.2.1
  obtain ⟨v,g⟩ := tight_cost b hq best.1 best.2.1
  rw [cost_add,Int.natCast_add,Int.mul_add] at low
  exact ⟨⟨nn,best,by rw [cost_add,Int.natCast_add,Int.mul_add]; omega⟩,h (by omega),g (by omega)⟩

theorem weight_cap (h : ∀ i, 0 ≤ x i) (k : Nat) (e : Edge V) : weight k x e ≤ (k : Int) := by
  have a := h e.1
  have b := h e.2
  unfold weight
  omega

theorem product_rule (bd : Bound vs G p q r) (a : Contact vs G k p q r x F)
    (b : Contact vs G l p q r y D) (hq : 0 < q) (inc : G ⊆ H)
    (cw : Levels G (weight k x) k K) (cu : Levels G (weight l y) l J)
    (nw : ∀ e, 0 ≤ K e) (nu : ∀ e, 0 ≤ J e) :
    (∃ T, Contact vs G (k+l) p q r (plus x y) T) ∧
    (Levels G (weight (k+l) (plus x y)) (k+l) M ↔ Levels H (plus K J) (k+l) M) := by
  obtain ⟨T,best⟩ := best_exists G (weight (k+l) (plus x y))
  obtain ⟨sum,lft,rgt⟩ := contact_add bd a b hq best
  refine ⟨⟨T,sum⟩,?_⟩
  rw [add_weight]
  exact angular_sum lft.2.1 rgt.2.1 inc cw cu nw nu
    (fun e _ => weight_cap a.1 k e) (fun e _ => weight_cap b.1 l e)

theorem any_selected (a : Best G T w) (lev : Levels G w k K)
    (cap : ∀ e ∈ G, w e ≤ (k : Int)) (nn : ∀ e, 0 ≤ K e)
    {e : Edge V} (he : e ∈ T) : w e = K e := by
  have low := edge_le_level lev cap nn (a.2.1 he)
  by_cases hi : w e < K e
  · have ge := selected_nonneg a he
    have pos : 0 < K e := by omega
    have g := (same_levels a pos e.1 e.2).mp ((lev e (K e) pos).mp (Int.le_refl _)).2
    apply False.elim
    apply a.1.2 e he
    apply map_walk g
    intro f hf big
    exact .step f hf (fun eq => by subst f; omega)
  · omega

/-- Pair levels at the same length separate contacts above the anchoring
    threshold. No common zero pattern of the two profiles is assumed. -/
theorem injective_contact (all : ∀ i, i ∈ vs) (bd : Bound vs G p q r)
    (a : Contact vs G k p q r x F) (b : Contact vs G k p q r y D)
    (hq : 0 < q) (hp : 2*q*((vs.length : Int)-1) < p*(vs.length : Int))
    (cx : Levels G (weight k x) k K) (cy : Levels G (weight k y) k K)
    (nn : ∀ e, 0 ≤ K e) : x = y := by
  obtain ⟨T,best⟩ := best_exists G (weight (k+k) (plus x y))
  obtain ⟨sum,lft,rgt⟩ := contact_add bd a b hq best
  have bx := fun e (_ : e ∈ G) => weight_cap a.1 k e
  have by' := fun e (_ : e ∈ G) => weight_cap b.1 k e
  have prop : ∀ e : Edge V, weight k x e = weight k y e →
      (x e.1 = y e.1 ↔ x e.2 = y e.2) := by
    intro e eq
    unfold weight at eq
    omega
  have active : ∀ e ∈ G, 0 ≤ weight (k+k) (plus x y) e →
      (x e.1 = y e.1 ↔ x e.2 = y e.2) := by
    intro e mem good
    by_cases pos : 0 < K e
    · have path := (same_levels lft.2.1 pos e.1 e.2).mp ((cx e (K e) pos).mp (Int.le_refl _)).2
      apply walk_rule path (fun v => x v = y v)
      intro f hf _
      exact prop f ((any_selected lft.2.1 cx bx nn hf).trans
        (any_selected rgt.2.1 cy by' nn hf).symm)
    · have left := edge_le_level cx bx nn mem
      have right := edge_le_level cy by' nn mem
      rw [add_weight] at good
      unfold plus at good
      exact prop e (by omega)
  funext i
  obtain ⟨j,walk,pin⟩ := anchor all (optimum bd sum) hq hp i
  apply (walk_rule walk (fun v => x v = y v) active).mpr
  have u := a.1 j
  have v := b.1 j
  unfold plus at pin
  omega

#print axioms intersect_walk
#print axioms angular_sum
#print axioms contact_add
#print axioms product_rule
#print axioms injective_contact
end ForestWitness
