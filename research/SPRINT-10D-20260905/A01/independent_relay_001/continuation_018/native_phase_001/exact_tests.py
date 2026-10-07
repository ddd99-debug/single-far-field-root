"""Reproduce exact auxiliary PDE checks and noncertifying growth diagnostics.
No third-party packages. No numerical output below is an original-problem certificate.
"""
from fractions import Fraction as F
import math, json
from pathlib import Path

OUT=Path(__file__).resolve().parent
I=(F(0),F(1)); ONE=(F(1),F(0)); ZERO=(F(0),F(0))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,t): return (a[0]*t,a[1]*t)
def conj(a): return (a[0],-a[1])
def clean(p): return {q:v for q,v in p.items() if v!=ZERO}
def padd(p,q):
    r=dict(p)
    for k,v in q.items():r[k]=add(r.get(k,ZERO),v)
    return clean(r)
def pmul(p,q):
    r={}
    for a,c in p.items():
        for b,d in q.items():
            k=tuple(x+y for x,y in zip(a,b))
            r[k]=add(r.get(k,ZERO),mul(c,d))
    return clean(r)
def pc(p):return {tuple(-x for x in a):conj(c) for a,c in p.items()}
def deriv(p,j):return clean({a:mul(c,scale(I,a[j])) for a,c in p.items()})
def pscale(p,t):return clean({a:scale(c,t) for a,c in p.items()})
def imagpart(p): # (p-conj p)/(2i)
    return {a:mul(c,(F(0),F(-1,2))) for a,c in padd(p,pscale(pc(p),F(-1))).items()}
def helmh(p):return clean({a:scale(c,1-sum(x*x for x in a)) for a,c in p.items()})
def wall0(p):
    r={}
    for a,c in p.items():
        k=(a[0],a[1],F(0))
        r[k]=add(r.get(k,ZERO),c)
    return clean(r)
alpha,beta=F(3,5),F(4,5)
u={(alpha,F(0),beta):(F(0),F(-1,2)),(alpha,F(0),-beta):(F(0),F(1,2))}
u2={(F(0),F(0),F(1)):(F(0),F(-1,2)),(F(0),F(0),F(-1)):(F(0),F(1,2))}
assert helmh(u)=={}
assert wall0(u)=={}
assert imagpart(pmul(pc(u),deriv(u,2)))=={}
a=wall0(deriv(padd(u,u2),2))
phase=imagpart(pmul(pc(a),deriv(deriv(a,0),0)))
expected={(alpha,F(0),F(0)):(F(0),F(18,125)),(-alpha,F(0),F(0)):(F(0),F(-18,125))}
assert phase==expected # -(36/125)sin(3x/5)
exact={"rational_PDE_residual":str(helmh(u)),"zero_plane_trace":str(wall0(u)),
       "normal_current":str(imagpart(pmul(pc(u),deriv(u,2)))),
       "phase_defect_exact":"-(36/125) sin(3x/5)","assertions":"all passed"}
def dfact(n):
    z=1
    for j in range(n,0,-2):z*=j
    return z
def sph(l,z):
    # j by convergent power series; y by stable dominant-solution forward recurrence.
    term=z**l/dfact(2*l+1)
    j=term
    for m in range(1,200):
        term *= -z*z/(2*m*(2*l+2*m+1))
        old=j;j+=term
        if j==old:break
    n0=-math.cos(z)/z
    if l==0:return j,n0
    n1=-math.cos(z)/z**2-math.sin(z)/z
    for m in range(1,l):n0,n1=n1,(2*m+1)*n1/z-n0
    return j,n1
growth=[]
for l in [1,5,11,21,41,61,81]:
    ja,na=sph(l,math.pi); jb,nb=sph(l,2*math.pi)
    cabs=2*l+1
    growth.append({"l":l,"abs_forced_outgoing_coefficient":cabs,
                   "log10_pole_mode_at_pi":math.log10(cabs*math.hypot(ja,na)),
                   "log10_pole_mode_at_2pi":math.log10(cabs*math.hypot(jb,nb))})
phase_repair=[]
for l in [0,1,5,11,21,31]:
    ja,na=sph(l,0.5);jb,nb=sph(l,1.0)
    A=(2*l+1)*(1j**l);D=na*nb+ja*jb
    x=(-A.imag*ja*nb-A.real*ja*jb)/D
    y=(A.real*na*jb-A.imag*ja*jb)/D
    c=complex(x,y)
    wa=A*ja+c*complex(ja,na);wb=A*jb+c*complex(jb,nb)
    phase_repair.append({"l":l,"determinant":D,"abs_c":abs(c),
                         "relative_imag_inner":abs(wa.imag)/(1+abs(wa)),
                         "relative_real_outer":abs(wb.real)/(1+abs(wb))})
report={"classification":"Exact rational auxiliary identities; floating-point diagnostics separately, not certificates",
        "exact":exact,"forced_tail_growth":growth,"phase_rotated_boundary_diagnostics":phase_repair}
(OUT/"exact_tests_output.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2))

