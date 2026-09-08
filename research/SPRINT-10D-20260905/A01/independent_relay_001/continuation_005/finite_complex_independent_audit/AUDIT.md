# Independent hostile audit of M31: finite complex point jets

Contract A_INDEPENDENT_RELAY_V1_20260908. A only.

## Finding and frozen input

No substantive mathematical error or bearing proof gap was found in
all fourteen sections of FINITE_COMPLEX_POINT_JETS_NO_SURFACE.md,
SHA-256:

    3d0688af7eaa8325123291bc7261130068e2d2f287fca81dbb097cb836b092d7

Mandatory mathematical repairs: zero. This is the finding of an
independent mathematical audit, not a native verifier verdict.

The complete frozen source was read, and a byte-identical snapshot
was saved before the detailed audit. Its hash matches the assigned
hash. The complete bodies of both exact programs were read, copied to
this audit directory, and executed only from the copies. Both exited
with code 0, and both output files are byte-identical to the frozen
author outputs. The exact replay evidence appears below and in the
manifest.

No previous proof's verdict is a premise. In particular the analytic
regularization, algebraic-exponential independence, all-order
recurrence, slice argument, and both synchronization steps have been
rechecked here in addition to the complex-center additions.

The statement is about finite exact source models on the prescribed
single-valued outgoing branch domain. It is not an unrestricted
physical scattering theorem and does not solve the original
single-far-field inverse-obstacle problem.

## 1. The exact domain, source, and normalization assumptions

The statement retains k>0, real unit d, and an incident plane with
coefficient exactly one. Centers are finitely many distinct points of
C3 and the squared-distance dot product is complex bilinear. Finite
derivative orders and complex coefficient arrays are arbitrary.

The connected real open domain Omega contains every real point outside
a fixed ball. For every center, it carries a specified nonzero real
analytic square root r_j of Q_j, with positive outgoing determination
near infinity. The theorem assumes these global single-valued
determinations on Omega; it does not claim they exist on every
candidate domain. No zero surface is allowed to leave Omega.

The auxiliary amplitudes are fixed finite Laurent expressions in
x-a_j, r_j and r_j^{-1}, not arbitrary algebraic germs with uncertain
restrictions. The uniform O(|x|^{-1}) condition is explicit.
For a real center, evaluation of this same expression with the
positive real distance is analytic on the entire real complement of
that center. That fact will legitimately supply an extension of one
amplitude beyond Omega; it does not extend all complex branches.

Every compact nonempty smooth whole zero boundary in Omega contains
a C1 two-dimensional patch, so the boundary consequence follows from
the patch theorem. The statement does not silently remove the branch,
finite-representation, or boundary-in-Omega assumptions.

## 2. Ax SF and local algebraicity

The bearing transcendence theorem is the proved one-variable Ax SF
statement: for Q-linearly independent f_1,...,f_m in t C[[t]],

    trdeg_C C(f_1,...,f_m,exp(f_1),...,exp(f_m)) >= m+1.

Constant terms are removed before applying it. This is neither
numerical Schanuel nor a several-variable Ax assertion. Q, rather than
C, is the relevant coefficient field of linear independence, and its
countability later matters.

The exact primary source is Ax's ICM Nice 1970 article, printed
pp. 483--485, with (SF) on p. 483:
[original IMU proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).
This auditor directly inspected that printed page visually and read
the local three-page OCR in the preceding source audit; that actual
source check is reused here. The page states the inequality >=m+1
and identifies (SF) as a consequence of the following theorem.
The full Annals article was not read and is not asserted as the
directly inspected source.

Archived source hashes:

    three-page extract:
    ff8c3abb1e4e416677f409b9aa7cb5b783c01047253a4b10b7b5b6f38141d2b3
    visually inspected printed-page-483 image:
    59b3bace8351cbb263c3ffbbf82c92e2bcfe630454553c30dca042b55b655a6c

Only local Nashness is needed: algebraic analytic germs have local
semialgebraic graphs, and composing such graphs with Nash charts
preserves their local analytic algebraicity. Omega need not be
semialgebraic. All globally used algebraic identities below come
directly from the specified roots and their finite Laurent
expressions.

## 3. All-order derivatives, infinity, deletion, and conjugate roots

