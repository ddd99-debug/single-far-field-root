"""Finite nonlinear exploratory test. NO all-mode or physical-zero certificate.
Exact incident plane and outgoing spherical waves; Decimal arithmetic.
All outputs stay beside this file. Frozen inputs are never altered.
"""
from pathlib import Path
import sys,json,time,math
from decimal import Decimal as D,getcontext
import base_lib as bl
Z=bl.Z; rad=bl.rad; a=bl.a; b=bl.b
ROOT=Path(__file__).resolve().parent
if not str(ROOT).startswith('\\\\?\\'): ROOT=Path('\\\\?\\'+str(ROOT))
ZERO=D(0); ONE=D(1)
def conj(z): return Z(z.r,-z.i)
def leg(x,n):
    p=[ONE,x]
    for l in range(1,n):p.append(((2*l+1)*x*p[l]-l*p[l-1])/(l+1))
    return p[:n+1]
def gauss(n,deg):
    out=[]
    for j in range(n):
        x=D(str(math.cos(math.pi*(j+.75)/(n+.5))))
        for _ in range(15):
            p=leg(x,n); dp=n*(p[n-1]-x*p[n])/(1-x*x); dx=p[n]/dp;x-=dx
            if abs(dx)<D(10)**(-getcontext().prec+12):break
        p=leg(x,n);dp=n*(p[n-1]-x*p[n])/(1-x*x)
        out.append((x,2/((1-x*x)*dp*dp),leg(x,deg)))
    return out
class LU:
    def __init__(s,A):
        s.n=len(A);s.A=[r[:] for r in A];s.sw=[]
        for j in range(s.n):
            k=max(range(j,s.n),key=lambda k:s.A[k][j].r**2+s.A[k][j].i**2)
            s.sw.append(k);s.A[j],s.A[k]=s.A[k],s.A[j]
            pv=s.A[j][j]
            if pv.r==0 and pv.i==0:raise ArithmeticError('singular complex matrix')
            for i in range(j+1,s.n):
                f=s.A[i][j]/pv;s.A[i][j]=f
                for c in range(j+1,s.n):s.A[i][c]=s.A[i][c]-f*s.A[j][c]
    def solve(s,gs):
        B=[[g[j] for g in gs] for j in range(s.n)];m=len(gs)
        # Apply all stored row permutations before triangular substitution.
        for j,k in enumerate(s.sw):B[j],B[k]=B[k],B[j]
        for j in range(s.n):
            for i in range(j+1,s.n):
                f=s.A[i][j]
                for c in range(m):B[i][c]=B[i][c]-f*B[j][c]
        for j in range(s.n-1,-1,-1):
            for c in range(m):B[j][c]=(B[j][c]-sum((s.A[j][k]*B[k][c] for k in range(j+1,s.n)),Z()))/s.A[j][j]
        return [[B[j][c] for j in range(s.n)] for c in range(m)]
