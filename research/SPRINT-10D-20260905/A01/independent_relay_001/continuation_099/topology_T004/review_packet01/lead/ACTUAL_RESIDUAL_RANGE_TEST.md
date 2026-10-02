# Actual residual versus real linear control — lead research draft

Status: AUTHOR_DERIVATION. This is a source-correct range test, not a full original pair, full uniqueness result, or accepted terminal theorem. All fields below are the actual coefficient-one plane responses. It is stronger than the arbitrary-RHS smoothing observation in one precise direction, but its elementary optical/flux provenance must be credited. The joint-control escape is retained.

## Setup and standard forward derivative

Take any two smooth strictly nested finite materials D_- compactly inside D_+, with connected physical exteriors and positive wall separation. Their actual total fields U_-,U_+ use the SAME fixed plane p. On Gamma=boundary D_+, set F=U_-, q=partial_nu U_-, b=partial_nu U_+. Define E as the complete outgoing exterior Dirichlet solution operator of D_+, Lambda=partial_nu E, and H as its full far-field map. Thus

    w=U_--U_+=E F, q-b=Lambda F, delta_f=H F.

Write gamma=k/(16 pi^2) for the normalization w=exp(ikr) delta_f/(4 pi r)+O(r^-2). The earlier direct Green identities give

    M(F):=integral_Gamma Im(conj(b)F)=gamma||H F||^2.       (1)

This is an identity for the ACTUAL residual F; it is not true for arbitrary exterior Dirichlet data F. In this section D_+ is fixed, hence b,E,H are fixed. A smooth real normal inner motion h has actual derivative W_h, outgoing with the complete inner trace -h partial_nu U_-. Its outer trace is K h, and the derivative of delta_f is H K h. Standard smooth forward differentiability is required and must be fully sourced/proved in a carrying packet.

## Exact radial-direction exclusion

Differentiate (1) along this actual inner motion:

    M(K h)=2 gamma Re <H F,H K h>.                        (2)

If K h=cF for some real nonzero c, equations (1),(2) imply cM(F)=2cM(F), hence M(F)=0. Radiation positivity and Rellich then imply F=0. Consequently at EVERY unmatched actual pair,

    K h=cF, h real, c real nonzero, has NO solution.       (3)

This holds for all smooth real velocities, including analytic ones. It does not rely on compactness, finite-dimensional rank, a small residual, simplicity, an assumed inverse or a chosen spectral projection. In particular an exact full residual Newton equation K h=-F with the outer wall fixed is impossible even when the RHS is the actual source-specific residual.

There is also a useful quantitative projection defect. Put e=K h-cF. Then (1),(2) give exactly

    M(e)-2 gamma Re <H F,H e>=c M(F).                    (4)

In any chosen norm X for which both M and H are bounded,

    |c| gamma||H F||^2
      <= (||M||_(X*)+2 gamma||H F|| ||H||_(X->L2))||e||_X.

This lower bound depends on the fixed ACTUAL pair. It is not coercivity of the far-field map in a full boundary norm and need not be uniform in a varying construction. A method allowing quadratic residual errors can evade the exact linear obstruction; a curved nonlinear reachable set can still contain zero.

## Moving the outer wall: retain the explicit escape

Let the outer real normal velocity be t, pulled back to Gamma. The full derivative of F is K h+q t. If an exact joint Newton direction exists,

    K h+q t=-F.                                         (5)

Substitute K h=-F-q t into (2). Polarizing the full outgoing flux identity gives, for arbitrary smooth exterior data g,

    2 gamma Re <H F,H g>
      =Im integral (conj(F)Lambda g+conj(g)Lambda F).     (6)

Using q=b+Lambda F, cancellation of the purely real t|Lambda F|^2 terms yields the necessary scalar condition

    M(F)+Im integral_Gamma conj(F)Lambda(q t)=0.           (7)

This derivation differentiates only the INNER motion in the fixed outer chart, so it does not hide a shape derivative of the outer DtN. Equation(7) is necessary, not sufficient. It makes clear exactly what the moving outer wall must supply to escape (3). At q=0 it creates no extra control and the complete equation(5), including the value there, is still required.

For smooth data let a_F=Im(conj(Lambda*F)q), with Lambda* defined by the complex L2 pairing. Then (7) is integral t a_F=-M(F), and for any real control norm Y with this functional continuous,

    ||t||_Y >= M(F)/||a_F||_(Y*)                         (8)

when the denominator is positive; a_F=0 would prohibit (5) for F!=0. This does NOT show that a_F vanishes for the concrete candidates, nor that the cost exceeds their geometric budget. Near a hypothetical root both numerator and denominator change, and no uniform conclusion is asserted.

## Contribution and first open arrow

C069's exact staged statement explicitly left the particular actual direction -T outside its arbitrary-compatible-RHS cost exclusion. Formula(3) addresses that direction only when the outer wall is fixed. This comparison is a scope statement, not worldwide novelty and not an invocation of C069's theorem. The mechanism is the classical lossless scattering flux constraint, independently derived in the lead note. PRE-N2 supplies the correct density distinction, not a matching theorem.

The main C099 problem permits both walls to move. The first open arrow is therefore a source-specific estimate or attainable control for (5), including (7), full pointwise second-phase equations, real divisibility at q zeros, nonlinear remainder and a positive-gap endpoint. An exact fixed-outer linear obstruction alone is not a reason to stop this stage.
