"""Exact half-space logarithmic coefficients through relative six.
Physical p+i q = F(z), F(t)=t+i h(-t). B=b², Y=∂θ²+1/4.
"""
from fractions import Fraction as Q

class P(dict):
    def __init__(self,c=0):
        if type(c) is str:c={tuple(int(c==a) for a in 'irBY'):1}
        elif not isinstance(c,dict): c={(0,0,0,0):Q(c)}
        super().__init__({k:Q(v) for k,v in c.items() if v})
    def __add__(x,y):
        h=dict(x)
        for k,v in P(y).items():h[k]=h.get(k,0)+v
        return P(h)
    __radd__=__add__
    def __neg__(x):return x*(-1)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        h={}
        for (i,r,b,a),v in x.items():
            for (j,s,c,d),w in P(y).items():
                k=((i+j)%2,(r+s)%2,b+c,a+d)
                h[k]=h.get(k,0)+v*w*(-1)**((i+j)//2)*2**((r+s)//2)
        return P(h)
    __rmul__=__mul__
    def __truediv__(x,q):return x*Q(1,q)
    def cc(x):return P({k:v*(-1)**k[0] for k,v in x.items()})
    def re(x):return (x+x.cc())/2
    def __str__(x):return ' '.join(str(v)+''.join(c*n for c,n in zip('irBY',k)) for k,v in sorted(x.items())) or '0'

I,R,B,Y=map(P,'irBY')
F={1:P(1),3:-I/4,4:-I*R/192,5:-I*B/120}
rho={}
for j,f in F.items():
    rho[j,0]=-(1+I)*R*f/4
    rho[0,j]=rho[j,0].cc()

def mul(v,w):
    h={}
    for (i,j),a in v.items():
        for (k,l),b in w.items():
            if i+j+k+l<=4:h[i+k,j+l]=h.get((i+k,j+l),0)+a*b
    return h
p0={(0,0):P(1)}
vv={(0,0):B+Y}
for t in range(1,5):
    p0=mul(p0,rho)
    for k,v in p0.items():vv[k]=vv.get(k,0)+(-1)**t*(t+1)*Y*v
V=mul(vv,{(j-1,k-1):j*k*f*g.cc() for j,f in F.items() for k,g in F.items()})

def prod(U,i,j):
    return sum((v*U.get((i-k,j-l),0) for (k,l),v in V.items()),P())
def logmom(m):
    A={(-m,0):I/2,(0,-m):-I/2}
    C={}
    for d in range(1-m,7-m):
        for a in range(-m,d+m+1):
            b=d-a
            if a*b and min(a,b)<0:
                A[a,b]=-prod(A,a-1,b-1)/(4*a*b)
        if d<0:
            # no free negative sine in flattened coordinates
            t=-sum(v for (a,b),v in A.items() if a+b==d)
            A[d,0]=A[0,d]=t/2
        if d>0:
            C[d,0]=-prod(A,d-1,-1)/(4*d)
            for a in range(1,d):
                b=d-a
                C[a,b]=-prod(C,a-1,b-1)/(4*a*b)
            C[0,d]=-sum(v for (a,b),v in C.items() if a+b==d)
            # ∂y(C+cc) at y=0
            q=2*sum((I*(a-b)*v for (a,b),v in C.items() if a+b==d),P()).re()
            print(m,d,q)
for m in range(1,6):logmom(m)
