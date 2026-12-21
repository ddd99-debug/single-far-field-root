"""Recompute an exploratory run. Save stdout as cost-run.jsonl.
No rigorous discretization or floating point error guarantee is intended.
"""
from pathlib import Path
import runpy
globals().update(runpy.run_path(str(Path(__file__).with_name("cost-probe.py"))))
def show(name,info):
    print(json.dumps([name,info],allow_nan=False,separators=(',',':')),flush=True)
def tangent(d,b):
    z=b-b.dot(d)*d/d.dot(d)
    D=np.vstack([d,b])
    G=la.norm(z)
    assert np.isclose(G,abs(np.linalg.det(D@D.T)/d.dot(d))**.5,rtol=1e-8)
    return G,z/G
show("environment",dict(numpy=np.__version__,scipy=scipy.__version__,python=sys.version.split()[0]))
for n in [20,24,28,32]:
    show('original',solve(n,.25,reg=3e-11))
e=np.eye(16)[0]
for n in [24,28,32]:
    def solver(t,**kw):
        return solve(n,.25,t,.32,3.2,.20,reg=3e-11,**kw)
    u=np.zeros(16)
    u[:3]=[-.712,-.125,-.125]
    r=solver(u,full=False)
    show('start',r)
    for k in range(3):
        if abs(r['real'][0])<2.e-8:break
        u[0]-=r['real'][0]/r['d_real'][0][0]
        r=solver(u)
        show('fit_j1',r)
    d=np.array(r['d_real'])
    G,v=tangent(d[0],d[2])
    G3,v3=tangent(d[0],d[4])
    ro=abs(r['real'][2])/G
    show('slope',dict(n=n,v=v.tolist(),G2=G,rho2=ro,
        G3=G3,rho3=abs(r['real'][4])/G3,normalized3=r['real'][4]*2/7,normalized_G3=G3*2/7))
    du=.07
    corr=[]
    f=[]
    for h in [-du,du]:
        x=u-h*v
        a=solver(x,der=False,full=False)
        show('trial',a)
        err=a['real'][0]
        y=x.copy()
        slope=d[0][0]
        for k in range(3):
            if abs(err)<2.e-8:break
            step=-err/slope
            y[0]+=step
            a=solver(y,der=False,full=(k==1 or k==2))
            show('recal',a)
            e2=a['real'][0]
            slope=(e2-err)/step
            err=e2
        rad=la.norm(y-u)
        assert rad<.09
        assert abs(u[0])+np.sqrt(2)/16+2*.09<1
        f.append(a['real'][2])
        corr.append(y[0]-x[0])
        show('check',dict(n=n,h=h,residual_old=err,corr=corr[-1],r=rad,orig=r['real'][2],
            new=f[-1],linear=r['real'][2]-h*G,remainder=f[-1]-r['real'][2]+h*G))
    show('curvature',dict(n=n,b_slope=(f[1]-f[0])/(2*du),b_curv=(sum(f)-2*r['real'][2])/du**2,
        recal_first=(corr[1]-corr[0])/(2*du),recal_second=sum(corr)/du**2))
