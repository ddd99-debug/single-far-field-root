"""Standard-library diagnostics, NOT interval certificates or a physical pair.

Run with the installed permitted interpreter from the generation workspace.
Outputs only inside logs/relay001/continuation_016.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from pathlib import Path
import json
import sys

getcontext().prec = 480
EPS = D(10) ** -455


def pi_value():
    a, b, t, p = D(1), D(1)/D(2).sqrt(), D(1)/4, D(1)
    for _ in range(10):
        an = (a+b)/2
        b = (a*b).sqrt()
        t -= p*(a-an)**2
        a, p = an, 2*p
    return (a+b)**2/(4*t)


PI = pi_value()


def sincos(x):
    x -= (x/(2*PI)).to_integral_value()*(2*PI)
    ss = st = x
    cc = ct = D(1)
    for n in range(1, 1000):
        st *= -x*x/D((2*n)*(2*n+1))
        ct *= -x*x/D((2*n-1)*(2*n))
        ss += st
        cc += ct
        if abs(st)+abs(ct) < EPS:
            break
    return ss, cc


def j1root(initial):
    x = D(initial)
    for _ in range(40):
        s, c = sincos(x)
        correction = (s-x*c)/(x*s)
        x -= correction
        if abs(correction) < EPS:
            break
    return x


class C:
    def __init__(self, r=0, i=0):
        if isinstance(r, C):
            self.r, self.i = r.r, r.i
        else:
            self.r, self.i = D(r), D(i)
    def __add__(self, other):
        o = C(other)
        return C(self.r+o.r, self.i+o.i)
    __radd__ = __add__
    def __neg__(self):
        return C(-self.r, -self.i)
    def __sub__(self, other):
        return self+-C(other)
    def __rsub__(self, other):
        return C(other)+-self
    def __mul__(self, other):
        o = C(other)
        return C(self.r*o.r-self.i*o.i, self.r*o.i+self.i*o.r)
    __rmul__ = __mul__
    def __truediv__(self, other):
        o = C(other)
        den = o.r*o.r+o.i*o.i
        z = self*o.conj()
        return C(z.r/den, z.i/den)
    def conj(self):
        return C(self.r, -self.i)
    def norm(self):
        return (self.r*self.r+self.i*self.i).sqrt()
    def output(self):
        return [format(self.r, '.30E'), format(self.i, '.30E')]


def bessel(x, nmax):
    s, c = sincos(x)
    y = [-c/x, -c/(x*x)-s/x]
    for l in range(1, nmax):
        y.append(D(2*l+1)/x*y[-1]-y[-2])
    j = []
    lead = D(1)
    for l in range(nmax+1):
        if l:
            lead *= x/D(2*l+1)
        term = total = lead
        for m in range(1000):
            term *= -x*x/D(2*(m+1)*(2*l+2*m+3))
            total += term
            if abs(term) < EPS*max(D(1), abs(total)):
                break
        j.append(total)
    return j, y[:nmax+1], [C(j[l], y[l]) for l in range(nmax+1)]


def phase_coefficient(l, conjugate=False):
    phase = [C(1), C(0, -1 if conjugate else 1), C(-1),
             C(0, 1 if conjugate else -1)][l % 4]
    return (2*l+1)*phase


def finite_m02(a, b, nmax):
    ja, ya, ha = bessel(a, nmax)
    jb, yb, hb = bessel(b, nmax)
    ecoef = [C() for _ in range(nmax+1)]
    cbar = [C() for _ in range(nmax+1)]
    min_det = D(1)
    max_equation_residual = D(0)
    for l in range(nmax, 1, -1):
        ba = phase_coefficient(l, True)*ja[l]
        bb = phase_coefficient(l, True)*jb[l]
        ta = 2*(2*l+1)*sum((ecoef[m]*ha[m] for m in range(l+2, nmax+1, 2)), C())
        tb = 2*(2*l+1)*sum((ecoef[m]*hb[m] for m in range(l+2, nmax+1, 2)), C())
        ra, rb = ba-ta, bb-tb
        det = ha[l]*hb[l].conj()-hb[l]*ha[l].conj()
        min_det = min(min_det, det.norm())
        aa = (ra*hb[l].conj()-rb*ha[l].conj())/det
        cc = (ha[l]*rb-hb[l]*ra)/det
        ecoef[l] = -aa/C(l*(l-1))
        cbar[l] = -cc
        for hh, rr in ((ha[l], ra), (hb[l], rb)):
            residue = -l*(l-1)*ecoef[l]*hh-cbar[l]*hh.conj()-rr
            max_equation_residual = max(max_equation_residual, residue.norm())
    low = []
    for l in (0, 1):
        ra = phase_coefficient(l, True)*ja[l]-2*(2*l+1)*sum((ecoef[m]*ha[m] for m in range(l+2, nmax+1, 2)), C())
        rb = phase_coefficient(l, True)*jb[l]-2*(2*l+1)*sum((ecoef[m]*hb[m] for m in range(l+2, nmax+1, 2)), C())
        # Necessary compatibility after eliminating the sole cbar_l.
        low.append((ra/ha[l].conj()-rb/hb[l].conj()).output())
    return {
        'N': nmax,
        'low_mode_compatibility_residuals_l0_l1': low,
        'max_abs_e_l_h_l_at_inner_wall': format(max((ecoef[l]*ha[l]).norm() for l in range(2, nmax+1)), '.20E'),
        'max_abs_e_l': format(max(ecoef[l].norm() for l in range(2, nmax+1)), '.20E'),
        'solved_high_mode_equation_residual': format(max_equation_residual, '.5E'),
        'minimum_determinant_magnitude': format(min_det, '.10E'),
        'note': 'Hard cutoff e_l=c_l=0 above N; plane wave also truncated for this diagnostic. Nonzero low residual means even that finite model is incompatible. No conclusion about an infinite system is licensed.'
    }


def free_tail_m02(a, b, nmax):
    """Enforce modes 0..N using two free higher-degree m=2 traces.

    This repairs the hard cutoff as a diagnostic, NOT as an all-tail proof.
    """
    ja, ya, ha = bessel(a, nmax+2)
    jb, yb, hb = bessel(b, nmax+2)

    def backwards(plane, tail=None):
        ee = [C() for _ in range(nmax+3)]
        cb = [C() for _ in range(nmax+3)]
        if tail is not None:
            ee[tail] = C(1)/ha[tail]  # unit inner-wall angular trace
        for l in range(nmax, 1, -1):
            coeff = phase_coefficient(l, True) if plane else C()
            ra = coeff*ja[l]-2*(2*l+1)*sum((ee[m]*ha[m] for m in range(l+2,nmax+3,2)), C())
            rb = coeff*jb[l]-2*(2*l+1)*sum((ee[m]*hb[m] for m in range(l+2,nmax+3,2)), C())
            det = ha[l]*hb[l].conj()-hb[l]*ha[l].conj()
            aa = (ra*hb[l].conj()-rb*ha[l].conj())/det
            cc = (ha[l]*rb-hb[l]*ra)/det
            ee[l], cb[l] = -aa/C(l*(l-1)), -cc
        residuals = []
        for l in (0,1):
            coeff = phase_coefficient(l, True) if plane else C()
            ra = coeff*ja[l]-2*(2*l+1)*sum((ee[m]*ha[m] for m in range(l+2,nmax+3,2)), C())
            rb = coeff*jb[l]-2*(2*l+1)*sum((ee[m]*hb[m] for m in range(l+2,nmax+3,2)), C())
            cb[l] = -ra/ha[l].conj()
            residuals.append(ra/ha[l].conj()-rb/hb[l].conj())
        return ee, cb, residuals

    base_e, base_c, base_r = backwards(True)
    tails = []
    for top in (nmax+1, nmax+2):
        basis_e, basis_c, basis_r = backwards(False, top)
        parity = top % 2
        amplitude = -base_r[parity]/basis_r[parity]
        tails.append({'l': top, 'inner_trace_amplitude': amplitude.output()})
        base_e = [x+amplitude*y for x,y in zip(base_e,basis_e)]
        base_c = [x+amplitude*y for x,y in zip(base_c,basis_c)]
        base_r = [x+amplitude*y for x,y in zip(base_r,basis_r)]
    cutoff_res = []
    for l in (nmax+1,nmax+2):
        vals = []
        for jj, hh in ((ja,ha),(jb,hb)):
            rr = -l*(l-1)*base_e[l]*hh[l]-phase_coefficient(l, True)*jj[l]
            vals.append(format(rr.norm(), '.20E'))
        cutoff_res.append({'l': l, 'inner_outer_unenforced_residual': vals})
    return {
        'N_enforced': nmax,
        '_all_e_l': base_e,
        '_all_c_l': [z.conj() for z in base_c],
        'max_low_compatibility_residual': format(max(z.norm() for z in base_r),'.5E'),
        'free_tail_traces': tails,
        'max_inner_m2_trace_coefficient': format(max((base_e[l]*ha[l]).norm() for l in range(2,nmax+3)),'.25E'),
        'first_m2_coefficients': [{'l':l, 'e_l':base_e[l].output()} for l in range(2,min(7,nmax+3))],
        'first_m0_scattered_coefficients': [{'l':l, 'c_l':base_c[l].conj().output()} for l in range(min(5,nmax+1))],
        'unenforced_top_residuals': cutoff_res,
        'scope': 'Low-mode matching with two free tail traces. Unenforced modes and the entire plane-wave tail remain. No physical or nonlinear certificate.'
    }


def poly_add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else F(0))+(b[i] if i < len(b) else F(0)) for i in range(n)]


def poly_scale(a, s):
    return [x*s for x in a]


def exact_legendre_identity(nmax):
    ps = [[F(1)], [F(0), F(1)]]
    for l in range(1, nmax):
        ps.append(poly_scale(poly_add(poly_scale([F(0)]+ps[l], F(2*l+1)), poly_scale(ps[l-1], F(-l))), F(1,l+1)))
    checks = []
    for l in range(2, nmax+1):
        second = [ps[l][j]*j*(j-1) for j in range(2, len(ps[l]))]
        lhs = poly_add(second, poly_scale([F(0), F(0)]+second, F(-1)))
        rhs = poly_scale(ps[l], F(-l*(l-1)))
        for j in range(l-2, -1, -2):
            rhs = poly_add(rhs, poly_scale(ps[j], F(2*(2*j+1))))
        checks.append({'l': l, 'exact_fraction_identity': lhs == rhs})
    return checks


def main():
    alpha, beta = j1root('4.5'), j1root('7.7')
    a = PI/2
    j, y, h = bessel(a, 42)
    radial = []
    for l in (2, 4, 8, 12, 20, 30, 40):
        # |H_a,l| for the even-parity formal radial-seed height.
        height = a*(2*l+1)*abs(y[l])
        radial.append({'l': l, 'abs_dimensionless_inner_height_coefficient': format(height, '.25E'), 'log10_abs': format(height.log10(), '.12f')})
    report = {
        'status': 'EXPLORATORY_DECIMAL_NOT_CERTIFIED_NUMERIC',
        'python': sys.version,
        'precision_decimal_digits': getcontext().prec,
        'pi_computation': 'Gauss-Legendre iteration, 10 iterations; rounded Decimal, not intervals',
        'alpha': format(alpha, '.100f'),
        'beta': format(beta, '.100f'),
        'j1_root_equation_residuals': [format(sincos(x)[0]-x*sincos(x)[1], '.5E') for x in (alpha,beta)],
        'radial_seed_height_growth': radial,
        'multiple_seed_finite_m02_matching': [finite_m02(alpha,beta,n) for n in (2,3,4,6,8,12,16,20,24)],
        'multiple_seed_free_tail_repair': [free_tail_m02(alpha,beta,n) for n in (4,8,12,16,20,24,28,32,36)],
        'exact_polynomial_checks': exact_legendre_identity(30),
        'limitations': ['No interval arithmetic.', 'No finite residual proves far-field equality.', 'No original obstacle pair constructed.', 'No package or replacement runtime installed.']
    }
    destination = Path('logs/relay001/continuation_016/spectral_diagnostics.json')
    destination.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
