import SFF.Fixed
open Set
namespace SingleWave.Box

variable {a b : B} {x y : ℝ}

lemma Has.pos_recip (h : Has a x) (l : 0 < a.lo) : Has (posInv a) x⁻¹ := by
  intro e
  have z := h.scaled e
  have lo : (0:ℝ) < a.lo := by exact_mod_cast l
  have p := sp
  have xp : 0 < x := pos_of_mul_pos_left (lo.trans_le z.1) p.le
  have hi := (lo.trans_le z.1).trans_le z.2
  have hi' : 0 < a.hi := by exact_mod_cast hi
  change val (S*S/a.hi) ≤ _ ∧ _ ≤ val (-(-(S*S)/a.lo))
  rw [val,val,div_le_iff₀ p,le_div_iff₀ p]
  constructor
  · apply (down _ hi').trans
    rw [Int.cast_mul,div_le_iff₀ hi,inv_mul_eq_div,div_mul_eq_mul_div,le_div_iff₀ xp]
    linarith only [mul_le_mul_of_nonneg_left z.2 p.le]
  · apply le_trans _ (up _ l)
    rw [Int.cast_mul,le_div_iff₀ lo,inv_mul_eq_div,div_mul_eq_mul_div,div_le_iff₀ xp]
    linarith only [mul_le_mul_of_nonneg_left z.1 p.le]

lemma Has.inv (h : Has a x) : Has (recip a) x⁻¹ := by
  unfold recip
  split
  · exact h.pos_recip ‹_›
  split
  · have p := (h.neg.pos_recip (show 0 < -a.hi by linarith)).neg
    rw [inv_neg,neg_neg] at p
    exact p
  · intro he
    exact False.elim (Bool.false_ne_true he)

lemma Has.div (h : Has a x) (k : Has b y) : Has (a/b) (x/y) := by
  rw [div_eq_mul_inv x y]
  exact h.mul k.inv

lemma n0 : Has 0 0 := by change Has (lit 0) _;simpa using has_lit 0
lemma n1 : Has 1 1 := by change Has (lit 1) _;simpa using has_lit 1
lemma n2 : Has 2 2 := by change Has (lit 2) _;simpa using has_lit 2
lemma n3 : Has 3 3 := by change Has (lit 3) _;simpa using has_lit 3
lemma n4 : Has 4 4 := by change Has (lit 4) _;simpa using has_lit 4
lemma n5 : Has 5 5 := by change Has (lit 5) _;simpa using has_lit 5
lemma n6 : Has 6 6 := by change Has (lit 6) _;simpa using has_lit 6
lemma n10 : Has 10 10 := by change Has (lit 10) _;simpa using has_lit 10
lemma n15 : Has 15 15 := by change Has (lit 15) _;simpa using has_lit 15

def endPts (l h d : ℤ) : B := ⟨l*(S/d), h*(S/d),true⟩
def ra := endPts 704804705259230243 704804705259230245 (10^18)
def rb := endPts 698799001243881671 698799001243881673 (10^17)
def si := endPts 64788507844796737 64788507844796738 (10^17)
def co := endPts 76173809483606053 76173809483606055 (10^17)
def phaseRange := endPts 8 9 100

open Seed
lemma ha : Has ra Seed.a := by
  intro _
  norm_num [ra,endPts,val,S]
  constructor <;>linarith [fineA.1,fineA.2]

lemma hb : Has rb Seed.b := by
  intro _
  norm_num [rb,endPts,val,S]
  constructor <;>linarith [fineB.1,fineB.2]

lemma hs : Has si (Real.sin Seed.a) := by
  intro _
  norm_num [si,endPts,val,S]
  constructor <;>linarith [sin_box.1,sin_box.2]

lemma hc : Has co (Real.cos Seed.a) := by
  intro _
  norm_num [co,endPts,val,S]
  constructor <;>linarith [cos_box.1,cos_box.2]

lemma hu {u : ℝ} (h : u ∈ parameter) : Has phaseRange u := by
  intro _
  norm_num [phaseRange,endPts,val,S]
  constructor <;>linarith [h.1,h.2]

end SingleWave.Box
