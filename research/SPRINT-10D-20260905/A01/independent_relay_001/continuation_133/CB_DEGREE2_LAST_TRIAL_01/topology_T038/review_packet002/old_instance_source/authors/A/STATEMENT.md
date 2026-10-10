# Frozen author candidate — one protected actual finite-output step

Status: AUTHOR_CANDIDATE, awaiting independent nonauthor reconstruction. Stage verdict CHECKPOINT; CB and SC remain UNRESOLVED. This is a finite degree-one theorem, not the original full-data target.

Fix any original k>0, d in S^2, and p(x)=exp(ik d.x), with coefficient exactly one. There is an analytically specified sufficiently large positive integer n (chosen once by the explicit inequalities in PROOF.md) with a=n pi and b=a+pi, and four fixed integer degrees j0=0,j1,j2,j3 obtained by nearest-integer rounding of j(j+1)=2a lambda for lambda=pi/2,pi,3pi/2, such that the following holds.

For real z in R^4 with |z|_1<=4/a, set

    f_z(omega)=sum_(i=0)^3 (-1)^(j_i+1)z_i P_(j_i)(d.omega),
    D_z={r omega/k:0<=r<a+f_z(omega)},
    D_out=B_(b/k)(0).

There exists z_* in this fixed closed coefficient ball for which the ACTUAL complete own-exterior sound-soft responses to p satisfy

    Pi_1(F_(D_z*)-F_(D_out))=0

in FF4 normalization s(r theta)=exp(ikr)F(theta)/(4pi r)+O(r^-2). Pi_1 retains every complex spherical harmonic of degrees zero and one, including every m. No forward PDE, incident field, boundary trace or outgoing field is truncated.

The whole family K_four(a)={(D_z,D_out):|z|_1<=4/a} is compact in a smooth fixed radial/ambient parameterization. Both materials are legal CB and SC, with complete connected boundaries and connected own exteriors. They are strictly nested, with Hausdorff separation at least pi/(2k), material support in B_(b/k), and boundary reach at least a/(4k) after the stated geometric threshold. All C-infinity derivative bounds are fixed once n and the four degrees are fixed. This family is NEW and is not B003's exponential coefficient ball.

At the finite matching parameter, the next actual normalized coefficient obeys |k(F_inner,2-F_outer,2)/(4pi)|<=C_next/a^2, where C_next is the explicit finite combination in A008. This is a bound, not degree-two equality. There is no asserted sign or computed value of that residual.

The statement supplies neither equality of the full farfields nor a certified small full residual. It supplies no Pi_2 root, arbitrary-N feasibility, uniform infinite-dimensional inverse, or common compact family obtained by sending n to infinity. The parameter z_* is existential, not numerically located. The required nonauthor/service acceptance gates have not been run by this author.