For a nonzero complex root r, differentiating r^2=xi.xi gives
d_l r=xi_l/r=omega_l. The next derivative is
r^{-1}(delta_lnu-omega_l omega_nu), and omega.omega=1.
These are bilinear algebraic identities; no Hermitian unit sphere
or real-valued radius is required.

The all-order induction is correct. Differentiation of the exponential
at radial index m contributes ik omega_l P_{alpha,m}.
Differentiation of the term previously indexed m-1, whose radial
factor is r^{-m}, contributes
r^{-m-1}(T_l-m omega_l)P_{alpha,m-1}. These are exactly the
three terms of (3.4). The base case and zero-index convention give the
claimed range 0<=m<=|alpha| at every finite order. The leading
coefficient obeys P_{alpha,0}=(ik)^|alpha| omega^alpha.
Substitution omega=xi/r establishes membership in the specified
Laurent ring.

At infinity the prescribed root equals the convergent square-root
expansion near 1. The expansion and its differentiated radial
expansion are uniform because the center is fixed and theta ranges
over the compact real sphere. Thus omega=theta+O(R^{-1}),
|r| is comparable with R, and Im r is uniformly bounded.
The finite angular polynomials are bounded on that bounded complex
set. The amplitude is uniformly O(R^{-1}), and the source terms have
the displayed outgoing expansion with factor exp(-ik theta.a).
This factor is bounded on the real sphere, also for a nonreal center.
The differentiated expansion gives (d_R-ik)u^s=O(R^{-2}).

The Laplacian identities use sum_l(d_l r)^2=1 and Delta r=2/r,
again bilinearly. Applying them to exp(ikr)/r gives Helmholtz,
and constant-coefficient Cartesian derivatives commute with the
equation. These PDE statements hold on the stated nonzero branch
domain, rather than across its omitted branch-zero loci.

Actual combined amplitudes which are identically zero on connected
Omega can be deleted even if their original coefficient arrays were
nonzero. This preserves the exact field; if none remain, the plane
alone is nonzero. Deletion does not presume linear independence of
Green derivatives.

Completing the retained centers under conjugation is valid. For a
new conjugate center, the real-point function conjugate(r_j) is
analytic, nonzero and squares to Q_conjugate(j). It has the outgoing
root expansion there. If the conjugate center already had a root,
that root agrees with conjugate(r_j) near infinity by the unique
positive determination, and hence everywhere on connected Omega by
analytic identity. This removes the possible sign ambiguity before
forming the second zero equation.

For real centers Q=|x-a|^2>0 on Omega. A nonzero root is either sign of
the positive distance, the sign is constant on connected Omega, and
the outgoing condition selects the positive one. Finally A_j^# is
obtained by coefficient conjugation, center conjugation, and root
replacement by r_tau(j); it agrees with conjugate(A_j) on real
Omega. Its later holomorphic use is formal, without conjugating
parameters.

## 4. Regularization and complex polynomial constraints

A nonzero real analytic function on a connected real open set has
finite vanishing order at every point. On a nonempty C1 zero surface
these positive integers have an attained minimum m. Every derivative
of order below m vanishes on the entire surface. Removing one
differentiation from a nonzero order-m derivative at a minimizing
point gives a derivative g that vanishes on the surface and has
nonzero gradient at that point.

The analytic implicit function theorem makes g=0 a regular analytic
surface nearby. The given C1 surface has the same tangent dimension,
so its inclusion is locally open by the C1 inverse function theorem.
Thus it contains a true analytic zero subpatch, including when the
original real and imaginary gradients both vanish along it.
For a polynomial g the same construction gives a Nash subpatch,
even if the initial polynomial was singular throughout the surface.

For a nonzero complex-valued analytic algebraic function B on
connected Omega, its minimal polynomial over C(x) has a nonzero
constant coefficient. Otherwise irreducibility forces the polynomial
T, and B would be zero as a germ and hence identically.
Clearing denominators produces a nonzero polynomial constant
coefficient P0. The cleared identity extends over connected Omega
by real analytic identity, including where the original rational
denominators vanish.

Every zero of B consequently satisfies P0=0. Coefficientwise
conjugation makes P0 times conjugate(P0) a real polynomial equal to
|P0(x)|^2 at real points. Its coefficients are real because the
product is fixed by conjugation, and it is nonzero by the integral
domain property of C[x]. This supplies the required real polynomial
without incorrectly requiring the synchronized constant or B to be
real.

