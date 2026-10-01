"""Exact rational algebra checks only; no physical scattering computation."""
from fractions import Fraction as F
from pathlib import Path
import json

def add(z,w): return (z[0]+w[0],z[1]+w[1])
def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def conj(z): return (z[0],-z[1])
def sc(a,z): return (a*z[0],a*z[1])

ex=(F(3,5),F(4,5)); ey=(F(5,13),F(12,13))
phase=mul(conj(ex),ey)
ct,st=phase
b=F(7,3); ax=F(2,9); ay=F(11,8)
lr=F(13,7); li=F(5,12); gram=2*b*li
lam=(lr,li)
cases=[]
for sig in (1,-1):
    bx=sig*b*(1-ax); by=sig*b*(1-ay)
    termx=mul(mul((0,bx),phase),lam)
    termy=mul(mul((0,by),conj(phase)),lam)
    full=gram*ct+sig*(termx[0]+termy[0])
    rewritten=(ax+ay)*gram*ct/2+b*(ax-ay)*st*lr
    assert full==rewritten
    row_at_zero=b*ay*(ct*li-st*lr)
    zero_formula=ay*gram*ct/2-b*ay*st*lr
    assert row_at_zero==zero_formula
    cases.append({'sigma':sig,'full':str(full),'rewritten':str(rewritten),'zero_row':str(row_at_zero)})

# Degenerate real quadratic forms: a zero diagonal and nonzero cross term
# always have a negative finite direction. These are algebra tests, not
# hypothetical physical matrices or a physical stationary construction.
degenerate=[]
for diagonal in (F(0),F(2),F(5,3)):
    cross=F(4,7)
    t=F(1)
    s=(diagonal+1)/(2*cross)
    value=diagonal*t*t-2*cross*s*t
    assert value==-1
    degenerate.append({'other_diagonal':str(diagonal),'s':str(s),'t':str(t),'value':str(value)})

result={'scope':'Exact rational scalar kernel/sign and zero-diagonal algebra only. No numerical scattering, no physical candidate, no general analytic proof certificate.', 'kernel_cases':cases,'zero_diagonal_cases':degenerate,'status':'PASS'}
Path(__file__).with_name('SYMBOLIC_CHECK.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
