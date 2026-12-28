import SFF.RatioTable
open Set
namespace SingleWave.Box

open Seed

def er := useTable reTab realPart
def ei := useTable imTab imagPart
lemma rel (n) : Has (er n) (ratio n).re ∧ Has (ei n) (ratio n).im := by
  rw [er,ei,use_eq reTab_cert,use_eq imTab_cert]
  exact fast_ok n

def w3 (l : B) := 5*(l+1)*(l+2)*(l+3)/(2*(2*l+1)*(2*l+3)*(2*l+5))
def w1 (l : B) := 3*l*(l+1)*(l+2)/(2*(2*l-1)*(2*l+1)*(2*l+5))
def s1 (l : B) := 3*(l-1)*l*(l+1)/(2*(2*l-3)*(2*l+1)*(2*l+3))
def s3 (l : B) := 5*l*(l-1)*(l-2)/(2*(2*l-3)*(2*l-1)*(2*l+1))
lemma four_bounds (n : ℕ) : Has (w3 (lit n)) (up3 n) ∧ Has (w1 (lit n)) (up1 n) ∧
    Has (s1 (lit n)) (dn1 n) ∧ Has (s3 (lit n)) (dn3 n) := by
  have l := has_lit n
  have d := n2.mul l
  exact ⟨(((n5.mul (l.add n1)).mul (l.add n2)).mul (l.add n3)).div
      (((n2.mul (d.add n1)).mul (d.add n3)).mul (d.add n5)),
    (((n3.mul l).mul (l.add n1)).mul (l.add n2)).div
      (((n2.mul (d.sub n1)).mul (d.add n1)).mul (d.add n5)),
    (((n3.mul (l.sub n1)).mul l).mul (l.add n1)).div
      (((n2.mul (d.sub n3)).mul (d.add n1)).mul (d.add n3)),
    (((n5.mul l).mul (l.sub n1)).mul (l.sub n2)).div
      (((n2.mul (d.sub n3)).mul (d.sub n1)).mul (d.add n1))⟩

abbrev V := ℕ → B
def good (v : V) (h : Seq) := ∀ n, Has (v n) (h n)
def band (v : V) (r : ℕ) :=
  (if 3 ≤ r then w3 (lit (r-3))*v (r-3) else 0) +
  (if 1 ≤ r then w1 (lit (r-1))*v (r-1) else 0) +
  s1 (lit (r+1))*v (r+1) + s3 (lit (r+3))*v (r+3)
def vr (v : V) (r) := er r * v r
def vi (v : V) (r) := ei r * v r
variable {v : V} {h : Seq}

lemma good.band' (g : good v h) : good (band v) (M h) := by
  intro n
  unfold band M
  refine ((Has.add ?_ ?_).add ((four_bounds _).2.2.1.mul (g _))).add
    ((four_bounds _).2.2.2.mul (g _))
  · split
    · exact (four_bounds _).1.mul (g _)
    · exact n0
  · split
    · exact (four_bounds _).2.1.mul (g _)
    · exact n0

lemma good.vr' (g : good v h) : good (vr v) (Er h) := fun n => (rel n).1.mul (g n)
lemma good.vi' (g : good v h) : good (vi v) (Ei h) := fun n => (rel n).2.mul (g n)

def block (u : B) (v : V) (i) :=
  al*vi v i +
  (1/10)*(al*vr (band v) i-be*band (vr v) i)+
  u*(al*vi (band v) i+be*band (vi v) i)+
  (u*u+(1/10)*(1/10))*be*band (vi (band v)) i

lemma block_sound {U : B} {u : ℝ} (hU : Has U u) (g : good v h) (i) :
    Has (block U v i) (wallRow u h i) := by
  rw [wallRow,sq,sq]
  have t := n1.div n10
  exact (((hal.mul (g.vi' i)).add (t.mul ((hal.mul (g.band'.vr' i)).sub
      (hbe.mul (g.vr'.band' i))))).add (hU.mul ((hal.mul (g.band'.vi' i)).add
      (hbe.mul (g.vi'.band' i))))).add
      ((((hU.mul hU).add (t.mul t)).mul hbe).mul (g.band'.vi'.band' i))

def unit (k : ℕ) (i : ℕ) : B := if i = k then 1 else 0
lemma unit_good (k) : good (unit k) (delta k) := by
  intro i
  unfold unit delta
  split
  · exact n1
  · exact n0

def component (n k : ℕ) := block phaseRange (unit k) (n+3) / block 0 (unit n) (n+3)

theorem component_sound {u : ℝ} (h : u ∈ parameter) (n : Fin 32) (k : Fin 41) :
    Has (component n.val k.val) (entry u n k) := by
  have e : pad (Pi.single k 1) = delta k.val := by
    funext t
    by_cases ht : t < 41
    · simp [pad,ht,delta,Pi.single_apply,Fin.ext_iff]
    · simp [pad,ht,delta,show t ≠ k.val by omega]
  rw [entry,upper,e,divisor,if_pos n.isLt]
  exact (block_sound (hu h) (unit_good k.val) _).div (block_sound n0 (unit_good n.val) _)

end SingleWave.Box
