import FWCliqueGate

/-! Weighted enumeration for the flag. The function tailUnits
counts the excess after division by the compulsory power of q. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 2000000
variable {α : Type}

def mass (q : ℕ) (V : Finset α) (H : Finset (Finset α)) :=
  ∑ S ∈ V.powerset, if avoids H S then q^S.card else 0

def shortMass (q k : ℕ) (V : Finset α) :=
  ∑ S ∈ V.powerset, if S.card < k then q^S.card else 0

def unitFee (q k : ℕ) (G : Finset (Finset α)) (S : Finset α) :=
  if k ≤ S.card ∧ avoids G S then q^(S.card-k) else 0

def tailUnits (q k : ℕ) (V : Finset α) (G : Finset (Finset α)) :=
  ∑ S ∈ V.powerset, unitFee q k G S

theorem mass_decomp {V : Finset α} {H : Finset (Finset α)} {k : ℕ}
    (h : uniformOn V k H) (q : ℕ) :
    mass q V H = shortMass q k V + q^k * tailUnits q k V H := by
  rw [mass,shortMass,tailUnits,mul_sum,← sum_add_distrib]
  apply sum_congr rfl
  intro S _
  rw [unitFee]
  by_cases small : S.card < k
  · simp [small,avoid_closed h small,not_le.mpr small]
  have big := le_of_not_gt small
  by_cases ok : avoids H S
  · simp [small,big,ok,← pow_add,Nat.add_sub_of_le big]
  simp [small,ok]

theorem mass_flag {x : α} {V C : Finset α} {H G : Finset (Finset α)} {k : ℕ}
    (hk : 0 < k) (hx : x ∉ V) (h : uniformOn V (k+1) H)
    (c : ∀ e ∈ H, ¬ Disjoint e C) (g : uniformOn (V \ C) k G)
    (q : ℕ) :
    mass q (insert x V) (gate x V C H G k) =
      mass q V H + q * shortMass q k V + q^(k+1) * tailUnits q k (V \ C) G := by
  have hg := gate_uniform (G := G) (C := C) hx h
  have skip : (∑ S ∈ V.powerset, if avoids (gate x V C H G k) S then q^S.card else 0) =
      mass q V H := by
    apply sum_congr rfl
    intro S hs
    have xs : x ∉ S := fun z => hx ((mem_powerset.mp hs) z)
    simp only [avoid_without x V C H G k xs]
  have tail : tailUnits q k (V \ C) G =
      ∑ S ∈ V.powerset, if S ⊆ V \ C then unitFee q k G S else 0 := by
    rw [← sum_filter]
    have eq : V.powerset.filter (fun S => S ⊆ V \ C) = (V \ C).powerset := by
      ext S
      simp only [mem_filter,mem_powerset]
      exact ⟨fun u => u.2,fun u => ⟨(subset_sdiff.mp u).1,u⟩⟩
    rw [eq,tailUnits]
  rw [mass,sum_powerset_insert hx,skip,Nat.add_assoc,tail,shortMass,
    mul_sum,mul_sum,← sum_add_distrib]
  apply congrArg (_ + ·)
  apply sum_congr rfl
  intro S hs
  have sv := mem_powerset.mp hs
  have xs : x ∉ S := fun u => hx (sv u)
  have eq := card_insert_of_notMem xs
  by_cases small : S.card < k
  · have ok := avoid_closed hg (S := insert x S) (by omega)
    simp [ok,eq,small,unitFee,not_le.mpr small,pow_succ,Nat.mul_comm]
  have big := le_of_not_gt small
  simp only [eq,avoid_with hk hx h c g sv big]
  by_cases sc : S ⊆ V \ C
  · by_cases ok : avoids G S
    · simp [small,sc,ok,unitFee,big,← pow_add,show k+1+(S.card-k) = S.card+1 by omega]
    simp [small,sc,ok,unitFee]
  simp [small,sc]

#print axioms mass_decomp
#print axioms mass_flag

end CliqueRange
