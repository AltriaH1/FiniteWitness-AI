import ChoiceTable

/-!
# Sharp obstructions to changing the preferred timing alias

A separate rational verifier supplies an array of supports and two
collections of forbidden pairs.  Given these inputs, this file rules out
10 changes on the full domain and 9 changes under the solar condition.
True is a nonnegative gap. Each bit set in m is a REMOVED visit.
Read any insertion permutation backwards, from all present to all absent.
The complement 1023 - m indexes a presence mask in the original table.
The count of changes is independent of the direction of traversal.
Both finite searches reduce in the kernel.
-/

namespace VisitGame
set_option maxRecDepth 4096
set_option maxHeartbeats 35000000

def choices : List Nat := [1,2,4,8,16,32,64,128,256,512]

def key (m : Nat) : Nat := (code >>> (7*(1023-m))) &&& 127
def tag (m : Nat) : Nat := 1 <<< key m

def deny (dark side : Bool) (m : Nat) : Nat :=
  let table := if side then (if dark then slowDark else slowGlobal)
                    else (if dark then fastDark else fastGlobal)
  ((table >>> (82*key m)) &&& ((1 <<< 82) - 1)) ||| tag m

abbrev Seen := Bool → Nat

def fresh : Seen := fun _ => 0
def recordChoice (seen : Seen) (m : Nat) (b : Bool) : Seen :=
  fun c => if c = b then seen c ||| tag m else seen c

def Compatible (dark : Bool) (f : Nat → Bool) : Prop :=
  ∀ m k, f k = (! f m) → deny dark (f m) m &&& tag k = 0

def Clean (dark : Bool) (f : Nat → Bool) (seen : Seen) : Prop :=
  ∀ m, deny dark (f m) m &&& seen (! f m) = 0

theorem record_clean {dark : Bool} {f : Nat → Bool} {seen : Seen}
    (ok : Compatible dark f) (h : Clean dark f seen) (k : Nat) :
    Clean dark f (recordChoice seen k (f k)) := by
  intro m
  unfold recordChoice
  split
  · next e => rw [Nat.and_or_distrib_left, h m, ok m k e.symm, Nat.or_zero]
  · exact h m

def Valid : Nat → List Nat → Prop
  | _, [] => True
  | m, b::bs => b ∈ choices ∧ m &&& b = 0 ∧ Valid (m ||| b) bs

def fee (x y : Bool) : Nat := if x = y then 1 else 0

def stays (f : Nat → Bool) : Nat → List Nat → Nat
  | _, [] => 0
  | m, b::bs => fee (f m) (f (m ||| b)) + stays f (m ||| b) bs

def jumps (f : Nat → Bool) (xs : List Nat) : Nat := xs.length - stays f 0 xs

/-- The search may ignore some restrictions, but it must never omit
a compatible path. We store only seen supports and the previous side. -/
def search (dark : Bool) : Nat → Nat → Seen → Bool → Nat → Bool
  | 0, _, _, _, _ => true
  | n+1, m, seen, prev, left =>
    choices.any fun b =>
      if m &&& b = 0 then
        let k := m ||| b
        [false,true].any fun side =>
          if fee prev side ≤ left ∧ deny dark side k &&& seen (! side) = 0 then
            search dark n k (recordChoice seen k side) side (left - fee prev side)
          else false
      else false

theorem complete {f : Nat → Bool} {dark : Bool} (ok : Compatible dark f)
    (xs : List Nat) (m : Nat) (seen : Seen) (left : Nat)
    (h : Clean dark f seen) (v : Valid m xs) (cost : stays f m xs ≤ left) :
    search dark xs.length m seen (f m) left = true := by
  induction xs generalizing m seen left with
  | nil => rfl
  | cons b bs ih =>
    rw [List.length_cons, search]
    unfold Valid at v
    unfold stays at cost
    apply List.any_eq_true.mpr
    refine ⟨b,v.1,?_⟩
    rw [if_pos v.2.1]
    apply List.any_eq_true.mpr
    let k := m ||| b
    refine ⟨f k,?_,?_⟩
    · cases f k <;> simp
    have hh : fee (f m) (f k) ≤ left :=
      Nat.le_trans (Nat.le_add_right _ _) cost
    rw [if_pos (And.intro hh (h k))]
    exact ih k _ _ (record_clean ok h k) v.2.2 (by unfold k; omega)

