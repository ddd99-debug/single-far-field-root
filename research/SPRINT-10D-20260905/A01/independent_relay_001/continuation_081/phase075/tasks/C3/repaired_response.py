"""Independently solve unit-plane scattering for the actual smooth repaired outer wall."""
import json,pathlib,math,cmath,time,argparse
from finite_wave_diagnostic import PI,perturb,field,green,solve,ff
def run(state,nt,np,eta,iters):
    start=time.time(); inner=state['inner'];s1=[(tuple(y),) for y in inner['sources']];q1=[complex(*z) for z in inner['charges']]
    def radi(t,p):
        b=2+PI+perturb(t,p)[0];r=b;er=(math.cos(t)*math.cos(p),math.cos(t)*math.sin(p),math.sin(t))
        for _ in range(iters):
            x=((7+r*math.cos(t))*math.cos(p),(7+r*math.cos(t))*math.sin(p),r*math.sin(t))
            u,q=field(x,s1,q1,er);raw=(u*q.conjugate()).real/(abs(q)**2+.01)
            r=b+1.4*math.tanh((r-b-raw)/1.4)
        return r
    def grd(n,m,shift,fac):
        pts=[]
        for i in range(n):
          t=2*PI*(i+shift)/n
          for j in range(m):
            p=2*PI*(j+shift)/m;r=fac*radi(t,p)
            pts.append((((7+r*math.cos(t))*math.cos(p),(7+r*math.cos(t))*math.sin(p),r*math.sin(t)),))
        return pts
    bd=grd(nt,np,0,1);src=grd(nt,np,0,eta)
    A=[[green(x[0],y[0]) for y in src] for x in bd]
    q,pmin,pmax=solve(A,[-cmath.exp(1j*x[0][2]) for x in bd])
    check=grd(nt+3,np+5,.371,1)
    residual=[abs(field(x[0],src,q)[0]) for x in check]
    secondwall=[abs(field(x[0],s1,q1)[0]) for x in check]
    diff=[]
    for i in range(48):
      mu=-1+(2*i+1)/48
      for j in range(36):
        ph=2*PI*(j+.123)/36
        diff.append(abs(ff(mu,ph,s1,q1)-ff(mu,ph,src,q))**2)
    return {'iterations_defining_wall':iters,'N':nt*np,'nt':nt,'np':np,'eta':eta,'incident':'exp(i*z), coefficient one','own_wall_max':max(residual),'own_wall_rms':math.sqrt(sum(z*z for z in residual)/len(residual)),'inner_total_trace_on_repaired_wall_rms':math.sqrt(sum(z*z for z in secondwall)/len(secondwall)),'farfield_L2_difference_midpoint_rule':math.sqrt(4*PI*sum(diff)/len(diff)),'source_l1':sum(abs(z) for z in q),'min_pivot':pmin,'max_pivot':pmax,'elapsed_seconds':time.time()-start,'status':'UNCERTIFIED discrete physical response; all sources solved from whole unit-plane loading, no free coefficients','state':{'sources':[x[0] for x in src],'charges':[[z.real,z.imag] for z in q]}}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('state');p.add_argument('output');p.add_argument('--nt',type=int,default=20);p.add_argument('--np',type=int,default=40);p.add_argument('--eta',type=float,default=.55);p.add_argument('--iters',type=int,default=6);a=p.parse_args()
    ans=run(json.loads(pathlib.Path(a.state).read_text()),a.nt,a.np,a.eta,a.iters);st=ans.pop('state')
    pathlib.Path(str(pathlib.Path(a.output).with_suffix(''))+'_state.json').write_text(json.dumps(st))
    pathlib.Path(a.output).write_text(json.dumps(ans,indent=2));print(json.dumps(ans,indent=2))

