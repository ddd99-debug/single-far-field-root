#!/usr/bin/env python3
"""Finite exact regressions for the new transfer identities; not a PDE audit."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json

def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def add(z,w):return (z[0]+w[0],z[1]+w[1])
def scale(c,z):return (c*z[0],c*z[1])
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    if args.out.exists() and any(args.out.iterdir()):raise ValueError('expected empty output directory')
    args.out.mkdir(parents=True,exist_ok=True);checks=[]
    def eq(name,a,b):
        if a!=b:raise AssertionError(name)
        checks.append(name)
    v=F(1,10);alpha=F(-3,7)
    for n in range(1,41):
        u=F(n,13);phi0=F(2*n-3,11);phi3=F(3*n+2,17);P=F(n-5,19);c=(u,v)
        def pu(z):return (z[0]-u*z[1]/v)/alpha
        aux=add((phi0,0),scale(phi3*P,c))
        eq(f'auxiliary_projection_cancellation_{n}',pu(aux),phi0/alpha)
        h=(F(n,29),F(1-n,31));b=(F(1+n,23),F(2*n,37));t=F(1,10**3)
        # Pu at changed source includes its own derivative; exact product expansion.
        pu_t=lambda z:(z[0]-(u+t)*z[1]/v)/alpha
        exact=pu_t(add(h,scale(t,b)))-pu(h)
        expansion=t*(pu(b)-h[1]/(alpha*v))-t*t*b[1]/(alpha*v)
        eq(f'source_projector_full_product_{n}',exact,expansion)
        NA=F(n+2,3);NC=F(n-3,5);dA=F(n+4,7);dC=F(n+8,11)
        eq(f'amplitude_quotient_identity_{n}',NA/dA-NC/dC,(NA-NC)/dA+NC*(dC-dA)/(dA*dC))
        bA=(F(n,5),F(3,11));bC=(F(n+2,7),F(2,13));VA=(F(n-1,17),F(4,19));VC=(F(n+1,23),F(-3,29))
        conj=lambda z:(z[0],-z[1]);sub=lambda z,w:(z[0]-w[0],z[1]-w[1])
        lhs=sub(mul(conj(bA),VA),mul(conj(bC),VC))
        rhs=add(mul(conj(sub(bA,bC)),VA),mul(conj(bC),sub(VA,VC)))
        eq(f'complete_inner_phase_difference_{n}',lhs,rhs)
    # Same material coordinate: fixed point perturbation, not a solved physical boundary.
    for n in range(1,33):
        q=F(n,n+101);eta=F(1,n+7);J=n
        partial=sum((eta*q**j for j in range(J)),F(0));tail=eta*q**J/(1-q)
        eq(f'root_iteration_full_tail_{n}',partial+tail,eta/(1-q))
    # A full finite exact matrix identity for source/row-selective centre replacement.
    for n in range(1,25):
        E=[[F(1),F(-n,7)],[F(0),F(1)]];J=[[F(1),F(n+1,11)],[F(-n,13),F(1)]]
        M=[[F(n,3),F(n+2,5)],[F(2*n,17),F(1,19)]]
        dM=[[F(1,n+2),F(-2,n+3)],[F(0),F(0)]]
        matmul=lambda A,B:[[sum((A[i][k]*B[k][j] for k in range(len(B))),F(0)) for j in range(len(B[0]))] for i in range(len(A))]
        addmat=lambda A,B:[[A[i][j]+B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
        neg=lambda A:[[-x for x in row] for row in A]
        eq(f'stationary_centre_row_selective_transfer_{n}',addmat(matmul(matmul(E,addmat(M,dM)),J),neg(matmul(matmul(E,M),J))),matmul(matmul(E,dM),J))
    data={'scope':'FINITE_EXACT_IDENTITY_REGRESSIONS_ONLY_NOT_PDE_OR_INDEPENDENT_AUDIT','count':len(checks),'all_passed':True,'checks':checks}
    (args.out/'transport_identities.json').write_text(json.dumps(data,indent=2)+'\n')
    print('EXACT_FINITE_IDENTITIES',len(checks));print('NOT_AN_INDEPENDENT_PDE_REVIEW')
if __name__=='__main__':main()
