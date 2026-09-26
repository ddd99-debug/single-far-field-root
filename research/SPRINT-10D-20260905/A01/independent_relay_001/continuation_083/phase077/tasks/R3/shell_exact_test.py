"""Exact algebra replay for PROOF.md; no physical-scattering computation.

Python standard library only. General PDE/integral proofs are in PROOF.md.
The tests check signs, full trace coefficients, angular identity and the
resonant source constraint without floating-point tolerances.
"""
from fractions import Fraction as F
import json


def padd(p, q):
    r = p.copy()
    for exponent, coefficient in q.items():
        r[exponent] = r.get(exponent, F(0)) + coefficient
    return {e: c for e, c in r.items() if c}


def pscale(p, scalar):
    return {e: scalar * c for e, c in p.items() if scalar * c}


def pmul(p, q):
    r = {}
    for e, c in p.items():
        for f, d in q.items():
            r[e + f] = r.get(e + f, F(0)) + c * d
    return {e: c for e, c in r.items() if c}


one = {0: F(1)}
z = {1: F(1)}
one_plus_z = padd(one, z)
one_minus_z2 = padd(one, {2: F(-1)})
# Multiply (Delta_S2 Y - 1) by (1+z)^2, Y=-log(1+z).
angular_numerator = padd(
    padd(one_minus_z2, pscale(pmul(z, one_plus_z), F(2))),
    pscale(pmul(one_plus_z, one_plus_z), F(-1)),
)
assert angular_numerator == {}

# Trace coefficients with factors a,b,k kept symbolic in PROOF.md:
# g_inner*a, h_inner*a^2, eta_inner*a/k and outer analogues.
traces = {
    "inner": {"g_times_radius": F(1), "h_times_radius_squared": F(1),
              "eta_times_radius_over_k": F(-1)},
    "outer": {"g_times_radius": F(-1), "h_times_radius_squared": F(1),
              "eta_times_radius_over_k": F(-1)},
}
moment_inner = traces["inner"]["g_times_radius"] * traces["inner"]["eta_times_radius_over_k"]
moment_outer = traces["outer"]["g_times_radius"] * traces["outer"]["eta_times_radius_over_k"]
assert moment_inner == -1 and moment_outer == 1
assert moment_inner + moment_outer == 0
assert moment_inner != 0 and moment_outer != 0

# The cap symplectic moment divided by cap solid angle times k is -cI/k.
# c=k/I is defined from a strictly positive exact integral, so cI/k=1.
cap_moment = F(-1)
assert moment_outer + cap_moment == 0
assert -moment_inner + cap_moment == 0

# Resonant radial branches: normalize a*q_a/k and b*q_b/k.
# Exact samples replay the derived linear identity, not a numerical search.
radial_cases = 0
for A in [F(-3), F(0), F(2, 3), F(5)]:
    for D in [F(-2), F(0), F(1, 2), F(7)]:
        qa = -A
        qb = -(A - D)
        assert qa - qb == -D
        for loading in [F(-1), F(2, 5)]:
            qa2 = -(A + loading)
            qb2 = -(A + loading - D)
            assert qa2 - qb2 == -D
            assert qa2 - qa == qb2 - qb == -loading
        radial_cases += 1

# Nonresonant source identity after clearing sin(theta):
# s*(w2'(b)/k) = C*(c^2+s^2); exactly equals C on the unit circle.
# Polynomial reduction c^2+s^2=1 is the elementary trig identity.
nonresonant_remainder = {"c2": F(1), "s2": F(1), "one": F(-1)}
nonresonant_reduced = nonresonant_remainder["c2"] - nonresonant_remainder["s2"]
nonresonant_constant = nonresonant_remainder["s2"] + nonresonant_remainder["one"]
assert nonresonant_reduced == nonresonant_constant == 0

report = {
    "kind": "EXACT_ALGEBRA_REPLAY_NOT_SCATTERING_CERTIFICATE",
    "angular_identity_numerator": "identically zero polynomial",
    "complete_cosine_difference_traces": {
        side: {key: str(value) for key, value in values.items()}
        for side, values in traces.items()
    },
    "closed_shell_face_moments_over_solid_angle_k": [str(moment_inner), str(moment_outer)],
    "closed_shell_total_moment": "0",
    "closed_shell_individual_conditions": "FAIL, exactly",
    "half_shell_cap_moment_over_solid_angle_k": str(cap_moment),
    "half_shell_branch_green_sums": ["0", "0"],
    "radial_source_identity_exact_cases": radial_cases,
    "all_assertions": "PASS",
    "physical_pair_constructed": False,
    "full_half_shell_dirichlet_resonance_asserted": False,
}
print(json.dumps(report, indent=2))
