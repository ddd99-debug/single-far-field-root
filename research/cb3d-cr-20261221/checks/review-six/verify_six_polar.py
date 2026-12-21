"""Independent check of J.15 via angular Fourier divisions, all rational."""
from fractions import Fraction as R
from collections import defaultdict
def put(f,k,u,v):
    if k<0: k,v=-k,-v
    f[k][0]+=u
    if k: f[k][1]+=v
def fresh(): return defaultdict(lambda:[R(0),R(0)])
def step(f):
    """multiply by cos(phi)+sin(phi)"""
    g=fresh()
    for k,(u,v) in f.items():
        put(g,k+1,(u-v)/2,(u+v)/2)
        put(g,k-1,(u+v)/2,(v-u)/2)
    return g
def jet(n,f):
    """Taylor coefficients through v^3 at v=Q/P=0 after factoring P^n."""
    p=[R(0)]*4
    for k,(u,v) in f.items():
        p[0]+=u
        p[1]+=k*v
        p[2]+=u*(n-k*k)/2
        p[3]+=k*v*(3*n-2-k*k)/6
    return p
h=[R(0),R(0),R(1,2),-R(1,48),R(0),R(0)]
def times(a,b):
    return [sum(a[i]*b[r-i] for i in range(r+1)) for r in range(6)]
h2=times(h,h)
def val(jet,r):
    return jet[0]*(r==0)+jet[1]*h[r]+jet[2]*h2[r]
def field(a,j):
    start=fresh()
    put(start,abs(a),0,R(1))
    f={a:start}
    for n in range(a+1,a+6):
        g=fresh()
        for r in range(n-a-1):
            base=f[n-2-r]
            for _ in range(r):base=step(base)
            fac=-2*(R(1,4)-j*j)*(-1)**r*(r+1)
            for k,(u,v) in base.items():
                if not (u or v):continue
                den=n*n-k*k
                assert den!=0
                put(g,k,fac*u/den,fac*v/den)
        f[n]=g
        residual=sum(val(jet(i,p),n-i) for i,p in f.items())
        k=abs(n)
        if k%4==2:assert residual==0
        else:put(g,k,-residual,-residual*(0,1,0,-1)[k%4])
        assert sum(val(jet(i,p),n-i) for i,p in f.items())==0
    out=[R(0)]*6
    for i,p in f.items():
        J=jet(i,p)
        for r in range(i-a,6):
            out[r]+=val([J[1],2*J[2],3*J[3]],r-(i-a))
    return out
wall=[(i+1)*x for i,x in enumerate(h)]
metric=times(wall,wall)
metric[0]+=1
def dens(j,l):
    return times(metric,times(field(2,j),field(-6,l)))[5]
for j,l in ((0,3),(1,2),(1,4),(0,1),(1,0)):
    print('a',j,l,dens(j,l))
a=dens(1,2)-dens(0,3)
b=dens(1,4)-dens(0,3)
period=a+R(5,4)*b
print('J.15:',a,b,'J.14 projected scalar per ell(1):',period)
assert (a,b,period)==(R(14,15),-R(472,15),-R(192,5))
assert (dens(1,0)-dens(0,1))/2+(dens(1,2)-dens(0,1))==0
