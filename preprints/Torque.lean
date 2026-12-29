import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
The identity and obstruction for a normalized pair of Jacobi vectors.
The geometric realizations and the generic analytic interpolation theorem
are separate mathematical arguments.
-/

namespace Torque
set_option maxHeartbeats 2500000

abbrev V := ℝ × ℝ × ℝ

def dot (u v : V) : ℝ := u.1*v.1 + u.2.1*v.2.1 + u.2.2*v.2.2
def cr (u v : V) : V :=
  (u.2.1*v.2.2-u.2.2*v.2.1, u.2.2*v.1-u.1*v.2.2, u.1*v.2.1-u.2.1*v.1)
def vol (a b c : V) : ℝ := dot (cr a b) c
def turn (x v a j : V) : V := cr (cr x a) (cr v a + cr x j)

theorem dotAdd (u v w : V) :
    dot (u+v) w = dot u w + dot v w := by
  simp [dot]
  ring

theorem crZero (u : V) :
    cr u u = 0 := by
  ext <;> simp [cr] <;> ring

theorem crDoubleNeg (u v : V) :
    cr (-u) (-v) = cr u v := by
  ext <;> simp [cr]

theorem turnExpansion (x v a j : V) :
    turn x v a j = (vol x v a) • a + (vol x a j) • x := by
  ext <;> simp [turn, vol, dot, cr] <;> ring

theorem square (x v a j : V) :
    dot (cr x v) (turn x v a j) = (vol x v a)^2 := by
  rw [turnExpansion]
  simp [vol, dot, cr]
  ring

theorem orthogonal (x u : V) :
    dot x (cr x u) = 0 := by
  dsimp [dot, cr]
  ring

theorem doubleCross (W U B : V) :
    cr (cr W U) (cr W B) = (vol W U B) • W := by
  ext <;> simp [vol, dot, cr] <;> ring

theorem dual (x v a : V) :
    cr (cr x v) (cr x a) = (vol x v a) • x := by
  exact doubleCross x v a

theorem commonMomentum (x v a j q w b h L : V)
    (p : cr x v + cr q w = L)
    (t : cr x a + cr q b = 0)
    (u : cr v a + cr x j + (cr w b + cr q h) = 0) :
    dot L (turn x v a j) = (vol x v a)^2 + (vol q w b)^2 := by
  have h₁ : cr x a = -(cr q b) := eq_neg_of_add_eq_zero_left t
  have h₂ : cr v a + cr x j = -(cr w b + cr q h) := eq_neg_of_add_eq_zero_left u
  have e : turn x v a j = turn q w b h := by
    unfold turn
    rw [h₁,h₂,crDoubleNeg]
  rw [← p,dotAdd,square,e,square]

theorem planeMomentum (x v q w : V) :
    dot (cr x v + cr q w) (cr (cr x q) (cr v q + cr x w)) =
      (vol x q v)^2 + (vol x q w)^2 := by
  simp [dot, vol, cr]
  ring

theorem cofactorBalance (L n₁ n₂ n₃ n₄ : V) :
    vol n₂ n₃ n₄ * dot L n₁ - vol n₁ n₃ n₄ * dot L n₂
      + vol n₁ n₂ n₄ * dot L n₃ - vol n₁ n₂ n₃ * dot L n₄ = 0 := by
  dsimp [vol,dot,cr]
  ring

theorem noFour (L n₁ n₂ n₃ n₄ : V)
    (a₁ : 0 < vol n₂ n₃ n₄) (a₂ : vol n₁ n₃ n₄ < 0)
    (a₃ : 0 < vol n₁ n₂ n₄) (a₄ : vol n₁ n₂ n₃ < 0)
    (h₁ : 0 < dot L n₁) (h₂ : 0 ≤ dot L n₂)
    (h₃ : 0 ≤ dot L n₃) (h₄ : 0 ≤ dot L n₄) :
    False := by
  have e := cofactorBalance L n₁ n₂ n₃ n₄
  linarith only [e,mul_pos a₁ h₁,mul_nonpos_of_nonpos_of_nonneg a₂.le h₂,
    mul_nonneg a₃.le h₃,mul_nonpos_of_nonpos_of_nonneg a₄.le h₄]

