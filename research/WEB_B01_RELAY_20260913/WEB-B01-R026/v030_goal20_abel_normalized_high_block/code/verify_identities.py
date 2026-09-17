#!/usr/bin/env python3
"""Exact algebraic regressions for the NEW angular formulas, not a PDE audit."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json

def conv(a,b,n=None):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if n is None or i+j<n:out[i+j]+=x*y
    return out if n is None else out[:n]

def gaunt(l,n):
    if l<0:return F(0)
    d=l-n
    if d==3:return F(5*(n+1)*(n+2)*(n+3),2*(2*n+1)*(2*n+3)*(2*n+5))
    if d==1:return F(3*n*(n+1)*(n+2),2*(2*n-1)*(2*n+1)*(2*n+5))
    if d==-1:return F(3*n*(n-1)*(n+1),2*(2*n-3)*(2*n+1)*(2*n+3))
    if d==-3:return F(5*n*(n-1)*(n-2),2*(2*n-3)*(2*n-1)*(2*n+1))
    return F(0)

def run():
    checks=[]
    def eq(name,x,y):
        if x!=y:raise AssertionError((name,str(x),str(y)))
        checks.append({'name':name,'exact':True})
    def le(name,x,y):
        if x>y:raise AssertionError((name,str(x),str(y)))
        checks.append({'name':name,'exact':True})
    a=[F(1)]
    for j in range(160):a.append(a[-1]*F(2*j+1,2*j+2))
    s=[F(1)]+[-a[j]/(2*j-1) for j in range(1,len(a))]
    eq('square_root_series_squared',conv(s,s,150),[F(1),F(-1)]+[F(0)]*148)
    for n in range(1,97):
        poly=[a[j]*a[n-j] for j in range(n+1)];d=conv(poly,s,n+10);h=[x/a[n] for x in d]
        for j in range(1,len(h)):
            eq(f'G_ODE_n{n}_j{j}',4*j*(F(n)+F(1,2)-j)*h[j],sum(((j-k)*h[k] for k in range(j)),F(0)))
        for j in range(1,n//2+1):
            le(f'positive_half_n{n}_j{j}',F(0),h[j])
            le(f'rational_half_bound_n{n}_j{j}',h[j],F(1,3)/(F(n)+F(1,2)-j))
    def asq(n):return F((n+1)**2,(2*n+1)*(2*n+3)) if n>=0 else F(0)
    for n in range(3,129):
        eq(f'orthonormal_P3_leading_n{n}',gaunt(n+3,n)**2*F(2*n+1,2*n+7),F(25,4)*asq(n)*asq(n+1)*asq(n+2))
        eq(f'orthonormal_P3_middle_n{n}',gaunt(n+1,n)**2*F(2*n+1,2*n+3),asq(n)*(F(5,2)*(asq(n-1)+asq(n)+asq(n+1))-F(3,2))**2)
        for shift in [-3,-1,1,3]:le(f'Gaunt_positive_n{n}_s{shift}',F(0),gaunt(n+shift,n))
    def coeffG(n,j):
        if j<0:return F(0)
        return sum((a[k]*a[n-k]*s[j-k] for k in range(min(n,j)+1)),F(0))
    for A in [F(10003,10000),F(3,2)]:
        plc={3:F(5,16)*A**3,1:F(3,16)*A,-1:F(3,16)/A,-3:F(5,16)/A**3}
        for N in [2,4,8]:
            for n in range(N,N+10):
                for m in range(N,n+5):
                    left=F(0)
                    for shift,c in plc.items():
                        dd=n-(m-shift)
                        if dd>=0 and dd%2==0:left+=c*coeffG(n,dd//2)*A**(-dd)
                    right=F(0)
                    for l in [n-3,n-1,n+1,n+3]:
                        if l<m or (l-m)%2:continue
                        j=(l-m)//2
                        right+=coeffG(l,j)*A**(-2*j)*gaunt(l,n)*A**(l-n)
                    eq(f'full_negative_frequency_high_identity_A{A}_N{N}_n{n}_m{m}',left,right)
    for k in range(1,101):
        x=F(k,7);tt=(x*x-1)/2
        eq(f'row_Schur_integral_substitution_{k}',F(1)/(1+tt),F(2)/(1+x*x))
        x=F(k,101);tt=(1-x*x)/2
        eq(f'column_Schur_integral_substitution_{k}',F(1)/(1-tt),F(2)/(1+x*x))
    return {'arithmetic':'exact rational Fraction','checks':checks,'count':len(checks),'all_pass':True,
            'general_proof':'RESULT.md sections 2 through 7',
            'scope':'Finite algebraic regressions only, not an independent audit or full PDE certificate.'}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True);d=run()
    (args.out/'angular_identity_checks.json').write_text(json.dumps(d,indent=2)+'\n')
    print('Exact new angular regressions:',d['count'],'PASS')
    print('Independent audit: NOT_RUN')
if __name__=='__main__':main()
