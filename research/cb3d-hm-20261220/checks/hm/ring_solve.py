from ring_cone import *
def fast(rings,ends,N=1024):
    # kernel on low modes 0..1. Composite Gauss on angles: offsets near zero required
    z,w=cache[N]
    a,b=ends
    r=np.asarray(ends)[:,None,None]
    c=np.array(rings)[None,:,None]
    R=np.sqrt((r-c)**2+2*r*c*(1-z))
    U=np.exp(1j*R)/R
    Ur=U*(1j-1/R)*(r-c*z)/R
    T=np.stack((U,Ur),axis=1).reshape(4,len(rings),len(z))@(w[:,None]*np.c_[np.ones_like(z),z])
    H=T.transpose(2,0,1)
    P=np.array([jv(v,1,i) for v in ends for i in range(2)]).T
    d=np.linalg.solve(H[:,:,[0,1,3,4]],-np.stack((P,H[:,:,2]),axis=2))
    res=np.zeros((2,5,2),complex)
    res[:,[0,1,3,4],:]=d
    res[:,2,1]=1
    return res[:,:,0],res[:,:,1:2]
def nodes(p):
    y,w=sp.roots_legendre(p)
    bounds=np.array([0,.02,.1,.45,1.1,np.pi])
    xg=((bounds[:-1]+bounds[1:])[:,None]+np.diff(bounds)[:,None]*y)/2
    return np.cos(xg.ravel()),(np.diff(bounds)[:,None]*w/(2*np.pi)).ravel()
cache={1024:nodes(30),2048:nodes(64)}
def state(x):
    f,g,a,b,s,t=x[:6]
    return f,g,a,b,np.r_[a+s,x[6:9],b-t]
def cone(x,N=1024):
    f,g,a,b,rings=state(x)
    D=fast(rings,[a,b],N)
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
def solve9(h=.25,init=(),test=False):
    center=np.array([11.5,19.07,7.,13.,h,h,8.6,10.,11.4])
    if len(init):center=np.array(init)
    lo=[7.5,16.,5.6,12.3,.05,.05,8.15,9.45,10.65]
    hi=[14.,21.,7.4,14.9,.65,.65,9.35,10.55,11.55]
    def fun(x):
        g=cone(x)[0]
        return np.r_[g[:2]/25,g[2:]]
    opt=so.least_squares(fun,center,bounds=(lo,hi),gtol=1e-12,xtol=1e-12,ftol=1e-12,max_nfev=90)
    return opt.x,cone(opt.x,2048)
