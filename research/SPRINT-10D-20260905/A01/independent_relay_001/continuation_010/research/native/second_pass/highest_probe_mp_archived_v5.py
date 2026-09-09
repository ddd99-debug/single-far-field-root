"""Arb/Acb angular-arithmetic version of highest_probe.
This remains an uncertified angular/spectral truncation of the actual recurrence.
It does not certify the infinite seed, quadrature remainder, or spectral tail.
"""
import argparse, json, math, types
from pathlib import Path
from flint import arb, acb, ctx
import highest_probe as hp

# The base algorithm is unchanged; literal complex constants become Acb too.
core_path=Path(__file__).with_name('highest_probe.py')
core=core_path.read_text(encoding='utf8').replace('1j','acb(0,1)').replace('0j','acb(0)').replace('ctx.prec=192','ctx.prec=384')
exec(compile(core,str(core_path)+' [Acb literal adaptation]','exec'),hp.__dict__)

ctx.prec=384
hp.float=lambda x:x
hp.c=lambda x:acb(x)
hp.math=types.SimpleNamespace(**{k:getattr(math,k) for k in dir(math)})
hp.math.pi=arb.pi()
hp.math.sqrt=lambda x:arb(x).sqrt()
hp.math.exp=lambda x:arb(x).exp()
hp.math.lgamma=lambda x:arb(x).lgamma()
hp.cmath=types.SimpleNamespace(exp=lambda x:acb(x).exp())

def root(lo,hi):
    lo,hi=arb(lo),arb(hi)
    for _ in range(150):
        mid=(lo+hi)/2
        if (lo.sin()-lo*lo.cos())*(mid.sin()-mid*mid.cos())>0:lo=mid
        else:hi=mid
    return (lo+hi)/2
hp.root=root

def gaussian(q):
    xs=[];ws=[]
    for i in range(q):
        x=(arb.pi()*(arb(i)+arb(3)/4)/(arb(q)+arb(1)/2)).cos()
        for _ in range(18):
            p0,p1=arb(1),x
            for l in range(2,q+1):p0,p1=p1,(((2*l-1)*x*p1-(l-1)*p0)/l).mid()
            dp=q*(x*p1-p0)/(x*x-1);dx=p1/dp;x=(x-dx).mid()
            if abs(dx)<arb('1e-48'):break
        xs.append(x);ws.append((2/((1-x*x)*dp*dp)).mid())
    return xs,ws
hp.gaussian=gaussian

def norm_legendre(m,L,xs):
    C=(arb(2*m+1)/(4*arb.pi())*arb(math.factorial(2*m))/arb(2**(2*m)*math.factorial(m)**2)).sqrt()
    rows=[[(-1)**m*C*(1-x*x).sqrt()**m for x in xs]]
    if L==m:return rows
    rows.append([arb(2*m+3).sqrt()*x*v for x,v in zip(xs,rows[0])])
    for l in range(m+2,L+1):
        aa=(arb(4*l*l-1)/(l*l-m*m)).sqrt()
        bb=(arb((2*l+1)*((l-1)**2-m*m))/((2*l-3)*(l*l-m*m))).sqrt()
        rows.append([(aa*x*p-bb*q).mid() for x,p,q in zip(xs,rows[-1],rows[-2])])
    return rows
hp.norm_legendre=norm_legendre

def serialize(x):
    if isinstance(x,arb):return float(x)
    if isinstance(x,acb):return [float(x.real),float(x.imag)]
    raise TypeError(type(x).__name__)
old_dumps=json.dumps
hp.json.dumps=lambda x,**kw:old_dumps(x,default=serialize,**kw)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--N',type=int,default=14);p.add_argument('--L',type=int,default=96);p.add_argument('--Q',type=int,default=256);p.add_argument('--seedL',type=int,default=48);p.add_argument('--output',required=True);v=p.parse_args()
    result=hp.run(v.N,v.L,v.Q,v.seedL)
    result['arithmetic']='flint 384-bit seed, radial values, quadrature and recurrence; midpoint resets in angular recurrences; finite remainder bounds NOT supplied'
    with open(v.output,'x',encoding='utf8') as f:f.write(old_dumps(result,default=serialize,indent=2))
