"""Independent elementary checks for the C154 audit.

The rational identities below are exact. Decimal constants are explanatory
floating-point illustrations and are not root-enclosure certificates.
This script reads no user credentials and performs no network or model call.
"""
from fractions import Fraction as F
import json
import math

q1 = [F(529, 6400), -F(23, 40), F(1)]
q2 = [F(4899, 800), F(59, 5), F(8)]
certificate = [F(0) for _ in range(5)]
for i, a in enumerate(q1):
    for j, b in enumerate(q2):
        certificate[i+j] += a*b
certificate[0] += F(1397, 204800)
certificate[1] += F(269, 16000)
f = [F(41039, 80000), -F(2529, 1000), F(0), F(36, 5), F(8)]
assert certificate == f

# P(a,b)=2(a^4-6a^2b^2+b^4)+2(a^2-b^2)-1, at a=b+9/20.
z = F(9, 20)
p = [F(0)]*5
for j in range(5):
    p[j] += 2*F(math.comb(4, j))*z**(4-j)
for j in range(3):
    p[j+2] -= 12*F(math.comb(2, j))*z**(2-j)
p[4] += 2
for j in range(3):
    p[j] += 2*F(math.comb(2, j))*z**(2-j)
p[2] -= 2
p[0] -= 1
assert p == [-a for a in f]

s = F(129, 25)
assert 2*s**3-15*s*s+24*s+1 == F(3628, 15625)

# Stationarity gives v^2=1/[w(w^2-3)]. Multiplying F(wv,v)
# by w^2(w^2-3)^2 gives -G(w^2)/2. Coefficients in w^2:
stationary_numerator = [-F(1,2), F(3), -F(1,2), F(0)]
# Add 2t(t-3), then subtract t(t-3)^2, where t=w^2.
stationary_numerator[1] -= 6
stationary_numerator[2] += 2
stationary_numerator[1] -= 9
stationary_numerator[2] += 6
stationary_numerator[3] -= 1
assert stationary_numerator == [-F(1,2)*a for a in [1,24,-15,2]]

lo, hi = 5., 129./25
for _ in range(90):
    mid = (lo+hi)/2
    if 2*mid**3-15*mid*mid+24*mid+1 > 0:
        hi = mid
    else:
        lo = mid
s_star = (lo+hi)/2
q = math.sqrt((math.sqrt(3)-1)/2)
c_star = 1/math.sqrt(math.sqrt(s_star)*(s_star-3))
r_star = math.sqrt((math.sqrt(5)-1)/2)
r_max = math.sqrt((math.sqrt(21)-3)/2)
rho_star = c_star/q
k_dagger = math.sqrt(math.pi**2/(1-rho_star)**2+6)/r_max
print(json.dumps({
    "scope": "Exact rational identities; noncertifying decimal illustrations",
    "exact_positive_certificate": True,
    "exact_path_substitution": True,
    "exact_stationary_polynomial": True,
    "G_129_over_25": "3628/15625",
    "illustrative_values": {
        "s_star": s_star,
        "q": q,
        "c_star": c_star,
        "rho_star": rho_star,
        "R_max": r_max,
        "k_dagger": k_dagger,
        "old_small_ratio": math.sqrt(2)/(5*r_star),
        "old_general_direction_k_bound": math.sqrt(19)*math.pi/(2*r_star),
        "old_body_diagonal_k_bound": math.sqrt(24)*math.pi/(2*r_star),
    },
}, indent=2))
