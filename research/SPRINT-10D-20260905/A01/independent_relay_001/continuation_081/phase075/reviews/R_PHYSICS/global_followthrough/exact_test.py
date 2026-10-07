"""Exact operator/geometry hostile tests; no scattering truncation or numerical pair."""
from fractions import Fraction as Q
from pathlib import Path
import json

def clean(p): return {m:c for m,c in p.items() if c}
def add(p,q,scale=Q(1)):
    r=dict(p)
    for m,c in q.items(): r[m]=r.get(m,Q(0))+scale*c
    return clean(r)
def diff(p,j):
    r={}
    for m,c in p.items():
        if m[j]:
            n=list(m);n[j]-=1;r[tuple(n)]=c*m[j]
    return r
def times_x(p,j):
    r={}
    for m,c in p.items(): n=list(m);n[j]+=1;r[tuple(n)]=c
    return r
def lap(p):
    r={}
    for j in range(3): r=add(r,diff(diff(p,j),j))
    return r
def flow(p,A,b):
    r={}
    for j in range(3):
        dj=diff(p,j);r=add(r,dj,Q(b[j]))
        for i in range(3):r=add(r,times_x(dj,i),Q(A[j][i]))
    return r
cases={
 'dilation':([[1,0,0],[0,1,0],[0,0,1]],[0,0,0]),
 'transverse_dilation_Lp_zero':([[1,0,0],[0,1,0],[0,0,0]],[0,0,0]),
 'shear':([[0,1,0],[0,0,0],[0,0,0]],[0,0,0]),
 'rotation':([[0,-2,0],[2,0,0],[0,0,0]],[3,4,0]),
 'screw':([[0,-2,0],[2,0,0],[0,0,0]],[3,4,5]),
 'transverse_translation_Lp_zero':([[0,0,0],[0,0,0],[0,0,0]],[1,0,0])}
counts={}
for name,(A,b) in cases.items():
    count=0
    for x in range(7):
      for y in range(7-x):
       for z in range(7-x-y):
        p={(x,y,z):Q(1)}
        lhs=add(lap(flow(p,A,b)),flow(lap(p),A,b),Q(-1))
        rhs={}
        for i in range(3):
         for j in range(3):rhs=add(rhs,diff(diff(p,i),j),Q(2*A[j][i]))
        assert lhs==rhs
        if name=='dilation':assert lhs=={m:2*c for m,c in lap(p).items()}
        count+=1
    counts[name]=count
theta=[Q(3,5),Q(0),Q(4,5)]
assert sum(x*x for x in theta)==1
q=theta[0]**2+theta[1]**2
assert q==Q(9,25) and theta[2]==Q(4,5)
o=[Q(-2),Q(3,2),Q(0)]
A=cases['screw'][0]
Ao=[sum(Q(A[j][i])*o[i] for i in range(3)) for j in range(3)]
assert Ao==[Q(-3),Q(-4),Q(0)]
out={'scope':'Exact polynomial commutators and rational affine-flow geometry only; no numerical scattering claim.',
 'commutator_formula':'[Delta+k^2,L]=2 sum A_ji partial_i partial_j',
 'monomials_checked_by_case':counts,
 'actual_Helmholtz_dilation_consequence':'For actual U, (Delta+k^2)(E U)=-2 k^2 U, nonzero as a function.',
 'Lp_zero_nonKilling_test':{'A':'diag(1,1,0)','d':'e3','theta':[str(x) for x in theta],'radial_q':str(q),'plane_radial_frequency_mu':str(theta[2]),'frequency_difference':str(1-theta[2])},
 'screw_center':{'omega':'(0,0,2)','b':'(3,4,5)','o':[str(x) for x in o],'Ao':[str(x) for x in Ao],'pitch_speed':'5'},
 'outcome':'Homogeneous-Helmholtz commutation fails for dilation; Lp=0 does not suffice for non-Killing flows.'}
Path(__file__).with_name('exact_test.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps(out,indent=2))
