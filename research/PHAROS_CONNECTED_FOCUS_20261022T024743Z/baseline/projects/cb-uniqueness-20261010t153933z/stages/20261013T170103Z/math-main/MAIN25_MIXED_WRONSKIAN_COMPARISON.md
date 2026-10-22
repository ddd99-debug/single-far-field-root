# Main25 — what the two conserved mixed currents can independently supply

2026-10-14, same Stage11. AUTHOR_UNVERIFIED. This is main's own algebraic
comparison for the existing N07 assignment. N06's complete weighted-domain
work is author advice, not an accepted premise. No native submission.

Keep the original shell, U, g=p-e_*, rho=|U|, theta, beta, a=rho|beta|²,
and the complete canonical conditional mean phi. Both U and g solve the
same Helmholtz equation. Set

    J_- = bar U grad g - g grad bar U,
    J_+ = U grad g - g grad U.

Both currents are smooth on the complete shell and have divergence zero.
Their inward-phase wall fluxes have the same sign convention: at a wall
whose inward phase is alpha, J_-·nu_out = |partial_n U| p exp(-i alpha),
and J_+·nu_out = |partial_n U| p exp(i alpha). This includes inner
alpha=arg q and outer alpha=arg(-r); no zero value is assigned to g=p.

On rho>0 their phase-normal contractions are

    beta·J_± = exp(±i theta)
                 [rho beta·grad g - g grad rho·beta ∓ i a g].       (25.1)

Thus the currents measure the DIFFERENCE of the angular derivative flux
and a radial-amplitude mixed flux. They do not separately measure the
angular derivative H_g appearing in N06.

For an exact finite-level version, fix a regular epsilon>0 and integrate
div(h(theta)J_±) on {rho>epsilon}. There are no hidden boundaries:

    int_(rho>epsilon) h'(theta) beta·J_±
          = int_(rho=epsilon) h(theta) J_±·nu_epsilon.             (25.2)

All three terms of the level flux must stay until a justified limit:
exp(±i theta)[epsilon partial_n g-g partial_n rho
                              ∓ i epsilon g beta·nu_epsilon].
The middle term has the complete two-sided nodal and both-wall measure
limit from N06. Vanishing of the two epsilon terms in this particular
pairing must be established; this note does not silently borrow an
unweighted H1 trace for psi. N07 is already assigned that full check.

Here is the precise algebra AFTER that limit, conditional on the full
level/cutoff justification. Use bilinear circle distributions

    N=theta_*(a g dx)=a_T phi,
    H=theta_*(rho beta·grad g dx),
    D=theta_*(g grad rho·beta dx),  K=H-D.

If the separate D density is not yet integrable, D denotes the finite
part fixed by (25.2), not an assumed ordinary integral. The two equations
are

    -K' - iN' + iK - N = W_g,
    -K' + iN' - iK - N = W_g.                                  (25.3)

The complete W_g includes both nodal phases and the original p-weighted
q/r walls exactly as N06(2.8). Taking difference and sum gives

    K=N',                   N''+N=-W_g.                        (25.4)

The second equation is precisely the already obtained full angular
composition identity. The first gives an explicit version of what it
did not separate: H=N'+D. Therefore the canonical cross term becomes

    C_psi = int bar(phi') [H-a_T phi']
          = int bar(phi') [D+a_T' phi].                         (25.5)

This retains a mixed radial derivative of the ACTUAL g=p-e_* and U. A
bound on the phase energy alone does not bound it with an opposing sign.
Nor can D be set to zero from div(rho² beta)=0; differentiating the extra
factor g/rho gives exactly H-D. If a nonzero level defect remains, it
must be inserted into (25.3)--(25.5), not discarded to strengthen them.

Consequently the two first-order conservation laws offer a concrete test
of a different representation of the missing source correlation. They
do not, by their formal algebra alone, provide an additional restriction
beyond the second-order angular identity plus this radial flux. The
remaining possible new input is the original exterior source equation
U=p-S_-q coupled to the complete transverse response, not a scalar
Wronskian renamed as an inequality. This is a scoped comparison of this
particular test, not abandonment or refutation of general N.

Main personally derived (25.1)--(25.5). N07 may independently verify or
correct all limits and signs. N/X/CB/SC remain OPEN; no physical object,
source density, incoming data, or resonant coefficient has been changed.
