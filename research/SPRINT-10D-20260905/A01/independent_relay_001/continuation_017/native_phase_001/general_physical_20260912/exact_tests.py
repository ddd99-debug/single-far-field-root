"""Exact auxiliary counterattacks. Python standard library only.

These tests are not a physical obstacle counterpair or a numerical certificate.
All matrix and spectral arithmetic uses fractions.Fraction.
"""
from fractions import Fraction as Q
import json
from pathlib import Path

def mat(rows):
    return [[Q(x) for x in row] for row in rows]

def transpose(a):
    return [list(row) for row in zip(*a)]

def mul(a,b):
    return [[sum((a[i][t]*b[t][j] for t in range(len(b))),Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]

def sub(a,b):
    return [[x-y for x,y in zip(ar,br)] for ar,br in zip(a,b)]

I=mat([[1,0,0],[0,1,0],[0,0,1]])
S1=mat([[0,1,0],[1,0,0],[0,0,1]])
S2=mat([[0,1,0],[1,0,0],[0,0,-1]])
checks={}
for name,S in [('S1',S1),('S2',S2)]:
    assert transpose(S)==S
    assert mul(transpose(S),S)==I
    H=[[x/2 for x in row] for row in sub(I,S)]
    assert transpose(H)==H
    assert mul(H,H)==H
    # F=iH=(S-I)/(2i). Thus F-F*=2iH=2iF*F exactly.
    checks[name]={'symmetric':True,'unitary':True,
                  'F_equals_iH_optical_identity':True,
                  'H':[[str(x) for x in row] for row in H]}
assert [r[0] for r in S1]==[r[0] for r in S2]
assert [r[1] for r in S1]==[r[1] for r in S2]
assert S1!=S2
checks['shared_columns']=[1,2]
checks['matrices_distinct']=True

# Smooth ball B_R with R=2*pi/k: radial Dirichlet modes
# phi_n(r)=sin(n*pi*r/R)/r have lambda_n/k^2=n^2/4.
# Their common squared norm is 2*pi*R. The compact source energy
# k^2||phi||^2-||grad(phi)||^2 has both signs in the same ball.
spectral=[]
for n in [1,2,3]:
    lam=Q(n*n,4)
    energy=1-lam
    spectral.append({'n':n,'lambda_over_k_squared':str(lam),
                     'energy_over_k_squared_norm_squared':str(energy)})
assert Q(1)-Q(1,4)>0
assert Q(1)-Q(4,4)==0
assert Q(1)-Q(9,4)<0

# Exact local crossing plane-wave frequencies after setting a=k/sqrt(3).
# Every sign choice has |xi|^2/k^2=(1+1+1)/3=1.
freqs=[(sx,sy,1) for sx in [-1,1] for sy in [-1,1]]
assert all(sum(Q(t*t,3) for t in xi)==1 for xi in freqs)

result={'arithmetic':'exact rational; no floating-point residuals',
        'scope':'auxiliary hostile tests only; original UNRESOLVED',
        'unitary_reciprocity':checks,'smooth_ball_energy':spectral,
        'crossing_frequency_squared_over_k_squared':'1 for all four modes'}
out=Path(__file__).with_name('exact_tests_output.json')
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
