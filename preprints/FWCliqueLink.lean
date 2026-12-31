import FWCliqueFan

/-! Connect the block computation to an ordinary graph. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 2200000

variable {α : Type}

theorem power_count (V : Finset α) (P : α → Prop) [DecidablePred P]
    (ok : Finset α → Prop) [DecidablePred ok] (h : ∀ U, ok U ↔ ∀ i ∈ U, P i) :
    (V.powerset.filter ok).card = 2^(V.filter P).card := by
  have e : V.powerset.filter ok = (V.filter P).powerset := by
    ext U
    rw [mem_filter,mem_powerset,mem_powerset,h]
    exact ⟨fun g _ hx => mem_filter.mpr ⟨g.1 hx,g.2 _ hx⟩,
      fun g => ⟨fun _ hx => (mem_filter.mp (g hx)).1,fun _ hx => (mem_filter.mp (g hx)).2⟩⟩
  rw [e,card_powerset]

theorem pays_block {m : ℕ} {u : UnitBlock} (h : u.coreSize ≤ m) (X : Finset ℕ) :
    pays m u.satellites (u.fixed + u.amount X) := by
  have hs := pays_place ((places_count u).le.trans h)
    ((letters u.l u.d).disjSum (range u.L)) (fan Letter ℕ)
    (Sum.elim (seesLetter (signature u.l u.d)) (seesSelector X u.L))
  rw [card_disjSum,letter_count,card_range,fan_formula] at hs
  have hv : u.amount X = ∑ T ∈ (letters u.l u.d).powerset, ∑ j ∈ range u.L,
      2^(u.places.filter fun t => seesSelector X u.L j t ∧
        ∀ x ∈ T, seesLetter (signature u.l u.d) x t).card := by
    rw [UnitBlock.amount,block,pointed,card_sigma,sum_product]
    apply sum_congr rfl
    intro T _
    apply sum_congr rfl
    intro j _
    exact power_count u.places _ _ (fun _ => Iff.rfl)
  rw [hv]
  unfold UnitBlock.fixed UnitBlock.satellites
  unfold reach at hs
  convert hs using 3
  ext z
  simp only [mem_erase]

theorem pays_blocks {us : List UnitBlock} {s m : ℕ} (h : allowed us s)
    (cap : ∀ u ∈ us, u.coreSize ≤ m) :
    pays m (vertexSum us) (fixedSum us + s) := by
  induction us generalizing s with
  | nil => change s = 0 at h; rw [h]; exact pays_zero m
  | cons u us ih =>
    rw [allowed] at h
    obtain ⟨X,_,t,ht,rfl⟩ := h
    rw [vertexSum,fixedSum,add_add_add_comm]
    exact pays_add (pays_block (cap _ (by simp)) X)
      (ih ht (fun _ hx => cap _ (List.mem_cons_of_mem _ hx)))

theorem pays_coins {m : ℕ} {P : List ℕ} (h : capped m P) :
    pays m P.length (coins P) := by
  induction P with
  | nil => exact pays_zero _
  | cons i P ih =>
    rw [List.length_cons,add_comm,coins]
    exact pays_add (pays_power (h _ (by simp)))
      (ih (fun _ hx => h _ (List.mem_cons_of_mem _ hx)))

theorem pays_starter {m i : ℕ} (hi : i ≤ m) (X : Finset ℕ) :
    pays m i (starter i X) := by
  induction i with
  | zero => simpa [starter] using pays_zero m
  | succ i ih =>
    rw [starter,sum_range_succ]
    exact pays_add (ih (by omega)) (pays_power (by split <;> omega))

#print axioms power_count
#print axioms pays_block
#print axioms pays_blocks
#print axioms pays_coins
#print axioms pays_starter

end CliqueRange
