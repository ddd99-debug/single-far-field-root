"""Exact rational coefficient construction; floating diagnostics, not a certificate."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
from pathlib import Path
from fractions import Fraction as F
from math import factorial, comb, fsum
import cmath, hashlib, json, sys
import numpy as np

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(__file__).resolve().parent
assert OUT.name == "translation_identity"

def lm_coefficients(m):
    """degree -> exact rational coefficient of L_m(D); all coefficients positive."""
    assert isinstance(m, int) and m >= 0
    return {m-2*j: F(factorial(2*m-2*j), 2**m*factorial(j)*factorial(m-j)*factorial(m-2*j))
            for j in range(m//2+1)}

def add(poly, exponent, real, imag):
    old = poly.get(exponent, (F(0), F(0)))
    value = (old[0]+real, old[1]+imag)
    if value == (0, 0): poly.pop(exponent, None)
    else: poly[exponent] = value

def hankel_laurent(l):
    """h_l(R)=exp(i R) sum_p (real_p+i imag_p) R**p, exactly."""
    phases = ((1,0), (0,1), (-1,0), (0,-1))
    out = {}
    for q in range(l+1):
        a = F(factorial(l+q), 2**q*factorial(q)*factorial(l-q))
        phase = phases[(q-l-1) % 4]
        add(out, -q-1, a*phase[0], a*phase[1])
    return out

def differentiate_exp_laurent(poly):
    """After factoring out exp(iR), derivative is (i+D) on the Laurent polynomial."""
    out = {}
    for p, (real, imag) in poly.items():
        add(out, p, -imag, real)
        add(out, p-1, p*real, p*imag)
    return out

def translation_numerator(l, m):
    """Exact Gaussian-rational Laurent Q_lm with L_m(D)h_l=exp(iR)Q_lm."""
    weights = lm_coefficients(m)
    current = hankel_laurent(l)
    out = {}
    for degree in range(m+1):
        if degree in weights:
            for p, (real, imag) in current.items():
                add(out, p, weights[degree]*real, weights[degree]*imag)
        if degree < m: current = differentiate_exp_laurent(current)
    return out

def evaluate(poly, R):
    # Conversion to binary floating point is deliberate and is not outward rounded.
    return complex(fsum(float(a)*R**p for p,(a,b) in poly.items()),
                   fsum(float(b)*R**p for p,(a,b) in poly.items()))

def h_direct(l, r):
    """Independent scalar/array upward recurrence for the source field diagnostic."""
    r = np.asarray(r)
    prev = -1j*np.exp(1j*r)/r
    if l == 0: return prev
    current = -np.exp(1j*r)*(1+1j/r)/r
    for n in range(1, l):
        prev, current = current, (2*n+1)*current/r-prev
    return current

def j_series(l, r):
    df = 1
    for q in range(1, 2*l+2, 2): df *= q
    term = r**l/df
    terms = [term]
    for p in range(79):
        term *= -r*r/(2*(p+1)*(2*l+2*p+3))
        terms.append(term)
    return fsum(terms)

def legendre_and_derivative(x, n):
    p = np.empty((len(x), n+1))
    d = np.empty_like(p)
    p[:,0], d[:,0] = 1, 0
    if n:
        p[:,1], d[:,1] = x, 1
    for l in range(1,n):
        p[:,l+1] = ((2*l+1)*x*p[:,l]-l*p[:,l-1])/(l+1)
        d[:,l+1] = ((2*l+1)*(p[:,l]+x*d[:,l])-l*d[:,l-1])/(l+1)
    return p, d

def exact_coefficient_diagnostic(ai, aj, R, l, m, sign, radial=False):
    factor = (2*l+1)*cmath.exp(1j*R)*evaluate(translation_numerator(l,m), R)/complex(h_direct(m,aj))
    radial_part = (l/ai*j_series(l,ai)-j_series(l+1,ai)) if radial else j_series(l,ai)
    return factor*radial_part*(1 if sign==1 else (-1)**(l+m))

def diagnostic():
    cases = [(0.7,0.9,3.0), (1.3,0.4,2.8), (2.0,1.5,4.5)]
    records = []
    for ai,aj,R in cases:
        assert R > ai+aj
        for sign in (1,-1):
            integrals = {}
            for count in (96,192):
                mu, weights = np.polynomial.legendre.leggauss(count)
                pl, _ = legendre_and_derivative(mu,8)
                rho = np.sqrt(ai*ai+R*R-2*sign*ai*R*mu)
                nu = (ai*mu-sign*R)/rho
                pm, dm = legendre_and_derivative(nu,6)
                drho = (ai-sign*R*mu)/rho
                dnu = (mu-nu*drho)/rho
                for m in range(7):
                    hm = h_direct(m,rho)
                    hp = m*hm/rho-h_direct(m+1,rho)
                    denom = h_direct(m,aj)
                    field = hm*pm[:,m]/denom
                    normal = (hp*drho*pm[:,m]+hm*dnu*dm[:,m])/denom
                    for l in range(9):
                        proj = (2*l+1)/2*weights*pl[:,l]
                        integrals[(count,l,m)] = (complex(np.dot(proj,field)), complex(np.dot(proj,normal)))
            for m in range(7):
                for l in range(9):
                    analytic = exact_coefficient_diagnostic(ai,aj,R,l,m,sign)
                    normal_analytic = exact_coefficient_diagnostic(ai,aj,R,l,m,sign,True)
                    q96, q192 = integrals[(96,l,m)], integrals[(192,l,m)]
                    records.append({"ai":ai,"aj":aj,"R":R,"source_sign":sign,"l":l,"m":m,
                        "T_analytic":[analytic.real,analytic.imag], "T_gauss192":[q192[0].real,q192[0].imag],
                        "normal_analytic":[normal_analytic.real,normal_analytic.imag],
                        "normal_gauss192":[q192[1].real,q192[1].imag],
                        "T_abs_difference":abs(analytic-q192[0]),
                        "normal_abs_difference":abs(normal_analytic-q192[1]),
                        "gauss96_to_192_T":abs(q96[0]-q192[0]),
                        "gauss96_to_192_normal":abs(q96[1]-q192[1])})
    summary = {"format":"c016-translation-floating-diagnostic-v1", "numpy_version":np.__version__,
        "scope":"diagnostic only; no interval enclosure, quadrature error certificate or physical root proof",
        "case_count":len(records), "field_comparisons":len(records),"radial_comparisons":len(records),
        "max_T_abs_difference":max(r["T_abs_difference"] for r in records),
        "max_normal_abs_difference":max(r["normal_abs_difference"] for r in records),
        "max_gauss96_to_192_T":max(r["gauss96_to_192_T"] for r in records),
        "max_gauss96_to_192_normal":max(r["gauss96_to_192_normal"] for r in records),
        "L_m_exact_0_to_6": {str(m):{str(d):str(v) for d,v in lm_coefficients(m).items()} for m in range(7)},
        "records":records}
    with (OUT/"DIAGNOSTIC.json").open("xb") as stream:
        stream.write((json.dumps(summary,indent=2)+"\n").encode("utf-8"))
    print(json.dumps({k:v for k,v in summary.items() if k not in ("records","L_m_exact_0_to_6")},indent=2))
    assert summary["max_T_abs_difference"] < 1e-10
    assert summary["max_normal_abs_difference"] < 1e-10

if __name__ == "__main__":
    diagnostic()