/-- Differentiation in each real coordinate. -/
structure Rate (X : ℝ → V) (p : V) (t : ℝ) : Prop where
  one   : HasDerivAt (fun s => (X s).1) p.1 t
  two   : HasDerivAt (fun s => (X s).2.1) p.2.1 t
  three : HasDerivAt (fun s => (X s).2.2) p.2.2 t

theorem addRate {X Y : ℝ → V} {u v : V} {t : ℝ}
    (a : Rate X u t) (b : Rate Y v t) :
    Rate (fun s => X s + Y s) (u+v) t := by
  exact ⟨a.one.add b.one,a.two.add b.two,a.three.add b.three⟩

theorem crossRate {X Y : ℝ → V} {u v : V} {t : ℝ}
    (a : Rate X u t) (b : Rate Y v t) :
    Rate (fun s => cr (X s) (Y s)) (cr u (Y t) + cr (X t) v) t := by
  have h₁ := (a.two.mul b.three).sub (a.three.mul b.two)
  have h₂ := (a.three.mul b.one).sub (a.one.mul b.three)
  have h₃ := (a.one.mul b.two).sub (a.two.mul b.one)
  constructor
  · convert h₁ using 1
    simp [cr]
    ring
  · convert h₂ using 1
    simp [cr]
    ring
  · convert h₃ using 1
    simp [cr]
    ring

theorem constRate {X : ℝ → V} {u L : V} {t : ℝ}
    (a : Rate X u t) (e : ∀ s, X s = L) :
    u = 0 := by
  have c : X = fun _ => L := funext e
  rw [c] at a
  have p := a.one.unique (hasDerivAt_const t L.1)
  have q := a.two.unique (hasDerivAt_const t L.2.1)
  have r := a.three.unique (hasDerivAt_const t L.2.2)
  exact Prod.ext p (Prod.ext q r)

structure Track where
  x : ℝ → V
  v : ℝ → V
  a : ℝ → V
  j : ℝ → V
  dx : ∀ t, Rate x (v t) t
  dv : ∀ t, Rate v (a t) t
  da : ∀ t, Rate a (j t) t

def loop (X : Track) (t : ℝ) : V := cr (X.x t) (X.v t)
def twist (X : Track) (t : ℝ) : V := cr (X.x t) (X.a t)
def aim (X : Track) (t : ℝ) : V := turn (X.x t) (X.v t) (X.a t) (X.j t)
def signedVolume (X : Track) (t : ℝ) : ℝ := vol (X.x t) (X.v t) (X.a t)

theorem loopRate (X : Track) (t : ℝ) :
    Rate (loop X) (twist X t) t := by
  have e := crossRate (X.dx t) (X.dv t)
  rw [crZero, zero_add] at e
  exact e

theorem conserved (X Q : Track) (L : V) (t : ℝ)
    (h : ∀ s, loop X s + loop Q s = L) :
    dot L (aim X t) = (signedVolume X t)^2 + (signedVolume Q t)^2 := by
  have e : ∀ s, twist X s + twist Q s = 0 :=
    fun s => constRate (addRate (loopRate X s) (loopRate Q s)) h
  have b := constRate (addRate (crossRate (X.dx t) (X.da t))
      (crossRate (Q.dx t) (Q.da t))) e
  exact commonMomentum _ _ _ _ _ _ _ _ L (h t) (e t) b

/-- Four signs alone suffice when the first measured volume is nonzero. -/
theorem fourVisits (X : Track) (t s p r : ℝ)
    (a : 0 < vol (aim X s) (aim X p) (aim X r))
    (b : vol (aim X t) (aim X p) (aim X r) < 0)
    (c : 0 < vol (aim X t) (aim X s) (aim X r))
    (d : vol (aim X t) (aim X s) (aim X p) < 0)
    (v : signedVolume X t ≠ 0) :
    ¬ ∃ (Q : Track) (L : V), ∀ z, loop X z + loop Q z = L := by
  rintro ⟨Q,L,h⟩
  have h₁ : 0 < dot L (aim X t) := by
    rw [conserved X Q L t h]
    exact add_pos_of_pos_of_nonneg (sq_pos_of_ne_zero v) (sq_nonneg _)
  have hp : ∀ z, 0 ≤ dot L (aim X z) := by
    intro z
    rw [conserved X Q L z h]
    exact add_nonneg (sq_nonneg _) (sq_nonneg _)
  exact noFour L _ _ _ _ a b c d h₁ (hp s) (hp p) (hp r)


