"""Exact algebraic diagnostics for R2. No scattering solve or numerical certificate."""
from fractions import Fraction as Q
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent

def add(a, b):
    out = dict(a)
    for p, c in b.items():
        out[p] = out.get(p, Q(0)) + c
    return {p: c for p, c in out.items() if c}

def scale(a, c):
    return {p: v*c for p, v in a.items() if v*c}

def mul(a, b):
    out = {}
    for p, c in a.items():
        for r, d in b.items():
            q = tuple(x+y for x,y in zip(p,r))
            out[q] = out.get(q,Q(0)) + c*d
    return {p:c for p,c in out.items() if c}

def derivative(a, axis):
    out = {}
    for p,c in a.items():
        if p[axis]:
            q=list(p); q[axis]-=1
            out[tuple(q)]=c*p[axis]
    return out

def laplace(a):
    out={}
    for axis in range(len(next(iter(a)))):
        out=add(out,derivative(derivative(a,axis),axis))
    return out

def power(a, n):
    out={(0,)*len(next(iter(a))):Q(1)}
    for _ in range(n): out=mul(out,a)
    return out

one={(0,):Q(1)}; s={(1,):Q(1)}
one_minus_s=add(one,scale(s,-1))
one_minus_s2=add(one,scale(power(s,2),-1))
left=add(one_minus_s,scale(power(one_minus_s2,2),-Q(11,20)))
square=power(add(s,{(0,):-Q(1,3)}),2)
positive=add({(0,):Q(47,135)},scale(mul(square,add(s,{(0,):Q(5,3)})),Q(11,20)))
right=mul(one_minus_s,positive)
assert left==right
assert Q(47,135)>0

X={(1,0):Q(1)}; Z={(0,1):Q(1)}
P2=add(power(X,2),scale(power(Z,2),-1))
P3=mul(X,P2)
P4=mul(mul(X,Z),P2)
assert laplace(P2)=={}
assert laplace(P3)=={(1,0):Q(4)}
assert laplace(P4)=={}
assert all(p[0]>0 for p in P4)
assert all(p[1]>0 for p in P4)
assert sum(P4.values())==0                    # X=Z
assert sum(c*((-1)**p[1]) for p,c in P4.items())==0  # Z=-X

# The rejected first ellipsoid exposes an open piece of the old common solid.
rho2=Q(21,10)**2
quartic=(rho2-4)**2-1
assert quartic<0
assert rho2/4>1
assert rho2/5<1

# Non-diagonal witnesses and retained upper/lower H points.
assert (Q(0)-4)**2-1==15                     # origin outside both originals
assert 9*Q(2)**2>1                          # old axial material outside A
assert 9*Q(1,2)**2>1                        # retained axial point outside A
assert (Q(15,4)**2-1)**2>Q(80,4)            # (0,0,1/2) in H, exact radical comparison
assert Q(80)<Q(81)                          # b<9
assert Q(35,9)-2==Q(17,9)>0                # B(1/3)>17/9
assert 2*2+1*1==1*1+2*2==5                 # exact Helmholtz mode frequency equality

checks={
    'containment_identity':True,
    'positive_lower_coefficient':'47/135',
    'quadratic_harmonic':True,
    'cubic_laplacian':'4 X',
    'quartic_harmonic':True,
    'quartic_three_plane_traces_zero':True,
    'rejected_trial_exposes_common_solid':{
        'point':['21/10','0','0'],
        'old_defining_value':str(quartic),
        'failed_ellipsoid_value':str(rho2/4-1),
        'repaired_ellipsoid_value':str(rho2/5-1)},
    'origin_difference_witness':True,
    'retained_axial_points':['(0,0,1/2)','(0,0,-1/2)'],
    'mode_frequency_integer_equality':'4+1=1+4=5',
    'scope':'Exact algebraic checks only; no numerical PDE, physical pair or full boundary-response certificate.'}
output=json.dumps(checks,indent=2,sort_keys=True)
(ROOT/'exact_test_output.json').write_text(output+'\n',encoding='utf-8')
print(output)
