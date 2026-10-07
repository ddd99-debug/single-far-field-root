"""Exploratory fixed-unit-plane coupled radial-wall search. Standard library only.
Floating arithmetic and finite response: NEVER an exact physical pair certificate.
All residuals contain the exact plane, not its finite harmonic projection.
"""
import argparse, cmath, json, math, pathlib, random, time


def legendre(n, x):
    p = [1.0]
    if n:
        p.append(x)
    for l in range(1, n):
        p.append(((2*l+1)*x*p[-1]-l*p[-2])/(l+1))
    return p


def legendre_derivative(p, x):
    if abs(x) == 1:
        return [0.0]+[l*(l+1)/2*(1 if x == 1 else (-1)**(l+1)) for l in range(1,len(p))]
    return [0.0]+[l*(x*p[l]-p[l-1])/(x*x-1) for l in range(1,len(p))]


def gauss(n):
    result = []
    for j in range(1, n+1):
        x = math.cos(math.pi*(j-.25)/(n+.5))
        for _ in range(30):
            p = legendre(n,x)
            dp = n*(x*p[n]-p[n-1])/(x*x-1)
            dx = p[n]/dp
            x -= dx
            if abs(dx)<2e-16:
                break
        p = legendre(n,x)
        dp = n*(x*p[n]-p[n-1])/(x*x-1)
        result.append((x,2/((1-x*x)*dp*dp)))
    return result


def hankel(n,r):
    e = cmath.exp(1j*r)
    h = [-1j*e/r]
    if n:
        h.append(-e/r*(1+1j/r))
    for l in range(1,n):
        h.append((2*l+1)*h[-1]/r-h[-2])
    return h


def spherical_j(l,r):
    lead = 1.0
    for j in range(1,l+1):
        lead *= r/(2*j+1)
    term = 1.0
    total = term
    for m in range(1,150):
        term *= -r*r/(2*m*(2*l+2*m+1))
        total += term
        if abs(term)<1e-18*max(1,abs(total)):
            break
    return lead*total