class Test:
    def __init__(s,N,M,prec):
        getcontext().prec=prec;s.N=N;s.M=M
        seed=json.loads((ROOT/'seed.json').read_text());s.seed=seed
        s.cs=D(seed['cos_chi']);s.sn=D(seed['sin_chi'])
        s.ja,s.ya=rad.jy(a,M+1);s.Ha=[Z(j,y) for j,y in zip(s.ja,s.ya)]
        E3=(a/b)**4*(15-6*b*b)/(15-6*a*a)
        s.alpha=-1/(a*b);s.beta=-1/(b*b*E3)
        s.inner=gauss(M+1,max(M,N));s.outer=gauss(2*N+31,max(M,N+3))
        s.weights=[(b/a)**r for r in range(N+4)]
    def phase(s,theta):
        sn,cs=rad.sincos(theta);return Z(s.cs,s.sn)*Z(cs,sn)
    def radial(s,r):
        j,y=rad.jy(r,s.M+1)
        H=[Z(j[l],y[l])/s.Ha[l] for l in range(s.M+1)]
        Hd=[(Z(j[l],y[l])*(D(l)/r)-Z(j[l+1],y[l+1]))/s.Ha[l] for l in range(s.M+1)]
        ph=[];pd=[]
        for l in (0,3):
            ph.append(j[l]*s.ya[l]-y[l]*s.ja[l])
            pd.append((D(l)*j[l]/r-j[l+1])*s.ya[l]-(D(l)*y[l]/r-y[l+1])*s.ja[l])
        if r==a or r==b: ph=[ZERO,ZERO]
        return H,Hd,ph,pd
    def point(s,r,x,p,c,t,u,phase):
        H,Hd,ph,pd=s.radial(r);zeta=Z(u,D('.1'))
        U0=phase*(ph[0]+zeta*ph[1]*p[3]);Ur0=phase*(pd[0]+zeta*pd[1]*p[3])
        si,co=rad.sincos(r*x);plane=Z(co,si)
        U=(1-t)*U0+t*plane+sum((cc*hh*pp for cc,hh,pp in zip(c,H,p)),Z())
        Ur=(1-t)*Ur0+t*plane*Z(0,x)+sum((cc*hh*pp for cc,hh,pp in zip(c,Hd,p)),Z())
        return U,Ur,H,(1-t)*phase*ph[1]*p[3],(1-t)*U0*Z(0,1)
    def evaluate(s,y,t,jac=True,independent=False):
        h=y[:s.N+1];u=y[-2];phase=s.phase(y[-1]);start=time.time()
        A=[];gs=[];rs=[]
        for x,w,p in s.inner:
            r=a+sum(hh*pp for hh,pp in zip(h,p));rs.append(r)
            if r<=a/2:raise ArithmeticError('inner radius left admissible numerical chart')
            H,Hd,ph,pd=s.radial(r);si,co=rad.sincos(r*x)
            A.append([hh*pp for hh,pp in zip(H,p)])
            gs.append(-((1-t)*phase*(ph[0]+Z(u,D('.1'))*ph[1]*p[3])+t*Z(co,si)))
        lu=LU(A);c=lu.solve([gs])[0]
        dc=None
        if jac:
            columns=[[] for _ in range(s.N+3)]
            for (x,w,p),r in zip(s.inner,rs):
                U,Ur,H,du,dth=s.point(r,x,p,c,t,u,phase)
                for n in range(s.N+1):columns[n].append(-Ur*p[n])
                columns[-2].append(-du);columns[-1].append(-dth)
            dc=lu.solve(columns)
        samples=gauss(2*s.M+18,max(s.M,s.N+3)) if independent else s.outer
        vals=[];dvals=[];rbs=[];outeriters=[]
        for x,w,p in samples:
            B=phase*(s.alpha+Z(u,D('.1'))*s.beta*p[3]);r=b
            for it in range(14):
                U,Ur,H,du,dth=s.point(r,x,p,c,t,u,phase);v=U/B;vr=Ur/B
                step=v.r/vr.r;r-=step
                if abs(step)<D(10)**(-getcontext().prec+25):break
            if abs(r-b)>D('.5'):raise ArithmeticError('outer root left numerical chart')
            U,Ur,H,du,dth=s.point(r,x,p,c,t,u,phase);v=U/B;vr=Ur/B
            # Polynomial normal multiplier retains the actual base range.
            # Division by |B|^2 is fine pointwise but spoils analytic weights.
            vals.append((conj(B)*U).i);rbs.append(r);outeriters.append(it+1)
            if jac:
                row=[]
                for n in range(s.N+3):
                    dU=sum((cc*hh*pp for cc,hh,pp in zip(dc[n],H,p)),Z())
                    dB=Z()
                    if n==s.N+1:dU+=du;dB=phase*s.beta*p[3]
                    if n==s.N+2:dU+=dth;dB=B*Z(0,1)
                    dv=dU/B-v*dB/B
                    dr=-dv.r/vr.r
                    row.append((conj(dB)*U+conj(B)*(dU+Ur*dr)).i)
                dvals.append(row)
        # Preserve row zero as an unforced diagnostic; do not assert flux removal.
        proj=[sum(w*p[r]*v for (_,w,p),v in zip(samples,vals))*D(2*r+1)/2 for r in range(s.N+4)]
        J=None
        if jac:
            J=[[sum(w*p[r]*dv[n] for (_,w,p),dv in zip(samples,dvals))*D(2*r+1)/2 for n in range(s.N+3)] for r in range(1,s.N+4)]
        info={'seconds':time.time()-start,'u':str(u),'theta':str(y[-1]),'inner_min':str(min(rs)),'inner_max':str(max(rs)),'outer_min':str(min(rbs)),'outer_max':str(max(rbs)),'max_h':str(max(map(abs,h))),'outer_raw_max':str(max(map(abs,vals))),'projected_row0':str(proj[0]),'weighted_residual_max':str(max(abs(proj[r])*s.weights[r]/abs(t) for r in range(1,s.N+4))),'outer_root_max_iterations':max(outeriters),'source_tail_last10':str(max(cc.mag() for cc in c[-10:]))}
        if independent:
            iv=[]
            for jj in range(2*s.M+19):
                x=-ONE+2*D(jj)/(2*s.M+18);p=leg(x,max(s.M,s.N));r=a+sum(hh*pp for hh,pp in zip(h,p))
                iv.append(s.point(r,x,p,c,t,u,phase)[0].mag())
            info['independent_inner_max']=str(max(iv))
        return proj,J,info,c
