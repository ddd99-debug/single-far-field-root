"""Independent review checks, standard library. Floats are NOT certificates."""
from fractions import Fraction
import cmath
import json
import math


class P:
    def __init__(self, d):
        self.d = {tuple(k): Fraction(v) for k, v in d.items() if v}
    def __add__(self, other):
        if not isinstance(other, P): other = constant(other)
        result = dict(self.d)
        for key, value in other.d.items(): result[key] = result.get(key, 0) + value
        return P(result)
    __radd__ = __add__
    def __neg__(self): return P({key: -value for key, value in self.d.items()})
    def __sub__(self, other): return self + (-other if isinstance(other, P) else -constant(other))
    def __mul__(self, other):
        if not isinstance(other, P): other = constant(other)
        result = {}
        for left, lv in self.d.items():
            for right, rv in other.d.items():
                key = tuple(x+y for x, y in zip(left, right))
                result[key] = result.get(key, 0) + lv*rv
        return P(result)
    __rmul__ = __mul__


def constant(number): return P({(0,0,0,0): number})
s, t, kval, aval = [P({tuple(int(i==j) for i in range(4)): 1}) for j in range(4)]
Q = s*s+t*t
exact = {}
for sigma in [-1, 1]:
    # Both sides are a*Q^2 times the amplitude/phase determinant.
    lhs = s*(sigma*kval*s*Q-aval*s) - (t+kval*Q)*(aval*kval*Q+sigma*kval*t*Q+aval*t)
    rhs = Q*(Q*(sigma*kval-aval*kval*kval-sigma*kval*kval*t)
             -2*sigma*kval*t*t-2*aval*kval*t-aval)
    error = lhs-rhs
    assert not error.d, error.d
    exact[f"aligned_jacobian_sigma_{sigma}"] = "exact zero polynomial"


def j0(x):
    term = total = 1.0
    for m in range(1, 40):
        term *= -(x*x/4)/(m*m)
        total += term
        if abs(term) < 1e-19: break
    return total


def j1_over_x(x):
    term = total = 0.5
    for m in range(1, 40):
        term *= -(x*x/4)/(m*(m+1))
        total += term
        if abs(term) < 1e-19: break
    return total


def simpson(fun, lo, hi, count):
    step = (hi-lo)/count
    total = fun(lo)+fun(hi)
    for n in range(1,count): total += (4 if n%2 else 2)*fun(lo+n*step)
    return total*step/3


k, a = 1.3, 0.7
source = []
for mu in [-1.0,-0.6,0.0,0.4,1.0]:
    kappa = k*math.sqrt(1-mu*mu)
    expected = -4*math.pi*math.exp(k*a*mu)
    def disk_integrand(b):
        rho = math.sqrt(max(0,a*a-b*b))
        return math.cosh(k*b)*(-a*kappa*kappa*j1_over_x(kappa*rho)+k*mu*j0(kappa*rho))
    disk = -4*math.pi*(math.cosh(k*a)+simpson(disk_integrand,0,a,8192))
    assert abs(disk-expected)<1e-9
    spheroids=[]
    for eta in [0.1,0.05,0.025]:
        def full_spheroid(v):
            rho = math.sqrt(max(0,(eta*eta+a*a)*(a*a-v*v)))/a
            z = eta*v/a
            phase = cmath.exp(-1j*k*mu*z)
            avg = j0(kappa*rho)*phase
            rho_u = eta*rho/(eta*eta+a*a)
            avg_u = (-kappa*kappa*rho*j1_over_x(kappa*rho)*rho_u
                     -1j*k*mu*j0(kappa*rho)*v/a)*phase
            R=eta-1j*v
            f=cmath.exp(1j*k*R)/R
            fp=cmath.exp(1j*k*R)*(1j*k*R-1)/(R*R)
            return fp*avg-f*avg_u
        moment=2*math.pi*(eta*eta+a*a)/a*simpson(full_spheroid,-a,a,32768)
        assert abs(moment-expected)<1e-8
        spheroids.append({"eta":eta,"moment_real":moment.real,"moment_imag":moment.imag,
                          "error_abs":abs(moment-expected)})
    source.append({"mu":mu,"expected":expected,"regularized_disk":disk,
                   "disk_error_abs":abs(disk-expected),"closed_spheroids":spheroids})

print(json.dumps({"status":"INDEPENDENT_DIAGNOSTIC_EXECUTED_NOT_CERTIFICATE",
                  "exact_polynomial_checks":exact,"source_moments":source,
                  "interpretation":"All directions tested use complete closed spheroid and both disk channels; no original obstacle claim."},indent=2))