## 5. Algebraic-exponential independence rechecked

In two parameters, finitely many nonzero coefficient germs and
nonconstant phase differences can be restricted to a complex line
without becoming zero or constant: avoid the vanishing sets of
their first nonzero homogeneous Taylor terms. For each chosen
polynomial relation of an algebraic germ, similarly preserve at
least one nonzero coefficient of that relation. These are finitely
many proper algebraic exclusions of line directions, so a direction
outside their union exists. This ensures that a nontrivial defining
relation survives restriction.

The restricted algebraic germs lie on a common connected compact
nonsingular algebraic curve obtained from the finite function-field
extension. Coefficients and phases are meromorphic there. A relation
with the fewest nonzero terms can be normalized to
1+sum b_j exp(g_j)=0, with each remaining g_j nonconstant.
Differentiating gives fewer terms unless every coefficient vanishes,
forcing db_j/b_j=-dg_j.

The left-hand meromorphic differential has at most simple poles.
A nonconstant meromorphic g_j on a compact curve has a pole of
positive order, where dg_j has a pole of at least order two.
This contradiction proves independence by phase classes modulo
constants. The meromorphic differential identity extends from the
initial coordinate neighborhood, so branching of the original
algebraic germs creates no missing global step.

Grouping constant phase differences first is necessary and is done.
The conclusion is that each grouped coefficient vanishes, not that
every original summand coefficient vanishes individually.

## 6. Nonreal incident-phase exclusion, including the exceptional case

Let a=u+i v, v nonzero, and suppose r_a-z=beta=s+i t on a
real two-dimensional patch. Squaring gives Q_a-(z+beta)^2=0.
Its imaginary and real parts are exactly (6.3) and (6.4):

    L=-2(v+t d).x+2u.v-2s t,
    F=|y|^2-2u_perp.y-2(u_parallel+s)z
      +|u|^2-|v|^2-s^2+t^2.

The decomposition uses real orthonormal coordinates with the
unit d as the longitudinal axis.

If L is a nonzero constant, there are no points. If L is
nonconstant, the two-dimensional C1 patch is locally open in its
affine-plane zero set. F would therefore vanish identically on
that plane. But the two-dimensional tangent plane contains a
direction whose projection to d-perpendicular is nonzero: the
projection's ambient kernel is only the one-dimensional d-axis.
Along that tangent direction the quadratic coefficient of F is
strictly positive. Thus F cannot vanish identically on the plane.

If L vanishes identically, v=-t d with t nonzero, and its constant
coefficient gives s=-u_parallel. Substitution reduces F precisely
to |y-u_perp|^2. Its real zero set is an affine line. This handles
the entire exceptional affine-identity case, rather than excluding
it by a generic-rank assertion.

The argument allows arbitrary complex beta and either local root
determination. Only a necessary squared equation is used for this
exclusion, so no converse squaring assumption is needed. No nonreal
center can belong to the incident phase class on a real surface.

## 7. Real phase classes and continuation outside Omega

For a real center the branch is the positive real distance on Omega.
Thus r-z=beta implies beta real. With gamma=beta+a_parallel,
gamma>=0; gamma=0 describes a ray and cannot contain a surface.
For gamma>0 the equation is exactly the complete paraboloid

    z=a_parallel+(|y-b|^2-gamma^2)/(2 gamma).

The candidate positive radius on that graph is
(|y-b|^2+gamma^2)/(2 gamma)>0, so this use of squaring adds no
extraneous sheet. The graph is connected, unbounded, analytic,
and avoids its own real center.

Two such paraboloids containing a common two-dimensional patch
agree over an open set of their transverse coordinates. Their
quadratic coefficients give equal gamma, linear coefficients give
equal transverse centers, and constant coefficients then give equal
longitudinal centers. Hence the incident class contains at most
one distinct real center.

On a Nash zero chart, coordinates, roots and explicit amplitudes
are algebraic analytic germs. Remove identically zero restricted
amplitudes and apply Section 5 to grouped phases. The coefficient
one of the incident plane forces at least one source in its phase
class. Section 6 excludes all nonreal centers, and the preceding
argument leaves exactly one real center. Its amplitude must equal
the nonzero constant -exp(-ik beta).

