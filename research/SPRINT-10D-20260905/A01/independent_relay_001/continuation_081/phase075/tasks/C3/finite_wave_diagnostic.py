"""C3 finite-wave physical diagnostic, stdlib only.
No claim of a certified boundary or far-field solution is made.
The continuum equation is given in PROOF.md; these are MFS collocation
diagnostics with independent off-grid boundary validation.
"""
import math, cmath, json, time, argparse, pathlib
PI=math.pi
def perturb(t,p):
    q=3*t+.6*math.sin(p)
    h=.22*math.cos(q)+.15*math.sin(2*p)*math.sin(t)
    ht=-.66*math.sin(q)+.15*math.sin(2*p)*math.cos(t)
    hp=-.132*math.cos(p)*math.sin(q)+.3*math.cos(2*p)*math.sin(t)
    return h,ht,hp
def geo(t,p,b,R=7):
    h,ht,hp=perturb(t,p); r=b+h
    ct,st,cp,sp=math.cos(t),math.sin(t),math.cos(p),math.sin(p)
    rho=R+r*ct
    x=(rho*cp,rho*sp,r*st)
    er=(ct*cp,ct*sp,st); et=(-st*cp,-st*sp,ct); ep=(-sp,cp,0)
    v=[er[i]-ht/r*et[i]-hp/rho*ep[i] for i in range(3)]
    norm=math.sqrt(sum(z*z for z in v)); n=tuple(z/norm for z in v)
    return x,n,er,r
def grid(nt,np,b,shift=0,eta=1):
    out=[]
    for it in range(nt):
        t=2*PI*(it+shift)/nt
        for ip in range(np):
            p=2*PI*(ip+shift)/np
            x,n,er,r=geo(t,p,b)
            if eta!=1:
                x=tuple(x[i]-(1-eta)*r*er[i] for i in range(3))
            out.append((x,n,er,t,p))
    return out
def green(x,y):
    ds=sum((x[i]-y[i])**2 for i in range(3)); r=math.sqrt(ds)
    return cmath.exp(1j*r)/(4*PI*r)
def solve(A,b):
    n=len(b); A=[list(row)+[b[i]] for i,row in enumerate(A)]
    piv=[]
    for k in range(n):
        p=max(range(k,n),key=lambda j:abs(A[j][k]))
        A[k],A[p]=A[p],A[k]
        row=A[k]; pivot=row[k]; piv.append(abs(pivot))
        if abs(pivot)<1e-30: raise RuntimeError('small pivot '+str(k))
        for i in range(k+1,n):
            rat=A[i][k]/pivot
            if rat==0: continue
            rr=A[i]
            for j in range(k+1,n+1): rr[j]-=rat*row[j]
            rr[k]=0j
    x=[0j]*n
    for i in range(n-1,-1,-1):
        x[i]=(A[i][n]-sum(A[i][j]*x[j] for j in range(i+1,n)))/A[i][i]
    return x, min(piv),max(piv)
def field(x,src,q,v=None):
    U=cmath.exp(1j*x[2]); V=1j*(v[2] if v else 0)*U
    for (y,*_),c in zip(src,q):
        dr=[x[i]-y[i] for i in range(3)]; r=math.sqrt(sum(z*z for z in dr))
        g=cmath.exp(1j*r)/(4*PI*r); U+=c*g
        if v: V+=c*g*(1j-1/r)*sum(dr[i]*v[i] for i in range(3))/r
    return U,V
def response(nt,np,b,eta):
    boundary=grid(nt,np,b); src=grid(nt,np,b,eta=eta)
    A=[[green(x[0],y[0]) for y in src] for x in boundary]
    rhs=[-cmath.exp(1j*x[0][2]) for x in boundary]
    q,pmin,pmax=solve(A,rhs)
    own=[abs(field(x[0],src,q)[0]) for x in grid(nt+3,np+5,b,shift=.37)]
    return src,q,{'max_own_boundary_residual':max(own),'rms_own_boundary_residual':math.sqrt(sum(z*z for z in own)/len(own)),'min_elimination_pivot':pmin,'max_elimination_pivot':pmax,'source_l1':sum(abs(z) for z in q)}
