"""One bounded, formula-driven C1 probe. Discovery only; no interval claims.

Tests the two real outer cos(1),cos(2) directions derived for the exact
complete-cluster source moment map. It does not replace the actual incident
plane by the cluster's three-mode regular field. The optional trial evaluation
below separately evaluates the actual fixed-plane disk field on that ONE
outer radial graph; it does not claim the missing spectral corrections.
"""
from pathlib import Path
import json
import mpmath as mp
import numpy as np
from scipy import special

mp.mp.dps = 65
def H(n, x):
    return mp.hankel1(n, x)
def phi(n, r, a):
    return mp.besselj(n, r)*mp.bessely(n, a)-mp.bessely(n, r)*mp.besselj(n, a)

a, b = mp.findroot(lambda x,y: (phi(0,y,x),phi(3,y,x)),
                   (mp.mpf('0.3'),mp.mpf('6.38')), tol=mp.mpf('1e-55'),maxsteps=30)
assert 0<a<1 and 6<b<7
def E(n):
    return H(n,b)/H(n,a)
def Delta(n):
    return mp.besselj(n,b)-E(n)*mp.besselj(n,a)
def q(n,r,c):
    return -2j*c/(mp.pi*r*H(n,r))

# The source basis has been normalized by complete interior moments so that
# the fixed target's orders 0,cos3,sin3 are (1,-2i,0).
qb0=q(0,b,1)
qb3=q(3,b,-2j)
d1=-qb0/Delta(1)
d2=-qb3/(2*Delta(1))
R=mp.matrix([[mp.re(d1),mp.re(d2)],[mp.im(d1),mp.im(d2)]])
B=mp.lu_solve(R,mp.matrix([0,2]))
B1,B2=B[0],B[1]
coupled={
    1:d1*B1+d2*B2,
    2:-(qb0*B2+qb3*B1/2)/Delta(2),
    4:-qb3*B1/(2*Delta(4)),
    5:-qb3*B2/(2*Delta(5)),
}
def val(z):
    return {'re':mp.nstr(mp.re(z),45),'im':mp.nstr(mp.im(z),45)}
result={
    'status':'DISCOVERY ONLY; not a physical root or continuum certificate',
    'a':mp.nstr(a,45),'b':mp.nstr(b,45),
    'resonance_residuals':[mp.nstr(phi(n,b,a),10) for n in (0,3)],
    'E0':val(E(0)),'E3':val(E(3)),
    'crossing_slope_difference':mp.nstr(b*(abs(E(0))**2-abs(E(3))**2)/a,45),
    'source_dipole_columns':[val(d1),val(d2)],
    'source_dipole_real_determinant':mp.nstr(mp.det(R),45),
    'symbolic_determinant_check':mp.nstr(mp.det(R)+abs(d1)**2*mp.re(H(0,b)/H(3,b)),15),
    'linear_two_control_step':[mp.nstr(B1,45),mp.nstr(B2,45)],
    'outer_min_radius_lower_bound':mp.nstr(b-abs(B1)-abs(B2),45),
    'separation_lower_bound':mp.nstr(b-abs(B1)-abs(B2)-a,45),
    'coupled_source_first_variations':{str(n):val(z) for n,z in coupled.items()},
    'remaining_source_linear_residuals':{str(n):val(2*(1j)**n-z) for n,z in coupled.items() if n!=1},
    'caveat':'The two controls solve only the first-order necessary dipole equation. Orders 2,4,5 and the entire remaining source, nonlinear spectral corrections and full actual trace remain required.'
}

# No parameter sweep: only the derived seed and its single linear prediction.
# These fields are the actual disk solution for p=exp(ix1), including all
# retained physical partial waves. The finite sums are diagnostics, not bounds.
af,bf,b1,b2=map(float,(a,b,B1,B2))
if bf-abs(b1)-abs(b2)>af+0.1:
    records=[]
    for nmax,ntheta in [(48,512),(72,1024)]:
        th=np.arange(ntheta)*2*np.pi/ntheta
        rec={'nmax':nmax,'ntheta':ntheta}
        for name,rad in [('seed',np.full(ntheta,bf)),('derived_trial',bf+b1*np.cos(th)+b2*np.cos(2*th))]:
            U=np.exp(1j*rad*np.cos(th))
            for n in range(nmax+1):
                amp=-(1j)**n*special.jv(n,af)/special.hankel1(n,af)
                U+=amp*special.hankel1(n,rad)*(1 if n==0 else 2*np.cos(n*th))
            rec[name]={'trace_L2_dtheta':float(np.sqrt(2*np.pi*np.mean(abs(U)**2))),
                       'trace_max_sample':float(max(abs(U)))}
        records.append(rec)
    result['actual_fixed_plane_trace_diagnostic']=records
else:
    result['actual_fixed_plane_trace_diagnostic']='not evaluated: derived radial trial fails geometry safeguard'

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
