from ring_disk import *
from scipy.spatial import cKDTree
def analyze(a,b,rings,M=40):
    E,D=data(a,b,rings,M)
    I,G,L=disk(E,D,a,b,rings,M)
    def costs(g):
        mi,x,m=opt(I+g*G)
        return (m@D[6] if np.all(mi>0) else -1.e6,mi,x,m)
    return E,D,I,G,L,costs
def jet(x,rings):
    R=np.hypot(x[...,None],rings)
    w=np.exp(1j*R)/R
    d=w*(1j-1/R)
    dd=d*(1j-1/R)+w/R**2
    F=d*x[...,None]/R
    FF=dd*(x[...,None]/R)**2+d*(rings/R)**2/R
    G=-d*rings/R
    GF=-(dd-d/R)*x[...,None]*rings/R**2
    return w,F,FF,G,GF
def crossing(z,A,B):
    return -(1+z@A)/(z@B)
def dual(R,theta,par,D,I,G,gammas):
    # minimum of each weighted combination with first two m fixed
    f=par
    out=[]
    for g in gammas:
        h=I+g*G; mi,x,m=opt(h)
        if np.any(mi[2:]<=0):continue
        diff=quad(h[:2],f)@D[6][:2]
        out.append((diff+m[2:]@D[6][2:],g))
    return max(out)
def pairs(rings,D,xmax=60.,step=.012,thresh=.08):
    s0=D[0][0];B=D[1][0,:,0]
    def x0(t):
        A=jet(np.asarray(t),rings)[0]
        return crossing(A,s0,B)
    ts=np.arange(0,xmax,step)
    z=x0(ts)
    # chord intersections, no proof of exhaustiveness
    a0=z[:-1]; d=np.diff(z)
    c=a0+.5*d
    tree=cKDTree(np.c_[c.real,c.imag])
    idx=tree.query_ball_point(np.c_[c.real,c.imag],np.maximum(abs(d)*3,.01))
    pairs=[]
    def err(t):
        v=x0(t)
        return [(v[1]-v[0]).real,(v[1]-v[0]).imag]
    def wedge(x,y):return (x.conjugate()*y).imag
    for i,row in enumerate(idx):
        j=np.array(row)
        j=j[j>i+2]
        if not len(j):continue
        den=wedge(d[i],d[j])
        good=np.nonzero(abs(den)>1.e-14)[0]
        den=den[good];j=j[good]
        p=wedge(a0[j]-a0[i],d[j])/den
        q=wedge(a0[j]-a0[i],d[i])/den
        use=np.where((p>=0)&(p<1)&(q>=0)&(q<1))[0]
        for u in use:
            sol=so.root(err,[step*(i+p[u]),step*(j[u]+q[u])],tol=2.e-11)
            t=sol.x
            if t[0]>0 and t[1]-t[0]>thresh and t[1]<xmax and np.linalg.norm(err(t))<1.e-7:
                pairs.append((t,x0(t)[0]))
    return pairs
def testpair(t,p,D,rings,I,G,gammas):
    w,v,vv,z,zv=jet(t,rings)
    z0=D[0][0]+p*D[1][0,:,0]
    e=v@z0; ee=vv@z0
    t1=1j+z@D[0][1]
    t2=z@D[1][1,:,0]
    J=np.column_stack([e.conj()*t2,e.conj()*t2*1j]).imag
    d=la.solve(J,-(e.conj()*t1).imag)
    q=d[0]+1j*d[1]
    z1=D[0][1]+q*D[1][1,:,0]
    tilt=(-(1j+z@z1)/e).real
    trace=((tilt**2-1)*ee+2*tilt*(zv@z1))/e
    val,g=dual(t,tilt,np.array([[p],[q]]),D,I,G,gammas)
    return [*t,p.real,p.imag,q.real,q.imag,*abs(e),*tilt,*trace.imag,val,g]
