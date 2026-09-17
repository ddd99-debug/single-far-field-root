#!/usr/bin/env python3
"""Finite algebra and directed arithmetic regression; not an independent PDE audit."""
from __future__ import annotations
import argparse,hashlib,json,math
from fractions import Fraction as F
from pathlib import Path
from certify_modal_response import up,down,sq,sqrtlo,ex,lo,val

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    if a.out.exists() and any(a.out.iterdir()):raise FileExistsError(a.out)
    checks=[]
    def ck(name,b):
        checks.append({'name':name,'passed':bool(b)})
        if not b:raise AssertionError(name)
    for x in [F(0),F(1,3),F(2),F(9919,1000),F(1,10**60),F(-1,3)]:
        ck('directed interval '+str(x),down(x)<=x<=up(x))
        if x>=0:ck('directed sqrt '+str(x),sqrtlo(x)**2<=x<=sq(x)**2)
    def ca(a,b):return (a[0]+b[0],a[1]+b[1])
    def cm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def cs(a,t):return (a[0]*t,a[1]*t)
    for r in [F(1,3),F(7,10),F(7)]:
        ww=[(F(1),F(0)),(F(1),-r)]
        for n in range(1,12):ww.append(ca(ww[-1],cs(ww[-2],-r*r/F((2*n-1)*(2*n+1)))))
        for n in range(13):
            po=(F(1),F(0));summ=(F(0),F(0))
            for j in range(n+1):
                c=F(2**j*math.factorial(n)*math.factorial(2*n-j),math.factorial(n-j)*math.factorial(2*n)*math.factorial(j))
                summ=ca(summ,cs(po,c));po=cm(po,(F(0),-r))
            ck('complete normalized Hankel polynomial n='+str(n)+' r='+str(r),summ==ww[n])
    # Complete signed Laurent multiplication; negative powers participate.
    aa=lambda n:F(math.comb(2*n,n),4**n)
    def mul(a,b):
        c={}
        for i,x in a.items():
            for j,y in b.items():c[i+j]=c.get(i+j,F(0))+x*y
        return {k:v for k,v in c.items() if v}
    P3={3:F(5,16),1:F(3,16),-1:F(3,16),-3:F(5,16)};P32=mul(P3,P3)
    for n in [0,1,2,3,36,118,123,124,125,128,255]:
        pn={n-2*j:aa(j)*aa(n-j) for j in range(n+1)};prod=mul(P32,pn)
        ck('Laurent full support n='+str(n),max(prod)==n+6 and min(prod)==-n-6)
        ck('Schwarz reflection n='+str(n),all(prod[k]==prod[-k] for k in prod))
        if n<125:ck('no high source output for n='+str(n),not any(k>=131 for k in prod))
        if n==125:ck('first nonzero high source is retained',prod[131]>0)
    for k in [1,2,3,36,130,258]:
        for s in [F(0),F(1,100),F(-1,100)]:
            r0=F(7)
            exact=sum(F(math.comb(k,j),j+1)*r0**(k-j)*s**(j+1) for j in range(k+1))
            ck('entire finite root path k='+str(k)+' s='+str(s),exact==((r0+s)**(k+1)-r0**(k+1))/F(k+1))
    # Positive 2x2 comparison resolvent in the original unweighted components.
    parent=Path(__file__).resolve().parent.parent/'inputs/abel_high.json';j=json.loads(parent.read_text())
    Z=[[val(x) for x in row] for row in j['block_error_after_triangular_inverse']]
    aa0,bb=Z[0];cc,dd=Z[1];det=(1-aa0)*(1-dd)-bb*cc
    N=[[(1-dd)/det,bb/det],[cc/det,(1-aa0)/det]];MM=[[1-aa0,-bb],[-cc,1-dd]]
    for i in range(2):
        for l in range(2):
            ck('positive resolvent entry '+str((i,l)),N[i][l]>=0)
            ck('exact resolvent inverse '+str((i,l)),sum(N[i][k]*MM[k][l] for k in range(2))==int(i==l))
    for s,t in [(F(2),F(3)),(F(9917,1000),F(9919,1000))]:
        for n in [1,2,5,20]:ck('symmetric Laurent L2 radius monotonic n='+str(n),s**(2*n)+s**(-2*n)<t**(2*n)+t**(-2*n))
    # k^0,k^1,k^2 infinite moments: exact first-difference recurrence verifies the rational sums.
    for z in [F(1,2),F(9,10)]:
        for N0 in [0,1,131]:
            def moment(N,p):
                if p==0:return z**N/(1-z)
                if p==1:return z**N*(F(N)/(1-z)+z/(1-z)**2)
                return z**N*(F(N*N)/(1-z)+2*N*z/(1-z)**2+z*(1+z)/(1-z)**3)
            for p0 in range(3):ck('whole moment recurrence '+str((z,N0,p0)),moment(N0,p0)-moment(N0+1,p0)==N0**p0*z**N0)
    a.out.mkdir(parents=True,exist_ok=True)
    obj={'scope':'EXACT_FINITE_IMPLEMENTATION_CHECKS_ONLY','checks':checks,'count':len(checks),'all_pass':all(t['passed'] for t in checks),'independent_PDE_audit':False,'parent_sha256':hashlib.sha256(parent.read_bytes()).hexdigest()}
    (a.out/'identity_checks.json').write_text(json.dumps(obj,indent=2)+'\n');print('EXACT_FINITE_CHECKS',len(checks),'PASS');print('NOT_AN_INDEPENDENT_PDE_AUDIT')
if __name__=='__main__':main()
