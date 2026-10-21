"""Independent C155 checks; standard library only, no network/model call.

Rational inequalities and finite Hankel coefficient identities are exact.
Decimal values are explanatory floats, not rigorous root enclosures.
If a source directory is supplied (or this script's directory contains the
original files), the archived repair diff and carrying body are also checked.
"""
from fractions import Fraction as F
from pathlib import Path
import difflib
import hashlib
import json
import math
import sys

r = F(25, 28)
C1 = r**3 / 3
C2 = r**5 / 3 + F(8, 27) * r**3
D1_upper = F(31, 140) * (F(12, 5)*C1 + F(4, 5)*C2)
eps_upper = F(550, 273) * D1_upper
checks = {
    'D0_lower': F(151, 100)**2 < F(1691, 735),
    'Rstrip_upper': F(200, 251) < r**2,
    'rstar_lower': (2*F(39, 50)**2+1)**2 < 5,
    'D1_exact_rational': D1_upper == F(640634375, 3252759552),
    'epsilon_exact_rational': eps_upper == F(176174453125, 444001678848),
    'epsilon_strict': eps_upper < F(2, 5),
    'Re_chord_margin': 1-2*F(2, 5)-F(2, 5)**2 == F(1, 25),
    'b0_rational_factor': F(25, 28)*F(20, 21) == F(125, 147),
    'b0_improves_old': F(37234, 21609)**2 < 3,
    'G_upper_endpoint': 2*F(129, 25)**3-15*F(129, 25)**2+24*F(129, 25)+1 == F(3628, 15625),
}

# Compare the reindexed exact spherical Hankel polynomial coefficient with
# the proof's product formula for a representative finite set, including l=0.
# This checks normalization algebra; the general identity is inspected in prose.
for ell in range(17):
    for j in range(ell+1):
        product = F(1, math.factorial(j))
        for h in range(j):
            product *= F(2*(ell-h), 2*ell-h)
        factorial = F(2**j * math.factorial(2*ell-j) * math.factorial(ell),
                      math.factorial(ell-j)*math.factorial(j)*math.factorial(2*ell))
        assert product == factorial and 0 <= product <= F(1, math.factorial(j))
checks['finite_hankel_coefficient_calibrations'] = True

# The post-freeze cross-chord diagnostic is separate AUTHOR_RESEARCH.
Linv_upper = F(50, 39) + F(2, 3)*r**3*F(50, 39)**2
checks['postfreeze_cross_chord_rational'] = D1_upper*Linv_upper < F(41, 100)
checks['postfreeze_cross_chord_margin'] = 1-2*F(41, 100)-F(41, 100)**2 == F(119, 10000)
assert all(checks.values())

lo, hi = 5.0, 129/25
for _ in range(90):
    s = (lo+hi)/2
    if 2*s**3-15*s*s+24*s+1 > 0:
        hi = s
    else:
        lo = s
s = (lo+hi)/2
cstar = 1/math.sqrt(math.sqrt(s)*(s-3))
rc = math.sqrt(2)*cstar
D0 = math.sqrt(7/3-8/5*(math.cosh(1/5)-1))
Rb = math.sqrt(2/(1+D0))
b0 = Rb*math.exp(-1/20)
rmax = math.sqrt((math.sqrt(21)-3)/2)
q = math.sqrt((math.sqrt(3)-1)/2)
rho_new = F(147, 125).__float__()*rc
rho_open = rc/b0
numeric = dict(cstar=cstar, rc=rc, b0=b0, Rb=Rb, D0=D0,
    rho_old=cstar/q, rho_new_closed=rho_new, rho_open_strict=rho_open,
    frozen_k_new_closed=math.sqrt(math.pi**2/(1-rho_new)**2+6)/rmax)

directory = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
repair = {'status': 'NOT_RUN: original files absent'}
if all((directory/name).exists() for name in ('original_proof.md','proof.md','proof_diff.patch')):
    old = (directory/'original_proof.md').read_bytes()
    new = (directory/'proof.md').read_bytes()
    patch = (directory/'proof_diff.patch').read_bytes()
    calculated = ''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),
        fromfile='review_001/PROOF.md',tofile='review_002/PROOF.md')).encode()
    assert calculated == patch
    start = b'# BEGIN COMPLETE UNCHANGED C154 CARRYING BODY'
    end = b'# END COMPLETE UNCHANGED C154 CARRYING BODY'
    old_body = old[old.index(start):old.index(end)+len(end)]
    new_body = new[new.index(start):new.index(end)+len(end)]
    assert old_body == new_body
    repair = dict(status='PASSED', archived_diff_exact=True, carrying_body_exact=True,
        old_proof_bytes=len(old), new_proof_bytes=len(new), carrying_body_with_markers_bytes=len(new_body),
        old_proof_sha256=hashlib.sha256(old).hexdigest(), new_proof_sha256=hashlib.sha256(new).hexdigest())

print(json.dumps(dict(scope='Exact arithmetic and limited byte checks; not native or formal proof',
    checks=checks, all_arithmetic_checks_passed=True,
    epsilon_upper=str(eps_upper), D1_upper=str(D1_upper),
    numerical_illustrations_only=numeric, repair=repair), ensure_ascii=False, indent=2))
