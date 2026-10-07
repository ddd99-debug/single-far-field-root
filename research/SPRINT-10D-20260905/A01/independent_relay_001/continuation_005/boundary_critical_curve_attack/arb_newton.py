"""Arb-enclosed full-series values/Jacobians and diagnostic Newton trajectories.

No convergent Newton trajectory alone is treated as a root certificate.
Coordinates are exact decimal a=kR and b=a*theta. The full complex series
and its two first derivative tails are enclosed using the proved estimates
in relay/sphere_test/EXACT_SERIES_AND_LIMIT.md, reproduced in RESULT.md.
"""
from pathlib import Path
from fractions import Fraction
import math
import time
import json
from flint import arb,acb,ctx

OUT=Path(__file__).resolve().parent
II=acb(0,1)


def full_value(a_text,b_text,need_derivatives=True):
    av=float(Fraction(a_text))
    lower=max(Fraction(1,10),Fraction(math.floor(av)-1))
    upper=Fraction(math.ceil(av)+1)
    assert lower < Fraction(a_text) < upper
    N=math.ceil(2*float(upper)+80)
    ctx.prec=4*N+512
    a=arb(a_text); b=arb(b_text)
    theta=b/a; mu=theta.cos(); sine=theta.sin()
    p0=arb(1);p1=mu;dp0=arb(0);dp1=arb(1)
    s0=acb(1);s1=1/a-II;ds0=acb(0);ds1=-1/a**2
    c1=3*II/s1
    G=1+c1*p1
    Ga=-c1*ds1/s1*p1
    Gt=c1
    A=arb(str(upper));alpha=arb(str(lower))
    bound=3*A
    for n in range(1,N):
        sn=(2*n+1)*s1/a-s0
        dsn=(2*n+1)*(ds1/a-s1/a**2)-ds0
        pn=((2*n+1)*mu*p1-n*p0)/(n+1)
        dpn=((2*n+1)*(p1+mu*dp1)-n*dp0)/(n+1)
        s0,s1=s1,sn;ds0,ds1=ds1,dsn
        p0,p1=p1,pn;dp0,dp1=dp1,dpn
        cn=(2*n+3)*(II**(n+1))/sn
        G+=cn*pn
        if need_derivatives:
            Ga+=-cn*dsn/sn*pn
            Gt+=cn*dpn
        bound=bound*A*(2*n+3)/(2*n+1)**2
    M=N+1
    first=bound*A*(2*N+3)/(2*N+1)**2
    ratio=A*(2*M+3)/(2*M+1)**2
    assert ratio<1
    tail=first/(1-ratio)
    tail_a=first*((2+M/alpha)/(1-ratio)+ratio/(alpha*(1-ratio)**2))
    tail_t=first/2*(M*(M+1)/(1-ratio)+(2*M+1)*ratio/(1-ratio)**2+
                    ratio*(1+ratio)/(1-ratio)**3)
    G+=acb(arb(0,tail),arb(0,tail))
    if need_derivatives:
        Ga+=acb(arb(0,tail_a),arb(0,tail_a))
        Gt+=acb(arb(0,tail_t),arb(0,tail_t))
        # Exact chain rule at fixed b and fixed a, respectively.
        Fa=Ga+Gt*sine*b/a**2
        Fb=-Gt*sine/a
    else:
        Fa=Fb=None
    assert G.is_finite() and not tail.contains(0)
    return G,Fa,Fb,{"a":a_text,"b":b_text,"mu_enclosure":mu.str(35),
                    "N":N,"precision_bits":ctx.prec,"tail":tail.str(10),
                    "tail_a":tail_a.str(10),"tail_mu":tail_t.str(10),
                    "G":G.str(35),"abs_G":abs(G).str(35),
                    "point_zero_excluded":not G.contains(0)}


def newton(a_text,b_text,steps=18,phase_normalized=False):
    trace=[]
    for j in range(steps):
        G,Fa,Fb,row=full_value(a_text,b_text)
        if phase_normalized:
            lam=1+arb.pi()/2
            phase=acb(0,-lam*arb(a_text)).exp()
            Fa=phase*(Fa-II*lam*G)
            Fb=phase*Fb
            G=phase*G
            row["Newton_function"]="exp(-i(1+pi/2)a) G; same zeros"
        determinant=Fa.real*Fb.imag-Fa.imag*Fb.real
        row["iteration"]=j
        row["jacobian_determinant"]=determinant.str(20)
        trace.append(row)
        if determinant.contains(0):
            return {"trace":trace,"stop":"Jacobian determinant enclosure contains zero"}
        da=(G.real*Fb.imag-G.imag*Fb.real)/determinant
        db=(Fa.real*G.imag-Fa.imag*G.real)/determinant
        # Damping is only a search choice, never part of a root certificate.
        damp=max(1.0,abs(float(da.mid()))/(.15*float(Fraction(a_text))),
                 abs(float(db.mid()))/.7)
        next_a=arb(a_text)-da/arb(str(damp))
        next_b=arb(b_text)-db/arb(str(damp))
        row["undamped_step_a"]=da.str(25);row["undamped_step_b"]=db.str(25)
        row["damping"]=damp
        a_text=next_a.mid().str(65,radius=False,more=True)
        b_text=next_b.mid().str(65,radius=False,more=True)
        aa=float(Fraction(a_text));bb=float(Fraction(b_text))
        if aa<=.6 or aa>2500 or bb<=0 or bb>=math.pi*aa:
            return {"trace":trace,"stop":"bounded search region exited","next":[a_text,b_text]}
        if abs(float(da.mid()))<1e-35 and abs(float(db.mid()))<1e-35:
            return {"trace":trace,"stop":"candidate requires separate interval root certificate",
                    "candidate":[a_text,b_text]}
    return {"trace":trace,"stop":"fixed iteration budget"}


def main():
    started=time.time()
    ans={"status":"Full-series Arb finite-point checks and analytic-Jacobian Newton diagnostics; no root certificate",
         "coordinates":"a=kR, b=a theta, mu=cos(b/a); all stored input decimals are exact",
         "runs":[],"point_checks":[]}
    for a in ["30","100","300","600","1200"]:
        for b in ["2.4","5.5"]:
            result=newton(a,b)
            result["start"]=[a,b]
            ans["runs"].append(result)
            print(json.dumps({"start":[a,b],"stop":result["stop"],
                              "last":{x:result["trace"][-1][x] for x in ["a","b","abs_G","point_zero_excluded"]}}),flush=True)
            (OUT/"arb_newton_results.json").write_text(json.dumps(ans,indent=2)+"\n",encoding="utf-8")
    # New grid minimum, evaluated using exact printed float coordinates.
    scan=json.loads((OUT/"new_region_scan.json").read_text(encoding="utf-8"))
    row=min(scan["minima"],key=lambda x:x["G_abs"])
    a=str(row["a"])
    # This deliberately chooses the exact decimal b produced from the printed theta;
    # the resulting certified point is recorded rather than conflated with binary grid coordinates.
    b=str(row["a"]*row["theta"])
    ans["point_checks"].append(full_value(a,b)[3])
    ans["seconds"]=time.time()-started
    (OUT/"arb_newton_results.json").write_text(json.dumps(ans,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"done":True,"seconds":ans["seconds"],"point_checks":ans["point_checks"]}),flush=True)


if __name__=="__main__":
    main()
