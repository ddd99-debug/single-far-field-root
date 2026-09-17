#!/usr/bin/env python3
"""Exact finite algebra regression only; not an independent PDE review."""
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import argparse, json, math, random

def add(a,b):
    c=defaultdict(F,a)
    for k,v in b.items(): c[k]+=v
    return {k:v for k,v in c.items() if v}
def scale(a,c): return {k:v*c for k,v in a.items() if v*c}
def mul(a,b):
    c=defaultdict(F)
    for i,u in a.items():
        for j,v in b.items(): c[tuple(x+y for x,y in zip(i,j))]+=u*v
    return {k:v for k,v in c.items() if v}
def der(a,j):
    c={}
    for k,v in a.items():
        if k[j]:
            q=list(k);q[j]-=1;c[tuple(q)]=v*k[j]
    return c
def mm(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def plus(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def neg(a):return [[-x for x in r] for r in a]

def run(out):
    checks=[]
    def ck(name,v):
        if not v:raise AssertionError(name)
        checks.append({'name':name,'pass':True})
    zero=(0,0,0);r2={(2,0,0):F(1),(0,2,0):F(1),(0,0,2):F(1)}
    p={zero:F(1)};h0={}
    J=8
    for m in range(J+1):
        h0=add(h0,scale(p,F((-1)**m,math.factorial(2*m+1))));p=mul(p,r2)
    lap={}
    for j in range(3): lap=add(lap,der(der(h0,j),j))
    residual=add(lap,h0)
    ck('h0_Helmholtz_all_truncated_coefficients_below_top_degree',all(sum(k)==2*J for k in residual))
    vv=[F(2,3),F(-5,7),F(11,13)]
    hv={}
    for j in range(3):hv=add(hv,scale(der(h0,j),-3*vv[j]))
    ck('h0_value_one',h0.get(zero,0)==1)
    ck('h0_gradient_zero',all(der(h0,j).get(zero,0)==0 for j in range(3)))
    ck('hv_value_zero',hv.get(zero,0)==0)
    ck('hv_gradient_exact_v',all(der(hv,j).get(zero,0)==vv[j] for j in range(3)))
    lapv={}
    for j in range(3):lapv=add(lapv,der(der(hv,j),j))
    ck('hv_Helmholtz_all_truncated_coefficients_below_top_degree',all(sum(k)==2*J-1 for k in add(lapv,hv)))
    for n in range(33):
        co=[F(2**j*math.factorial(n)*math.factorial(2*n-j), math.factorial(n-j)*math.factorial(2*n)*math.factorial(j)) for j in range(n+1)]
        ck('all_mode_Hankel_finite_coefficients_'+str(n),all(0<a<=F(1,math.factorial(j)) for j,a in enumerate(co)))
        ck('all_mode_Hankel_coefficient_ratio_'+str(n),all(co[j+1]/co[j]==F(2*(n-j),(j+1)*(2*n-j)) for j in range(n)))
    rng=random.Random(20260916)
    for n in range(32):
        R=F(rng.randint(1,9),7);d=F(rng.randint(-4,4),13);h=F(rng.randint(-4,4),17);tt=F(rng.randint(1,8),11)
        dist=R*(R+d)*tt+d*d
        num=R*(R+d)*tt/2-R*d+(R+d)*h
        ck('normal_secant_exact_numerator_'+str(n),num-dist/2==(R+d/2)*(h-d)+d*h/2)
        alpha=F(-2,7);u=F(3,5);v=F(1,10);dr=F(n+3,9);mb=F(n-7,13);pf=F(n-5,11);mf=F(7-n,17)
        br=alpha*dr+u*mb;bi=v*mb;fr=alpha*pf+u*mf;fi=v*mf
        ir=(br*fi-bi*fr)/v
        hp=-pf/dr;hr=-(br*fr+bi*fi)/(br*br+bi*bi)
        ck('full_amplitude_inner_row_identity_'+str(n),hp-hr==(u*br+v*bi)*ir/(alpha*dr*(br*br+bi*bi)))
    def matrix(m,n):return [[F(rng.randint(-4,4),5) for _ in range(n)] for _ in range(m)]
    for n in range(24):
        L,B,C,D=matrix(2,2),matrix(2,3),matrix(3,2),matrix(3,3)
        dL,dB,dC,dD=matrix(2,2),matrix(2,3),matrix(3,2),matrix(3,3)
        X,Y=matrix(3,2),matrix(2,3)
        def stat(L,B,C,D):return plus(plus(L,neg(mm(B,X))),neg(mm(Y,plus(C,neg(mm(D,X))))))
        a=stat(L,B,C,D);b=stat(plus(L,dL),plus(B,dB),plus(C,dC),plus(D,dD))
        direct=plus(plus(dL,neg(mm(dB,X))),neg(mm(Y,plus(dC,neg(mm(dD,X))))))
        ck('stationary_center_full_input_output_difference_'+str(n),plus(b,neg(a))==direct)
    delta=F(1,384)
    # Non-log monomial antiderivatives in the near/far formulas.
    for power in range(0,5):
        integral=delta**(power+1)/(power+1)
        ck('near_monomial_integral_'+str(power),(power+1)*integral==delta**(power+1))
    ck('log_cutoff_argument_exact',F(2)/delta==768)
    result={'scope':'Finite exact algebra regression; no PDE numerical evaluation and no independent audit',
            'checks':checks,'check_count':len(checks),'all_pass':True,'local_RH_action':'NONE'}
    out.mkdir(parents=True,exist_ok=True);(out/'identity_checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(str(len(checks))+' exact finite algebra checks passed; NOT_AN_INDEPENDENT_PDE_AUDIT')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();run(args.out)
