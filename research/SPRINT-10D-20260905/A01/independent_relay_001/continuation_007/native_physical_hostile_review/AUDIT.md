# Independent read of the native physical-variations proof

Review date: 2026-09-08 UTC. The precise freeze timestamp and byte hashes
of the statement and complete proof are in `FREEZE_MANIFEST.json`.

**Conclusion:** no load-bearing mathematical gap found in the stated
original-class variation constraints. The nonzero frequency derivative
for every distinct matching pair, the common rough H_0^1 region, finite
frequency/direction contact budget, and local similarity iff all follow
under the stated assumptions. One scalar-field convention in the abstract
capacity lemma is made explicit below; all actual applications already
use that convention. The original single-event uniqueness question
remains unresolved.

## 1. Exact scope of this review

I read the entire `statement.md` and all 81,839 bytes of
`blueprint_verified.md` in the private native result directory
`.runtime/generation/results/relay001/main/continuation_007/physical_variations_v1/`.
This includes the embedded scale proof, physical stress proof, contact
and crossing supplement, fixed-frequency direction-jet proof, complete
frequency-dependence proof, new all-pair separation argument and final
combined theorem. Copies and hashes are bound in this audit directory.

The reported native correct result was not used as a mathematical
premise. No verifier request or numerical computation was launched.
The reviewer has prior contributions to other first-order and actual-N
research in this project, but did not author the proof reviewed here.

The admissibility assumptions doing work are bounded one-sided smooth
open obstacles with connected exterior, positive real frequency,
real unit incidence, coefficient exactly one, full homogeneous
Dirichlet boundary condition, outgoing radiation, and full complex far
field in every observation direction. The distinction between a
possibly disconnected obstacle and its connected exterior is maintained.
The results do not replace any of these by a finite-mode ansatz.

## 2. Physical dependence and outgoing derivatives

The fixed positive coupling eta in the combined-field boundary operator
is independent of frequency. The exterior double-layer half jump and
single-layer normal jump have consistent signs. In its homogeneous
kernel, the exterior potential vanishes; the interior trace is -mu and
its normal derivative is i eta times that trace. The imaginary part
of the interior Green identity kills it. Thus the operator inverse
does not require absence of an interior Dirichlet eigenvalue.

The smooth-boundary regularity needed for this kernel calculation can
also be obtained immediately from the homogeneous boundary equation
mu=-2(K-i eta V)mu before taking Green's identity. The smoothing
bootstrap therefore creates no circular dependence on invertibility.
The layer facts are standard compact-smooth-surface facts with the
normal and trace convention explicitly supplied in the proof. Different
boundary components give smooth cross kernels; compactness of the
boundary manifold gives finitely many components.

Near each positive frequency, analytic kernel dependence, the Banach
inverse lemma and the smoothing bootstrap yield the asserted local
frequency dependence, zero differentiated total-field trace and

    (Delta+k^2) dot U=-2kU.

For incidence variation the operator is fixed. The analytic extension
of the density in the vector e is used only to establish analytic
parameter dependence; Helmholtz is invoked for real unit directions.
The incident-direction derivatives and their scattered parts therefore
solve homogeneous fixed-k equations, and the scattered derivatives
remain outgoing compact-source potentials of size O(1/r), including
first spatial derivatives.

A frequency derivative of an individual scattered field is not
generally outgoing at the old k. The proof addresses this explicitly.
For the scattered-field difference on a fixed enclosing sphere, both
Cauchy data vanish at a matching event. When its exact representation
is differentiated, every term involving a differentiated kernel is
multiplied by those zero data. The remaining derivative difference is
a genuine fixed-k outgoing layer potential. Its far field is the
frequency derivative of the difference. This is the necessary
cancellation in both the relative-mass and all-pair arguments.

## 3. One fixed geometric region and zero traces on its rough boundary

Ordering the two distinct obstacles as D,H with H not contained in D
is valid for regular open sets. One-sided smoothness gives
D=int closure(D), so H minus closure(D) is a nonempty open set. With
E the unbounded common-exterior component,

    A=G_D minus closure(E)

is open, nonempty and determined entirely by the pair. Both obstacle
closures lie in a smaller cube; the connected exterior of that cube
belongs to E. Hence closure(A) lies strictly inside the stipulated
containing cube. This construction makes no assumption about bounded
common-exterior pockets and is unchanged as frequency or incidence
varies.

The boundary inclusions are correct. A boundary point of A outside
G_D lies on the boundary of D, not inside D. A point in G_D lies on
the boundary of E. It cannot be inside H; if it belonged to G_H, a
small connected common-exterior ball meeting E would itself be in E,
contradicting its boundary status. Thus it lies on the boundary of H.

Matching scattered far-field jets imply equality only on E by Rellich
and continuation. This suffices: approaching its boundary from E gives
the zero exterior trace from H, while the derivative from D is smooth
at those points. The remainder of the boundary has D's own zero trace.
No equality in a hidden bounded pocket is inferred.

