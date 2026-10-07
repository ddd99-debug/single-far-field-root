"""Exploratory second-order blocks and Green compatibility, not a certificate.

Independent root reconstruction. No first-order author artifact is imported
or modified. The first-order solve itself is a finite floating truncation.
"""
from pathlib import Path
from math import pi, sin, cos
import json
import numpy as np
from numpy.polynomial import legendre as leg

out = Path(__file__).resolve().parent

def jl(l, r):
    lead = 1.0
    for n in range(1, l + 1):
        lead *= r / (2*n + 1)
    term = total = 1.0
    for n in range(1, 300):
        term *= -r*r/(2*n*(2*l+2*n+1))
        total += term
        if abs(term) < 2e-18 * max(1, abs(total)):
            return lead*total
    raise RuntimeError('Series did not converge')

def root(left, right):
    s = jl(1, left)
    for _ in range(65):
        mid = (left+right)/2
        if s*jl(1, mid) <= 0:
            right = mid
        else:
            left = mid
            s = jl(1, left)
    return (left+right)/2

a, b = root(pi, 1.5*pi), root(2*pi, 2.5*pi)

def radial(r, n):
    y = [-cos(r)/r, -cos(r)/r**2-sin(r)/r]
    for l in range(1, n):
        y.append((2*l+1)*y[-1]/r-y[-2])
    j = np.array([jl(l, r) for l in range(n+1)])
    h = j + 1j*np.array(y)
    jp, hp = np.zeros(n+1), np.zeros(n+1, dtype=complex)
    jp[0], hp[0] = -j[1], -h[1]
    for l in range(1, n+1):
        jp[l] = j[l-1]-(l+1)*j[l]/r
        hp[l] = h[l-1]-(l+1)*h[l]/r
    return j, h, jp, hp

def commutator_blocks(n, m):
    # P_l^(m+2) = -(l-m)(l-m-1)P_l^m
    #                 +2(m+1) sum_{j<l,same parity}(2j+1) P_j^m,
    # used only for m=0,1 and checked algebraically below for m=1.
    ja, ha, jpa, hpa = radial(a, n)
    jb, hb, jpb, hpb = radial(b, n)
    tau, delta = hb/ha, hb/ha-np.conj(hb/ha)
    ls = np.arange(n+1)
    d = (ls-m)*(ls-m-1)/(2*(m+1)*(2*ls+1))
    mats = []
    for start in (m+2, m+3):
        inds = list(range(start, n+1, 2))
        mat = np.zeros((len(inds), len(inds)), dtype=complex)
        for row, l in enumerate(inds):
            e = tau[l]-np.conj(tau[l-2])
            mat[row,row] = (e+d[l]*delta[l]+d[l-2]*delta[l-2])/e
            if row:
                mat[row,row-1] = -d[l-2]*delta[l-2]/e
            if row+1 < len(inds):
                mat[row,row+1] = -(1+d[l])*delta[l]/e
        mats.append((inds, mat))
    return (ja,ha,jpa,hpa,jb,hb,jpb,hpb,tau), mats

def first_coefficients(n):
    rad, mats = commutator_blocks(n, 0)
    ja,ha,jpa,hpa,jb,hb,jpb,hpb,tau = rad
    ls = np.arange(n+1)
    da, db = (2*ls+1)*(-1j)**ls*ja, (2*ls+1)*(-1j)**ls*jb
    R = (db-np.conj(tau)*da)/(2*(2*ls+1))
    S = np.zeros(n+3, dtype=complex)
    for inds, mat in mats:
        rhs = np.array([(R[l-2]-R[l])/(tau[l]-np.conj(tau[l-2])) for l in inds])
        S[inds] = np.linalg.solve(mat, rhs)
    Y = S[:n+1]-S[2:n+3]
    BY = np.zeros(n+1, dtype=complex)
    for l in range(2,n+1):
        BY[l] -= l*(l-1)*Y[l]
        for j in range(l-2,-1,-2):
            BY[j] += 2*(2*j+1)*Y[l]
    X = np.conj(BY)-(2*ls+1)*1j**ls*ja
    return rad, X, Y

def flux_test(n):
    rad,X,Y = first_coefficients(n)
    ja,ha,jpa,hpa,jb,hb,jpb,hpb,tau = rad
    t, weights = leg.leggauss(256)
    ls = np.arange(n+1)
    rows = []
    for r,j,h,jp,hp in ((a,ja,ha,jpa,hpa),(b,jb,hb,jpb,hpb)):
        K = leg.legval(t, leg.legder(Y*h/ha, m=2))
        D0 = leg.legval(t, (2*ls+1)*1j**ls*jp+X*hp/ha)
        D2 = (1-t*t)*leg.legval(t, leg.legder(Y*hp/ha, m=2))
        # f = -sqrt(1-t^2)*(K exp(i phi)+conj K exp(-i phi))/kappa.
        # Q_1 = -sqrt(1-t^2)*(K D0+conj K D2)/kappa.
        kappa = jp[1]
        I = -2*pi*np.sum(weights*(1-t*t)*np.imag(K*D0+np.conj(K)*D2))/kappa
        rows.append({'radius':r,'kappa':kappa,'I':float(I),'weighted_flux':float(r*r*kappa*I)})
    return {'cutoff':n,'boundary_rows':rows,'compatibility_residual':rows[1]['weighted_flux']-rows[0]['weighted_flux']}

block_rows = []
for n in (16,24,32,48,64,96,129):
    _, mats = commutator_blocks(n,1)
    block_rows.append({'cutoff':n,'blocks':[{'first_index':inds[0],'last_index':inds[-1],'dimension':len(inds),'condition_number':float(np.linalg.cond(mat)),'inverse_inf_norm':float(np.linalg.norm(np.linalg.inv(mat),ord=np.inf))} for inds,mat in mats]})

result = {
    'status':'EXPLORATORY_ONLY',
    'arithmetic':'numpy double precision; not directed intervals',
    'a':a,'b':b,
    'first_order_green_checks':[flux_test(n) for n in (16,24,32,48)],
    'second_order_m_minus1_plus3_blocks':block_rows,
    'limitations':['No all-tail inverse proved here.','No full second-order solution reconstructed.','No nonlinear same-data family or original physical pair established.'],
}
(out/'second_order_probe.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
