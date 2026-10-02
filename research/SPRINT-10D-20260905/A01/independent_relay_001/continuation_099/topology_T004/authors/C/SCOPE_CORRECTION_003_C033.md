# Final contact-scope correction

This is an additive correction to the preserved derivations, statements of novelty and axial attempt. It does not claim a new carrying theorem or inherit a historical verdict.

## Exact dependency and assumptions

Read in full: inputs/c099/continuation_076/phase070/dependencies/C033.md (20,691 bytes; SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c). The staged file includes its complete statement and proof, including finite boundary vanishing order and the exposed-contact argument.

C033 assumes fixed k>0 and d, bounded one-sided smooth materials with connected individual exteriors, actual total fields U_j=exp(ik d.x)+u_j^s solving Helmholtz on their own full exteriors, zero trace on ALL actual walls, outgoing scattered fields, and equality of full complex far fields. It defines E as the unbounded common fluid. At the exposed transverse intersection T, assertion 3 requires each connected intersection circle to have a CONSTANT outward-normal angle in pi Q intersect (0,pi). It neither equates the physical fields on a bounded common hidden chamber nor continues them through the opponent's material.

The source file proves this by equality of actual jets approached from E, finite nonzero boundary order, a common harmonic leading polynomial zero on both tangent planes, rationality of the tangent-plane angle, and continuity on the intersection circle. All assumptions below are geometric or the hypothetical collision conditions. The equal-far-field premise is used only in the contradiction.

## Complete assumption check for the selected bowls

In X=kx coordinates, write r=|X| and t=e.X/r. The base materials are
D_sigma={(r-4)^2<1/2-sigma t}, sigma=+1,-1.
The explicit ball-coordinate diffeomorphism in GEOMETRY_AND_TOPOLOGY.md and PROOF.md Lemma C5 proves each is bounded, one-sided smooth and ball-like, with connected individual exterior. A positive smooth radial factor s(t,phi) is a diffeomorphism on an annulus containing all material. It preserves these properties and the common-fluid component decomposition.

The common exterior is
E={r>s(t,phi)[4+sqrt(1/2+|t|)]},
and the bounded common fluid is
H={r<s(t,phi)[4-sqrt(1/2+|t|)]}, including the origin.
At t=0 the outer common boundary is the single smooth embedded exposed circle r=s(0,phi)r0, r0=4+sqrt(1/2). Every nearby point on its larger radial side lies in E, hence its whole circle belongs to boundary(E). The inner contact circle bounds H and is not used. There are no common open wall patches.

For the original corrugation, s=1+0.1(1-t^2)^6 cos(12phi). At t=0, s_t=0 and s>0. The defining functions
f_sigma=(r/s-4)^2-1/2+sigma t
have gradients at the outer circle proportional to
A[e_r-(s_phi/s)e_phi]+sigma B e_t,
where A=2sqrt(c), B=1/r0, c=1/2, and e_t is the unit axial direction at the equator. Both A and B are positive, so the intersection is everywhere transverse.

The angle theta between the two outward normals therefore satisfies exactly
tan(theta/2)=1/[2r0 sqrt(c) sqrt(1+(s_phi/s)^2)].

## Corrugated oblique and symmetry-breaking examples

For s(0,phi)=1+0.1cos(12phi), s_phi vanishes at some points and is nonzero at others. Thus theta varies on this connected exposed circle. C033 assertion 3 excludes equal data for this actual pair for EVERY incidence direction, including the original oblique one. This explicit C12 example was already excluded by the old contact result; the character-six calculation is not a new exclusion of this example.

For the recorded symmetry-breaking radial factor, the total equatorial scale is
s_delta(0,phi)=[1+0.1cos(12phi)](1+delta cos(phi)).
For |delta|<1 this is positive, and s_delta,t=0 at t=0 because both full angular factors are even in t there. It is nonconstant: its Fourier coefficient at order 12 remains 0.1. A positive nonconstant smooth periodic function has zero derivative at an extremum and nonzero derivative somewhere else. Consequently (s_delta,phi/s_delta)^2, and hence theta, varies. The same old C033 gate excludes the actual recorded deformation family. The sine-direction version has the same conclusion. The boundary-product identities remain algebraic diagnostics, but do not give an uncovered reachability route.

## Axial bowl diagnostic: exact irrational angle

For the final uncorrrugated axial bowls e=d and s=1,
tan(theta/2)=1/(4sqrt(2)+1).
This gives
cos(theta)=(240+4sqrt(2))/257,
beta=2cos(theta)=(480+8sqrt(2))/257.

Here is an elementary rational-angle exclusion, without a root-of-unity field classification. The irrational beta satisfies the primitive irreducible polynomial
257 beta^2-960 beta+896=0.
Its discriminant is 512, which is not a rational square, and the integer coefficients have gcd one. If theta/pi were rational, z=exp(i theta) would have finite order q. The recursively defined polynomials S_0=2, S_1=X, S_(n+1)=X S_n-S_(n-1) obey S_n(z+z^(-1))=z^n+z^(-n). Thus beta would be a root of the monic integer polynomial S_q(X)-2.

That is impossible: by Gauss's lemma, a primitive irreducible integer polynomial which is a rational minimal polynomial of a root of a monic integer polynomial must divide it in Z[X]; its leading coefficient 257 would then divide 1. For completeness, this form of Gauss's lemma follows by clearing denominators in a rational factorization and using that a product of primitive integer polynomials is primitive (reduce modulo any prime dividing all coefficients of the product). Therefore theta/pi is irrational.

The outer circle is exposed and transverse as above. C033 assertion 3 already excludes the final axial pair. Changing the source direction had removed the high-character obstruction but had NOT removed this independent old contact obstruction.

## Scope and first unsupported step

The false eligibility step in the recorded attacks was: no applicable angular-character obstruction implies this selected geometry survives the old geometric exclusions. C033 supplies an independent applicable obstruction. No solver improvement can turn these selected pairs into a collision.

The numerical approximation also lacks a complete wall/tail/resolvent error bound. That is a separate computational gap, retained as such; it is not evidence for or against C033. No further refinement, new family or new role follows.

The general nonnested filled-envelope version of the finite-character theorem is preserved as an AUTHOR_PROOF_ONLY scope extension of C097 T002 author B's strictly nested B-CN. The present contact calculation does not prove that every pair in that general theorem is covered by C033, and makes no novelty claim beyond the explicitly compared local sources. It does remove the explicit bowls and their recorded deformation as new examples supporting such novelty.

## Reproduction

Use the exact defining functions above to differentiate the two normals at t=0. Check s_phi at phi=0 and phi=pi/24 for the C12 factor. Substitute the axial half-angle into (1-tan^2)/(1+tan^2), and multiply the conjugate denominators to obtain beta's displayed quadratic. Then compare only assertion 3 and its hypotheses in the pinned complete C033 source. No scattering numerics, historical acceptance or hidden-fluid field equality enters this diagnostic.

