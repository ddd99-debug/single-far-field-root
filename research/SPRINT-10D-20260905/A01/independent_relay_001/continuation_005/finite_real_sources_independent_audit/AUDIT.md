# Complete independent hostile audit: arbitrary finite real monopoles

Contract A_INDEPENDENT_RELAY_V1_20260908; device A; configured Astra/ultra.
This is a separate author-side mathematical audit, not a native verdict.

**Finding:** no substantive mathematical error or bearing proof gap was
found in the exact complete eleven-section candidate. Mandatory
mathematical repairs: none.

The reviewed conclusion covers every nonnegative finite number of
distinct real monopole centers, every nonzero complex amplitude, fixed
k>0, unit d and the coefficient-one incident plane. It excludes an
embedded C1 two-dimensional zero patch for that exact field. It does
not prove unrestricted obstacle uniqueness and does not produce a
physical equal-data pair.

## Frozen input and independence boundary

PROOF_V1.md was hashed and copied before review. The source hash before
and after the copy and the copy hash agree:

    1039e7b2019a65f3cc5e3f3855960a66292200676b0acedb25247b853eef23cd.

The copy is AUTHOR_PROOF_SNAPSHOT.md. SNAPSHOT_BINDING.json records the
source path and time. The author file was not edited. This review read
all eleven sections and did not use the root author's judgment or a
native status as a premise.

I previously checked the three-axis proof and independently noticed
the zero/conjugate-zero transcendence-degree simplification. I did not
author this general-geometry slicing and synchronization proof. That
prior team involvement is disclosed; this review is not final project
nonauthor certification.

## 1. Exact physical and finite-source assumptions

The formula retains the original exp(ik d.x) with coefficient one.
All centers are distinct and real, and all listed amplitudes are
nonzero. These assumptions are used, respectively, in the center-cusp
argument and in division by the phase variables. The plane-wave
direction is explicitly a unit vector. No center geometry, boundary
connectedness, or surface symmetry is added.

R3 with finitely many points removed is connected. The functions r_j
are positive real analytic there. The total field is therefore real
analytic on this domain. The theorem's local no-surface conclusion is
stronger than the stated whole-boundary consequence, but remains an
exact finite-monopole result.

The affine chart in Section 3 does not renormalize the incident field.
The proof keeps z=d.X(u,v) in the original physical coordinates, so
the contribution d.x0 is retained. Neither a translation nor a rotation
of the chart changes the physical incident coefficient.

## 2. Ax's exact one-variable theorem is sufficient

The input is the formal-power-series statement for Q-linearly independent
f_j in t C[[t]], with transcendence degree at least m+1 over C.
The statement is used with its constant terms removed, not merely with
nonconstant functions or with complex-linear independence.

The exact primary page was independently read and visually inspected
in the immediately preceding three-axis audit. Its inequality is
indeed at least m+1. The ICM text presents (SF) as a consequence of the
following theorem; this is the proved formal statement, not numerical
Schanuel. The present audit reuses that direct source check, rather than
claiming a new reading of the Annals article.
[Ax, ICM 1970, printed pp. 483–485](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).

Checked archived primary-source hashes:

    Extract PDF: ff8c3abb1e4e416677f409b9aa7cb5b783c01047253a4b10b7b5b6f38141d2b3
    Printed-page image: 59b3bace8351cbb263c3ffbbf82c92e2bcfe630454553c30dca042b55b655a6c

No multivariable Ax theorem is needed below. Rational, rather than
arbitrary complex, coefficients are essential to the later countability
argument, and the primary theorem supplies exactly that distinction.

## 3. C1 surfaces at singular zeros contain the required analytic patch

For a unit e perpendicular to d, Re U(te) tends to one as t tends
to positive infinity. The finite source sum is O(1/t), and d.te=0.
Thus f=Re U is not identically zero on the connected punctured domain.
Every analytic vanishing order is finite there; at points of S it is
at least one.

