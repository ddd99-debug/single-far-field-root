from two_ball import *
a1=a2=3.;gap=2.7105643391094123;mu=.7894904058178377
rows=[]
for N in [12,16,22,28,36,48,64]:
    rr=root(a1,a2,gap,mu,0,N)
    if rr:gap,mu=rr[0:2]
    ob=TwoBall(a1,a2,gap,N)
    probes=np.cos(np.linspace(0,np.pi,1031))
    residual=[float(abs(ob.field(i,probes)).max()) for i in [0,1]]
    q=ob.q(0,mu)
    alt=TwoBall(a1,a2,gap,N,M=4*N+31)
    row={'N':N,'gap':gap,'mu':mu,'q_abs':float(abs(q)),'boundary_residual':residual,'quadrature_q_difference':float(abs(alt.q(0,mu)-q)),'jacobian_determinant':rr[3] if rr else None}
    rows.append(row);print('CONVERGENCE',row,flush=True)
(ROOT/'convergence.json').write_text(json.dumps(rows,indent=2))
ob=TwoBall(3,3,gap,48,M=181)
for m in [-.8,.2,mu,.95]:
 q=ob.q(0,m)
 for eps in [1e-3,3e-4,1e-4,3e-5]:
    us=np.array([ob.field(0,m,radius=3+j*eps) for j in range(5)])
    fd=np.dot([-25,48,-36,16,-3],us)/(12*eps)
    print('NORMAL_FD',m,eps,'error',float(abs(fd-q)),'q',q,flush=True)
N=32;P,_=leg(np.array([-1.,-.2,.5,.9]),N);h,_=hankel(3,N)
qs=-1j/9*np.sum((2*np.arange(N+1)+1)*1j**np.arange(N+1)/h*P,axis=-1)
for g in [40,80,160,320,640]:
    ob=TwoBall(3,3,g,N)
    err=float(abs(ob.q(0,np.array([-1.,-.2,.5,.9]))-qs).max())
    print('FAR_SEPARATION',g,'distance',6+g,'error',err,'error_times_distance',err*(6+g),flush=True)
