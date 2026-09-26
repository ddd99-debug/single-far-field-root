"""Exact radial Duhamel balance and phase-closure diagnostics from saved MFS response."""
import math,cmath,json,pathlib,argparse
from finite_wave_diagnostic import geo,perturb,PI
def hessian_field(x,v,sources,charges):
    p=cmath.exp(1j*x[2]); u=p; ur=1j*v[2]*p; urr=-v[2]**2*p
    for y,c0 in zip(sources,charges):
        c=complex(*c0); dv=[x[i]-y[i] for i in range(3)]; r=math.sqrt(sum(z*z for z in dv)); dot=sum(dv[i]*v[i] for i in range(3))/r
        g=cmath.exp(1j*r)/(4*PI*r); z=1j-1/r
        u+=c*g;ur+=c*g*z*dot
        urr+=c*g*(z/r+(z*z+1/r**2-z/r)*dot*dot)
    return u,ur,urr
def at(t,p,r,src,qs):
    er=(math.cos(t)*math.cos(p),math.cos(t)*math.sin(p),math.sin(t));x=((7+r*math.cos(t))*math.cos(p),(7+r*math.cos(t))*math.sin(p),r*math.sin(t))
    return hessian_field(x,er,src,qs)
def pair(z):return [z.real,z.imag]
def run(state):
    src=state['inner']['sources'];qs=state['inner']['charges'];out=[]
    for t,p in [(0,.37),(.5*PI,.37),(PI,.37),(.8,1.3),(1.8,2.4)]:
        r0=2+perturb(t,p)[0];uin,_,_=at(t,p,r0,src,qs);uout,_,_=at(t,p,r0+PI,src,qs)
        balances=[]
        for n in [128,256]:
            ic=0j;ia=0j
            for j in range(n+1):
                s=PI*j/n;r=r0+s;u,ur,urr=at(t,p,r,src,qs)
                B=1/r+math.cos(t)/(7+r*math.cos(t));angular=-u-urr-B*ur
                w=1 if j in (0,n) else (4 if j%2 else 2)
                ic+=w*math.sin(s)*B*ur;ia+=w*math.sin(s)*angular
            ic*=PI/(3*n);ia*=PI/(3*n)
            balances.append({'n':n,'curvature_integral':pair(ic),'angular_integral':pair(ia),'identity_abs_error':abs(uout+uin+ic+ia)})
        # Search only a legal finite-wave radial interval: [r0+pi/2,r0+3pi/2]
        n=240; rs=[r0+PI/2+PI*j/n for j in range(n+1)]
        vals=[abs(at(t,p,r,src,qs)[0]) for r in rs];j=min(range(n+1),key=vals.__getitem__)
        lo=rs[max(0,j-1)];hi=rs[min(n,j+1)];gr=(math.sqrt(5)-1)/2
        c=hi-gr*(hi-lo);d=lo+gr*(hi-lo);fc=abs(at(t,p,c,src,qs)[0]);fd=abs(at(t,p,d,src,qs)[0])
        for _ in range(45):
            if fc<fd:hi=d;d=c;fd=fc;c=hi-gr*(hi-lo);fc=abs(at(t,p,c,src,qs)[0])
            else:lo=c;c=d;fc=fd;d=lo+gr*(hi-lo);fd=abs(at(t,p,d,src,qs)[0])
        best=(lo+hi)/2;ubest,_,_=at(t,p,best,src,qs)
        out.append({'theta':t,'phi':p,'inner_radius':r0,'inner_trace':pair(uin),'half_wave_outer_trace':pair(uout),'balances':balances,'sampled_radial_minimum':{'interval':[r0+PI/2,r0+3*PI/2],'radius':best,'abs_trace':abs(ubest),'trace':pair(ubest)}})
    return {'scope':'MFS field identities and finite ray minimizations; not certified physical exclusion','rays':out}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('state');ap.add_argument('output');args=ap.parse_args()
    out=run(json.loads(pathlib.Path(args.state).read_text()));pathlib.Path(args.output).write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))

