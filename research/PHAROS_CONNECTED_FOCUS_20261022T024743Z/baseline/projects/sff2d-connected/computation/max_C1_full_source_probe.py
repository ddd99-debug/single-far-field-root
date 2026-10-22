"""Bounded C1 discovery probe, not a continuum or interval certificate.

Question: do independent real Fourier controls on BOTH walls give a usable
correction for the flux-projected actual-inner-source trace, starting from
one specified nonsymmetric separated radial pair?  The full continuous
operators are discretized by logarithmic product integration. Every inner
change resolves the entire original-plane CFIE. Shape derivatives solve an
outgoing boundary-value problem, not a frozen-density approximation.

Run only through pharos compute. Outputs are discovery evidence. The script
does not certify density errors, continuum inverse bounds or Fourier tails.
"""
import json
import pathlib
import sys
import numpy as np
from scipy.linalg import lu_factor, lu_solve, svd
from scipy.special import hankel1, jv

OUT = pathlib.Path(__file__).with_suffix("")
OUT.mkdir(exist_ok=True)
M = 6
KIN = [(0, "c")] + [(m, z) for m in range(2, M+1) for z in ("c", "s")]
KOUT = [(0, "c")] + [(m, z) for m in range(1, M+1) for z in ("c", "s")]
NIN = len(KIN)
CIN = np.array([0., 0.])
COUT = np.array([.5, 0.])

def basis(t, keys, order=0):
    rows = []
    for m, z in keys:
        phase = 0. if z == "c" else -np.pi/2
        rows.append(m**order*np.cos(m*t+phase+order*np.pi/2)
                    if order else np.cos(m*t+phase))
    return np.array(rows).T

def geom(co, n, keys, center):
    t = 2*np.pi*np.arange(n)/n
    bs = basis(t, keys)
    r = bs@co
    rp = basis(t, keys, 1)@co
    rpp = basis(t, keys, 2)@co
    er = np.column_stack((np.cos(t), np.sin(t)))
    et = np.column_stack((-np.sin(t), np.cos(t)))
    x = center+r[:, None]*er
    xp = rp[:, None]*er+r[:, None]*et
    speed = np.sqrt(r*r+rp*rp)
    nu = np.column_stack((xp[:, 1], -xp[:, 0]))/speed[:, None]
    kappa = (r*r+2*rp*rp-r*rpp)/speed**3
    return dict(t=t, r=r, x=x, er=er, nu=nu, speed=speed,
                kappa=kappa, basis=bs)