open Filter Topology

theorem flatRate {X : ℝ → V} {u L : V} {t : ℝ}
    (a : Rate X u t) (h : ∀ᶠ s in 𝓝 t, X s = L) :
    u = 0 := by
  have h₁ : HasDerivAt (fun s => (X s).1) (0:ℝ) t := by
    apply (hasDerivAt_const t L.1).congr_of_eventuallyEq
    filter_upwards [h] with s hs
    simp [hs]
  have h₂ : HasDerivAt (fun s => (X s).2.1) (0:ℝ) t := by
    apply (hasDerivAt_const t L.2.1).congr_of_eventuallyEq
    filter_upwards [h] with s hs
    simp [hs]
  have h₃ : HasDerivAt (fun s => (X s).2.2) (0:ℝ) t := by
    apply (hasDerivAt_const t L.2.2).congr_of_eventuallyEq
    filter_upwards [h] with s hs
    simp [hs]
  exact Prod.ext (a.one.unique h₁) (Prod.ext (a.two.unique h₂) (a.three.unique h₃))

theorem oneVisit (X Q : Track) (L : V) (t : ℝ)
    (h : ∀ᶠ s in 𝓝 t, loop X s + loop Q s = L) :
    dot L (aim X t) = (signedVolume X t)^2 + (signedVolume Q t)^2 := by
  have e : ∀ᶠ s in 𝓝 t, twist X s + twist Q s = 0 := by
    filter_upwards [eventually_eventually_nhds.2 h] with s hs
    exact flatRate (addRate (loopRate X s) (loopRate Q s)) hs
  have b := flatRate (addRate (crossRate (X.dx t) (X.da t))
      (crossRate (Q.dx t) (Q.da t))) e
  exact commonMomentum _ _ _ _ _ _ _ _ L h.self_of_nhds e.self_of_nhds b

/-- The input integers use days and a single common scaled unit of length.
    Each column represents a position, velocity, acceleration and jerk.
    The accompanying extractor verifies the supplied data against DE421. -/
abbrev IV := ℤ × ℤ × ℤ
def castV (x : IV) : V := (x.1,x.2.1,x.2.2)
def iCr (u v : IV) : IV :=
  (u.2.1*v.2.2-u.2.2*v.2.1, u.2.2*v.1-u.1*v.2.2, u.1*v.2.1-u.2.1*v.1)
def iVol (u v w : IV) : ℤ :=
  (iCr u v).1*w.1+(iCr u v).2.1*w.2.1+(iCr u v).2.2*w.2.2

structure Block where
  x : IV
  v : IV
  a : IV
  j : IV

def iAim (b : Block) : IV :=
  iCr (iCr b.x b.a) (iCr b.v b.a + iCr b.x b.j)

def agrees (X : Track) (t : ℝ) (b : Block) : Prop :=
  X.x t = castV b.x ∧ X.v t = castV b.v ∧ X.a t = castV b.a ∧ X.j t = castV b.j

theorem castAim (X : Track) (t : ℝ) (b : Block) (e : agrees X t b) :
    aim X t = castV (iAim b) := by
  unfold aim
  rw [e.1,e.2.1,e.2.2.1,e.2.2.2]
  ext <;> simp [castV,iAim,iCr,turn,cr]

theorem castVolume (x v a : IV) :
    vol (castV x) (castV v) (castV a) = (iVol x v a : ℝ) := by
  simp [vol,cr,dot,castV,iVol,iCr]

def canSupply (L : V) (b : Block) : Prop :=
  ∃ (X Q : Track) (t : ℝ), agrees X t b ∧
    ∀ᶠ s in 𝓝 t, loop X s + loop Q s = L

theorem blockFloor (L : V) (b : Block) (h : canSupply L b) :
    (iVol b.x b.v b.a : ℝ)^2 ≤ dot L (castV (iAim b)) := by
  obtain ⟨X,Q,t,e,g⟩ := h
  have hx : signedVolume X t = (iVol b.x b.v b.a : ℝ) := by
    unfold signedVolume
    rw [e.1,e.2.1,e.2.2.1,castVolume]
  rw [← castAim X t b e,oneVisit X Q L t g,hx]
  exact le_add_of_nonneg_right (sq_nonneg _)

