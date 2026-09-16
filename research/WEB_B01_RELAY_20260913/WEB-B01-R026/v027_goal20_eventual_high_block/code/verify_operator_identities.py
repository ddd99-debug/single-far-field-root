#!/usr/bin/env python3
"""Exact finite-support regressions for identities proved for full operators.
These tests are not PDE tests and are not an independent audit.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json

def add(a,b):
    c=dict(a)
    for k,v in b.items():c[k]=c.get(k,F(0))+v
    return {k:v for k,v in c.items() if v}
def prod(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items():c[i+j]=c.get(i+j,F(0))+x*y
    return {k:v for k,v in c.items() if v}
def shift(a,n):return {k+n:v for k,v in a.items()}
def toep(a,x):return {k:v for k,v in prod(a,x).items() if k>=0}
def seri_mul(a,b,n):return [sum((a[j]*b[k-j] for j in range(k+1)),F(0)) for k in range(n)]
def binom(p,n):
    r=F(1)
    for k in range(n):r=r*(p-k)/(k+1)
    return r

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);arg=p.parse_args()
    arg.out.mkdir(parents=True,exist_ok=False)
    checks=[]
    def ck(name,condition,details=None):
        if not condition:raise AssertionError(name)
        checks.append({'name':name,'passed':True,'details':details})
    for n in range(1,17):
        co={-j:F((-1)**j,j+1) for j in range(n%6+1)}
        psi={j:F((j+7)*(n+1),31+n) for j in range(-3,5)}
        x={j:F((-1)**j*(j+1),13+n) for j in range(n%5+1)}
        ck('coanalytic_left_product_'+str(n),toep(co,toep(psi,x))==toep(prod(co,psi),x))
    co={0:F(1),-1:F(1,2)};psi={0:F(1),1:F(1,3)};x={0:F(1)}
    good=toep(co,toep(psi,x));bad=toep(psi,toep(co,x))
    ck('order_must_not_be_reversed',good!=bad,
       {'correct':{str(k):str(v) for k,v in good.items()},'reversed':{str(k):str(v) for k,v in bad.items()}})
    for N in [0,1,3,8,37,128,256]:
        for t in range(1,8):
            a={m:F((m+9)*(t+1),19+t) for m in range(-8,9)}
            x={j:F((-1)**j,j+t+1) for j in range(9)}
            out=toep(a,shift(x,N))
            left={i-N-3:v for i,v in out.items() if i>=N+3}
            right=toep(shift(a,-3),x)
            ck('shifted_full_toeplitz_'+str(N)+'_'+str(t),left==right)
    # Formal Taylor coefficients of the actual form of the coanalytic factor.
    A=F(10003,10000);B=F(10);aa=A**-2;bb=B**-2;n=33
    c=seri_mul([binom(F(1,2),j)*(-aa)**j for j in range(n)],
               [binom(F(-1,2),j)*(-bb)**j for j in range(n)],n)
    ci=seri_mul([binom(F(-1,2),j)*(-aa)**j for j in range(n)],
                [binom(F(1,2),j)*(-bb)**j for j in range(n)],n)
    z=seri_mul(c,ci,n)
    for j in range(n):ck('coanalytic_formal_inverse_'+str(j),z[j]==(1 if j==0 else 0))
    # Scalar block regressions preserve multiplication ORDER via 2x2 rational matrices.
    import itertools
    def mm(A,B):return [[sum((A[i][k]*B[k][j] for k in range(len(B))),F(0)) for j in range(len(B[0]))] for i in range(len(A))]
    def aa(A,B,sgn=1):return [[A[i][j]+sgn*B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
    ident=[[F(1),F(0)],[F(0),F(1)]]
    for t in range(1,13):
        H=[[F(1),F(t)],[F(0),F(1)]];Hi=[[F(1),F(-t)],[F(0),F(1)]]
        A0=[[F(t+1),F(3)],[F(-2),F(4)]];B0=[[F(2),F(t)],[F(1),F(-1)]]
        C0=[[F(-1),F(t+2)],[F(5),F(2)]]
        Z=[[F(t,13),F(1,7)],[F(-1,11),F(t+1,17)]]
        T=[[F(1),F(t,19)],[F(0),F(1)]]
        newA=aa(mm(A0,T),mm(B0,Z));newC=aa(mm(C0,T),mm(H,Z))
        left=aa(newA,mm(mm(B0,Hi),newC),-1)
        right=mm(aa(A0,mm(mm(B0,Hi),C0),-1),T)
        ck('enlarged_head_schur_shear_'+str(t),left==right)
    result={'scope':'exact finite-support/formal-series regressions; full analytic proofs are in RESULT.md',
            'checks':checks,'count':len(checks),'independent_audit':'NOT_RUN','PDE_zero_certified':False}
    (arg.out/'operator_identity_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print('EXACT_IDENTITY_REGRESSIONS',len(checks),'PASSED')
    print('FINITE_TESTS_ARE_NOT_THE_FULL_OPERATOR_PROOF')
if __name__=='__main__':main()