def self_ops(g):
    n = len(g['t']); dt = 2*np.pi/n
    dif = g['x'][:, None, :]-g['x'][None, :, :]
    rad = np.sqrt(np.sum(dif*dif, axis=2))
    mask = ~np.eye(n, dtype=bool)
    safe = np.where(mask, rad, 1.)
    nx = np.einsum('ijk,ik->ij', dif, g['nu'])/safe
    ny = np.einsum('ijk,jk->ij', dif, g['nu'])/safe
    v = g['speed'][None, :]
    V = .25j*hankel1(0, safe)*v
    KP = -.25j*hankel1(1, safe)*nx*v
    KD = .25j*hankel1(1, safe)*ny*v
    V1 = -jv(0, safe)*v/(4*np.pi)
    KP1 = jv(1, safe)*nx*v/(4*np.pi)
    KD1 = -jv(1, safe)*ny*v/(4*np.pi)
    delta = g['t'][:, None]-g['t'][None, :]
    ell = np.log(np.where(mask, 4*np.sin(delta/2)**2, 1.))
    V2 = V-V1*ell; KP2 = KP-KP1*ell; KD2 = KD-KD1*ell
    np.fill_diagonal(V1, -g['speed']/(4*np.pi))
    np.fill_diagonal(KP1, 0.); np.fill_diagonal(KD1, 0.)
    np.fill_diagonal(V2, (.25j-(np.euler_gamma+np.log(g['speed']/2))/(2*np.pi))*g['speed'])
    np.fill_diagonal(KP2, -g['kappa']*g['speed']/(4*np.pi))
    np.fill_diagonal(KD2, -g['kappa']*g['speed']/(4*np.pi))
    rv = np.zeros(n)
    for m in range(1, n//2):
        rv -= 4*np.pi/n*np.cos(m*g['t'])/m
    rv -= 4*np.pi/n**2*np.cos((n//2)*g['t'])
    R = rv[(np.arange(n)[:, None]-np.arange(n)[None, :]) % n]
    return R*V1+dt*V2, R*KP1+dt*KP2, R*KD1+dt*KD2

def cross_ops(gi, go):
    dt = 2*np.pi/len(gi['t'])
    dif = go['x'][:, None, :]-gi['x'][None, :, :]
    rad = np.sqrt(np.sum(dif*dif, axis=2))
    e = dif/rad[:, :, None]
    w = gi['speed'][None, :]*dt
    S = .25j*hankel1(0, rad)*w
    GD = (-.25j*hankel1(1, rad)*w)[:, :, None]*e
    D = .25j*hankel1(1, rad)*np.einsum('ijk,jk->ij', e, gi['nu'])*w
    return S, GD, D

def evaluate(co, n, deriv=False):
    gi = geom(co[:NIN], n, KIN, CIN)
    go = geom(co[NIN:], n, KOUT, COUT)
    V, KP, KD = self_ops(gi)
    p = np.exp(1j*gi['x'][:, 0])
    rhs = (1j*gi['nu'][:, 0]-1j)*p
    aq = .5*np.eye(n)+KP-1j*V
    q = lu_solve(lu_factor(aq), rhs)
    S, GD, D = cross_ops(gi, go)
    po = np.exp(1j*go['x'][:, 0])
    phi = po-S@q
    grad = -np.einsum('ijk,j->ik', GD, q)
    grad[:, 0] += 1j*po
    bn = np.einsum('ij,ij->i', grad, go['nu'])*go['speed']
    result = dict(phi=phi, bn=bn, gi=gi, go=go, q=q,
                  flux=float(np.imag(np.vdot(phi, bn))*2*np.pi/n),
                  combined_res=float(np.max(np.abs(aq@q-rhs))),
                  single_res=float(np.max(np.abs(V@q-p))))
    if deriv:
        h = gi['basis']*np.sum(gi['er']*gi['nu'], axis=1)[:, None]
        mu = lu_solve(lu_factor(.5*np.eye(n)+KD-1j*V), -q[:, None]*h)
        ji = (D-1j*S)@mu
        jo = np.einsum('ij,ij->i', grad, go['er'])[:, None]*go['basis']
        result['jac'] = np.column_stack((ji, jo))
    return result

def pack(v):
    n = len(v)
    return np.concatenate((v.real, v.imag), axis=0)*np.sqrt(2*np.pi/n)

def project(v, e):
    if v.ndim == 1:
        return v-e*np.dot(e, v)
    return v-e[:, None]*(e@v)[None, :]

def seed():
    a = np.zeros(NIN); b = np.zeros(len(KOUT))
    a[0] = 2.; b[0] = 6.
    for keys, co, vals in [(KIN, a, {(2,'c'):.18,(3,'s'):.12,(5,'c'):.08}),
                           (KOUT, b, {(2,'s'):.24,(3,'c'):.18,(5,'s'):.10})]:
        for key, val in vals.items(): co[keys.index(key)] = val
    return np.r_[a,b]

def geometry_bound(co):
    # These triangle-inequality radii bounds hold at every angle, not only nodes.
    amin = co[0]-np.sum(np.abs(co[1:NIN]))
    amax = co[0]+np.sum(np.abs(co[1:NIN]))
    bmin = co[NIN]-np.sum(np.abs(co[NIN+1:]))
    return dict(inner_min=float(amin), inner_max=float(amax),
                outer_min=float(bmin), enclosing_gap=float(bmin-amax-.5))

def stats(co, ev, b0):
    n = len(ev['phi']); dt = 2*np.pi/n
    e = pack(1j*b0); e /= np.linalg.norm(e)
    f = pack(ev['phi']); pr = project(f, e)
    return dict(full_l2=float(np.linalg.norm(f)), projected_l2=float(np.linalg.norm(pr)),
                max_trace=float(np.max(np.abs(ev['phi']))),
                flux=ev['flux'], combined_res=ev['combined_res'], single_res=ev['single_res'],
                pairing_ratio=float(np.real(np.vdot(b0,ev['bn']))/np.vdot(b0,b0).real),
                normal_l2=float(np.linalg.norm(pack(ev['bn']))),
                geometry=geometry_bound(co))

def calibrate():
    co = np.zeros(NIN+len(KOUT));co[0]=2.;co[NIN]=6.
    gi=geom(co[:NIN],128,KIN,CIN)
    V,KP,KD=self_ops(gi)
    p=np.exp(1j*gi['x'][:,0])
    q=lu_solve(lu_factor(.5*np.eye(128)+KP-1j*V),(1j*gi['nu'][:,0]-1j)*p)
    modes=np.arange(-50,51); orders=np.abs(modes)
    qe=np.exp(1j*np.outer(gi['t'],modes))@(-2j*(1j**orders)/(2*np.pi*hankel1(orders,2)))
    f=np.cos(3*gi['t'])+1j*np.sin(2*gi['t'])
    mu=lu_solve(lu_factor(.5*np.eye(128)+KD-1j*V),f)
    go=geom(co[NIN:],128,KOUT,CIN)
    S,GD,D=cross_ops(gi,go)
    ve=(hankel1(3,6)/hankel1(3,2))*np.cos(3*gi['t'])+1j*(hankel1(2,6)/hankel1(2,2))*np.sin(2*gi['t'])
    return dict(disk_current_max_error=float(np.max(np.abs(q-qe))),
                outgoing_response_max_error=float(np.max(np.abs((D-1j*S)@mu-ve))))

def main():
    n=192
    co=seed(); base=evaluate(co,n,True); b0=base['bn'].copy()
    e=pack(1j*b0);e/=np.linalg.norm(e)
    weights=np.array([1+m*m for m,z in KIN+KOUT],float)
    trace=[dict(step=0,coefficients=co.tolist(),**stats(co,base,b0))]
    # A bounded eight-step diagnostic; no frequency or parameter scan.
    for it in range(8):
        ev=base if it==0 else evaluate(co,n,True)
        f=project(pack(ev['phi']),e)
        mat=project(pack(ev['jac']),e)/weights[None,:]
        u,s,vh=svd(mat,full_matrices=False)
        # Truncated only for the finite diagnostic solver, never for the PDE definition.
        threshold=1e-7*s[0]
        keep=s>threshold
        direction=-(vh[keep].T@((u[:,keep].T@f)/s[keep]))/weights
        # Uniform whole-angle radial displacement bound from the complete finite coefficients.
        ds=max(np.sum(np.abs(direction[:NIN])),np.sum(np.abs(direction[NIN:])))
        if ds>.35: direction*=.35/ds
        trials=[]; accepted=None
        for length in (1.,.5,.25,.125):
            cc=co+length*direction; gb=geometry_bound(cc)
            if gb['inner_min']<=.75 or gb['enclosing_gap']<=1.:
                trials.append(dict(length=length,geometry_rejected=True));continue
            ee=evaluate(cc,n,False);ss=stats(cc,ee,b0)
            trials.append(dict(length=length,**ss))
            if ss['pairing_ratio']>.5 and ss['projected_l2']<np.linalg.norm(f):
                accepted=(cc,ss);break
        record=dict(step=it+1,singular_values=s.tolist(),retained_rank=int(np.sum(keep)),
                    linear_unpaid_l2=float(np.linalg.norm(f-mat[:, :]*0)) if False else float(np.linalg.norm(f-u[:,keep]@(u[:,keep].T@f))),
                    trials=trials)
        if accepted is None:
            record['accepted']=False;trace.append(record);break
        co,ss=accepted;record.update(dict(accepted=True,coefficients=co.tolist(),**ss));trace.append(record)
    # Re-evaluate exactly the same seed and endpoint, with all operators rebuilt.
    refinement={}
    for nn in (192,384):
        bb=evaluate(seed(),nn,True); ee=evaluate(co,nn,True)
        refinement[str(nn)]={'seed':stats(seed(),bb,bb['bn']),'endpoint':stats(co,ee,bb['bn'])}
    # Whole-source central difference for one inner and one outer shape coordinate.
    ev=evaluate(seed(),192,True);deriv=[]
    for ix in (KIN.index((2,'c')),NIN+KOUT.index((3,'s'))):
        eps=1e-5;dc=np.zeros_like(co);dc[ix]=eps
        fd=(evaluate(seed()+dc,192)['phi']-evaluate(seed()-dc,192)['phi'])/(2*eps)
        deriv.append(dict(column=ix,relative_l2=float(np.linalg.norm(fd-ev['jac'][:,ix])/np.linalg.norm(fd))))
    payload=dict(status='DISCOVERY_ONLY_NOT_A_CONTINUOUS_CERTIFICATE',question=__doc__,
                 inner_keys=KIN,outer_keys=KOUT,inner_center=CIN.tolist(),outer_center=COUT.tolist(),
                 calibration=calibrate(),trace=trace,refinement=refinement,derivative_checks=deriv,
                 endpoint=co.tolist(),unpaid=['continuous source and quadrature error','complete analytic-width transfer inverse',
                 'all Fourier tail blocks','nonlinear inverse/correction radius','exact root'])
    (OUT/'result.json').write_text(json.dumps(payload,indent=2)+'\n')
    np.savez(OUT/'endpoint_arrays.npz',coefficients=co,phi=ee['phi'],q=ee['q'],bn=ee['bn'],jac=ee['jac'])
    print(json.dumps(dict(calibration=payload['calibration'],derivative_checks=deriv,
                         progress=[{k:v for k,v in row.items() if k in ('step','accepted','full_l2','projected_l2','pairing_ratio','geometry','linear_unpaid_l2')} for row in trace],
                         refinement=refinement,output=str(OUT)),indent=2))

if __name__=='__main__':main()
