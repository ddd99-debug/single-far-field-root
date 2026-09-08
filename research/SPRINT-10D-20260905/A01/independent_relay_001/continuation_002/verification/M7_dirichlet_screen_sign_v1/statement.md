# Scalar sign monodromy for a sound-soft planar screen

Fix the original k>0 and d in S^2 and p(x)=exp(ikx dot d). Choose a unit
normal nu perpendicular to d and a>0. Let Gamma={x:x dot nu=0, |x|<a},
Sigma=closure(Gamma), C=boundary(Gamma) in that plane, and
E=R^3 minus Sigma. There exists a scattered field v on E, solving
Helmholtz, satisfying the outgoing Sommerfeld condition, and with
finite H^1 energy in E intersect every bounded ball, such that the total
field U=p+v has zero Dirichlet traces on both faces of Gamma.

The field can be specified exactly as v=S_pot phi, where phi is the
unique element of tilde H^(-1/2)(Gamma) satisfying the bounded coercive
single-layer integral equation S_k phi=-p|Gamma. Here S_pot uses the
outgoing kernel exp(ik|x-y|)/(4pi|x-y|), and S_k is its common trace.
The space tilde H^(-1/2)(Gamma) is the closure of C_c^infinity(Gamma)
in H^(-1/2) of the whole supporting plane.

This nonzero U is even under reflection R(x)=x-2(x dot nu)nu. Its analytic
germ from either side of each interior point of Gamma continues across
the plane as minus the actual germ on the other side. For any unit e
perpendicular to nu and any 0<epsilon<a, continuation along

    gamma(t)=(a+epsilon cos t)e+epsilon sin t nu, 0<=t<=2pi,

returns the germ -U at the same base point. A second traversal returns
U. The two germs are distinct. On the exterior of a containing ball,
the returned total branch has the form -p-v, with incident coefficient
-1 and outgoing part -v. Relative to the original coefficient-one
incidence, its scattered remainder -2p-v is not outgoing.

Thus a local sound-soft trace condition, even with a fixed-plane incoming
wave and an outgoing initial scattered field, does not force scalar
analytic-continuation monodromy to be trivial. The local conserved current
Im(conjugate(U) grad U) is identical for U and -U, so it cannot distinguish
these two branches.

This is an exact auxiliary screen theorem. The zero-thickness disk with
an edge is not an admissible bounded open C-infinity one-sided obstacle.
The returned branch fails the original incidence normalization, and no
distinct admissible physical equal-data pair is asserted. The original
uniqueness/counterexample problem remains unchanged.
