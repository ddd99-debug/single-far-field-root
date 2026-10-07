"""C088 R6 exploratory numerical checks; standard library only.

The exact claims are established in FIRST_PACKET.md. Floating-point output here
checks formulas and is neither an exact certificate nor a same-data counterpair.
"""
import cmath
import json
import math
from pathlib import Path


def j_spherical(ell, z):
    denom = 1
    for n in range(1, 2 * ell + 2, 2):
        denom *= n
    term = z ** ell / denom
    total = term
    for m in range(1, 200):
        term *= -z * z / (2 * m * (2 * ell + 2 * m + 1))
        total += term
        if abs(term) < 1e-30 * max(1.0, abs(total)):
            break
    return total


def y_spherical_all(maxell, z):
    out = [-math.cos(z) / z]
    if maxell:
        out.append(-math.cos(z) / z ** 2 - math.sin(z) / z)
    for ell in range(1, maxell):
        out.append((2 * ell + 1) * out[-1] / z - out[-2])
    return out


def legendre_all(maxell, mu):
    out = [1.0]
    if maxell:
        out.append(mu)
    for ell in range(1, maxell):
        out.append(((2 * ell + 1) * mu * out[-1] - ell * out[-2]) / (ell + 1))
    return out


def pair_test(a, b, maxell):
    ya, yb = y_spherical_all(maxell, a), y_spherical_all(maxell, b)
    qc, uc, errors = [], [], []
    inner = 0j
    for ell in range(maxell + 1):
        ja, jb = j_spherical(ell, a), j_spherical(ell, b)
        ha, hb = ja + 1j * ya[ell], jb + 1j * yb[ell]
        q = -(1j ** (ell + 1)) * (2 * ell + 1) / (a * a * ha)
        u = (1j ** ell) * (2 * ell + 1) * (jb - ja * hb / ha)
        f = a * a * (ja * yb[ell] - ya[ell] * jb)
        errors.append(abs(u - f * q))
        qc.append(q)
        uc.append(u)
        inner += 4 * math.pi * u * q.conjugate() / (2 * ell + 1)
    samples = []
    for mu in [-1.0, -0.5, 0.0, 0.5, 1.0]:
        p = legendre_all(maxell, mu)
        q = sum(c * t for c, t in zip(qc, p))
        u = sum(c * t for c, t in zip(uc, p))
        samples.append({"mu": mu, "U_abs": abs(u), "pointwise_phase": (u * q.conjugate()).imag})
    ratios = []
    for ell in [0, 1]:
        ja, jb = j_spherical(ell, a), j_spherical(ell, b)
        ratios.append(abs(-ja / (ja + 1j * ya[ell]) + jb / (jb + 1j * yb[ell])))
    return {"a": a, "b": b, "maxell": maxell,
            "maximum_radial_identity_error": max(errors),
            "integrated_phase": inner.imag,
            "integrated_real_part": inner.real,
            "l0_l1_scattering_ratio_differences": ratios,
            "pointwise_samples": samples}


def gauge_test():
    # k=1, a=pi, eigenfunction j0(r), eta=-1/a.
    a = math.pi
    eta = -1 / a
    samples = []
    for r in [0.0, a / 3, a / 2, 2 * a / 3]:
        j0 = 1.0 if r == 0 else math.sin(r) / r
        layer = eta * a * cmath.exp(1j * a) * j0
        samples.append({"r": r, "layer_minus_eigenfunction_abs": abs(layer - j0)})
    return {"interior_samples": samples,
            "exterior_farfield_coefficient_abs": abs(eta * a * a * math.sin(a) / a),
            "physical_flux_selector_defect_abs": abs(eta),
            "exact_basis": "sin(pi)=0 and exp(i*pi)=-1; see complete proof."}


result = {"evidence_grade": "FLOATING_POINT_DIAGNOSTIC_NOT_CERTIFIED",
          "normalization": "k=1 for diagnostics only; exact paper formulas retain every k>0",
          "gauge": gauge_test(),
          "phase_tests": [pair_test(math.pi, 2 * math.pi, ell) for ell in [16, 24, 32]]}
output = Path(__file__).with_name("check_output.json")
output.write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