The set of orders on S is a nonempty subset of the positive integers,
so it has an attained least value m. Every derivative of order less
than m vanishes on all of S. If D^alpha f is a nonzero derivative of
order m at a minimizing point, choose a coordinate j with alpha_j>0
and set g=D^(alpha-e_j)f. Then g vanishes on S and its j-th derivative
is nonzero at that point.

The analytic implicit function theorem gives a regular analytic
surface g=0. The C1 inclusion of S has rank two into this surface:
the chain rule puts its tangent plane in the tangent plane of g=0,
and both have dimension two. The C1 inverse function theorem makes
the inclusion locally open. A nonempty analytic patch of actual
zeros follows, without requiring rank one for the real differential
of U.

A smaller graph over a square O=(-a,a)^2 may be chosen with fixed
orthonormal affine coordinates and positive distance from the finite
set of centers. This supplies one connected analytic parameter domain
for the whole subsequent synchronization argument.

## 4. The conjugate zero equation gives a relation that never specializes away

For actual real points, v_j=c_j exp(h_j)/r_j is nonzero and

    conjugate(v_j)=b_j/v_j, b_j=abs(c_j)^2/r_j^2.

Consequently the two sum equations in (4.1) follow exactly from U=0.
Along a complexified slice, b_j/v_j is the holomorphic rational
expression obtained from that real identity. It is not conjugation
of the complex parameter. Similarly, squared distances complexify
as the polynomial sum of squared coordinate differences, not as a
Hermitian norm involving conjugate parameter coordinates.

After eliminating v_N, the polynomial P has the homogeneous degree-N
part

    -(sum_(j<N) T_j) product_(j<N) T_j.

For example, the coefficient of T1 squared times T2 through T_(N-1)
is exactly -1. Every b-dependent term has degree at most N-1.
Thus P is a nonzero polynomial over every coefficient field obtained
along an actual slice. It cannot disappear through algebraic
dependencies of the spatial coordinates, special amplitudes, or a
singular phase branch.

The actual N-1 phase elements satisfy this nonzero polynomial.
Therefore their transcendence degree over K is at most N-2;
v_N belongs to their field. For N=2 this simply says that the one
remaining phase is algebraic. No finite-fiber or rank condition is
being inferred or required.

## 5. Uniform slice rectangles and the precise field count

With I=B=(-a/4,a/4) and Lambda=(-1,1), one has

    abs(s)<a/4,
    abs(lambda*s+b)<a/2<a.

Thus every point (s,lambda*s+b), for all three parameters in the
chosen intervals, lies in the same O, with room to spare. The base
point s=0 lies on every slice, and each slice is regular because its
first graph coordinate is s.

For each fixed real lambda,b the original spatial coordinates of
the curve are affine expressions in s and F(s,lambda*s+b), with
fixed complex constants. The field K0 generated by these two germs
has transcendence degree at most two. It need not have degree one:
arbitrary analytic one-variable germs can be algebraically independent,
and the proof correctly retains the upper bound two.

Each distance is algebraic over K0 through its squared-distance
identity. Its actual positive branch is a nonzero holomorphic germ
at the chosen real point. Thus adjoining all distances is algebraic
and does not increase the transcendence degree. The b_j are in this
field.

Adding the phases costs at most N-2 by Section 4, giving the upper
bound N. Each h_j is already in K and exp(h_j)=r_j v_j/c_j lies
in the phase extension. Subtraction of constant terms and multiplication
of exponentials by fixed nonzero constants preserve this upper bound.
Ax would give at least N+1 if all centered h_j were Q-independent.
Hence a nonzero rational relation exists on each fixed slice.

The relation first holds as a germ at s=0. Its derivative is real
analytic along the entire common connected interval I, so the
one-variable identity theorem extends it throughout I. No uniform
complex radius of convergence in b or lambda is needed for this
real-analytic continuation step.

## 6. First synchronization: one q for a fixed slope on the whole chart