The gradient of each field under consideration is bounded on the bounded
region A, by smoothness up to its own original obstacle boundary and
compactness. For rho(x)=dist(x, complement(A)), a nearest boundary
point can be joined to x by a segment contained in A except for its
endpoint. The continuous zero endpoint value gives |u(x)|<=B rho(x).
This remains true even if A has a very irregular boundary.

The distance cutoff is sufficient to prove H_0^1 rather than just a
pointwise boundary condition. The cutoff error is supported where
rho<2delta, and the potentially problematic derivative is bounded by
2B times a fixed cutoff constant. These layers have volume tending to
zero inside bounded A. The cutoff functions have compact support
strictly inside A and can be mollified there. Their H^1 convergence to
u proves membership in H_0^1(A). The argument applies to dot U as well:
it uses bounded gradient and zero continuous boundary values, not a
homogeneous PDE. No trace theorem or integration by parts on the rough
boundary is assumed.

## 4. All-pair first-order frequency separation

Let v=U_D on A at a matching event. It belongs to H_0^1(A) and is
not identically zero, since vanishing on a nonempty open subset would
continue through connected G_D and contradict its coefficient-one plane
asymptotics. Assume the frequency far-field derivative also vanishes.
The outgoing cancellation in Section 2 makes dot U_D-dot U_H zero
on E. The same trace/cutoff argument places w=dot U_D in H_0^1(A).

The distributional equations extend from compactly supported tests to
all H_0^1 tests by density. With the stated Hermitian Dirichlet form,

    B_k(v,w)=0,
    B_k(w,v)=2k integral_A |v|^2.

Hermitian symmetry makes the second left side zero. Its right side is
strictly positive because k>0 and v is nonzero. This contradiction
proves the derivative A_infinity is nonzero for every distinct matching
pair. It does not require nesting, a sign for the signed relative
intensity Q, or regularity of A. In particular it covers the Q=0
possibility not settled by the earlier mass functional alone.

This proves transversality of a hypothetical coincidence in frequency,
not nonexistence of an isolated coincidence. The Banach-valued Taylor
expansion gives a positive linear norm lower bound near it, with
constants depending on the given pair and event.

## 5. Cube capacity, real/complex independence and finite event count

Zero extension from H_0^1(A) to H_0^1(C) is justified directly by the
defining compactly supported approximation. The cube's real product
sine basis has normalization L^(-3/2) and eigenvalues
pi^2|n|^2/(4L^2), n in positive integer triples. Parseval for the odd
periodic extension gives both L^2 and gradient identities. Projection
onto all eigenvalues at most k^2 is injective on a space on which the
Dirichlet form is nonpositive; any nonzero vector in its kernel would
have strictly positive form. This proves the finite capacity bound
without a spectral theorem on A.

Here the real case is the real-valued Sobolev space and the complex case
is its complexification. This is the convention used in every actual
application. If the phrase "real linear space in H_0^1" were instead
read as an arbitrary real subspace of a complex-valued Sobolev space,
the displayed dimension bound would need 2M rather than M: a real
eigenfunction u and i u already give two real dimensions. For example
take the inner cube (-0.9L,0.9L)^3 and its first eigenvalue; the outer
cube has M=1 there. Its span over the reals with i times itself would
have dimension two. This is a scalar-field convention to keep explicit,
not a failure of the final theorem: the 2m family below consists of
real-valued Re u_n and Im u_n, and the multi-event count uses complex
dimension throughout.

