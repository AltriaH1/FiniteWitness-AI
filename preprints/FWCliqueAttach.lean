import FWCliqueSum

/-! An exterior graph and its incidences with a fixed m-clique. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 1800000

variable {α β : Type}

def reach (D : α → β → Prop) (S : Finset α) (W : Finset β) :=
  W.filter fun z => ∀ i ∈ S, D i z

def valAt (R : α → α → Prop) (D : α → β → Prop) (W : Finset β) (S : Finset α) : ℕ :=
  if S = ∅ then 0 else if completeOn R S then 2^(reach D S W).card else 0

def part (V : Finset α) (R : α → α → Prop) (D : α → β → Prop) (W : Finset β) : ℕ :=
  ∑ S ∈ V.powerset, valAt R D W S

def pays (m s k : ℕ) : Prop :=
  ∃ (α : Type) (V : Finset α) (R : α → α → Prop) (D : α → ℕ → Prop),
    V.card = s ∧ part V R D (range m) = k

theorem subset_reach (D : α → β → Prop) (S : Finset α) (W : Finset β)
    (good : Finset β → Prop) [DecidablePred good]
    (hg : ∀ U, good U ↔ ∀ i ∈ S, ∀ j ∈ U, D i j) :
    W.powerset.filter good = (reach D S W).powerset := by
  ext U
  rw [mem_filter,mem_powerset,mem_powerset,hg]
  exact ⟨fun h j hj => mem_filter.mpr ⟨h.1 hj,fun i hi => h.2 i hi j hj⟩,
    fun h => ⟨fun _ hj => (mem_filter.mp (h hj)).1,
      fun _ hi _ hj => (mem_filter.mp (h hj)).2 _ hi⟩⟩

theorem finish_part (V : Finset α) (R : α → α → Prop) (D : α → β → Prop)
    (W : Finset β) :
    cliqueNumber (V.disjSum W) (joinRel R (fun _ _ => True) D) =
    2^W.card + part V R D W := by
  have key : ∀ S : Finset α,
      (∑ T ∈ W.powerset, if completeOn (joinRel R (fun _ _ => True) D)
        (S.disjSum T) then 1 else 0) =
      (if S = ∅ then 2^W.card else 0) + valAt R D W S := by
    intro S
    have a (T : Finset β) : completeOn (fun _ _ => True) T := fun _ _ _ _ _ => trivial
    by_cases hs : S = ∅
    · subst S
      have b : completeOn R ∅ := by simp [completeOn]
      simp only [complete_split,a,b,true_and]
      simp [valAt,card_powerset]
    by_cases h : completeOn R S
    · simp only [complete_split,a,h,true_and,← card_filter,valAt,if_neg hs,if_true,zero_add]
      rw [subset_reach D S W _ (fun _ => Iff.rfl),card_powerset]
    · simp [complete_split,h,valAt,hs]
  rw [cliqueNumber,card_filter,split_sum]
  simp_rw [key]
  rw [sum_add_distrib]
  simp [part]

theorem pays_occurs {m s k : ℕ} (h : pays m s k) : occurs (m+s) (2^m+k) := by
  obtain ⟨α,V,R,D,rfl,rfl⟩ := h
  have g := simple_graph (V.disjSum (range m)) (joinRel R (fun _ _ => True) D)
  rw [finish_part,card_disjSum,card_range,add_comm V.card] at g
  exact g

theorem pays_zero (m : ℕ) : pays m 0 0 := by
  refine ⟨ℕ,∅,fun _ _ => False,fun _ _ => False,rfl,?_⟩
  simp [part,valAt]

theorem pays_power {m j : ℕ} (h : j ≤ m) : pays m 1 (2^j) := by
  let D : ℕ → ℕ → Prop := fun _ z => z < j
  let R : ℕ → ℕ → Prop := fun _ _ => True
  refine ⟨ℕ,{0},R,D,card_singleton _,?_⟩
  have r : reach D {0} (range m) = range j := by
    ext z
    simp only [reach,mem_filter,mem_range,mem_singleton,D,forall_eq]
    omega
  have a : completeOn R {0} := fun _ _ _ _ _ => trivial
  rw [part,show ({0} : Finset ℕ).powerset = {∅,{0}} by decide]
  simp [valAt,r,a]

#print axioms subset_reach
#print axioms finish_part
#print axioms pays_occurs
#print axioms pays_zero
#print axioms pays_power

end CliqueRange
