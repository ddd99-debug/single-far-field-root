"""Certified local curvature test for the exact two-hemisphere candidate.

Uses only the existing python-flint installation.  All input constants are
integers or exact rational expressions.  No binary64 values, quadrature,
finite differences, fitted coefficients, or truncated user series are used.

The identity H(2) = 0 is exact algebra, proved in the accompanying report;
the printed ball for H(2) is a consistency diagnostic, not that proof.
"""

import datetime
import platform
import sys

import flint
from flint import acb, arb, ctx


def show(name, value):
    print(name + " = " + value.str(50, radius=True, more=True))


def strictly_between_rationals(name, value, lo_num, hi_num, denominator):
    lo = arb(lo_num) / denominator
    hi = arb(hi_num) / denominator
    assert value > lo, name + ": lower bound not certified"
    assert value < hi, name + ": upper bound not certified"
    print(
        "CERTIFIED "
        + str(lo_num)
        + "/"
        + str(denominator)
        + " < "
        + name
        + " < "
        + str(hi_num)
        + "/"
        + str(denominator)
    )


def exterior_axis_jet(t_integer):
    """Return r(t), r'(t), r''(t) for r=1-c*exp(i*delta)."""
    t = arb(t_integer)
    radius = (t * t + 1).sqrt()
    delta = radius - t
    c = (1 + t / radius) / 2
    cp = 1 / (2 * radius**3)
    cpp = -3 * t / (2 * radius**5)
    dp = t / radius - 1
    dpp = 1 / radius**3
    phase = acb(delta.cos(), delta.sin())
    imaginary_unit = acb(0, 1)
    r = 1 - c * phase
    rp = -phase * (cp + imaginary_unit * c * dp)
    rpp = -phase * (
        cpp - c * dp * dp
        + imaginary_unit * (2 * cp * dp + c * dpp)
    )
    return r, rp, rpp


def main():
    ctx.prec = 256
    ctx.threads = 1
    print("task = exact_mixed_hemisphere_axis_zero_curvature")
    print("utc = " + datetime.datetime.now(datetime.timezone.utc).isoformat())
    print("python = " + sys.version.replace("\n", " "))
    print("executable = " + sys.executable)
    print("platform = " + platform.platform())
    print("python_flint = " + flint.__version__)
    print("FLINT = " + flint.__FLINT_VERSION__)
    print("precision_bits = " + str(ctx.prec))
    print("normalization = t = k*z, z0 = 2/k, source centers 0 and -d/k")
    print("exact_input = integers and rational arithmetic only")
    print("arithmetic = Arb/acb midpoint-radius ball arithmetic")

    r1, rp1, rpp1 = exterior_axis_jet(2)
    r2, rp2, rpp2 = exterior_axis_jet(3)
    y1, y2 = -r1.imag, -r2.imag
    separation = r1.real / y1 - r2.real / y2
    assert y1 > 0 and y2 > 0 and separation > 0

    lam1 = -1 / (y1 * separation)
    lam2 = 1 / (y2 * separation)
    h0 = 1 + lam1 * r1 + lam2 * r2
    hp = lam1 * rp1 + lam2 * rp2
    hpp = lam1 * rpp1 + lam2 * rpp2

    norm_sq = hp.real**2 + hp.imag**2
    cross = (hpp * hp.conjugate()).imag
    curvature_numerator = cross + 2 * norm_sq
    imaginary_curvature = curvature_numerator / (4 * norm_sq)

    # H(2)=0 exactly, so these are the exact product-rule derivatives of G.
    imaginary_unit = acb(0, 1)
    phase_at_two = acb(arb(2).cos(), arb(2).sin())
    gp = phase_at_two * hp
    gpp = phase_at_two * (hpp + 2 * imaginary_unit * hp)

    for name, value in [
        ("r1", r1),
        ("r2", r2),
        ("y1", y1),
        ("y2", y2),
        ("Delta", separation),
        ("lambda1", lam1),
        ("lambda2", lam2),
        ("H2_ball_enclosure_diagnostic", h0),
        ("Hprime2", hp),
        ("Hsecond2", hpp),
        ("Gprime2", gp),
        ("Gsecond2", gpp),
        ("N_abs_Gprime2_squared", norm_sq),
        ("Im_Hsecond_conj_Hprime", cross),
        ("C_Im_Gsecond_conj_Gprime", curvature_numerator),
        ("B_Im_Gsecond_over_4Gprime", imaginary_curvature),
    ]:
        show(name, value)

    strictly_between_rationals(
        "N_abs_Gprime2_squared", norm_sq, 25137, 25138, 10000
    )
    strictly_between_rationals(
        "C_Im_Gsecond_conj_Gprime", curvature_numerator, 44993, 44994, 10000
    )
    strictly_between_rationals(
        "B_Im_Gsecond_over_4Gprime", imaginary_curvature, 44747, 44748, 100000
    )
    assert not gp.contains(0)
    assert curvature_numerator > 0
    print("CERTIFIED Gprime(2) does not contain zero")
    print("CERTIFIED C > 0")
    print("physical_scaling: |g'(2/k)|^2 = k^2*N; Im(g''*conj(g')) = k^3*C")
    print("physical_scaling: Im(g''/(4*g')) = k*B")
    print("VERDICT = CERTIFIED_LOCAL_NODAL_SURFACE_OBSTRUCTION")
    print("scope = only the exact axial zero x0=2*d/k; no global exclusion")


if __name__ == "__main__":
    main()
