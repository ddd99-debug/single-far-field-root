# Author B first actual-source checkpoint

2026-10-02T12:12Z; author derivation, not reviewed or service submitted.
Requested gpt-6-astra / ultra, backend UNKNOWN, RH_MODE=RETHLAS_ONLY.

An alternative to the axis endpoint attack is emerging at the equator.
Put t=kr, K=40, w_l(t)=j_l(t)y_l(40)-j_l(40)y_l(t), and
c_(2n)=binom(2n,n)/4^n. Exactly

    Re U(t,0) = sum_(l even) (2l+1)c_l y_l(40)w_l(t)
                                      /(j_l(40)^2+y_l(40)^2).

There is no alternating angular factor: i^(2n)P_(2n)(0)=c_(2n)>0.
For every l>=40 the barrier l(l+1)>1600 and the nonzero outer
Wronskian imply w_l(t)>0 throughout 0<t<40. A finite check of
y_40(40)<0 and y_41(40)<y_40(40) would imply y_l(40)<0 for all
l>=40 by the exact order recurrence. Therefore the ENTIRE high even
tail has negative real sign; a negative finite partial sum becomes an
upper bound for the full field. This is not a finite-mode model.

The fixed-point 240-decimal diagnostics in raw/ show the partial sum
through l=40 negative at each listed radius 1,5,...,39.99. The complete
N240 diagnostic is more negative (the t=5 tail is not controlled in that
diagnostic). None of these samples is a global or interval certificate.

This could exclude any enclosing wall, including nonstarshaped walls:
the first exit along an equatorial ray would have to be a zero of U.
No axisymmetry theorem about the putative wall is needed for that step.

Current nonautomatic arrow: certify the finite low-order sum on the full
interval (0,40), separately controlling t down to zero and the known
factor 40-t at the original wall. I am implementing rational outward
interval arithmetic plus a real ODE derivative enclosure, without installs.

The shell Cauchy-data calculation alone gives two independent real
Dirichlet eigenfunctions and no contradiction. Common-factor/ratio
literature assumes equality of entire nodal sets, which a common boundary
does not provide. These alternatives are being retained as scoped failures.
