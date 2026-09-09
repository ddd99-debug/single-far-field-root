"""Exploratory actual highest-channel recursion; finite truncations are NOT proofs.
Only stdlib and installed python-flint. Native seed certificate is not rerun.
"""
import argparse, cmath, json, math, time
from flint import arb, acb, acb_mat, ctx

def gaussian(q):
    xs=[]; ws=[]
    for i in range(q):
        x=math.cos(math.pi*(i+.75)/(q+.5))
        for _ in range(20):
            p0,p1=1.,x
            for l in range(2,q+1): p0,p1=p1,((2*l-1)*x*p1-(l-1)*p0)/l
            dp=q*(x*p1-p0)/(x*x-1)
            dx=p1/dp; x-=dx
            if abs(dx)<2e-16: break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs,ws

def root(lo,hi):
    lo,hi=arb(lo),arb(hi)
    for _ in range(90):
        mid=(lo+hi)/2
        if float((lo.sin()-lo*lo.cos())*(mid.sin()-mid*mid.cos()))>0: lo=mid
        else: hi=mid
    return (lo+hi)/2

def c(z): return complex(float(z.real),float(z.imag))

def radial(r,L):
    scale=(arb.pi()/(2*r)).sqrt()
    js=[scale*r.bessel_j(arb(l)+arb('0.5')) for l in range(L+1)]
    ys=[scale*r.bessel_y(arb(l)+arb('0.5')) for l in range(L+1)]
    return js,ys,[acb(j,y) for j,y in zip(js,ys)]

def norm_legendre(m,L,xs):
    C=math.sqrt((2*m+1)/(4*math.pi)*math.exp(math.lgamma(2*m+1)-2*m*math.log(2)-2*math.lgamma(m+1)))
    rows=[[(-1)**m*C*(1-x*x)**(m/2) for x in xs]]
    if L==m:return rows
    rows.append([math.sqrt(2*m+3)*x*v for x,v in zip(xs,rows[0])])
    for l in range(m+2,L+1):
        aa=math.sqrt((4*l*l-1)/(l*l-m*m))
        bb=math.sqrt((2*l+1)*((l-1)**2-m*m)/((2*l-3)*(l*l-m*m)))
        rows.append([aa*x*p-bb*q for x,p,q in zip(xs,rows[-1],rows[-2])])
    return rows

def taylor_ode(r,l,v0,v1,N):
    # (r+x)^2 v''+2(r+x)v'+((r+x)^2-l(l+1))v=0.
    out=[v0]
    if N==0:return out
    out.append(v1)
    for p in range(N-1):
        val=2*r*(p+1)**2*out[p+1]+(p*(p+1)+r*r-l*(l+1))*out[p]
        if p>=1:val+=2*r*out[p-1]
        if p>=2:val+=out[p-2]
        out.append(-val/(r*r*(p+2)*(p+1)))
    return out

