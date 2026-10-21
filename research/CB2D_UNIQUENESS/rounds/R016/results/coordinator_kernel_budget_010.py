"""Exact rational scalar checks for the full-kernel residual conversion."""
from fractions import Fraction as F
from pathlib import Path
import math,json,datetime
R=Path(__file__).resolve().parent
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[1],-a[0])
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 z=[x*y for x in a for y in b];return (min(z),max(z))
def div(a,b):assert b[0]>0 or b[1]<0;return mul(a,(1/b[1],1/b[0]))
def pt(x):return (F(x),F(x))
pi=(F('3.14159'),F('3.14160'));gam=(F('.5772'),F('.5773'));ln2=(F('.6931'),F('.6932'))
def harm(n):return sum((F(1,j) for j in range(1,n+1)),F(0))
def jy_at_one(n):
 terms=[F((-1)**j,2**(2*j+n)*math.factorial(j)*math.factorial(n+j)) for j in range(19)]
 jv=sum(terms[:18]);jerr=abs(terms[18]);J=(jv-jerr,jv+jerr)
 psi=(F(0),F(0))
 for j,term in enumerate(terms[:18]):psi=add(psi,mul(sub(pt(harm(j)+harm(n+j)),mul(pt(2),gam)),pt(term)))
 err=2*abs(terms[18])*(harm(18)+harm(n+18)+2)
 psi=add(psi,(-err,err))
 negative=pt(0 if n==0 else 2)
 Y=div(sub(sub(mul(mul(pt(-2),ln2),J),negative),psi),pi)
 return J,Y
one=[]
for n in [0,1]:
 J,Y=jy_at_one(n);upper=max(x*x for x in J)+max(x*x for x in Y);assert upper<1
 one.append({'order':n,'J':[str(x) for x in J],'Y':[str(x) for x in Y],'H_modulus_squared_lt_one':True})
Rmax=F('8.621');T=F('1.604939303');Rmin=F('7.01558')-T
assert Rmax**2+(4*T)**2<F('10.75')**2
assert 2*Rmin/pi[1]>F('3.44')
assert Rmax+24*T<F('47.15')
assert F('47.15')/(2*F('3.44')**2)<2
assert 2*Rmax<F('4.16')**2
assert 2*pi[1]*F('10.75')<F('8.22')**2
assert 4*F('10.75')/F('3.44')<F('3.536')**2
vnorm=F('.325')*F('8.22')+F('.1625')*F('3.536')
assert vnorm<F('3.25')
assert F('2.08')*F('8.22')+vnorm<21
assert 2+28*21*F('8.22')<5000
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'AUTHOR_EXACT_SCALAR_BUDGET_NOT_SOURCE_RESIDUAL_CERTIFICATE','at_r_one':one,'full_kernel_L2_row_bound_strict':21,'complete_source_C0_error_factor_strict':5000,'coefficient_fraction':str(2+28*21*F('8.22')),'remaining':['cited Hankel-amplitude monotonicity','full continuum residual bound','uniform parameter/location approximation error'],'base_constant_scope':'pi and Euler constant coarse brackets contained in inherited C001 intervals; logarithm bracket by convergent atanh series'}
p=R/'COORDINATOR_KERNEL_BUDGET_010.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:v for k,v in out.items() if k!='at_r_one'}))
