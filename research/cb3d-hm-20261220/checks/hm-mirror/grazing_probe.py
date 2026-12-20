"""Exploratory floating-point test in HM §5. Single-meridian projections only.
Requires sibling author oblique_probe.py, mixed_probe.py and NumPy/SciPy.
"""
import numpy as np
import scipy.linalg as la
from scipy.optimize import least_squares
from scipy.special import jn_zeros
from oblique_probe import Block,sph_logder
from mixed_probe import incident
from numpy.polynomial.chebyshev import chebval,chebder,chebvander

def shape(r,p):
    v=1-r*r; z=2*r*r-1
    v0=p[0]
    h=v*(v-v0)/(2*v0)
    g=-(2*v-v0)*r/v0
    ev=chebval(z,p[1:])
    eg=chebval(z,chebder(p[1:]))*4*r
    ex=np.exp(v*ev)
    gg=v*eg-2*r*ev
    f=h*ex; fr=(g+gg*h)*ex
    # sensitivities in v0 and the polynomial coefficients
    V=chebvander(z,len(p)-2).T
    Vr=np.array([chebval(z,chebder(c))*4*r for c in np.eye(len(p)-1)])
    vv=V*v
    vg=Vr*v-2*r*V
    df0=-v*v/(2*v0**2)*ex
    dg0=2*r*v/v0**2*ex+df0*gg
    return f,fr,np.vstack([df0,f*vv]),np.vstack([dg0,fr*vv+f*vg])

class Mixed:
    def __init__(self,m,P,k):
        self.b=b=Block(P,m,odd=False)
        self.k=k
        self.m=m
        self.A0=b.K-k*k*b.B-b.proj.T@((b.R**2*sph_logder(k,b.R,b.l))[:,None]*b.proj)
        j=b.edge[-1]
        ok=b.ok.copy();ok[j]=False
        self.ok=ok
        self.F=incident(b,k)[ok]
        self.ix=np.ix_(b.layout[0],b.layout[0])
        self.L=np.zeros((len(ok),3))
        ii=b.layout[1].reshape(P+1,P+1)[0,1:4]
        self.rim=b.nodes[ii,0]-1
        self.L[ii]=np.diag(self.rim**(-2/3))
    def evaluate(self,p):
        b=self.b
        r,t,w,B,Dr,Dt=b.base
        f,g,df,dg=shape(r,p); J=1+f; l=1-t
        X=Dr+((l*g/J)[:,None])*Dt
        wt=self.m**2/r**2-self.k**2
        A=self.A0.copy()
        A[self.ix]+=X.T@((w*J)[:,None]*X)+Dt.T@((w/J)[:,None]*Dt)+B.T@((w*J*wt)[:,None]*B)
        mat=la.lu_factor(A[np.ix_(self.ok,self.ok)],check_finite=False)
        rhs=np.zeros((len(self.ok),2),complex)
        rhs[self.ok]=la.lu_solve(mat,np.column_stack([self.F,self.L[self.ok,0]]),check_finite=False)
        self.samples=self.L.T@rhs[:,0]
        zz=rhs[b.layout[0]]
        ux,ax=(X@zz).T; ut,at=(Dt@zz).T; uu,aa=(B@zz).T
        grad=-df@(w*(ux*ax+wt*uu*aa-ut*at/J**2))
        grad-=(dg-df*(g/J))@(w*l*(ut*ax+ux*at))
        return self.samples[0],grad
    def sweep(self,p,steps=8):
        p=np.array(p,float); it=[]
        for _ in range(steps):
            value,G=self.evaluate(p)
            it.append([float(abs(value)),p.tolist()])
            A=np.array([G.real,G.imag])
            dp=la.lstsq(A,-np.array([value.real,value.imag]))[0]
            dp/=max(1,la.norm(dp))
            if abs(value)<1.e-7:break
            for h in [1,.5,.25,.125,.0625]:
                y=p+h*dp
                if not (.1<y[0]<.95) or la.norm(y[1:])>6:continue
                f,g,*_=shape(np.linspace(0,1,301),y)
                if f.min()<-.87 or f.max()>2.8 or np.abs(g).max()>14:continue
                w,_=self.evaluate(y)
                if abs(w)<abs(value):p=y;break
            else:break
        return it

def benchmark():
    import json
    out=[]
    for m in [0,2,5]:
        for root in jn_zeros(m,3):
            for k in (root-.6,root+.3):
                b=Mixed(m,10,k)
                for p in [[.65,0.,0.,0.,0.,0.],[.85,2.,.6,0.,0.,0.],[.4,-.6,1.7,0.,0.,0.]]:
                    q=b.sweep(p,8)
                    out.append([m,k,p,q])
                    print(m,round(k,2),p[0],'{:.4g} -> {:.4g}'.format(q[0][0],q[-1][0]))
    with open("grazing-bessel.json","w") as fp:json.dump(out,fp,indent=1)


