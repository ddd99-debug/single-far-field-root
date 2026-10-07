"""Exploratory second-order m=1 countertest; Decimal rounding is NOT certification.

All inputs and outputs stay inside the isolated continuation lane.  Uses only
the already installed interpreter and standard library.  The source g is
computed from the conditional exact first-order wall identity u=conjugate(v).
Increasing N tests finite-source stability; it does not prove an infinite tail.
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import importlib.util
import json
from fractions import Fraction as Q

BASE = Path(__file__).resolve().parents[3]
SPEC = importlib.util.spec_from_file_location('normalized', Path(__file__).with_name('normalized_diagnostics.py'))
ND = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ND)
AR, D, C = ND.AR, ND.D, ND.C


def tridiagonal_first_order(nmax):
    a,b,ja,ha,q,dd,pp,tt,ff = ND.coefficients(nmax)
    xx = [C() for _ in range(nmax+1)]
    for parity in (0,1):
        inds = list(range(2+parity,nmax+1,2))
        piv, upper, rhs = [], [], []
        for j,n in enumerate(inds):
            diag = C(1)-tt[n-2]+pp[n]
            value = ff[n-2]-ff[n]
            if j:
                factor = -pp[n-2]/piv[-1]
                diag -= factor*upper[-1]
                value -= factor*rhs[-1]
            piv.append(diag)
            upper.append(tt[n])
            rhs.append(value)
        sol = [C() for _ in inds]
        for j in range(len(inds)-1,-1,-1):
            sol[j] = (rhs[j]-(upper[j]*sol[j+1] if j+1<len(inds) else C()))/piv[j]
            xx[inds[j]] = sol[j]
    ee = [xx[n]/ha[n] for n in range(nmax+1)]
    cc = []
    for j in range(nmax+1):
        tail = sum((xx[l] for l in range(j+2,nmax+1,2)),C())
        cb = (-j*(j-1)*xx[j]+2*(2*j+1)*tail-AR.phase_coefficient(j,True)*ja[j])/ha[j].conj()
        cc.append(cb.conj())
    return a,b,ee,cc,xx


def legendre_polynomials(nmax):
    ps = [[Q(1)],[Q(0),Q(1)]]
    for l in range(1,nmax):
        nxt = [Q(0)]*(l+2)
        for j,v in enumerate(ps[l]): nxt[j+1] += Q(2*l+1,l+1)*v
        for j,v in enumerate(ps[l-1]): nxt[j] -= Q(l,l+1)*v
        ps.append(nxt)
    return [[D(v.numerator)/D(v.denominator) for v in p] for p in ps]


def add(p,q):
    out = list(p)+[D(0)]*max(0,len(q)-len(p))
    for j,v in enumerate(q): out[j] += v
    return out


def sub(p,q):
    return add(p,[-v for v in q])


def mul(p,q):
    out = [D(0)]*(len(p)+len(q)-1)
    for j,v in enumerate(p):
        if v:
            for l,w in enumerate(q):
                if w: out[j+l] += v*w
    return out


def oneminust2(p):
    return sub(p,[D(0),D(0)]+p)


def complex_angular(coeffs,ps,derivative=0):
    out_r, out_i = [D(0)]*len(ps), [D(0)]*len(ps)
    for l,c in enumerate(coeffs):
        for j in range(derivative,len(ps[l])):
            weight = ps[l][j]
            for s in range(derivative): weight *= j-s
            out_r[j-derivative] += c.r*weight
            out_i[j-derivative] += c.i*weight
    while len(out_r)>1 and not out_r[-1] and not out_i[-1]:
        out_r.pop(); out_i.pop()
    return out_r,out_i


def to_legendre(poly,ps):
    remainder = list(poly)
    coeffs = [D(0)]*len(poly)
    for l in range(len(poly)-1,-1,-1):
        value = remainder[l]/ps[l][l]
        coeffs[l] = value
        if value:
            for j,w in enumerate(ps[l]): remainder[j] -= value*w
    return coeffs


def quadratic_wall(r,ee,cc,ps):
    nmax = len(ee)-1
    jj,yy,hh = AR.bessel(r,nmax+1)
    jj[1] = D(0)
    hh[1] = C(0,yy[1])
    dj = [-jj[1]]+[jj[l-1]-D(l+1)/r*jj[l] for l in range(1,nmax+1)]
    dh = [hh[0]*(C(0,1)-C(1)/r)]+[hh[l-1]-D(l+1)/r*hh[l] for l in range(1,nmax+1)]
    vcoef = [ee[l]*hh[l] for l in range(nmax+1)]
    ucoef = [AR.phase_coefficient(l)*jj[l]+cc[l]*hh[l] for l in range(nmax+1)]
    ducoef = [AR.phase_coefficient(l)*dj[l]+cc[l]*dh[l] for l in range(nmax+1)]
    dvcoef = [ee[l]*dh[l] for l in range(nmax+1)]
    # v=(1-t^2)vbase, V=(1-t^2)Vbase.
    vr,vi = complex_angular(vcoef,ps,2)
    dvr,dvi = complex_angular(dvcoef,ps,2)
    dur,dui = complex_angular(ducoef,ps,0)
    # J=Im(v U + conjugate(v) V)=(1-t^2) K.
    kval = add(add(mul(vr,dui),mul(vi,dur)),oneminust2(sub(mul(vr,dvi),mul(vi,dvr))))
    current = oneminust2(kval)
    current_derivative = [D(j)*current[j] for j in range(1,len(current))]
    leg = to_legendre(current_derivative,ps)
    aprime = jj[0]  # j1'=j0 at a j1 root, equal to cos(r).
    g = [D(0)]+[-2*leg[l]/(aprime*D(l*(l+1))) for l in range(1,len(leg))]
    # Reconstruct full finite wall mismatch directly in Legendre basis.
    mismatch=[]
    for l in range(nmax+1):
        expected = -l*(l-1)*vcoef[l]+2*(2*l+1)*sum((vcoef[m] for m in range(l+2,nmax+1,2)),C())
        mismatch.append((expected-ucoef[l].conj()).norm())
    return g,aprime,max(mismatch),jj,yy,hh


def run(nmax,degree_max):
    a,b,ee,cc,xx = tridiagonal_first_order(nmax)
    ps=legendre_polynomials(2*nmax+3)
    ga,Aa,ra,ja,ya,ha = quadratic_wall(a,ee,cc,ps)
    gb,Ab,rb,jb,yb,hb = quadratic_wall(b,ee,cc,ps)
    # Bessel arrays to the desired quadratic output degree.
    ja,ya,ha=AR.bessel(a,degree_max)
    jb,yb,hb=AR.bessel(b,degree_max)
    rows=[]
    for l in range(2,min(degree_max+1,len(ga),len(gb))):
        determinant=ya[l]*jb[l]-yb[l]*ja[l]
        cr=(ga[l]*jb[l]-gb[l]*ja[l])/determinant
        ci=(ya[l]*gb[l]-yb[l]*ga[l])/determinant
        coef=C(cr,ci)
        trace=coef*ha[l]
        rows.append({'l':l,'g_inner':format(ga[l],'.70E'),'g_outer':format(gb[l],'.70E'),
                     'outgoing_coefficient':coef.output(),'inner_outgoing_trace':trace.output(),
                     'abs_inner_trace':format(trace.norm(),'.45E'),
                     'log10_abs_inner_trace':format(trace.norm().log10(),'.20f') if trace.norm() else '-Infinity'})
    return {'N_first_order':nmax,'degree_max':degree_max,'precision_decimal_digits':AR.getcontext().prec,
            'status':'EXPLORATORY_DECIMAL_NOT_CERTIFIED_NUMERIC',
            'linear_e2':ee[2].output(),'finite_wall_mismatch_inner':str(ra),'finite_wall_mismatch_outer':str(rb),
            'l1_flux_compatibility_residual':str(b*b*Ab*gb[1]-a*a*Aa*ga[1]),
            'l1_required_real_coefficient_inner':str(-a*a*Aa*ga[1]),
            'l1_required_real_coefficient_outer':str(-b*b*Ab*gb[1]),'rows':rows}


if __name__=='__main__':
    ns=[int(s) for s in sys.argv[1].split(',')] if len(sys.argv)>1 else [40,60,80]
    degree_max=int(sys.argv[2]) if len(sys.argv)>2 else 60
    reports=[]
    for n in ns:
        report=run(n,degree_max)
        reports.append(report)
        print(json.dumps({'N':n,'linear_e2':report['linear_e2'],
             'wall_mismatch':report['finite_wall_mismatch_outer'],
             'l1_flux_residual':report['l1_flux_compatibility_residual'],
             'selected':[{k:v for k,v in r.items() if k in ('l','log10_abs_inner_trace','inner_outgoing_trace')}
                         for r in report['rows'] if r['l'] in (2,3,4,5,8,10,12,16,20,24,30,40,50,60,80,100)]}),flush=True)
    destination=BASE/'logs/relay001/continuation_016_all_mode/second_order_diagnostics.json'
    destination.write_text(json.dumps({'formula':'g_r=2 Im(partial_r(u v))/(j1prime(r) sqrt(1-t^2)); at both walls u=conjugate(v).',
        'method':'Finite first-order tridiagonal solve; exact Fraction Legendre basis converted to 480-digit Decimal; polynomial convolution; integration by parts; per-degree outgoing m1 two-wall solve.',
        'limitations':['Rounding, no intervals.','No infinite quadratic-tail conclusion.','No nonlinear physical pair.','The omitted first-order tail must be controlled before promoting an asymptotic claim.'],
        'reports':reports},indent=2)+'\n',encoding='utf-8')
    print('Output: '+str(destination),flush=True)