theorem integerTest (a b c d : Block)
    (h₁ : 0 < iVol (iAim b) (iAim c) (iAim d))
    (h₂ : iVol (iAim a) (iAim c) (iAim d) < 0)
    (h₃ : 0 < iVol (iAim a) (iAim b) (iAim d))
    (h₄ : iVol (iAim a) (iAim b) (iAim c) < 0)
    (v : iVol a.x a.v a.a ≠ 0) :
    ¬ ∃ (L : V), canSupply L a ∧ canSupply L b ∧ canSupply L c ∧ canSupply L d := by
  rintro ⟨L,A,B,C,D⟩
  have u : (iVol a.x a.v a.a : ℝ) ≠ 0 := by exact_mod_cast v
  refine noFour L (castV (iAim a)) (castV (iAim b)) (castV (iAim c)) (castV (iAim d))
    ?_ ?_ ?_ ?_ (lt_of_lt_of_le (sq_pos_of_ne_zero u) (blockFloor L a A))
    (le_trans (sq_nonneg _) (blockFloor L b B)) (le_trans (sq_nonneg _) (blockFloor L c C))
    (le_trans (sq_nonneg _) (blockFloor L d D))
  · rw [castVolume]
    exact_mod_cast h₁
  · rw [castVolume]
    exact_mod_cast h₂
  · rw [castVolume]
    exact_mod_cast h₃
  · rw [castVolume]
    exact_mod_cast h₄

def scaleFactor : ℤ := 348449143727040986586495598010130648530944

def visit1 : Block :=
  ⟨(98203703590003804681766759581160104401960440512, 77658336592268493698687721440864133006271963128, 42209663343055105382403102384185412263141077808),
   (-19971052538534671413117193445363791437901877248, 22816312613454033705734349912897889281933561344, 7555040871328821832339378728574850880361753600),
   (-5444978442611964434829078050633457626445053952, -4230757612371551232974115412003372264048893952, -2308773645724460043369304991086683383097278464),
   (1231085653522253349069544677293726921486499840, -1155379219565007127178088450997350609404559360, -360555178580554917586585201100571452691185664)⟩

def visit2 : Block :=
  ⟨(79764492879884941525219123495591869708893618944, 88736868298810315494961836717595438314900675840, 38561037775779851212341106687477521477728969216),
   (-25846165897311469886501655408542165218417131520, 17266917311281376491621899766123890325861646336, 10749136011941297563420758124673572287502647296),
   (-5167424604676062022202173840914715907116498944, -5673198657613605316590166733552640165589811200, -2465386687363869977445175726473395332353359872),
   (1565636756480882571256449583029235613461118976, -1233919672511494064173428922950440037774262272, -747003901018962210130552913766152507718893568)⟩

def visit3 : Block :=
  ⟨(-114841113179891252201846884370620621968859258800, -69195360058027347414520551265919595134925995648, -30307112029144112500276228288453196156793217321),
   (15547536413132085411266419611899081806784427008, -22436057002569664358433790109332490530824806400, -12728847354722155139666907709092674292443556288),
   (5605893683244033325237925103765459473520803840, 3327072444821869576955263284626303933237035008, 1457611796552941318550901299182350768996711424),
   (-908670928612670495320906174937214809824296960, 1015873273963778152386040246978724910373797888, 588269676494406882464172247265335042820505600)⟩

def visit4 : Block :=
  ⟨(-22751230340553904333769039571845034155725231936, -120694981745955644520801026866620724110189425908, -39457452302120464604535144205569358922798908760),
   (31281730656986952074037922113195035322689089536, -5331424108739866365612001717208777119760476416, -2595836114611497291930759693751431978947296768),
   (1357764192588286950633191360326102279675641856, 7200827787457901267667398607977661241461977088, 2354080936602090245868424109219303707799625728),
   (-1848273527158762174929373360726197285735628800, 269477868565334729222229460467797696633241600, 138506632022683180161887548938842959953788928)⟩

set_option maxRecDepth 8000 in
theorem lunarExclusion :
    ¬ ∃ (L : V), canSupply L visit1 ∧ canSupply L visit2 ∧
      canSupply L visit3 ∧ canSupply L visit4 := by
  apply integerTest
  all_goals decide +kernel

end Torque