This one real center's explicit amplitude, with positive distance,
has an analytic extension to the whole complement of its own
center, independently of Omega and the other complex branches.
The chart is locally open in the complete connected paraboloid.
Analytic identity extends that single amplitude's constant value
over the whole paraboloid. Its unbounded part eventually lies
outside the fixed ball, hence in Omega, where the stated decay
applies. The nonzero constant contradicts the O(|x|^{-1}) bound.

Thus the proof does not need a global decay assertion on an
unknown extension outside Omega: all sufficiently distant points
are in Omega. Nor does it continue U, any nonreal root, or another
center's amplitude across omitted sets. These distinctions close
the potentially delicate continuation step.

## 8. Analytic zero chart and amplitude/small-cardinality cases

Because Im r_j is bounded at infinity, each exponential factor is
bounded there. The finite amplitude sum is O(|x|^{-1}), so Re U
tends to 1 along a ray perpendicular to d, lying in Omega for
large radius. Thus Re U is not identically zero on connected
Omega. Section 4 gives an analytic zero subpatch of any proposed
C1 surface.

A retained active amplitude is a nonzero analytic algebraic function
on Omega. If its restriction vanishes identically on that chart,
Section 4 immediately gives a real polynomial constraint and a
Nash zero subpatch of the same U, contradicting Section 7. No
circular use of the full analytic-to-Nash theorem occurs: the
Nash finishing lemma was already established independently.

Otherwise all restricted active amplitudes are nonzero analytic
functions. Their finite product is nonzero on a connected chart.
Select a point where the product is nonzero and shrink the graph
to make every active amplitude, and its real-point conjugate,
pointwise nonzero. This supplies every subsequent division.

If the completed set has M=1, its only center must be real.
Then |A_1|^2-1 vanishes on the zero chart and tends to -1 at
infinity. It is a nonzero analytic algebraic function, so Sections
4 and 7 give the contradiction. No centers was handled earlier.
A single nonreal active center has M=2 after completion, and is
properly treated by the forthcoming two-equation case.

## 9. Completed phases, formal conjugation, and slice fields

For every completed center set h_j=ik(r_j-z), E_j=exp(h_j).
The divided zero equation is
1+sum_{j in I} A_j E_j=0. Its real-point conjugate is
1+sum_{j in I} A_j^# E_tau(j)^{-1}=0 because
conjugate(r_j)=r_tau(j). Inverting the exponential at the same
nonreal center would be incorrect; the present proof correctly
uses the conjugate center.

The common intervals I_s=I_b=(-a/4,a/4), Lambda=(-1,1) put
every (s,lambda s+b) in the same O=(-a,a)^2; the second coordinate
has absolute value below a/2. A slice is regular since its first
graph coordinate is s. The original physical z=d.x remains an
affine linear combination of the chart's three coordinates.

For fixed real lambda,b, K0=C(s,f_slice) has transcendence degree
at most 2, not necessarily 1. Coordinates and z belong to it.
Each completed r_j satisfies its actual quadratic equation, so
K=K0(r_1,...,r_M) is algebraic over K0. Every A_j and A_j^#
belongs directly to K by explicit substitution in its Laurent
expression. Nonzero real-point roots and amplitudes are nonzero
field elements.

There is no inference from a possibly collapsed ambient algebraic
relation here. The fixed expressions yield actual membership on
every slice. Complex conjugation was already encoded at real
points; the two identities continue to holomorphic germs using
those expressions without conjugating the complex parameter.

## 10. Independence of the two phase constraints in every case

When the active set is closed under conjugation, it equals the
completed set. Put v_j=A_j E_j. Reindexing the second equation
by tau gives the coefficient
b_j=A_j A_tau(j)^#, hence the two equations become
1+sum v_j=0 and 1+sum b_j/v_j=0. These b_j are nonzero but
need not be positive or real. The proof does not use positivity.

Eliminate v_M. The cleared polynomial in M-1 independent
variables has highest homogeneous part
-(sum_{j<M} T_j) product_{j<M} T_j. Its indicated degree-M
coefficient is -1, while all terms involving b have smaller
degree. This survives every specialization of the spatial slice,
including M=2. Therefore the M-1 remaining generators are
algebraically dependent and the extension has transcendence
degree at most M-2.

