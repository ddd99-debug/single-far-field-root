# R010 coordinator: actual corner projective jets, an explicit diagnostic

2026-10-19. AUTHOR_DERIVATION / D, not a branch exclusion or an independently reviewed result. This calculation was performed by the outer coordinator while the original native main and three authors pursued their first independent attacks. It does not replace the native main's mathematical confluence. No new illumination or physical matching is used.

## Actual object and dependencies

Take an exposed switch x0 in the R001 X2 comparison geometry. In positively oriented Euclidean coordinates centered at x0, the first original wall is tangent to the x-axis, its physical fluid is above it, and the second exposed ray has angle alpha in (0,pi). The shared E sector is 0<theta<alpha. Both original fields have identical one-sided jets at x0: their derivatives agree in E and extend smoothly to their own walls. This statement is about jets, not physical continuation through either material.

Use R001 B/BOUNDARY_JET_PROOF_001, ROOT_TWO_PHASE_CONTACT_001 with ROOT_ERRATA_001, and C/ACTIVE_FILLED_CELLS. These proofs and both original first reports have been read; their old review scope is not enlarged. After one fixed nonzero complex rotation/scaling of the two actual phases, write the common leading jets

    u = A r^m sin(m theta) + O(r^(m+1)),
    v = B r^n sin(n theta) + O(r^(n+1)),
    A != 0, B != 0 real, n>m>=2.

The complete u may have real higher terms below degree n. The complete v has no terms below n by its actual finite wall order. At the second zero ray, m alpha and n alpha are integral multiples of pi. Put ell=n-m>0. Physical smooth curvature changes only the next order of the respective normal traces; it does not change the leading ratios below.

## Leading projective variation on the two actual walls

Orient each ray away from x0 and use r>0 as its leading arclength. For a ray at angle theta0 that is a common zero of the two leading harmonics, the material normal at its endpoint is one of the two real unit angular normals. Its sign occurs in both phases and cancels. Therefore

    (partial_nu v)/(partial_nu u)
      = (n B)/(m A) [cos(n theta0)/cos(m theta0)] r^ell
        + O(r^(ell+1)).                                      (1)

To justify (1), evaluate the gradient of the actual Taylor expansion along the smooth wall: the point differs from r e_(theta0) by O(r^2), and its normal differs from the limiting angular normal by O(r). The leading u and v normal terms have degrees m-1 and n-1, with nonzero cosine factors. Division thus produces the claimed leading term. All remainders remain present; no neighborhood complex analyticity is used.

For the projective phase of the correspondingly rotated actual q,

    Theta = (q_u+i q_v)/(q_u-i q_v)
           = 1 + 2 i c(theta0) r^ell + O(r^(ell+1)),
    c(theta0) = (n B)/(m A) cos(n theta0)/cos(m theta0).        (2)

The quadratic ratio error is O(r^(2ell)), which is included in O(r^(ell+1)) because ell>=1. Restoring the constant complex rotation multiplies Theta by one fixed unit complex number. For the four original rays, set c0=nB/(mA) and epsilon=(-1)^((n-m)alpha/pi); the exponent is an integer. Then

    c(0)=c0,
    c(alpha)=epsilon c0,
    c(pi)=(-1)^ell c0,
    c(alpha+pi)=epsilon (-1)^ell c0.                          (3)

The two halves of each individual original wall match their smooth signed arclength expansion automatically. The projective values at the switch agree, but this does not assert equality of derivatives in an arclength coordinate formed by joining two different wall arcs.

For example, a cell joins rays alpha and pi. With a signed perimeter parameter passing through the vertex, equality of the first potentially nonzero order-ell derivatives would require c(pi)=(-1)^ell c(alpha), or epsilon=1. There is no hypothesis requiring that extra differentiability on the cornered perimeter. Thus epsilon=-1 is not an inconsistency. The same observation applies to the filled envelope: it is Lipschitz and cornered, not an additional smooth original material.

## What this does and does not add

This calculation records the higher-order sign factor that is lost if one silently smooths the projective phase through a corner. It only refines the local diagnostic; it does not establish a new fixed-source exclusion. Smoothness of Theta on each original wall and common vertex values permit the corner behavior (3). They do not impose a winding number, phase monotonicity, zero vortex count, or smoothness of a newly connected perimeter.

The original plane wave enters the existence of the two nontrivial actual phase orders through the R001 far-field argument. It has not yet supplied a new whole-graph restriction in (1)-(3). Any consumer seeking a contradiction must prove a separate actual global constraint rather than impose extra corner differentiability. Both full original walls, their real normals, and their higher source remainders remain unchanged.

First unproved step for this route: a constraint from the original fixed source on the full collection of actual edge functions and their corner data which is stronger than those original local jet relations and topological bookkeeping. No such constraint is proved here. M, N2, X2, and the original uniqueness target remain unproved by this diagnostic.
