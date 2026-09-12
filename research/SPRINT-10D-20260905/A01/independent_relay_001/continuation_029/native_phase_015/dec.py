from pathlib import Path
from decimal import Decimal as D,getcontext
import json,time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
getcontext().prec=180
N=300
def trig(x):
    u=s=x;v=c=D(1)
    for m in range(1,1500):
        u*=-x*x/D(2*m*(2*m+1));v*=-x*x/D((2*m-1)*2*m);s+=u;c+=v
        if abs(u)+abs(v)<D('1e-150'):break
    return s,c
def jy(x,n=N):
    x=D(x);s,c=trig(x); y=[-c/x,-c/x**2-s/x]
    for l in range(1,n):y.append(D(2*l+1)/x*y[-1]-y[-2])
    j=[];lead=D(1)
    for l in range(n+1):
        if l:lead*=x/D(2*l+1)
        u=v=lead
        for m in range(1,1500):
            u*=-x*x/D(2*m*(2*l+2*m+1));v+=u
            if abs(u)<D('1e-150')*max(abs(lead),D('1e-150')):break
        j.append(v)
    return j,y
def radial(a,r,n=N):
    ja,ya=jy(a,n);jr,yr=jy(r,n);v=[]
    for l in range(n+1):
        den=ja[l]**2+ya[l]**2
        re=-D(2*l+1)*ja[l]*(ja[l]*jr[l]+ya[l]*yr[l])/den
        im=-D(2*l+1)*ja[l]*(ja[l]*yr[l]-ya[l]*jr[l])/den
        v.append([(re,im),(-im,re),(-re,-im),(im,-re)][l%4])
    return v
def ev(a,r,mu,v=None):
    a,r,mu=map(D,(a,r,mu)); v=radial(a,r) if v is None else v
    P=[D(1),mu];Pd=[D(0),D(1)]
    for l in range(1,len(v)-1):
        P.append((D(2*l+1)*mu*P[-1]-D(l)*P[-2])/D(l+1))
        Pd.append((D(2*l+1)*(P[-2]+mu*Pd[-1])-D(l)*Pd[-2])/D(l+1))
    sr=sum(t[0]*P[l] for l,t in enumerate(v));si=sum(t[1]*P[l] for l,t in enumerate(v))
    sm=sum(t[0]*Pd[l] for l,t in enumerate(v));sn=sum(t[1]*Pd[l] for l,t in enumerate(v))
    s,c=trig(r*mu);ur=c+sr;ui=s+si;um=-r*s+sm;un=r*c+sn
    J=ur*un-ui*um
    return {'a':str(a),'r':str(r),'mu':str(mu),'us':[str(sr),str(si)],'U':[str(ur),str(ui)],'U_mu':[str(um),str(un)],'J':str(J),'J_div_gap_squared':str(J/(r-a)**2)}
if __name__=='__main__':
    t0=time.time();out=[ev('20','4','-.925'),ev('3','3.75','1'),ev('40','200','-.955')]
    res={'status':'high precision exploratory, not directed interval certificate','N':N,'precision':180,'seconds':time.time()-t0,'results':out}
    (p/'dec.json').write_bytes(json.dumps(res,indent=2).encode());print(json.dumps(res,indent=2))
