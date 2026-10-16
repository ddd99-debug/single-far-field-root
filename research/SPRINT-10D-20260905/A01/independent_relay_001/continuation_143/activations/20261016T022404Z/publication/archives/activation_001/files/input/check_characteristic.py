"""Exact algebra check only; not a scattering or continuation certificate."""
import json
from pathlib import Path
import sympy as sp

z, lam, eps = sp.symbols("z lam eps", nonzero=True)
y = (z, z * lam, sp.I * z * lam)
p_grad = tuple(2 * a + 4 * eps * a**3 for a in y)
chi = sp.expand(sum(a**2 for a in p_grad))
lam4 = (1 - z**2 - eps*z**4) / (2*eps*z**4)
on_wall = sp.simplify(chi.subs(lam**4, lam4))
expected = 4 * (4 - 3*z**2 + 4*eps**2*z**6)
assert sp.simplify(on_wall - expected) == 0
bound_identity = 12 + 4*(z**2 + 1)*(2*z**2 - 1)**2
assert sp.simplify(expected.subs(eps, 1) - bound_identity) == 0
report = {
    "scope": "Exact characteristic-polynomial identities only",
    "chi_on_quartic_escape": str(sp.factor(on_wall)),
    "identity_checked": True,
    "epsilon_one_lower_bound_identity_checked": True,
    "source_continuation_proved": False,
    "uniqueness_proved": False,
    "native_review_performed": False,
}
Path(__file__).with_name("ALGEBRA_CHECK.json").write_text(
    json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps(report, ensure_ascii=False, indent=2))
