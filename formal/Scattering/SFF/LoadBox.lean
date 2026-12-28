import SFF.JTable
open Set
namespace SingleWave.Box

open Seed

def ja := useTable jaBox (js ra)
def jb := useTable jbBox (js rb)
def fre (i : ℕ) := (2*lit i+1) * (jb i-er i*ja i)
def fim (i : ℕ) := (2*lit i+1) * (-ei i*ja i)

def spin (i : ℕ) : B × B :=
  let x := fre i
  let y := fim i
  if i%4 = 0 then (x,y) else if i%4 = 1 then (-y,x) else if i%4 = 2 then (-x,-y) else (y,-x)

lemma spin_ok (i) : Has (spin i).1 (mismatchLoad i).re ∧ Has (spin i).2 (mismatchLoad i).im := by
  have a : Has (ja i) (sphJ i Seed.a) := by
    rw [ja,use_eq jaBox_eq]
    exact js_ok ha a_pos inner_region.small i
  have b : Has (jb i) (sphJ i Seed.b) := by
    rw [jb,use_eq jbBox_eq]
    exact js_ok hb b_pos outer_region.small i
  let z : ℂ := (2*i+1 : ℂ) * mismatch i
  have nr := (n2.mul (has_lit i)).add n1
  have l : Has (fre i) z.re := by
    simp [z,mismatch,Complex.mul_re,Complex.mul_im]
    exact nr.mul (b.sub ((rel i).1.mul a))
  have r : Has (fim i) z.im := by
    simp [z,mismatch,Complex.mul_re,Complex.mul_im]
    simpa [fim,neg_mul] using nr.mul ((rel i).2.neg.mul a)
  have eq : mismatchLoad i = Complex.I^(i%4)*z := by
    rw [mismatchLoad,←Complex.I_pow_eq_pow_mod];unfold z;ring
  rw [eq,spin]
  rcases (show i%4=0 ∨ i%4=1 ∨ i%4=2 ∨ i%4=3 by omega) with h|h|h|h
  · simpa [h] using And.intro l r
  · simpa [h,Complex.mul_re,Complex.mul_im] using And.intro r.neg l
  · simpa [h,Complex.I_sq] using And.intro l.neg r.neg
  · simpa [h,Complex.I_pow_three,Complex.mul_re,Complex.mul_im] using And.intro r l.neg

noncomputable def column : Bool → ℂ := fun ph => if ph then -Complex.I else 1
lemma column_norm (ph) : ‖column ph‖ = 1 := by cases ph <;>simp [column]

def xcol (ph : Bool) (i) := if ph then (spin i).2 else (spin i).1
def ycol (ph : Bool) (i) := if ph then -(spin i).1 else (spin i).2

lemma column_ok (ph) :
    good (xcol ph) (fun i => (column ph*mismatchLoad i).re) ∧
    good (ycol ph) (fun i => (column ph*mismatchLoad i).im) := by
  constructor <;> intro i <;> cases ph
  · simpa [column,xcol] using (spin_ok i).1
  · simpa [column,xcol,Complex.mul_re] using (spin_ok i).2
  · simpa [column,ycol] using (spin_ok i).2
  · simpa [column,ycol,Complex.mul_im] using (spin_ok i).1.neg

def force (u : B) (ph : Bool) (i : ℕ) :=
  -(ra*ra)*(al*ycol ph i+u*be*band (ycol ph) i-(1/10)*be*band (xcol ph) i)

theorem force_ok {U : B} {u : ℝ} (g : Has U u) (ph) (i) :
    Has (force U ph i) (rhs u (column ph) i) := by
  have h := column_ok ph
  rw [rhs,forcingRow,gamma,inv_neg,inv_inv,sq]
  exact (ha.mul ha).neg.mul (((hal.mul (h.2 i)).add
    ((g.mul hbe).mul (h.2.band' i))).sub (((n1.div n10).mul hbe).mul (h.1.band' i)))

end SingleWave.Box
