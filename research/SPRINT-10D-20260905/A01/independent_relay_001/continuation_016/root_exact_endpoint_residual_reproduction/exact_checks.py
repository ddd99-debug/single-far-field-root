"""Exact rational diagnostic checks, not an infinite signed-growth certificate."""
from fractions import Fraction as F
from math import factorial, comb
import json

DEG = 6
def const(x): return [F(x)] + [F(0)]*DEG
def add(a,b): return [x+y for x,y in zip(a,b)]
def neg(a): return [-x for x in a]
def sub(a,b): return add(a,neg(b))
def scale(a,c): return [x*c for x in a]
def mul(a,b): return [sum(a[k]*b[n-k] for k in range(n+1)) for n in range(DEG+1)]
def inv(a):
    assert a[0]
    out=[1/a[0]]
    for n in range(1,DEG+1): out.append(-sum(a[k]*out[n-k] for k in range(1,n+1))/a[0])
    return out
def div(a,b): return mul(a,inv(b))
def reflect(a): return [x*(-1)**n for n,x in enumerate(a)]

# h=i*epsilon is a formal parameter. Every coefficient is rational.
h=[F(0),F(1)]+[F(0)]*(DEG-1)
cases=[]
for seed in range(1,13):
    alpha=F(2,5)
    Qj=alpha**(seed+2); Q2=alpha**(seed+4)
    eta=F(seed+1,97); etab=F(seed+2,83)
    eta2=F(seed+3,149); etab2=F(seed+5,157)
    ja=F(seed+1,43); jb=F(seed+2,47)
    ja2=F(seed+3,61); jb2=F(seed+4,67)
    q=scale(div(sub(const(1),scale(h,etab)),sub(const(1),scale(h,eta))),Qj)
    q2=scale(div(sub(const(1),scale(h,etab2)),sub(const(1),scale(h,eta2))),Q2)
    qb=reflect(q); qb2=reflect(q2)
    delta=sub(q,qb); delta2=sub(q2,qb2); dd=sub(qb2,qb)
    s=Q2-Qj; theta=eta-etab; theta2=eta2-etab2
    e=Q2*theta2-Qj*theta
    N0=jb-Qj*ja+jb2-Q2*ja2
    N1=Qj*theta*ja+Q2*theta2*ja2
    phi=scale(div(add(sub(const(jb),scale(qb,ja)),sub(const(jb2),scale(qb2,ja2))),dd),F(1,2))
    phi0=N0/(2*s); phi1=N1/(2*s)+N0*e/(2*s*s)
    kap=F(seed*(seed-1),2*(2*seed+1)); kap2=F((seed+2)*(seed+1),2*(2*seed+5))
    pp=scale(div(delta,dd),kap)
    tt=scale(div(delta2,dd),-(kap2+1))
    P=2*kap*Qj*theta/s; T=-2*(kap2+1)*Q2*theta2/s
    assert q[0]==Qj and q[1]==Qj*theta and q[2]==Qj*theta*eta
    assert phi[0]==phi0 and phi[1]==phi1
    assert pp[0]==tt[0]==0 and pp[1]==P and tt[1]==T
    # An h^2 term is real at h=i*epsilon; h^3 is the next imaginary term.
    cases.append({'seed':seed,'phi0':str(phi0),'phi1':str(phi1),'P':str(P),'T':str(T)})

beta_count=0
for t in (F(1,2),F(2,3),F(3,4)):
    for n in range(7):
        for j in range(1,7):
            nodes=[(n+2*h+1)*(n+2*h+2) for h in range(j+1)]
            dd=F(0)
            for hh in range(j+1):
                den=1
                for kk in range(j+1):
                    if kk!=hh: den*=nodes[hh]-nodes[kk]
                dd+=t**(n+2*hh+2)/den
            integral=F(0)
            for u in range(j):
                for v in range(j):
                    integral+=F((-1)**(u+v)*comb(j-1,u)*comb(j-1,v))*t**(2*v)/F(2*n+5+2*u+2*v,2)
            rhs=F((-1)**j,4**j*factorial(j)*factorial(j-1))*t**(n+2)*(1-t*t)*integral
            assert dd==rhs
            beta_count+=1

rotation_checks=[]
for l in range(2,20):
    assert (1j)**l * (-1j)**(l-2) == -1
    assert (1j)**l * (-1j)**(l+2) == -1
    rotation_checks.append(l)

print(json.dumps({'arithmetic':'fractions.Fraction; phase units 0,+/-1,+/-i only',
                  'forcing_first_radiation_cases':cases,
                  'spectral_all_index_beta_finite_checks':beta_count,
                  'rotated_two_degree_phase_checks':rotation_checks,
                  'scope':'Finite exact algebra diagnostics only; analytic bounds are in PROOF_NEW.md. No signed-source lower or physical endpoint computed.'},indent=2))
