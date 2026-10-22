# A: exact full-shell trial calculation

AUTHOR DERIVATION / CHECKPOINT. This is a diagnostic for the SAME fixed physical object, not a carrying P1, P2, or D result. No independent review or verification service has accepted this file. Novelty is UNRESOLVED; N is the predecessor checker.

## Statement and hypotheses

Use exactly the normalized material pair in `../../ACTUAL_GEOMETRY_AND_SOURCE.md`: a=12, h1=4, h2=8, w=((X^2+Y^2)^2-576X^2)/6912, psi=XY/24+X^2/120+Y/7, F=w^2+(Z-psi)^2. Let Omega=D2 minus closure(D1)={16<F<64}. The Dirichlet eigenvalues of the WHOLE shell, with multiplicity, satisfy

    lambda_2(Omega) < 1914931/1944810 < 1.

Consequently a hypothesis lambda_1>=1, or lambda_2>1 used to isolate a first simple mode near the physical frequency, is unavailable for this actual shell. This statement says nothing about whether 1 is an eigenvalue, its multiplicity, or the physical trace T. It provides no scattering pair or exclusion.

## Dependencies

The fixed object supplies a bounded smooth shell. The min-max principle used here follows directly from the complete Dirichlet spectral resolution: if a two-dimensional trial space has Rayleigh quotient below c, its nonzero vector orthogonal to the first eigenfunction has quotient at least lambda_2, so lambda_2<c. Compactness of H_0^1 into L2 and the positive Dirichlet inverse supply that resolution. The full-domain compactness argument is given in the completely read C065 proof, blob `af09427b0c5d05e6d16cfdc7d7c0c1fbaf3f4977`; no verdict is a premise. No exterior theorem or numerical eigenvalue is used.

## Complete calculation

Put t=Z-psi(X,Y). This shear has Jacobian one. Consider the two disjoint sheared boxes

    Q_+ = {|X|<5, |Y|<9, 4<t<15/2},
    Q_- = {|X|<5, |Y|<9, -15/2<t<-4}.

They are genuine open subsets of the same Omega, not replacement scatterers. To check containment, set s=X^2 in [0,25], v=Y^2 in [0,81]. The numerator W=(s+v)^2-576s decreases in s, since 2(s+v)-576<=-364, and increases in v. Thus

    -13775 <= W <= 6561,
    |w| < 2,
    16 < F < 4+225/4 = 241/4 < 64

inside each box. The bottom face of Q_+ can touch the inner wall at planar zeros of w, but its open interior is in Omega and zero extension of an H_0^1(Q_+) function is still in H_0^1(Omega). Approximate by compactly supported smooth functions in Q_+ to justify this; positive separation of the CLOSED boxes from the wall is unnecessary.

On Q_+ define

    v_+(X,Y,Z)=A(X) B(Y) C(t),
    A=cos(pi X/10), B=cos(pi Y/18),
    C=sin(2pi(t-4)/7),

and extend it by zero. On Q_- take v_-(X,Y,Z)=A(X)B(Y)C(-t), extended by zero. Both have zero trace on their box boundary, are nonzero, and belong to H_0^1(Omega). Their supports are disjoint, so both their mass and energy cross terms vanish.

For a function v(X,Y,t), the physical gradient is

    (v_X-psi_X v_t, v_Y-psi_Y v_t, v_t).

The mixed energy terms integrate to zero because their t factor is integral C C'=0. The horizontal energy ratios are pi^2/100 and pi^2/324, and the vertical ratio is 4pi^2/49. For the normalized A^2 and B^2 weights,

    E[X^2]=25(1/3-2/pi^2),
    E[Y^2]=81(1/3-2/pi^2).

These identities follow by writing cos^2 z=(1+cos 2z)/2 and integrating x^2 cos(pi x/L) twice by parts on [-L,L]. Each weight is even. Since

    psi_X=Y/24+X/60,
    psi_Y=X/24+1/7,

the XY and X cross moments vanish, and

    E[|grad psi|^2]=1/49+(55/288)(1/3-2/pi^2).

The exact quotient of either trial is therefore

    Q = pi^2/100 + pi^2/324
        +(4pi^2/49)[1+1/49+(55/288)(1/3-2/pi^2)]
      = (3951137/38896200)pi^2 - 55/1764.

For an elementary exact bound pi<22/7, integrate the positive function x^4(1-x)^4/(1+x^2) on (0,1). Polynomial division gives its integral as 22/7-pi, using arctan(1)=pi/4. Hence pi^2<484/49<10. Thus

    Q < 1914931/1944810,
    1-1914931/1944810 = 29879/1944810 > 0.

Every nonzero real or complex linear combination of v_+,v_- has the same Rayleigh quotient Q. Applying the full-domain min-max principle proves the statement. Neither trial is declared an eigenfunction or a physical total field. No angular mode is discarded.

## Scope and first unsupported implication

This is an upper bound on the second eigenvalue of the actual WHOLE shell. It does not create a two-dimensional eigenspace at 1. In particular, `two loops -> two resonant amplitudes` remains unsupported. Inferring the sign or size of the plane-forced residual from this trial bound would be the first unsupported implication. Inferring absence of an eigenvalue at 1 would also be invalid.

If a root existed, the real and imaginary parts of the actual U1 in Omega would be independent: a real linear dependence would propagate in connected G1 and contradict the sinusoidal unit-plane leading term along a distant ray. They would then lie in the full eigenspace at 1. The trial bound places two eigenvalues STRICTLY BELOW that value; it does not decide the required higher eigenspace or either Cauchy dataset.

## Reproduction and actual failures

Read the analytic calculation above, then run `node results/c018_topology/T012/authors/A/exact_shell_trial.mjs` from the generation workspace. It uses BigInt rational arithmetic only and checks the rectangle bounds and quotient simplification. Its successful raw response is saved under `evidence/`.

The first attempt `python -B .../exact_shell_trial.py` returned exit code 1 with empty output. The second, `py -3 -B .../exact_shell_trial.py`, returned exit code 1 because `py` was not recognized. Those failures are retained; neither is reported as a successful computation. The Python source is retained as an unexecuted equivalent. No install, environment repair, scattering solve, scan, optimization, or floating-point experiment occurred.
