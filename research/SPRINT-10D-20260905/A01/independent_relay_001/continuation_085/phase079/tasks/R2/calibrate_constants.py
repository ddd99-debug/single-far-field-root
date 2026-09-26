"""Floating-point calibration only; no ambiguity construction or certificate.

Uses exact spherical partial-wave formulas at k=1 to attack the sign and
normalization of the small-ball backscatter and point-source flux formulas.
Finite truncation is a numerical check, never substituted for the proof.
"""
import cmath
import json
import math


def odd_factorial(l):
    value = 1
    for n in range(1, 2*l+2, 2):
        value *= n
    return value


def jl(l, t):
    term = t**l / odd_factorial(l)
    total = term
    for m in range(1, 100):
        term *= -t*t / (2*m*(2*l+2*m+1))
        total += term
        if abs(term) < 1e-17 * max(abs(total), 1e-300):
            break
    return total


def hl(l, t):
    total = 0j
    for n in range(l+1):
        coefficient = (1j)**(n-l-1) * math.factorial(l+n)
        coefficient /= 2**n * math.factorial(n) * math.factorial(l-n)
        total += coefficient * t**(-n-1)
    return cmath.exp(1j*t)*total


def complex_json(z):
    return {"real": z.real, "imag": z.imag}


def backscatter(radius, degree):
    return 1j*sum((2*l+1)*(-1)**l*jl(l,radius)/hl(l,radius)
                  for l in range(degree+1))


records = {"scope": "floating calibration, not exact certification", "k": 1,
           "small_ball": [], "physical_background_sphere_flux": []}
for a in [0.1, 0.05, 0.02, 0.01, 0.005]:
    f = backscatter(a, 12)
    f16 = backscatter(a, 16)
    records["small_ball"].append({
        "a": a, "f_back_degree12": complex_json(f),
        "degree12_vs16": abs(f-f16),
        "(f+a-i*a2)/a3": complex_json((f+a-1j*a*a)/a**3),
        "predicted_cubic_limit": 5/3,
        "(f+a-i*a2-(5/3)*a3)/a4":
            complex_json((f+a-1j*a*a-(5/3)*a**3)/a**4)})

for r in [1.5, 1.1, 1.01, 1.001]:
    for degree in [20, 30]:
        H = 0j
        radiation = 0.0
        for l in range(degree+1):
            ratio = jl(l, 1.0)/hl(l, 1.0)
            H += -1j/(4*math.pi)*(2*l+1)*ratio*hl(l,r)**2
            radial = jl(l,r)-ratio*hl(l,r)
            radiation += (2*l+1)*abs(radial)**2/(4*math.pi)
        records["physical_background_sphere_flux"].append({
            "wall_radius": 1.0, "source_radius": r, "degree": degree,
            "Im_R_plus_1_over_4pi": H.imag+1/(4*math.pi),
            "farfield_norm_squared": radiation,
            "flux_identity_residual": H.imag+1/(4*math.pi)-radiation,
            "R": complex_json(H)})

print(json.dumps(records, indent=2))
