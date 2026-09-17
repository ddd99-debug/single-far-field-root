#!/usr/bin/env python3
"""Exact finite checks of the NEW coefficient and shear identities, not a PDE audit."""
from fractions import Fraction as F
import argparse, importlib.util, json, math, random
from pathlib import Path
s=importlib.util.spec_from_file_location('pl',Path(__file__).with_name('certify_phase_lift.py'))
p=importlib.util.module_from_spec(s);s.loader.exec_module(p)

def add(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def sub(a,b):return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def mul(a,b):return [[sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))] for i in range(len(a))]
def inv(a):
    n=len(a);x=[row[:]+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        k=next(k for k in range(j,n) if x[k][j]);x[j],x[k]=x[k],x[j]
        q=x[j][j];x[j]=[v/q for v in x[j]]
        for i in range(n):
            if i!=j:
                q=x[i][j];x[i]=[u-q*v for u,v in zip(x[i],x[j])]
    return [r[n:] for r in x]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();args.out.mkdir(exist_ok=False,parents=True)
    rng=random.Random(130026);checks=[]
    for j in range(80):
        a=[rng.randrange(-10**25,10**25) for _ in range(1+j%23)];b=[rng.randrange(-10**20,10**20) for _ in range(2+j%17)]
        z=[0]*(len(a)+len(b)-1)
        for k,x in enumerate(a):
            for l,y in enumerate(b):z[k+l]+=x*y
        assert p.convolution(a,b)==z
        checks.append({'kind':'exact_signed_integer_convolution','case':j,'passed':True})
    for n in range(1,25):
        for m in range(1,29):
            # epsilon(t)=c t, t=zeta/(1-c zeta): exact positive coefficients.
            c=F(2,137)
            lhs=F(n,m)*math.comb(m,m-n)*c**(m-n) if m>=n else F(0)
            rhs=F(math.comb(m-1,n-1))*c**(m-n) if m>=n else F(0)
            assert lhs==rhs
        # The zero row has the opposite, and essential, logarithmic coefficient.
        d=F(17,19)**(2*n);logn=F((-1)**(n+1),n)*c**n
        assert -n*d*logn==d*(-c)**n
        checks.append({'kind':'Lagrange_positive_and_constant_rows','n':n,'positive_rows':28,'passed':True})
    for case in range(32):
        r=lambda m,n:[[F(rng.randint(-7,7),11) for j in range(n)] for i in range(m)]
        A=r(3,3);B=r(3,2);C=r(2,3);Z=r(2,3);E=[[F(3),F(1,7)],[F(1,9),F(4)]];Ei=inv(E)
        S=sub(A,mul(mul(B,Ei),C))
        Sp=sub(add(A,mul(B,Z)),mul(mul(B,Ei),add(C,mul(E,Z))))
        assert S==Sp
        f=r(3,1);At=add(A,[[F(10 if i==j else 0) for j in range(3)] for i in range(3)])
        right=[[F(2),F(1,10),F(0)],[F(1,5),F(3),F(0)],[F(0),F(0),F(1)]]
        x0=mul(inv(At),f);x1=mul(inv(mul(At,right)),f)
        assert x0[-1]==x1[-1]  # actual unchanged last/source coordinate
        checks.append({'kind':'full_Schur_shear_cancellation','case':case,'passed':True})
    out={'scope':'finite_exact_algebra_checks_only','checks':checks,'count':len(checks),'underlying_scalar_inversion_comparisons':24*28,'independent_audit':'NOT_RUN','new_F_zero':False}
    (args.out/'identity_checks.json').write_text(json.dumps(out,indent=2));print('EXACT_CHECKS',len(checks),'ALL_PASS; NOT_INDEPENDENT_AUDIT')
if __name__=='__main__':main()
