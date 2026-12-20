from ring_poles import *
def sample(h,r,D,I,G,N=4,seed=((.3,.5),)):
    res=starts(h,r,D,seed)
    if not res:raise ValueError('lost solution')
    pts=[]
    for st in res:
        p,d,l,c=march(h,r,D,st,N)
        raw=np.concatenate([a for i,j,a in l if j>=2])
        costs=[physical_tail(p[:i],D,I,G,1.) for i in range(2,N+1)]
        pts.append((costs[-1],raw,st[0],p,d,costs))
    return min(pts,key=lambda row:row[0])
def rootpole(h,r,D,I,G):
    try:
        x=sample(h,r,D,I,G)
        def f(x0):return sample(x0,r,D,I,G,seed=(x[2],))[1]
        s=so.root(f,h,tol=5e-11)
        if s.x[0]>.1 and s.x[1]-s.x[0]>.1 and s.x[1]<60 and la.norm(s.fun)<1.e-10:
            return s.x,sample(s.x,r,D,I,G,seed=(x[2],))
    except (ValueError,la.LinAlgError):pass
