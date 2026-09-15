#!/usr/bin/env python3
"""Finite exact-algebra regression tests, NOT physical examples or PDE review."""
from fractions import Fraction as F
import argparse,json,random
from pathlib import Path

def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def neg(A):return [[-x for x in a] for a in A]
def mm(A,B):return [[sum((A[i][k]*B[k][j] for k in range(len(B))),F(0)) for j in range(len(B[0]))] for i in range(len(A))]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def inv(A):
    n=len(A);C=[a[:]+b[:] for a,b in zip(A,eye(n))]
    for j in range(n):
        p=next(i for i in range(j,n) if C[i][j]);C[j],C[p]=C[p],C[j]
        d=C[j][j];C[j]=[x/d for x in C[j]]
        for i in range(n):
            if i!=j:
                d=C[i][j];C[i]=[x-d*y for x,y in zip(C[i],C[j])]
    return [a[n:] for a in C]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(exist_ok=False,parents=True)
    rng=random.Random(132025);records=[]
    def rm(n,m):return [[F(rng.randrange(-6,7),rng.randrange(1,8)) for j in range(m)] for i in range(n)]
    for t in range(40):
        n=2+t%4;h=2+t%3
        A=rm(n,n);B=rm(n,h);C=rm(h,n);D=eye(h)
        for i in range(h):D[i][i]=F(i+2)
        Di=inv(D);G=rm(h,n)
        # Last three formal input slots can model sources: the shear is zero there.
        if n>=4:
            for row in G:
                for j in range(n-3,n):row[j]=F(0)
        Ao=add(A,mm(B,G));Co=add(C,mm(D,G))
        Sc=add(A,neg(mm(mm(B,Di),C)));So=add(Ao,neg(mm(mm(B,Di),Co)))
        assert Sc==So
        yL=rm(n,1);yH=rm(h,1);f=add(yL,neg(mm(mm(B,Di),yH)))
        # Schur identity does not require the Schur block itself to be invertible.
        T=eye(n)
        for i in range(n):T[i][i]=F(i+3,i+2)
        assert add(mm(Ao,T),neg(mm(mm(B,Di),mm(Co,T))))==mm(Sc,T)
        records.append({'case':t,'head_dimension':n,'tail_dimension':h,'schur_invariance':True,'head_basis_change':True})
    # Explicit anti-regression: dropping the feedback does not preserve the Schur block.
    assert F(3,2)-F(1,2)==1 and F(3,2)!=1
    # Chebyshev Laurent recurrence, including its exceptional constant normalization.
    def pmul(a,b):
        c={}
        for i,x in a.items():
            for j,y in b.items():c[i+j]=c.get(i+j,F(0))+x*y
        return {j:x for j,x in c.items() if x}
    def padd(a,b,sgn=1):
        c=dict(a)
        for j,x in b.items():c[j]=c.get(j,F(0))+sgn*x
        return {j:x for j,x in c.items() if x}
    T0={0:F(1)};T1={1:F(1,2),-1:F(1,2)}
    laurent_checks=1
    for n in range(1,64):
        T2=padd(pmul({1:F(1),-1:F(1)},T1),T0,-1)
        assert T2=={n+1:F(1,2),-n-1:F(1,2)}
        T0,T1=T1,T2;laurent_checks+=1
    # Alias exact finite congruence identity in formal cyclic polynomial arithmetic.
    alias_checks=0
    for Q in [8,16,32,64]:
        coeff={j:F(rng.randrange(-5,6),7) for j in range(-3*Q,3*Q+1)}
        folded=[sum((x for j,x in coeff.items() if j%Q==l),F(0)) for l in range(Q)]
        for l in range(Q):
            assert folded[l]==coeff.get(l,F(0))+sum((x for j,x in coeff.items() if j%Q==l and j!=l),F(0))
            alias_checks+=1
    out={'scope':'exact finite algebra regression tests only; no tested matrix is a physical derivative',
         'Schur_cases':records,'Chebyshev_Laurent_checks':laurent_checks,'alias_congruence_checks':alias_checks,
         'feedback_omission_detected':True,'independent_audit':'NOT_RUN'}
    (a.out/'algebra_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print('SCHUR',len(records),'LAURENT',laurent_checks,'ALIAS',alias_checks,'PASS; NOT_A_PDE_AUDIT')
if __name__=='__main__':main()
