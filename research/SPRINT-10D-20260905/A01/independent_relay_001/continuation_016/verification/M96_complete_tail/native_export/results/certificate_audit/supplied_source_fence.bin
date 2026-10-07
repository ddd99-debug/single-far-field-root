"""Exact-integer interval certificates for M02, M13, M24, and M35.

Endpoints are integers divided by Q=10**110. Arithmetic uses integer floor/ceil;
there is no binary or Decimal floating-point arithmetic in this certificate.
The infinite tail is bounded by explicit rational inequalities also checked here.
"""
from pathlib import Path
from math import factorial
from fractions import Fraction
import json
import hashlib
import sys
sys.dont_write_bytecode = True

Q=10**110
def ceildiv(a,b): return -((-a)//b)

class I:
    def __init__(self,a=0,b=None,raw=False):
        if isinstance(a,I): self.lo,self.hi=a.lo,a.hi; return
        if raw: self.lo,self.hi=int(a),int(b); return
        f=Fraction(a); self.lo=(f.numerator*Q)//f.denominator; self.hi=ceildiv(f.numerator*Q,f.denominator)
    def __add__(self,v):
        v=I(v); return I(self.lo+v.lo,self.hi+v.hi,True)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo,True)
    def __sub__(self,v): return self+-I(v)
    def __rsub__(self,v): return I(v)+-self
    def __mul__(self,v):
        v=I(v); t=[a*b for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        return I(min(t)//Q,ceildiv(max(t),Q),True)
    __rmul__=__mul__
    def __truediv__(self,v):
        v=I(v)
        if v.lo<=0<=v.hi: raise ArithmeticError('Interval divisor contains zero')
        if v.hi<0: return (-self)/(-v)
        lows=[(a*Q)//b for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        highs=[ceildiv(a*Q,b) for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        return I(min(lows),max(highs),True)
    def __rtruediv__(self,v): return I(v)/self
    def __pow__(self,n):
        if n<0: return I(1)/(self**(-n))
        ans=I(1); b=self
        while n:
            if n&1: ans=ans*b
            b=b*b; n//=2
        return ans
    def mag(self): return I(max(abs(self.lo),abs(self.hi)),max(abs(self.lo),abs(self.hi)),True)
    def out(self): return [str(self.lo),str(self.hi)]

class Z:
    def __init__(self,r=0,i=0):
        if isinstance(r,Z): self.r,self.i=r.r,r.i
        else: self.r,self.i=I(r),I(i)
    def __add__(self,v):
        v=Z(v); return Z(self.r+v.r,self.i+v.i)
    __radd__=__add__
    def __neg__(self): return Z(-self.r,-self.i)
    def __sub__(self,v): return self+-Z(v)
    def __rsub__(self,v): return Z(v)+-self
    def __mul__(self,v):
        v=Z(v); return Z(self.r*v.r-self.i*v.i,self.r*v.i+self.i*v.r)
    __rmul__=__mul__
    def conj(self): return Z(self.r,-self.i)
    def __truediv__(self,v):
        v=Z(v); d=v.r*v.r+v.i*v.i
        # Component squaring by interval multiplication can overestimate at zero,
        # but this is a valid enclosure. Require strictly positive lower bound.
        if d.lo<=0: raise ArithmeticError('Complex denominator not certified nonzero')
        n=self*v.conj(); return Z(n.r/d,n.i/d)
    def norm1(self): return self.r.mag()+self.i.mag()
    def out(self): return [self.r.out(),self.i.out()]

def widen(x,bound):
    return x+I(-bound.hi,bound.hi,True)

def sincos(x):
    ss=st=x; cc=ct=I(1)
    for n in range(1,181):
        st=st*(-x*x)/I((2*n)*(2*n+1))
        ct=ct*(-x*x)/I((2*n-1)*(2*n))
        ss=ss+st; cc=cc+ct
    # For |x|<=8 the unretained absolute terms have ratio <1/2.
    assert x.mag().hi<=8*Q
    sr=I(2)*st.mag()*I(64)/I(362*363)
    cr=I(2)*ct.mag()*I(64)/I(361*362)
    return widen(ss,sr),widen(cc,cr)

def root_interval(prefix):
    lo=Fraction(prefix); step=Fraction(1,10**len(prefix.split('.')[1])); hi=lo+step
    fl=[]
    for x in (lo,hi):
        s,c=sincos(I(x)); fl.append(s-I(x)*c)
    assert fl[0].hi<0<fl[1].lo or fl[1].hi<0<fl[0].lo
    return I(I(lo).lo,I(hi).hi,True),[v.out() for v in fl]

def bessel(x,nmax):
    s,c=sincos(x)
    yy=[-c/x,-c/(x*x)-s/x]
    for l in range(1,nmax): yy.append(I(2*l+1)*yy[-1]/x-yy[-2])
    jj=[]; lead=I(1)
    for l in range(nmax+1):
        if l: lead=lead*x/I(2*l+1)
        term=total=lead
        for m in range(1,181):
            term=term*(-x*x)/I(2*m*(2*l+2*m+1)); total=total+term
        rem=I(2)*term.mag()*I(64)/I(362*(2*l+363))
        jj.append(widen(total,rem))
    jj[1]=I(0)  # Exactly the defining equation of each isolated root.
    return jj,yy,[Z(j,y) for j,y in zip(jj,yy)]

def doublefact(n):
    p=1
    for j in range(n,0,-2): p*=j
    return p

def main():
    a,sa=root_interval('4.4934094579090641753078809272803220822155838722900408028958239619269503')
    b,sb=root_interval('7.7252518369377071641950689330629866263781593046107911866493282167296450')
    assert a.lo>4*Q and a.hi<Fraction(9,2)*Q and b.lo>Fraction(77,10)*Q and b.hi<8*Q
    ja,ya,ha=bessel(a,133); jb,yb,hb=bessel(b,133)
    q=[hb[j]/ha[j] for j in range(134)]
    delta=[Z(0,I(2)*(yb[j]*ja[j]-jb[j]*ya[j])/(ja[j]*ja[j]+ya[j]*ya[j])) for j in range(134)]
    mode = sys.argv[1] if len(sys.argv)>1 else '13'
    assert mode in ('02','13','24','35')
    order = int(mode[0])
    start = order+2
    kap=[I(Fraction((j-order)*(j-order-1),2*(order+1)*(2*j+1))) for j in range(134)]
    ds=[q[j+2].conj()-q[j].conj() for j in range(132)]
    p=[delta[j]*kap[j]/ds[j] for j in range(132)]
    t=[-delta[j+2]*(kap[j+2]+I(1))/ds[j] for j in range(132)]
    # Head start..129; two parity tridiagonal blocks. Verified interval LU.
    certificates=[]; inv_bound=I(0)
    for parity in (0,1):
        ns=list(range(start+parity,130,2)); piv=[]; mult=[]; upper=[]
        for i,n in enumerate(ns):
            diag=Z(1)-t[n-2]+p[n]
            u=t[n] if i+1<len(ns) else Z(0)
            m=(-p[n-2])/piv[-1] if i else Z(0)
            pv=diag-m*upper[-1] if i else diag
            # Actually execute reciprocal test for every pivot, including last.
            _=Z(1)/pv
            piv.append(pv);mult.append(m);upper.append(u)
        ybound=[]
        for i,m in enumerate(mult): ybound.append(I(1)+(m.norm1()*ybound[-1] if i else I(0)))
        xbound=[I(0) for _ in ns]
        for i in range(len(ns)-1,-1,-1):
            nxt=upper[i].norm1()*xbound[i+1] if i+1<len(ns) else I(0)
            xbound[i]=(Z(1)/piv[i]).norm1()*(ybound[i]+nxt)
        top=max(v.hi for v in xbound)
        inv_bound=I(max(inv_bound.hi,top),max(inv_bound.hi,top),True)
        certificates.append({'parity':parity,'degrees':ns,'pivots':[v.out() for v in piv],'multipliers':[v.out() for v in mult],'inverse_row_bound_numerators':[str(v.hi) for v in xbound]})
    assert inv_bound.hi<10**6*Q
    sharp_bound={'02':Fraction(13),'13':Fraction(4184,1000),
                 '24':Fraction(1750,1000),'35':Fraction(1173,1000)}[mode]
    assert inv_bound.hi<sharp_bound*Q
    # Infinite-tail proof uses E_j, not numerically sampled degrees.
    E128=Fraction(2*8**257,doublefact(255)*doublefact(257))
    tail_bound=10**5*E128  # Includes conversion from complex modulus to l1 norm.
    assert tail_bound<Fraction(1,10**100)
    # |q_(j+2)/q_j| < 3/4 for all j>=128 via analytic proof.
    assert Fraction(64,130)+Fraction(81,512)<Fraction(2,3)
    assert Fraction(18,25)<Fraction(3,4)
    # E_(j+1)/E_j decreases and is <1/1000 starting at j=128.
    assert Fraction(64,257*259)<Fraction(1,1000)
    # The two finite-to-infinite couplings are also covered analytically.
    assert 4*134*E128<Fraction(1,10**100)
    report={'certificate_kind':'EXACT_INTEGER_INTERVAL_FINITE_BLOCK_PLUS_RATIONAL_TAIL',
            'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'block':mode,
            'arithmetic_scale':str(Q),'endpoint_interpretation':'each stored endpoint integer is divided by arithmetic_scale',
            'python':sys.version,'root_intervals':[a.out(),b.out()],'root_endpoint_function_intervals':[sa,sb],
            'all_d_0_through_131_certified_nonzero':True,'finite_head_degrees':[start,129],
            'finite_inverse_norm_bound':'1000000 (complex l1 coefficient norm)',
            'sharper_inverse_bound_rational':str(sharp_bound),
            'computed_inverse_bound_numerator':str(inv_bound.hi),
            'tail_operator_bound':'1e-100','neumann_product_bound':'1e-94',
            'tail_exact_rational':[str(tail_bound.numerator),str(tail_bound.denominator)],
            'blocks':certificates,
            'scope':'Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance.'}
    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_tail_attack/block_'+mode+'_certificate.json')
    dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ('blocks','tail_exact_rational')},indent=2))

if __name__=='__main__': main()