def ff(mu,ph,src,q):
    s=math.sqrt(1-mu*mu); d=(s*math.cos(ph),s*math.sin(ph),mu)
    return sum(c*cmath.exp(-1j*sum(d[i]*y[0][i] for i in range(3)))/(4*PI) for y,c in zip(src,q))
def run(nt,np,eta):
    start=time.time(); a=2.; b=a+PI
    s1,q1,r1=response(nt,np,a,eta)
    s2,q2,r2=response(nt,np,b,eta)
    state={'inner':{'sources':[x[0] for x in s1],'charges':[[z.real,z.imag] for z in q1]},'outer':{'sources':[x[0] for x in s2],'charges':[[z.real,z.imag] for z in q2]}}
    ntheta,nphi=32,40
    u0=[]; u1=[]; transverse=[]; drs=[]; legal=[]; qnorm=[]
    # first real radial Newton move, all evaluations in G_D1
    for x,n,er,t,p in grid(ntheta,nphi,b,shift=.137):
        u,qr=field(x,s1,q1,er)
        dr=-(u*qr.conjugate()).real/(abs(qr)**2) if abs(qr)>1e-12 else 0.
        bounded=max(-1.0,min(1.0,dr))
        xx=tuple(x[i]+bounded*er[i] for i in range(3))
        uu,_=field(xx,s1,q1)
        u0.append(abs(u)); u1.append(abs(uu)); drs.append(dr)
        transverse.append(abs((u*qr.conjugate()).imag)/abs(qr) if abs(qr)>1e-12 else abs(u))
        legal.append(PI+bounded); qnorm.append(abs(qr))
    ndmu,ndphi=48,36; ffdelta=[]; ff1=[]; ff2=[]
    for i in range(ndmu):
        mu=-1+(2*i+1)/ndmu
        for j in range(ndphi):
            ph=2*PI*(j+.123)/ndphi
            f1=ff(mu,ph,s1,q1); f2=ff(mu,ph,s2,q2)
            ffdelta.append(abs(f1-f2)**2); ff1.append(abs(f1)**2); ff2.append(abs(f2)**2)
    def summary(v):
        return {'max':max(v),'rms':math.sqrt(sum(z*z for z in v)/len(v)),'min':min(v)}
    return {'response_state':state,'ntheta':nt,'nphi':np,'N':nt*np,'eta':eta,'k':1,'R':7,'inner_a':a,'outer_b':b,'incident':'exp(i*z), coefficient one','inner_response':r1,'outer_response':r2,'outer_whole_wall_test':summary(u0),'uncancellable_linear_phase_component':summary(transverse),'after_clipped_real_radial_Newton':summary(u1),'unclipped_radial_step':summary(drs),'min_radial_clearance_after_step':min(legal),'radial_derivative_abs':summary(qnorm),'farfield_L2_difference_midpoint_rule':math.sqrt(4*PI*sum(ffdelta)/len(ffdelta)),'farfield_L2_inner_midpoint_rule':math.sqrt(4*PI*sum(ff1)/len(ff1)),'farfield_L2_outer_midpoint_rule':math.sqrt(4*PI*sum(ff2)/len(ff2)),'elapsed_seconds':time.time()-start,'certification':'NONE: finite MFS, off-grid residual diagnostics, no continuum error bound'}
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--nt',type=int,default=12); ap.add_argument('--np',type=int,default=20); ap.add_argument('--eta',type=float,default=.75); ap.add_argument('--out',required=True); args=ap.parse_args()
    ans=run(args.nt,args.np,args.eta)
    state=ans.pop('response_state'); state_path=str(pathlib.Path(args.out).with_suffix(''))+'_states.json'
    pathlib.Path(state_path).write_text(json.dumps(state))
    ans['response_state_path']=state_path
    pathlib.Path(args.out).write_text(json.dumps(ans,indent=2))
    print(json.dumps(ans,indent=2))
