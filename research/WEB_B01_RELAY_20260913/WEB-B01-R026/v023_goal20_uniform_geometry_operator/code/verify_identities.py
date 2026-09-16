#!/usr/bin/env python3
"""Exact rational tests of new algebra. Not an independent PDE audit."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json

def tail(t,N):
    return t**N*((1+N+N*N)/(1-t)+(1+2*N)*t/(1-t)**2+t*(1+t)/(1-t)**3)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,b):return (a[0]*b,a[1]*b)
def conj(a):return (a[0],-a[1])
def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def mv(a,v):return [sum(a[i][j]*v[j] for j in range(2)) for i in range(2)]
def va(a,b):return [a[i]+b[i] for i in range(2)]
def vs(a,x):return [x*y for y in a]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    if args.out.exists():raise RuntimeError('Output exists')
    records=[]
    for t in [F(1,2),F(2,3),F(9,10),F(1001,10033)*10]:
        for N in [0,1,2,5,17]:
            M=11
            assert tail(t,N)==sum((1+n+n*n)*t**n for n in range(N,N+M))+tail(t,N+M)
            records.append({'kind':'entire_geometric_tail_identity','t':str(t),'N':N,'passed':True})
    for x in [F(-3,2),F(-1),F(0),F(2,3),F(1),F(2)]:
        assert (5*x**3-3*x)/2==F(5,8)*(4*x**3-3*x)+F(3,8)*x
        records.append({'kind':'P3_positive_Chebyshev','x':str(x),'passed':True})
    alpha,beta,v,u,uc=F(-2),F(3),F(1,10),F(7,5),F(3,2)
    omitted_projection_failures=0
    for j in range(1,17):
        p=F(j-8,11);m=F(j,13);du=F(2*j-1,17)
        ar=(F(j+2,3),F(2-j,7));E=(F(3*j,5),F(2*j+1,19))
        Pu=lambda z:(z[0]-(u/v)*z[1])/alpha
        d=Pu(ar)
        if not d:continue
        dh=-(Pu(E)-du*m/alpha)/d
        gc=(alpha+beta*uc*p,beta*v*p);Hc=alpha*v+beta*v*(uc-u)*p
        direct=mul(conj(gc),add(E,scale(ar,dh)))[1]
        factor=Hc/(alpha*v*d)
        expanded=factor*mul(conj(ar),E)[1]+(factor*ar[1]-beta*v*p)*m*du
        assert direct==expanded
        bad_dh=-Pu(E)/d
        if mul(conj(gc),add(E,scale(ar,bad_dh)))[1]!=direct:omitted_projection_failures+=1
        records.append({'kind':'full_moving_source_projection','case':j,'passed':True})
    assert omitted_projection_failures>0
    # Noncommuting E(t)=E0+t E1+t^2 E2 and r(t)=r0+t r1+t^2 r2.
    for j in range(1,13):
        E0=[[F(1),F(j)],[F(0),F(2)]]
        E1=[[F(j,3),F(1)],[F(2),F(-1)]]
        E2=[[F(-1),F(j,7)],[F(j,5),F(3)]]
        r0=[F(1,j+1),F(j,2)];r1=[F(j,3),F(-1)];r2=[F(2),F(j,5)]
        coefficient2=va(va(mv(E0,r2),mv(E1,r1)),mv(E2,r0))
        second_derivative=va(va(mv(E0,vs(r2,2)),vs(mv(E1,r1),2)),mv([[2*x for x in row] for row in E2],r0))
        assert second_derivative==vs(coefficient2,2)
        assert va(mv(E0,r1),mv(E1,r0))!=mv(E0,r1)
        records.append({'kind':'complete_material_product','case':j,'passed':True})
    data={'scope':'exact algebra checks only; not a PDE or compactness proof','checks':records,
          'count':len(records),'negative_control_omitted_projection_failed':omitted_projection_failures,
          'independent_audit':'NOT_RUN'}
    args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'checks':len(records),'all_passed':True,'negative_control_failures':omitted_projection_failures}))
if __name__=='__main__':main()
