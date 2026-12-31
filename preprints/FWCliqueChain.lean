import FWCliqueBlock

/-! A block has a fixed outside contribution. The variable part
can be evaluated with the later blocks at their zero settings,
and they cannot disturb digits already selected. -/
noncomputable section
namespace CliqueRange
open Finset
set_option maxHeartbeats 1600000

structure UnitBlock where
  l : ℕ
  d : ℕ
  b : ℕ
  L : ℕ
  wide : l < 2^d
  pos : 0 < L

def UnitBlock.lo (u : UnitBlock) := u.b + u.d
def UnitBlock.hi (u : UnitBlock) := u.lo + u.L * 2^u.l
def UnitBlock.amount (u : UnitBlock) := block u.l u.d u.b u.L
def UnitBlock.choices (u : UnitBlock) := (range (u.L * 2^u.l)).powerset

def baseline : List UnitBlock → ℕ
  | [] => 0
  | u :: us => u.amount ∅ + baseline us

def fits : List UnitBlock → ℕ → ℕ → Prop
  | [], i, k => i = k
  | u :: us, i, k => i = u.lo ∧ fits us u.hi k

def allowed : List UnitBlock → ℕ → Prop
  | [], s => s = 0
  | u :: us, s => ∃ X ∈ u.choices, ∃ t, allowed us t ∧ s = u.amount X + t

theorem chain_reaches {us : List UnitBlock} {i k : ℕ} (h : fits us i k)
    (c y : ℕ) (seed : c + baseline us ≡ y [MOD 2^i]) :
    ∃ s, allowed us s ∧ c + s ≡ y [MOD 2^k] := by
  induction us generalizing c i with
  | nil =>
    change i = k at h
    subst i
    exact ⟨0,rfl,seed⟩
  | cons u us ih =>
    rw [fits] at h
    obtain ⟨e,hs⟩ := h
    subst i
    rw [baseline,add_comm (u.amount ∅),← add_assoc] at seed
    obtain ⟨X,hx,hr⟩ := selector_cliques (b := u.b) u.wide u.pos (c+baseline us) y seed
    change c + baseline us + u.amount X ≡ y [MOD 2^u.hi] at hr
    rw [add_right_comm] at hr
    obtain ⟨s,ha,hres⟩ := ih hs (c+u.amount X) hr
    rw [add_assoc] at hres
    exact ⟨_,⟨X,mem_powerset.mpr hx,s,ha,rfl⟩,hres⟩

def starter (r : ℕ) (X : Finset ℕ) : ℕ :=
  ∑ j ∈ range r, 2 ^ (j + if j ∈ X then 1 else 0)

theorem starter_switches (r c : ℕ) :
    Switches (fun X => c + starter r X) 0 r := by
  let A : ℕ → Finset ℕ := fun j => {j}
  have h : Controls (range r) id A 0 r := by
    intro i hi
    exact ⟨i,mem_range.mpr hi,(Nat.zero_add _).symm,rfl,
      fun j _ hne hmem => False.elim (hne (mem_singleton.mp hmem).symm)⟩
  have hfun : (fun X => c + starter r X) = expansion (range r) id A c := by
    funext X
    rw [starter,expansion]
    apply congrArg (c + ·)
    apply sum_congr rfl
    intro j _
    have hx : ({j} : Finset ℕ) ∩ X = if j ∈ X then {j} else ∅ := by
      ext i
      by_cases eq : i = j <;> by_cases hj : j ∈ X <;> simp [eq,hj]
    by_cases hj : j ∈ X <;> simp [score,A,hx,hj]
  rw [hfun]
  exact triangular h c

theorem chain_all {us : List UnitBlock} {i k : ℕ} (h : fits us i k) (c y : ℕ) :
    ∃ X ⊆ range i, ∃ s, allowed us s ∧ c + starter i X + s ≡ y [MOD 2^k] := by
  have z : c + baseline us + starter i ∅ ≡ y [MOD 2^0] := by simp [Nat.ModEq,Nat.mod_one]
  obtain ⟨X,hx,hres⟩ := lift_residue (starter_switches i (c+baseline us)) z
  change c + baseline us + starter i X ≡ y [MOD 2^(0+i)] at hres
  rw [Nat.zero_add,add_right_comm] at hres
  exact ⟨X,hx,chain_reaches h _ y hres⟩

#print axioms chain_reaches
#print axioms starter_switches
#print axioms chain_all

end CliqueRange
