"""Fixed pure-plane repair: both trace and composed tangential derivative.
No reference normal multiplier, no derivative term discarded off a zero wall.
"""
import argparse, cmath, json, math, pathlib
from direct_plane import Model, gauss, legendre, legendre_derivative, hankel, derivative_test, solve
from bounded_plane import BoundedModel, sigmoid


class SobolevModel(BoundedModel):
    def __init__(self,N,M,Q,eta=.2,inner_weight=10):
        super().__init__(N,M,Q)
        self.eta,self.inner_weight=eta,inner_weight

    def evaluate(self,x,derivative=True):
        c,a,b=self.unpack(x);rr=[];jj=[]
        for side in [0,1]:
            for mu,w,p in self.nodes:
                dp=legendre_derivative(p,mu)
                fa=sum(a[n]*p[n] for n in range(self.ng));gb=sum(b[n]*p[n] for n in range(self.ng))
                fam=sum(a[n]*dp[n] for n in range(self.ng));gbm=sum(b[n]*dp[n] for n in range(self.ng))
                ss,tt=sigmoid(fa),sigmoid(gb)
                ra,rb,df,dg=self.radii(a,b,p);r=[ra,rb][side]
                rm=df*fam+(dg*gbm if side else 0)
                hh=hankel(self.M+1,r)
                hp=[l*hh[l]/r-hh[l+1] for l in range(self.nc)]
                hpp=[-2*hp[l]/r-(1-l*(l+1)/(r*r))*hh[l] for l in range(self.nc)]
                plane=cmath.exp(1j*r*mu)
                v=plane;vr=1j*mu*plane;vm=1j*r*plane
                vrr=-mu*mu*plane;vrm=(1j-r*mu)*plane
                basis=[];basist=[]
                for l in range(self.nc):
                    z=hh[l]*p[l]/self.h0[l]
                    zm=hh[l]*dp[l]/self.h0[l]
                    zr=hp[l]*p[l]/self.h0[l]
                    basis.append(z);basist.append(zm+zr*rm)
                    v+=c[l]*z;vm+=c[l]*zm;vr+=c[l]*zr
                    vrr+=c[l]*hpp[l]*p[l]/self.h0[l]
                    vrm+=c[l]*hp[l]*dp[l]/self.h0[l]
                trace_mu=vm+vr*rm
                scale=math.sqrt(w/2)*(self.inner_weight if side==0 else 1)
                tangent_scale=scale*self.eta*math.sqrt(max(0,1-mu*mu))
                rr.extend([scale*v.real,scale*v.imag,tangent_scale*trace_mu.real,tangent_scale*trace_mu.imag])
                if derivative:
                    rows=[[0.0]*self.dim for _ in range(4)]
                    for l,(z,zt) in enumerate(zip(basis,basist)):
                        rows[0][2*l],rows[0][2*l+1]=scale*z.real,-scale*z.imag
                        rows[1][2*l],rows[1][2*l+1]=scale*z.imag,scale*z.real
                        rows[2][2*l],rows[2][2*l+1]=tangent_scale*zt.real,-tangent_scale*zt.imag
                        rows[3][2*l],rows[3][2*l+1]=tangent_scale*zt.imag,tangent_scale*zt.real
                    for block in range(side+1):
                        factor,facmu=(df,df*(1-2*ss)*fam) if block==0 else (dg,dg*(1-2*tt)*gbm)
                        for n in range(self.ng):
                            dr=factor*p[n];drm=facmu*p[n]+factor*dp[n]
                            dv=vr*dr
                            dt=(vrm+vrr*rm)*dr+vr*drm
                            j=2*self.nc+block*self.ng+n
                            rows[0][j]=scale*dv.real;rows[1][j]=scale*dv.imag
                            rows[2][j]=tangent_scale*dt.real;rows[3][j]=tangent_scale*dt.imag
                    jj.extend(rows)
        return sum(v*v for v in rr),rr,jj


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--case',default='ha');ap.add_argument('--start',default='trial_a2.json')
    ap.add_argument('--steps',type=int,default=200);ap.add_argument('--Q',type=int,default=100)
    ap.add_argument('--eta',type=float,default=.2);ap.add_argument('--inner-weight',type=float,default=10)
    args=ap.parse_args();base=pathlib.Path(__file__).resolve().parent
    out=base/('trial_'+args.case+'.json')
    if out.exists():raise RuntimeError('refusing overwrite')
    old=json.loads((base/args.start).read_text(encoding='utf8'))
    n,m=old['parameters']['N'],old['parameters']['M']
    model=SobolevModel(n,m,args.Q,args.eta,args.inner_weight)
    if old.get('representation')=='bounded_logistic':
        c,a,b=model.unpack(old['x'])
    else:
        parent=Model(n,m,old['parameters']['Q']);c,aa,bb=parent.unpack(old['x'])
        a=[0.0]*(n+1);b=[0.0]*(n+1)
        for mu,w in gauss(120):
            p=legendre(n,mu)
            ra=sum(aa[i]*p[i] for i in range(n+1));rb=sum(bb[i]*p[i] for i in range(n+1))
            s=max(.0001,min(.9999,(ra-1)/7));t=max(.0001,min(.9999,(rb-ra-.8)/5))
            f=math.log(s/(1-s));g=math.log(t/(1-t))
            for l in range(n+1):
                a[l]+=(2*l+1)*w*f*p[l]/2;b[l]+=(2*l+1)*w*g*p[l]/2
    x=model.pack(c,a,b)
    record={'parameters':{'N':n,'M':m,'Q':args.Q,**vars(args)},'representation':'bounded_logistic',
            'objective':'weighted H1(S2) complete composed traces, eta and inner_weight retained',
            'incidence':'exp(i*r*mu), coefficient exactly one','arithmetic':'binary64, unvalidated',
            'initial_x':x,'initial_diagnostic':model.diagnostic(x),'derivative_test':derivative_test(model,x)}
    print(json.dumps({'derivative_test':record['derivative_test'],'initial_objective':model.evaluate(x,False)[0]}),flush=True)
    x,log=solve(model,x,args.steps,base/('progress_'+args.case+'.json'))
    record.update(x=x,log=log,final_diagnostic=model.diagnostic(x),final_objective=model.evaluate(x,False)[0])
    record['status']='FINITE_TRIAL_ONLY_NO_EXACT_WALL_OR_INFINITE_CORRECTION'
    out.write_text(json.dumps(record,indent=2),encoding='utf8')
    print(json.dumps({'output':out.name,'objective':record['final_objective'],'diagnostic':record['final_diagnostic']}),flush=True)


if __name__=='__main__':main()
