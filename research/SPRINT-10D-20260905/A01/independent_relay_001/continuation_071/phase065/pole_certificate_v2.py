from pathlib import Path
from fractions import Fraction as F
from math import factorial
import json,datetime
P=Path(__file__).resolve().parent
PREC=80; SCALE=10**PREC
def ceildiv(a,b):return -((-a)//b)
class I:
    def __init__(self,a,b=None,raw=False):
        if raw:self.a,self.b=int(a),int(b)
        else:
            a=F(a);b=a if b is None else F(b)
            self.a=a.numerator*SCALE//a.denominator;self.b=ceildiv(b.numerator*SCALE,b.denominator)
        assert self.a<=self.b
    def __add__(self,o):
        o=iv(o);return I(self.a+o.a,self.b+o.b,True)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a,True)
    def __sub__(self,o):return self+-iv(o)
    def __rsub__(self,o):return iv(o)+-self
    def __mul__(self,o):
        o=iv(o);v=[self.a*o.a,self.a*o.b,self.b*o.a,self.b*o.b]
        return I(min(v)//SCALE,ceildiv(max(v),SCALE),True)
    __rmul__=__mul__
    def inv(self):
        assert self.a*self.b>0,'division across zero'
        return I(SCALE*SCALE//self.b,ceildiv(SCALE*SCALE,self.a),True)
    def __truediv__(self,o):return self*iv(o).inv()
    def __rtruediv__(self,o):return iv(o)*self.inv()
    def __pow__(self,n):
        assert n>=0
        s=I(1)
        for _ in range(n):s=s*self
        return s
    def sq(self):
        if self.a<=0<=self.b:return I(0,ceildiv(max(self.a*self.a,self.b*self.b),SCALE),True)
        return I(min(self.a*self.a,self.b*self.b)//SCALE,ceildiv(max(self.a*self.a,self.b*self.b),SCALE),True)
    def out(self):return {'lo':fmt(self.a),'hi':fmt(self.b)}
    def absmax(self):return F(max(abs(self.a),abs(self.b)),SCALE)
def iv(x):return x if isinstance(x,I) else I(x)
def fmt(n):
    s='-' if n<0 else '';q=abs(n);return s+str(q//SCALE)+'.'+str(q%SCALE).zfill(PREC)
class C:
    def __init__(self,re=0,im=0):self.re,self.im=iv(re),iv(im)
    def __add__(self,o):o=cv(o);return C(self.re+o.re,self.im+o.im)
    __radd__=__add__
    def __neg__(self):return C(-self.re,-self.im)
    def __sub__(self,o):return self+-cv(o)
    def __rsub__(self,o):return cv(o)+-self
    def __mul__(self,o):o=cv(o);return C(self.re*o.re-self.im*o.im,self.re*o.im+self.im*o.re)
    __rmul__=__mul__
    def conj(self):return C(self.re,-self.im)
    def __truediv__(self,o):
        o=cv(o);den=o.re.sq()+o.im.sq();return self*o.conj()*C(den.inv())
    def out(self):return {'re':self.re.out(),'im':self.im.out()}
def cv(x):return x if isinstance(x,C) else C(x)
def trig(x):
    x=iv(x);assert x.absmax()<=7
    ss=x;ts=x;cc=I(1);tc=I(1)
    for n in range(1,121):
        ts=ts*(-x*x)/(2*n*(2*n+1));ss+=ts
        tc=tc*(-x*x)/((2*n-1)*(2*n));cc+=tc
    # Lagrange remainders after degree241/240; either bounded by7^242/242! or7^241/241!.
    assert F(7**242,factorial(242))<F(1,SCALE)
    assert F(7**241,factorial(241))<F(1,SCALE)
    e=I(-1,1,True);return ss+e,cc+e
def expi(x):s,c=trig(x);return C(c,s)
def rootfun(x):s,c=trig(x);return (1+2*x*x)*s-x*c
lo=F(328,100);hi=F(329,100)
assert rootfun(I(lo)).a>0 and rootfun(I(hi)).b<0
for _ in range(160):
    mid=(lo+hi)/2;z=rootfun(I(mid))
    if z.a>0:lo=mid
    elif z.b<0:hi=mid
    else:raise AssertionError('root sign unresolved')
k=I(lo,hi)
def df(n):
    s=1
    for j in range(1,n+1,2):s*=j
    return s
def js(l,x):
    term=I(1);v=I(1)
    for m in range(1,121):
        term=term*(-x*x)/(2*m*(2*l+2*m+1));v+=term
    # Absolute remaining series bounded by twice first omitted term; x<=7, l>=0.
    err=F(7**242,2**121*factorial(121))
    den=1
    for j in range(1,122):den*=2*l+2*j+1
    err=2*err/den
    return x**l/df(2*l+1)*(v+I(-err,err))
def sh(x,N):
    a=[C(0,-1/x),C(-1/x,-1/(x*x))]
    for l in range(1,N):a.append(a[-1]*((2*l+1)/x)-a[-2])
    return a
N=30;ha=sh(k,N+1);hb=sh(2*k,N+1);phase=expi(k)
ip=[C(1),C(0,1),C(-1),C(0,-1)]
vals=[]
for mu in (1,-1):
    T=expi(2*k*mu);D=C(0,k*mu)*T
    for l in range(N+1):
        coef=(2*l+1)*(mu**l)*ip[l%4]*C(js(l,k))*phase/ha[l]
        T-=coef*hb[l]
        D-=coef*(F(l,2)*hb[l]-C(k)*hb[l+1])
    A=D+T*F(1,2);q=(T.conj()*A).re
    vals.append({'mu':mu,'T':T,'A':A,'q':q})
# All-mode tails: k<33/10, |h_l(2k)/h_l(k)|<=1/2 from the positive amplitude polynomial.
# |j_l(k)|<=3*k^l/(2l+1)!! for l>=31, and derivative ratio <=(3l+1)/4+k/2.
x=F(33,10);n=N+1
t0=F(3,2)*x**n/df(2*n-1)
ratio=x/F(2*n+1)
ET=t0/(1-ratio)
factor=lambda l:F(3*l+2,4)+x/2
a0=3*x**n/df(2*n-1)*factor(n)
aratio=ratio*factor(n+1)/factor(n)
EA=a0/(1-aratio)
assert ratio<F(1,10) and aratio<F(1,10)
out=[]
for v in vals:
    # l1 rectangle absolute bound is an upper bound for complex modulus.
    tbound=v['T'].re.absmax()+v['T'].im.absmax()
    abound=v['A'].re.absmax()+v['A'].im.absmax()
    eq=ET*abound+EA*tbound+ET*EA
    qfull=v['q']+I(-eq,eq)
    out.append({'mu':v['mu'],'finite_T':v['T'].out(),'finite_A':v['A'].out(),'finite_q':v['q'].out(),'full_q':qfull.out(),'q_error_bound':str(eq)})
diff=I(F(out[0]['full_q']['lo']),F(out[0]['full_q']['hi']))-I(F(out[1]['full_q']['lo']),F(out[1]['full_q']['hi']))
assert diff.a > I(F(-1081,1000)).a and diff.b < I(F(-1080,1000)).b
result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'arithmetic':'integer outward fixed-point intervals, scale10^80; no floating-point or mpmath','N':N,'root_bracket':{'lo':str(lo),'hi':str(hi)},'kappa_interval':k.out(),'root_uniqueness':'f decreases on[3.28,3.29] in(pi,3pi/2); first annular l1 positive root by f>0 on(0,pi)','tail_T':str(ET),'tail_A':str(EA),'values':out,'full_q_plus_minus_difference':diff.out(),'certified_coarse_difference':['-1.081','-1.080'],'status':'exact arithmetic output; analytic tail proof must accompany any mathematical acceptance'}
(P/'pole_certificate_v2.json').write_bytes(json.dumps(result,indent=2).encode('utf8'))
print(json.dumps(result))
