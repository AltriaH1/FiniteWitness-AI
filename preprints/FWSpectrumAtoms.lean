import FWSpectrumDigits

/-! Row selectors and column selectors each form a clique. The sites
a i, d i form one tag edge. The sites u j are single tags. -/
noncomputable section
namespace Spectrum
open Finset
open scoped Classical
set_option maxHeartbeats 1600000
set_option maxRecDepth 3000

inductive Site where
  | row (i : ℕ) | col (j : ℕ) | a (i : ℕ) | d (i : ℕ) | u (j : ℕ)
  deriving DecidableEq

open Site
abbrev Grid := ℕ → ℕ → Bool

def edge (f : Grid) : Site → Site → Prop
  | row i, row j => i ≠ j
  | col i, col j => i ≠ j
  | row i, col j | col j, row i => f i j = false
  | row i, a k | row i, d k | a k, row i | d k, row i => i ≤ k
  | col j, u k | u k, col j => j ≤ k
  | a i, d j | d j, a i => i = j
  | _,_ => False

theorem edge_sym (f : Grid) : ∀ v w, edge f v w → edge f w v := by
  intro v w
  cases v <;> cases w <;> simp [edge] <;> exact Ne.symm

theorem edge_irrefl (f : Grid) : ∀ v, ¬ edge f v v := by
  intro v; cases v <;> simp [edge]

def tags (k t : ℕ) : Finset Site :=
  (range k).image a ∪ (range k).image d ∪ (range t).image u

def columns (k t c : ℕ) (p : ℕ → Bool) : Finset Site :=
  tags k t ∪ ((range c).filter (fun j => p j = true)).image col

def board (k t r : ℕ) : Finset Site :=
  columns k t t (fun _ => true) ∪ (range r).image row

theorem tag_a (k t : ℕ) :
    tags (k+1) t = insert (d k) (insert (a k) (tags k t)) := by
  ext v; cases v <;> simp [tags,mem_image] <;> omega

theorem tag_u (k t : ℕ) :
    tags k (t+1) = insert (u t) (tags k t) := by
  ext v; cases v <;> simp [tags,mem_image]
  omega

theorem add_column (k t c : ℕ) (p : ℕ → Bool) :
    columns k t (c+1) p =
      if p c then insert (col c) (columns k t c p) else columns k t c p := by
  cases h : p c <;> simp only [columns,range_add_one,filter_insert,h] <;>
    simp

theorem add_row (k t r : ℕ) :
    board k t (r+1) = insert (row r) (board k t r) := by
  simp [board,range_add_one]

theorem card_tags (k t : ℕ) : (tags k t).card = 2*k+t := by
  induction k with
  | zero =>
    have hu : Function.Injective u := by intro i j h; simpa using h
    simp [tags,card_image_of_injective _ hu]
  | succ k ih =>
    have hd : d k ∉ insert (a k) (tags k t) := by simp [tags,mem_image]
    have ha : a k ∉ tags k t := by simp [tags,mem_image]
    rw [tag_a,card_insert_of_notMem hd,card_insert_of_notMem ha,ih]
    omega

theorem card_columns (k t c : ℕ) :
    (columns k t c (fun _ => true)).card = 2*k+t+c := by
  induction c with
  | zero => simp [columns,card_tags]
  | succ c ih =>
    have h : col c ∉ columns k t c (fun _ => true) := by
      simp [columns,tags,mem_image]
    rw [add_column,if_pos rfl,card_insert_of_notMem h,ih]
    omega

theorem card_board (k t r : ℕ) : (board k t r).card = 2*k+t+t+r := by
  induction r with
  | zero => simp [board,card_columns]
  | succ r ih =>
    have h : row r ∉ board k t r := by simp [board,columns,tags,mem_image]
    rw [add_row,card_insert_of_notMem h,ih]
    omega

#print axioms edge_sym
#print axioms edge_irrefl
#print axioms tag_a
#print axioms tag_u
#print axioms add_column
#print axioms add_row
#print axioms card_tags
#print axioms card_columns
#print axioms card_board

end Spectrum