For a fixed lambda, the sets B_q are defined by the relation holding
for every s in the already fixed I. This universal quantifier is
important: it is obtained in Section 5 before the uncountability
argument, rather than choosing a separate q for each s.

The countable union of the B_q is the uncountable interval B. Some
B_q is therefore uncountable. Exhaust B by countably many compact
subintervals contained in B. One has an uncountable intersection
with B_q, so that intersection has an accumulation point inside B.
No measurability or regularity of B_q is required.

For each fixed s, the analytic function of b

    (partial_u+lambda partial_v)H_q(s,lambda*s+b)

vanishes on this same B_q. The accumulation point lies inside its
analytic domain, so it vanishes on all B. This holds for every
s in I. There is no intersection over uncountably many independently
chosen sets here: B_q was selected once and already works for all s.

The map (s,b) -> (s,lambda*s+b) has determinant one and open image
inside O. Hence the analytic function
(partial_u+lambda partial_v)H_q vanishes on a nonempty open subset
of O. Connected analytic continuation makes it vanish on all O.
This global-in-the-chart conclusion is what makes the second
synchronization legitimate.

## 7. Second synchronization: the same q for two slopes

For every lambda in the uncountable interval Lambda, the preceding
argument supplies a nonzero rational q satisfying its directional
identity on the same whole O. There are only countably many rational
vectors. Thus one q works for two distinct slopes, indeed for
uncountably many slopes. This may be expressed using the sets of
slopes satisfying each identity; no continuous selection of q is
assumed.

The two identities hold everywhere on the identical domain O:

    (partial_u+lambda1 partial_v)H_q=0,
    (partial_u+lambda2 partial_v)H_q=0.

Subtracting them gives partial_v H_q=0 and then partial_u H_q=0.
Connectedness of O makes H_q constant. Dividing by the fixed ik
shows that the resulting constant in the distance relation is real,
since all distance-minus-z phases are real on the original patch.

This does not require synchronizing the additive constants previously
obtained on the separate lines. Their directional derivatives were
the quantities synchronized, and two independent directions now
force a single constant. It also avoids the invalid step of
intersecting two unrelated locally varying subpatches.

## 8. The distance relation is nontrivial in arbitrary real-center geometry

Let q_j be a nonzero entry. Since the centers are distinct, a small
ball around a_j contains no other center. If A from (7.1) were
identically zero on the connected punctured ambient domain, then
in that punctured ball q_j abs(x-a_j) would equal an analytic
function extending through a_j. The other distances are analytic
there, and the affine term is analytic.

By continuity the identity extends to the center, contradicting
nondifferentiability of a nonzero multiple of the Euclidean norm.
This check does not require noncollinearity, a nonzero distance
gradient determinant, positive q_j, or any generic source geometry.

A is a nonzero algebraic element over R(x1,x2,x3), represented by
the actual analytic distance branches. Its irreducible minimal
polynomial has nonzero constant coefficient. Clearing denominators
gives a relation with nonzero polynomial constant term P0. The
cleared relation is analytic throughout the connected punctured
domain and extends across any former denominator zeros by the
analytic identity theorem. Consequently A=0 on the surface implies
P0=0 there.

This obtains a genuinely nonzero ambient polynomial constraint,
not just a polynomial that becomes identically zero after restricting
to the physical branch.

## 9. The minimum polynomial order gives a Nash subpatch even in a singular locus

A nonzero polynomial has finite vanishing order at every point.
The minimum-order argument on the surface therefore applies again.
The chosen derivative Q of order m-1 is a polynomial, vanishes
on the surface, and has nonzero gradient at the selected point.

Its regular polynomial level is locally an analytic graph. The
dependent coordinate satisfies its defining nonzero polynomial
equation, so this is an algebraic analytic, or Nash, graph. The C1
surface inclusion is locally open by the same tangent and inverse
function argument used earlier. Restricting the graph to a smaller
coordinate ball inside that open image gives a Nash patch contained
in the original zero surface.

