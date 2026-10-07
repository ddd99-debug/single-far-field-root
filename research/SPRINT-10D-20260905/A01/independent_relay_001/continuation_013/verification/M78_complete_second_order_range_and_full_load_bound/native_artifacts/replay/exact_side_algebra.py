"""Exact rational side angular identity and tridiagonal reduction checks.
The all-degree proofs are in CORE_PROOF.md; finite tests are adversarial checks.
"""
from flint import fmpq, fmpq_poly
from pathlib import Path
import json
x=fmpq_poly([0,1]); ss=fmpq_poly([1,0,-1])
P=[fmpq_poly([1]),x]
for l in range(1,150):
    P.append(((2*l+1)*x*P[l]-l*P[l-1])*fmpq(1,l+1))
for l in range(3,151):
    lhs=ss*P[l].derivative().derivative().derivative()
    rhs=-(l-1)*(l-2)*P[l].derivative()
    for j in range(1,l,2) if l%2 else range(2,l,2):
        rhs+=4*(2*j+1)*P[j].derivative()
    assert lhs==rhs
# Test the residual-difference formula over exact rational arbitrary data.
# Since the formula is polynomial-linear in tau,bar_tau,S,R, independent
# rational tau and bar_tau make this a stronger algebraic normalization check.
S={j:fmpq(2*j+1,j*j+3) for j in range(3,23)}
ta={j:fmpq(j+1,j+3) for j in range(1,25)}
tb={j:fmpq(j-2,2*j+5) for j in range(1,25)}
rr={j:fmpq(j-4,3*j+7) for j in range(1,25)}
def s(j): return S.get(j,fmpq(0))
def d(j): return fmpq((j-1)*(j-2),4*(2*j+1))
def Y(j): return s(j)-s(j+2)
def residual(j):
    return sum(((ta[l]-tb[j])*Y(l) for l in range(j+2,23,2)),fmpq(0))-d(j)*(ta[j]-tb[j])*Y(j)-rr[j]
for j in range(3,23):
    e=ta[j]-tb[j-2]
    dd=ta[j]-tb[j]; prev=ta[j-2]-tb[j-2]
    hs=(e+d(j)*dd+d(j-2)*prev)*s(j)-d(j-2)*prev*s(j-2)-(1+d(j))*dd*s(j+2)
    assert residual(j-2)-residual(j)==hs-(rr[j-2]-rr[j])
result={'angular_identity_degrees':[3,150],'angular_checks':148,'residual_difference_checks':20,
        'arithmetic':'exact rational fmpq polynomial and scalar arithmetic','passed':True,
        'scope':'Finite normalization checks; all-index induction and infinite estimates are written separately.'}
dest=Path(__file__).resolve().parent/'EXACT_SIDE_ALGEBRA.json'
if dest.exists(): raise FileExistsError(dest)
dest.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))

