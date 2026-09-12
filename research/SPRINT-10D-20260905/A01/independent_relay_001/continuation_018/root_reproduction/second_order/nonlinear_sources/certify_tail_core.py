"""Directed-rounding finite core and exact-rational tail certificate.
Python standard library only. This is NOT an original-obstacle solution.
All Decimal interval operations enclose their exact real operations.
"""
from decimal import Decimal as D, localcontext, getcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
getcontext().prec=110
BASE=Path(__file__).resolve().parent
def down(fn):
    with localcontext() as c:c.rounding=ROUND_FLOOR; return +fn()
def up(fn):
    with localcontext() as c:c.rounding=ROUND_CEILING; return +fn()
class R:
    def __init__(self,lo=0,hi=None):
        if isinstance(lo,R):self.lo,self.hi=lo.lo,lo.hi;return
        self.lo=D(lo);self.hi=D(lo if hi is None else hi)
        assert self.lo<=self.hi
    def __add__(self,o):
        o=R(o);return R(down(lambda:self.lo+o.lo),up(lambda:self.hi+o.hi))
    __radd__=__add__
    def __neg__(self):return R(self.hi.copy_negate(),self.lo.copy_negate())
    def __sub__(self,o):return self+-R(o)
    def __rsub__(self,o):return R(o)+-self
    def __mul__(self,o):
        o=R(o)
        return R(min(down(lambda:a*b) for a in (self.lo,self.hi) for b in (o.lo,o.hi)),
                 max(up(lambda:a*b) for a in (self.lo,self.hi) for b in (o.lo,o.hi)))
    __rmul__=__mul__
    def inv(self):
        assert self.lo>0 or self.hi<0,("division contains zero",self.ser())
        return R(down(lambda:1/self.hi),up(lambda:1/self.lo))
    def __truediv__(self,o):return self*R(o).inv()
    def __rtruediv__(self,o):return R(o)*self.inv()
    def sq(self):
        lo=D(0) if self.lo<=0<=self.hi else min(down(lambda:self.lo*self.lo),down(lambda:self.hi*self.hi))
        return R(lo,max(up(lambda:self.lo*self.lo),up(lambda:self.hi*self.hi)))
    def norm(self):return max(abs(self.lo),abs(self.hi))
    def ser(self):return [str(self.lo),str(self.hi)]
class C:
    def __init__(self,re=0,im=0):
        if isinstance(re,C):self.re,self.im=re.re,re.im;return
        self.re,self.im=R(re),R(im)
    def __add__(self,o):
        o=C(o);return C(self.re+o.re,self.im+o.im)
    __radd__=__add__
    def __neg__(self):return C(-self.re,-self.im)
    def __sub__(self,o):return self+-C(o)
    def __rsub__(self,o):return C(o)+-self
    def __mul__(self,o):
        o=C(o);return C(self.re*o.re-self.im*o.im,self.re*o.im+self.im*o.re)
    __rmul__=__mul__
    def conj(self):return C(self.re,-self.im)
    def inv(self):
        den=self.re.sq()+self.im.sq()
        assert den.lo>0,("complex zero denominator",self.ser())
        return C(self.re/den,-self.im/den)
    def __truediv__(self,o):return self*C(o).inv()
    def norm(self):return up(lambda:self.re.norm()+self.im.norm())
    def ser(self):return {"re":self.re.ser(),"im":self.im.ser()}
I=C(0,1)
def rat(f):
    f=F(f);return R(f.numerator)/f.denominator
def df(n):
    ans=1
    for j in range(n,0,-2):ans*=j
    return ans
def sincos(x):
    x=R(x);sx=st=x;cx=ct=R(1);xx=x*x
    for m in range(1,180):
        st=st*(-xx)/((2*m)*(2*m+1))
        ct=ct*(-xx)/((2*m-1)*(2*m))
        sx=sx+st;cx=cx+ct
    rem=R("-1e-250","1e-250")
    return sx+rem,cx+rem
assert F(8**361,factorial(361))<F(1,10**250)
assert F(8**360,factorial(360))<F(1,10**250)
def point_sincos(x):
    sx=st=x;cx=ct=D(1)
    for m in range(1,220):
        st*=-x*x/D(2*m*(2*m+1));ct*=-x*x/D((2*m-1)*2*m)
        sx+=st;cx+=ct
    return sx,cx
def root(seed):
    x=D(seed)
    for _ in range(15):
        s,c=point_sincos(x);x-=(s-x*c)/(x*s)
    eps=D("1e-75")
    lo=down(lambda:x-eps);hi=up(lambda:x+eps)
    def val(y):
        s,c=sincos(R(y));return s-R(y)*c
    fl,fh=val(lo),val(hi)
    assert (fl.lo>0 and fh.hi<0) or (fl.hi<0 and fh.lo>0)
    return R(lo,hi),{"bracket":[str(lo),str(hi)],"F_left":fl.ser(),"F_right":fh.ser()}
