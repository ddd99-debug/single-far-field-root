"""Independent R1 exact kernel-series reconstruction.

Four-entry Q-basis arithmetic and coefficient recurrences are independent of
R3's paired Q(sqrt2) arithmetic and binomial series implementation.
"""
from fractions import Fraction as F
from pathlib import Path
import json

def z(a=0,b=0,c=0,d=0): return tuple(map(F,(a,b,c,d)))
ZERO=z(); ONE=z(1); I=z(0,0,1); ROOT=z(0,1)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def sub(a,b): return add(a,neg(b))
def scale(a,q): return tuple(x*q for x in a)
def mul(a,b):
    out=[F(0)]*4
    for j,x in enumerate(a):
        for l,y in enumerate(b):
            r=(j%2)+(l%2); it=(j//2)+(l//2)
            factor=(2 if r==2 else 1)*(-1 if it==2 else 1)
            out[(r%2)+2*(it%2)]+=factor*x*y
    return tuple(out)
def inv(a):
    columns=[mul(a,z(*(1 if j==l else 0 for j in range(4)))) for l in range(4)]
    mat=[[columns[l][j] for l in range(4)]+[F(j==0)] for j in range(4)]
    for j in range(4):
        pivot=next(l for l in range(j,4) if mat[l][j])
        mat[j],mat[pivot]=mat[pivot],mat[j]
        den=mat[j][j];mat[j]=[x/den for x in mat[j]]
        for l in range(4):
            if l!=j:
                t=mat[l][j];mat[l]=[x-t*y for x,y in zip(mat[l],mat[j])]
    return tuple(mat[j][4] for j in range(4))
def div(a,b): return mul(a,inv(b))
def real(a): return z(a[0],a[1])
def imag(a): return z(a[2],a[3])

N=4
def const(a): return [a]+[ZERO]*N
def s_add(a,b): return [add(x,y) for x,y in zip(a,b)]
def s_scale(a,q): return [mul(x,q) for x in a]
def s_mul(a,b): return [sumz(mul(a[j],b[n-j]) for j in range(n+1)) for n in range(N+1)]
def sumz(seq):
    total=ZERO
    for a in seq: total=add(total,a)
    return total
def s_inv(a):
    out=[inv(a[0])]
    for n in range(1,N+1): out.append(neg(div(sumz(mul(a[j],out[n-j]) for j in range(1,n+1)),a[0])))
    return out
def s_sqrt(a,root):
    assert mul(root,root)==a[0]
    out=[root]
    for n in range(1,N+1):
        cross=sumz(mul(out[j],out[n-j]) for j in range(1,n))
        out.append(div(sub(a[n],cross),scale(root,F(2))))
    return out
def s_exp_zero(a):
    assert a[0]==ZERO
    out=[ONE]
    for n in range(1,N+1):
        out.append(scale(sumz(scale(mul(a[j],out[n-j]),F(j)) for j in range(1,n+1)),F(1,n)))
    return out

xs=[ZERO,ONE,ZERO,ZERO,ZERO]
def kernel(cx,cy2,zs,root):
    dx=s_add(xs,const(z(-cx)))
    radius2=s_add(s_add(s_mul(dx,dx),s_mul(zs,zs)),const(z(cy2)))
    radius=s_sqrt(radius2,root)
    phase=s_scale(s_add(radius,const(neg(root))),I)
    return s_scale(s_mul(s_exp_zero(phase),s_inv(radius)),root)
def field(A,zs):
    B=sub(neg(ONE),A)
    plane=s_exp_zero(s_scale(s_add(zs,const(neg(ONE))),I))
    ring=sumseries(kernel(cx,cy2,zs,ROOT) for cx,cy2 in [(F(1),F(0)),(F(-1,2),F(3,4)),(F(-1,2),F(3,4))])
    return s_add(s_add(plane,s_scale(ring,scale(A,F(1,3)))),s_scale(kernel(F(0),F(0),zs,ONE),B))
def sumseries(seq):
    total=const(ZERO)
    for s in seq: total=s_add(total,s)
    return total

# Derive the tangential coefficients and axial normal derivative directly
# from kernel series, without using R3's L,M,N,O tensor formulas.
t0=field(ZERO,const(ONE)); t1=field(ONE,const(ONE))
# To differentiate in z, set x identically zero temporarily.
saved_x=xs;xs=const(ZERO)
zaxis=[ONE,ONE,ZERO,ZERO,ZERO]
v0=field(ZERO,zaxis);v1=field(ONE,zaxis)
xs=saved_x
d0=v0[1]; dc=sub(v1[1],d0)
assert d0==ONE
e0=t0[2];ec=sub(t1[2],e0)
f0=t0[3];fc=sub(t1[3],f0)
assert f0==ZERO and fc!=ZERO

# w=A/(1+dc A): tangential x^2 ratio is e0+(ec-e0 dc)w,
# tangential x^3 ratio is fc w.  Both must be real.
v=sub(ec,mul(e0,dc))
den=imag(div(v,fc));assert den!=ZERO
tau=div(neg(imag(e0)),den)
w=div(tau,fc)
A=div(w,sub(ONE,mul(dc,w)))
D=add(ONE,mul(dc,A));assert D!=ZERO
a=neg(div(add(e0,mul(ec,A)),D))
b=neg(div(mul(fc,A),D))
assert imag(a)==ZERO and imag(b)==ZERO
graph=[ONE,ZERO,a,b,ZERO]
head=field(A,graph)
assert all(v==ZERO for v in head[:4])
Q4=div(head[4],D)
expected_A=z(F(-98848,57193),F(-17661,57193),F(11416,57193),F(13968,57193))
expected_im=z(F(2070681,27617312),F(4240421,55234624))
assert A==expected_A and imag(Q4)==expected_im
graph[4]=neg(real(Q4))
final=field(A,graph)
assert all(v==ZERO for v in final[:4])
assert div(final[4],D)==mul(I,expected_im)

# Critical D=0 fails tangential quadratic coefficient, independently.
critical_A=neg(inv(dc))
assert add(ONE,mul(dc,critical_A))==ZERO
assert add(e0,mul(ec,critical_A))!=ZERO

out={'status':'ALL_EXACT_ASSERTIONS_PASSED','arithmetic':'four-entry rational basis 1,sqrt2,i,i sqrt2; inversion by rational Gaussian elimination',
     'method':'original kernels; recursive square root, exponential and reciprocal coefficients; no differentiated source tensors',
     'A':list(map(str,A)),'D':list(map(str,D)),'a':list(map(str,a)),'b':list(map(str,b)),
     'quartic_Q4':list(map(str,Q4)),'unique_lower_jet_denominator':list(map(str,den)),
     'critical_quadratic_nonzero':list(map(str,add(e0,mul(ec,critical_A)))),
     'graph_c4_cancel_real':list(map(str,graph[4]))}
Path(__file__).with_name('independent_kernel_check.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
