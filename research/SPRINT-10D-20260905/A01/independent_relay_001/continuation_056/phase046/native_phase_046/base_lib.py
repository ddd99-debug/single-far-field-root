"""AUTHOR EXPLORATION, not an interval certificate or infinite-tail theorem.
Actual first-field second-order trace forcing; no arbitrary loads substituted.
"""
from pathlib import Path
from decimal import Decimal as D,getcontext
import importlib.util,json,time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
spec=importlib.util.spec_from_file_location('r17c2',p/'rad.py');rad=importlib.util.module_from_spec(spec);spec.loader.exec_module(rad)
getcontext().prec=300
a,b=rad.A,rad.B;eps=D('.1');zero=D(0)
class Z:
    def __init__(self,r=0,i=0):
        if isinstance(r,Z):self.r,self.i=r.r,r.i
        else:self.r,self.i=D(r),D(i)
    def __add__(x,y):y=Z(y);return Z(x.r+y.r,x.i+y.i)
    __radd__=__add__
    def __neg__(x):return Z(-x.r,-x.i)
    def __sub__(x,y):return x+-Z(y)
    def __rsub__(x,y):return Z(y)+-x
    def __mul__(x,y):y=Z(y);return Z(x.r*y.r-x.i*y.i,x.r*y.i+x.i*y.r)
    __rmul__=__mul__
    def __truediv__(x,y):
        y=Z(y);dd=y.r*y.r+y.i*y.i
        return Z((x.r*y.r+x.i*y.i)/dd,(x.i*y.r-x.r*y.i)/dd)
    def mag(x):return (x.r*x.r+x.i*x.i).sqrt()
    def out(x):return [str(x.r),str(x.i)]
def solve(mat,gs):
    n=len(mat);m=len(gs);aa=[mat[j][:]+[g[j] for g in gs] for j in range(n)]
    for j in range(n):
        z=max(range(j,n),key=lambda i:abs(aa[i][j]));aa[z],aa[j]=aa[j],aa[z];pv=aa[j][j];assert pv
        for i in range(j+1,n):
            f=aa[i][j]/pv
            if f:
                for c in range(j,n+m):aa[i][c]-=f*aa[j][c]
    hs=[]
    for ph in range(m):
        h=[zero]*n
        for j in range(n-1,-1,-1):h[j]=(aa[j][n+ph]-sum(aa[j][c]*h[c] for c in range(j+1,n)))/aa[j][j]
        hs.append(h)
    return hs
class Eq:
    def __init__(s,N):
        s.N=N;s.lim=2*N+20
        s.ja,s.ya=rad.jy(a,s.lim);s.jb,s.yb=rad.jy(b,s.lim)
        s.E=[Z(jb,yb)/Z(ja,ya) for ja,ya,jb,yb in zip(s.ja,s.ya,s.jb,s.yb)]
        s.E[0]=Z(a/b);s.E[3]=Z((a/b)**4*(15-6*b*b)/(15-6*a*a))
        s.al=-1/(a*b);s.be=-1/(b*b*s.E[3].r);s.ga=-1/(a*a)
        s.M=[rad.zmul_column(l) for l in range(s.lim+1)]
        s.f=[]
        for l in range(s.lim+1):
            z=Z(s.jb[l])-s.E[l]*s.ja[l]
            s.f.append(z*[Z(1),Z(0,1),Z(-1),Z(0,-1)][l%4]*(2*l+1))
        s.f[0]=s.f[3]=Z()
    def m(s,r,c):return s.M[c].get(r,zero)
    def entry(s,r,c,u):
        if r==0:return zero
        E=s.E;z=s.al*E[r].i if r==c else zero
        z+=eps*(s.al*E[r].r-s.be*E[c].r)*s.m(r,c)+u*(s.al*E[r].i+s.be*E[c].i)*s.m(r,c)
        z+=(u*u+eps*eps)*s.be*sum(s.m(r,j)*E[j].i*cc for j,cc in s.M[c].items())
        return z
    def rhs(s,r,u,f):
        return (s.al*f[r].i+u*s.be*sum(s.m(r,c)*f[c].i for c in range(max(0,r-3),r+4))-eps*s.be*sum(s.m(r,c)*f[c].r for c in range(max(0,r-3),r+4)))/s.ga
    def run(s,u,fs=None):
        if fs is None:fs=[s.f,[z*Z(0,-1) for z in s.f]]
        mat=[];gs=[[] for _ in fs]
        for n in range(s.N+1):
            r=n+3;diag=s.entry(r,n,u);row=[zero]*(s.N+1)
            for c in range(max(0,n-3),min(s.N,n+9)+1):row[c]=s.entry(r,c,u)/diag
            mat.append(row)
            for g,f in zip(gs,fs):g.append(s.rhs(r,u,f)/diag)
        hs=solve(mat,gs)
        C=[[sum(s.entry(r,c,u)*h[c] for c in range(min(s.N,r+6)+1))-s.rhs(r,u,f) for h,f in zip(hs,fs)] for r in [0,1,2]]
        return hs,C
def det(C):return C[1][0]*C[2][1]-C[1][1]*C[2][0]