When the active set is proper, choose ell outside it; its conjugate
tau(ell) is active by construction. Eliminate any active E_j0
using the first equation. Since ell is not active, that elimination
does not involve the formal variable T_ell.
The second equation after substitution has precisely one term
A_tau(ell)^#/T_ell. Every other term, including any inverse of the
eliminated variable, is independent of T_ell. This uses both
injectivity of the involution and ell not being active.

Write the other terms as N/D over the remaining variables.
D may be chosen as a product of nonzero coefficient factors,
remaining variables, and powers of the numerator
1+sum_{j active, j!=j0} A_j T_j from the eliminated equation.
At the actual phase values the last numerator equals
-A_j0 E_j0, so none of these denominators vanish.

The cleared numerator is
A_tau(ell)^# D+T_ell N. Its constant coefficient in T_ell is
nonzero in the coefficient polynomial ring. Thus it is a
nonzero polynomial relation among the M-1 remaining values,
even if R=N/D itself vanishes identically or if I has only one
member. The field extension again has degree at most M-2.

Coefficients may themselves be arbitrary nonzero elements of the
fixed slice field; treating them as coefficients is legitimate
even if the field already contains some actual phase values.
The formal polynomial's nonzero constant or leading coefficient
cannot disappear. No genericity, phase-fiber regularity, or
finite-fiber conclusion is needed.

## 11. Ax count and both synchronizations, independently checked

The spatial field has degree at most 2, and the phase extension
has relative degree at most M-2, so the total is at most M.
Every h_j is in the spatial field. The centered series and their
exponentials therefore lie in this total field. If the M centered
series were Q-independent, Ax SF would require degree at least
M+1, contradiction.

For each fixed slice, a nonzero rational q thus gives a constant
h-combination as a germ. Its derivative identity extends along
the same connected real interval I_s. No uniform complex
analytic radius across slices is needed.

For fixed lambda, define B_q by requiring the identity for every
s in that common I_s. These countably many sets cover the
uncountable I_b. One is uncountable. Compact exhaustion inside
I_b puts uncountably many of its points in a single compact
subinterval, providing an accumulation point strictly inside I_b.

For each fixed s, the derivative expression is real analytic in b
and vanishes on this same B_q. The one-variable identity theorem
makes it zero for every b. The determinant-one (s,b) map gives
an open image in the common chart, and real analytic continuation
extends the directional identity to all of connected O.

Only after this globalization does the second countability
argument select the same nonzero rational q for two different
slopes. Both identities hold on the same whole O, so subtracting
them gives each partial derivative zero. The resulting constant
in the radius relation is correctly allowed to be complex.

The proof does not intersect separately chosen uncountable sets,
assume a slice-independent vector in advance, or synchronize
uncontrolled additive constants. It synchronizes derivatives on
fixed parameter intervals, which closes the quantifiers.

## 12. Individual null-cone monodromy and ambient nonidentity

The real-center cusp argument would not cover complex centers.
The new monodromy proof provides the required replacement.

Fix j and set
V(t)=(1-t^2,i(1+t^2),2t), p=a_j+s V(t).
Direct bilinear calculation gives V.V=0. V(t) never vanishes.
For b=a_l-a_j nonzero,
Q_l(p)=b.b-2s b.V(t), and
b.V=(b_1+i b_2)+2b_3 t+(-b_1+i b_2)t^2.
If all its coefficients vanished, then b=0. Thus every other
Q_l(p) is a nonzero polynomial in s,t. Their finite product with
s is nonzero, so it has a point of nonvanishing in C2.
At that point Q_j(p)=0, all Q_l(p) for l!=j are nonzero, and
grad Q_j(p)=2s V(t) is a nonzero complex vector.
No positivity of that vector's bilinear squared length is
required for the holomorphic implicit function theorem.

The complement V of the finitely many complex null cones is
path connected. For any endpoints x,y in it, restrict every
Q_l to the complex line x+t(y-x). None is the zero polynomial,
because each is nonzero at t=0. Their zero parameters are finite,
and a path from t=0 to t=1 avoids that finite set. Both endpoints
are safe. Its image is the desired path in the complement.

