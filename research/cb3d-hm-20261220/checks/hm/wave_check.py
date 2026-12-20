from whole_wave import *
def batch(X,S,k,c,d=None):
    return np.concatenate([outgoing(X[l:l+400],S,k,c,None if d is None else d[l:l+400]) for l in range(0,len(X),400)])
def check(n,m,k,shrink,params=None,fit=1.5,reg=1.e-10,normal=0.,full=False):
    S,W,X,N,w,c,q,response,diag=solve(n,m,k,shrink,params,fit,reg,normal)
    Tc=grid(round(n*1.9),round(m*2),split=(-.85,-C,0,.75),offset=.09)
    XC,NC,wc=wall(Tc,params)
    r=batch(XC,S,k,c)
    qc=batch(XC,S,k,c,NC)
    xx=Tc[0]>-C
    Rx=batch(mirror(XC[xx]),S,k,c)
    y=np.sqrt(np.maximum(0,1.-np.sum(S[:,1:]**2,axis=1)))
    left=S[:,0]-collar(-y,S[:,2],params)
    right=collar(y,S[:,2],params)-S[:,0]
    P=visible(32,28)
    G=batch(P,S,k,c,np.tile([1.,0,0],(len(P),1)))
    t,phi,v=grid(32,24)
    y,z=coords(t,phi)
    D=np.column_stack([t,y,z])
    F=far(D,S,k)@c
    Fm=far(mirror(D),S,k)@c
    Ft=(far(np.array([[0.,0.,1.]]),S,k)@c)[0]
    opt=np.imag(Ft)-k*norm(F,v)**2/(4*np.pi)
    result=dict(n=n,m=m,k=k,shrink=shrink,normal=normal,diag=diag,sMargin=min(left.min(),right.min()),strength=la.norm(c),fresh=norm(r,wc),maxFresh=abs(r).max(),q=norm(qc,wc),R=norm(Rx,wc[xx]),L=norm(G.real),G=norm(G),F=norm(F,v),T=norm(F-Fm,v),opt=opt,optFrac=opt/abs(Ft))
    if full:return result,(S,W,X,N,w,c,q,response,diag),(Tc,XC,NC,wc,qc,xx,Rx,P,G,D,F,Fm,v)
    print(json.dumps(result),flush=True)
    return result
