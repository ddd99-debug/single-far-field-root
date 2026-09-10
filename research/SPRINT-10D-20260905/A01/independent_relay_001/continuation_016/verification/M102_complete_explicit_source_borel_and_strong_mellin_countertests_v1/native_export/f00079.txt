"""Owned finite diagnostics; no certificate of infinite signed growth.
Reads no other lane and writes only stdout. Run with the permitted interpreter.
"""
from fractions import Fraction as F
import json, hashlib
from pathlib import Path
import decimal_backend as mp

def exact_telescopes():
    K=40
    q=lambda n:F(2,3)**(n+1)
    th=lambda n:F(3,5)**(n+1)
    ja=lambda n:F(n+1,n+3) if n<=24 else F(0)
    jb=lambda n:F(2*n+3,3*n+7) if n<=24 else F(0)
    kap=lambda n:F(n*(n-1),2*(2*n+1))
    s=lambda n:q(n+2)-q(n)
    aa=lambda n:jb(n)-q(n)*ja(n)
    ph=lambda n:(aa(n)+aa(n+2))/(2*s(n))
    uu=lambda n:-ph(n-2)-ph(n)
    ee=lambda n:q(n+2)*th(n+2)-q(n)*th(n)
    bb=lambda n:q(n)*th(n)*ja(n)+q(n+2)*th(n+2)*ja(n+2)
    ph1=lambda n:bb(n)/(2*s(n))+ph(n)*ee(n)/s(n)
    pp=lambda n:2*kap(n)*q(n)*th(n)/s(n)
    jj=lambda n:-2*(kap(n+2)+1)*q(n+2)*th(n+2)/s(n)
    ps=lambda n:ph1(n)+pp(n)*uu(n)-jj(n)*uu(n+2)
    vv=lambda n:-ps(n-2)-ps(n)
    hv=lambda fn,n:sum(((-1)**k*fn(n+2*k) for k in range(1,(K-n)//2+1)),F(0))
    checks=[]
    for n in range(4,20):
        assert hv(uu,n)==ph(n)
        assert hv(lambda l:q(l)*uu(l),n)==q(n)*ph(n)+aa(n)/2
        assert hv(vv,n)==ps(n)
        rhs=q(n)*ps(n)+q(n)*th(n)*(ja(n)/2+2*kap(n)*uu(n)-ph(n))
        assert hv(lambda l:q(l)*(vv(l)+th(l)*uu(l)),n)==rhs
        checks.append(n)
    return {'exact_rational_degrees':checks,'identities_per_degree':4,'status':'passed'}

def spherical_j(n,r):
    term=r**n/mp.fac2(2*n+1)
    val=term
    for k in range(10000):
        term *= -r*r/(2*(k+1)*(2*n+2*k+3))
        val += term
        if abs(term)<abs(val)*mp.eps/16:
            return val
    raise ArithmeticError('j series did not converge')

def actual_diagnostics():
    mp.mp.dps=180
    a=mp.findroot(lambda r:mp.sin(r)-r*mp.cos(r),(mp.mpf('4.4'),mp.mpf('4.6')))
    b=mp.findroot(lambda r:mp.sin(r)-r*mp.cos(r),(mp.mpf('7.6'),mp.mpf('7.9')))
    alpha=a/b; c=alpha**2; L=680
    yy={}; js={}; lam={}; sig={}
    for name,r in [('a',a),('b',b)]:
        y=[-mp.cos(r)/r,-mp.cos(r)/r**2-mp.sin(r)/r]
        for n in range(1,L+3):y.append((2*n+1)*y[-1]/r-y[-2])
        yy[name]=y
        js[name]=[spherical_j(n,r) for n in range(L+4)]
        lam[name]=[n/r-y[n+1]/y[n] for n in range(L+3)]
        sig[name]=[1/(r*r*y[n]**2) for n in range(L+4)]
    q=[yy['b'][n]/yy['a'][n] for n in range(L+4)]
    theta=[js['a'][n]/yy['a'][n]-js['b'][n]/yy['b'][n] for n in range(L+4)]
    kap=lambda n:mp.mpf(n*(n-1))/(2*(2*n+1))
    phi={}; phi1={}; pp={}; jj={}
    for n in range(128,L+1):
        ss=q[n+2]-q[n]
        nn=js['b'][n]-q[n]*js['a'][n]+js['b'][n+2]-q[n+2]*js['a'][n+2]
        ee=q[n+2]*theta[n+2]-q[n]*theta[n]
        bb=q[n]*theta[n]*js['a'][n]+q[n+2]*theta[n+2]*js['a'][n+2]
        phi[n]=nn/(2*ss);phi1[n]=bb/(2*ss)+nn*ee/(2*ss**2)
        pp[n]=2*kap(n)*q[n]*theta[n]/ss
        jj[n]=-2*(kap(n+2)+1)*q[n+2]*theta[n+2]/ss
    uu={n:-phi[n-2]-phi[n] for n in range(130,L-1)}
    psi={n:phi1[n]+pp[n]*uu[n]-jj[n]*uu[n+2] for n in range(130,L-3)}
    vv={n:-psi[n-2]-psi[n] for n in range(132,L-3)}
    u={};v={};tt={}
    end=L-4
    for name,r in [('a',a),('b',b)]:
        u[name]={n:yy[name][n]/yy['a'][n]*uu[n] for n in range(130,end+1)}
        v[name]={n:yy[name][n]/yy['a'][n]*(vv[n]+(js['a'][n]/yy['a'][n]-js[name][n]/yy[name][n])*uu[n]) for n in range(132,end+1)}
        tt[name]={}
        for n in range(132,430):
            tail=mp.fsum((-1)**k*((lam[name][n+2*k]-lam[name][n])*v[name][n+2*k]+(sig[name][n+2*k]+sig[name][n])*u[name][n+2*k]) for k in range(1,(end-n)//2+1))
            tt[name][n]=-2*n*(n-1)*sig[name][n]*u[name][n]-(2*n+1)*js[name][n]*sig[name][n]+2*(2*n+1)*tail
    def ang(seq,n,upper):
        weight=mp.mpf(1); terms=[]
        for k in range((upper-n)//2+1):
            if k:weight *= (n+mp.mpf('.5')+k-1)/k
            terms.append(weight*seq[n+2*k])
        return mp.fac2(2*n-1)/mp.factorial(n)*mp.fsum(terms)
    rows=[]
    target=2*(-1/mp.cos(b)+alpha**(-3)/mp.cos(a))/(1-c)
    for n in [140,180,240,320,380]:
        vbn=ang(v['b'],n+2,end)
        van=ang(v['a'],n+2,end)
        tb=ang(tt['b'],n,429);ta=ang(tt['a'],n,429)
        vpp=(n+2)*(n+1)*vbn
        w=(-2*vpp-a*a*tb/(b*(1-c)))/mp.cos(b)+a*alpha**n*ta/((1-c)*mp.cos(a))
        rows.append({'n':n,'n_W_over_Vpp':mp.nstr(n*w/vpp,40),'predicted_limit':mp.nstr(target,40),'normalized_h_ratio':mp.nstr(vpp*mp.factorial(n)*mp.fac2(2*n+1)**2/(mp.mpf(4)**(n+1)*(b**3/4)**n*mp.mpf(n)**5)/(a**4/(b**5*(1-c)**2)),35),'T_b_ratio':mp.nstr(tb/vpp,30),'T_a_ratio':mp.nstr(ta/((n+2)*(n+1)*van),30)})
    telescope=[]
    for n in [132,133,160]:
        hv=mp.fsum((-1)**k*v['b'][n+2*k] for k in range(1,(end-n)//2+1))
        rhs=q[n]*psi[n]+q[n]*theta[n]*(js['a'][n]/2+2*kap(n)*uu[n]-phi[n])
        telescope.append({'n':n,'relative_difference':mp.nstr((hv-rhs)/rhs,10)})
    yn=[]
    for n in [128,160,220]:
        r=b; nu=mp.mpf(n)+mp.mpf('.5'); term=mp.mpf(1); total=term
        for k in range(1,n//2):
            term *= (r*r/4)/(k*(nu-k));total +=term
        exact=-yy['b'][n]*r**(n+1)/mp.fac2(2*n-1)
        N=n//2; bound=2*(32/mp.mpf(n))**N/mp.factorial(N)
        yn.append({'n':n,'normalized_Y_minus_truncation':mp.nstr(exact-total,12),'rigorous_formula_bound':mp.nstr(bound,12),'note':'Floating difference may be below working precision; bound proved separately.'})
    return {'a':mp.nstr(a,60),'b':mp.nstr(b,60),'precision_decimal':mp.mp.dps,'max_radial_degree':end,'asymptotic_diagnostics':rows,'actual_radiation_telescopes':telescope,'integer_Y_checks':yn,'scope':'finite noninterval diagnostics, not infinite signed-growth evidence'}

if __name__=='__main__':
    print(json.dumps({'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'exact_algebra':exact_telescopes(),'actual':actual_diagnostics()},indent=2))
