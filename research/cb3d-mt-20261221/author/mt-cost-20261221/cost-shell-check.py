"""Integer interval check for the aperture paper.
Requires cost-check.py in the same folder. No external package.
"""
assert __debug__
from runpy import run_path
from pathlib import Path
D=run_path(str(Path(__file__).with_name("cost-check.py")))
I,F,S,mu,coeffs=[D[n] for n in ("I","F","S","mu","coeffs")]
from math import prod
# Machin's identity and alternating series
def a(q,n):
    return sum(F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n+1))
lo=16*a(5,7)-4*a(239,8)
hi=16*a(5,8)-4*a(239,7)
assert F(3141,1000)<lo<hi<F(3142,1000)
n=32
tail=F((2*n+1)*n*(n+1)*5**(n-1),2*prod(range(1,2*n,2)))
assert 2*tail<F(1,10**16)
err=I(F(1,10**16)).h
qr=qi=dr=di=I(-err,err)
R=I(I(F(3141,1000)).l,I(F(3142,1000)).h)
a,b=I(0),-1/R
c,d=-1/R,-1/(R*R)
for l,(p,dp) in enumerate(coeffs(n)):
    div=(2*l+1)/(R*R*(a*a+b*b))
    x,y=((-b,-a),(a,-b),(b,a),(-a,b))[l%4]
    x,y=x*div,y*div
    qr,qi,dr,di=qr+p*x,qi+p*y,dr+dp*x,di+dp*y
    f=(2*l+3)/R
    a,b,c,d=c,d,f*c-a,f*d-b
mass=qr*qr+qi*qi
slope=qr*di-qi*dr
print('For R in [3.141,3.142], units 1e-6')
print('|q|^2',mass.encl())
print('Im(conj(q) q_Z)',slope.encl())
assert mass.l>F(7,100)*S and slope.l>F(43,100)*S