def run(N,L,Q,seedL):
    ctx.prec=192
    start=time.time(); ar=root('4.493','4.494'); br=root('7.725','7.726')
    a,b=float(ar),float(br); A=radial(ar,L); B=radial(br,L)
    ja,ya,ha=A; jb,yb,hb=B
    ka=float(ja[0]-2*ja[1]/ar); kb=float(jb[0]-2*jb[1]/br)
    tau=c(hb[1]/ha[1]).real
    tr=[hb[l]/ha[l] for l in range(L+1)]
    dd=[v-v.conjugate() for v in tr]
    rr=[acb((-1j)**l)*(jb[l]-tr[l].conjugate()*ja[l])/2 for l in range(L+1)]
    ds=lambda j: arb(j*(j-1))/arb(2*(2*j+1))
    S=[acb(0) for _ in range(L+3)]
    for parity in (0,1):
        inds=list(range(2+parity,seedL+1,2)); M=acb_mat(len(inds),len(inds)); rhs=acb_mat(len(inds),1)
        for ii,j in enumerate(inds):
            e=tr[j]-tr[j-2].conjugate(); low=ds(j-2)*dd[j-2]/e; up=(1+ds(j))*dd[j]/e
            M[ii,ii]=1+ds(j)*dd[j]/e+low
            if ii: M[ii,ii-1]=-low
            if ii+1<len(inds):M[ii,ii+1]=-up
            rhs[ii,0]=(rr[j-2]-rr[j])/e
        sol=M.solve(rhs)
        for ii,j in enumerate(inds):S[j]=sol[ii,0]
    Y=[acb(0),acb(0)]+[S[l]-S[l+2] for l in range(2,L+1)]
    X=[]
    for j in range(L+1):
        by=-j*(j-1)*Y[j]+2*(2*j+1)*sum(Y[j+2::2],acb(0))
        X.append(by.conjugate()-(2*j+1)*acb(1j**j)*ja[j])
    xs,weights=gaussian(Q); ss=[math.sqrt(1-x*x) for x in xs]
    q0=norm_legendre(0,L,xs); q2=norm_legendre(2,L,xs)
    # Whole latitude amplitudes K_R and Wp'_m=0 for the exact quadratic control.
    Ks=[]; W0ps=[]
    for r,js,ys,hs,k in ((a,ja,ya,ha,ka),(b,jb,yb,hb,kb)):
        K=[0j]*Q; W0p=[1j*x*cmath.exp(1j*r*x) for x in xs]
        for l in range(L+1):
            hp=hs[l-1]-(l+1)*hs[l]/r if l else -hs[1]
            xcoef=c(X[l]*hp/ha[l])/math.sqrt((2*l+1)/(4*math.pi))
            for q in range(Q):W0p[q]+=xcoef*q0[l][q]
            if l>=2:
                norm=math.sqrt((2*l+1)/(4*math.pi)*math.exp(math.lgamma(l-1)-math.lgamma(l+3)))
                ycoef=c(Y[l]*hs[l]/ha[l])/norm
                for q in range(Q):K[q]+=ycoef*q2[l-2][q]/(1-xs[q]*xs[q])
        Ks.append(K);W0ps.append(W0p)
    delta=.75*sum(weights[q]*(1-xs[q]**2)*(-Ks[1][q].conjugate()*W0ps[1][q]/kb+tau*Ks[0][q].conjugate()*W0ps[0][q]/ka) for q in range(Q))
    ec=5*delta.conjugate()/(4*tau*ka)
    # B_R(w)=b1 w+b2 w^2+b3 w^3, including fixed quadratic correction.
    bcs=[]
    for Ri,r,k in ((0,a,ka),(1,b,kb)):
        c1=[-s*K/k for s,K in zip(ss,Ks[Ri])]
        c2=[(ec*s*s if Ri==0 else 0)+v*v/r for s,v in zip(ss,c1)]
        c3=[2*x*y/r-((8/r**2-1)/6)*x**3 for x,y in zip(c1,c2)]
        bcs.append([c1,c2,c3])
    powers=[]
    for Ri in range(2):
        pp=[[[0j]*Q for k in range(N+1)] for p in range(N+1)]
        pp[0][0]=[1+0j]*Q
        for p in range(1,N+1):
            for k in range(p,min(3*p,N)+1):
                pp[p][k]=[sum(pp[p-1][k-j][q]*bcs[Ri][j-1][q] for j in range(1,4) if k>=j) for q in range(Q)]
        powers.append(pp)
    # Cardinal radial factors j_l(R)/j_l(b), y_l(R)/y_l(a), with Taylor derivatives.
    rad=[]
    for Ri,r,js,ys in ((0,a,ja,ya),(1,b,jb,yb)):
        data=[]
        for l in range(L+1):
            jp=js[l-1]-(l+1)*js[l]/r if l else -js[1]
            yp=ys[l-1]-(l+1)*ys[l]/r if l else -ys[1]
            data.append((taylor_ode(r,l,float(js[l]/jb[l]),float(jp/jb[l]),N),taylor_ode(r,l,float(ys[l]/ya[l]),float(yp/ya[l]),N)))
        rad.append(data)
    T=[[],[]]
    for Ri,r,k in ((0,a,ka),(1,b,kb)):
        vals=taylor_ode(r,1,0.,k,N)
        T[Ri].append([[v*s for s in ss] for v in vals])
    records=[]
    E=[1]
    for l in range(1,L+1):E.append(E[-1]*(2*l+1))
    for n in range(1,N+1):
        m=n+1; basis=norm_legendre(m,L,xs); Fs=[]
        for Ri in range(2):
            field=[0j]*Q
            for j in range(n):
                for p in range(1,n-j+1):
                    if p>len(T[Ri][j])-1:continue
                    prod=powers[Ri][p][n-j]
                    for q in range(Q):field[q]-=T[Ri][j][p][q]*prod[q]
            Fs.append([2*math.pi*sum(weights[q]*field[q]*basis[l-m][q] for q in range(Q)) for l in range(m,L+1)])
        aa=[]; bb=[]; alphan=[]; incn=[]; dn=[]
        for idx,l in enumerate(range(m,L+1)):
            jaa=float(ja[l]/jb[l]); ybb=float(yb[l]/ya[l]); den=1-jaa*ybb
            aval=(Fs[1][idx]-ybb*Fs[0][idx])/den; bval=(Fs[0][idx]-jaa*Fs[1][idx])/den
            aa.append(aval);bb.append(bval)
            an=aval/float(jb[l]*E[l]); dout=-1j*bval/float(ya[l]*E[l])
            alphan.append(an);dn.append(dout);incn.append(an-dout)
        for Ri in range(2):
            rows=[]
            for p in range(N-n+1):
                coefs=[aa[l-m]*rad[Ri][l][0][p]+bb[l-m]*rad[Ri][l][1][p] for l in range(m,L+1)]
                rows.append([sum(coefs[idx]*basis[idx][q] for idx in range(len(coefs))) for q in range(Q)])
            T[Ri].append(rows)
        selected=[0,min(4,L-m),min(10,L-m),min(20,L-m)]
        rec={'n':n,'m':m,'alpha_min_degree':[alphan[0].real,alphan[0].imag], 'incident_min_degree':[incn[0].real,incn[0].imag], 'outgoing_min_degree':[dn[0].real,dn[0].imag], 'root_alpha_min_degree':abs(alphan[0])**(1/n), 'root_incident_min_degree':abs(incn[0])**(1/n), 'max_alpha_degree':m+max(range(len(alphan)),key=lambda i:abs(alphan[i])), 'max_root_alpha':max(map(abs,alphan))**(1/n), 'tail_boundary_ratio':max(abs(Fs[0][-1]),abs(Fs[1][-1]))/max(1e-300,max(map(abs,Fs[0]+Fs[1]))),'selected':[{'l':m+i,'alpha_norm':[alphan[i].real,alphan[i].imag],'incident_norm':[incn[i].real,incn[i].imag]} for i in selected]}
        records.append(rec)
        print(json.dumps({k:v for k,v in rec.items() if k!='selected'}),flush=True)
    return {'status':'EXPLORATORY_FINITE_TRUNCATION_NOT_CERTIFIED','N':N,'L':L,'Q':Q,'seedL':seedL,'arithmetic':'flint 192-bit seed and radial values; Python binary64 quadrature, projection and recurrence','a':a,'b':b,'quadratic_delta_minus':[delta.real,delta.imag],'quadratic_highest_control':[ec.real,ec.imag],'seconds':time.time()-start,'records':records}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--N',type=int,default=12);p.add_argument('--L',type=int,default=96);p.add_argument('--Q',type=int,default=256);p.add_argument('--seedL',type=int,default=48);p.add_argument('--output',required=True);v=p.parse_args()
    result=run(v.N,v.L,v.Q,v.seedL)
    with open(v.output,'x',encoding='utf8') as f:json.dump(result,f,indent=2)
