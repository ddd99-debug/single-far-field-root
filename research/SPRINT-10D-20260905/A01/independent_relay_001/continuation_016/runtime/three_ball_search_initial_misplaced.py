from pathlib import Path
import importlib.util,json,time,hashlib
P=Path(__file__).resolve().parent
src=P.parent/'two_ball_normal_zero'/'two_ball.py'
sp=importlib.util.spec_from_file_location('two_ball_basis_readonly',src)
m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
np=m.np
quadratures={}

class MultiBall:
    def __init__(self,rleft,gleft,gright,N=28):
        self.N=N;self.a=np.array([3.,3.,rleft]);self.c=np.array([0.,6+gright,-3-rleft-gleft])
        assert rleft>0 and gleft>0 and gright>0
        if N not in quadratures:
            mu,w=np.polynomial.legendre.leggauss(4*N+24);pol,_=m.leg(mu,N)
            proj=((2*np.arange(N+1)+1)/2)[:,None]*pol.T*w
            quadratures[N]=(mu,proj)
        mu,proj=quadratures[N];n=N+1
        self.ha=np.array([m.hankel(a,N)[0] for a in self.a])
        A=np.eye(3*n,dtype=complex);f=np.empty(3*n,dtype=complex)
        for i in range(3):
            si=slice(i*n,(i+1)*n);a=self.a[i]
            f[si]=-proj@np.exp(1j*(self.c[i]+a*mu))
            for j in range(3):
                if i==j:continue
                delta=self.c[i]-self.c[j];r=np.sqrt(a*a+delta*delta+2*a*delta*mu);mj=(a*mu+delta)/r
                A[si,j*n:(j+1)*n]=proj@(m.hankel(r,N)[0]/self.ha[j]*m.leg(mj,N)[0])
        self.b=np.linalg.solve(A,f).reshape(3,n)
    def q(self,mu):
        mu=np.asarray(mu);a=3.;q=1j*mu*np.exp(1j*a*mu)
        for j in range(3):
            delta=-self.c[j];r=np.sqrt(a*a+delta*delta+2*a*delta*mu);mj=(a*mu+delta)/r
            eta=(a+delta*mu)/r;dm=(mu-mj*eta)/r
            h,hp=m.hankel(r,self.N);pp,dp=m.leg(mj,self.N)
            q+=np.sum(self.b[j]/self.ha[j]*(hp*pp*eta[...,None]+h*dp*dm[...,None]),axis=-1)
        return q

def root(rl,gl,g,mu,N=28):
    for it in range(20):
        if not .05<g<45 or not -.998<mu<.998:return None
        obj=MultiBall(rl,gl,g,N);f=complex(obj.q(mu))
        if abs(f)<2e-10:return g,mu,obj,abs(f),it
        dg=1e-4;dm=2e-5
        fg=(MultiBall(rl,gl,g+dg,N).q(mu)-MultiBall(rl,gl,g-dg,N).q(mu))/(2*dg)
        fm=(obj.q(mu+dm)-obj.q(mu-dm))/(2*dm)
        try:st=np.linalg.solve([[fg.real,fm.real],[fg.imag,fm.imag]],[f.real,f.imag])
        except np.linalg.LinAlgError:return None
        st/=max(1,abs(st[0])/.65,abs(st[1])/.08);g-=st[0];mu-=st[1]
    return None

def derivatives(obj,mu,h=.0007):
    a,b,c,d,e=[complex(obj.q(mu+j*h)) for j in [-2,-1,0,1,2]]
    q1=(a-8*b+8*d-e)/(12*h);q2=(-e+16*d-30*c+16*b-a)/(12*h*h)
    return q1,q2

if __name__=='__main__':
    started=time.time();rows=[];brackets=[]
    seeds=[(2.710564338967,.7894904058377),(6.25327687591,.815994819118),(9.79626848347,.858404163806)]
    for rl in [1.,3.,5.]:
        for si,(g,mu) in enumerate(seeds):
            previous=None
            for gl in list(np.arange(40.,5.,-1.))+list(np.arange(5.,.25,-.25)):
                ans=root(rl,float(gl),g,mu)
                if ans is None:
                    rows.append({'rleft':rl,'gleft':float(gl),'seed':si,'status':'newton_not_converged'});break
                g,mu,obj,res,it=ans;q1,q2=derivatives(obj,mu)
                row={'rleft':rl,'gleft':float(gl),'gright':g,'mu':mu,'seed':si,'N':28,'q_abs':res,'phase_ratio':float((q2/q1).imag),'phase_product':float((q2*q1.conjugate()).imag),'q1':[q1.real,q1.imag],'q2':[q2.real,q2.imag],'status':'DIAGNOSTIC_ONLY'}
                rows.append(row);print(json.dumps(row),flush=True)
                if previous and previous['phase_ratio']*row['phase_ratio']<0:
                    brackets.append([previous,row]);print('PHASE_SIGN_BRACKET',json.dumps(brackets[-1]),flush=True)
                previous=row
                (P/'RESULTS.json').write_text(json.dumps({'status':'DIAGNOSTIC_ONLY','source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'rows':rows,'phase_brackets':brackets,'limitations':'Three finite multipole fields with whole-boundary Galerkin equations, finite quadrature and finite-difference phase. No exact physical root/sign or equal-farfield claim.'},indent=2)+'\n')
    (P/'RESULTS.json').write_text(json.dumps({'status':'DIAGNOSTIC_ONLY','rows':rows,'phase_brackets':brackets,'elapsed_seconds':time.time()-started,'limitations':'Finite numerical exploration only; no existence or absence theorem.'},indent=2)+'\n')
    print(json.dumps({'finished':True,'rows':len(rows),'brackets':len(brackets),'elapsed_seconds':time.time()-started}),flush=True)
