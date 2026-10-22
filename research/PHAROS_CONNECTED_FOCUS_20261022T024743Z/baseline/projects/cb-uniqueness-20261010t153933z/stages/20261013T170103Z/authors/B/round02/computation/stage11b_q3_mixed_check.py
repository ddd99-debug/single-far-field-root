"""Exact finite coefficient check, not a physical pair or an infinite proof.

Question: Does the complete n+8 two-wall recursion at tau=t,
delta=-1/6 give [u v] C_n=-6 and [u^3] C_n=0 when
D5=u and S7=v*t? Includes the low origin n=2 and later n=8.
All computation must be run through pharos compute default tier.
"""
import json
import math
from functools import lru_cache
from pathlib import Path
import sympy as sp

t, u, v = sp.symbols("t u v")

def clean(poly):
    return {ab: sp.expand(c) for ab,c in poly.items() if c != 0}

def add(*polys):
    out={}
    for p in polys:
        for ab,c in p.items():
            out[ab]=out.get(ab,0)+c
    return clean(out)

def scale(p,c):
    return clean({ab:c*x for ab,x in p.items()})

def harmonic(r,sine=False):
    out={}
    for b in range(r+1):
        if b%2==int(sine):
            out[(r-b,b)]=sp.Integer((-1)**(b//2)*math.comb(r,b))
    return out

def D(p):
    out={ab:sp.diff(c,t) for ab,c in p.items()}
    for (a,b),c in p.items():
        if a:
            key=(a-1,b+1)
            out[key]=out.get(key,0)+t*a*c
        if b:
            key=(a+1,b-1)
            out[key]=out.get(key,0)-t*b*c
    return clean(out)

def lap_inverse(p):
    # Finite I_X series, with exact coefficients.
    out={}
    for (a,b),c in p.items():
        for q in range(b//2+1):
            factor=sp.Rational((-1)**q*math.factorial(b)*math.factorial(a),
                               math.factorial(b-2*q)*math.factorial(a+2*q+2))
            key=(a+2*q+2,b-2*q)
            out[key]=out.get(key,0)+factor*c
    return clean(out)

def run(n):
    ceiling=n+8
    walls={1:{3:-sp.Rational(1,12),5:u/2,7:v*t/2},
           2:{3:-sp.Rational(1,12),5:-u/2,7:v*t/2}}

    @lru_cache(None)
    def wall_power(i,p):
        if p==0:
            return {0:sp.Integer(1)}
        out={}
        for r,c in wall_power(i,p-1).items():
            for s,d in walls[i].items():
                if r+s<=ceiling:
                    out[r+s]=out.get(r+s,0)+c*d
        return {r:sp.expand(c) for r,c in out.items()}

    def shifts(states,r):
        s1=s2=0
        for deg,poly in states.items():
            if deg>=r:
                continue
            for (a,b),c in poly.items():
                s1+=c*wall_power(1,b).get(r-a,0)
                s2+=(-1)**a*c*wall_power(2,a).get(r-b,0)
        return sp.expand(s1),sp.expand(s2)

    alpha=sp.Rational(n-2,6)
    assert alpha.q==1
    lead=t**int(alpha)

    def build(free,terminal):
        states={n:scale(harmonic(n,True),lead)}
        residuals={}
        for r in range(n+1,terminal+1):
            old=states.get(r-2,{})
            source=scale(add(D(D(old)),old),-1) # k^2=1, all Q_a,a>0 zero
            particular=lap_inverse(source)
            s1,s2=shifts(states,r)
            section=add(particular,scale(harmonic(r),-s1-particular.get((r,0),0)))
            if r%2:
                sinray=(-1)**((r-1)//2)
                section=add(section,scale(harmonic(r,True),
                                         (-s2-section.get((0,r),0))/sinray))
            else:
                sigma=(-1)**(r//2)
                residuals[r]=sp.expand(-sigma*(section.get((0,r),0)+s2))
                section=add(section,scale(harmonic(r,True),free.get(r,0)))
            states[r]=section
        return states,residuals

    def inverse(f,j):
        aj=sp.Rational(j-2,6)
        poly=sp.Poly(sp.expand(f),t)
        return sp.expand(sum(c*t**r[0]/(r[0]-aj) for r,c in poly.terms()))

    _,r1=build({},n+4)
    assert sp.expand(r1[n+2])==0
    z1=inverse(-sp.Rational(n+3,n+2)*r1[n+4],n+2)
    _,r2=build({n+2:z1},n+6)
    assert sp.expand(r2[n+4])==0
    z2=inverse(-sp.Rational(n+5,n+4)*r2[n+6],n+4)
    _,r3=build({n+2:z1,n+4:z2},n+8)
    assert sp.expand(r3[n+4])==0
    assert sp.expand(r3[n+6])==0
    functional=sp.expand(r3[n+8]).coeff(t,int(alpha)+1)/n
    functional=sp.expand(functional)
    mixed=functional.coeff(u,1).coeff(v,1)
    cubic=functional.coeff(u,3)
    result={"n":n,"alpha_n":str(alpha),"C_n":str(functional),
            "uv_coefficient":str(mixed),"u3_coefficient":str(cubic),
            "prediction_uv": "-6", "prediction_u3":"0",
            "checks_pass":bool(mixed==-6 and cubic==0)}
    print(json.dumps(result),flush=True)
    return result

if __name__=="__main__":
    results=[run(n) for n in (2,8)]
    data={"purpose":"exact full finite-row coefficient evidence only",
          "geometry_germs":"tau=t, delta=-1/6, x=y=a=e=0, k=1",
          "walls":"f1=-r^3/12+u*r^5/2+v*t*r^7/2; f2=-r^3/12-u*r^5/2+v*t*r^7/2",
          "results":results,"all_pass":all(r["checks_pass"] for r in results)}
    Path(__file__).with_suffix(".json").write_text(json.dumps(data,indent=2)+"\n")
    assert data["all_pass"]
