"""Coupled endpoint repair: eliminate four complex coefficients using all four
physical axial trace equations, retaining their full implicit derivatives.
Finite floating construction search only; no infinite-wall conclusion.
"""
import argparse, cmath, json, math, pathlib
from direct_plane import gauss, legendre, hankel, spherical_j, derivative_test, solve
from sobolev_plane import SobolevModel


def linear(a,b):
    a=[list(row)+[v] for row,v in zip(a,b)]
    n=len(b)
    for k in range(n):
        j=max(range(k,n),key=lambda j:abs(a[j][k]))
        if abs(a[j][k])<1e-28:raise ArithmeticError('pole matrix numerical pivot below threshold')
        a[k],a[j]=a[j],a[k]
        for i in range(k+1,n):
            f=a[i][k]/a[k][k]
            for j in range(k,n+1):a[i][j]-=f*a[k][j]
    x=[0j]*n
    for i in range(n-1,-1,-1):x[i]=(a[i][n]-sum(a[i][j]*x[j] for j in range(i+1,n)))/a[i][i]
    return x


class WideModel(SobolevModel):
    def radii(self,a,b,p):
        ra,rb,df,dg=super().radii(a,b,p)
        return ra+4,rb+4,df,dg
    def geometry(self,x):
        g=super().geometry(x);g['exact_open_radius_range']=[5,17.8]
        return g


