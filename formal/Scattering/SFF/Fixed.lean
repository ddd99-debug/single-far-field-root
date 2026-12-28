import SFF.HeadSums
open Set
namespace SingleWave.Box

/- Arithmetic in this namespace is evaluated by the kernel. A division
   interval containing zero sets the validity flag to false. -/
def S : ℤ := 10^72
noncomputable def val (z : ℤ) := (z:ℝ)/(S:ℝ)
structure B where
  lo : ℤ
  hi : ℤ
  ok : Bool := true

def lit (n : ℕ) : B := ⟨n*S,n*S,true⟩
instance (n : ℕ) : OfNat B n := ⟨lit n⟩
instance : Neg B := ⟨fun a => ⟨-a.hi,-a.lo,a.ok⟩⟩
instance : Add B := ⟨fun a b => ⟨a.lo+b.lo,a.hi+b.hi,a.ok && b.ok⟩⟩
instance : Sub B := ⟨fun a b => a + -b⟩

def inf4 (a b c d : ℤ) := min (min a b) (min c d)
def sup4 (a b c d : ℤ) := max (max a b) (max c d)
def times (a b : B) : B :=
  let x := a.lo*b.lo
  let y := a.lo*b.hi
  let z := a.hi*b.lo
  let t := a.hi*b.hi
  ⟨inf4 x y z t / S,-((-sup4 x y z t) / S),a.ok && b.ok⟩
instance : Mul B := ⟨times⟩

def posInv (a : B) : B := ⟨S*S/a.hi,-((- (S*S))/a.lo),a.ok⟩
def recip (a : B) : B :=
  if 0 < a.lo then posInv a else if a.hi < 0 then -posInv (-a) else ⟨0,0,false⟩
instance : Div B := ⟨fun a b => a * recip b⟩

def power (a : B) : ℕ → B
  | 0 => 1
  | n+1 => power a n * a

def Has (a : B) (x : ℝ) : Prop := a.ok = true → val a.lo ≤ x ∧ x ≤ val a.hi

lemma sp : (0:ℝ) < S := by norm_num [S]
lemma ip : 0 < S := by norm_num [S]

lemma down (a : ℤ) {b : ℤ} (h : 0 < b) : ((a/b:ℤ):ℝ) ≤ (a:ℝ)/(b:ℝ) := by
  rw [le_div_iff₀ (by exact_mod_cast h : (0:ℝ) < b)]
  exact_mod_cast Int.ediv_mul_le a h.ne'

lemma up (a : ℤ) {b : ℤ} (h : 0 < b) : (a:ℝ)/(b:ℝ) ≤ ((-((-a)/b):ℤ):ℝ) := by
  have e := down (-a) h
  rw [Int.cast_neg,neg_div] at e
  rw [Int.cast_neg]
  linarith

lemma has_lit (n : ℕ) : Has (lit n) n := by
  intro _
  change val (n*S) ≤ (n:ℝ) ∧ (n:ℝ) ≤ val (n*S)
  have e : val (n*S) = n := by
    rw [val,Int.cast_mul,Int.cast_natCast,mul_div_cancel_right₀ _ sp.ne']
  simp [e]

variable {a b : B} {x y : ℝ}
lemma Has.neg (h : Has a x) : Has (-a) (-x) := by
  intro e
  obtain ⟨l,r⟩ := h e
  change val (-a.hi) ≤ -x ∧ -x ≤ val (-a.lo)
  simp [val,neg_div] at *
  exact ⟨r,l⟩

lemma Has.add (h : Has a x) (k : Has b y) : Has (a+b) (x+y) := by
  intro e
  obtain ⟨ea,eb⟩ := Bool.and_eq_true_iff.mp (show (a.ok && b.ok) = true from e)
  obtain ⟨p,r⟩ := h ea
  obtain ⟨t,s⟩ := k eb
  change val (a.lo+b.lo) ≤ _ ∧ _ ≤ val (a.hi+b.hi)
  simp only [val,Int.cast_add,add_div]
  exact ⟨add_le_add p t,add_le_add r s⟩

lemma Has.sub (h : Has a x) (k : Has b y) : Has (a-b) (x-y) := by
  rw [sub_eq_add_neg x]
  exact h.add k.neg

lemma corners {l u p q x y : ℝ} (h : l ≤ x ∧ x ≤ u) (k : p ≤ y ∧ y ≤ q) :
    min (min (l*p) (l*q)) (min (u*p) (u*q)) ≤ x*y ∧
    x*y ≤ max (max (l*p) (l*q)) (max (u*p) (u*q)) := by
  have e (v : ℝ) : min (v*p) (v*q) ≤ v*y ∧ v*y ≤ max (v*p) (v*q) := by
    rcases le_total 0 v with hv|hv
    · exact ⟨min_le_of_left_le (mul_le_mul_of_nonneg_left k.1 hv),
        le_max_of_le_right (mul_le_mul_of_nonneg_left k.2 hv)⟩
    · exact ⟨min_le_of_right_le (mul_le_mul_of_nonpos_left k.2 hv),
        le_max_of_le_left (mul_le_mul_of_nonpos_left k.1 hv)⟩
  rcases le_total 0 y with hy|hy
  · exact ⟨min_le_of_left_le ((e l).1.trans (mul_le_mul_of_nonneg_right h.1 hy)),
      le_max_of_le_right ((mul_le_mul_of_nonneg_right h.2 hy).trans (e u).2)⟩
  · exact ⟨min_le_of_right_le ((e u).1.trans (mul_le_mul_of_nonpos_right h.2 hy)),
      le_max_of_le_left ((mul_le_mul_of_nonpos_right h.1 hy).trans (e l).2)⟩

lemma Has.scaled (h : Has a x) (e : a.ok = true) :
    (a.lo:ℝ) ≤ x*S ∧ x*S ≤ a.hi := ⟨(div_le_iff₀ sp).mp (h e).1,(le_div_iff₀ sp).mp (h e).2⟩

lemma Has.mul (h : Has a x) (k : Has b y) : Has (a*b) (x*y) := by
  intro e
  obtain ⟨ea,eb⟩ := Bool.and_eq_true_iff.mp (show (a.ok && b.ok) = true from e)
  have g := corners (h.scaled ea) (k.scaled eb)
  let l := inf4 (a.lo*b.lo) (a.lo*b.hi) (a.hi*b.lo) (a.hi*b.hi)
  let u := sup4 (a.lo*b.lo) (a.lo*b.hi) (a.hi*b.lo) (a.hi*b.hi)
  have z : (l:ℝ) ≤ x*S*(y*S) ∧ x*S*(y*S) ≤ u := by
    simpa only [l,u,inf4,sup4,Int.cast_min,Int.cast_max,Int.cast_mul] using g
  change val (l/S) ≤ x*y ∧ x*y ≤ val (-(-u/S))
  rw [val,val,div_le_iff₀ sp,le_div_iff₀ sp]
  constructor
  · apply (down l ip).trans
    rw [div_le_iff₀ sp]
    linarith only [z.1]
  · apply le_trans _ (up u ip)
    rw [le_div_iff₀ sp]
    linarith only [z.2]

lemma Has.power (h : Has a x) (n : ℕ) : Has (power a n) (x^n) := by
  induction n with
  | zero => rw [pow_zero]; exact (show Has (lit 1) (1:ℝ) by simpa using has_lit 1)
  | succ n ih => rw [pow_succ];exact ih.mul h

end SingleWave.Box
