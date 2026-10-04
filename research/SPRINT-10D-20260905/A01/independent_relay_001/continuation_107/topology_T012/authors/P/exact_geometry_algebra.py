"""Tiny exact polynomial identities, not a scattering solve or scan."""
from fractions import Fraction as Q
import json

class P:
    def __init__(self, terms=0):
        self.d = {e: Q(c) for e, c in terms.items() if c} if isinstance(terms, dict) else ({(0, 0): Q(terms)} if terms else {})
    def __add__(self, other):
        other = other if isinstance(other, P) else P(other)
        out = dict(self.d)
        for e, c in other.d.items():
            out[e] = out.get(e, Q(0)) + c
        return P(out)
    __radd__ = __add__
    def __neg__(self):
        return P({e: -c for e, c in self.d.items()})
    def __sub__(self, other):
        return self + (-other if isinstance(other, P) else -Q(other))
    def __rsub__(self, other):
        return P(other) - self
    def __mul__(self, other):
        other = other if isinstance(other, P) else P(other)
        out = {}
        for e, c in self.d.items():
            for f, d in other.d.items():
                g = (e[0] + f[0], e[1] + f[1])
                out[g] = out.get(g, Q(0)) + c*d
        return P(out)
    __rmul__ = __mul__
    def __truediv__(self, scalar):
        return self * (1/Q(scalar))
    def __pow__(self, n):
        out = P(1)
        for _ in range(n):
            out = out*self
        return out
    def der(self, j):
        out = {}
        for e, c in self.d.items():
            if e[j]:
                f = list(e)
                f[j] -= 1
                out[tuple(f)] = c*e[j]
        return P(out)
    def character(self, px, py):
        return P({e:c for e,c in self.d.items() if e[0] % 2 == px and e[1] % 2 == py})

a = Q(12)
X, Y = P({(1,0):1}), P({(0,1):1})
s = X*X+Y*Y
w = (s*s-4*a*a*X*X)/(4*a**3)
psi = X*Y/(2*a)+X*X/(10*a)+Y/7
wx, wy = w.der(0), w.der(1)
px, py = psi.der(0), psi.der(1)
A = wx*wx+wy*wy
B = wx.der(0)+wy.der(1)
C = wx*px+wy*py
D = px*px+py*py
checks = {
 "gradient_w_X": wx-X*(s-2*a*a)/(a**3),
 "gradient_w_Y": wy-Y*s/(a**3),
 "A_full": A-(s*s/a**4+4*w*s/a**3-4*w/a),
 "B_full": B-(4*s/a**3-2/a),
 "C_full": C-(X*Y*(s-a*a)/a**4+X*X*(s-2*a*a)/(5*a**4)+Y*s/(7*a**3)),
 "D_full": D-(s/(4*a*a)+X*X/(25*a*a)+X*Y/(5*a*a)+X/(7*a)+Q(1,49)),
 "Laplacian_psi": px.der(0)+py.der(1)-1/(5*a),
 "Xodd_Yeven_D": D.character(1,0)-X/(7*a),
 "Xodd_Yeven_C": C.character(1,0),
 "Xeven_Yodd_D": D.character(0,1),
 "Xeven_Yodd_C": C.character(0,1)-Y*s/(7*a**3),
 "Jacobian_w_s": wx*(2*Y)-wy*(2*X)+4*X*Y/a
}
for key, value in checks.items():
    assert not value.d, (key, value.d)
print(json.dumps({
    "role":"P_C107_AUTHOR",
    "arithmetic":"exact rational polynomial, a=12",
    "checks":{key:"IDENTICALLY_ZERO" for key in checks},
    "scattering_solves":0,
    "floating_point_operations":0,
    "parameter_scans":0,
    "meaning":"Local algebra only; no field, inverse, residual size or P1 certification."
}, indent=2))

