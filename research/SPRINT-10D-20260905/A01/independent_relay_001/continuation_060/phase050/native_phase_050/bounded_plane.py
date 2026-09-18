"""Repair of the search geometry, not a change of incidence or physical claim.
Two coupled logistic radial graphs preserve separation without a coefficient wall.
"""
import argparse, cmath, json, math, pathlib
from direct_plane import Model, gauss, legendre, legendre_derivative, hankel, normal_system, cholesky, derivative_test, solve


def sigmoid(x):
    if x>=0:
        e=math.exp(-min(x,700));return 1/(1+e)
    e=math.exp(max(x,-700));return e/(1+e)


class BoundedModel(Model):
    """ra=1+7 sigmoid(f), rb=ra+0.8+5 sigmoid(g), so rb<13.8."""
    def radii(self,a,b,p):
        f=sum(a[i]*p[i] for i in range(self.ng))
        g=sum(b[i]*p[i] for i in range(self.ng))
        s,t=sigmoid(f),sigmoid(g)
        return 1+7*s,1+7*s+.8+5*t,7*s*(1-s),5*t*(1-t)

    def geometry(self,x):
        _,a,b=self.unpack(x)
        vals=[self.radii(a,b,p) for p in self.geometry_grid]
        return {'exact_open_radius_range':[1,13.8],'exact_gap_lower':.8,
                'sample_inner_min':min(v[0] for v in vals),'sample_inner_max':max(v[0] for v in vals),
                'sample_outer_min':min(v[1] for v in vals),'sample_outer_max':max(v[1] for v in vals),
                'sample_gap_min':min(v[1]-v[0] for v in vals),
                'shape_parameter_max':max(abs(v) for v in a+b),
                'minimum_logistic_derivative_sample':min(min(v[2:]) for v in vals)}

    def admissible_search_box(self,x):
        return all(math.isfinite(v) and abs(v)<1e100 for v in x)

    def evaluate(self,x,derivative=True):
        c,a,b=self.unpack(x)
        rr=[];jj=[]
        for side in [0,1]:
            for mu,w,p in self.nodes:
                ra,rb,df,dg=self.radii(a,b,p)
                r=[ra,rb][side]
                v,vr,basis=self.field(c,r,mu,p)
                scale=math.sqrt(w/2)
                rr.extend([scale*v.real,scale*v.imag])
                if derivative:
                    rowr=[0.0]*self.dim;rowi=[0.0]*self.dim
                    for l,z in enumerate(basis):
                        rowr[2*l],rowr[2*l+1]=scale*z.real,-scale*z.imag
                        rowi[2*l],rowi[2*l+1]=scale*z.imag,scale*z.real
                    for n in range(self.ng):
                        j=2*self.nc+n
                        rowr[j]=scale*vr.real*df*p[n]
                        rowi[j]=scale*vr.imag*df*p[n]
                        if side:
                            j+=self.ng
                            rowr[j]=scale*vr.real*dg*p[n]
                            rowi[j]=scale*vr.imag*dg*p[n]
                    jj.extend([rowr,rowi])
        return sum(v*v for v in rr),rr,jj

    def diagnostic(self,x,n=501):
        c,a,b=self.unpack(x)
        walls=[]
        for side in [0,1]:
            sup=0; normalmin=math.inf; tm=0; area=0; l2=0
            for j in range(n):
                mu=-1+2*j/(n-1)
                p=legendre(max(self.N,self.M),mu);dp=legendre_derivative(p,mu)
                ra,rb,df,dg=self.radii(a,b,p)
                r=[ra,rb][side]
                rm=df*sum(a[i]*dp[i] for i in range(self.ng))
                if side:
                    rm+=dg*sum(b[i]*dp[i] for i in range(self.ng))
                v,vr,_=self.field(c,r,mu,p)
                hh=hankel(self.M,r)
                vm=1j*r*cmath.exp(1j*r*mu)+sum(c[l]*hh[l]*dp[l]/self.h0[l] for l in range(self.nc))
                normal=(vr-(1-mu*mu)*rm*vm/(r*r))/math.sqrt(1+(1-mu*mu)*(rm/r)**2)
                sup=max(sup,abs(v));normalmin=min(normalmin,abs(normal));tm=max(tm,abs(vm+vr*rm))
            for mu,w in gauss(251):
                p=legendre(max(self.N,self.M),mu);dp=legendre_derivative(p,mu)
                ra,rb,df,dg=self.radii(a,b,p);r=[ra,rb][side]
                rm=df*sum(a[i]*dp[i] for i in range(self.ng))
                if side:
                    rm+=dg*sum(b[i]*dp[i] for i in range(self.ng))
                v,_,_=self.field(c,r,mu,p)
                l2+=w*abs(v)**2/2
                area+=2*math.pi*w*r*r*math.sqrt(1+(1-mu*mu)*(rm/r)**2)*abs(v)**2
            walls.append({'sample_sup':sup,'independent_mu_l2_squared':l2,'area_trace_norm_squared':area,
                          'sample_abs_actual_normal_min':normalmin,'sample_composed_mu_derivative_sup':tm})
        mass=0
        for mu,w in gauss(81):
            p=legendre(max(self.N,self.M),mu)
            ra,rb,_,_=self.radii(a,b,p)
            for z,vw in gauss(21):
                r=(ra+rb)/2+(rb-ra)*z/2
                v,_,_=self.field(c,r,mu,p)
                mass+=2*math.pi*w*vw*(rb-ra)/2*r*r*abs(v)**2
        return {'status':'FLOATING_DIAGNOSTIC_NOT_CERTIFICATE','geometry':self.geometry(x),'walls':walls,
                'shell_mass_quadrature':mass,'response_coefficient_max':max(map(abs,c)),'mode_count':self.nc}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--case',default='ba');ap.add_argument('--start',default='trial_a2.json')
    ap.add_argument('--steps',type=int,default=150);ap.add_argument('--Q',type=int,default=100)
    args=ap.parse_args();base=pathlib.Path(__file__).resolve().parent
    out=base/('trial_'+args.case+'.json')
    if out.exists():raise RuntimeError('refusing overwrite')
    old=json.loads((base/args.start).read_text(encoding='utf8'))
    n,m=old['parameters']['N'],old['parameters']['M']
    model=BoundedModel(n,m,args.Q)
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
            'incidence':'exp(i*r*mu), coefficient exactly one','arithmetic':'binary64, unvalidated',
            'initial_x':x,'initial_diagnostic':model.diagnostic(x),'derivative_test':derivative_test(model,x)}
    print(json.dumps({'derivative_test':record['derivative_test'],'initial_objective':model.evaluate(x,False)[0]}),flush=True)
    x,log=solve(model,x,args.steps,base/('progress_'+args.case+'.json'))
    record.update(x=x,log=log,final_diagnostic=model.diagnostic(x),final_objective=model.evaluate(x,False)[0])
    record['status']='FINITE_TRIAL_ONLY_NO_EXACT_WALL_OR_INFINITE_CORRECTION'
    out.write_text(json.dumps(record,indent=2),encoding='utf8')
    print(json.dumps({'output':out.name,'objective':record['final_objective'],'diagnostic':record['final_diagnostic']}),flush=True)


if __name__=='__main__':main()
