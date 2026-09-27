"""Exact checks of section 6, not a scattering computation or certificate.

Angles are integer multiples of pi/2. Complex values are integer pairs.
The normalized B factor is B/(4*pi/k), with a=alpha/k,b=beta/k
and beta an integer multiple of pi, so sin(beta)=0.
"""
import json


def sin_halfpi(n):
    return (0, 1, 0, -1)[n % 4]


def cos_halfpi(n):
    return (1, 0, -1, 0)[n % 4]


def exp_i_halfpi(n):
    return (cos_halfpi(n), sin_halfpi(n))


def scale(z, scalar):
    return tuple(scalar * x for x in z)


def add(z, w):
    return tuple(x + y for x, y in zip(z, w))


def test_case(label, a_units, b_units, expected):
    assert b_units % 2 == 0
    lhs = scale(exp_i_halfpi(a_units),
                -cos_halfpi(b_units) * sin_halfpi(b_units - a_units))
    rhs = scale(exp_i_halfpi(a_units), sin_halfpi(a_units))
    assert lhs == rhs == expected
    paired_correction = add(scale(rhs, -1), lhs)
    assert paired_correction == (0, 0)
    return {"case": label, "a_over_pi_by_k": f"{a_units}/2",
            "b_over_pi_by_k": f"{b_units}/2",
            "B_0rho_over_4pi_by_k": lhs,
            "cross_trace_pairing_over_4pi_by_k": rhs,
            "correlated_pair_B": paired_correction,
            "scope": "representation-density hostile test; not a same-data pair"}


checks = [
    test_case("joint pairing detects exterior-invisible material eigentrace", 1, 2, (0, 1)),
    test_case("joint pairing misses cross-trace-zero material eigentrace", 2, 4, (0, 0)),
    test_case("diagonal resonant trace check", 2, 2, (0, 0)),
]

# Actual auxiliary shell resonance: b-a=pi and exp(-i*b)=-exp(-i*a).
for a_units in range(8):
    b_units = a_units + 2
    assert sin_halfpi(b_units - a_units) == 0
    assert exp_i_halfpi(-b_units) == scale(exp_i_halfpi(-a_units), -1)
checks.append({"case": "actual auxiliary Herglotz shell resonance",
               "zero_outer_trace": True,
               "nonzero_normal_phase": True,
               "scope": "different illumination; no plane-wave counterpair"})

print(json.dumps({"arithmetic": "exact integer complex pairs", "checks": checks},
                 indent=2))
