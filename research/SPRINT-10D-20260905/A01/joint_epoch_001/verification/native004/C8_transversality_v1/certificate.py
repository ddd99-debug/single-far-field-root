"""Fixed-incidence annular range test. Exact fixed-grid rational interval arithmetic.
This is a focused mathematical computation, using only Python's standard library.
Every interval endpoint is an integer divided by 10**200. No floats enter proofs.
The analytic infinite-tail estimates are supplied separately in the proof.
"""
import json, math, hashlib
from pathlib import Path
SCALE=10**200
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
            return sign+str(t//SCALE)+'.'+str(t%SCALE).zfill(200)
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
def inverse(A,with_sign=False):
    n=len(A);sgn=1;v=[row[:]+[I(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for p in range(n):
        q=max(range(p,n),key=lambda i:v[i][p].lower_abs())
        assert v[q][p].lower_abs()>0, ('pivot',p,[(i,v[i][p].bounds()) for i in range(p,min(p+2,n))])
        v[p],v[q]=v[q],v[p]
        if p!=q:sgn=-sgn
        pivot=v[p][p]
        sgn*=1 if pivot.lo>0 else -1
        v[p]=[x/pivot for x in v[p]]
        for i in range(n):
            if i==p:continue
            x=v[i][p]
            v[i]=[v[i][j]-x*v[p][j] for j in range(2*n)]
    return ([row[n:] for row in v],sgn) if with_sign else [row[n:] for row in v]

def norm_frob(A):
    # Upper bound by Frobenius norm, valid for every enclosed real matrix.
    return I(0,math.isqrt(sum(x.mag()**2 for row in A for x in row))+1,True)

def assert_lt(x,integer):assert x.hi<integer*SCALE,(x.bounds(),integer)

N=60;n=N+12
sa,ca=sincos(a);ya=ys(n,a,sa,ca);yb=ys(n,b,sa,ca)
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
MIM=matmul([[M[i][j]*J[j] for j in range(n)] for i in range(n)],M)
w=[(sr**l).inv() for l in range(n)]
AR=[[(R[i]+kap*R[j])*M[i][j]*w[i]*w[j] for j in range(n)] for i in range(n)]
AI=[[-kap*MIM[i][j]*w[i]*w[j] for j in range(n)] for i in range(n)]
AD=[J[i]*w[i]*w[i] for i in range(n)]
tr=[];ti=[]
for l in range(n):
 c=I(2*l+1).sqrt();re=-J[l]*ya[l]*c;im=-J[l]*ja[l]*c
 for _ in range(l%4):re,im=-im,re
 tr.append(re);ti.append(im)
Mtr=[sum((M[i][j]*tr[j] for j in range(n)),I(0)) for i in range(n)]
Mti=[sum((M[i][j]*ti[j] for j in range(n)),I(0)) for i in range(n)]
def build(v):
 AA=[[(AD[i] if i==j else I(0))+v*AR[i][j]+v*v*AI[i][j] for j in range(N+9)] for i in range(N+6)]
 AA[0]=[I(0) for _ in range(N+9)]
 F=[[(ti[i]+kap*v*Mtr[i])*w[i],(-tr[i]+kap*v*Mti[i])*w[i]] for i in range(N+3)]
 F[0]=[I(0),I(0)]
 return AA,F
vlo=I(58658)/10000;vhi=I(58660)/10000;vref=(vlo+vhi)/2;vbox=I(vlo.lo,vhi.hi,True)
Abox,Fbox=build(vbox);Aref,Fref=build(vref)
Aref=[row[:N] for row in Aref[:N+3]]
At=transpose(Aref);Q=matmul(inverse(matmul(At,Aref)),At)
Qnorm=norm_frob(Q);assert_lt(Qnorm,2)
D=[[(vbox-vref)*(AR[i][j]+(vbox+vref)*AI[i][j]) for j in range(N)] for i in range(N+3)]
D[0]=[I(0) for _ in range(N)]
Dnorm=norm_frob(D)
QR=matmul(Q,[row[:N] for row in AR[:N+3]])
QI=matmul(Q,[row[:N] for row in AI[:N+3]])
QD=[[(vbox-vref)*(QR[i][j]+(vbox+vref)*QI[i][j]) for j in range(N)] for i in range(N)]
QDnorm=norm_frob(QD)
assert QDnorm.hi<SCALE//10,QDnorm.bounds()
Bnorm=norm_frob([row[N:N+9] for row in Abox[:N+3]])
Cnorm=norm_frob([row[:N] for row in Abox[N+3:N+6]])
assert_lt(Bnorm,100);assert Cnorm.hi<SCALE//(10**20)
# Fixed left-inverse chart. Every formula below is an exact finite matrix identity.
delta=vbox-vref
V=[[I(int(i==j))+delta*(QR[i][j]+(vbox+vref)*QI[i][j]) for j in range(N)] for i in range(N)]
Vi=inverse(V)
Vp=[[QR[i][j]+2*vbox*QI[i][j] for j in range(N)] for i in range(N)]
Fp=[[kap*Mtr[i]*w[i],kap*Mti[i]*w[i]] for i in range(N+3)];Fp[0]=[I(0),I(0)]
QFref=matmul(Q,Fref);QFp=matmul(Q,Fp)
QF=[[QFref[i][j]+delta*QFp[i][j] for j in range(2)] for i in range(N)]
Z=matmul(Vi,QF);VpZ=matmul(Vp,Z)
Zp=matmul(Vi,[[QFp[i][j]-VpZ[i][j] for j in range(2)] for i in range(N)])
Pr=[[I(int(i==j))-sum((Aref[i][k]*Q[k][j] for k in range(N)),I(0)) for j in range(N+3)] for i in [1,2]]
PG=matmul(Pr,transpose(Pr));PGdet=PG[0][0]*PG[1][1]-PG[0][1]*PG[1][0]
assert PGdet.lo>0,PGdet.bounds()
PFref=matmul(Pr,Fref);PFp=matmul(Pr,Fp)
PAR=matmul(Pr,[row[:N] for row in AR[:N+3]])
PAI=matmul(Pr,[row[:N] for row in AI[:N+3]])
PD=[[PAR[i][j]+(vbox+vref)*PAI[i][j] for j in range(N)] for i in range(2)]
PDp=[[PAR[i][j]+2*vbox*PAI[i][j] for j in range(N)] for i in range(2)]
PDZ=matmul(PD,Z);PDpZ=matmul(PDp,Z);PDZp=matmul(PD,Zp)
RR=[[PFref[i][j]+delta*PFp[i][j]-delta*PDZ[i][j] for j in range(2)] for i in range(2)]
RRp=[[PFp[i][j]-PDpZ[i][j]-delta*PDZp[i][j] for j in range(2)] for i in range(2)]
detp=RRp[0][0]*RR[1][1]+RR[0][0]*RRp[1][1]-RRp[0][1]*RR[1][0]-RR[0][1]*RRp[1][0]
assert detp.lower_abs()>0,detp.bounds()
entrylower=max(x.lower_abs() for row in RR for x in row)
assert entrylower>100*SCALE
Anorm=norm_frob([row[:N] for row in Abox[:N+3]])
Apnorm=norm_frob([[AR[i][j]+2*vbox*AI[i][j] for j in range(N)] for i in range(N+3)])
Vpnorm=norm_frob(Vp);Rnorm=norm_frob(RR);Rpnorm=norm_frob(RRp)
assert_lt(Anorm,10**6);assert_lt(Apnorm,10**6);assert_lt(Vpnorm,100)
assert_lt(norm_frob(Z),10**6);assert_lt(norm_frob(Zp),10**6)
assert_lt(Rnorm,10**6);assert_lt(Rpnorm,10**6)
assert detp.lo>3*10**10*SCALE
result={'A_norm_upper':Anorm.bounds(),'A_derivative_norm_upper':Apnorm.bounds(),'V_derivative_norm_upper':Vpnorm.bounds(),'R_norm_upper':Rnorm.bounds(),'R_derivative_norm_upper':Rpnorm.bounds(),'status':'EXACT_FINITE_RATIONAL_INTERVAL_COMPUTATION_PASSED','scope':'Finite reference-left-inverse compatibility chart has nonzero determinant derivative over the whole amplitude interval. The infinite Schur correction and its derivative have not yet been included.','parameter_interval':[vlo.bounds(),vhi.bounds()],'projection_row_gram_determinant':PGdet.bounds(),'compatibility_matrix':[[x.bounds() for x in row] for row in RR],'compatibility_matrix_derivative':[[x.bounds() for x in row] for row in RRp],'determinant_derivative':detp.bounds(),'entry_absolute_lower':I(entrylower,entrylower,True).bounds(),'Z_frobenius_upper':norm_frob(Z).bounds(),'Z_derivative_frobenius_upper':norm_frob(Zp).bounds(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
