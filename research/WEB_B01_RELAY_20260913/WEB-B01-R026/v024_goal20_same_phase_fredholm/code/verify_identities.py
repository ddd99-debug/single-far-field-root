#!/usr/bin/env python3
"""Exact finite algebra checks. These are NOT a PDE proof or independent review."""
from __future__ import annotations
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import argparse, json

def add(a,b):
    r=dict(a)
    for k,v in b.items(): r[k]=r.get(k,F(0))+v
    return {k:v for k,v in r.items() if v}
def scale(a,c):return {k:v*c for k,v in a.items() if v*c}
def mul(a,b):
    r={}
    for i,x in a.items():
        for j,y in b.items():r[i+j]=r.get(i+j,F(0))+x*y
    return {k:v for k,v in r.items() if v}
def ipow(n):return [(1,0),(0,1),(-1,0),(0,-1)][n%4]
def odd_df(n):
    x=1
    for j in range(1,2*n,2):x*=j
    return x

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
    records=[]
    x={1:F(1,2),-1:F(1,2)}
    p3=add(scale(mul(mul(x,x),x),F(5,2)),scale(x,F(-3,2)))
    assert p3=={3:F(5,16),1:F(3,16),-1:F(3,16),-3:F(5,16)}
    records.append({'check':'complete_Laurent_P3','coefficients':{str(k):str(v) for k,v in sorted(p3.items())}})
    for n in range(33):
        D=odd_df(n);re={};im={}
        for k in range(n+1):
            c=F(factorial(n+k),2**k*factorial(k)*factorial(n-k)*D)
            ir,ii=ipow(k-n)
            if ir:re[n-k]=c*ir
            if ii:im[n-k]=c*ii
            # The general proof is the product inequality in RESULT, not this finite test.
            assert abs(c)<=F(1,factorial(n-k))
        actual=add(mul(re,re),mul(im,im)); expected={}
        for k in range(n+1):
            sk=F(factorial(2*k)*factorial(n+k),2**(2*k)*factorial(k)**2*factorial(n-k))
            expected[2*(n-k)]=sk/F(D*D)
        assert actual==expected
        assert actual.get(0)==1 and all(c>0 for c in actual.values())
        records.append({'check':'normalized_Hankel_modulus_square','n':n,
                        'all_coefficients':{str(k):str(v) for k,v in sorted(actual.items())}})
    for n in range(1,25):
        al=F(-2,7);v=F(1,10);u=F(n,13);Hc=F(-3,17)
        bmR,bmI,bpR,bpI=[F(j,n+7) for j in [2*n+1,3*n+2,5*n+3,7*n+4]]
        e=F(2,9);chi=F(n+1,31);gp=F(n+2,101)
        d=(bpR-(u/v)*bpI)/al
        if not d:continue
        # h=1: propagated perturbation is -(e*bmR+i*e*bmI).
        ER,EI=e*bmR,e*bmI
        dh=(ER-(u/v)*EI)/(al*d)
        direct=Hc*(-EI+bpI*dh)/v+gp*chi*dh
        det=bmR*bpI-bmI*bpR
        factored=e*Hc/(al*v*d)*(det+al*v/Hc*chi*gp*(bmR-(u/v)*bmI)/al)
        assert direct==factored
        # The nonzero-source/root-projection term cannot be omitted.
        m=F(n+1,23);du=F(1,n+3);VR=F(n+2,17);VI=F(2*n+1,19);beP=F(3,5)
        dhs=-((VR-(u/v)*VI)/al-du*m/al)/d
        dg=Hc*(VI+bpI*dhs)/v-beP*v*m*du
        rhs=Hc/(al*v*d)*(bpR*VI-bpI*VR)+(Hc*bpI/(al*v*d)-beP*v)*m*du
        assert dg==rhs
        records.append({'check':'moving_root_geometry_and_source_identities','case':n,
                        'geometry_value':str(direct),'source_value':str(dg)})
    # Exact radial -> same-phase velocity identity, without dividing at the two axes.
    for n in range(2,25):
        w=F(n,1);R=F(n+5,3);Rp=F(n-1,17);h=F(2,11)
        xp=(1-1/(w*w))/2;S=(w-1/w)/2
        a1=xp*(w/R)*h/(1-(w/R)*Rp*xp)
        a2=S*h/(R-S*Rp)
        assert a1==a2
        records.append({'check':'phase_material_velocity','case':n,'value':str(a1)})
    index=-3+1+3-1
    assert index==0
    out={'arithmetic':'fractions.Fraction, exact integer factorials','checks':records,
         'number_of_checks':len(records),'index_bookkeeping':index,
         'scope':'Finite exact identities only; all-order analytic estimates are proved in RESULT.md',
         'independent_audit':'NOT_RUN','new_F_zero':False}
    a.out.mkdir(parents=True,exist_ok=False)
    (a.out/'identity_checks.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print('EXACT_FINITE_IDENTITIES',len(records),'PASS; PDE_CERTIFICATION false; INDEPENDENT_AUDIT NOT_RUN')
if __name__=='__main__':main()
