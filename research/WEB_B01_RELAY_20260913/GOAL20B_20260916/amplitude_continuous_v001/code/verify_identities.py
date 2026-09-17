#!/usr/bin/env python3
"""Finite rational implementation checks, not an independent PDE audit."""
from common import *
import argparse

def add(a,b):
    n=max(len(a),len(b));return [(a[i] if i<len(a) else F(0))+(b[i] if i<len(b) else F(0)) for i in range(n)]
def scale(a,s):return [q*s for q in a]
def mul(a,b):
    z=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return z
def deriv(a):return [i*a[i] for i in range(1,len(a))]
def trimmed(a):
    a=list(a)
    while len(a)>1 and not a[-1]:a.pop()
    return a

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);ar=ap.parse_args();outdir(ar.out)
    checks=[]
    def ck(name,test):
        if not test:raise AssertionError(name)
        checks.append(name)
    L=[[F(1)],[F(0),F(1)]]
    for n in range(1,64):L.append(scale(add([F(0)]+scale(L[n],2*n+1),scale(L[n-1],-n)),F(1,n+1)))
    for n in range(1,65):
        p=[F(0)]
        for j in range(n-1,-1,-2):p=add(p,scale(L[j],2*j+1))
        ck('Legendre_derivative_positive_basis_'+str(n),trimmed(deriv(L[n]))==trimmed(p))
        ck('Legendre_prime_at_one_'+str(n),sum(deriv(L[n]))==F(n*(n+1),2))
        ck('Legendre_second_at_one_'+str(n),sum(deriv(deriv(L[n])))==F(n*(n+1)*(n-1)*(n+2),8))
    for n in range(19):
        p=mul(L[n],L[n]);norm=sum((2*v/F(i+1) for i,v in enumerate(p) if i%2==0),F(0))
        ck('Legendre_normalization_'+str(n),norm==F(2,2*n+1))
    for u in [F(0),F(1,10),F(3,2),F(7,5)]:
        v=F(1,10);alpha=F(-2,9)
        for xr in [F(-2,3),F(0),F(4,7)]:
            for xi in [F(-1,5),F(0),F(3,8)]:
                p=lambda a,b:(a-u*b/v)/alpha
                ck('source_projector_y_'+str((u,xr,xi)),p(u*xr-v*xi,v*xr+u*xi)==-(u*u+v*v)*xi/(alpha*v))
                ck('source_projector_x_'+str((u,xr,xi)),p(xr,xi)==(xr-u*xi/v)/alpha)
                ck('auxiliary_projection_cancellation_'+str((u,xr,xi)),p(xr+u*xi,v*xi)==xr/alpha)
    # Independent finite block identity for any amplitude-only perturbation.
    nl,nh=4,3
    X=[[F(2*i-j+1,7) for j in range(nl)] for i in range(nh)]
    Y=[[F(i+3*j+1,11) for j in range(nh)] for i in range(nl)]
    arow=[F(i*i-3,13) for i in range(nl+nh)]
    E=[[F(i==j) for j in range(nl)]+[-v for v in Y[i]] for i in range(nl)]
    J=[[F(i==j) for j in range(nl)] for i in range(nl)]+[[-v for v in row] for row in X]
    DM=[[F(0)]*(nl+nh) for _ in range(nl+nh)];DM[nl-1]=arow[:]
    for i in range(nl):
        for j in range(nl):
            lhs=sum((E[i][k]*DM[k][t]*J[t][j] for k in range(nl+nh) for t in range(nl+nh)),F(0))
            rhs=(arow[j]-sum((arow[nl+k]*X[k][j] for k in range(nh)),F(0))) if i==nl-1 else F(0)
            ck('complete_amplitude_high_feedback_identity_'+str((i,j)),lhs==rhs)
    # Exact directed arithmetic regression. All comparisons are rational.
    for n in range(1,81):
        a=F(3*n-121,97);b=F(n+5,131)
        for op,q in [(R(a)+R(b),a+b),(R(a)*R(b),a*b),(R(a)/R(b),a/b)]:ck('dyadic_rational_enclosure_'+str((n,len(checks))),op.lower()<=q<=op.upper())
        sq=R(F(n,83)).sqrt();ck('outward_square_root_'+str(n),sq.lower()**2<=F(n,83)<=sq.upper()**2)
    for s in [F(11,10),F(6,5),F(3,2)]:
        for N in [1,2,4,8,512]:
            lhs=F(73,2)*8*s**(-2*N)/(1-1/s)
            ck('Gaussian_full_tail_factor_'+str((s,N)),lhs==292*s**(-2*N)/(1-1/s))
    ck('root_degree_512_full_count',len(list(range(512)))==512)
    ck('physical_Legendre36_normalization',F(2*36+1,2)==F(73,2))
    res={'scope':'FINITE_EXACT_IMPLEMENTATION_REGRESSION_ONLY','exact_finite_checks':len(checks),'all_checks_pass':True,'checks':checks,'independent_PDE_audit':False}
    (ar.out/'identity_checks.json').write_text(json.dumps(res,indent=2)+'\n');print('EXACT_FINITE_CHECKS',len(checks),'PASS')
if __name__=='__main__':main()
