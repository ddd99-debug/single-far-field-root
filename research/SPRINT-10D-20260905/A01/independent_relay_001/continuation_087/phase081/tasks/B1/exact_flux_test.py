"""Exact algebra for the auxiliary l=1 test; standard library only.

The scattering pair is exact by the IVT proof in PROOF.md. No floating point
root is used as evidence. Laurent-polynomial identities below prove the
outgoing derivative flux is independent of every positive radius.
"""
from fractions import Fraction as F
from math import factorial, pi, sin, cos
import json
from pathlib import Path


def c(re=0, im=0):
    return (F(re), F(im))


def ca(a, b): return (a[0]+b[0], a[1]+b[1])
def cm(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cc(a): return (a[0], -a[1])
ZERO = c()
ONE = c(1)
I = c(0, 1)


def clean(a): return {n: v for n, v in a.items() if v != ZERO}
def la(a, b):
    out = dict(a)
    for n, v in b.items(): out[n] = ca(out.get(n, ZERO), v)
    return clean(out)
def lm(a, b):
    out = {}
    for n, v in a.items():
        for m, w in b.items(): out[n+m] = ca(out.get(n+m, ZERO), cm(v, w))
    return clean(out)
def lc(a): return {n: cc(v) for n, v in a.items()}
def ld(a): return clean({n-1: cm(c(n), v) for n, v in a.items()})
def ls(a, z): return clean({n: cm(z, v) for n, v in a.items()})


def pa(a, b):
    out = dict(a)
    for mon, val in b.items(): out[mon] = la(out.get(mon, {}), val)
    return {m: v for m, v in out.items() if v}
def pm(a, b):
    out = {}
    for n, v in a.items():
        for m, w in b.items():
            mon = tuple(n[j]+m[j] for j in range(3))
            out[mon] = la(out.get(mon, {}), lm(v, w))
    return {m: v for m, v in out.items() if v}
def pc(a): return {m: lc(v) for m, v in a.items()}
def ps(a, z): return {m: ls(v, z) for m, v in a.items()}
def pd(a): return {m: ld(v) for m, v in a.items()}


def odd_double_factorial(n):
    ans = 1
    for j in range(1, n+1, 2): ans *= j
    return ans


def sphere_moment(mon):
    """Integral x^a y^b z^c dOmega / (4*pi), exactly."""
    if any(n % 2 for n in mon): return F(0)
    return F(odd_double_factorial(mon[0]-1)
             * odd_double_factorial(mon[1]-1)
             * odd_double_factorial(mon[2]-1),
             odd_double_factorial(sum(mon)+1))


def integrate(a):
    out = {}
    for mon, val in a.items(): out = la(out, ls(val, c(sphere_moment(mon))))
    return out


def flux_pair(Ba, Bb):
    # After factoring c*exp(ir), d_r = i + d_r on the Laurent part.
    Db = pa(ps(Bb, I), pd(Bb))
    Da_conj = pc(pa(ps(Ba, I), pd(Ba)))
    left = integrate(pm(pc(Ba), Db))
    right = integrate(pm(Bb, Da_conj))
    numerator = la(left, ls(right, c(-1)))
    # 1/(2i), and multiply by radius squared for dS.
    return {n+2: cm(c(0, F(-1, 2)), val) for n, val in numerator.items()}


const = (0, 0, 0)
x, y, z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
Y = {x: {0: ONE}, y: {0: I}}
alpha = {-1: I, -2: c(-3), -3: c(0, -3)}
beta = {-2: ONE, -3: I}
gamma = {-1: c(0, -1), -2: ONE}
Bs = []
for mon, a_e, ed in [(x, ONE, 0), (y, I, 0), (z, ZERO, 1)]:
    B = pm({mon: alpha}, Y)
    B = pa(B, {const: ls(beta, a_e)})
    if ed: B = pa(B, pm({const: gamma}, Y))
    Bs.append(B)

got = [[flux_pair(Bs[i], Bs[j]) for j in range(3)] for i in range(3)]
expected = [F(4, 15), F(4, 15), F(4, 5)]
for i in range(3):
    for j in range(3):
        target = {0: c(expected[i])} if i == j else {}
        assert clean(got[i][j]) == target, (i, j, got[i][j], target)

# The raw complete-wall pressure vector and symmetric phase-current tensor
# vanish for q=Q*(omega_x+i*omega_y) at either spherical zero wall.
Yabs2 = { (2,0,0): {0: ONE}, (0,2,0): {0: ONE} }
P = [integrate(pm({mon: {0: ONE}}, Yabs2)) for mon in [x,y,z]]
assert all(not clean(v) for v in P)
J = [{y:{0:c(-1)}}, {x:{0:ONE}}, {}]
A = []
mons = [x,y,z]
for i in range(3):
    row=[]
    for j in range(3):
        a = integrate(pa(pm({mons[i]:{0:ONE}},J[j]),
                         pm({mons[j]:{0:ONE}},J[i])))
        a = ls(a,c(F(1,2)))
        assert not a
        row.append(a)
    A.append(row)

# Numerical value only, not part of the exact existence/matching certificate.
def N(t): return (1+pi*t)*sin(t)+(pi-t)*cos(t)
lo, hi = 2*pi, 3*pi
for _ in range(70):
    mid=(lo+hi)/2
    if N(mid)>0: hi=mid
    else: lo=mid

out = {
    "scope":"exact auxiliary l=1 entire illumination, not original plane incidence",
    "exact_checks_passed": True,
    "outgoing_flux_over_4pi_abs_c_squared_k": [str(v) for v in expected],
    "all_positive_radius_Laurent_identity": True,
    "off_diagonal_flux_entries":"exactly zero",
    "raw_wall_pressure":"exactly zero",
    "raw_wall_symmetric_phase_tensor":"exactly zero",
    "exact_c":"pi/(pi+i)",
    "exact_covariance":"16*pi^3*k/(15*(pi^2+1)) * diag(1,1,3)",
    "exact_root_bracket":"rho2 in (2*pi,3*pi), since N(2*pi)=-pi and N(3*pi)=2*pi",
    "root_definition":"any root of N(rho)=(1+pi*rho)sin(rho)+(pi-rho)cos(rho) in that interval",
    "rho2_approx_DIAGNOSTIC_ONLY":(lo+hi)/2,
    "no_numerical_equality_claim": True,
    "dependencies":"Python standard library fractions and exact sphere moments"
}
dest=Path(__file__).with_name("exact_flux_output.json")
dest.write_text(json.dumps(out,indent=2)+"\n", encoding="utf-8")
print(json.dumps(out,indent=2))
