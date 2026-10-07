# Sign convention for the actual forcing probe

The root's exact polynomial integration uses the Condon--Shortley function

    P_l^1(t) = -sqrt(1-t^2) P_l'(t).

Its azimuthal basis is exp(i phi) P_l^1(t), whose squared spherical norm is
4*pi*l*(l+1)/(2*l+1). With T=(K D0+conjugate(K) D2)/kappa, the actual
quadratic forcing has central azimuthal amplitude Q_1=-sqrt(1-t^2) T.
Consequently its imaginary coefficient in THIS negative basis is

    q_l = Im integral_{-1}^1 (1-t^2) T(t) P_l'(t) dt
                  / [2*l*(l+1)/(2*l+1)],

exactly the formula in actual_forcing_arb_probe.py. The saved q_a,q_b and
forced inner coefficient refer to this basis.

The independent range worker instead uses the positive basis
T_l=+sqrt(1-t^2)P_l'. Every q and c is therefore the negative of the root
probe's corresponding coefficient. Their moduli and growth diagnostics
are identical. The division formula
(Re(tau_l)*q_a,l-q_b,l)/Im(tau_l) is valid consistently in either basis.

The raw program and raw finite-ball results are retained unchanged.
This explicit convention resolves the apparent sign discrepancy; no
growth or solvability conclusion is inferred by changing conventions.