The argument does not need to assume that P0 itself has a regular
point on the surface. Repeated factors and a polynomial singular
along all of the surface are handled by the derivative Q.

## 10. Generic-line exponential independence and the Nash contradiction

On the Nash graph, all positive distance branches and the physical z
complexify to holomorphic algebraic functions of two local variables.
For a proposed relation between distinct constant-difference phase
classes, only finitely many nonzero coefficients and nonconstant
phase differences must be preserved.

A suitable point can be chosen away from poles. For each nonconstant
difference, its first nonzero nonconstant homogeneous Taylor term
excludes only a proper algebraic set of line directions. A nonzero
coefficient can likewise be kept nonzero on the line. To preserve
algebraicity, choose one nonzero polynomial coefficient from each
polynomial relation and avoid directions on which its restriction
vanishes identically; a nonzero homogeneous Taylor term again
provides the needed proper exceptional set. There are only finitely
many such restrictions. In two complex parameter variables they
can simultaneously be avoided. Therefore a single affine complex
line preserves both the relation and all the required distinctions.

The restricted algebraic germs lie on a common compact nonsingular
algebraic covering curve. After selecting a relation of minimal
length and normalizing one term to one, differentiation with respect
to a nonconstant meromorphic coordinate produces a relation with
fewer terms unless all coefficients vanish. Derivative coefficients
are meromorphic in the same function field; zeros or branch points
of that coordinate only give allowable meromorphic poles.

Thus da_l/a_l=-dg_l as meromorphic differentials. A logarithmic
derivative has only simple poles. A nonconstant meromorphic function
on a compact curve has a pole whose differential has order at least
two. This contradiction proves the stated exponential independence.
Differentiation first occurs where the local identity holds; the
resulting meromorphic differential identity continues over the
connected compact curve.

Grouping the actual field by constant phase differences now makes
each grouped coefficient vanish. The incident group has coefficient
one and so contains at least one source. For that group,
r_j-z=beta_j and the rational expression in (9.1) vanishes.
The rational function tends to one at infinity and is not zero
identically. Its denominators do not vanish on the actual patch,
where z+beta_j=r_j>0.

A nonconstant continuous real z on a connected smaller patch has
a nondegenerate interval in its range. It cannot take only zeros
of this nonzero rational function. Thus z is constant, and at least
one r_j is constant. A plane with nonzero normal d and a sphere
of positive radius intersect in dimension at most one, contradicting
the embedded two-dimensional Nash patch.

This proves the N>=2 case without any multivariable Ax input,
phase-Jacobian condition, or real differential rank equation.

## 11. N=0, N=1, scope and actual verification status

For N=0 the field is an everywhere nonzero exponential. For N=1,
the zero equation's modulus fixes r1=abs(c1)>0. Its remaining
phase fixes exp(ikz); continuity on a connected small patch fixes
z, since the possible real z values form a discrete arithmetic
progression. The same plane-sphere contradiction applies.

A nonempty smooth obstacle boundary contains a local embedded C1
surface patch. The displayed field is regular near every boundary
point if the boundary avoids its centers. Thus the stated
whole-boundary consequence follows directly, regardless of which
side of a boundary component contains each source. An actual
scattering realization would also need any singular sources outside
the physical exterior; that extra requirement is not needed for
this stronger local contradiction.

No passage to infinite expansions or continuous source densities
has been proved. The theorem also does not cover higher multipoles
or complex centers. The broad representation sentence near the end
of Section 10 is motivational, not a premise. An optional clearer
wording is: “This argument does not extend to physical fields
represented by infinite expansions or continuous source densities.”
This is a scope wording suggestion, not a mathematical repair.

The present audit requires no numerical calculation. It has not
called a native verifier, installed software, modified the author
file, published, or operated B. The general finite-monopole theorem
is internally supported by its complete argument as reviewed here;
the original physical uniqueness Goal remains unresolved.