def main():
    N=int(sys.argv[1]);M=int(sys.argv[2]);prec=int(sys.argv[3]);ts=sys.argv[4].split(',');tag=sys.argv[5]
    test=Test(N,M,prec);init=json.loads((ROOT/'INIT120.json').read_text());u=D(test.seed['u'])
    # INIT stores the complete signed real first velocity as decimal strings.
    first=[D(v) for v in init['h'][:N+1]]
    previous=None;oldt=None;events=[]
    restart=None
    if len(sys.argv)>6:
        restart=json.loads((ROOT/sys.argv[6]).read_text())['last_y']
    for tt in ts:
        t=D(tt)
        y=[t*v for v in first]+[u,ZERO] if previous is None else [v*t/oldt for v in previous[:N+1]]+previous[-2:]
        if restart is not None:y=list(map(D,restart));restart=None
        converged=False
        for iteration in range(9):
            try:
                f,J,info,c=test.evaluate(y,t,True)
                info.update(t=str(t),iteration=iteration,y=list(map(str,y)));events.append(info);print(json.dumps({k:v for k,v in info.items() if k!='y'}),flush=True)
                # Shape variables scaled by t*10^15 and base controls by one.
                scale=[t*D('1e15')]*(N+1)+[ONE,ONE]
                mat=[[z*sc*test.weights[r]/t for z,sc in zip(row,scale)] for r,row in enumerate(J,1)]
                g=[-f[r]*test.weights[r]/t for r in range(1,N+4)]
                delta=bl.solve(mat,[g])[0];actual=[z*sc for z,sc in zip(delta,scale)]
                info['scaled_step_max']=str(max(map(abs,delta)))
                if max(map(abs,delta))<D('1e-28') and D(info['weighted_residual_max'])<D('1e-20'):
                    _,_,check,_=test.evaluate(y,t,False,True);info['independent']=check;converged=True;break
                factor=ONE
                # Trust limits are numerical chart controls, not physical bounds.
                if abs(actual[-2])>D('.02'):factor=min(factor,D('.02')/abs(actual[-2]))
                if abs(actual[-1])>D('.2'):factor=min(factor,D('.2')/abs(actual[-1]))
                if max(map(abs,actual[:N+1]))>D('.005'):factor=min(factor,D('.005')/max(map(abs,actual[:N+1])))
                info['step_factor']=str(factor)
                oldnorm=D(info['weighted_residual_max']);accepted=False;trials=[]
                for ls in range(9):
                    trial=[v+factor*dv for v,dv in zip(y,actual)]
                    try:
                        _,_,ci,_=test.evaluate(trial,t,False)
                        norm=D(ci['weighted_residual_max']);trials.append({'factor':str(factor),'norm':str(norm)})
                        if norm<oldnorm:
                            y=trial;accepted=True;break
                    except ArithmeticError as exc: trials.append({'factor':str(factor),'error':str(exc)})
                    factor/=2
                info['line_search']=trials
                if not accepted:
                    info['stop_reason']='No weighted residual decrease in actual nonlinear line search';break
            except Exception as exc:
                events.append({'t':str(t),'iteration':iteration,'error':repr(exc)});print(json.dumps(events[-1]),flush=True);break
            finally:
                (ROOT/(tag+'.json')).write_text(json.dumps({'scope':'AUTHOR_ONLY finite nonlinear exploration, not physical existence','N':N,'M':M,'precision':prec,'events':events,'last_y':list(map(str,y))},indent=2))
        previous=y;oldt=t
        if not converged:
            print(json.dumps({'stopped':'finite Newton did not meet step tolerance; no automatic continuation','t':str(t)}),flush=True);break
if __name__=='__main__': main()
