"""Standard-library calculations. Decimal output is diagnostic, not a certificate.

The finite Hankel-polynomial ODE check uses exact Gaussian rational arithmetic.
All parameters below are dimensionless x=ka, t=kr; physical k is unchanged.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json, sys

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'logs/relay001/continuation_015_boundary'
OUT.mkdir(parents=True, exist_ok=True)

def cs(x):
    c, s, ct, st = D(1), x, D(1), x
    for m in range(1, 500):
        ct *= -x*x / D((2*m-1)*(2*m))
        st *= -x*x / D((2*m)*(2*m+1))
        c, s = c+ct, s+st
        if abs(ct)+abs(st) < D('1e-115'):
            break
    return c, s

def spherical(x, n):
    c, s = cs(x)
    ys = [-c/x, -c/(x*x)-s/x]
    for l in range(1, n):
        ys.append(D(2*l+1)/x*ys[-1]-ys[-2])
    js = []
    first = D(1)
    for l in range(n+1):
        if l:
            first *= x/D(2*l+1)
        val, term = first, first
        for m in range(500):
            term *= -x*x/D(2*(m+1)*(2*l+2*m+3))
            val += term
            if abs(term) < abs(first)*D('1e-115'):
                break
        js.append(val)
    return js, ys[:n+1]

def legendre(z, n):
    ps = [D(1), z]
    for l in range(1, n):
        ps.append((D(2*l+1)*z*ps[-1]-D(l)*ps[-2])/D(l+1))
    return ps[:n+1]

def far(x, z, n):
    js, ys = spherical(x, n)
    ps = legendre(z, n)
    re, im = D(0), D(0)
    for l, (j, y, p) in enumerate(zip(js, ys, ps)):
        scale = D(2*l+1)*p/(j*j+y*y)
        re += scale*j*y
        im += scale*j*j
    return re, im

def add(a, b): return (a[0]+b[0], a[1]+b[1])
def mul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def div(a, b):
    q = b[0]*b[0]+b[1]*b[1]
    return ((a[0]*b[0]+a[1]*b[1])/q, (a[1]*b[0]-a[0]*b[1])/q)

def total(x, t, z, n):
    jx, yx = spherical(x, n)
    jt, yt = spherical(t, n)
    ps = legendre(z, n)
    c, s = cs(t*z)
    u = (c, s)
    phase = (D(1), D(0))
    for l in range(n+1):
        q = div((jx[l], D(0)), (jx[l], yx[l]))
        term = mul(mul(phase, q), (jt[l], yt[l]))
        scale = -D(2*l+1)*ps[l]
        u = add(u, (scale*term[0], scale*term[1]))
        phase = mul(phase, (D(0), D(1)))
    return u

def exact_hankel_ode(l):
    # Q_l(t) = sum_m i^m (l+m)!/[m!(l-m)!2^m] t^(-m-1).
    poly = {}
    for m in range(l+1):
        a = Q(factorial(l+m), factorial(m)*factorial(l-m)*2**m)
        unit = [(1,0),(0,1),(-1,0),(0,-1)][m % 4]
        poly[-m-1] = (a*unit[0], a*unit[1])
    residue = {}
    def ins(p, v): residue[p] = add(residue.get(p, (Q(0),Q(0))),v)
    for p, v in poly.items():
        # Q'' + 2/t Q' - l(l+1)/t^2 Q + 2i Q' + 2i/t Q.
        ins(p-2, (v[0]*(p*p+p-l*(l+1)),v[1]*(p*p+p-l*(l+1))))
        ins(p-1, mul(v,(Q(0),Q(2*(p+1)))))
    return all(v == (0,0) for v in residue.values())

report = {'status':'diagnostic_only_not_a_numerical_certificate',
          'python_version':sys.version, 'third_party_packages_used':[],
          'far_field_normalization':'u_s=e^(ikr) F(theta)/r+O(r^-2); values reported are k F',
          'exact_hankel_ODE_checks':{str(l):exact_hankel_ode(l) for l in range(17)}}
with localcontext() as ctx:
    ctx.prec = 100
    report['precision_decimal_digits'] = ctx.prec
    report['standard_complex_path'] = []
    for tau0 in [0,1,4,16,64,256,1024]:
        tau = D(tau0)
        z = (1+tau*tau).sqrt()
        re, im = far(D(1), z, 160)
        re2, im2 = far(D(1), z, 180)
        logabs = ((re*re+im*im).ln()/2)
        report['standard_complex_path'].append({
            'tau':tau0,'zeta_dot_d':str(z),'kF_re':str(re),'kF_im':str(im),
            'log_abs_kF':str(logabs),'log_abs_over_tau':str(logabs/tau) if tau else None,
            'truncation_comparison_160_180':str(abs(re2-re)+abs(im2-im))})
    report['boundary_and_continuation'] = []
    for x in [D(1), D('0.5')]:
        for t in [x,D('0.25'),D('0.1')]:
            for z in [D(0),D('0.3'),D(1)]:
                u = total(x,t,z,160)
                report['boundary_and_continuation'].append({
                    'ka':str(x),'kr':str(t),'cos_angle':str(z),
                    'U_re':str(u[0]),'U_im':str(u[1]),'boundary_test':t == x})
    report['constant_characteristic_line'] = {
        'exact_formula':'zeta=d+tau(e1+i e2); zeta.zeta=1; zeta.d=1; kF(zeta)=kF(d)',
        'kF_d':[str(v) for v in far(D(1),D(1),180)]}

path = OUT / 'ball_diagnostics.json'
path.write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({'log':str(path.relative_to(ROOT)),
    'exact_hankel_ODE_checks_all_zero':all(report['exact_hankel_ODE_checks'].values()),
    'complex_path_log_rates':[(v['tau'],v['log_abs_over_tau']) for v in report['standard_complex_path']],
    'status':report['status']},indent=2))