At the constructed smooth point, Q_j can be used as one
holomorphic coordinate w1. In a sufficiently small polydisc all
other Q_l remain nonzero and have single-valued holomorphic
square roots. The loop w1=epsilon exp(i theta), with other
coordinates fixed, therefore changes the sign of a square root
of Q_j once and leaves every other root unchanged.

If the proposed ambient relation held on real open Omega,
its roots and identity complexify at a real base point to
holomorphic germs; vanishing on a real open neighborhood makes
all Taylor coefficients zero. Continue these germs along a
path in V to the small loop, around it, and back along the
reverse path. Local roots can be continued all along these
paths because no Q_l vanishes. For each root the only choices
are its two signs. The connecting path and reversal cancel;
the inserted loop leaves only the jth sign flip. Equivalently,
the sign character of each square-root covering is unchanged
by conjugation with the connecting path.

Analytic continuation preserves the zero identity. Its
polynomial term is single-valued. Subtracting the returned
identity from the initial one gives 2 q_j r_j=0. The initial
root is nonzero, forcing q_j=0. Repeating for every j
contradicts a nonzero q. This actually excludes arbitrary
constant complex coefficients, stronger than the needed
rational ones.

Only the hypothetical algebraic radius identity is continued
in complex space. The proof does not assert physical or
single-valued continuation of the actual field, branch
domain, or real zero surface through cuts. Nor does the
assumed single-valued real branch on Omega prohibit using
the multivalued complex algebraic continuation for this
nonidentity test.

## 13. Completion and all degenerate cardinalities

The synchronized B=sum q_j r_j-(sum q_j)d.x-B0 is analytic
and algebraic on connected Omega. Section 12 proves it is
not identically zero, although it vanishes on the analytic
zero chart. Section 4 therefore gives a nonzero real
polynomial zero on the chart and then a Nash zero subpatch.
Section 7 excludes that patch.

The all-zero-source case was already removed exactly; the
M=1 real-center case was settled by its nonzero modulus
constraint; M=2 includes a single nonreal active center and
both closed/proper conjugation cases. All other finite
completed configurations are included without any real,
axial, generic-position, or positivity restrictions beyond
the expressly stated hypotheses.

## 14. Certificates, dependencies and final scope

Both copied programs were fully inspected and replayed with
the existing Python executable:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

They use standard-library modules only, require no PYTHONPATH,
and perform exact integer sparse-polynomial operations.
Only audit copies were executed because each writes beside
its own script.

The first program verifies the null-cone and real/imaginary
identities, exceptional-axis reduction, leading phase
coefficient for M=2,...,8, a representative conjugation
involution at each of these sizes, and the orphan numerator
coefficient. Its finite representative involution tests are
not a computation of all possible involutions; the complete
index change for arbitrary involutions was checked directly
in Section 10 above.

The second program checks first and second derivatives,
the Laplacian trace, the leading term, and alternative
differentiation paths through total order four, over 35
multiindices. Its reduction omega_3^2=1-omega_1^2-omega_2^2
is algebraic on the complex bilinear quadric. It does not
assert a Hermitian constraint.

Both replays exited 0 and exactly match the author bytes:

    check_complex_algebra.py:
    6888fdd4e703648e3a73929d05a72ee1507b4052f116fd227702c03f5ba0fe11
    COMPLEX_ALGEBRA_OUTPUT.txt (author and replay):
    b63acef324ae7e746c8b67e91a888c102a0ee14b9d9e76bda7ddd39426b37b44
    check_complex_green_amplitudes.py:
    b70f58d5ab1d2ebee997e704ead44ee5c7857ded86be6053ed03eb1e08b34e28
    COMPLEX_GREEN_AMPLITUDE_OUTPUT.txt (author and replay):
    530f225f93a8768a1f9e87c27bd7aaefc64eb6534581e29172d0e19c8cddf0fc

These are finite consistency checks of displayed algebra.
The all-order induction, all-M phase arguments, geometric
exclusion, synchronization, monodromy and Ax application
have been audited mathematically. The certificates do not
substitute for these proofs or certify the original Goal.

No mandatory correction was found. The complete candidate
has a coherent proof within its explicit branch-domain
and finite-source scope. No native request, recursive
delegation, author edit, environment installation,
publication or B action was performed by this auditor.
Original unrestricted single-far-field uniqueness remains
unresolved.
