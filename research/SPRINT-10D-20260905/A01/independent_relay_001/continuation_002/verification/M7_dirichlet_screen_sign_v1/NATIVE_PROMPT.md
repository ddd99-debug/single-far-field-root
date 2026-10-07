Run_id: 20260908T133747Z_4565b5c95236. Statement: # Scalar sign monodromy for a sound-soft planar screen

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
. Proof:
# A Dirichlet screen tests the scalar-branch obstruction

RH_MODE=RETHLAS_ONLY. Authorized history-aware continuation002 work.
This is a complete standalone auxiliary candidate. It strengthens the
local boundary condition in the M5 test, but does not replace the
original target by a screen problem. The original full statement is
preserved separately in ORIGINAL_STATEMENT.md.

## Source definitions and exact imported statements

Use the given real k>0, d in S^2 and coefficient-one p=exp(ikx dot d).
Choose nu perpendicular to d; this chooses the screen geometry and
does not rotate or otherwise change the given plane wave. R denotes
reflection through its supporting plane. Work in orthonormal coordinates
(x',z) with z=x dot nu. Let Gamma be the relatively open disk of radius
a, Sigma its closure, C its edge circle, and E=R^3 minus Sigma.

For a distribution on the plane R^2, the unitary Fourier transform uses
(2pi)^(-1) integral exp(-ix' dot xi). The equivalent k-weighted Sobolev
norm is

    ||phi||_(H_k^s(R^2))^2
       =integral_(R^2)(k^2+|xi|^2)^s |hat(phi)(xi)|^2 dxi.

H^s(Gamma) is the space of restrictions of H^s(R^2), with the quotient
norm. Tilde H^s(Gamma) is the closure of C_c^infinity(Gamma) in H^s(R^2).
In particular it consists of distributions supported in Sigma; no
unproved replacement by a different edge space is made. The natural
duality identifies H^(1/2)(Gamma) with the continuous antilinear dual of
tilde H^(-1/2)(Gamma), by the extension of the L^2 pairing, linear in
its first argument. Put X=tilde H^(-1/2)(Gamma).

For smooth compactly supported density, define

    S_pot phi(x)=integral_Gamma Phi_k(x,y)phi(y)dS_y,
    Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|).

For phi in X extend this by Sobolev duality/density, and let S_k phi
denote its common trace on Gamma. The following are the exact imported
screen facts, specialized only to dimension three:

**SL mapping and traces.** If Gamma is a bounded relatively open planar
set, S_pot maps tilde H^(-1/2)(Gamma) into C^2(E) intersect W^1_loc(E),
solves Helmholtz on E, and is outgoing. Its two Dirichlet traces on
Gamma agree and equal S_k phi in H^(1/2)(Gamma). Here the source's
W^1_loc(E) explicitly means that u and grad u are square integrable
over every bounded measurable subset of E, including sets approaching
the screen; it is stronger than merely testing compact subsets away
from the screen. These definitions and statements are in Sections 2.1,
2.2 and 2.3, equations (7)-(9), and the layer-potential mappings preceding
Theorem 1.4.

**SL continuity.** For every real s and every bounded relatively open
planar Gamma, S_k:tilde H^s(Gamma) -> H^(s+1)(Gamma) is bounded, and
there is C>0 independent of k and Gamma such that, with L=diam Gamma,

    ||S_k phi||_(H_k^(s+1)(Gamma))
       <=C(1+(kL)^(1/2)) ||phi||_(tilde H_k^s(Gamma)), k>0.

This is Theorem 1.6, dimension-three part. We use it only for s=-1/2.

**SL coercivity and Fourier form.** For phi,psi in X put
a(phi,psi)=<S_k phi,psi>. Theorem 1.7 states

    |a(phi,phi)| >= (1/(2sqrt(2))) ||phi||_(tilde H_k^(-1/2))^2.

More precisely, for phi in C_c^infinity(Gamma), Theorem 3.1, equation
(36), and the proof of Theorem 1.7, equation (53), give

    a(phi,phi)=(i/2) integral_(R^2) |hat(phi)(xi)|^2/Z(xi) dxi,
    Z(xi)=sqrt(k^2-|xi|^2) if |xi|<k,
           i sqrt(|xi|^2-k^2) if |xi|>k.

The value on |xi|=k is interpreted through this locally integrable
singularity and is irrelevant on its measure-zero circle. Consequently

    Re(exp(-i*pi/4)a(phi,phi))
       =(1/(2sqrt(2))) integral |hat(phi)(xi)|^2
                                     /sqrt(abs(k^2-|xi|^2)) dxi
       >=(1/(2sqrt(2))) ||phi||_(tilde H_k^(-1/2))^2.       (RC)

The inequality extends to X by the stated continuity and density.
We use this fixed rotated-real-part coercivity, rather than infer
Lax--Milgram from an unspecified modulus lower bound alone.

All these source statements come from S. N. Chandler-Wilde and D. P.
Hewett, *Wavenumber-explicit continuity and coercivity estimates in
acoustic scattering by planar screens*, Integral Equations and Operator
Theory 82(3) (2015), 423-449; paper_id=arXiv:1407.6863;
arXiv id=1407.6863v2; theorem_id=Theorems 1.6, 1.7 and 3.1 (36),
with the layer mappings and definitions in Section 2.
Primary version: https://arxiv.org/abs/1407.6863 . The downloaded PDF
and text are in ../../sources/1407.6863.pdf and .txt.

The applicable source definitions, the full Fourier representation proof,
the continuity proof including Lemma 4.1, and the coercivity proof were
read. Their mechanism is as follows. Partial Fourier transform of the
outgoing kernel gives the multiplier i/(2Z). For continuity the kernel
is truncated outside the finite planar diameter L; Lemma 4.1 estimates
its Fourier transform by C(1+(kL)^(1/2))/(k^2+|xi|^2)^(1/2), by Bessel
integration by parts separately for |xi|<k and |xi|>k. This proves the
Sobolev gain by one order. In the quadratic form no truncation is needed:
the propagating and evanescent parts have phases i and 1 respectively.
Rotation by exp(-i*pi/4) therefore makes both real parts positive and
gives (RC). These arguments apply to the disk without an edge regularity
guess. We do not use an arbitrary rough-screen uniqueness theorem.

The remaining standard functional-analytic input is the complex
Lax--Milgram theorem in its precise form: a bounded sesquilinear form
b on a Hilbert space, linear first and antilinear second, with
Re b(x,x)>=alpha||x||^2 for alpha>0, represents every bounded
antilinear functional uniquely as b(x,·). The local PDE argument below
uses Weyl's lemma and analyticity for weak harmonic functions, via the
explicit harmonic lift e^(ks)u. No global H^1 property of p is assumed.

# lemma lem:exact-screen-field

## statement
There is a unique density phi in X satisfying S_k phi=-p|Gamma.
The field v=S_pot phi solves Helmholtz and is outgoing on E, has finite
H^1 energy on bounded portions of E, and U=p+v has both traces zero
on Gamma. Also v=O(1/r) at infinity, uniformly in observation direction.

## proof
The restriction p|Gamma belongs to H^(1/2)(Gamma): multiply its smooth
restriction to the whole plane by a compactly supported smooth cutoff
equal to one near Sigma to obtain an H^(1/2)(R^2) extension. Thus
psi -> <-p|Gamma,psi> is a bounded antilinear functional on X.

By SL continuity, b=exp(-i*pi/4)a is bounded; by (RC) it has a positive
real-part coercivity constant. Apply Lax--Milgram to b and the functional
exp(-i*pi/4)<-p|Gamma,·>. The unique phi satisfies a(phi,psi)=
<-p|Gamma,psi> for every psi in X. The stated duality identifies this
with S_k phi=-p|Gamma. The SL mapping and trace properties now give
all the PDE, finite local energy, and two-face boundary assertions.

For the size estimate one can also check the radiation directly. The
compactly supported distribution phi is paired against the outgoing
kernel in y. Uniformly for y in a fixed neighborhood of Sigma,

    Phi_k(r theta,y)=exp(ikr)/(4pi r) exp(-ik theta dot y)+O(r^-2).

This expansion and its radial derivative hold with all the finitely
many y derivatives needed for distribution pairing. Pairing with phi
therefore gives v=exp(ikr)F(theta)/r+O(r^-2) and
(partial_r-ik)v=O(r^-2). Equivalently, smooth approximants of the density
converge under the same localized kernel pairing. This proves both the
size and radiation estimates without imposing pointwise edge density
regularity. QED.

# lemma lem:reflection-evenness

## statement
U(Rx)=U(x) for every x in E.

## proof
For every y on the supporting plane, |Rx-y|=|x-y|, so the single-layer
kernel is identical for x and Rx. Thus S_pot phi(Rx)=S_pot phi(x), first
for smooth density and then by its distributional definition for phi
in X. Moreover p(Rx)=p(x) because nu dot d=0. Summing proves the claim.
No reflection assumption on the unknown density is required. QED.

# lemma lem:odd-continuation-through-the-dirichlet-face

## statement
At every interior point of Gamma, the upper-side analytic germ of U
continues across the plane as -U on the lower side, and conversely.

## proof
Choose a small ball B centered at the point whose flat central disk
lies wholly inside Gamma; let B_+ be its upper half. By the preceding
mapping statement, u=U|B_+ is H^1 on B_+, solves Helmholtz there and
has zero trace on the flat disk. Define its odd reflection in B by

    V(x)=u(x) for z>0,
    V(x)=-u(Rx) for z<0.

The zero trace makes V an H^1 function on B. Here is the distributional
equation explicitly. For any smooth compactly supported test function
eta on B, reflect the integral over the lower half. The weak Helmholtz
form for V becomes the form for u on B_+ tested against

    eta_o(x)=eta(x)-eta(Rx), x in B_+.

This eta_o has zero trace on the flat disk and vanishes near the curved
half-sphere, so it is in H^1_0(B_+). It can be approximated in H^1 by
smooth functions compactly supported in B_+, for which the weak
equation holds. Continuity of the form therefore proves
(Delta+k^2)V=0 on the full ball in distributions.

To justify genuine analytic germs, the lift h(x,s)=exp(ks)V(x) is
weakly harmonic on B times a small interval. Weyl's lemma and harmonic
analyticity make h, and hence V, real analytic. It agrees with U on
the upper open half-ball, so is its analytic continuation. On the
lower half-ball, reflection-evenness gives V(x)=-U(Rx)=-U(x).
Interchanging the halves proves the converse. This argument does not
assume a real-valued field, a globally analytic density, or a smooth
edge. The edge was excluded by the chosen ball. QED.

# lemma lem:sign-return-along-the-meridian

## statement
Along the loop gamma in the theorem, continuation of U returns -U.
Two traversals return U, and these are distinct germs.

## proof
The signed height of gamma(t) is epsilon sin t. Its only intersections
with the supporting plane are t=0,pi,2pi. At t=0 and 2pi, the point
(a+epsilon)e is outside the disk. At t=pi, the point (a-epsilon)e is
strictly inside it, and the crossing is upper to lower. Thus the path
avoids C and has precisely one cut crossing.

Away from that crossing U is a single-valued analytic solution on E.
At the crossing the preceding lemma continues it as -U; this branch
then remains -U while returning through E to the same base point.
Repeating the argument with -U changes sign again, giving U. A finite
chain of overlapping analytic balls along each compact path segment
and the explicit crossing ball realizes this as actual continuation.

The germs are distinct. If U=-U on an open neighborhood in E, analytic
unique continuation on the connected slit domain E would give U=0
everywhere. But near infinity U=p+O(1/r), and |p|=1, so this is
impossible. Connectedness of E follows directly by moving around the
rim of the bounded disk. Thus the monodromy has exactly two values
on the repeated specified meridian. No classification of all loops
or of all possible singularities is asserted. QED.

# lemma lem:normalization-and-current-test

## statement
The returned total branch -U=-p-v is outgoing relative to incident
-p, but fails outgoingness relative to the original p. The local
current J(U)=Im(conjugate(U) grad U) equals J(-U) identically.

## proof
The field -v is outgoing by linearity, so -U=-p+(-v) has the stated
coefficient -1. Relative to p the remainder is -U-p=-2p-v. Along the
ray x=-rd,

    r(partial_r-ik)(-2p-v)=4ikr exp(-ikr)+O(r^-1),

which does not tend to zero. It therefore fails the original Sommerfeld
requirement. The coefficient was fixed to one in the original input;
it cannot be repaired by simply renaming -p as that input.

For the current, conjugate(-U)grad(-U)=conjugate(U)grad U pointwise,
which proves invariance. Where the field solves Helmholtz with real k,
div J(U)=Im(|grad U|^2-k^2|U|^2)=0. On an interior screen face U has
zero trace and is smooth from the reflection argument, so its current's
normal trace vanishes. These local flux properties cannot distinguish
the two branches. No global optical identity is imported or needed.
QED.

## Scope limitations, first open physical arrow and reproduction

The construction is specified by a unique solution of a bounded
coercive equation on a precisely defined Hilbert space. This is an
exact existence-and-characterization proof, not a numerical solution
of that equation. Its Dirichlet property is imposed on both faces of
the entire relatively open disk. It is therefore a stronger local
boundary test than an arbitrary Cauchy density, while remaining an
auxiliary screen.

Sigma is not the closure of a nonempty bounded open three-dimensional
obstacle and has a boundary edge. It violates the original smooth
one-sided obstacle requirement. Also the branch produced by one
meridian has incident coefficient -1. Nothing here constructs two
original admissible obstacles whose coefficient-one physical fields
share a far field. The first open physical arrow is whether the
complete smooth closed Dirichlet boundaries and individual exterior
connectivity forbid such scalar branching in an original equal-data
configuration. This auxiliary theorem does not decide that arrow.

Reproduction requires no package installation, numerical computation,
or root search. Check the source Sobolev definitions and SL statements;
derive (RC) by splitting the Fourier integral at |xi|=k; solve the
rotated variational equation by Lax--Milgram; then follow the explicit
weak odd-reflection and single-crossing loop calculations.

# theorem thm:dirichlet-screen-sign-monodromy

## statement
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


## proof
Exact-screen-field supplies the precisely characterized outgoing
scattered solution with both Dirichlet traces zero. Reflection-evenness
and odd-continuation-through-the-dirichlet-face establish the sign
change across every interior point. Sign-return-along-the-meridian
proves the exact two-valued return and distinctness. Normalization-and-
current-test gives the incident coefficient change, the Sommerfeld
failure relative to the original p, and the current invariance. The
screen and original-goal limitations stated in the theorem are retained.
QED.


Use AGENTS.md to verify the above proof for the statement.