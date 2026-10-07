# Phase052 next action

Same session/Goal, DEVICE=A, RETHLAS_ONLY, lead gpt-6-astra / ultra; hidden backend UNVERIFIED. This file precedes the new computational attack.

Test the exact operator R(a,b)=U_(D_a)|Sigma_b, where U_(D_a) is the COMPLETE coefficient-one-plane outgoing Dirichlet solution, D_a is a positive smooth axisymmetric radial solid, and Sigma_b is a strictly separated enclosing positive smooth radial wall. The exploratory existence hypothesis is that a useful near-root of this operator can be reached while the old-wall solution, radial separation and nonzero shell field remain controlled. No near-root, exact root, invertible derivative or continuation is assumed.

Physical payoff: an exact zero R(a,b)=0 would immediately give one original-admissible same-plane counterpair D_a and the solid bounded by Sigma_b. Axisymmetry and radial graphs restrict a possible construction only; they are not substituted into the uniqueness target. Scaling/rotation back from k=1,d=e3 would need an exact check if a candidate reaches that point.

The new test eliminates the outgoing coefficients by solving the inner boundary response at EVERY geometry evaluation, then propagates THAT SAME response to the outer wall. It does not optimize two independent fields or ignore the change of outer trace caused by the inner solve. Source rings lie strictly inside the inner radial solid. Their complete outgoing Green fields contain all angular modes, although ring quadrature, source discretization and boundary fitting are numerical approximations requiring independent checks. No discrete field is silently identified with the exact Dirichlet solution.

Decisive hostile tests: evaluate old-wall errors on independent denser nodes (including poles), change source resolution and ring quadrature at FIXED reached geometry, then compare the full complex outer trace of each recomputed inner response. A useful physical seed needs both small old-wall errors and a stable small whole outer trace, with positive separation and retained field mass. A finite least-squares decrease without these checks is not success. The exact residual correction e solves the outgoing problem e=-V on the WHOLE inner wall and changes the outer residual by e|Sigma; the calculation must retain this term.

Relevant antecedents: phase050's common finite response never solved the inner Dirichlet problem, and its off-axis defects were order one; phase051 scalar pressure ordering is false. Neither answers this actual-response search. The contemplated shell real/imaginary-eigenfield argument was screened before use: linear independence/multiplicity alone still omits the exterior Cauchy matching and adds no new physical implication, so it is not being packaged as a theorem.

Unproved remaining premises: a useful actual near-root, rigorous full-boundary residual/inverse bounds at it, an all-mode coupled real-wall correction, and exact endpoint admissibility. No numerical tolerance supplies any of them. If the executed search fails to produce a useful seed, preserve the exact evidence and its limited scope rather than certify another generic route failure.

Environment test: the allowed installed Python has no numpy, scipy, sympy or mpmath. Use standard-library numerical linear algebra; install nothing and change no runtime. This is a tooling constraint, not a mathematical obstruction.
