# B004 — finite nonaxisymmetric hidden-patch test and continuation gap

AUTHOR_RESEARCH. Exact lawful forward geometry; NOT an actual equal-data pair, near-root, source inverse, or controlled correction.

## Explicit new whole geometry

Use all functions and coordinate choices of B002. To remove ambiguity, fix its cutoff by

 chi(t)=E(25/4-t)/(E(25/4-t)+E(t-4)),

with E(t)=exp(-1/t) for positive t and0 otherwise. The denominator is everywhere positive. Define

 psi(t)=E(t-1/2)E(3/2-t),
 xi(x1,x2)= x1 psi(r^2)/(1+r^2),
 epsilon=1/10,
 b_epsilon(x1,x2)=b(r)(1+epsilon xi(x1,x2)).            (B7)

The perturbation is supported in1/2<r^2<3/2, strictly inside the radial range of the hidden cell, away from its two rims and from the planar disk P. Since |x1|/(1+r^2)<=1/2 and0<=psi<1, one has

 19/20 <=1+epsilon xi<=21/20.

Thus every sign and zero set of b is preserved EXACTLY. Extend a_epsilon=b_epsilon-l0 by0 for r>=5/2 and set

 Psi_epsilon(x1,x2,z)=(x1,x2,z+a_epsilon(x1,x2)),
 D1_epsilon=Psi_epsilon(B_4(2sqrt(2)e3)),
 D2_epsilon=R0(D1_epsilon).

This is another explicitly fixed global ambient diffeomorphism with determinant1. Both whole materials/boundaries/exteriors remain connected and ball-like. No limiting geometry, floating computation, optimization or preservation of an old field is involved. The OLD B002 fields are not reused for the NEW geometry.

The hidden common-fluid component is exactly

 H_epsilon={1/2<r<sqrt(2), -b_epsilon(x1,x2)<z<b_epsilon(x1,x2)}.

It is connected by the positive vertical rescaling from B002's H, bounded, and has no path to the unbounded common fluid. The shielded common opposite disk P is unchanged. Outside the support of psi, both whole walls agree with B002, including the exposed orthogonal intersection circle. On any radius with psi(r^2)>0, the lower graph has different values at x1=r and x1=-r, so the common axial SO(2) invariance used in B003 is absent. No universal claim about every possible symmetry test follows from this observation.

## Actual original-p sources, not chosen layer densities

Take the unique forward solutions for these NEW finite materials under the ORIGINAL fixed k,d=e1 and coefficient-one p. Reflection still fixes p exactly and maps the whole geometries, so

 U2_epsilon(x)=U1_epsilon(R0 x) on G2_epsilon,
 q2_epsilon(R0 y)=q1_epsilon(y) on Gamma1_epsilon,
 F2_epsilon(theta)=F1_epsilon(R0 theta).

In particular the opposite-patch source cancellation q1_epsilon=q2_epsilon on P is exact. No small-epsilon estimate is used or needed: epsilon is the displayed fixed rational number, not an amplitude sent to0. Normal zeros and complex phases are retained.

The unresolved complete physical equation is

 F1_epsilon(theta)-F1_epsilon(R0 theta)=0 for ALL theta. (B8)

Nothing here establishes even one component of that equation, its smallness, or a correction mechanism. This is a test of proposed exclusions, not a counterexample proposal supported merely by free parameters.

## Attempted propagation into H and the first unsupported line

If(B8) held, Rellich/continuation would give U1_epsilon(x)=U1_epsilon(R0 x) on the unbounded common-fluid component E_epsilon. On H_epsilon both sides are well-defined actual fields, but H_epsilon is a DIFFERENT common-fluid component. Each own G_j is connected through regions occupied by the other material. Along such an own-fluid path the reflected field generally ceases to be physically defined. Thus continuation of the equality along that path is INVALID, although continuation of either individual field in its own G_j is legal.

Concretely the annular overlap b_epsilon<0 for sqrt(2)<r<sqrt(8) blocks an in-plane/common-fluid path from H_epsilon to E_epsilon. Paths exiting by large positive z leave G1_epsilon; those exiting by large negative z leave G2_epsilon, until they can go around the corresponding outer material. Reflection symmetry gives equality of values on the central planar annulus z=0 inside H_epsilon, but their same-oriented z derivatives are opposite, not forced equal. A two-dimensional value identity is not an open-set Cauchy identity.

On P itself there is no common fluid half-neighborhood: the two materials occupy opposite sides. Exact cancellation makes the mathematical V=W1-W2 homogeneous across P, with V=U1 on its own-fluid side and V=-U2 on the other. This does not supply an open zero side, so T030's same-side hidden-patch propagation cannot be invoked.

First unsupported arrow: the assertion that original-p equal farfields plus connected own exteriors transport equality of BOTH hidden Cauchy traces from E_epsilon to H_epsilon. The source-cancellation and geometry facts above do not do so. No conditional uniqueness statement has been refuted; a proof using extra global actual-source information could still exclude(B8).

## Scope and next useful test

B004 supplies a precise nonaxisymmetric physical counterattack to locality/connectivity-only steps. It keeps actual whole fields, both sources, finite smooth geometry and hidden data. It does not furnish the global physical endpoint. The exact future question is whether the entire original-p parity defect(B8) is forced nonzero by information beyond the already tested reflection/source identities and common-fluid topology.
