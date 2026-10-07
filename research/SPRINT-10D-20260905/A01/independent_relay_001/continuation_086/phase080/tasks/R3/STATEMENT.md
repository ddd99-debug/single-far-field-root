# C086 R3: an actual finite-wavelength four-source return obstruction

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Requested model gpt-6-astra / ultra; effective backend UNVERIFIED. This is a complete author-side scoped argument, not an independently verified theorem or an original counterpair.

Fix the ORIGINAL k>0, d in S² and coefficient-one incident plane p(x)=exp(ik d·x). Only scattered fields are outgoing. Choose a real rotation O with Oe3=d. In dimensionless coordinates y=k Oᵀx put

    T(n)=n1³−3 n1 n2²,
    R(n)=[n3²+(n1²+n2²)/4]^(−1/2) [1+T(n)/10],
    D*={rho n: n∈S², 0≤rho<R(n)},
    D=k^(−1) O D*.

This is one independently defined, bounded, smooth, strictly star-shaped, nonspherical obstacle with connected exterior. It is invariant under a rotation of 2pi/3 about d, but not under all rotations about d. Let

    c_j=k^(−1) O(cos(2pi j/3),sin(2pi j/3),0),  j=0,1,2,
    c_*=0.

All four source locations are strictly inside D. Let f_D be its ACTUAL complete complex far field for the original unit plane, normalized by s_D(r theta)=exp(ikr) f_D(theta)/r+O(r^(−2)). Then

    f_D ∉ span_C {1, exp(−ik theta·c_0),
                       exp(−ik theta·c_1), exp(−ik theta·c_2)}.       (A)

In particular its L²(S²) distance from this finite-dimensional full-profile space is strictly positive. This is not a numerical residual claim or a statement about finitely many observation directions.

Two local statements establish (A).

1. For any R>0, place three equally weighted outgoing monopoles on the regular ring (R cos(2pi j/3),R sin(2pi j/3),0) in the dimensionless k=1 coordinates. The field exp(iz) plus their sum has no embedded real C³ whole-zero surface germ at ANY point of the incident axis. This permits arbitrary complex common source coefficient; it does not call that coefficient a physical passive load.

2. At ring radius R=1 and axial point (0,0,1), adding an arbitrary central outgoing monopole does not create a real C⁴ whole-zero graph tangent to the horizontal plane. There is exactly one regular coefficient pair satisfying the value, quadratic and cubic real-graph compatibility equations. It fails the quartic equation with the exact normalized imaginary residual

    2070681/27617312 + (4240421/55234624) sqrt(2) > 0.             (B)

The critical-normal case fails already at quadratic order. Thus no uncontrolled higher-order remainder can repair the failed exact derivative condition.

Physical source coefficients are not prescribed in (A). If a four-source representation existed, actual obstacle/plane symmetry and pole independence would FORCE equal ring coefficients, after which the exact real-wall obstruction applies. The statement does not claim arbitrary actual f_D belongs to any source space, that source fitting solves the passive boundary problem, or that a finite derivative test verifies a zero wall.

## Exact scope and first open arrow

This excludes a concrete static finite-source return mechanism for an actual legal nonspherical geometry at finite wavelength. It supplies no equality of two actual far fields and does not prove original all-class uniqueness. It does not exclude arbitrary finite source sets, infinite outgoing tails, source locations depending on the geometry, or a four-source wall that avoids the specified axial point. The first open arrow remains: obtain or exclude COMPLETE same-plane wall matching for distinct actual smooth obstacles when their full outgoing responses are unrestricted.
