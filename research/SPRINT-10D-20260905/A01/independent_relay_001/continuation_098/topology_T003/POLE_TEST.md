# Actual pole test and its limits

This is a checked preparation/diagnostic, not the proposed terminal contribution. The exploratory pole formulas in the user packet are correct under their stated local smooth-wall and analytic-field hypotheses; none implies an actual K=40 inner wall by itself.

For the dimensionless positive and negative radial restrictions,

    F_sigma(t)=sum_l (2l+1)(sigma i)^l [j_l(t)-j_l(40)h_l(t)/h_l(40)],
    0<t<40, sigma=+1,-1,

the signed physical-axis derivative is k d/dt at z>0 and -k d/dt at z<0. Thus the adjacent-order phase product changes by a nonzero real sign, and its vanishing is invariant. The curvature coefficient changes sign as well and may not be silently copied between poles.

The full actual field is analytic and axisymmetric away from0. Write F(z)=U(0,0,z) near a nonzero axis point. Its genuine convergent local expansion is

    U(rho,z)=sum_(m>=0) (-1)^m rho^(2m) (D_z^2+k^2)^m F(z) / [4^m(m!)^2].

This follows by substituting the existing analytic Taylor series into the cylindrical Helmholtz equation; it is not an arbitrary formal construction from F. If F vanished on a whole axis interval, this recurrence would force U to vanish on an open neighborhood, contradicting its nonzero original plane response. Every axis zero therefore has finite order.

A smooth rotational wall has a local graph z=z0+a rho^2+O(rho^4). Rotation invariance of a hypothetical smooth complete wall follows from the original field symmetry and dense nonzero normal derivative, as explained in the pinned C097 author analysis. This diagnostic does not infer that the wall is spherical or star-shaped.

If the first nonzero axial derivative has order n=2p, the lowest rho^n coefficient after substitution is (-1)^p F^(n)(z0)/[4^p(p!)^2], impossible for a zero wall. If n=2p+1, the lowest potentially nonzero coefficient, of order rho^(n+1), is

    (-1)^p/[4^p(p!)^2] [a F^(n)(z0)-F^(n+1)(z0)/(n+1)^2].

All k^2 terms at this order involve lower derivatives which vanish. Hence every finite admissible order must be odd, including n>1, and must satisfy

    Im(F^(n+1)(z0) conjugate(F^(n)(z0)))=0,
    a=F^(n+1)(z0)/[(n+1)^2 F^(n)(z0)] real.

For n=1 the next coefficient is exactly

    b={a(f3+k^2 f1)/4-a^2 f2/2-(f4+2k^2 f2)/64}/f1.

Real a and b are necessary only. The analytic implicit branch must have every Taylor coefficient real, then still must close embedded with positive separation and correct topology. No finite phase test supplies that conclusion.

## Application to the actual source

The exact source-dependent axis representation and derivative identities are in lead/ACTUAL_AXIS_REPRESENTATION.md. The actual outer-wall conormal is

    Q(mu)=(-i/1600) sum_l (2l+1)i^l P_l(mu)/h_l(40).

The full zero trace at t=40 forces F_sigma''(40)=-F_sigma'(40)/20. Thus the known original sphere passes the first simple-pole phase test identically. It is not a second wall. The bounded diagnostics give nonzero outer derivatives on both axes but were initially not rounding-certified; their raw status is preserved.

Author A directly evaluates both actual axis fields with full-tail bounds on compact positive intervals. Its full reports/code distinguish rigorous enclosures from high-precision diagnostics, including an insufficient-tail small-radius run. Neither finite sampling nor a finite list of zero candidates covers t down to0. The lead entire-function representation makes the remaining summed-center issue explicit instead of discarding it.

The equatorial complete-ray route is independent of this pole test. If its finite inequality and signed infinite tail are certified, it excludes a complete wall through a nonzero equatorial value regardless of any surviving axis roots or their orders. The pole criterion is therefore not promoted as the stage's main result.
