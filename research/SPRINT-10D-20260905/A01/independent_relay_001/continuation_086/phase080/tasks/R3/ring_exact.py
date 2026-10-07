"""Exact Q(sqrt(2),i) return test. Standard library only; no physical simulation."""
from fractions import Fraction as F
import json
from pathlib import Path

class Q:
    def __init__(self,a=0,b=0):
        if isinstance(a,Q): self.a,self.b=a.a,a.b
        else: self.a,self.b=F(a),F(b)
    def __add__(self,o):
        o=Q(o);return Q(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return Q(-self.a,-self.b)
    def __sub__(self,o):return self+-Q(o)
    def __rsub__(self,o):return Q(o)+-self
    def __mul__(self,o):
        o=Q(o);return Q(self.a*o.a+2*self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def inv(self):
        den=self.a*self.a-2*self.b*self.b
        assert den
        return Q(self.a/den,-self.b/den)
    def __truediv__(self,o):return self*Q(o).inv()
    def __rtruediv__(self,o):return Q(o)*self.inv()
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        ans=Q(1)
        for _ in range(n):ans=ans*self
        return ans
    def __eq__(self,o):
        o=Q(o);return self.a==o.a and self.b==o.b
    def __bool__(self):return bool(self.a or self.b)
    def approx(self):return float(self.a)+2**.5*float(self.b)
    def data(self):return {'rational':str(self.a),'sqrt2':str(self.b),'approx':self.approx()}

class C:
    def __init__(self,a=0,b=0):
        if isinstance(a,C):self.re,self.im=a.re,a.im
        else:self.re,self.im=Q(a),Q(b)
    def __add__(self,o):
        o=C(o);return C(self.re+o.re,self.im+o.im)
    __radd__=__add__
    def __neg__(self):return C(-self.re,-self.im)
    def __sub__(self,o):return self+-C(o)
    def __rsub__(self,o):return C(o)+-self
    def __mul__(self,o):
        o=C(o);return C(self.re*o.re-self.im*o.im,self.re*o.im+self.im*o.re)
    __rmul__=__mul__
    def inv(self):
        den=self.re*self.re+self.im*self.im
        return C(self.re/den,-self.im/den)
    def __truediv__(self,o):return self*C(o).inv()
    def __rtruediv__(self,o):return C(o)*self.inv()
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        ans=C(1)
        for _ in range(n):ans=ans*self
        return ans
    def __eq__(self,o):
        o=C(o);return self.re==o.re and self.im==o.im
    def data(self):return {'real':self.re.data(),'imag':self.im.data()}

i=C(0,1)
rt=C(Q(0,1))
def radial(r):
    L=i/r-1/r**2
    M=-1/r**2-3*i/r**3+3/r**4
    N=-i/r**3+6/r**4+15*i/r**5-15/r**6
    O=1/r**4+10*i/r**5-45/r**6-105*i/r**7+105/r**8
    return L,M,N,O
L,M,N,O=radial(rt)
L0,M0,N0,O0=radial(C(1))

# Ring radius R=1, test point z=1. Source values divided by p(0,0,1)
# are A (sum of the three ring poles) and B (central pole).
# All quantities below are exact despite the omitted exp phases in A,B.
c=C(F(1,2),Q(-1,F(1,2)))
h=L+M/2-L0
K=N
v=h-(1-i)*c
den=(v/K).im
assert den
gamma=Q(1)/den
w=C(gamma)/K
A=w/(1-c*w)
B=-1-A
D=1+c*A
H=A*(L+M/2)+B*L0
T=-A*K  # U_xxx-3 U_xyy, divided by the incident value
assert (1+A+B)==0
assert (H/D).im==0
assert (T/D).im==0

# The symmetry forces U_x=U_y=U_xz=U_yz=0. Along y=0 a zero graph
# has z=1+a*x^2+b*x^3+c4*x^4+... .
a=-H/(2*D)
# The C3 cubic harmonic has U_xxx=T/4, since its x^3 coefficient
# and x*y^2 coefficient are in ratio -1:3.
b=-T/(24*D)
assert a.im==0 and b.im==0
X4=A*(3*M+3*N+F(3,8)*O)+B*3*M0
XXZ=A*(M+N/2)+B*M0
ZZ=-1+A*(L+M)+B*(L0+M0)
Q4=(X4/24+a*XXZ/2+a*a*ZZ/2)/D
assert Q4.im != 0
critical_A=-1/c
critical_D=1+c*critical_A
critical_H=1-i+h*critical_A
assert critical_D==0 and critical_H!=0

# Independent exact verification: expand the original four complete kernels
# along the real graph, using formal sqrt/exp and reciprocal series.
# This does not reuse the differentiated tensor formulas.
ORDER=4
def ser(a=0):return [C(a)]+[C(0) for _ in range(ORDER)]
def sadd(a,b):return [x+y for x,y in zip(a,b)]
def sscale(a,b):return [x*b for x in a]
def smul(a,b):
    ans=ser()
    for j in range(ORDER+1):
        for l in range(ORDER+1-j):ans[j+l]=ans[j+l]+a[j]*b[l]
    return ans
def spow(a,n):
    ans=ser(1)
    for _ in range(n):ans=smul(ans,a)
    return ans
def sexp_zero(a):
    assert a[0]==0
    ans=ser();fac=1
    for j in range(ORDER+1):
        if j:fac*=j
        ans=sadd(ans,sscale(spow(a,j),F(1,fac)))
    return ans
def ssqrt(a,root):
    assert a[0]==root*root
    v=sscale(a,1/(root*root));v[0]=v[0]-1
    ans=ser();coef=F(1)
    for j in range(ORDER+1):
        if j:coef*=F(3-2*j,2*j)
        ans=sadd(ans,sscale(spow(v,j),coef))
    return sscale(ans,root)
def sinv(a):
    v=sscale(a,1/a[0]);v[0]=v[0]-1
    ans=ser()
    for j in range(ORDER+1):ans=sadd(ans,sscale(spow(v,j),(-1)**j))
    return sscale(ans,1/a[0])
real_c4=C(-Q4.re)
delta=[C(0),C(0),a,b,real_c4]
zs=sadd(ser(1),delta)
xseries=[C(0),C(1),C(0),C(0),C(0)]
def source_ratio(cx,cy2,rbase):
    xs=sadd(xseries,ser(-cx))
    rsq=sadd(sadd(smul(xs,xs),smul(zs,zs)),ser(cy2))
    rs=ssqrt(rsq,rbase)
    dr=sadd(rs,ser(-rbase))
    return sscale(smul(sexp_zero(sscale(dr,i)),sinv(rs)),rbase)
full=sexp_zero(sscale(delta,i))
for cx,cy2 in [(F(1),F(0)),(F(-1,2),F(3,4)),(F(-1,2),F(3,4))]:
    full=sadd(full,sscale(source_ratio(cx,cy2,rt),A/3))
full=sadd(full,sscale(source_ratio(F(0),F(0),C(1)),B))
assert all(full[j]==0 for j in range(4))
assert full[4]/D==C(0,Q4.im)

# Elimination polynomial for the three-pole impossibility: exact coefficients
# of 15(1-t)^2(1+t)+(3t^2-1)(6-5t).
def pmul(a,b):
    ans=[F(0)]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for l,y in enumerate(b):ans[j+l]+=x*y
    return ans
p1=[15*x for x in pmul(pmul([1,-1],[1,-1]),[1,1])]
p2=pmul([-1,0,3],[6,-5])
eliminate=[p1[j]+p2[j] for j in range(4)]
assert eliminate==[9,-10,3,0]
out={
 'scope':'Exact algebraic source-return diagnostic; not a passive density solve or scattering simulation.',
 'three_ring_elimination':list(map(str,eliminate)),
 'four_source_A':A.data(),'four_source_B':B.data(),
 'nonzero_normal_derivative_D':D.data(),
 'quadratic_graph_a':a.data(),'cubic_graph_b':b.data(),
 'quartic_normalized_residual':Q4.data(),
 'repair_denominator_Im_v_over_N':den.data(),
 'critical_normal_quadratic_H':critical_H.data(),
 'direct_kernel_taylor_first_four_coefficients_zero':all(full[j]==0 for j in range(4)),
 'direct_kernel_taylor_order4_divided_by_D':(full[4]/D).data(),
 'all_assertions_passed':True,
}
Path(__file__).with_name('ring_exact.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
