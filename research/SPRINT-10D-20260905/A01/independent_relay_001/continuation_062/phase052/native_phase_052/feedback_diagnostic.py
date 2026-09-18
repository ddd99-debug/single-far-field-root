"""Evaluate full composed old-wall H1 residual numerically, not a certificate.
Compare useful pointwise feedback budgets with conservative analytic geometry.
"""
from response_search import *
name=sys.argv[1] if len(sys.argv)>1 else 'repair_b'
d=json.loads((ROOT/(name+'.json')).read_text());x=d['x'];L=d['L']
m=Model(L,64,161,65,256,.8,1e-17);sources,c,ir,qd,cs=m.response(x)
def legd(mu):
    p=leg(mu,L);dp=[0.,1.]
    for l in range(1,L):dp.append(((2*l+1)*(p[l]+mu*dp[l])-l*dp[l-1])/(l+1))
    return p,dp
def trace(theta):
    mu=math.cos(theta);sn=math.sin(theta);p,dp=legd(mu);r=m.radii(x,mu)[0]
    rt=-r*sn*sum(x[j]*dp[j] for j in range(L+1));rho=r*sn;z=r*mu;rp=rt*sn+r*mu;zp=rt*mu-r*sn
    v=cmath.exp(1j*z);vt=1j*zp*v
    for (rh,zz),coef in zip(sources,c):
        vv=0j;vv_t=0j;aa=rho*rho+rh*rh+(z-zz)**2
        for cp in m.cos:
            s=math.sqrt(aa-2*rho*rh*cp);ex=cmath.exp(1j*s)
            sp=((rho-rh*cp)*rp+(z-zz)*zp)/s
            vv+=ex/s;vv_t+=ex*(1j*s-1)/(s*s)*sp
        v+=coef*vv/m.nphi;vt+=coef*vv_t/m.nphi
    return v,vt,r,rt
rows=[]
for n in [128,256,512]:
    q2=g2=area=0.;amin=1e99;rmax=0.;gmax=0.;tmax=0.
    for j in range(n):
        theta=PI*(j+.5)/n;v,vt,r,rt=trace(theta);metric=math.sqrt(r*r+rt*rt);ds=2*PI*r*math.sin(theta)*metric*PI/n
        q2+=ds*abs(v)**2;g2+=ds*abs(vt)**2/(r*r+rt*rt);area+=ds;amin=min(amin,r*r/metric);rmax=max(rmax,r);gmax=max(gmax,abs(v));tmax=max(tmax,abs(vt))
    rows.append({'nodes':n,'q_L2_sampled':math.sqrt(q2),'G1_sampled':math.sqrt(g2),'area_sampled':area,'a_min_sampled':amin,'Rmax_sampled':rmax,'trace_max_sampled':gmax,'theta_derivative_max_sampled':tmax})
    print(json.dumps(rows[-1]),flush=True)
points=[]
for mu in [-1,-.875,-.75,-.5,0,.5,1]:
    a,b=m.radii(x,mu);v=m.values(x,[mu],1)[0];rr=rows[-1];delta=b-rr['Rmax_sampled']
    if delta>0:
        C1=2*rr['Rmax_sampled']/rr['a_min_sampled']+math.sqrt(rr['Rmax_sampled']/rr['a_min_sampled']);C0=2*(1+rr['Rmax_sampled'])/rr['a_min_sampled']
        B=math.sqrt(rr['area_sampled'])/(4*PI)*((C1*rr['G1_sampled']+C0*rr['q_L2_sampled'])/delta+(1/delta+1/delta**2)*rr['q_L2_sampled'])
    else:B=None
    points.append({'mu':mu,'r':b,'abs_trial_trace':abs(v),'separation_from_sampled_enclosing_ball':delta,'nonrigorous_feedback_budget':B})
out={'geometry_source':name+'.json','actual_ns':m.ns,'nphi':m.nphi,'reg':m.reg,'rows':rows,'points':points,'status':'ALL values are floating quadrature diagnostics, NOT certified complete norms or bounds'}
(ROOT/(name+'_feedback.json')).write_text(json.dumps(out,indent=2));print(json.dumps(points),flush=True)