class Oblique:
    """Finite generalized boundary eigenvalue tau (physical value = 1).
    A0 is symmetric mixed form. The perturbation is on the graph only.
    """
    def __init__(self,m,P,k):
        self.b=b=Block(P,m,odd=True)
        self.k=k; self.m=m
        self.A0=b.K-k*k*b.B-b.proj.T@((b.R**2*sph_logder(k,b.R,b.l))[:,None]*b.proj)
        self.ix=np.ix_(b.layout[0],b.layout[0]); self.ok=b.ok
        j=b.edge[-1]
        self.sel=b.ok[j]
        self.ind=np.flatnonzero(np.isin(np.flatnonzero(b.ok),j))
    def evaluate(self,p):
        b=self.b
        r,t,w,B,Dr,Dt=b.base
        f,g,df,dg=shape(r,p); J=1+f; l=1-t
        X=Dr+((l*g/J)[:,None])*Dt
        wt=self.m**2/r**2-self.k**2
        A=self.A0.copy()
        A[self.ix]+=X.T@((w*J)[:,None]*X)+Dt.T@((w/J)[:,None]*Dt)+B.T@((w*J*wt)[:,None]*B)
        mat=la.lu_factor(A[np.ix_(self.ok,self.ok)],check_finite=False)
        rb,wb,N,D,j=b.edge
        fb,gb,dfb,dgb=shape(rb,p)
        N=N[:,self.sel];D=D[:,self.sel]
        E=D.T@((wb*rb*gb)[:,None]*N)
        rhs=np.zeros((np.sum(self.ok),len(self.ind)))
        rhs[self.ind]=np.eye(len(E))
        M=la.lu_solve(mat,rhs,check_finite=False)
        Xbd=M[self.ind]
        eig,vl,vr=la.eig(Xbd@E,left=True,right=True)
        tau=-1/eig
        i=np.argmin(abs(tau-1)); q=tau[i]
        # right solves (A+qE)u=0. left solves (A+qE^T)v=0.
        u0=vr[:,i]
        v0=Xbd.T@vl[:,i].conj()
        z=np.zeros((len(self.ok),2),complex)
        z[self.ok]=-q*M@np.column_stack((E@u0,E.T@v0))
        ux,ax=(X@z[b.layout[0]]).T
        ut,at=(Dt@z[b.layout[0]]).T
        uu,aa=(B@z[b.layout[0]]).T
        grad=-df@(w*(ux*ax+wt*uu*aa-ut*at/J**2))
        grad-=(dg-df*(g/J))@(w*l*(ut*ax+ux*at))
        grad-=q*dgb@(wb*rb*(D@v0)*(N@u0))
        grad/=v0@E@u0
        self.eigs=tau
        self.samples=tau[i]-1
        return q-1,grad
    sweep=Mixed.sweep


def polebench():
    import json
    out=[]
    for m in [0,2,5]:
        for k in (m+3.,m+6.,m+9.,m+12.):
            b=Oblique(m,11,k)
            for p in [[.65,0.,0.,0.,0.,0.],[.85,2.,.6,0.,0.,0.],[.4,-.6,1.7,0.,0.,0.],[.7,1.,0.,-.9,1.2,0.]]:
                q=b.sweep(p,15)
                d=q[-1][0]
                result=[m,k,p,q]
                if d<.45:
                    y=q[-1][1]
                    ref=[]
                    for P in (14,17,21):
                        rr=Oblique(m,P,k).evaluate(y)[0]
                        ref.append(float(abs(rr)))
                    result.append(ref)
                    print(m,round(k,2),p[0],'{:.3g} -> {:.3g}'.format(q[0][0],d),np.round(ref,3))
                out.append(result)
    print('best coarse',min(z[3][-1][0] for z in out))
    with open("grazing-pole.json","w") as fp:json.dump(out,fp,indent=1)


# Steep negative moat followed by a raised interior. Nested different sign.
def moat(r,p):
    d,A=p[:2]
    v=1-r*r; t=v/d
    # f=(d*t+A*t*t)*(t-1)/(2*(1+t**3))
    h=(d+A*t)*t*(t-1); g=2*(1+t**3)
    dh=d*(2*t-1)+A*(3*t*t-2*t); dg=6*t*t
    f=h/g; fr=-(dh*g-h*dg)/g**2*(2*r/d)
    # shape gradients not needed for this test
    return f,fr,np.zeros((len(p),len(r))),np.zeros((len(p),len(r)))

