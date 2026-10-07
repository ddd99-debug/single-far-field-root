"""Exploratory complex zeros of the actual highest cubic coefficient difference.
No zero or infinite-order growth is certified by this finite calculation.
Uses the fresh second-pass seed routines, not the frozen 768-bit certificate.
"""
import argparse, cmath, json, math
from flint import arb, acb, acb_mat, ctx
from highest_probe import root, radial, c, gaussian

def seed(L, Q):
    ctx.prec=256
    ar=root('4.493','4.494'); br=root('7.725','7.726')
    ja,ya,ha=radial(ar,L); jb,yb,hb=radial(br,L)
    tr=[hb[l]/ha[l] for l in range(L+1)]
    dd=[v-v.conjugate() for v in tr]
    rr=[acb((-1j)**l)*(jb[l]-tr[l].conjugate()*ja[l])/2 for l in range(L+1)]
    ds=lambda j: arb(j*(j-1))/arb(2*(2*j+1))
    S=[acb(0) for _ in range(L+3)]
    for parity in (0,1):
        inds=list(range(2+parity,L+1,2)); M=acb_mat(len(inds),len(inds)); rhs=acb_mat(len(inds),1)
        for ii,j in enumerate(inds):
            e=tr[j]-tr[j-2].conjugate(); low=ds(j-2)*dd[j-2]/e; up=(1+ds(j))*dd[j]/e
            M[ii,ii]=1+ds(j)*dd[j]/e+low
            if ii:M[ii,ii-1]=-low
            if ii+1<len(inds):M[ii,ii+1]=-up
            rhs[ii,0]=(rr[j-2]-rr[j])/e
        sol=M.solve(rhs)
        for ii,j in enumerate(inds):S[j]=sol[ii,0]
    Y=[acb(0),acb(0)]+[S[l]-S[l+2] for l in range(2,L+1)]
    X=[]
    for j in range(L+1):
        by=-j*(j-1)*Y[j]+2*(2*j+1)*sum(Y[j+2::2],acb(0))
        X.append(by.conjugate()-(2*j+1)*acb(1j**j)*ja[j])
    a,b=float(ar),float(br); ka=float(ja[0]-2*ja[1]/ar); kb=float(jb[0]-2*jb[1]/br)
    tau=c(tr[1]).real
    ks=[[c(Y[l]*hs[l]/ha[l]) for l in range(L+1)] for hs in (ha,hb)]
    xp=[]
    for r,hs in ((ar,ha),(br,hb)):
        xp.append([c(X[l]*(hs[l-1]-(l+1)*hs[l]/r if l else -hs[1])/ha[l]) for l in range(L+1)])
    def leg(u):
        P=[1+0j,u]; D=[0j,1+0j]; DD=[0j,0j]
        for l in range(2,L+1):
            P.append(((2*l-1)*u*P[-1]-(l-1)*P[-2])/l)
            D.append(((2*l-1)*(P[-2]+u*D[-1])-(l-1)*D[-2])/l)
            DD.append(((2*l-1)*(2*D[-2]+u*DD[-1])-(l-1)*DD[-2])/l)
        return P,DD
    def evaluate(u):
        P,DD=leg(u)
        K=[sum(kl*dl for kl,dl in zip(row,DD)) for row in ks]
        W=[1j*u*cmath.exp(1j*r*u)+sum(xl*pl for xl,pl in zip(row,P)) for r,row in zip((a,b),xp)]
        return K,W
    xs,ws=gaussian(Q)
    delta=0j
    for u,w in zip(xs,ws):
        K,W=evaluate(u)
        delta+=.75*w*(1-u*u)*(-K[1].conjugate()*W[1]/kb+tau*K[0].conjugate()*W[0]/ka)
    ec=5*delta.conjugate()/(4*tau*ka)
    def graph(u):
        K,_=evaluate(u); A=[-K[0]/ka,-K[1]/kb]
        C=[(a*a+4)/(6*a*a),(b*b+4)/(6*b*b)]
        f=C[0]*A[0]**3+2*A[0]*ec/a-C[1]*A[1]**3
        g=ec+A[0]**2/a-A[1]**2/b
        return f,g,A
    return a,b,ec,graph

def run(L,Q):
    a,b,ec,graph=seed(L,Q)
    roots=[]
    for ix in range(-8,9):
        for iy in range(-8,9):
            u=ix/5+iy/5*1j
            try:
                for iteration in range(60):
                    f=graph(u)[0]; eps=1e-5*(1+abs(u))
                    fp=(graph(u+eps)[0]-graph(u-eps)[0])/(2*eps)
                    if abs(fp)<1e-20:break
                    step=f/fp
                    if abs(step)>1:step/=abs(step)
                    u-=step
                    if abs(step)<1e-12:break
                f,g,A=graph(u); scale=1+abs(A[0])**3+abs(A[1])**3+abs(ec*A[0])
                if abs(u)<5 and abs(f)/scale<1e-10 and all(abs(u-v['u'])>1e-6 for v in roots):
                    eps=1e-5*(1+abs(u)); fp=(graph(u+eps)[0]-graph(u-eps)[0])/(2*eps)
                    roots.append({'u':u,'relative_residual':abs(f)/scale,'g':g,'f_derivative':fp,'A':A})
            except (OverflowError,ZeroDivisionError):pass
    roots.sort(key=lambda x:abs(x['u']))
    def pack(x):
        if isinstance(x,complex):return [x.real,x.imag]
        if isinstance(x,list):return [pack(v) for v in x]
        if isinstance(x,dict):return {k:pack(v) for k,v in x.items()}
        return x
    return pack({'status':'EXPLORATORY_NONCERTIFIED','L':L,'Q':Q,'a':a,'b':b,'ec':ec,'roots':roots})

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--L',type=int,default=40);p.add_argument('--Q',type=int,default=256);p.add_argument('--output',required=True)
    a=p.parse_args(); result=run(a.L,a.Q)
    with open(a.output,'w',encoding='utf-8') as f:json.dump(result,f,indent=2)
    print(json.dumps(result,indent=2))