For one immersed analytic direction curve, the incident n-th derivative
is exp(ik x dot e) times a polynomial of degree n with nonzero leading
part (ik x dot gamma'(0))^n. A real relation among the 2m real/imaginary
fields would continue throughout G_D, leaving a real part of this
oscillatory nonzero polynomial of size O(1/r) at infinity. Choosing a
ray transverse to both e and gamma'(0), and a phase-aligned sequence
of radii, contradicts that bound. Thus the real 2m count is valid.

For several distinct directions at a fixed frequency, a generic ray
gives distinct real frequencies and preserves each block's largest
polynomial degree. Dividing by the maximal power of r leaves a finite
sum of distinct exponentials tending to zero. Its mean squared modulus
cannot tend to zero unless all coefficients vanish. This proves the
complex dimension count. It does not improperly double real dimensions
across antipodal direction groups.

All these matched jet fields lie in the same A. At different positive
frequencies, their weak Dirichlet equations give orthogonality both in
L^2 and in the gradient inner product. Distinct positive frequencies
have distinct squared eigenvalues. Therefore for any finite family
with frequencies at most K, the direct sum has form

    sum_q (q^2-K^2)||u_q||^2 <= 0.

Cube capacity gives sum_i m_i<=M_L(K). Choosing m_i=1 for any finite
subcollection proves that the entire event set has at most M_L(K)
elements. No compactness at q=0, joint analytic-zero-set theorem or
unstated uniform-in-frequency regularity is needed. Its finite
subcollection argument also excludes an infinite sequence accumulating
at zero.

For one curve, vanishing through derivative J=floor(M/2) would create
2(J+1)>M independent real functions. The first nonzero derivative is
therefore at an order j between 1 and J. Taylor's theorem gives the
stated |t|^j norm lower bound. If J=0, even a zeroth-order match would
already contradict the real two-dimensional count. Immersion at the
base point is essential and explicitly assumed.

## 6. Exact similarities, center uniformity and the iff

The total-field formulas for rigid motion, dilation and similarity
restore incident coefficient one exactly. The general identity is

    Delta F_(t,R,b)(omega;d,k)
      =t exp(ik b dot(d-omega))
                     Delta F(R^(-1)omega;R^(-1)d,tk).

The amplitude t is the three-dimensional 1/r far-field scaling. The
phase has unit modulus for real b and the observation rotation is a
bijection. No transformed experiment changes the stipulated physical
wavenumber or incident direction; tk and R^(-1)d appear only in the
exact reference-obstacle representation.

For dilation about c, b=(1-t)c. At a matching event all differentiated
prefactors multiply a zero difference, leaving B_c=k A_infinity,
independent of c. The exact norm identity

    ||Delta F_(t,c)||=t ||Delta F(.;d,tk)||

gives a common-in-c neighborhood and linear lower bound. A uniform
bound on phase Taylor remainders as |c| tends to infinity is not needed.

For rotation about c, the incidence curve is R_t^(-1)d and its initial
velocity is -a cross d, nonzero by assumption. At its first nonzero
jet order j, differentiated phase factors and observation compositions
can only multiply lower jets, which vanish. Thus the first coefficient
and order are independent of c. The exact norm identity gives the
uniform neighborhood and norm lower coefficient, even though a later
Taylor remainder may depend on c. The text distinguishes these two
sorts of uniformity correctly.

Finally choose K>k. Finiteness of the event set provides a neighborhood
of (k,d) containing no other event. Its inverse image under
(t,R) -> (tk,R^(-1)d) contains a neighborhood of (1,I). Within that
neighborhood the exact similarity identity vanishes iff
(tk,R^(-1)d)=(k,d), namely t=1 and Rd=d. The converse follows from
the original matching event. Translation is unrestricted because its
phase never vanishes. This is a local classification in scale and
rotation, not a global classification or a restriction to small
translations.

## 7. Embedded boundary moments and arbitrary-contact dilation identity

Both Green pairings have consistent outward-obstacle/inner-exterior
normal signs. The incident plane contribution is an exact finite-sphere
far-field evaluation, avoiding stationary-phase or optical-theorem
convention assumptions. Pairing two outgoing waves kills the leading
Wronskian; pairing outgoing with incoming conjugate gives -2ik times
the product of their far fields.

For V_a=(partial_a-ik a dot d)U the incident term cancels exactly and
the far field is ik a dot(omega-d)F. At a zero boundary its trace is
(a dot nu)q. Substitution gives exactly

    integral |q|^2 nu=2k^2 integral (omega-d)|F|^2,
    integral q^2 nu=-8pi i k d F(-d).

For a nonempty obstacle the far field cannot be identically zero,
since its plane incident trace never vanishes. Continuity then makes
the first vector's dot product with d strictly negative. The empty
obstacle, if admitted, instead has both sides zero; the strict sign
was explicitly restricted to nonempty obstacles.

The frequency Green identities are taken separately on the individually
smooth truncated exteriors. At a coincidence all outer undifferentiated
Cauchy data agree. Their subtraction produces the compactly supported
relative mass Q before taking infinity, so no divergent integrals are
subtracted informally. The pairing gives L_F(A)=2kQ, and exact dilation
gives L_F(B_c)=2k^2 Q.

The stress tensor's trace in dimension three is
-|grad U|^2/2+3k^2|U|^2/2. Subtracting its two individually smooth
divergence identities cancels the entire outer flux. The separately
subtracted scalar energy identities give relative gradient integral
k^2 Q. With the minus obstacle normal on each truncated exterior,
the result is P_2(c)-P_1(c)=2k^2 Q, with the stated sign. No integration
by parts on a crossing, touching or rough symmetric difference occurs.
For proper nesting, regular openness makes the open difference
nonempty; analyticity and the plane asymptotics give its strictly
positive |U_1|^2 integral. This supplies the nested quantitative bounds
but is not used to prove all-pair A_infinity!=0.

The general pair may have Q=0. The stress and relative-mass identities
then give a vanishing scalar functional of a nonzero derivative, which
is consistent with the later all-pair theorem. None of the embedded
claims asserts that equality at a single original event is impossible.

All new files are confined to this authorized audit directory. The
native files and all earlier research artifacts were read only and
were unchanged at freeze. No Git/GitHub, Goal, B, native, installation,
account or publication operation occurred.
