"""Finite exact attacks only; the infinite/sectorial proof is in AUTHOR_REVIEW."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial,comb,isqrt
import json,hashlib
P=Path(__file__).resolve().parent
def plus(a,b):return (a[0]+b[0],a[1]+b[1])
def times(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,c):return(a[0]*c,a[1]*c)
def inv(a):
 d=a[0]**2+a[1]**2
 return(a[0]/d,-a[1]/d)
def l1(a):return abs(a[0])+abs(a[1])
def norm2(a):return a[0]**2+a[1]**2
def bounded_bessel_series(z,N):
 term=(F(1),F(0));total=(F(0),F(0))
 for m in range(N):
  total=plus(total,term);term=scale(times(term,z),F(1,(m+1)**2))
 q=l1(z)/((N+1)**2)
 assert q<1
 tail=l1(term)/(1-q) # first omitted at m=N, subsequent ratios <= q
 return total,tail
def hx(x):return {'numerator_hex':hex(x.numerator),'denominator_hex':hex(x.denominator)}
finite=[]
for b,tau in [(F(1),F(1)),(F(3,2),F(2,3)),(F(1,3),F(7,5))]:
 h=[sum(b**(n-m)*(-tau)**m/F(factorial(n-m)*factorial(m)**3) for m in range(n+1))for n in range(81)]
 # Independently expand the shifted Bessel Laurent expression at infinity.
 borel=[sum((-tau)**m*F(comb(n,m))*b**(n-m)/factorial(m)**2 for m in range(n+1))for n in range(81)]
 for n in range(81):assert factorial(n)*h[n]==borel[n]
 # Differential equation: (w(d/dw-b))^3 H=-tau*w*H.
 def op(a):return [n*a[n]-(b*a[n-1] if n else 0)for n in range(len(a))]
 lhs=op(op(op(h)))
 for n in range(81):assert lhs[n]==(-tau*h[n-1] if n else 0)
 finite.append({'b':str(b),'tau':str(tau),'all_degrees':81,'borel_coefficient_and_independent_ode':True})
# The Fourier/cosine integral gives the exact I0 coefficients.
for m in range(61):
 moment=F(comb(2*m,m),4**m)
 assert moment/factorial(2*m)==F(1,4**m*factorial(m)**2)
# Finite nonzero tangential samples with rational infinite-tail bounds.
tangent=[]
for T in [4,16,64,256,1024]:
 N=6*isqrt(T)+64
 for sign in [-1,1]:
  y=F(sign,T);d=(F(0),y);dp=(F(2),y)
  z=scale(inv(d),F(-1));zp=inv(dp)
  s,e=bounded_bessel_series(z,N);sp,ep=bounded_bessel_series(zp,N)
  total=plus(times(inv(d),s),times(inv(dp),sp))
  tail=l1(inv(d))*e+l1(inv(dp))*ep
  threshold=F(2)**isqrt(T)
  assert tail<F(1,2)
  assert norm2(total)>(threshold+tail)**2
  tangent.append({'b':'1','tau':'1','y':str(y),'terms_each':N,
   'certified_modulus_strict_lower':str(threshold),'partial_real':hx(total[0]),'partial_imaginary':hx(total[1]),
   'infinite_tail_l1_upper':hx(tail),'squared_gap':hx(norm2(total)-(threshold+tail)**2),
   'scope':'Exact finite-point bound for the full reflected Borel sum. Not a certificate of the asymptotic or actual scattering source.'})
out={'status':'EXACT_FINITE_IDENTITIES_AND_RATIONAL_TAIL_SAMPLES','coefficient_cases':finite,'total_coefficient_checks':243,
 'independent_ode_checks':243,'I0_integral_coefficient_checks':61,'tangential_samples':tangent,
 'floating_arithmetic':False,'external_math_code_imported':False,'infinite_asymptotic_certified_by_code':False}
raw=(json.dumps(out,indent=2)+'\n').encode()
assert not (P/'EXACT_OUTPUT.json').exists();(P/'EXACT_OUTPUT.json').write_bytes(raw)
print(json.dumps({'status':out['status'],'coefficient_checks':243,'ode_checks':243,'I0_checks':61,'exact_tangent_samples':len(tangent),'raw_bytes':len(raw),'raw_sha256':hashlib.sha256(raw).hexdigest()},indent=2))