def possible (dark : Bool) (left : Nat) : Bool :=
  [false,true].any fun b =>
    search dark 10 0 (recordChoice fresh 0 b) b left

theorem necessary {dark : Bool} {f : Nat → Bool} {xs : List Nat} {left : Nat}
    (ok : Compatible dark f) (v : Valid 0 xs) (len : xs.length = 10)
    (c : stays f 0 xs ≤ left) : possible dark left = true := by
  apply List.any_eq_true.mpr
  refine ⟨f 0,?_,?_⟩
  · cases f 0 <;> simp
  have h : Clean dark f fresh := fun m => Nat.and_zero _
  have q := complete ok xs 0 _ left (record_clean ok h 0) v c
  rw [len] at q
  exact q


/-- Factor the first two removals out of the Boolean search. Inside each
block reduce a bounded expression, with no appeal to native evaluation. -/
def prefixRun (n b c : Nat) : Bool :=
  [false,true].any fun start =>
    let seen := recordChoice fresh 0 start
    if 0 &&& b = 0 then
      let k := 0 ||| b
      [false,true].any fun side =>
        if fee start side ≤ 1 ∧ deny true side k &&& seen (! side) = 0 then
          let seen' := recordChoice seen k side
          let left := 1 - fee start side
          if k &&& c = 0 then
            let l := k ||| c
            [false,true].any fun last =>
              if fee side last ≤ left ∧ deny true last l &&& seen' (! last) = 0 then
                search true n l (recordChoice seen' l last) last (left - fee side last)
              else false
          else false
        else false
    else false

def pair (b c : Nat) := prefixRun 8 b c

theorem first_two {n : Nat}
    (h : ([false,true].any fun a =>
        search true (n+2) 0 (recordChoice fresh 0 a) a 1) = true) :
    ∃ b ∈ choices, ∃ c ∈ choices, prefixRun n b c = true := by
  obtain ⟨a,ha,h⟩ := List.any_eq_true.mp h
  rw [search] at h
  obtain ⟨b,hb,h⟩ := List.any_eq_true.mp h
  dsimp only at h
  split at h
  case isFalse => contradiction
  case isTrue e =>
    obtain ⟨s,hs,h⟩ := List.any_eq_true.mp h
    split at h
    case isFalse => contradiction
    case isTrue f =>
      rw [search] at h
      obtain ⟨c,hc,h⟩ := List.any_eq_true.mp h
      refine ⟨b,hb,c,hc,?_⟩
      unfold prefixRun
      rw [List.any_eq_true]
      refine ⟨a,ha,?_⟩
      dsimp only
      rw [if_pos e, List.any_eq_true]
      refine ⟨s,hs,?_⟩
      rw [if_pos f]
      exact h

theorem globalCheck : possible false 0 = false := by decide +kernel

theorem omit_1 (c : Nat) (hc : c ∈ choices) : pair 1 c = false := by
  simp only [choices, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

private theorem part_2_1 : pair 2 1 = false := by decide +kernel
private theorem part_2_2 : pair 2 2 = false := by decide +kernel
private theorem part_2_4 : pair 2 4 = false := by decide +kernel
private theorem part_2_8 : pair 2 8 = false := by decide +kernel
private theorem part_2_16 : pair 2 16 = false := by decide +kernel
private theorem part_2_32 : pair 2 32 = false := by decide +kernel
private theorem part_2_64 : pair 2 64 = false := by decide +kernel
private theorem part_2_128 : pair 2 128 = false := by decide +kernel
private theorem part_2_256 : pair 2 256 = false := by decide +kernel
private theorem part_2_512 : pair 2 512 = false := by decide +kernel

theorem omit_2 (c : Nat) (hc : c ∈ choices) : pair 2 c = false := by
  simp only [choices, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact part_2_1
  · exact part_2_2
  · exact part_2_4
  · exact part_2_8
  · exact part_2_16
  · exact part_2_32
  · exact part_2_64
  · exact part_2_128
  · exact part_2_256
  · exact part_2_512

theorem omit_4 (c : Nat) (hc : c ∈ choices) : pair 4 c = false := by
  simp only [choices, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

theorem omit_8 (c : Nat) (hc : c ∈ choices) : pair 8 c = false := by
  simp only [choices, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

theorem omit_16 (c : Nat) (hc : c ∈ choices) : pair 16 c = false := by
  simp only [choices, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

theorem omit_32 (c : Nat) (hc : c ∈ choices) : pair 32 c = false := by
  simp only [choices, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

theorem omit_64 (c : Nat) (hc : c ∈ choices) : pair 64 c = false := by
  simp only [choices, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

theorem omit_128 (c : Nat) (hc : c ∈ choices) : pair 128 c = false := by
  simp only [choices, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

private theorem part_256_1 : pair 256 1 = false := by decide +kernel
private theorem part_256_2 : pair 256 2 = false := by decide +kernel
private theorem part_256_4 : pair 256 4 = false := by decide +kernel
private theorem part_256_8 : pair 256 8 = false := by decide +kernel
private theorem part_256_16 : pair 256 16 = false := by decide +kernel
private theorem part_256_32 : pair 256 32 = false := by decide +kernel
private theorem part_256_64 : pair 256 64 = false := by decide +kernel
private theorem part_256_128 : pair 256 128 = false := by decide +kernel
private theorem part_256_256 : pair 256 256 = false := by decide +kernel
private theorem part_256_512 : pair 256 512 = false := by decide +kernel

theorem omit_256 (c : Nat) (hc : c ∈ choices) : pair 256 c = false := by
  simp only [choices, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact part_256_1
  · exact part_256_2
  · exact part_256_4
  · exact part_256_8
  · exact part_256_16
  · exact part_256_32
  · exact part_256_64
  · exact part_256_128
  · exact part_256_256
  · exact part_256_512

theorem omit_512 (c : Nat) (hc : c ∈ choices) : pair 512 c = false := by
  simp only [choices, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

theorem no_pair (b : Nat) (hb : b ∈ choices) (c : Nat) (hc : c ∈ choices) :
    pair b c = false := by
  simp only [choices, List.mem_cons, List.not_mem_nil, or_false] at hb
  rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact omit_1 c hc
  · exact omit_2 c hc
  · exact omit_4 c hc
  · exact omit_8 c hc
  · exact omit_16 c hc
  · exact omit_32 c hc
  · exact omit_64 c hc
  · exact omit_128 c hc
  · exact omit_256 c hc
  · exact omit_512 c hc

theorem no_path {n : Nat}
    (parts : ∀ b ∈ choices, ∀ c ∈ choices, prefixRun n b c = false) :
    ([false,true].any fun a => search true (n+2) 0 (recordChoice fresh 0 a) a 1) = false := by
  cases h : ([false,true].any fun a => search true (n+2) 0 (recordChoice fresh 0 a) a 1) with
  | false => rfl
  | true =>
    obtain ⟨b,hb,c,hc,hp⟩ := first_two (n := n) h
    rw [parts b hb c hc] at hp
    contradiction

theorem lightCheck : possible true 1 = false := no_path (n := 8) no_pair

theorem at_most_nine {f : Nat → Bool} {xs : List Nat}
    (ok : Compatible false f) (v : Valid 0 xs) (len : xs.length = 10) :
    jumps f xs ≤ 9 := by
  have h : ¬ stays f 0 xs ≤ 0 := by
    intro c
    have e := necessary ok v len c
    rw [globalCheck] at e
    contradiction
  unfold jumps
  omega

theorem at_most_eight {f : Nat → Bool} {xs : List Nat}
    (ok : Compatible true f) (v : Valid 0 xs) (len : xs.length = 10) :
    jumps f xs ≤ 8 := by
  have h : ¬ stays f 0 xs ≤ 1 := by
    intro c
    have e := necessary ok v len c
    rw [lightCheck] at e
    contradiction
  unfold jumps
  omega

#print axioms complete
#print axioms at_most_nine
#print axioms at_most_eight
end VisitGame
