#!/usr/bin/env python3
"""Finite exact implementation regression, NOT an independent PDE audit."""
from __future__ import annotations
import argparse,json,math,random
from fractions import Fraction as F
from pathlib import Path

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
    if a.out.exists() and any(a.out.iterdir()):raise ValueError('nonempty output')
    a.out.mkdir(parents=True,exist_ok=True);checks={}
    def ck(group,cond):
        if not cond:raise AssertionError(group)
        checks[group]=checks.get(group,0)+1
    rng=random.Random(2026091709)
    def r():return F(rng.randint(-15,15),rng.randint(1,17))
    for _ in range(160):
        R,d,h,t2=r(),r(),r(),r()
        numerator=-R*d+R*(R+d)*t2/2+(R+d)*h
        s2=R*(R+d)*t2+d*d
        ck('normal_secant_numerator',numerator-s2/2==(R+d/2)*(h-d)+d*h/2)
        R=F(3,5);grad=F(4,5);D=F(1);j,jp,P,Pp,lam=r(),r(),r(),r(),r()
        # q=(0,0,1), gradR=(grad,0,0), gradP=(Pp,0,0)
        direct=R*D*((R/D)*jp*P-(grad/D)*(j/R)*Pp+lam*j*P)
        ck('pulled_source_surface_moment',direct==R*R*jp*P-j*grad*Pp+lam*R*D*j*P)
        x,y,u=r(),r(),r()
        ck('real_projection_Hilbert_constant',(1+u*u)*(x*x+y*y)-(x-u*y)**2==(u*x+y)**2)
    def add(x,y):
        z=x.copy()
        for k,v in y.items():z[k]=z.get(k,F(0))+v
        return {k:v for k,v in z.items() if v}
    def mul(x,y):
        z={}
        for k,v in x.items():
            for l,w in y.items():z[k+l]=z.get(k+l,F(0))+v*w
        return {k:v for k,v in z.items() if v}
    def scale(x,s):return {k:v*s for k,v in x.items() if v*s}
    mu={1:F(1,2),-1:F(1,2)};polys=[{0:F(1)},mu]
    for n in range(1,24):polys.append(scale(add(scale(mul(mu,polys[-1]),2*n+1),scale(polys[-2],-n)),F(1,n+1)))
    P32=mul(polys[3],polys[3]);B=F(3,2)
    for n in range(25):
        explicit={n-2*j:F(math.comb(2*j,j)*math.comb(2*(n-j),n-j),4**n) for j in range(n+1)}
        ck('all_signed_Laurent_legendre',polys[n]==explicit)
        for k,c in explicit.items():
            ck('paired_growth_decay',B**(-n)*c*B**k==c*B**(k-n))
        for _ in range(6):
            test={k:r() for k in range(1,12)}
            product=mul(P32,polys[n])
            lhs=sum((v*product.get(k,F(0))*B**k for k,v in test.items()),F(0))
            # q uses P3(Bzeta)^2; a second B^frequency accounts for Pn.
            q={}
            for m,p in test.items():
                for j,c in P32.items():q[m-j]=q.get(m-j,F(0))+p*c*B**j
            rhs=sum((q.get(k,F(0))*c*B**k for k,c in polys[n].items()),F(0))
            ck('signed_test_then_legendre',lhs==rhs)
    for n in range(18):
        coeff={n:F(1)}
        for k in range(1,16):coeff[n+2*k]=-coeff[n+2*k-2]/(2*k*(2*n+2*k+1))
        for m in range(n,n+29):
            # r^2 j''+2r j'+(r^2-n(n+1))j=0, to every retained internal degree.
            res=(m*(m+1)-n*(n+1))*coeff.get(m,F(0))+coeff.get(m-2,F(0))
            ck('full_regular_Bessel_ODE_coefficients',res==0)
    for N in (0,1,3,17,128,320):
        for t in (F(1,7),F(2,5),F(3,4)):
            def tail(n):return t**n*((2*n+1)/(1-t)+2*t/(1-t)**2)
            lhs=tail(N);rhs=sum(((2*n+1)*t**n for n in range(N,N+13)),F(0))+tail(N+13)
            ck('complete_sphere_geometric_tail',lhs==rhs)
            a2,a1,a0=r(),r(),r()
            def ptail(n):return t**n*((a2*n*n+a1*n+a0)/(1-t)+(2*a2*n+a1)*t/(1-t)**2+a2*t*(1+t)/(1-t)**3)
            rhs=sum(((a2*n*n+a1*n+a0)*t**n for n in range(N,N+11)),F(0))+ptail(N+11)
            ck('complete_surface_polynomial_tail',ptail(N)==rhs)
    for k in range(1,65):
        for zero in (False,True):
            R=F(7,3)+abs(r());s=F(0) if zero else r()/20
            exact=((R+s)**(k+1)-R**(k+1))/F(k+1)
            polynomial=sum((F(math.comb(k,j),j+1)*R**(k-j)*s**(j+1) for j in range(k+1)),F(0))
            ck('entire_finite_root_difference_no_division_by_s',exact==polynomial)
    for size in range(2,9):
        for _ in range(10):
            nu=[r()/40 for i in range(size)];idx=size//2
            if nu[idx]==1:continue
            I=[[F(i==j) for j in range(size)] for i in range(size)]
            A=[[I[i][j]-nu[i]*F(j==idx) for j in range(size)] for i in range(size)]
            Bm=[[I[i][j]+nu[i]*F(j==idx)/(1-nu[idx]) for j in range(size)] for i in range(size)]
            for i in range(size):
                for j in range(size):
                    ck('rankone_exact_left_inverse',sum(Bm[i][k]*A[k][j] for k in range(size))==I[i][j])
                    ck('rankone_exact_right_inverse',sum(A[i][k]*Bm[k][j] for k in range(size))==I[i][j])
            E=[[r()/100 for j in range(size)] for i in range(size)];rows=[sum(abs(x) for x in row) for row in E]
            for i in range(size):
                val=sum(abs(sum(Bm[i][k]*E[k][j] for k in range(size))) for j in range(size))
                ck('rankone_rowwise_error_bound',val<=rows[i]+abs(nu[i])*rows[idx]/abs(1-nu[idx]))
    o={'scope':'FINITE EXACT REGRESSION; NOT INDEPENDENT PDE AUDIT','groups':checks,'total_checks':sum(checks.values()),'all_passed':True}
    (a.out/'identity_checks.json').write_text(json.dumps(o,indent=2)+'\n')
    print('EXACT_FINITE_CHECKS',o['total_checks']);print('ALL_FINITE_REGRESSIONS_PASSED; NO_INDEPENDENT_PDE_AUDIT')
if __name__=='__main__':main()
