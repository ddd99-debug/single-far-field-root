"""Rigorous signs for the demodulated sound-soft spherical pressure (python-flint)."""
from flint import acb, arb, ctx


def check_at(mu, lower, upper):
    radius = 7
    imag = acb(0, 1)
    h_old = -imag * acb(0, radius).exp() / radius
    h_now = h_old * (arb(1) / radius - imag)
    p_old, p_now = arb(1), mu
    partial = -imag / (radius**2 * h_old)
    partial += 3 * imag * (-imag) * p_now / (radius**2 * h_now)
    for ell in range(2, 46):
        h_old, h_now = h_now, (arb(2 * ell - 1) / radius) * h_now - h_old
        p_old, p_now = p_now, ((2 * ell - 1) * mu * p_now - (ell - 1) * p_old) / ell
        partial += (2 * ell + 1) * imag**ell * (-imag) * p_now / (radius**2 * h_now)
    assert abs(h_old / h_now) < arb(1) / 10
    assert abs(1 / h_now) < arb(2) / 10**30
    tail = arb(1) / 10**29
    value = (acb(0, -radius * mu).exp() * partial).imag
    assert lower < value - tail and value + tail < upper
    print(mu.str(7), lower.str(7), upper.str(7), value.str(18), "tail < 1e-29")


if __name__ == "__main__":
    ctx.prec = 192
    check_at(arb(-1), arb(-2032) / 1000, arb(-2030) / 1000)
    check_at(arb(7) / 10, arb(92) / 1000, arb(94) / 1000)