def moatbench():
    import scipy.special as sp
    import json
    global shape
    old=shape;shape=moat
    vals=[]
    try:
        for k,m in [(1.,0),(5.,0),(9.,0),(8.,4),(12.,6)]:
            for P in [11,16]:
                b=Mixed(m,P,k)
                for d in [.08,.18,.3]:
                    for A in [.3,.9,1.8,3.2]:
                        v,_=b.evaluate([d,A])
                        H=sp.hankel2(m,k)*(1j)**m
                        projb=b.samples/H
                        f,g,*_=shape(np.linspace(0,1,1025),[d,A])
                        vals.append(dict(m=m,k=k,d=d,A=A,P=P,fmin=float(f.min()),fmax=float(f.max()),slope=float(max(abs(g))),raw=[[float(z.real),float(z.imag)] for z in b.samples],projected=[[float(z.real),float(z.imag)] for z in projb]))
    finally:shape=old
    with open("grazing-moat.json","w") as fp:json.dump(vals,fp,indent=1)
    for k in [1.,5.,9.,8.,12.]:
        z=np.array([x["projected"][0] for x in vals if x["k"]==k and x["P"]==16])
        print(k,"re min/max",z[:,0].min(),z[:,0].max(),"im min/max",z[:,1].min(),z[:,1].max())


def recheck():
    import scipy.special as sp
    import json
    def cplx(z):
        return [float(z.real),float(z.imag)]
    def gradcheck(op,p):
        v,g=op.evaluate(p); d=1.e-5
        I=np.eye(len(p))
        G=[(op.evaluate(p+d*h)[0]-op.evaluate(p-d*h)[0])/(2*d) for h in I]
        return dict(base=cplx(v),analytic=list(map(cplx,g)),fd=list(map(cplx,G)),
                    step=d,relative_l2=float(la.norm(g-G)/la.norm(g)))
    with open('grazing-pole.json') as f: pole=json.load(f)
    with open('grazing-bessel.json') as f: bessel=json.load(f)
    with open('grazing-moat.json') as f: moatvals=json.load(f)
    a=min(pole,key=lambda q:q[3][-1][0])
    b=min(bessel,key=lambda q:q[3][-1][0])
    def refined(best):
        m,k=best[:2]
        p=np.array(best[3][-1][1])
        print('refinement',m,k,p)
        crit=[]
        for P in [9,11,14,17,21,25]:
            m0=Mixed(m,P,k)
            v,_=m0.evaluate(p)
            tau=Oblique(m,P,k).evaluate(p)[0]+1
            ph=v*(1j)**(-m)/sp.hankel2(m,k)
            crit.append(dict(P=P,tau=cplx(tau),tau_dist=float(abs(tau-1)),
                        first=cplx(v),mag=float(abs(v)),samples=list(map(cplx,m0.samples)),
                        projected=cplx(ph)))
            print(P,round(abs(tau-1),5),round(abs(v),5),np.round(ph,3))
        v,g,*_=shape(np.linspace(0.,1.,4097),p)
        return dict(m=m,k=k,p=p.tolist(),fmin=float(v.min()),fmax=float(v.max()),
                    slopemax=float(max(abs(g))),criteria=crit)
    report=dict(pole=refined(a),mixed=refined(b))
    m,k=a[:2]; p=np.array(a[3][-1][1])
    report['grad_mixed']=gradcheck(Mixed(m,11,k),p)
    report['grad_oblique']=gradcheck(Oblique(m,11,k),p)
    table=[]
    for m,k,p,hist in bessel:
        v,_=Mixed(m,10,k).evaluate(hist[-1][1])
        ph=v*(1j)**(-m)/sp.hankel2(m,k)
        table.append(dict(m=m,k=k,p=hist[-1][1],projected=cplx(ph)))
    report['bessel_projected']=table
    for h in ['grad_mixed','grad_oblique']: print(h,report[h]['relative_l2'])
    for t in [table,moatvals, [z for z in moatvals if z['P']==16]]:
        z=np.array([d['projected'] if t is table else d['projected'][0] for d in t])
        print(len(z),z.min(axis=0),z.max(axis=0),np.sum((z[:,0]<=0)|(z[:,1]>=0)))
    with open('grazing-refine.json','w') as fp:json.dump(report,fp,indent=1)


def recheck_moat():
    import scipy.special as sp
    import json
    global shape
    old=shape;shape=moat
    vals=[]
    try:
        k,m,d,A=12.,6,.08,3.2
        for P in [9,11,14,16,19,21,25,29]:
            b=Mixed(m,P,k)
            v,_=b.evaluate([d,A])
            H=sp.hankel2(m,k)*(1j)**m
            ph=b.samples/H
            vals.append(dict(m=m,k=k,d=d,A=A,P=P,raw=[[float(z.real),float(z.imag)] for z in b.samples],projected=[[float(z.real),float(z.imag)] for z in ph]))
            print(P,np.round(ph,4))
    finally:shape=old
    with open("grazing-moat-refine.json","w") as fp:json.dump(vals,fp,indent=1)

