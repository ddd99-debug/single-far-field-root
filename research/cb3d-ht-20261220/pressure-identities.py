"""Author checks of exact algebra inside D. No numerical PDE solver or re-review.
Use with SymPy 1.14, without -O. Each residual must simplify to exactly zero.
"""
from pathlib import Path
from hashlib import sha256
import json
import sys
import sympy as s

if not __debug__:
    sys.exit("Run without -O")

root=Path(__file__).resolve().parent
source=sha256((root/"review-tilt/manuscript.md").read_bytes()).hexdigest()
assert source=="155487d6a9aa7c90f695932086dc7bf3763538fc93a3bacbf7f77bb5fbf6cc34"
rows=[]
def eq(key,z):
    z=s.simplify(s.expand_complex(z))
    assert z==0,(key,z)
    rows.append(dict(test=key,residual=str(z)))
def real(names):
    return s.symbols(names,real=True)
def c(name):
    a,b=real(name+'R '+name+'I')
    return a+s.I*b
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def sq(z):
    return s.conjugate(z)*z
def prod(a,b):
    return s.re(s.conjugate(a)*b)
I=s.I
r=s.Symbol("r",real=True,positive=True)

# D 4, 7–9. Work at an angular point in geodesic coordinates.
u,ur=c('u'),c('v')
du=[c('a'),c('b')]
dur=[c('ar'),c('br')]
lap=c("lap")
urr=-u-lap/r**2
radial=2*prod(ur,urr)+2*prod(u,ur)+2*sum(sq(x) for x in du)/r**3
radial-=2*sum(prod(x,y) for x,y in zip(du,dur))/r**2
angular=2*(sum(prod(x,y) for x,y in zip(dur,du))+prod(ur,lap))/r**2
eq("D7 polar flux divergence",radial+angular-2*sum(sq(x) for x in du)/r**3)
slope=real("b1 b2")
trace=[-ur*h for h in slope]
Ewall=sq(ur)-sum(sq(x) for x in trace)/r**2
Jwall=[2*prod(ur,x)/r**2 for x in trace]
eq("D7 upper graph",Ewall-dot(slope,Jwall)-sq(ur)*(1+dot(slope,slope)/r**2))

# Difference between weighted and unweighted radial energy densities.
# Integrals of d_r|u|^2 and d_r(r|w|^2) vanish by both endpoint traces.
eq("D9 square root weight",sq(s.sqrt(r)*ur+u/(2*s.sqrt(r)))-r*sq(ur)-sq(u)/(4*r)-prod(u,ur))
eq("D30 radial conjugation",sq(u+r*ur)-r**2*sq(ur)-sq(u)-2*r*prod(u,ur))

# D10 full three-dimensional divergence in a frame where x = (0,0,r).
# The symmetric Hessian has the exact Helmholtz trace. No incoming derivative
# identity is imposed on the exterior field.
F=c("F")
g=[c("g"+str(j)) for j in range(3)]
hh=[[None]*3 for j in range(3)]
for i in range(3):
    for j in range(i,3):
        hh[i][j]=hh[j][i]=c("h"+str(i)+str(j))
hh[2][2]=-F-hh[0][0]-hh[1][1]
b,bp=real("b bp")
M=r*g[2]+(1-I*b)*F
dM=[r*hh[2][i]+(2-I*b)*g[i]-(I*bp*F if i==2 else 0) for i in range(3)]
gradsq=sum(sq(x) for x in g)
div=2*sum(prod(dM[i],g[i])+prod(M,hh[i][i]) for i in range(3))
div+=3*(sq(F)-gradsq)+2*r*(prod(F,g[2])-sum(prod(g[i],hh[2][i]) for i in range(3)))
eq("D10 volume identity",div-gradsq-sq(F)+2*bp*s.im(s.conjugate(F)*g[2]))
rad=2*prod(M.subs(b,r),g[2])+r*(sq(F)-gradsq)
expected=r*(sq(g[2]-I*F)-sq(g[0])-sq(g[1]))+2*prod(F,g[2])
eq("D10 outgoing sphere flux",rad-expected)

# Boundary data F_in = -p, F_out = -p, grad F_out = grad F_in + nu q.
# Divide through by the common unit phase p and use q to denote q/p.
# z = x.d, alpha = x.nu, gamma = d.nu, |d|=|nu|=1.
q=c("q")
z,alpha,gamma=real("z alpha gamma")
M0=-1+I*(b-z)
M1=M0+alpha*q
gn0=-I*gamma
gn1=gn0+q
delta_norm=sq(q)+2*prod(gn0,q)
jump=2*prod(M1,gn1)-2*prod(M0,gn0)-alpha*delta_norm
Psi=1+I*(b-z)
eq("D10 conormal jump",jump-alpha*sq(q)+2*s.re(Psi*q))
eq("D10 interior forcing",1+1-2*bp*s.im((-1)*(-I*z/r))-2*(1-bp*z/r))

# D13 product rule, independently for one derivative.
xi,dx=real("xi dxi")
eq("D13 cutoff identity",sq(xi*ur+dx*u)-prod(ur,xi**2*ur+2*xi*dx*u)-dx**2*sq(u))

# D16 and D28. The length variable h is positive. These are first-projection
# constants, not a reduction of the chamber kernel to one mode.
h=s.Symbol("h",positive=True,real=True)
t=real("t")
C=h/s.pi
l2=C*s.integrate(s.sin(t)**2,(t,0,s.pi))
l1=C*s.integrate(s.sin(t),(t,0,s.pi))
eq("D16 sine normalization",s.pi*l1/(2*s.sqrt(2*h))-s.sqrt(l2))
A=s.integrate(s.sin(t)*s.cos(t),(t,0,s.pi))+I*s.integrate(s.sin(t)**2,(t,0,s.pi))
eq("D28 critical sine modulus squared",sq(A/s.pi)-l2.subs(h,s.pi)/(2*s.pi))
eq("D36 upper derivative sign",-s.exp(I*s.pi)-(-2*I/s.pi)*A)

# D31 distance variable. d1^2 = r^2 + rp^2 - 2 r rp cos(theta).
# Use the exact implicit derivative without making a paraxial approximation.
d,rp=s.symbols("d rp",positive=True)
mu=real("mu")
dr=(r-rp*mu)/d
D=1+dr
dd=s.diff(D,r)+s.diff(D,d)*dr
eq("D31 relative phase slope",dd-D*(1-dr)/d)
dmu=-d/(r*rp)
eq("D34 spherical area factor",-rp**2*2*s.pi*dmu/(4*s.pi*d)-rp/(2*r))
eq("D34 constant phase lower endpoint",-1/(2*I)-I/2)
eq("D29 product after the negative layer sign",(-I/2)*(-2*I)+1)
print(json.dumps(dict(manuscript_sha256=source,sympy=s.__version__,checks=rows),indent=2))
