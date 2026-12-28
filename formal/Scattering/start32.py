"""Emit the proof steps for SFF/Start32.lean. Lean checks every bound."""
from fractions import Fraction as Q
from pathlib import Path
import sys

def lower(v, n=16):
    return Q(v*10**n//1, 10**n)
def upper(v):
    return -lower(-v)
def num(x):
    s = int(abs(x)*10**17)
    assert Q(s,10**17) == abs(x)
    z = (f"{s//10**17}.{s%10**17:017d}").rstrip('0').rstrip('.')
    return f"(-{z})" if x<0 else z

cos = Q("0.76173809483606053"),Q("0.76173809483606055")
sin = Q("0.64788507844796737"),Q("0.64788507844796738")

def proof(x,lo,hi):
    u,v=lower(lo**2),upper(hi**2)
    A,B=cos
    C,D=lower(A+lo*sin[0]),upper(B+hi*sin[1])
    statements=[]
    for n in range(31):
        l,r=lower(C-max(B*u,B*v)/((2*n+1)*(2*n+3))),upper(D-min(A*u,A*v)/((2*n+1)*(2*n+3)))
        statements.append(f"  have h{n+2} := enclose {x}_pos z {n} h{n} h{n+1} {num(l)} {num(r)}\n    (by norm_num [den]) (by norm_num [den])")
        A,B,C,D=C,D,l,r
    a,b=lower(cos[0]+lo*sin[0]),upper(cos[1]+hi*sin[1])
    mid=''.join(t+'\n' for t in statements)
    box='1 ≤ ir a n ∧ ir a n ≤ 1.3' if x=='a' else '(if n ≤ 2 then 5 else 1) ≤ |ir b n| ∧ |ir b n| ≤ 25'
    cases=[]
    for i in range(1,33):
        if x=='a':
            cases.append(f"  · exact ⟨(le_trans (by norm_num) h{i}.1),(le_trans h{i}.2 (by norm_num))⟩")
        else:
            sign="neg" if i in [2,3,4] else "pos"
            cases.append(f"  · rw [abs_of_{sign} (by linarith only [h{i}.1,h{i}.2] : "+(f"ir b {i} < 0" if sign=="neg" else f"0 < ir b {i}")+f")]\n    norm_num\n    constructor <;> linarith only [h{i}.1,h{i}.2]")
    proofcases="\n".join(cases)
    return f"""
set_option maxHeartbeats 6000000 in
theorem table_{x} : Initial {x} ∧ ∀ n : ℕ, 1 ≤ n → n ≤ 32 → {box} := by
  have w : {lo.numerator} / {lo.denominator} ≤ {x} ∧ {x} ≤ {hi.numerator} / {hi.denominator} := by
    constructor <;> linarith [fine{x.upper()}.1,fine{x.upper()}.2]
  have z : {num(u)} ≤ {x}^2 ∧ {x}^2 ≤ {num(v)} := by
    constructor <;> nlinarith [w.1,w.2]
  have e : cos {x} = cos a ∧ sin {x} = sin a := by {('exact ⟨rfl,rfl⟩' if x=='a' else 'simp [b]')}
  have h0 : {num(cos[0])} ≤ ir {x} 0 ∧ ir {x} 0 ≤ {num(cos[1])} := by
    rw [ir_zero,e.1]
    exact cos_box
  have h1 : {num(a)} ≤ ir {x} 1 ∧ ir {x} 1 ≤ {num(b)} := by
    rw [ir_one {x}_pos,e.1,e.2]
    have p := mul_le_mul w.1 sin_box.1 (by norm_num) {x}_pos.le
    have q := mul_le_mul w.2 sin_box.2 (by linarith [sin_box.1]) (by norm_num)
    constructor <;> linarith [cos_box.1,cos_box.2]
{mid}  constructor
  · refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith only [h31.1,h31.2,h32.1,h32.2]
  intro n hn he
  interval_cases n
{proofcases}

theorem start_{x} : Initial {x} := table_{x}.1
"""

content="""import SFF.Irregular
/-! Rational enclosures from the actual trigonometric initial values.
    Check with python3 start32.py. No computed interval is a premise. -/
noncomputable section
open Real
namespace SingleWave.Seed

structure Initial (x : ℝ) : Prop where
  pos : 0 < ir x 31
  low : 1 ≤ ir x 32
  high : ir x 32 ≤ 2
  lower : 0.97 * ir x 31 ≤ ir x 32
  upper : ir x 32 ≤ ir x 31
"""
content+=proof("a",Q("0.704804705259230243"),Q("0.704804705259230245"))
content+=proof("b",Q("6.98799001243881671"),Q("6.98799001243881673"))
content+="\nend SingleWave.Seed\n"
path=Path(__file__).resolve().parent / "SFF" / "Start32.lean"
if sys.argv[1:]==["--write"]:
    path.write_bytes(content.encode())
else:
    assert content==path.read_text(encoding="utf-8")
    print("All 62 propagation steps agree with Start32.lean")
