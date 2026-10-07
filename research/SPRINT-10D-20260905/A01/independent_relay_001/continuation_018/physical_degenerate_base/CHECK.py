"""Exact polynomial check plus explicitly non-certifying decimal diagnostics."""
from pathlib import Path
from fractions import Fraction as F
import cmath, math, json

def add(*ps):
    out={}
    for p in ps:
        for e,c in p.items(): out[e]=out.get(e,F(0))+c
    return {e:c for e,c in out.items() if c}
def scale(p,c): return {e:F(c)*v for e,v in p.items()}
def mul(p,q):
    out={}
    for (a,b),c in p.items():
        for (d,e),f in q.items(): out[(a+d,b+e)]=out.get((a+d,b+e),F(0))+c*f
    return {e:c for e,c in out.items() if c}
Aa={(3,0):F(1),(1,0):F(-15)}; Ab={(0,3):F(1),(0,1):F(-15)}
Ba={(2,0):F(6),(0,0):F(-15)}; Bb={(0,2):F(6),(0,0):F(-15)}
left=add(mul(Ba,Ab),scale(mul(Aa,Bb),-1))
factor={(2,2):F(2),(1,1):F(25),(2,0):F(-5),(0,2):F(-5),(0,0):F(75)}
right=scale(mul({(0,1):F(1),(1,0):F(-1)},factor),3)
assert add(left,scale(right,-1))=={}
expanded={f'a^{i} b^{j}':str(c) for (i,j),c in sorted(left.items())}
t=(-15+math.sqrt(160*math.pi**2-375))/4
a=-math.pi+math.sqrt(math.pi**2+t); b=a+2*math.pi
def h0(x): return -1j*cmath.exp(1j*x)/x
def h3(x): return cmath.exp(1j*x)*((x**3-15*x)+1j*(6*x*x-15))/x**4
def scat_eigen(h,x): return -h(x).conjugate()/h(x)
out={'exact_polynomial_difference':{},'expanded_cross_product':expanded,
     'proof_uses_exact_radical_and_pi_not_decimals':True,
     'diagnostic_only':{'a':a,'b':b,'ab':a*b,
        'S0_difference_modulus':abs(scat_eigen(h0,a)-scat_eigen(h0,b)),
        'S3_difference_modulus':abs(scat_eigen(h3,a)-scat_eigen(h3,b)),
        'phi3_at_b':(h3(a)*h3(b).conjugate()).imag},
     'original_plane_counterexample':False,'fresh_verification':'NOT_RUN'}
raw=json.dumps(out,indent=2)+'\n'
Path(__file__).with_name('OUTPUT.json').write_text(raw,encoding='utf-8')
print(raw,end='')
