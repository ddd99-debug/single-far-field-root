from pathlib import Path
import math,cmath,json,sys,time
sys.dont_write_bytecode=True
from two_base import Pair
p=Path(__file__).resolve().parent
def alpha(pair,mu,side=-1):
    s=math.sqrt(1-mu*mu)
    u,ur,uz=pair.eval(pair.a*s,side*pair.c+pair.a*mu)
    return s*ur+mu*uz
def root(a,c,mu,N=24):
    for it in range(18):
        pair=Pair(a,c,N);v=alpha(pair,mu)
        h=1e-5
        dc=(alpha(Pair(a,c+h,N),mu)-alpha(Pair(a,c-h,N),mu))/(2*h)
        dm=(alpha(pair,mu+h)-alpha(pair,mu-h))/(2*h)
        det=dc.real*dm.imag-dc.imag*dm.real
        if abs(det)<1e-10:return None
        xc=(-v.real*dm.imag+v.imag*dm.real)/det
        xm=(-dc.real*v.imag+dc.imag*v.real)/det
        fac=1
        while fac>1e-4:
            cc,mm=c+fac*xc,mu+fac*xm
            if a+.15<cc<a+18 and -.995<mm<.995:
                pp=Pair(a,cc,N)
                if abs(alpha(pp,mm))<abs(v):break
            fac*=.5
        else:return None
        c,mu=cc,mm
        if abs(xc)+abs(xm)<2e-8:
            return {'a':a,'c':c,'mu':mu,'N':N,'alpha':abs(alpha(pp,mu)),'boundary_residual':pp.residual(),'det':det}
    return None
def wind(vs):
    return sum(cmath.phase(vs[(i+1)%4]/vs[i]) for i in range(4))
if __name__=='__main__':
    out=[];starts=[];mins=[];t=time.time()
    for a in [1,2,3,4,5,6,8,10]:
        old=None;best=(1e9,0,0)
        for j in range(49):
            c=a+.25+j*.25;pair=Pair(a,c,24)
            mus=[-.98+i*1.96/64 for i in range(65)]
            vals=[alpha(pair,m) for m in mus]
            for m,v in zip(mus,vals):
                if abs(v)<best[0]:best=(abs(v),c,m)
            if old is not None:
                for i in range(64):
                    if abs(wind([old[i],vals[i],vals[i+1],old[i+1]]))>3:
                        starts.append((a,c-.125,(mus[i]+mus[i+1])/2))
            old=vals
        mins.append({'a':a,'best':best})
        print('grid',a,'roots cells',len(starts),'seconds',time.time()-t,flush=True)
    roots=[]
    for a,c,m in starts:
        r=root(a,c,m)
        if r and all(abs(r['a']-s['a'])+abs(r['c']-s['c'])+abs(r['mu']-s['mu'])>1e-4 for s in roots):
            roots.append(r);print(r,flush=True)
    checks=[]
    for r in roots:
        if r['boundary_residual']>.01:continue
        rr=root(r['a'],r['c'],r['mu'],40)
        if rr:
            ss=root(rr['a'],rr['c'],rr['mu'],56)
            checks.append([r,rr,ss])
    data={'status':'FLOATING_COLLOCATION_DIAGNOSTIC_NOT_CERTIFICATE','minima':mins,'cell_starts':starts,'roots':roots,'checks':checks,'seconds':time.time()-t}
    (p/'criticalL.json').write_bytes(json.dumps(data,indent=2).encode());print(json.dumps(data,indent=2))

