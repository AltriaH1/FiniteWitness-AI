import FWCliqueGraph

/-! The uniform flag construction. All edge families are genuine
finite sets. k is one less than the required uniformity. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 1600000
variable {α : Type}

def uniformOn (V : Finset α) (k : ℕ) (H : Finset (Finset α)) : Prop :=
  ∀ e ∈ H, e ⊆ V ∧ e.card = k

def avoids (H : Finset (Finset α)) (S : Finset α) : Prop :=
  ∀ e ∈ H, ¬ e ⊆ S

def branch (V C : Finset α) (G : Finset (Finset α)) (k : ℕ) :=
  (powersetCard k V).filter (fun e => ¬ Disjoint e C ∨ e ∈ G)

def gate (x : α) (V C : Finset α) (H G : Finset (Finset α)) (k : ℕ) :=
  H ∪ (branch V C G k).image (insert x)

theorem gate_uniform {x : α} {V C : Finset α} {H G : Finset (Finset α)} {k : ℕ}
    (hx : x ∉ V) (h : uniformOn V (k+1) H) :
    uniformOn (insert x V) (k+1) (gate x V C H G k) := by
  intro e he
  rcases mem_union.mp he with hu|hu
  · exact ⟨(h e hu).1.trans (subset_insert _ _),(h e hu).2⟩
  obtain ⟨d,hd,rfl⟩ := mem_image.mp hu
  obtain ⟨ds,dc⟩ := mem_powersetCard.mp (mem_filter.mp hd).1
  exact ⟨insert_subset_insert x ds, by rw [card_insert_of_notMem (fun u => hx (ds u)),dc]⟩

theorem avoid_closed {H : Finset (Finset α)} {V : Finset α} {k : ℕ}
    (h : uniformOn V k H) {S : Finset α} (hs : S.card < k) :
    avoids H S := by
  intro e he sub
  exact (not_le.mpr hs) ((h e he).2 ▸ card_le_card sub)

theorem avoid_without (x : α) (V C : Finset α) (H G : Finset (Finset α))
    (k : ℕ) {S : Finset α} (hs : x ∉ S) :
    avoids (gate x V C H G k) S ↔ avoids H S := by
  constructor
  · exact fun h e he => h _ (mem_union_left _ he)
  intro h e he sub
  rcases mem_union.mp he with hu|hu
  · exact h e hu sub
  obtain ⟨d,_,rfl⟩ := mem_image.mp hu
  exact hs (sub (mem_insert_self _ _))

theorem complete_around {S : Finset α} {k : ℕ} {y : α}
    (hy : y ∈ S) (hk : k+1 ≤ S.card) :
    ∃ e ⊆ S, e.card = k+1 ∧ y ∈ e := by
  have h := card_erase_add_one hy
  obtain ⟨d,ds,dc⟩ := exists_subset_card_eq (show k ≤ (S.erase y).card by omega)
  exact ⟨insert y d,insert_subset_iff.mpr ⟨hy,ds.trans (erase_subset _ _)⟩,
    by rw [card_insert_of_notMem (fun u => notMem_erase y S (ds u)),dc],
    mem_insert_self _ _⟩

theorem avoid_with {x : α} {V C : Finset α} {H G : Finset (Finset α)}
    {k : ℕ} (hk : 0 < k) (hx : x ∉ V) (h : uniformOn V (k+1) H)
    (c : ∀ e ∈ H, ¬ Disjoint e C) (g : uniformOn (V \ C) k G)
    {S : Finset α} (hs : S ⊆ V) (big : k ≤ S.card) :
    avoids (gate x V C H G k) (insert x S) ↔ S ⊆ V \ C ∧ avoids G S := by
  constructor
  · intro a
    have prot : ∀ e ∈ branch V C G k, ¬ e ⊆ S :=
      fun e he u => a _ (mem_union_right _ (mem_image_of_mem _ he)) (insert_subset_insert x u)
    refine ⟨subset_sdiff.mpr ⟨hs,disjoint_left.mpr ?_⟩,?_⟩
    · intro y hy yc
      obtain ⟨l,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hk)
      obtain ⟨e,u,v,w⟩ := complete_around hy big
      exact prot e (mem_filter.mpr ⟨mem_powersetCard.mpr ⟨u.trans hs,v⟩,
        Or.inl (fun d => disjoint_left.mp d w yc)⟩) u
    · intro e he
      have r := g e he
      exact prot _ (mem_filter.mpr ⟨mem_powersetCard.mpr
        ⟨(subset_sdiff.mp r.1).1,r.2⟩,Or.inr he⟩)
  rintro ⟨u,v⟩ e he s
  have a : ∀ f ⊆ S, Disjoint f C :=
    fun _ sub => (subset_sdiff.mp (sub.trans u)).2
  rcases mem_union.mp he with hu|hu
  · apply c e hu
    apply a
    intro y hy
    exact (mem_insert.mp (s hy)).resolve_left (fun eq => hx (eq ▸ (h e hu).1 hy))
  obtain ⟨d,hd,rfl⟩ := mem_image.mp hu
  have xd : x ∉ d := fun u => hx ((mem_powersetCard.mp (mem_filter.mp hd).1).1 u)
  have ds := (insert_subset_insert_iff xd).mp s
  exact (mem_filter.mp hd).2.elim (fun z => z (a d ds)) (fun z => v d z ds)

#print axioms gate_uniform
#print axioms avoid_closed
#print axioms avoid_without
#print axioms complete_around
#print axioms avoid_with

end CliqueRange
