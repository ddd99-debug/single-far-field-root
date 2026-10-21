"""Exact coefficient/source, exponential-tail and spatial-contour checks."""
from fractions import Fraction as F
from pathlib import Path
import math,json,hashlib
O=Path(__file__).resolve().parent
def rat(x):return [x.numerator,x.denominator]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def exp_upper(x):
    assert 0<=x<2
    return sum((x**j/F(math.factorial(j)) for j in range(30)),F(0))+x**30/F(math.factorial(30))/(1-x/31)
raw=(O/'FREQUENCY_FIELD_EXACT_INPUT_005.json').read_bytes();d=json.loads(raw)
alpha=F(750001,1000000)
src=[[F(float.fromhex(x)) for x in row] for row in d['sources_hex']]
assert len(src)==2564 and d['J']==5
smax=max(sum((v/alpha)**4+(v/alpha)**2 for v in row) for row in src)
assert smax<1
As=[]
for row in d['coefficient_components_hex']:
    A=F(0)
    for re,im in row:
        a,b=F(float.fromhex(re)),F(float.fromhex(im));sq=a*a+b*b;den=2**48
        m=math.isqrt(sq.numerator*den*den//sq.denominator)+1;hi=F(m,den)
        assert hi*hi>sq;A+=hi
    As.append(A)
A=sum(As);assert A<1820
k0=F(19737,1600);hh=F(177,1000);Q=8
assert abs((F(304,25)-k0)/hh)<1 and abs((F(1001,80)-k0)/hh)<1
R=F(89,100);D=F(196,1000);L=F(156,100)
assert (1+alpha)*R<L
def tail(t,q):return exp_upper(t)*t**(q+1)/F(math.factorial(q+1))
V=tail(hh*R,Q)+A/(12*D)*tail(hh*L,Q)
T=F(787,1000)*(k0*tail(hh*R,Q)+hh*tail(hh*R,Q-1)+
       A/(12*D)*((k0+1/D)*tail(hh*L,Q)+hh*tail(hh*L,Q-1)))
assert exp_upper(hh*F(995,1000))<F(6,5)
assert exp_upper(hh*F(1665,1000))<F(27,20)
M0=F(9200);M1=F(3000000)
assert 4*F(6,5)+A*4/(12*F(9,100))*F(27,20)<M0
assert 4*4*(k0+hh)*F(6,5)+A*4/(12*F(9,100))*F(34,10)*4*(k0+1/F(9,100)+hh)*F(27,20)<M1
tau=F(1,20);hp=F(1,32);lam=F(71,25)
assert lam+1/lam<2*tau/hp
factor=(1+F(16,5))*2*tau/(tau-hp)/(lam**24-lam**-24)
E0=factor*M0;E1=factor*M1
# Coordinator point-domain checks, independently applied to the actual input.
assert F(787,1000)*tau/(F(76,100)*F(71,100))<F(73,1000)
assert F(2,5)**2/2-F(73,1000)**2>F(27,100)**2
assert exp_upper(13*F(73,1000))<3
assert 1+2500*3/(12*F(27,100))<2500
assert 1+tau/hh<F(13,10)
assert 2500*F(13,10)**5<9300
assert F(787,1000)/F(76,100)+alpha*R<F(1704,1000)
assert exp_upper(tau*F(1704,1000))<F(11,10)
assert 1+9300*F(11,10)/(12*F(2,5))<2500
def point_E(h):return 2*tau/(tau-h)*10000*(h/(2*(tau-h)))**16
EP=point_E(F(141,25600))+3*point_E(F(1,200));assert EP<F(1,10**13)
rec=dict(status='EXACT_J5_Q8_ANALYTIC_CONSTANTS',input_sha256=hashlib.sha256(raw).hexdigest(),
         script_sha256=sha(Path(__file__)),coefficient_l1=rat(A),component_l1=[rat(a) for a in As],
         source_quartic_max=rat(smax),M0=rat(M0),M1=rat(M1),spatial_E0=rat(E0),spatial_E1=rat(E1),
         frequency_value_tail=rat(V),frequency_derivative_tail=rat(T),point_interpolation_error=rat(EP),
         spatial_nodes=6*(32*24)**2,point_nodes=8192,Q=Q,J=5,
         diagnostic=dict(A=float(A),E0=float(E0),E1=float(E1),value_tail=float(V),derivative_tail=float(T),point_E=float(EP)),
         scope='Method constants only. Whole surface/point data still required.')
(O/'FREQUENCY_ANALYTIC_001.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
print(json.dumps(rec['diagnostic']))
