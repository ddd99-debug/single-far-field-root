#!/usr/bin/env python3
"""Finite exact implementation regression; not a PDE or independent audit."""
import argparse,json,math
from fractions import Fraction as F
from pathlib import Path

# Complex numbers with exact rational entries.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def sc(t,z):return (t*z[0],t*z[1])
def rnd(i):return(F((7*i)%31-15,i%7+1),F((11*i)%37-18,i%5+2))

def run(out):
    counts={}
    def check(group,truth):
        if not truth:raise AssertionError(group)
        counts[group]=counts.get(group,0)+1
    for t in range(1,65):
        a,b,p,vv,qq,s0,s1,s2=[rnd(t*9+j) for j in range(8)]
        c=rnd(t*11);z=rnd(t*13);norm=F(t+1,t+7)
        big=add(add(add(add(a,mul(c,b)),mul(z,p)),vv),qq)
        small=sc(norm,add(add(s0,mul(c,s1)),mul(z,s2)))
        da=sub(add(add(a,vv),qq),sc(norm,s0));db=sub(b,sc(norm,s1));dp=sub(p,sc(norm,s2))
        check('affine_common_source_identity',sub(big,small)==add(add(da,mul(c,db)),mul(z,dp)))
        W=rnd(t*17);delta=sub(big,small)
        check('exact_corrector_change',sub(big,W)==sub(small,sub(W,delta)))
    # p_n in v_n(r)=exp(i r)*p_n(r). No transcendental arithmetic needed.
    def poly(n):
        a=[]
        phases=[(1,0),(0,-1),(-1,0),(0,1)]
        for j in range(n+1):
            q=F(2**j*math.factorial(n)*math.factorial(2*n-j),math.factorial(n-j)*math.factorial(2*n)*math.factorial(j))
            a.append(sc(q,phases[j%4]))
        return a
    for n in range(1,65):
        pn=poly(n);pm=poly(n-1)
        lhs=[];rhs=[]
        for j in range(n+1):
            der=sc(F(j+1),pn[j+1]) if j<n else (F(0),F(0))
            lhs.append(add(der,mul((0,1),pn[j])))
            rhs.append(sc(F(1,2*n-1),pm[j-1]) if j>=1 else (F(0),F(0)))
        check('full_normalized_Hankel_derivative',lhs==rhs)
    # The exterior source/moving-output decomposition for arbitrary rational data.
    for t in range(1,97):
        alpha=-F(2,t%5+1);v=F(1,10);u=F(t+2,t+7);beta=F(3,2)
        def pu(V):return (V[0]-u*V[1]/v)/alpha
        V=rnd(t+70);bA=(F(2),F(t%7+1,100));bB=(F(3),F(t%5+1,100))
        dA=pu(bA);dB=pu(bB)
        if not dA or not dB:continue
        mA=F(t,t+3);mB=F(t+1,t+5);gpA=F(t+3,t+11);gpB=F(t+2,t+13)
        hc=F(1,3);chi=F(2,5);P3=F(t%4-2,7);du=F(t%9-4,5)
        KA=(hc*bA[1]/v+chi*gpA)/dA
        KM=(hc*bB[1]/v+chi*gpA)/dB
        KB=(hc*bB[1]/v+chi*gpB)/dB
        def G(K,m):return hc*V[1]/v-K*pu(V)+(K/alpha-beta*v*P3)*m*du
        radial=-(KA-KM)*(pu(V)-mA*du/alpha)
        zero=-(KM-KB)*(pu(V)-mA*du/alpha)+(KB/alpha-beta*v*P3)*(mA-mB)*du
        check('complete_source_moving_column_difference',G(KA,mA)-G(KB,mB)==radial+zero)
        check('radial_quotient_exact_difference',KA-KM==((hc/v)*(bA[1]-bB[1])-KA*(dA-dB))/dB)
        check('physical_amplitude_denominator_difference',-pu(V)/dA+pu(V)/dB==pu(V)*(dA-dB)/(dA*dB))
    # Positive coefficients of Legendre polynomials in cosine harmonics.
    for n in range(65):
        aa=lambda j:F(math.comb(2*j,j),4**j)
        check('full_Laurent_legendre_coefficient_sum',sum(aa(j)*aa(n-j) for j in range(n+1))==1)
        check('legendre_derivative_coefficient_sum',sum(2*j+1 for j in range(n-1,-1,-2))==n*(n+1)//2)
    result={'scope':'Finite exact regression; general analytic/PDE statements are proved in RESULT and conditional on inherited evidence',
            'counts':counts,'total_checks':sum(counts.values()),'all_checks_pass':True,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    out.mkdir(parents=True,exist_ok=True);(out/'bridge_identity_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);run(ap.parse_args().out)