class PoleModel:
    def __init__(self,N=6,M=24,Q=120,eta=.2,inner_weight=5):
        self.full=WideModel(N,M,Q,eta,inner_weight)
        self.N,self.M,self.Q=N,M,Q
        self.dim=self.full.dim-8
        self.nc,self.ng=M+1,N+1

    def expand(self,y,derivative=False):
        x=[0.0]*8+list(y)
        c,a,b=self.full.unpack(x)
        mat=[];rhs=[];info=[]
        for side in [0,1]:
            for mu in [-1.0,1.0]:
                p=legendre(max(self.N,self.M),mu)
                ra,rb,df,dg=self.full.radii(a,b,p);r=[ra,rb][side]
                hh=hankel(self.M+1,r)
                vv=[hh[l]*p[l]/self.full.h0[l] for l in range(self.nc)]
                mat.append(vv[:4]);rhs.append(-cmath.exp(1j*r*mu)-sum(c[l]*vv[l] for l in range(4,self.nc)))
                info.append((side,mu,r,p,df,dg,hh,vv))
        cc=linear(mat,rhs)
        for l in range(4):x[2*l],x[2*l+1]=cc[l].real,cc[l].imag
        if not derivative:return x
        c,_,_=self.full.unpack(x)
        sources=[[0j]*self.dim for _ in range(4)]
        for j,(side,mu,r,p,df,dg,hh,vv) in enumerate(info):
            vr=1j*mu*cmath.exp(1j*r*mu)+sum(c[l]*(l*hh[l]/r-hh[l+1])*p[l]/self.full.h0[l] for l in range(self.nc))
            for l in range(4,self.nc):
                sources[j][2*l-8]=-vv[l];sources[j][2*l-7]=-1j*vv[l]
            for n in range(self.ng):
                sources[j][2*self.nc-8+n]=-vr*df*p[n]
                if side:sources[j][2*self.nc-8+self.ng+n]=-vr*dg*p[n]
        deriv=[]
        for j in range(self.dim):deriv.append(linear(mat,[s[j] for s in sources]))
        return x,deriv

    def geometry(self,y):return self.full.geometry(self.expand(y))
    def admissible_search_box(self,y):
        return all(math.isfinite(v) and abs(v)<1e100 for v in y)
    def evaluate(self,y,derivative=True):
        if not derivative:return self.full.evaluate(self.expand(y),False)
        x,dd=self.expand(y,True)
        obj,rr,jf=self.full.evaluate(x,True)
        jj=[]
        for row in jf:
            new=[]
            for j,col in enumerate(dd):
                new.append(row[8+j]+sum(row[2*l]*col[l].real+row[2*l+1]*col[l].imag for l in range(4)))
            jj.append(new)
        return obj,rr,jj
    def diagnostic(self,y):
        x=self.expand(y);g=self.full.diagnostic(x)
        c,a,b=self.full.unpack(x);poles=[];mat=[]
        for side in [0,1]:
            for mu in [-1.0,1.0]:
                p=legendre(max(self.N,self.M),mu);ra,rb,_,_=self.full.radii(a,b,p);r=[ra,rb][side]
                v,vr,basis=self.full.field(c,r,mu,p)
                poles.append({'side':side,'mu':mu,'radius':r,'abs_trace':abs(v),'abs_radial_derivative':abs(vr)})
                mat.append(basis[:4])
        invcols=[linear(mat,[1 if i==j else 0 for i in range(4)]) for j in range(4)]
        g['pole_matrix_condition_inf_estimate']=max(sum(map(abs,row)) for row in mat)*max(sum(abs(invcols[j][i]) for j in range(4)) for i in range(4))
        g['four_poles']=poles
        return g


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--case',default='pa');ap.add_argument('--steps',type=int,default=100)
    ap.add_argument('--eta',type=float,default=.2);ap.add_argument('--inner-weight',type=float,default=5)
    ap.add_argument('--start')
    args=ap.parse_args();base=pathlib.Path(__file__).resolve().parent;out=base/('trial_'+args.case+'.json')
    if out.exists():raise RuntimeError('refusing overwrite')
    model=PoleModel(eta=args.eta,inner_weight=args.inner_weight)
    a=[0.0]*model.ng;b=[0.0]*model.ng
    if args.case=='pa':am,bm,aa,bb=8.0,12.0,.45,-.25
    else:am,bm,aa,bb=9.0,13.5,-.6,.35
    for mu,w in gauss(120):
        p=legendre(model.N,mu);ra=am+aa*p[2]+.2*p[3];rb=bm+bb*p[2]-.1*p[4]
        s=(ra-5)/7;t=(rb-ra-.8)/5
        f=math.log(s/(1-s));g=math.log(t/(1-t))
        for l in range(model.ng):a[l]+=(2*l+1)*w*f*p[l]/2;b[l]+=(2*l+1)*w*g*p[l]/2
    ha=hankel(model.M,am)
    c=[-(2*l+1)*1j**l*spherical_j(l,am)*model.full.h0[l]/ha[l] for l in range(model.nc)]
    x=model.full.pack(c,a,b);y=x[8:]
    if args.start:
        saved=json.loads((base/args.start).read_text(encoding='utf8'))
        y=saved['y']
    record={'parameters':{'N':model.N,'M':model.M,'Q':model.Q,**vars(args)},'representation':'bounded_logistic_shift4_pole_elimination',
            'incidence':'exp(i*r*mu), coefficient exactly one','arithmetic':'binary64, unvalidated',
            'initial_y':y,'initial_expanded_x':model.expand(y),'initial_diagnostic':model.diagnostic(y),'derivative_test':derivative_test(model,y)}
    print(json.dumps({'derivative_test':record['derivative_test'],'initial_objective':model.evaluate(y,False)[0]}),flush=True)
    y,log=solve(model,y,args.steps,base/('progress_'+args.case+'.json'))
    record.update(y=y,expanded_x=model.expand(y),log=log,final_diagnostic=model.diagnostic(y),final_objective=model.evaluate(y,False)[0])
    record['status']='FINITE_TRIAL_ONLY_NO_EXACT_WALL_OR_INFINITE_CORRECTION'
    out.write_text(json.dumps(record,indent=2),encoding='utf8')
    print(json.dumps({'output':out.name,'objective':record['final_objective'],'diagnostic':record['final_diagnostic']}),flush=True)


if __name__=='__main__':main()
