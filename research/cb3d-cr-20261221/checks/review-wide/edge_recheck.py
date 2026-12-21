"""Exact finite checks of the submitted recurrence. No physical amplitudes are chosen."""
from math import comb
import sympy as s

x = s.Symbol("y")
B = s.Symbol("B")
jet = {a: s.symbols(a + "_0:11") for a in ("A", "L", "H6", "H7", "H8", "H9")}
shift = {a: b for v in jet.values() for a, b in zip(v, v[1:])}
A, Ap, App, _, A4 = jet["A"][:5]
L = jet["L"][0]
H6, H7, H8, H9 = [jet[f"H{i}"][0] for i in range(6, 10)]
H = {3:s.Rational(1,2), 4:-s.Rational(1,48), 5:B/30, 6:H6, 7:H7, 8:H8, 9:H9}
def d(poly):
    return s.expand(sum(s.diff(poly,t)*shift[t] for t in poly.free_symbols if t in shift))
def op(k, val):
    return (-1)**k*(k+1)*(d(d(val))+val/4)+(B*val if k==0 else 0)
def conv(f,g,top):
    z = {}
    for p,a in f.items():
        for q,b in g.items():
            if p+q<=top:
                z[p+q]=z.get(p+q,0)+a*b
    return z
def trace(p,n,h):
    plus = {1:1, **h}
    minus = {1:1, **{k:-a for k,a in h.items()}}
    result = 0
    for (l,j), a in p.items():
        if not a or l>n:
            continue
        term={0:1}
        for i in range(l):
            term=conv(term,minus if i<j else plus,n)
        result+=term.get(n,0)*a
    return s.expand(result)

def compute(last, graph, explicit):
    pol = {}
    results = {}
    for n in range(2,last+1):
        pol[n,0]=s.S.Zero
        for j in range(2,n+1,2):
            rhs=(n-j+2)*(n-j+1)*pol[n,j-2]
            for k in range(n-j+1):
                rhs+=op(k,pol.get((n-2-k,j-2),s.S.Zero))
            pol[n,j]=s.expand(-rhs/(j*(j-1)))
        t=trace(pol,n,graph)
        dv=sum(comb(n,j)*(-1)**(j//2) for j in range(0,n+1,2))
        center=explicit[n] if n in explicit else (-t/dv if dv else s.S.Zero)
        for j in range(0,n+1,2):
            pol[n,j]+=comb(n,j)*(-1)**(j//2)*center
        results[n]=s.expand(t+dv*center)
    return results

comp=compute(6,H,{2:s.Rational(1,2),3:0,4:s.Rational(1,4)-(B+s.Rational(1,4))/24,5:0,6:0})
assert all(v==0 for v in comp.values()),comp
print("T2 fixed jet, scaled comparison field, trace orders 2..6",comp)
traces=compute(10,H,{2:A,6:L,10:0})
assert all(traces[k]==0 for k in range(2,10))
K=H7-2*H6
claim=(A*(-s.Rational(143,51840)+2881*B/15120-407*B**2/14175+2*B**3/567)
       +App*(s.Rational(1,48)-158*B/945+4*B**2/567)
       +A4*(s.Rational(1,405)+2*B/567)
       +A*(4*H9+H6/18-(1+4*B)*H7/9)+(2*A*d(d(K))+4*Ap*d(K)-4*App*K)/9-128*B*L/105)
diff=s.expand(traces[10]-claim)
print("T4 provisional dimensionless trace minus submitted RHS =",diff)
assert diff==0
m,b,Y=s.symbols("m b Y",positive=True)
t3=m*(1/(120*b**2)-(1+Y/b**2)/(8*b**2*(m+1)*(m+3))+(3*Y/b**4)/(24*(m+1)*(m+3)))
assert s.simplify(t3-m*(m-2)*(m+6)/(120*b**2*(m+1)*(m+3)))==0
print("T3 symbolic multiplier without sign =",s.factor(t3))
h=sum(a*x**j for j,a in H.items() if j<=5)
r2=1+2*x+2*h+2*x**2+2*h**2
v=s.series(x/s.sqrt(r2)-h/s.sqrt(r2),x,0,6).removeO()
p=v+v**2+11*v**3/6+95*v**4/24+(B/15+s.Rational(1189,120))*v**5
test=s.series(s.log(r2)/2,x,0,6).removeO()-s.series(p,x,0,6).removeO()
print("P5 radial conversion residual through degree five =",s.expand(test))
assert s.expand(test)==0
