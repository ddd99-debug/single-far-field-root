"""Bounded complex-axis diagnostics for the actual quadratic central load.

Finite angular solve only. No infinite-error certificate or growth theorem.
Reuses the root's saved finite radial algebra without executing its output block.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,argparse
from flint import arb,acb,fmpq,ctx

here=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--cutoff",type=int,default=384)
parser.add_argument("--output",default="complex_axis_probe.json")
parser.add_argument("--t",type=int,nargs="+",default=[1,2,4,8,16])
args=parser.parse_args()
destination=here/args.output
if destination.exists():
    raise FileExistsError("Use a fresh output filename")
source=here.parent/"root_second_order/actual_forcing_arb_probe.py"
source_bytes=source.read_bytes()
namespace={"__file__":str(source)}
exec(compile(source_bytes.decode("utf-8").split("\nresult=")[0],str(source),"exec"),namespace)
ctx.prec=1536

def refine(which):
    entry=namespace["root_input"][which]
    left,right=fmpq(entry["left"]),fmpq(entry["right"])
    def sign(q):
        x=arb(q); value=x.sin()-x*x.cos()
        if value>0:return 1
        if value<0:return -1
        raise ArithmeticError("unresolved refinement sign")
    sl=sign(left)
    for _ in range(512):
        mid=(left+right)/2
        if sign(mid)==sl:left=mid
        else:right=mid
    return arb(arb((left+right)/2),arb((right-left)/2))

namespace["a"],namespace["b"]=refine("root_a"),refine("root_b")
a,b=namespace["a"],namespace["b"]
n=args.cutoff
rad,X,Y=namespace["finite_solution"](n)
ja,ha,jpa,hpa,jb,hb,jpb,hpb,tau=rad

def polys(z):
    P=[acb(1),z]; D=[acb(0),acb(1)]; E=[acb(0),acb(0)]
    for l in range(1,n):
        P.append(((2*l+1)*z*P[-1]-l*P[-2])/(l+1))
        D.append(((2*l+1)*(P[-2]+z*D[-1])-l*D[-2])/(l+1))
        E.append(((2*l+1)*(2*D[-2]+z*E[-1])-l*E[-2])/(l+1))
    return P,D,E

def contract(c,p):
    return sum((u*v for u,v in zip(c,p)),acb(0))

def reflect(c):return [v.conjugate() for v in c]

def brief(z):
    v=abs(z)
    return {"ball":z.str(25),"log_abs_midpoint":float(v.log().mid()) if v>0 else None}

rows=[]
for R,jj,hh,jp,hp in ((a,ja,ha,jpa,hpa),(b,jb,hb,jpb,hpb)):
    T=[hh[l]/ha[l] for l in range(n+1)]
    lam=[hp[l]/hh[l] for l in range(n+1)]
    Kc=[T[l]*Y[l] for l in range(n+1)]
    Lc=[lam[l]*Kc[l] for l in range(n+1)]
    Pc=[(2*l+1)*acb(0,1)**l*jp[l]+X[l]*hp[l]/ha[l] for l in range(n+1)]
    Gc=[-acb(0,1)*(2*l+1)*acb(0,1)**l/(R**2*hh[l]) for l in range(n+1)]
    BK=[-l*(l-1)*Kc[l]+2*(2*l+1)*sum(Kc[l+2::2],acb(0)) for l in range(n+1)]
    PC=[lam[l].real*BK[l].conjugate() for l in range(n+1)]
    LC=[lam[l].real*Kc[l] for l in range(n+1)]
    PJ=[acb(0,1)*lam[l].imag*BK[l].conjugate() for l in range(n+1)]
    LJ=[acb(0,1)*lam[l].imag*Kc[l] for l in range(n+1)]
    for t in args.t:
        z=acb(0,t); pp,dd,ee=polys(z); s2=1-z*z
        K,Ks=contract(Kc,ee),contract(reflect(Kc),ee)
        L,Ls=contract(Lc,ee),contract(reflect(Lc),ee)
        P,Ps=contract(Pc,pp),contract(reflect(Pc),pp)
        G,Gs=contract(Gc,pp),contract(reflect(Gc),pp)
        q=-(K*P+s2*Ks*L-Ks*Ps-s2*K*Ls)/(2*acb(0,1)*jp[1])
        def part(pc,lc):
            p,ps=contract(pc,pp),contract(reflect(pc),pp)
            ll,ls=contract(lc,ee),contract(reflect(lc),ee)
            return -(K*p+s2*Ks*ll-Ks*ps-s2*K*ls)/(2*acb(0,1)*jp[1])
        cpart=part(PC,LC)
        jpart=part(PJ,LJ)
        gpart=-(K*G-Ks*Gs)/(2*acb(0,1)*jp[1])
        rows.append({"radius":R.str(18),"imaginary_t":t,"K":brief(K),"K_sharp":brief(Ks),
                     "G":brief(G),"G_sharp":brief(Gs),"central_q":brief(q),
                     "real_DtN_part":brief(cpart),"radiation_part":brief(jpart),
                     "plane_residual_part":brief(gpart),
                     "finite_split_residual":brief(q-cpart-jpart-gpart)})
result={"status":"FINITE_COMPLEX_AXIS_EXPLORATION_ONLY",
        "completed_at_utc":datetime.now(timezone.utc).isoformat(),
        "source":str(source),"source_sha256":hashlib.sha256(source_bytes).hexdigest(),
        "first_order_cutoff":n,"precision_bits":ctx.prec,"rows":rows,
        "scope":"Actual finite first-order quadratic load; no asymptotic or infinite first-order tail certification.",
        "not_the_defect":"These q_R(t) values have not applied the Re tau_l multiplier or subtracted the other radius."}
destination.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
for row in rows:
    print(json.dumps({k:(v["log_abs_midpoint"] if isinstance(v,dict) else v)
                      for k,v in row.items()}),flush=True)