a,ar=root("4.49");b,br=root("7.725")
assert D(4)<a.lo<a.hi<D("4.5")
assert D("7.7")<b.lo<b.hi<D(8)
def jy(x,nmax):
    s,c=sincos(x)
    ys=[-c/x,-c/(x*x)-s/x]
    for n in range(1,nmax):ys.append((2*n+1)*ys[-1]/x-ys[-2])
    js=[];pref=R(1)
    for n in range(nmax+1):
        if n:pref=pref*x/(2*n+1)
        term=total=R(1)
        for m in range(1,300):
            term=term*(-x*x)/(2*m*(2*n+2*m+1));total=total+term
        js.append(pref*(total+R("-1e-280","1e-280")))
    js[1]=R(0) # exactly sin(x)-x cos(x)=0 by definition of both isolated roots
    return js,ys
assert F(32**300,factorial(300)*3**300)*2<F(1,10**280)
J=64
ja,ya=jy(a,J+5);jb,yb=jy(b,J+5)
t=[C(jb[l],yb[l])/C(ja[l],ya[l]) for l in range(J+6)]
t[1]=C(yb[1]/ya[1],0)
cj=lambda j:rat(F(j*(j-1),2*j+1))
fj=[I/2*[C(1),-I,C(-1),I][j%4]*C(t[j].im)*C(ja[j],ya[j]) for j in range(J+6)]
w=[rat(F(16**l,factorial(l))) for l in range(J+8)]
lo=[];upper=[];rhs=[];diag=[]
for j in range(J+2):
    dj=t[j+2]-t[j].conj()+I*cj(j)*C(t[j].im)+I*cj(j+2)*C(t[j+2].im)
    dj.inv() # certified nonzero
    diag.append(dj)
    lo.append((-I*cj(j)*C(t[j].im)/dj)*C(w[j]/w[j+2]))
    upper.append((-I*(2+cj(j+2))*C(t[j+2].im)/dj)*C(w[j+4]/w[j+2]))
    rhs.append((fj[j]-fj[j+2])/dj/C(w[j+2]))
core=[C() for _ in range(J)];inv_norm=D(0);pivots=[]
for parity in (0,1):
    rows=list(range(parity,J,2));cp=[];yp=[];ybounds=[]
    for n,j in enumerate(rows):
        pivot=C(1) if n==0 else C(1)-lo[j]*cp[-1]
        ip=pivot.inv()
        yp.append((rhs[j] if n==0 else rhs[j]-lo[j]*yp[-1])*ip)
        cp.append(upper[j]*ip if n+1<len(rows) else C(0))
        bound=ip.norm() if n==0 else up(lambda:(1+lo[j].norm()*ybounds[-1])*ip.norm())
        ybounds.append(bound)
        pivots.append({"row":j,"pivot":pivot.ser(),"inverse_l1_bound":str(ip.norm())})
    xx=C();xn=D(0)
    for n in range(len(rows)-1,-1,-1):
        xx=yp[n]-cp[n]*xx;core[rows[n]]=xx
        xn=up(lambda:ybounds[n]+cp[n].norm()*xn)
        inv_norm=max(inv_norm,xn)
Cnorm=max(upper[J-2].norm(),upper[J-1].norm())
Lnorm=max(lo[J].norm(),lo[J+1].norm())
# Exact all-order analytic constants, proved in the accompanying markdown.
eta,U=F(99,100),F(8,5)
deltaY=F(32**(J+1),factorial(J+1)*df(2*J-1))/(1-F(64,6*(J+2)))
eps=F(100,99)*F(8**(2*J+1),df(2*J-1)*df(2*J+1))
assert deltaY<F(1,100)
assert 1+F(64,127)+F(1,100)<U
assert eps<F(1,10**90)
rho_upper=F(45,77)
Re_ratio=(U/eta)**2*rho_upper**2*(1+eps*eps)**2
assert Re_ratio<F(9,10)
q=F(40000)*eps # L1 norm upper for every factorially weighted tail row
assert q<F(1,10**85)
Btail=F(1,10**12)
source_at_J=F(5,4)*(J+1)*(J+2)*F(1,2**J) # complex L1 norm, not just modulus
assert source_at_J<Btail
qD=rat(q).hi;Bt=rat(Btail).hi
MC=up(lambda:inv_norm*Cnorm)
block_delta=max(MC,up(lambda:Lnorm+qD))
assert block_delta<D("0.01")
x0=max(z.norm() for z in core)
den_interval=R(1)-R(MC)*R(Lnorm)/(R(1)-R(qD))
den=den_interval.lo
assert den>0
xcore=((R(x0)+R(MC)*R(Bt)/(R(1)-R(qD)))/R(den)).hi
xtail=((R(Bt)+R(Lnorm)*R(xcore))/(R(1)-R(qD))).hi
core_error=(R(MC)*R(xtail)).hi
core_exact=[]
for j,z in enumerate(core):
    err=R(-core_error,core_error)
    core_exact.append(C(z.re+err,z.im+err)*C(w[j+2]))
