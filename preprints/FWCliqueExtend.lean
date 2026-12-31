import FWCliqueMass

/-! Isolated sites, followed by the full uniform flag identity. -/
noncomputable section
namespace CliqueRange
open Finset
open scoped Classical
set_option maxHeartbeats 1800000
variable {α : Type}

theorem mass_isolate {V : Finset α} {H : Finset (Finset α)}
    {x : α} (hx : x ∉ V) (h : ∀ e ∈ H, e ⊆ V) (q : ℕ) :
    mass q (insert x V) H = mass q V H * (q+1) := by
  rw [mass,sum_powerset_insert hx,Nat.mul_add,Nat.mul_one,Nat.add_comm,mass,sum_mul]
  apply congrArg (· + _)
  apply sum_congr rfl
  intro S hs
  have xs : x ∉ S := fun u => hx ((mem_powerset.mp hs) u)
  have ok : avoids H (insert x S) ↔ avoids H S := by
    constructor
    · exact fun a e he se => a e he (se.trans (subset_insert _ _))
    intro a e he se
    apply a e he
    intro y hy
    exact (mem_insert.mp (se hy)).resolve_left (fun eq => hx (eq ▸ h e he hy))
  by_cases z : avoids H S <;> simp [ok,z,card_insert_of_notMem xs,pow_succ]

theorem mass_extend {V W : Finset α} {H : Finset (Finset α)}
    (dis : Disjoint V W) (h : ∀ e ∈ H, e ⊆ V) (q : ℕ) :
    mass q (V ∪ W) H = mass q V H * (q+1)^W.card := by
  induction W using Finset.induction_on with
  | empty => simp
  | @insert x s hx ih =>
    have xv : x ∉ V := fun u => disjoint_left.mp dis u (mem_insert_self _ _)
    have d : Disjoint V s := disjoint_left.mpr
      (fun _ u v => disjoint_left.mp dis u (mem_insert_of_mem v))
    have ht : x ∉ V ∪ s := by simp [xv,hx]
    have su : ∀ e ∈ H, e ⊆ V ∪ s := fun e he => (h e he).trans subset_union_left
    rw [union_insert,mass_isolate ht su,ih d,card_insert_of_notMem hx,pow_succ,Nat.mul_assoc]

theorem gate_count {x : α} {V W C : Finset α} {H G : Finset (Finset α)}
    {k : ℕ} (hk : 0 < k) (hx : x ∉ V ∪ W) (dis : Disjoint V W)
    (h : uniformOn V (k+1) H) (c : ∀ e ∈ H, ¬ Disjoint e C)
    (g : uniformOn ((V ∪ W) \ C) k G) (q : ℕ) :
    ∃ K, uniformOn (insert x (V ∪ W)) (k+1) K ∧
      mass q (insert x (V ∪ W)) K =
        mass q V H * (q+1)^W.card + q * shortMass q k (V ∪ W) +
          q^(k+1) * tailUnits q k ((V ∪ W) \ C) G := by
  have hu : uniformOn (V ∪ W) (k+1) H :=
    fun e he => ⟨(h e he).1.trans subset_union_left,(h e he).2⟩
  refine ⟨gate x (V ∪ W) C H G k,gate_uniform hx hu,?_⟩
  rw [mass_flag hk hx hu c g,mass_extend dis (fun e he => (h e he).1)]

#print axioms mass_isolate
#print axioms mass_extend
#print axioms gate_count

end CliqueRange
