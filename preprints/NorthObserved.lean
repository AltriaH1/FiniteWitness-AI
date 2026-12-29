import NorthBox

/-! The first finite readout, using only specified labels in the first
stream. The hypotheses on the trend and the two convex threshold
curves are explicit. Stream generation is independent of this module. -/
namespace NorthObserved
open NorthRecord NorthCut NorthBox
noncomputable section
set_option maxHeartbeats 3500000
set_option maxRecDepth 3000

def level (k : ℤ) : ℝ := 2*(k:ℝ)+1
structure Model (a b c : ℝ) where
  Y : ℕ → ℝ
  Z : ℕ → ℤ → ℝ
  phase : ∀ i : ℕ, 1000 ≤ i → i ≤ 1000999 →
    quad a b c i - 0.00045 ≤ Y i ∧ Y i ≤ quad a b c i + 0.00045
  gap : ∀ i k, Z i k ≤ Y i + 0.21
  lower1 : 2*Y 1279 ≤ Y 1277 + Y 1281
  lower2 : 3*Y 1283 ≤ 2*Y 1281 + Y 1287
  upper : ∀ k p : ℤ,
    2*Z 1281 (k+4*p) ≤ Z 1279 (k+2*p) + Z 1283 (k+6*p)

variable {a b c : ℝ}
def observed (M : Model a b c) (i : ℕ) : Prop :=
  1000 ≤ i ∧ i ≤ 1000999 ∧ ∃ k, M.Y i ≤ level k ∧ level k < M.Z i k

lemma estimate (M : Model a b c) {i : ℕ} {k : ℤ}
    (h : 1000 ≤ i) (t : i ≤ 1000999)
    (l : M.Y i ≤ level k) (r : level k < M.Z i k) :
    event a b c i k := by
  obtain ⟨x,y⟩ := M.phase i h t
  apply envelope _ l x y
  change level k - 0.21 ≤ M.Y i
  linarith only [r,M.gap i k]

lemma view (M : Model a b c) {i : ℕ} (h : observed M i) :
    ∃ k, event a b c i k := by
  obtain ⟨l,r,k,q,t⟩ := h
  exact ⟨k,estimate M l r q t⟩

lemma drift (ha : 0 ≤ a) (small : a < 1/1000000000) (i j k l : ℤ)
    (u : event a b c 1277 i) (v : event a b c 1278 j)
    (w : event a b c 1281 k) (z : event a b c 1287 l) :
    k=i+4*(j-i) ∧ l=i+10*(j-i) := by
  unfold event quad at *
  have k1 : (i:ℝ)+4*(j-i)-1 < k := by linarith only [ha,u.2,v.1,w.2]
  have k2 : (k:ℝ) < i+4*(j-i:ℝ)+1 := by linarith only [small,u.1,v.2,w.1]
  have c1 : i+4*(j-i)-1 < k := by exact_mod_cast k1
  have c2 : k < i+4*(j-i)+1 := by exact_mod_cast k2
  have l1 : 5*(k:ℝ)-3*i-1 < 2*l := by linarith only [ha,u.2,w.1,z.2]
  have l2 : 2*(l:ℝ) < 5*k-3*i+1 := by linarith only [small,u.1,w.2,z.1]
  have d1 : 5*k-3*i-1 < 2*l := by exact_mod_cast l1
  have d2 : 2*l < 5*k-3*i+1 := by exact_mod_cast l2
  omega

