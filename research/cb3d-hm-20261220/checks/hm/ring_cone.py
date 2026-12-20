from ring_axis import *
def low(a,b,rings,f,g,N=4096):
    E,D=data(a,b,rings,1,N,0.)
    t=np.array([f,g]);w,v,vv,z,zv=jet(t,rings)
    p=crossing(w,D[0][0],D[1][0,:,0])
    eq=p[1]-p[0]
    z0=D[0][0]+p[0]*D[1][0,:,0]
    e=v@z0;ee=vv@z0
    t1=1j+z@D[0][1];t2=z@D[1][1,:,0]
    J=np.column_stack([e.conj()*t2,e.conj()*t2*1j]).imag
    d=la.solve(J,-(e.conj()*t1).imag)
    q=d[0]+1j*d[1]
    z1=D[0][1]+q*D[1][1,:,0]
    tilt=(-(1j+z@z1)/e).real
    trace=((tilt**2-1)*ee+2*tilt*(zv@z1))/e
    return np.r_[eq.real,eq.imag,trace.imag],np.array([[p[0]],[q]]),tilt
def rootcone(a,b,rings,target=(1,3),init=(11.5,19.1)):
    def un(x):
        c=rings.copy()
        c[list(target)]=x[2:]
        return c
    def fun(x):
        return low(a,b,un(x),*x[:2])[0]
    t=so.root(fun,np.r_[init,rings[list(target)]],tol=1.e-10)
    x=t.x
    c=un(x)
    if min(np.diff(np.r_[a,c,b]))<.01 or la.norm(fun(x))>1e-6:return None
    p=low(a,b,c,*x[:2])
    E,D,I,G,L,costs=analyze(a,b,c)
    return c,x[:2],p[1],p[2],dual(0,0,p[1],D,I,G,[.1,.3,1,2,3,4,5,7,9,12])
