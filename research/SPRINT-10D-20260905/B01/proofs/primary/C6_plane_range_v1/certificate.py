"""Fixed-incidence annular range test. Exact fixed-grid rational interval arithmetic.
This is a focused mathematical computation, using only Python's standard library.
Every interval endpoint is an integer divided by 10**90. No floats enter proofs.
The analytic infinite-tail estimates are supplied separately in the proof.
"""
import json, math, hashlib
from pathlib import Path
SCALE=10**90
class I:
    __slots__=('lo','hi')
    def __init__(self,lo,hi=None,raw=False):
        self.lo=lo if raw else lo*SCALE
        self.hi=(lo if hi is None else hi) if raw else (lo if hi is None else hi)*SCALE
        assert self.lo<=self.hi
    @staticmethod
    def cast(x): return x if isinstance(x,I) else I(x)
    def __add__(self,x):
        x=I.cast(x);return I(self.lo+x.lo,self.hi+x.hi,True)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo,True)
    def __sub__(self,x):return self+-I.cast(x)
    def __rsub__(self,x):return I.cast(x)+-self
    def __mul__(self,x):
        x=I.cast(x);v=[self.lo*x.lo,self.lo*x.hi,self.hi*x.lo,self.hi*x.hi]
        return I(min(v)//SCALE,-((-max(v))//SCALE),True)
    __rmul__=__mul__
    def inv(self):
        assert self.lo*self.hi>0,'Interval division by possible zero'
        return I((SCALE*SCALE)//self.hi,-((-SCALE*SCALE)//self.lo),True)
    def __truediv__(self,x):
        x=I.cast(x);assert x.lo*x.hi>0
        vals=[(t*SCALE,u) for t in (self.lo,self.hi) for u in (x.lo,x.hi)]
        return I(min(t//u for t,u in vals),max(-((-t)//u) for t,u in vals),True)
    def __rtruediv__(self,x):return I.cast(x)*self.inv()
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        ans=I(1);x=self
        while n:
            if n&1:ans=ans*x
            n//=2
            if n:x=x*x
        return ans
    def sqrt(self):
        assert self.lo>=0
        low=math.isqrt(self.lo*SCALE);high=math.isqrt(self.hi*SCALE)
        if high*high<self.hi*SCALE:high+=1
        return I(low,high,True)
    def mag(self):return max(abs(self.lo),abs(self.hi))
    def lower_abs(self):return 0 if self.lo<=0<=self.hi else min(abs(self.lo),abs(self.hi))
    def bounds(self):
        def f(t):
            sign='-' if t<0 else '';t=abs(t)
            return sign+str(t//SCALE)+'.'+str(t%SCALE).zfill(90)
        return [f(self.lo),f(self.hi)]
    def widen(self,raw):return I(self.lo-raw,self.hi+raw,True)

def atan_inv(q,n=180):
    # Alternating-series remainder <= next term, enclosed symmetrically.
    ans=I(0)
    for m in range(n):ans+=I((-1)**m)/((2*m+1)*q**(2*m+1))
    err=I(1)/((2*n+1)*q**(2*n+1))
    return ans.widen(err.hi)

pi=16*atan_inv(5)-4*atan_inv(239)
# Machin's identity pi/4=4 atan(1/5)-atan(1/239); its range fixes the branch.
P=(-15+(160*pi*pi-375).sqrt())/4
a=-pi+(pi*pi+P).sqrt();b=a+2*pi;rho=a/b;sr=rho.sqrt()
kap=b*b*(15-a*a)/(a*a*(b*b-15))
assert a.lo>0 and a.hi<SCALE and b.lo>6*SCALE and b.hi<7*SCALE
assert rho.lo>SCALE//10 and rho.hi<11*SCALE//100
assert kap.lo>42*SCALE and kap.hi<43*SCALE

def sincos(x):
    st=x;ct=I(1);ss=st;cc=ct
    for m in range(1,100):
        st=st*(-x*x)/((2*m)*(2*m+1));ss+=st
        ct=ct*(-x*x)/((2*m-1)*(2*m));cc+=ct
    se=st*(-x*x)/(200*201);ce=ct*(-x*x)/(199*200)
    return ss.widen(se.mag()),cc.widen(ce.mag())

def js(l,x):
    # Positive magnitude first term times alternating series. For x=a,b<7
    # the terms have decreasing magnitude after the first 25; at m=99 this
    # holds uniformly. The remainder is bounded by the next term.
    t=x**l
    for m in range(l+1):t/=2*m+1
    ans=t
    for m in range(1,100):
        t=t*(-x*x)/(2*m*(2*l+2*m+1));ans+=t
    nt=t*(-x*x)/(200*(2*l+201))
    return ans.widen(nt.mag())

def ys(n,x,ss,cc):
    v=[-cc/x,-cc/(x*x)-ss/x]
    for l in range(1,n-1):v.append((2*l+1)*v[-1]/x-v[-2])
    return v

def product_odd(n):return math.prod(range(1,n+1,2))
def matmul(A,B):
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))),I(0)) for j in range(len(B[0]))] for i in range(len(A))]
def transpose(A):return [list(v) for v in zip(*A)]
def inverse(A):
    n=len(A);v=[row[:]+[I(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for p in range(n):
        q=max(range(p,n),key=lambda i:v[i][p].lower_abs())
        assert v[q][p].lower_abs()>0, ('pivot',p,[(i,v[i][p].bounds()) for i in range(p,min(p+2,n))])
        v[p],v[q]=v[q],v[p]
        pivot=v[p][p]
        v[p]=[x/pivot for x in v[p]]
        for i in range(n):
            if i==p:continue
            x=v[i][p]
            v[i]=[v[i][j]-x*v[p][j] for j in range(2*n)]
    return [row[n:] for row in v]

def norm_frob(A):
    # Upper bound by Frobenius norm, valid for every enclosed real matrix.
    return I(0,math.isqrt(sum(x.mag()**2 for row in A for x in row))+1,True)

def assert_lt(x,integer):assert x.hi<integer*SCALE,(x.bounds(),integer)

N=40;n=N+12
sa,ca=sincos(a)
# sin(b)=sin(a), cos(b)=cos(a), since b-a=2*pi exactly.
ya=ys(n,a,sa,ca);yb=ys(n,b,sa,ca)
ja=[js(l,a) for l in range(n)];jb=[js(l,b) for l in range(n)]
R=[];J=[]
for l in range(n):
    den=ja[l]*ja[l]+ya[l]*ya[l]
    R.append((jb[l]*ja[l]+yb[l]*ya[l])/den)
    J.append((yb[l]*ja[l]-jb[l]*ya[l])/den)
R[0]=rho;R[3]=-rho/kap;J[0]=J[3]=I(0)
X=[[I(0) for _ in range(n)] for _ in range(n)]
for l in range(n-1):X[l][l+1]=X[l+1][l]=I(l+1)/I((2*l+1)*(2*l+3)).sqrt()
X3=matmul(matmul(X,X),X)
M=[[(5*X3[i][j]-3*X[i][j])/2 for j in range(n)] for i in range(n)]
MI=[[M[i][j]*J[j] for j in range(n)] for i in range(n)]
MIM=matmul(MI,M)
weight=[sr**l for l in range(n)];weight=[x.inv() for x in weight]
AA=[[(I(int(i==j))*J[i]-kap*MIM[i][j]+(R[i]+kap*R[j])*M[i][j])*weight[i]*weight[j] for j in range(n)] for i in range(n)]
# Enforce the exact zero constant row already proved algebraically in C5.
AA[0]=[I(0) for _ in range(n)]
tqr=[];tqi=[]
for l in range(n):
    c=I(2*l+1).sqrt() # Orthonormal basis for (1/2) dmu: phi_l=sqrt(2l+1)P_l.
    re=-J[l]*ya[l]*c;im=-J[l]*ja[l]*c
    for _ in range(l%4):re,im=-im,re
    tqr.append(re);tqi.append(im)
f=[weight[i]*(tqi[i]+kap*sum((M[i][j]*tqr[j] for j in range(n)),I(0))) for i in range(n)]
f[0]=I(0)
A=[row[:N] for row in AA[:N+3]]
B=[row[N:N+9] for row in AA[:N+3]]
C=[row[:N] for row in AA[N+3:N+6]]
At=transpose(A);G=matmul(At,A);Gi=inverse(G);Q=matmul(Gi,At)
fl=[[x] for x in f[:N+3]];z=matmul(Q,fl);res=[[fl[i][0]-matmul([A[i]],z)[0][0]] for i in range(N+3)]
qbound=norm_frob(Q);bbound=norm_frob(B);cbound=norm_frob(C);fbound=norm_frob(fl)
reslower=max(x[0].lower_abs() for x in res)
assert_lt(qbound,10**6);assert_lt(bbound,1000);assert_lt(fbound,10**8)
assert cbound.hi<SCALE//(10**30)
assert reslower>10**5*SCALE
# Base facts for the analytic normalized-Neumann induction, degrees >=40.
base={}
for label,x,y in [('a',a,ya),('b',b,yb)]:
    u39=-y[39]*x**40/product_odd(77)
    u40=-y[40]*x**41/product_odd(79)
    ratio=u40/u39
    assert ratio.lo>SCALE//2 and ratio.hi<SCALE
    assert u40.lo>SCALE
    assert u40.hi<(101*SCALE//100 if label=='a' else 2*SCALE)
    base[label]={'u39':u39.bounds(),'u40':u40.bounds(),'ratio':ratio.bounds()}
# b<7 and rho>1/10 imply b/sqrt(rho)<23. A uniform plane-coefficient
# bound for l>=40 is F_l=2 sqrt(2l+1) 23^l/(2l+1)!!.
F40=2*I(81).sqrt()*23**40/product_odd(81)
assert F40.hi<SCALE//10000
# epsilon_l=2*7^(2l+1)/((2l+1)!!(2l-1)!!) bounds j_l/normalized scale.
e40=I(2)*7**81/(product_odd(81)*product_odd(79))
assert e40.hi<SCALE//(10**49)
result={'status':'EXACT_RATIONAL_INTERVAL_COMPUTATION_PASSED','scale':str(SCALE),'degree_cutoff':N,'scope':'Finite blocks, left inverse, nonzero least-squares residual and scalar base bounds only; the infinite-tail proof must be supplied separately.','constants':{k:v.bounds() for k,v in [('pi',pi),('a',a),('b',b),('rho',rho),('kappa',kap)]},'bounds':{'Q_frobenius':qbound.bounds(),'B_frobenius':bbound.bounds(),'C_frobenius':cbound.bounds(),'forcing_low_norm':fbound.bounds(),'residual_coordinate_lower':I(reslower,reslower,True).bounds(),'F40':F40.bounds(),'epsilon40':e40.bounds()},'normalized_neumann_base':base,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