theorem positive (M : Model a b c) (ha : 0 ≤ a)
    (h0 : observed M 1277) (h1 : observed M 1278)
    (h4 : observed M 1281) (h10 : observed M 1287)
    (f2 : ¬observed M 1279) (f6 : ¬observed M 1283) :
    1/1000000000 ≤ a := by
  by_contra! ht
  obtain ⟨a0,b0,i,p0,q0⟩ := h0
  obtain ⟨a1,b1,j,p1,q1⟩ := h1
  obtain ⟨a4,b4,k,p4,q4⟩ := h4
  obtain ⟨a10,b10,l,p10,q10⟩ := h10
  have e0 := estimate M a0 b0 p0 q0
  have e1 := estimate M a1 b1 p1 q1
  have e4 := estimate M a4 b4 p4 q4
  have e10 := estimate M a10 b10 p10 q10
  norm_num at e0 e1 e4 e10
  obtain ⟨rfl,rfl⟩ := drift ha ht i j k l e0 e1 e4 e10
  have mid : M.Y 1279 ≤ level (i+2*(j-i)) := by
    unfold level at p0 p4 ⊢
    push_cast at p0 p4 ⊢
    linarith only [M.lower1,p0,p4]
  have late : M.Y 1283 ≤ level (i+6*(j-i)) := by
    unfold level at p4 p10 ⊢
    push_cast at p4 p10 ⊢
    linarith only [M.lower2,p4,p10]
  have z2 : M.Z 1279 (i+2*(j-i)) ≤ level (i+2*(j-i)) := by
    by_contra! h
    exact f2 ⟨by decide,by decide,_,mid,h⟩
  have z6 : M.Z 1283 (i+6*(j-i)) ≤ level (i+6*(j-i)) := by
    by_contra! h
    exact f6 ⟨by decide,by decide,_,late,h⟩
  unfold level at z2 z6 q4
  push_cast at z2 z6 q4
  linarith only [z2,z6,q4,M.upper i (j-i)]

abbrev Test := ℕ × ℕ × Bool
def tests : List Test := [(1539,1,true),(58855,2,false),(28239,4,true),(1196,8,false),(1587,9,false),(1575,15,false),(1803,31,false),(2163,38,false),(1127,77,false),(720339,132,false),(1429,158,false),(7019,324,false),(7931,744,false),(11856,952,false),(1042,1184,false),(1543,2400,false),(4492,4992,false),(1061,9088,false),(2623,17408,false),(4577,17920,false),(3610,41984,false),(422698,57856,false),(62160,380928,false),(2583,393216,false)]
def key (t : Test) : RatPair :=
  if t.2.2 then (3*t.2.1^2,317) else (t.2.1^2,211)
def block (M : Model a b c) (t : Test) : Prop :=
  observed M t.1 ∧ observed M (t.1+t.2.1) ∧
  observed M (t.1+(if t.2.2 then 3 else 2)*t.2.1)

theorem block_allowed (M : Model a b c) (t : Test) (h : block M t) :
    allowed a (key t) := by
  rcases t with ⟨n,d,w⟩
  rcases h with ⟨p,q,r⟩
  obtain ⟨i,pi⟩ := view M p
  obtain ⟨j,pj⟩ := view M q
  obtain ⟨k,pk⟩ := view M r
  cases w
  · simp [key,allowed] at pj pk ⊢
    have yes := equally pi pj pk
    convert yes using 1 <;> ring
  · simp [key,allowed] at pj pk ⊢
    have yes := unequally pi pj pk
    convert yes using 1 <;> ring

theorem readout (M : Model a b c) (ha : 0 ≤ a) (hb : a ≤ 1/2)
    (h0 : observed M 1277) (h1 : observed M 1278)
    (h4 : observed M 1281) (h10 : observed M 1287)
    (f2 : ¬observed M 1279) (f6 : ¬observed M 1283)
    (data : ∀ t ∈ tests, block M t) :
    bound (46030725292789,154618822656000) ≤ a ∧ a ≤ bound (43198756842211,145106141184000) := by
  refine enclose0 a (positive M ha h0 h1 h4 h10 f2 f6) hb ?_
  intro w hw
  have ht : tests.map key = tests0 := by decide +kernel
  rw [←ht] at hw
  obtain ⟨t,mem,rfl⟩ := List.mem_map.mp hw
  exact block_allowed M t (data t mem)

#print axioms NorthObserved.positive
#print axioms NorthObserved.block_allowed
#print axioms NorthObserved.readout
end
end NorthObserved
