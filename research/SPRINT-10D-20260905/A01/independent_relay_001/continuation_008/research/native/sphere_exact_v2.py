from pathlib import Path
from fractions import Fraction as F
from math import factorial
import json
base=Path(__file__).resolve().parent
def add(z,w): return (z[0]+w[0],z[1]+w[1])
def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def scale(a,z): return (a*z[0],a*z[1])
def inv(z):
    m=z[0]*z[0]+z[1]*z[1]
    assert m>0
    return (z[0]/m,-z[1]/m)
def trig(x,kind):
    value=sum(((-1)**m*F(x**(2*m+(kind=='sin')),factorial(2*m+(kind=='sin'))) for m in range(21)),F(0))
    # Taylor polynomial degree40 (cos) or41 (sin), Lagrange remainder.
    degree=40 if kind=='cos' else 41
    error=F(abs(x)**(degree+1),factorial(degree+1))
    return (value-error,value+error)
def isum(a,b): return (a[0]+b[0],a[1]+b[1])
def iscale(c,a): return (c*a[0],c*a[1]) if c>=0 else (c*a[1],c*a[0])
def coarse(a,den=10**9):
    lo=(a[0]*den).__floor__()
    hi=(a[1]*den).__ceil__()
    return [str(F(lo,den)),str(F(hi,den))]
sin3,cos3=trig(3,'sin'),trig(3,'cos')
# b2=-y2(3)=-2cos(3)/9+sin(3)/3; b3=-y3(3)=-13cos(3)/27+2sin(3)/9.
# Recurrence checked directly from y0=-cos(3)/3, y1=-cos(3)/9-sin(3)/3.
y0=iscale(F(-1,3),cos3)
y1=isum(iscale(F(-1,9),cos3),iscale(F(-1,3),sin3))
y2=isum(y1,iscale(-1,y0))
y3=isum(iscale(F(5,3),y2),iscale(-1,y1))
b2,b3=iscale(-1,y2),iscale(-1,y3)
assert b2[0]>0 and b3[0]>b2[1] and b3[0]>F(1,2)
z=[(F(0),F(-1)),(F(-1),F(-1,3))]
for n in range(1,11): z.append(add(scale(F(2*n+1,3),z[n]),scale(-1,z[n-1])))
ipowers=[(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))]
# e^{-3i}q(3d)=e^{-6i}C, C=(-i/3) sum_{n=0}^{11} i^n(2n+1)/z_n, plus tail.
C=(F(0),F(0))
for n in range(12): C=add(C,scale(F(2*n+1),mul(ipowers[n%4],inv(z[n]))))
C=mul((F(0),F(-1,3)),C)
cos6,sin6=trig(6,'cos'),trig(6,'sin')
real_prefix=isum(iscale(C[0],cos6),iscale(C[1],sin6))
# for n>=12, t_n=(2/9)(2n+1)(3/2)^{n-3}/(n-2)!, t_{n+1}/t_n<=1/6.
N=12
tN=F(2*(2*N+1),9)*F(3,2)**(N-3)/factorial(N-2)
ratio=F(3,2*(N-1))*F(2*N+3,2*N+1)
assert ratio<F(1,6)
tail=F(6,5)*tN
assert tail<F(1,1000)
derivative=(-2*real_prefix[1]-2*tail,-2*real_prefix[0]+2*tail)
assert derivative[0]>F(1,3)
report={'arithmetic':'exact fractions only; all inequalities strict','N':N,'b2_enclosure':coarse(b2),'b3_enclosure':coarse(b3),'C_exact':[str(x) for x in C],'C_enclosure':[coarse((x,x)) for x in C],'Re_exp_minus_6i_C_enclosure':coarse(real_prefix),'tail_exact':str(tail),'tail_less_than':'1/1000','dimensionless_outward_derivative_enclosure':coarse(derivative),'derivative_strictly_greater_than':'1/3','all_assertions_passed':True}
(base/'sphere_exact_v2_raw.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report))