homogeneous=[]
weight_ratio=up(lambda:max(z.hi for z in w[2:J+2])/min(z.lo for z in w[2:J+2]))
for m in range(J):
    cc=lambda j:rat(F((j-m)*(j-m-1),(m+1)*(2*j+1)))
    ell={};uu={};Cu=D(0)
    for j in range(m,J):
        dd=t[j+2]-t[j].conj()+I*cc(j)*C(t[j].im)+I*cc(j+2)*C(t[j+2].im)
        dd.inv()
        ell[j]=(-I*cc(j)*C(t[j].im)/dd)*C(w[j]/w[j+2])
        u0=-I*(2+cc(j+2))*C(t[j+2].im)/dd
        uu[j]=u0*C(w[j+4]/w[j+2])
        if j>=J-2:Cu=max(Cu,u0.norm())
    Mw=D(0);invp=[]
    for first in (m,m+1):
        rows=list(range(first,J,2));cp=[];ybounds=[]
        for n,j in enumerate(rows):
            pivot=C(1) if n==0 else C(1)-ell[j]*cp[-1]
            ip=pivot.inv();invp.append(ip.norm())
            cp.append(uu[j]*ip if n+1<len(rows) else C())
            ybounds.append(ip.norm() if n==0 else up(lambda:(1+ell[j].norm()*ybounds[-1])*ip.norm()))
        xn=D(0)
        for n in range(len(rows)-1,-1,-1):
            xn=up(lambda:ybounds[n]+cp[n].norm()*xn);Mw=max(Mw,xn)
    Mu=up(lambda:Mw*weight_ratio)
    neumann=max(up(lambda:Mu*Cu),qD)
    assert neumann<D('0.01')
    homogeneous.append({'lower_order_m':m,'core_rows':J-m,'all_pivots_exclude_zero':True,
                        'max_inverse_pivot_l1':str(max(invp)),'weighted_core_inverse_bound':str(Mw),
                        'unweighted_core_inverse_bound':str(Mu),'unweighted_core_to_tail_bound':str(Cu),
                        'unweighted_block_perturbation_bound':str(neumann)})
assert inv_norm<D(20324) and Cnorm<D('7e-103') and Lnorm<D('5e-100')
assert qD<D('4e-96') and block_delta<D('4e-96')
assert max(D(z['unweighted_block_perturbation_bound']) for z in homogeneous)<D('1e-78')
report={"scope":"Finite core interval inverse plus complete analytic weighted-tail certificate; original target not solved",
        "precision":getcontext().prec,"J":J,"weight":"w_l=16^l/l!",
        "a":ar,"b":br,"root_definition":"first two roots of sin(x)-x cos(x), in (pi,3pi/2),(2pi,5pi/2)",
        "all_core_pivots_exclude_zero":True,"core_inverse_l1_bound":str(inv_norm),
        "core_to_tail_norm":str(Cnorm),"tail_to_core_norm":str(Lnorm),
        "tail_row_norm_upper":str(qD),"preconditioned_perturbation_norm_upper":str(block_delta),
        "weighted_tail_solution_bound":str(xtail),"weighted_core_correction_bound":str(core_error),
        "Y_relative_remainder_exact":str(deltaY),"epsilon_J_exact":str(eps),
        "Re_t_ratio_upper_exact":str(Re_ratio),"tail_source_bound":str(Btail),
        "H2_through_H65_enclosures":[{"index":j+2,"enclosure":z.ser()} for j,z in enumerate(core_exact)],
        "pivots":pivots,"homogeneous_sectors_m_0_through_63":homogeneous,
        "max_homogeneous_block_perturbation":str(max(D(z['unweighted_block_perturbation_bound']) for z in homogeneous)),
        "all_assertions_passed":True}
(BASE/"TAIL_CORE_CERTIFICATE.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
short={k:report[k] for k in ["scope","precision","J","all_core_pivots_exclude_zero","core_inverse_l1_bound",
"core_to_tail_norm","tail_to_core_norm","tail_row_norm_upper","preconditioned_perturbation_norm_upper",
"weighted_tail_solution_bound","weighted_core_correction_bound","max_homogeneous_block_perturbation","all_assertions_passed"]}
print(json.dumps(short,indent=2))
