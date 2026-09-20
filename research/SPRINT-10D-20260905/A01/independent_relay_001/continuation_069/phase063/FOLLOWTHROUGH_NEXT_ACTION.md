# Dependent physical cost test, within the same stage

Prepared after actual req1 dispatch; req1 is pending, not presumed correct. This is purpose B paired with the actual direct-trace correction in purpose A, not a new stage or master.

Claim to test: even if every old A/C wall and the real target B are allowed to move, no uniform full-complex-wall correction map with a finite Sobolev loss and locally Lipschitz real C^(2,alpha) control can exist at a fixed admissible geometry. More sharply, high-frequency perpendicular complex trace targets require either superalgebraically large old-wall first-order controls or a nonlinear shape displacement of order at least sqrt(error amplitude).

Actual map: Fcall(rho,r)=U_(D_rho)(x+r(x)nu_B(x)) pulled to the WHOLE original B, D=A union C. Both A/C response loads are -rho partial_nu u; target transport is r partial_nuB u. All interactions/outgoing corrections remain. Q and E are not frozen under moving A/B; this test is directly on the complete T map.

Decisive calculation: on a patch where g=partial_nuB u is nonzero, project a complex trace by pi_g f=Im(bar g f)/|g|. This annihilates every real target transport r g. The old-wall response kernel is smooth across the separated walls. A compactly supported oscillatory test therefore has an adjoint of size O(n^-N) in every fixed old-wall Sobolev norm. Derive the FULL nonlinear C² remainder from the actual pulled-back exterior form, not from a frozen field, and compare it to epsilon times the oscillatory target. If g is identically zero, target transport is absent and a fixed real projection suffices.

Hostile limits: the estimate does not rule out the particular residual -T, isolated exact physical pairs, nonsmooth or non-Lipschitz selection, analytic weighted inverses, or a specially constrained residual family. It must not be promoted to original uniqueness. The quantitative cost alternative, rather than compactness alone, is the proposed new load-bearing result.
