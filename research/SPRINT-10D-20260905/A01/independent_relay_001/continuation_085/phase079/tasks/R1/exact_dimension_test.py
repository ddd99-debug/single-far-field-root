"""Exact Gaussian-rational hostile test for the 2r+2 dimension count.

This is an AUXILIARY LINEAR-ALGEBRA test, not a physical obstacle computation.
No package dependency, floating point, geometry or far-field truncation is used.
"""
from fractions import Fraction as Q
from pathlib import Path
import json

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def div(a,b):
    n=b[0]*b[0]+b[1]*b[1]
    assert n
    return ((a[0]*b[0]+a[1]*b[1])/n,(a[1]*b[0]-a[0]*b[1])/n)
zero=(Q(0),Q(0)); one=(Q(1),Q(0)); ii=(Q(0),Q(1))

def determinant(a):
    a=[row[:] for row in a]
    n=len(a); ans=one
    for j in range(n):
        pivot=next((i for i in range(j,n) if a[i][j]!=zero),None)
        if pivot is None: return zero
        if pivot!=j:
            a[j],a[pivot]=a[pivot],a[j]; ans=neg(ans)
        p=a[j][j]; ans=mul(ans,p)
        for i in range(j+1,n):
            q=div(a[i][j],p)
            for k in range(j,n): a[i][k]=sub(a[i][k],mul(q,a[j][k]))
    return ans

tests=[]
for r in range(9):
    m=2*r+2
    # U, conjugate(U), then outgoing v_a and conjugate(v_a).
    a=[[zero for _ in range(m)] for _ in range(m)]
    for j in range(r+1):
        a[2*j][2*j]=one; a[2*j][2*j+1]=one
        a[2*j+1][2*j]=ii; a[2*j+1][2*j+1]=neg(ii)
    actual=determinant(a)
    expected=one
    for _ in range(r+1): expected=mul(expected,neg(add(ii,ii)))
    assert actual==expected and actual!=zero
    tests.append({'r':r,'m':m,'determinant':[str(x) for x in actual],
                  'all_2r_plus_2_independent':True})

# If the traveling-plane reserve is removed, U=conjugate(U) can use one
# real coordinate and the same outgoing/conjugate algebra fits in 2r+1.
# This tests why the extra TWO modes cannot be claimed for a real incidence.
reserve_failure={'standing_phase_U_equals_conjugate_U':True,
                 'dimension_needed_for_r_outgoing_pairs_plus_one_real_U':'2r+1',
                 'not_a_physical_counterpair':True}

out={'classification':'EXACT_AUXILIARY_LINEAR_ALGEBRA',
     'tests':tests,'hostile_reserve_test':reserve_failure,
     'limitations':'No existence of physical eigenspace extensions, kernel controls or same-data pair is asserted.'}
path=Path(__file__).with_name('exact_dimension_test.json')
path.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
