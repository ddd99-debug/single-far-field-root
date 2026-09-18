"""Standard-library exploratory variable-projection solver; NOT a certificate.
Unit k, unit plane exp(i z). Each evaluation refits ONE outgoing ring response
on the inner wall and evaluates the SAME response on the target. All raw runs
are retained. No finite field is declared to be the exact Dirichlet solution.
"""
import math, cmath, json, time, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PI=math.pi

def leg(mu,n):
    p=[1.0]
    if n:p.append(mu)
    for l in range(1,n):p.append(((2*l+1)*mu*p[-1]-l*p[-2])/(l+1))
    return p

def qrsolve(A,b,reg=1e-13):
    m,n=len(A),len(A[0]); scales=[math.sqrt(sum(abs(A[i][j])**2 for i in range(m))) for j in range(n)]
    cols=[[A[i][j]/scales[j] for i in range(m)]+[math.sqrt(reg) if j==q else 0j for q in range(n)] for j in range(n)]
    bb=list(b)+[0j]*n; Q=[]; R=[[0j]*n for _ in range(n)]; diag=[]
    for j in range(n):
        v=cols[j][:]
        for repeat in range(2):
            for i,q in enumerate(Q):
                z=sum(qi.conjugate()*vi for qi,vi in zip(q,v)); R[i][j]+=z
                v=[vi-z*qi for vi,qi in zip(v,q)]
        r=math.sqrt(sum(abs(z)**2 for z in v));diag.append(r)
        if r<1e-30:raise ArithmeticError('QR breakdown')
        R[j][j]=r;Q.append([z/r for z in v])
    y=[sum(qi.conjugate()*bi for qi,bi in zip(q,bb)) for q in Q];c=[0j]*n
    for i in range(n-1,-1,-1):c[i]=(y[i]-sum(R[i][j]*c[j] for j in range(i+1,n)))/R[i][i]
    return [c[j]/scales[j] for j in range(n)],min(diag),max(abs(z) for z in c)

def solve_real(A,b):
    a=[row[:]+[v] for row,v in zip(A,b)];n=len(b)
    for j in range(n):
        p=max(range(j,n),key=lambda i:abs(a[i][j]));a[j],a[p]=a[p],a[j]
        if abs(a[j][j])<1e-25:raise ArithmeticError('normal system singular')
        for i in range(j+1,n):
            t=a[i][j]/a[j][j]
            for q in range(j+1,n+1):a[i][q]-=t*a[j][q]
            a[i][j]=0.0
    x=[0.0]*n
    for i in range(n-1,-1,-1):x[i]=(a[i][n]-sum(a[i][j]*x[j] for j in range(i+1,n)))/a[i][i]
    return x

class Model:
    def __init__(self,L=4,ns=28,nfit=65,nout=49,nphi=64,source_factor=.65,reg=1e-13):
        self.L=L;self.ns=ns;self.nfit=nfit;self.nout=nout;self.nphi=nphi;self.sf=source_factor;self.reg=reg
        self.cos=[math.cos(2*PI*(j+.5)/nphi) for j in range(nphi)]
        self.mus=[math.cos(PI*(j+.5)/ns) for j in range(ns)]
        self.fit=[math.cos(PI*j/(nfit-1)) for j in range(nfit)]
        self.outer=[math.cos(PI*j/(nout-1)) for j in range(nout)]
        self.cache=None;self.calls=0
    def radii(self,x,mu):
        p=leg(mu,self.L);a=x[:self.L+1];b=x[self.L+1:]
        ra=math.exp(sum(c*q for c,q in zip(a,p)))
        gap=1.0+math.exp(sum(c*q for c,q in zip(b,p)))
        return ra,ra+gap
    def sources(self,x):
        return [(self.sf*self.radii(x,mu)[0]*math.sqrt(max(0,1-mu*mu)),self.sf*self.radii(x,mu)[0]*mu) for mu in self.mus]
    def row(self,r,mu,sources):
        rho=r*math.sqrt(max(0,1-mu*mu));z=r*mu;out=[]
        for rh,zz in sources:
            base=rho*rho+rh*rh+(z-zz)**2;cross=2*rho*rh
            v=0j
            for cp in self.cos:
                s=math.sqrt(max(1e-30,base-cross*cp));v+=complex(math.cos(s),math.sin(s))/s
            out.append(v/self.nphi) # coefficient absorbs 1/(4pi)
        return out
    def response(self,x):
        key=tuple(x[:self.L+1])
        if self.cache is not None and self.cache[0]==key:return self.cache[1]
        sources=self.sources(x);A=[];rhs=[]
        for mu in self.fit:
            r=self.radii(x,mu)[0];A.append(self.row(r,mu,sources));rhs.append(-cmath.exp(1j*r*mu))
        c,qd,cs=qrsolve(A,rhs,self.reg)
        residual=[sum(z*v for z,v in zip(row,c))-p for row,p in zip(A,rhs)]
        result=(sources,c,residual,qd,cs);self.cache=(key,result);return result
    def values(self,x,mus,which=1,radial_fraction=None):
        sources,c,_,_,_=self.response(x);out=[]
        for mu in mus:
            a,b=self.radii(x,mu);r=(a+(b-a)*radial_fraction) if radial_fraction is not None else (a,b)[which]
            out.append(cmath.exp(1j*r*mu)+sum(z*v for z,v in zip(self.row(r,mu,sources),c)))
        return out
    def evaluate(self,x):
        self.calls+=1;_,_,ir,qd,cs=self.response(x);ov=self.values(x,self.outer)
        # Old-wall error penalty prevents a poorly resolved response from serving
        # as free exterior forcing. Independent checks are still necessary.
        res=[z.real/math.sqrt(self.nout) for z in ov]+[z.imag/math.sqrt(self.nout) for z in ov]
        res += [10*z.real/math.sqrt(self.nfit) for z in ir]+[10*z.imag/math.sqrt(self.nfit) for z in ir]
        return res,{'outer_fit_max':max(map(abs,ov)),'inner_fit_max':max(map(abs,ir)),'qr_min_diag':qd,'scaled_coef_max':cs}
    def report(self,x,ncheck=257):
        mus=[-1+2*j/(ncheck-1) for j in range(ncheck)]
        vi=self.values(x,mus,0);vo=self.values(x,mus,1)
        mass=0.0
        for j in range(48):
            mu=-1+(j+.5)/24;a,b=self.radii(x,mu)
            for q in range(12):
                f=(q+.5)/12;r=a+(b-a)*f
                v=self.values(x,[mu],radial_fraction=f)[0]
                mass+=2*PI/24*(b-a)/12*r*r*abs(v)**2
        return {'ncheck':ncheck,'inner_max':max(map(abs,vi)),'outer_max':max(map(abs,vo)),
                'outer_rms':math.sqrt(sum(abs(z)**2 for z in vo)/len(vo)),
                'inner_range':[min(self.radii(x,u)[0] for u in mus),max(self.radii(x,u)[0] for u in mus)],
                'gap_range':[min(self.radii(x,u)[1]-self.radii(x,u)[0] for u in mus),max(self.radii(x,u)[1]-self.radii(x,u)[0] for u in mus)],
                'mass_quadrature':mass,'outer_values':[[mu,z.real,z.imag] for mu,z in zip(mus,vo)],
                'inner_values':[[mu,z.real,z.imag] for mu,z in zip(mus,vi)]}

