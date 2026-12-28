import SFF.LoadBox
import SFF.RadiiTable
open Set
namespace SingleWave.Box

def envelope (d : ℤ) (x : B) := x.ok && decide (-d ≤ x.lo ∧ x.hi ≤ d)
def bracket (a b : ℤ) (x : B) := x.ok && decide (a*S ≤ x.lo ∧ x.hi ≤ b*S)
def pointVal (v : IntSeq) (k : ℕ) := if k < 32 then v k else 0
def trial (v : IntSeq) (k : ℕ) : B := ⟨pointVal v k,pointVal v k,true⟩
def cover (v : IntSeq) (k : ℕ) : B :=
  if k < 41 then ⟨pointVal v k - radii k,pointVal v k + radii k,true⟩ else ⟨0,0,false⟩
def baseRow (k : ℕ) := block 0 (unit k) (k+3)
def rowTest (U : B) (ph : Bool) (v : IntSeq) (i : ℕ) :=
  let y := force U ph (i+3)
  let d := baseRow i
  envelope (10^21*S) (y/d) &&
    envelope (noise i) ((y-block U (trial v) (i+3))/d)
def colTest (U : B) (ph : Bool) (v : IntSeq) (i : ℕ) := block U (cover v) i - force U ph i

def lower := endPts 8 8 100
def upperU := endPts 9 9 100
abbrev Tests (U : B) (ph : Bool) (v : IntSeq) (a b c d : ℤ) :=
  all (rowTest U ph v) 32 = true ∧
  bracket a b (colTest U ph v 1) = true ∧ bracket c d (colTest U ph v 2) = true
end SingleWave.Box
