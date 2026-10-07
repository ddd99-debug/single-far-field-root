# A physical sound-soft obstacle with an exterior phase vortex

AUTHOR_CANDIDATE_UNVERIFIED. The following is a one-obstacle existence theorem. It does not construct two equal-data obstacles and does not resolve original single-far-field uniqueness.

For every fixed k>0 and d in S^2 there is a bounded open C-infinity one-sided obstacle D in R^3, with connected exterior, such that its physical sound-soft total field

    U(x)=exp(ik x dot d)+u^s(x)

has a regular complex zero x_* in the exterior. Here (Delta+k^2)U=0 throughout that exterior, U=0 on the entire obstacle boundary, and u^s is outgoing. Regular complex zero means that the real 2-by-3 Jacobian of (Re U, Im U) has rank two at x_*.

Consequently the zero set is a smooth curve near x_*, and a sufficiently small oriented closed curve gamma in the exterior, linking that local zero curve once, satisfies

    integral_gamma Im(conjugate(U) grad U)/|U|^2 dot dx = 2 pi.

The obstacle can be obtained by smoothing a sufficiently thin solid neighborhood of a sphere with two small circular windows removed. Its cavity remains connected to infinity through the windows. The proof specifies sequential small-parameter choices by proved convergence, rather than furnishing a numerical radius or a floating-point root.

The complete construction uses these two intermediate assertions, proved in PROOF.md:

1. For a sphere of nonresonant radius R and two geodesic windows of radius epsilon centered at q_j=R omega_j, the physical Dirichlet-screen field in the ball obeys, on every compact interior set and in every C^m norm,

   epsilon^(-3) U_(R,epsilon)(x)
      -> kappa sum_(j=1)^2 g_R(q_j) K_R(x,q_j),

   as epsilon ->0. Here g_R is the exterior normal derivative of the physical closed-sphere field, K_R is the interior Dirichlet Poisson kernel at the same real frequency, and kappa>0 is the integral over the unit disk of the unique finite-energy solution of 2|D|psi=1 with zero exterior value. R is held fixed in this limit.

2. For each fixed such two-window screen, physical fields of smooth solid thickenings converge in C^m on compact subsets away from the screen. The thickenings are bounded open C-infinity obstacles with connected exteriors. The coefficient-one incident plane and outgoing condition are unchanged in this passage.

A radius R is then chosen close to alpha/k, where alpha is the first positive zero of spherical j_1, but is never chosen at an interior eigenfrequency. The simple degree-one pole of K_R and two non-collinear complex normal derivatives produce a transverse zero. Epsilon and the solid thickness are chosen afterwards; no interchange or uniformity of the three limits is assumed.

This result, if accepted after independent verification, refutes the broad assertion that a complete admissible single-plane-wave sound-soft scattering field has no exterior phase vortices. It does not refute the narrower possibility that the vortices required by a second equal-data obstacle cannot lie in a bounded domain with zero total field on its entire boundary. No such second boundary is constructed here, and a globally closed zero curve is not claimed.