def cholesky(a,b):
    n=len(b)
    ll=[[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            v=a[i][j]-sum(ll[i][k]*ll[j][k] for k in range(j))
            if i==j:
                if v<=0 or not math.isfinite(v):
                    raise ArithmeticError('nonpositive numerical Cholesky pivot')
                ll[i][j]=math.sqrt(v)
            else:
                ll[i][j]=v/ll[j][j]
    y=[]
    for i in range(n):
        y.append((b[i]-sum(ll[i][j]*y[j] for j in range(i)))/ll[i][i])
    x=[0.0]*n
    for i in range(n-1,-1,-1):
        x[i]=(y[i]-sum(ll[j][i]*x[j] for j in range(i+1,n)))/ll[i][i]
    return x


class Model:
    def __init__(self,N,M,Q,ref=3.0,gap=.8,rmin=1.0,rmax=13.0):
        self.N,self.M,self.Q=N,M,Q
        self.ref,self.gap,self.rmin,self.rmax=ref,gap,rmin,rmax
        self.h0=hankel(M,ref)
        self.ng=N+1
        self.nc=M+1
        self.dim=2*self.nc+2*self.ng
        self.nodes=[(x,w,legendre(max(N,M),x)) for x,w in gauss(Q)]
        self.geometry_grid=[legendre(N,-1+2*j/256) for j in range(257)]

    def unpack(self,x):
        c=[complex(x[2*l],x[2*l+1]) for l in range(self.nc)]
        a=x[2*self.nc:2*self.nc+self.ng]
        b=x[2*self.nc+self.ng:]
        return c,a,b

    def pack(self,c,a,b):
        return [v for z in c for v in [z.real,z.imag]]+list(a)+list(b)

    def geometry(self,x):
        _,a,b=self.unpack(x)
        amin=a[0]-sum(abs(v) for v in a[1:])
        bmax=b[0]+sum(abs(v) for v in b[1:])
        gmin=b[0]-a[0]-sum(abs(b[i]-a[i]) for i in range(1,self.ng))
        da=sum(i*(i+1)*abs(a[i])/2 for i in range(1,self.ng))
        db=sum(i*(i+1)*abs(b[i])/2 for i in range(1,self.ng))
        dg=sum(i*(i+1)*abs(b[i]-a[i])/2 for i in range(1,self.ng))
        av=[sum(v*p[i] for i,v in enumerate(a)) for p in self.geometry_grid]
        bv=[sum(v*p[i] for i,v in enumerate(b)) for p in self.geometry_grid]
        return {'inner_lower_l1':amin,'outer_upper_l1':bmax,'gap_lower_l1':gmin,
                'inner_derivative_bound':da,'outer_derivative_bound':db,
                'inner_lower_grid_derivative':min(av)-da/256,
                'outer_upper_grid_derivative':max(bv)+db/256,
                'gap_lower_grid_derivative':min(v-u for u,v in zip(av,bv))-dg/256}

    def admissible_search_box(self,x):
        g=self.geometry(x)
        return g['inner_lower_grid_derivative']>self.rmin and g['outer_upper_grid_derivative']<self.rmax and g['gap_lower_grid_derivative']>self.gap

    def field(self,c,r,mu,p):
        hh=hankel(self.M+1,r)
        v=cmath.exp(1j*r*mu)
        vr=1j*mu*v
        basis=[]
        for l in range(self.nc):
            z=hh[l]*p[l]/self.h0[l]
            basis.append(z)
            v+=c[l]*z
            vr+=c[l]*(l*hh[l]/r-hh[l+1])*p[l]/self.h0[l]
        return v,vr,basis

    def evaluate(self,x,derivative=True):
        c,a,b=self.unpack(x)
        rr=[]
        jj=[]
        for side,wall in enumerate([a,b]):
            for mu,w,p in self.nodes:
                r=sum(wall[n]*p[n] for n in range(self.ng))
                v,vr,basis=self.field(c,r,mu,p)
                scale=math.sqrt(w/2)
                rr.extend([scale*v.real,scale*v.imag])
                if derivative:
                    rowr=[0.0]*self.dim
                    rowi=[0.0]*self.dim
                    for l,z in enumerate(basis):
                        rowr[2*l],rowr[2*l+1]=scale*z.real,-scale*z.imag
                        rowi[2*l],rowi[2*l+1]=scale*z.imag,scale*z.real
                    for n in range(self.ng):
                        j=2*self.nc+side*self.ng+n
                        rowr[j]=scale*vr.real*p[n]
                        rowi[j]=scale*vr.imag*p[n]
                    jj.extend([rowr,rowi])
        return sum(v*v for v in rr),rr,jj

    def diagnostic(self,x,n=401):
        c,a,b=self.unpack(x)
        walls=[]
        for wall in [a,b]:
            vmax=0.0
            umax=0.0
            absnormal_min=math.inf
            radii=[]
            for j in range(n):
                mu=-1+2*j/(n-1)
                p=legendre(max(self.N,self.M),mu)
                dp=legendre_derivative(p,mu)
                r=sum(wall[i]*p[i] for i in range(self.ng))
                rm=sum(wall[i]*dp[i] for i in range(self.ng))
                v,vr,_=self.field(c,r,mu,p)
                hh=hankel(self.M,r)
                vm=1j*r*cmath.exp(1j*r*mu)+sum(c[l]*hh[l]*dp[l]/self.h0[l] for l in range(self.nc))
                vn=(vr-(1-mu*mu)*rm*vm/(r*r))/math.sqrt(1+(1-mu*mu)*(rm/r)**2)
                vmax=max(vmax,abs(v))
                umax=max(umax,abs(vm+vr*rm))
                absnormal_min=min(absnormal_min,abs(vn))
                radii.append(r)
            area_residual=0.0
            l2=0.0
            for mu,w in gauss(n//2+13):
                p=legendre(max(self.N,self.M),mu)
                dp=legendre_derivative(p,mu)
                r=sum(wall[i]*p[i] for i in range(self.ng))
                rm=sum(wall[i]*dp[i] for i in range(self.ng))
                v,_,_=self.field(c,r,mu,p)
                l2+=w*abs(v)**2/2
                area_residual+=2*math.pi*w*r*r*math.sqrt(1+(1-mu*mu)*(rm/r)**2)*abs(v)**2
            walls.append({'sample_sup':vmax,'independent_mu_l2_squared':l2,'area_trace_norm_squared':area_residual,
                          'sample_composed_mu_derivative_sup':umax,'sample_abs_actual_normal_min':absnormal_min,
                          'sample_radius_min':min(radii),'sample_radius_max':max(radii)})
        mass=0.0
        for mu,w in gauss(61):
            p=legendre(max(self.N,self.M),mu)
            ra=sum(a[i]*p[i] for i in range(self.ng))
            rb=sum(b[i]*p[i] for i in range(self.ng))
            for z,vw in gauss(21):
                r=(ra+rb)/2+(rb-ra)*z/2
                v,_,_=self.field(c,r,mu,p)
                mass+=2*math.pi*w*vw*(rb-ra)/2*r*r*abs(v)**2
        far=[c[l]*(-1j)**(l+1)/self.h0[l] for l in range(self.nc)]
        return {'status':'FLOATING_DIAGNOSTIC_NOT_CERTIFICATE','geometry':self.geometry(x),'walls':walls,
                'shell_mass_quadrature':mass,'far_field_l2_squared':4*math.pi*sum(abs(z)**2/(2*l+1) for l,z in enumerate(far)),
                'response_coefficient_max':max(map(abs,c)),'mode_count':self.nc}


def normal_system(rr,jj):
    n=len(jj[0])
    norm=[max(1e-150,math.sqrt(sum(row[i]*row[i] for row in jj))) for i in range(n)]
    a=[[0.0]*n for _ in range(n)]
    g=[0.0]*n
    for r,row0 in zip(rr,jj):
        row=[v/s for v,s in zip(row0,norm)]
        for i in range(n):
            g[i]+=row[i]*r
            for j in range(i+1):
                a[i][j]+=row[i]*row[j]
    for i in range(n):
        for j in range(i):
            a[j][i]=a[i][j]
    return norm,a,g


def derivative_test(model,x):
    _,rr,jj=model.evaluate(x)
    rng=random.Random(5017)
    checks=[]
    scales=[max(1,abs(v)) for v in x]
    for eps in [1e-4,1e-5,1e-6]:
        dx=[rng.uniform(-1,1)*s for s in scales]
        norm=math.sqrt(sum(v*v for v in dx))
        dx=[v/norm for v in dx]
        rp=model.evaluate([v+eps*d for v,d in zip(x,dx)],False)[1]
        rm=model.evaluate([v-eps*d for v,d in zip(x,dx)],False)[1]
        finite=[(v-w)/(2*eps) for v,w in zip(rp,rm)]
        exact=[sum(v*d for v,d in zip(row,dx)) for row in jj]
        error=math.sqrt(sum((v-w)**2 for v,w in zip(finite,exact)))
        checks.append({'epsilon':eps,'absolute_l2_error':error,'relative_l2_error':error/max(1e-300,math.sqrt(sum(v*v for v in exact)))})
    return checks


def solve(model,x,steps,path):
    log=[]
    lam=1e-3
    start=time.time()
    for it in range(steps):
        obj,rr,jj=model.evaluate(x)
        norm,a,g=normal_system(rr,jj)
        accepted=False
        failures=[]
        for trial in range(20):
            aa=[row[:] for row in a]
            for i in range(model.dim):
                aa[i][i]+=lam
            try:
                dy=cholesky(aa,[-v for v in g])
            except ArithmeticError as err:
                failures.append(str(err));lam*=10;continue
            dx=[v/s for v,s in zip(dy,norm)]
            xx=[v+d for v,d in zip(x,dx)]
            if not model.admissible_search_box(xx):
                failures.append('geometry_search_box');lam*=5;continue
            nextobj=model.evaluate(xx,False)[0]
            if not math.isfinite(nextobj) or nextobj>=obj:
                failures.append('objective_not_decreased');lam*=5;continue
            accepted=True
            x=xx
            lam=max(1e-12,lam/2)
            break
        entry={'iteration':it,'objective_before':obj,'objective_after':nextobj if accepted else obj,'accepted':accepted,
               'lambda_next':lam,'scaled_gradient_norm':math.sqrt(sum(v*v for v in g)),
               'geometry':model.geometry(x),'failed_trials':failures,'seconds':time.time()-start}
        log.append(entry)
        print(json.dumps(entry),flush=True)
        if it%5==0:
            path.write_text(json.dumps({'x':x,'log':log},indent=2),encoding='utf8')
        if not accepted or lam>1e16:
            break
        if obj-nextobj<1e-13*max(1,obj):
            entry['stop']='floating_objective_stagnation_not_solution'
            break
    return x,log


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--case',default='a')
    ap.add_argument('--N',type=int,default=6)
    ap.add_argument('--M',type=int,default=18)
    ap.add_argument('--Q',type=int,default=80)
    ap.add_argument('--steps',type=int,default=90)
    ap.add_argument('--start')
    ap.add_argument('--gap',type=float,default=.8)
    args=ap.parse_args()
    model=Model(args.N,args.M,args.Q,gap=args.gap)
    base=pathlib.Path(__file__).resolve().parent
    out=base/('trial_'+args.case+'.json')
    if out.exists():
        raise RuntimeError('refusing to overwrite prior trial')
    if args.start:
        old=json.loads((base/args.start).read_text(encoding='utf8'))
        om=Model(old['parameters']['N'],old['parameters']['M'],old['parameters']['Q'])
        c,a,b=om.unpack(old['x'])
        c=(c+[0j]*model.nc)[:model.nc]
        a=(a+[0.0]*model.ng)[:model.ng]
        b=(b+[0.0]*model.ng)[:model.ng]
    else:
        if args.case=='a':
            a=[3.7,0,.35,.20,0,0,0]
            b=[7.2,0,-.2,.1,0,0,0]
        elif args.case=='b':
            a=[5.0,0,-.65,0,.3,0,0]
            b=[9.2,0,.55,-.35,.2,0,0]
        else:
            a=[2.6,0,.15,-.2,0,0,0]
            b=[6.0,.2,.5,.25,0,0,0]
        a=(a+[0.0]*model.ng)[:model.ng]
        b=(b+[0.0]*model.ng)[:model.ng]
        ha=hankel(model.M,a[0])
        c=[-(2*l+1)*(1j)**l*spherical_j(l,a[0])*model.h0[l]/ha[l] for l in range(model.nc)]
    x=model.pack(c,a,b)
    if not model.admissible_search_box(x):
        raise RuntimeError('initial geometry outside retained search box')
    record={'parameters':vars(args),'incidence':'exp(i*r*mu), coefficient exactly one','arithmetic':'binary64, unvalidated',
            'initial_x':x,'initial_diagnostic':model.diagnostic(x),'derivative_test':derivative_test(model,x)}
    print(json.dumps({'derivative_test':record['derivative_test'],'initial_objective':model.evaluate(x,False)[0]}),flush=True)
    x,log=solve(model,x,args.steps,base/('progress_'+args.case+'.json'))
    record.update(x=x,log=log,final_diagnostic=model.diagnostic(x),final_objective=model.evaluate(x,False)[0])
    record['status']='FINITE_TRIAL_ONLY_NO_EXACT_WALL_OR_INFINITE_CORRECTION'
    out.write_text(json.dumps(record,indent=2),encoding='utf8')
    print(json.dumps({'output':out.name,'objective':record['final_objective'],'diagnostic':record['final_diagnostic']}),flush=True)


if __name__=='__main__':
    main()