def bounds(L):
    return [(math.log(1.2),math.log(5.0))]+[(-.28,.28)]*L+[(math.log(.25),math.log(4.0))]+[(-.4,.4)]*L

def run(name,x,L=4,steps=45,ns=28):
    model=Model(L=L,ns=ns);bd=bounds(L);lam=.003;start=time.time();history=[]
    path=ROOT/(name+'.json');log=ROOT/(name+'.log')
    for iteration in range(steps):
        r,meta=model.evaluate(x);cost=sum(z*z for z in r);cols=[]
        for j in range(len(x)):
            h=2e-5;xx=x[:];xx[j]+=h;rr,_=model.evaluate(xx);cols.append([(v-u)/h for v,u in zip(rr,r)])
        H=[[sum(a*b for a,b in zip(c,d)) for d in cols] for c in cols]
        grad=[sum(a*b for a,b in zip(c,r)) for c in cols];accepted=False
        for trial in range(9):
            HH=[row[:] for row in H]
            for j in range(len(x)):HH[j][j]+=lam*max(1.0,H[j][j])
            dx=solve_real(HH,[-g for g in grad]);scale=min(1.0,.2/max(1e-30,max(map(abs,dx))))
            xx=[min(hi,max(lo,v+scale*w)) for v,w,(lo,hi) in zip(x,dx,bd)]
            rr,mm=model.evaluate(xx);nc=sum(z*z for z in rr)
            if nc<cost:
                x=xx;lam=max(1e-8,lam*.45);accepted=True;break
            lam*=5
        row={'iteration':iteration,'cost_before':cost,'cost_after':nc,'accepted':accepted,'damping':lam,'gradient_inf':max(map(abs,grad)),**meta,'seconds':time.time()-start}
        history.append(row)
        with log.open('a') as f:f.write(json.dumps(row)+'\n')
        path.write_text(json.dumps({'name':name,'L':L,'ns':ns,'x':x,'history':history,'status':'RUNNING'},indent=2))
        print(json.dumps(row),flush=True)
        if not accepted:break
    r,meta=model.evaluate(x);rep=model.report(x)
    data={'name':name,'L':L,'ns':ns,'x':x,'history':history,'status':'FINISHED_DIAGNOSTIC_ONLY','final_cost':sum(z*z for z in r),'final':meta,'independent':rep,'elapsed':time.time()-start,'calls':model.calls,'model':{'source_factor':model.sf,'ring_quadrature':model.nphi,'inner_fit_nodes':model.nfit,'outer_fit_nodes':model.nout,'reg':model.reg}}
    path.write_text(json.dumps(data,indent=2));print(json.dumps({k:v for k,v in data.items() if k not in ['history','independent']}),flush=True)
    return data

if __name__=='__main__':
    name=sys.argv[1] if len(sys.argv)>1 else 'run_a';L=4
    if name=='run_a':x=[math.log(2.5),0,.12,0,-.04,math.log(2.2),0,0,0,0]
    elif name=='run_b':x=[math.log(3.8),.12,-.16,.06,.08,math.log(2.0),-.1,.15,0,0]
    else:raise ValueError(name)
    run(name,x,L,steps=int(sys.argv[2]) if len(sys.argv)>2 else 45)
