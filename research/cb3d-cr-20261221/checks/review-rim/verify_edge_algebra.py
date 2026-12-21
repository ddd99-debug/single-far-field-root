"""Exact polynomial checks for T1–T5 and the O2 jet. No proof parsing."""
import sympy as s
from math import comb
Q = s.Rational
B,y = s.symbols('B y')
a, d, h6, h7, h8, h9 = [s.symbols(f'{letter}_0:13') for letter in ('a','d','h6','h7','h8','h9')]
jets = {seq[i]:seq[i+1] for seq in (a,d,h6,h7,h8,h9) for i in range(12)}
def diff(p):
    return s.expand(sum(s.diff(p,k)*jets[k] for k in p.free_symbols if k in jets))
def L(p,k):
    return (-1)**k*(k+1)*(diff(diff(p))+p/4)+(B*p if k==0 else 0)
H = {3:Q(1,2),4:-Q(1,48),5:B/30,6:h6[0],7:h7[0],8:h8[0],9:h9[0]}
def mul(p,q,n):
    return {k: s.expand(sum(p.get(i,0)*q.get(k-i,0) for i in range(k+1))) for k in range(n+1)}
def face(poly,n):
    # Evaluate each monomial on T=y+H, X=y-H by powers of H/y.
    R = {j-1:v for j,v in H.items()}
    val=0
    for (m,j),coef in poly.items():
        p={0:1}
        for k in range((n-m)//2+1):
            factor=sum((-1)**l*comb(j,l)*comb(m-j,k-l) for l in range(k+1))
            val+=coef*factor*p.get(n-m,0)
            p=mul(p,R,n-m)
    return s.expand(val)
def run(nmax, prescribed, fixed=False):
    p,trace={},{}
    for n in range(2,nmax+1):
        p[n,0]=s.sympify(0)
        for j in range(2,n+1,2):
            z=(n-j+2)*(n-j+1)*p[n,j-2]
            for k in range(n-j+1):
                z+=L(p.get((n-2-k,j-2),s.S.Zero),k)
            p[n,j]=s.expand(-z/(j*(j-1)))
        T=face(p,n)
        h={j:comb(n,j)*(-1)**(j//2) for j in range(0,n+1,2)}
        divisor=sum(h.values())
        z=prescribed.get(n,0) if fixed or not divisor else -T/divisor
        for j,v in h.items(): p[n,j]=s.expand(p[n,j]+v*z)
        trace[n]=s.expand(T+divisor*z)
    return trace,p
t0,_=run(6,{2:Q(1,2),4:Q(1,4)-(B+Q(1,4))/24},True)
print('T2 traces in scaled coordinates',t0,flush=True)
assert all(v==0 for v in t0.values())
tr,p=run(10,{2:a[0],6:d[0]})
A=a[0]
K=h7[0]-2*h6[0]
claimed=A*(-Q(143,51840)+Q(2881,15120)*B-Q(407,14175)*B**2+Q(2,567)*B**3) \
    +a[2]*(Q(1,48)-Q(158,945)*B+Q(4,567)*B**2)+a[4]*(Q(1,405)+Q(2,567)*B) \
    +A*(4*h9[0]+h6[0]/18-(1+4*B)*h7[0]/9) \
    +(2*A*diff(diff(K))+4*a[1]*diff(K)-4*a[2]*K)/9-Q(128,105)*B*d[0]
print('T4 traces before ten',list(tr.items())[:-1])
print('32 b^10 times T10 minus displayed polynomial',s.expand(tr[10]-claimed),flush=True)
assert all(tr[k]==0 for k in range(2,10)) and s.expand(tr[10]-claimed)==0
m=s.symbols('m')
Y=s.symbols('Y')
u= B/Q(120) - (B+Y)/(8*(m+1)*(m+3)) + 3*Y/(24*(m+1)*(m+3))
print('T3 multiplier after removing sigma m / b^4',s.factor(u))
assert s.factor(u-B*(m-2)*(m+6)/(120*(m+1)*(m+3)))==0
H5=sum(v*y**j for j,v in H.items() if j<=5)
def cut(z):
    return s.Poly(s.expand(z),y).rem(s.Poly(y**6,y)).as_expr()
w=cut(2*y+2*H5+2*y*y+2*H5**2)
powers=[1]
for j in range(5): powers.append(cut(powers[-1]*w))
logr=sum(Q((-1)**(j+1),2*j)*powers[j] for j in range(1,6))
v=cut((y-H5)*sum(s.binomial(-Q(1,2),j)*powers[j] for j in range(6)))
jet=[1,1,Q(11,6),Q(95,24),B/15+Q(1189,120)]
err=cut(logr-sum(q*v**j for j,q in enumerate(jet,1)))
print('O2 radial jet error mod y^6',err)
assert err==0
